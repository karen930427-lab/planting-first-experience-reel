# 種植初體驗 Reel 專案

此專案用於將基本的種植初體驗影片（兩支來源片段），透過 Python 的 `moviepy` 庫進行自動化剪輯，產生符合社群平台（如 Facebook Reels/IG Reels）的 9:16 規格之影片。

## 環境依賴
需要安裝以下 Python 庫：
```bash
pip install moviepy Pillow yt-dlp
```

## 功能簡介
- 自動縮放原影片為 1080x1920，上下加上黑邊填滿畫面。
- 將兩支指定的影片按照順序合併 (concatenate)。
- 從網路自動抓取一段無版權的輕快音樂作為背景音樂 (BGM)。
- 使用 Pillow 製作高品質之「種植初體驗」白字黑邊字首，並覆蓋於畫面的右上角。
- 自動淡出背景音樂防斷音，並消音原始影片之雜訊。

## 執行方法
在資料夾中執行：
```bash
python main.py
```
執行結束後將會在此目錄中看到 `output_reel.mp4`。
