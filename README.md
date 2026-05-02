# トラせんせい 数秘術 (Streamlit版)

無料プレゼント用の数秘術診断アプリ。Excel版と同じロジックで、ブラウザから直接利用可能。

## 構成

- `app.py` — Streamlit メインアプリ
- `numerology.py` — 計算エンジン（VBA modNumerology からの Python 移植）
- `data/numerology_master.tsv` — ライフパスナンバー解説（11種：1〜9, 11, 22）
- `data/birthday_master.tsv` — バースデーナンバー解説（31種：1〜31日）

## ローカル起動

```bash
pip install -r requirements.txt
streamlit run app.py
```

ブラウザが自動で開き、http://localhost:8501 で起動します。

## デプロイ手順（GitHub → Streamlit Cloud）

### 1. GitHub リポジトリを作成

GitHubで新規リポジトリ `numerology-streamlit` を作成（Public）。

### 2. ローカルから push

このフォルダ内で：

```bash
cd /path/to/streamlit-app
git init
git add .
git commit -m "Initial: 数秘術 Streamlit版"
git branch -M main
git remote add origin https://github.com/<your-username>/numerology-streamlit.git
git push -u origin main
```

### 3. Streamlit Community Cloud でデプロイ

1. https://share.streamlit.io にアクセス（GitHub アカウントでログイン）
2. "New app" をクリック
3. リポジトリ：`<your-username>/numerology-streamlit`
4. ブランチ：`main`
5. メインファイル：`app.py`
6. "Deploy!" をクリック

数分で公開URLが確定します。例：`https://numerology-streamlit.streamlit.app`

### 4. 配布

クライアントへはURLを伝えるだけでOK。
- Googleアカウント不要
- ログイン不要
- インストール不要
- スマートフォン対応

## データ更新の仕方

解説テキストを修正したい場合は `data/*.tsv` を編集して `git push` するだけで、Streamlit Cloud が自動再デプロイします。
