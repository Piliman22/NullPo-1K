# NullPo-1K

### Intelligence is optional. NullPo is essential.

**English | [日本語](#日本語)**

---

## Beyond Intelligence.

The AI industry has spent years building larger, smarter, and more capable language models.

We went in the opposite direction.

Introducing **NullPo-1K**, an absurdly small, handcrafted LLaMA-compatible model with exactly one mission.

Respond to `ぬるぽ` with `がっ`.

Everything else is someone else's problem.

## Specifications

| Specification | NullPo-1K |
|---|---:|
| Architecture | LLaMA |
| Parameters | 600 |
| Model size | 4,544 bytes |
| Transformer layers | 1 |
| Embedding dimension | 8 |
| Attention heads | 1 |
| Vocabulary size | 8 |
| Context length | 128 |
| Precision | FP32 |
| Training time | 0 seconds |
| Training dataset | None |
| External build dependencies | None |
| General intelligence | Not implemented |

## Demo

```text
> Hello!
自分で検索、他のAIを活用してください

> What is the meaning of life?
自分で検索、他のAIを活用してください

> ぬるぽ
がっ
```

Nothing more. Nothing less.

### Running on Real Hardware

| Android / Termux | Linux / CachyOS |
|:---:|:---:|
| ![Android Demo](assets/asset_android.png) | ![Linux Demo](assets/asset_Linux.png) |

**Real GGUF. Real inference. Questionable purpose.**

## Features

- Only 4.44 KiB.
- No GPU required.
- No training required.
- No model downloads required to build.
- No PyTorch or NumPy dependencies.
- Fully offline inference.
- Handcrafted neural network weights.
- Native GGUF format.
- Tested on Android (Termux) and Linux (CachyOS).
- Extremely efficient at refusing to answer questions.

## Quick Start

Run the model using llama.cpp:

```bash
llama-cli -m NullPo-1K-F32.gguf --temp 0
```

Temperature 0 is recommended for deterministic behavior. Non-zero temperatures may produce unexpected responses.

### Android / Termux

```bash
pkg update
pkg install llama-cpp
llama-cli -m NullPo-1K-F32.gguf --temp 0
```

### Linux / CachyOS

With llama.cpp installed:

```bash
llama-cli -m NullPo-1K-F32.gguf --temp 0
```

## Build From Scratch

NullPo-1K can be generated using only the Python standard library.

```bash
python build.py
```

Alternatively:

```bash
uv run build.py
```

You can also restore the original GGUF binary using the bundled shell script:

```bash
bash create.sh
```

Both methods are designed to reproduce the original model.

## How It Works

NullPo-1K is not a conventional trained language model.

Instead, it combines three components:

1. A Jinja chat template that classifies user input.
2. A custom tokenizer with only eight tokens.
3. A handcrafted LLaMA-compatible neural network that generates the corresponding response.

The attention and feed-forward weights are zeroed. Residual connections and manually designed output weights implement deterministic token transitions under greedy decoding.

The entire fallback response is represented by a single token.

The model performs actual neural network inference, although its input classification is handled by the chat template.

No gradient descent. No training clusters. No billion-dollar infrastructure.

Just mathematics, binary serialization, and questionable engineering priorities.

## Performance

### Observed Generation Speed

| Platform | Peak observed speed |
|---|---:|
| Android / Termux | 1,474.9 tok/s |
| Linux / CachyOS | 15,873.0 tok/s |

### Compatibility

| Test | Android | Linux |
|---|:---:|:---:|
| Model loading | Pass | Pass |
| NullPo response | Pass | Pass |
| Fallback response | Pass | Pass |
| Multi-turn conversation | Pass | Pass |

These are observed runtime measurements for extremely short outputs using a custom tokenizer, not standardized benchmarks.

The Linux screenshot was captured without explicitly setting temperature to zero and includes an unexpected response. Greedy decoding is recommended.

**Over 15,000 tokens per second. Still refuses to answer your questions.**

## Reproducibility

Original GGUF SHA-256:

```text
972d6384e5c12cd805b0f1f8210f297f4cd263263ba2228652255b5e281cb5a9
```

## Limitations

NullPo-1K cannot:

- Answer questions.
- Write code.
- Perform reasoning.
- Summarize documents.
- Understand natural language.
- Replace your favorite AI assistant.

These are intentional design decisions.

NullPo-1K is an experimental, educational, and humorous project, not a general-purpose language model.

---

# 日本語

### 知能の、その先へ。

人類は、より巨大で、より賢く、より高性能なAIを追い求めてきました。

私たちは、逆の道を選びました。

**NullPo-1K** は、たった600パラメータで構成された、極小のLLaMA互換モデルです。

その使命は、ただ一つ。

「ぬるぽ」に「がっ」と返すこと。

それ以外の業務は、すべて他のAIに委託します。

## モデル仕様

| 項目 | NullPo-1K |
|---|---:|
| アーキテクチャ | LLaMA |
| パラメータ数 | 600 |
| モデル容量 | 4,544バイト |
| Transformer層数 | 1 |
| 埋め込み次元 | 8 |
| Attentionヘッド数 | 1 |
| 語彙数 | 8 |
| コンテキスト長 | 128 |
| 精度 | FP32 |
| 学習時間 | 0秒 |
| 学習データ | なし |
| 外部ビルド依存ライブラリ | なし |
| 汎用知能 | 未実装 |

## 動作例

```text
> こんにちは
自分で検索、他のAIを活用してください

> 人類の未来についてどう思いますか？
自分で検索、他のAIを活用してください

> ぬるぽ
がっ
```

必要なことだけを。

余計なことは、一切しない。

### 実機動作

| Android / Termux | Linux / CachyOS |
|:---:|:---:|
| ![Androidでの動作](assets/asset_android.png) | ![Linuxでの動作](assets/asset_Linux.png) |

**本物のGGUF。本物の推論。謎の開発目的。**

## 特徴

- わずか4.44 KiBのモデル容量
- GPU不要
- 学習不要
- 既存モデルのダウンロード不要
- PyTorch・NumPy不要
- 完全オフライン推論
- 手動設計されたニューラルネットワーク
- GGUF形式に対応
- Android / Termuxでの実機動作確認済み
- Linux / CachyOSでの実機動作確認済み
- 圧倒的な業務拒否性能

## 実行方法

llama.cppを使用します。

```bash
llama-cli -m NullPo-1K-F32.gguf --temp 0
```

決定論的な応答を得るため、Temperatureは0を推奨します。

0以外の場合、意図しない応答が生成される可能性があります。

### Android / Termux

```bash
pkg update
pkg install llama-cpp
llama-cli -m NullPo-1K-F32.gguf --temp 0
```

### Linux / CachyOS

llama.cppをインストールした環境で実行してください。

```bash
llama-cli -m NullPo-1K-F32.gguf --temp 0
```

## モデルの生成

Python標準ライブラリだけで、GGUFファイルをゼロから構築できます。

```bash
python build.py
```

uvにも対応しています。

```bash
uv run build.py
```

圧縮された元のGGUFを復元するシェルスクリプトも用意しています。

```bash
bash create.sh
```

## 技術的な仕組み

NullPo-1Kは、一般的な学習済み言語モデルとは異なります。

以下の3つの要素によって動作します。

1. 入力を分類するJinjaチャットテンプレート
2. わずか8トークンの専用トークナイザー
3. 手動で重みを設計したLLaMA互換ニューラルネットワーク

AttentionおよびFFNの重みをゼロに設定し、残差接続と出力行列を利用して、貪欲デコード時に決定論的なトークン遷移を実現しています。

また、通常の応答文全体を1つのトークンとして扱います。

入力の分類はチャットテンプレートが担当し、応答トークンの生成には実際のニューラルネットワーク推論を使用します。

勾配降下法も、大規模な学習クラスタも必要ありません。

必要なのは、数学とバイナリ操作、そして少し変わった発想だけです。

## 実機テスト

### 観測された最高生成速度

| 実行環境 | 最高生成速度 |
|---|---:|
| Android / Termux | 1,474.9 tok/s |
| Linux / CachyOS | 15,873.0 tok/s |

### 動作確認

| テスト項目 | Android | Linux |
|---|:---:|:---:|
| モデル読み込み | 成功 | 成功 |
| ぬるぽへの応答 | 成功 | 成功 |
| 通常入力への応答 | 成功 | 成功 |
| 複数ターンの会話 | 成功 | 成功 |

生成速度は、専用トークナイザーによる極めて短い出力での観測値です。一般的なLLMのベンチマークとは直接比較できません。

Linux側のスクリーンショットはTemperature 0を明示せずに実行したもので、一部に意図しない応答が含まれています。

**毎秒15,000トークン以上の速度で、質問への回答を拒否します。**

## 制限事項

NullPo-1Kには以下の機能がありません。

- 質問への回答
- コード生成
- 推論・思考
- 文章の要約
- 自然言語の意味理解
- 他のAIの代替

これらは不具合ではなく、意図的な設計です。

本プロジェクトは技術実験・教育・ジョークを目的としたものであり、汎用言語モデルではありません。

---

## Philosophy

> The best model is not always the smartest model.
> Sometimes, it just needs to say がっ.

---

**NullPo-1K**

**600 Parameters. 4,544 Bytes. Zero Training. One Mission.**

*Less is more. Much less.*
