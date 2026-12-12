#!/usr/bin/env python3
"""Build NullPo-1K from scratch, without training or external packages."""
import argparse
import hashlib
import struct
from pathlib import Path


def pack(fmt, *values):
    return struct.pack('<' + fmt, *values)


def string(value):
    data = value.encode('utf-8')
    return pack('Q', len(data)) + data


def align(data):
    return data + bytes((-len(data)) % 32)


def build():
    # GGUF metadata types: uint32=4, int32=5, float32=6,
    # bool=7, string=8, array=9.
    template = (
        "{%- set ns = namespace(last='') -%}"
        "{%- for message in messages -%}"
        "{%- if message['role'] == 'user' -%}"
        "{%- set ns.last = message['content'] -%}"
        "{%- endif -%}{%- endfor -%}"
        "{%- if ns.last | trim == 'ぬるぽ' -%}"
        "<|nullpo|>{%- else -%}<|other|>{%- endif -%}"
    )
    tokens = ['<unk>', '<s>', '</s>', '<|nullpo|>', '<|other|>',
              'がっ', '自分で検索、他のAIを活用してください', '▁']
    metadata = []

    def add(key, kind, value):
        metadata.append(string(key) + pack('I', kind) + value)

    for key, value in [('general.architecture', 'llama'),
                       ('general.name', 'NullPo-1K'),
                       ('tokenizer.ggml.model', 'llama'),
                       ('tokenizer.chat_template', template)]:
        add(key, 8, string(value))
    for key, value in [
        ('general.file_type', 0), ('llama.context_length', 128),
        ('llama.embedding_length', 8), ('llama.block_count', 1),
        ('llama.feed_forward_length', 8), ('llama.attention.head_count', 1),
        ('llama.attention.head_count_kv', 1), ('llama.rope.dimension_count', 8),
        ('tokenizer.ggml.bos_token_id', 1), ('tokenizer.ggml.eos_token_id', 2),
        ('tokenizer.ggml.unknown_token_id', 0),
    ]:
        add(key, 4, pack('I', value))
    add('llama.attention.layer_norm_rms_epsilon', 6, pack('f', 1e-5))
    for key in ['add_bos_token', 'add_eos_token', 'add_space_prefix']:
        add('tokenizer.ggml.' + key, 7, pack('?', False))
    add('tokenizer.ggml.tokens', 9, pack('IQ', 8, 8) + b''.join(map(string, tokens)))
    add('tokenizer.ggml.scores', 9, pack('IQ', 6, 8) + pack('8f', *([0.] * 8)))
    add('tokenizer.ggml.token_type', 9, pack('IQ', 5, 8) + pack('8i', 2,3,3,3,3,1,1,1))

    # One-hot embeddings and output projection implement a finite-state machine.
    # Each row is a token, each column a hidden dimension.
    embedding = [0.] * 64
    for token, dimension in [(1,3), (3,0), (4,1), (5,2), (6,2)]:
        embedding[token * 8 + dimension] = 1.
    output = [0.] * 64
    for token, dimension in [(2,2), (2,3), (5,0), (6,1)]:
        output[token * 8 + dimension] = 1.
    tensors = [('token_embd.weight', [8,8], embedding),
               ('output.weight', [8,8], output)]
    for name in ['output_norm', 'blk.0.attn_norm', 'blk.0.ffn_norm']:
        tensors.append((name + '.weight', [8], [1.] * 8))
    # Zero attention and FFN: residual connections preserve the embedding.
    for name in ['attn_q', 'attn_k', 'attn_v', 'attn_output',
                 'ffn_gate', 'ffn_up', 'ffn_down']:
        tensors.append(('blk.0.' + name + '.weight', [8,8], [0.] * 64))

    # GGUF v3: header, metadata, tensor descriptors, aligned F32 data.
    descriptors, data = [], b''
    for name, shape, weights in tensors:
        descriptors.append(string(name) + pack('I', len(shape))
                           + pack('Q' * len(shape), *shape)
                           + pack('IQ', 0, len(data)))  # GGML_TYPE_F32 = 0
        data = align(data + pack('f' * len(weights), *weights))
    header = b'GGUF' + pack('IQQ', 3, len(tensors), len(metadata))
    return align(header + b''.join(metadata) + b''.join(descriptors)) + data


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', type=Path, default=Path('NullPo-1K-F32.gguf'))
    args = parser.parse_args()
    data = build()
    args.output.write_bytes(data)
    print(f'Created {args.output} ({len(data)} bytes)')
    print('SHA-256:', hashlib.sha256(data).hexdigest())
