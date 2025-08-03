# Notion to GitHub Pages

> 🤖 This project was created with GenAI  
> 👨‍💻 Created by: dingziao & Amazon Q Developer  
> 📅 Date: August 2025  
> 📄 Works with downloaded HTML exports from Notion

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文) | [日本語](#日本語) | [한국어](#한국어)

## English

A simple tool to backup Notion exports to GitHub with automatic secret filtering and GitHub Pages generation.

### Features

- Backup local Notion exports to GitHub
- Automatic secret filtering to prevent sensitive data leaks
- Generate index.html for GitHub Pages

- Git integration with token authentication

### Quick Start

1. **Export from Notion**
   
   - Go to your Notion workspace
   - Click "Settings & members" → "Settings" → "Export content"
   - Choose "HTML" format and "Everything" scope
   - Download and extract the exported ZIP file
   - Note the extracted folder path (you'll need this for configuration)

2. **Install dependencies**
   ```bash
   pip3 install requests
   ```

3. **Configure**
   
   Copy the example configuration and edit it:
   ```bash
   cp config.example.json config.json
   ```
   
   Edit `config.json`:
   ```json
   {
       "git": {
           "repository_url": "https://github.com/username/repo.git",
           "branch": "main",
           "username": "your_username",
           "email": "your@email.com",
           "token": "YOUR_GITHUB_TOKEN"
       },
       "local": {
           "source_dir": "/path/to/notion/export",
           "save_dir": "backup"
       }
   }
   ```

4. **Run backup**
   ```bash
   python3 main.py
   ```

### Configuration

- `git.repository_url`: GitHub repository URL
- `git.token`: GitHub Personal Access Token
- `local.source_dir`: Path to your extracted Notion export directory (from step 1)
- `local.save_dir`: Backup directory name (default: "backup")

### Environment Variables

- `GITHUB_TOKEN`: Override GitHub token
- `LOCAL_SOURCE_DIR`: Override source directory

### File Structure

```
notion-backup/
├── main.py              # Main entry point
├── local_client.py      # Local backup handler
├── git_client.py        # Git operations
├── secret_filter.py     # Secret filtering

├── index_generator.py   # GitHub Pages index
├── config_loader.py     # Configuration loader
├── config.json          # Configuration file
└── README.md           # Documentation
```

### GitHub Pages

The tool automatically generates an `index.html` file for GitHub Pages deployment. Enable Pages in your repository settings to browse your Notion backup online.

---

## 简体中文

简单的 Notion 导出备份工具，支持自动敏感信息过滤和 GitHub Pages 生成。

### 功能特性

- 备份本地 Notion 导出文件到 GitHub
- 自动过滤敏感信息，防止数据泄露
- 生成 index.html 用于 GitHub Pages

- Git 集成，支持 Token 认证

### 快速开始

1. **从 Notion 导出数据**
   
   - 进入你的 Notion 工作区
   - 点击「设置与成员」→「设置」→「导出内容」
   - 选择「HTML」格式和「全部内容」范围
   - 下载并解压导出的 ZIP 文件
   - 记录解压后的文件夹路径（配置时需要用到）

2. **安装依赖**
   ```bash
   pip3 install requests
   ```

3. **配置**
   
   复制示例配置文件并编辑：
   ```bash
   cp config.example.json config.json
   ```
   
   编辑 `config.json`：
   ```json
   {
       "git": {
           "repository_url": "https://github.com/用户名/仓库名.git",
           "branch": "main",
           "username": "你的用户名",
           "email": "你的邮箱@example.com",
           "token": "你的_GITHUB_TOKEN"
       },
       "local": {
           "source_dir": "/Notion导出文件的路径",
           "save_dir": "backup"
       }
   }
   ```

4. **运行备份**
   ```bash
   python3 main.py
   ```

### 配置说明

- `git.repository_url`: GitHub 仓库地址
- `git.token`: GitHub 个人访问令牌
- `local.source_dir`: 解压后的 Notion 导出文件目录路径（步骤 1 中的路径）
- `local.save_dir`: 备份目录名称（默认："backup"）

### 环境变量

- `GITHUB_TOKEN`: 覆盖 GitHub 令牌
- `LOCAL_SOURCE_DIR`: 覆盖源目录路径

### 文件结构

```
notion-backup/
├── main.py              # 主程序入口
├── local_client.py      # 本地备份处理
├── git_client.py        # Git 操作
├── secret_filter.py     # 敏感信息过滤

├── index_generator.py   # GitHub Pages 索引生成
├── config_loader.py     # 配置加载器
├── config.json          # 配置文件
└── README.md           # 说明文档
```

### GitHub Pages

工具会自动生成 `index.html` 文件用于 GitHub Pages 部署。在仓库设置中启用 Pages 功能即可在线浏览你的 Notion 备份。

### 使用流程

1. 从 Notion 手动导出数据
2. 将导出的文件解压到本地目录
3. 在 `config.json` 中设置 `local.source_dir` 为导出目录路径
4. 运行 `python3 main.py`
5. 工具会自动创建备份副本、清理敏感信息、生成索引页面并推送到 GitHub

### 注意事项

- 需要 GitHub Personal Access Token 用于推送
- 原始 Notion 导出文件不会被修改，只在备份副本上进行处理

- 建议使用私有仓库存储敏感内容

---

## 繁體中文

簡單的 Notion 匯出備份工具，支援自動敏感資訊過濾和 GitHub Pages 生成。

### 功能特性

- 備份本地 Notion 匯出檔案到 GitHub
- 自動過濾敏感資訊，防止資料洩露
- 生成 index.html 用於 GitHub Pages
- Git 整合，支援 Token 認證

### 快速開始

1. **從 Notion 匯出資料**
   
   - 進入你的 Notion 工作區
   - 點擊「設定與成員」→「設定」→「匯出內容」
   - 選擇「HTML」格式和「全部內容」範圍
   - 下載並解壓匯出的 ZIP 檔案
   - 記錄解壓後的資料夾路徑（設定時需要用到）

2. **安裝相依套件**
   ```bash
   pip3 install requests
   ```

3. **設定**
   
   複製範例設定檔並編輯：
   ```bash
   cp config.example.json config.json
   ```
   
   編輯 `config.json`：
   ```json
   {
       "git": {
           "repository_url": "https://github.com/使用者名稱/儲存庫名稱.git",
           "branch": "main",
           "username": "你的使用者名稱",
           "email": "你的信箱@example.com",
           "token": "你的_GITHUB_TOKEN"
       },
       "local": {
           "source_dir": "/Notion匯出檔案的路徑",
           "save_dir": "backup"
       }
   }
   ```

4. **執行備份**
   ```bash
   python3 main.py
   ```

### 設定說明

- `git.repository_url`: GitHub 儲存庫位址
- `git.token`: GitHub 個人存取權杖
- `local.source_dir`: 解壓後的 Notion 匯出檔案目錄路徑（步驟 1 中的路徑）
- `local.save_dir`: 備份目錄名稱（預設："backup"）

### 環境變數

- `GITHUB_TOKEN`: 覆蓋 GitHub 權杖
- `LOCAL_SOURCE_DIR`: 覆蓋來源目錄路徑

### 檔案結構

```
notion-backup/
├── main.py              # 主程式入口
├── local_client.py      # 本地備份處理
├── git_client.py        # Git 操作
├── secret_filter.py     # 敏感資訊過濾
├── index_generator.py   # GitHub Pages 索引生成
├── config_loader.py     # 設定載入器
├── config.json          # 設定檔
└── README.md           # 說明文件
```

### GitHub Pages

工具會自動生成 `index.html` 檔案用於 GitHub Pages 部署。在儲存庫設定中啟用 Pages 功能即可線上瀏覽你的 Notion 備份。

### 使用流程

1. 從 Notion 手動匯出資料
2. 將匯出的檔案解壓到本地目錄
3. 在 `config.json` 中設定 `local.source_dir` 為匯出目錄路徑
4. 執行 `python3 main.py`
5. 工具會自動建立備份副本、清理敏感資訊、生成索引頁面並推送到 GitHub

### 注意事項

- 需要 GitHub Personal Access Token 用於推送
- 原始 Notion 匯出檔案不會被修改，只在備份副本上進行處理
- 建議使用私人儲存庫儲存敏感內容

---

## 日本語

NotionエクスポートをGitHubにバックアップする簡単なツール。自動機密情報フィルタリングとGitHub Pages生成機能付き。

### 機能

- ローカルNotionエクスポートをGitHubにバックアップ
- 機密データ漏洩を防ぐ自動機密情報フィルタリング
- GitHub Pages用のindex.html生成
- トークン認証によるGit統合

### クイックスタート

1. **Notionからエクスポート**
   
   - Notionワークスペースに移動
   - 「設定とメンバー」→「設定」→「コンテンツをエクスポート」をクリック
   - 「HTML」形式と「すべて」スコープを選択
   - エクスポートされたZIPファイルをダウンロードして展開
   - 展開されたフォルダのパスを記録（設定で必要）

2. **依存関係のインストール**
   ```bash
   pip3 install requests
   ```

3. **設定**
   
   サンプル設定をコピーして編集：
   ```bash
   cp config.example.json config.json
   ```
   
   `config.json`を編集：
   ```json
   {
       "git": {
           "repository_url": "https://github.com/ユーザー名/リポジトリ名.git",
           "branch": "main",
           "username": "あなたのユーザー名",
           "email": "あなたのメール@example.com",
           "token": "あなたの_GITHUB_TOKEN"
       },
       "local": {
           "source_dir": "/Notionエクスポートファイルのパス",
           "save_dir": "backup"
       }
   }
   ```

4. **バックアップ実行**
   ```bash
   python3 main.py
   ```

### 設定説明

- `git.repository_url`: GitHubリポジトリURL
- `git.token`: GitHub Personal Access Token
- `local.source_dir`: 展開されたNotionエクスポートディレクトリのパス（ステップ1のパス）
- `local.save_dir`: バックアップディレクトリ名（デフォルト："backup"）

### 環境変数

- `GITHUB_TOKEN`: GitHubトークンを上書き
- `LOCAL_SOURCE_DIR`: ソースディレクトリパスを上書き

### ファイル構造

```
notion-backup/
├── main.py              # メインエントリーポイント
├── local_client.py      # ローカルバックアップハンドラー
├── git_client.py        # Git操作
├── secret_filter.py     # 機密情報フィルタリング
├── index_generator.py   # GitHub Pagesインデックス生成
├── config_loader.py     # 設定ローダー
├── config.json          # 設定ファイル
└── README.md           # ドキュメント
```

### GitHub Pages

ツールは自動的にGitHub Pagesデプロイ用の`index.html`ファイルを生成します。リポジトリ設定でPagesを有効にすると、Notionバックアップをオンラインでブラウズできます。

### 使用フロー

1. Notionから手動でデータをエクスポート
2. エクスポートされたファイルをローカルディレクトリに展開
3. `config.json`で`local.source_dir`をエクスポートディレクトリパスに設定
4. `python3 main.py`を実行
5. ツールが自動的にバックアップコピーを作成、機密情報をクリーンアップ、インデックスページを生成してGitHubにプッシュ

### 注意事項

- プッシュにはGitHub Personal Access Tokenが必要
- 元のNotionエクスポートファイルは変更されず、バックアップコピーでのみ処理
- 機密コンテンツにはプライベートリポジトリの使用を推奨

---

## 한국어

자동 기밀 정보 필터링 및 GitHub Pages 생성 기능이 있는 간단한 Notion 내보내기 백업 도구입니다.

### 기능

- 로컬 Notion 내보내기를 GitHub에 백업
- 민감한 데이터 유출을 방지하는 자동 기밀 정보 필터링
- GitHub Pages용 index.html 생성
- 토큰 인증을 통한 Git 통합

### 빠른 시작

1. **Notion에서 내보내기**
   
   - Notion 워크스페이스로 이동
   - "설정 및 멤버" → "설정" → "콘텐츠 내보내기" 클릭
   - "HTML" 형식과 "모든 것" 범위 선택
   - 내보낸 ZIP 파일을 다운로드하고 압축 해제
   - 압축 해제된 폴더 경로 기록 (구성에 필요)

2. **종속성 설치**
   ```bash
   pip3 install requests
   ```

3. **구성**
   
   예제 구성을 복사하고 편집:
   ```bash
   cp config.example.json config.json
   ```
   
   `config.json` 편집:
   ```json
   {
       "git": {
           "repository_url": "https://github.com/사용자명/저장소명.git",
           "branch": "main",
           "username": "당신의_사용자명",
           "email": "당신의이메일@example.com",
           "token": "당신의_GITHUB_TOKEN"
       },
       "local": {
           "source_dir": "/Notion내보내기파일의경로",
           "save_dir": "backup"
       }
   }
   ```

4. **백업 실행**
   ```bash
   python3 main.py
   ```

### 구성 설명

- `git.repository_url`: GitHub 저장소 URL
- `git.token`: GitHub Personal Access Token
- `local.source_dir`: 압축 해제된 Notion 내보내기 디렉토리 경로 (1단계의 경로)
- `local.save_dir`: 백업 디렉토리 이름 (기본값: "backup")

### 환경 변수

- `GITHUB_TOKEN`: GitHub 토큰 재정의
- `LOCAL_SOURCE_DIR`: 소스 디렉토리 경로 재정의

### 파일 구조

```
notion-backup/
├── main.py              # 메인 진입점
├── local_client.py      # 로컬 백업 핸들러
├── git_client.py        # Git 작업
├── secret_filter.py     # 기밀 정보 필터링
├── index_generator.py   # GitHub Pages 인덱스 생성
├── config_loader.py     # 구성 로더
├── config.json          # 구성 파일
└── README.md           # 문서
```

### GitHub Pages

도구는 GitHub Pages 배포용 `index.html` 파일을 자동으로 생성합니다. 저장소 설정에서 Pages를 활성화하면 Notion 백업을 온라인으로 탐색할 수 있습니다.

### 사용 흐름

1. Notion에서 수동으로 데이터 내보내기
2. 내보낸 파일을 로컬 디렉토리에 압축 해제
3. `config.json`에서 `local.source_dir`을 내보내기 디렉토리 경로로 설정
4. `python3 main.py` 실행
5. 도구가 자동으로 백업 사본 생성, 민감한 정보 정리, 인덱스 페이지 생성 및 GitHub에 푸시

### 주의사항

- 푸시에는 GitHub Personal Access Token이 필요
- 원본 Notion 내보내기 파일은 수정되지 않으며 백업 사본에서만 처리
- 민감한 콘텐츠에는 비공개 저장소 사용 권장