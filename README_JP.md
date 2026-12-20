# SQLAlchemy ER図生成ツール

[English](./README.md) | [日本語](./README_JP.md) | [简体中文](./README_CN.md)

> データベース作成やサードパーティサービス不要で、SQLAlchemyモデルからER図を可視化する最小限のプロジェクト。

## プロジェクト概要

本プロジェクトは、SQLAlchemyのモデルコードから直接ER図を生成できる軽量なソリューションを提供します。これにより、設計段階と開発段階での重複作業を回避できます。設計完了後、モデルコードはそのまま本番開発に使用可能です。

**Windows環境向けに特別に最適化されており**、複雑なグラフィックライブラリのコンパイルは不要です。

## 主な機能

- **データベース依存なし** - SQLAlchemyモデルのメタデータから直接ER図を生成。
- **コード即設計** - 設計段階のコードがそのまま最終成果物となります。
- **リレーション自動認識** - 外部キーと関連付けを自動的にグラフの接続線に変換します。
- **純粋なPython実装** - Graphvizソフトウェアをインストールするだけで動作し、複雑なC++コンパイル環境は不要です。
- **高解像度で美しい** - 300 DPIの高解像度画像を生成し、モダンでミニマルなスタイルと自動レイアウトを採用しています。

## クイックスタート

### 前提条件

1. **uv のインストール** (推奨されるPythonパッケージマネージャー):
   ```bash
   pip install uv
   
   # または公式サイトで他のインストール方法を確認
   # https://docs.astral.sh/uv/getting-started/installation/#shell-autocompletion
   ```

2. **Graphviz ソフトウェアのインストール**:
   - [Graphviz for Windows](https://graphviz.org/download/) をダウンロードしてインストールしてください。
   - **重要**: インストール時に必ず `Add Graphviz to the system PATH for all users` にチェックを入れてください。

### インストール手順

1. **環境と依存関係の初期化**:
   ```bash
   # 仮想環境の作成
   uv venv --python 3.13

   # 仮想環境の有効化
   .venv\Scripts\activate

   # 依存関係のインストール
   uv pip install -r requirements.txt
   ```

### プロジェクト構造

```
my_project/
├── models.py          # SQLAlchemyモデル定義 (ここでテーブル構造を設計)
├── generate_erd.py    # ER図生成スクリプト
└── requirements.txt   # プロジェクトの依存関係
```

### 使用手順

1. **モデルの定義** - `models.py` に SQLAlchemy モデルクラスを記述します。
2. **ER図の生成** - 生成スクリプトを実行します:
   ```bash
   # Windows Powershell
   .venv\Scripts\python generate_erd.py
   ```
3. **結果の確認** - `output_ER/` ディレクトリ内のタイムスタンプ付き生成画像を確認します。
4. **反復改善** - モデルコードを調整 -> スクリプトを再実行 -> 新しい図を確認。

## よくある質問 (FAQ)

**Q: スクリプト実行時に `FileNotFoundError: [WinError 2] ...` というエラーが出ます**
A: これはシステムが Graphviz の実行ファイルを見つけられないためです。Graphviz ソフトウェアがインストールされていること、およびシステムの環境変数 PATH に追加されていることを確認してください。インストール後はターミナルの再起動が必要な場合があります。

## 依存関係の説明

| パッケージ名 | 用途 | 説明 |
|--------------|------|------|
| sqlalchemy | ORMフレームワーク | データモデルを定義 |
| sqlalchemy-schemadisplay | 可視化ツール | モデルからグラフ構造を生成 |
| pydot | グラフィックレンダリング | PNG画像を生成 |

## ライセンス

[MIT + NO CLAUDE (MITNC-1.0)](LICENSE)：Anthropic, PBC とその関連会社を除き、誰でも MIT 相当の条件で利用できます。
ソースアベイラブルのライセンスであり、OSI 承認のオープンソースライセンスではありません。
