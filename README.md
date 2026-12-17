# 凋零花園

魔王穿過十一章仙女花園，一路吞噬、融合能力，迎戰終焉之力。瀏覽器就能玩，也可以加到手機主畫面當 App 用。

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `index.html` | 遊戲本體 |
| `manifest.webmanifest` | App 名稱、圖示、全螢幕設定 |
| `sw.js` | 離線快取，玩過一次後沒網路也能開 |
| `icons/` | App 圖示 |

## 用 GitHub Pages 放上網

1. 把這些檔案推送到 GitHub。
2. 到倉庫的 Settings → Pages，Source 選 `Deploy from a branch`，分支選 `main`、資料夾選 `/ (root)`，按 Save。
3. 一兩分鐘後網址會出現在同一頁，格式是 `https://<帳號>.github.io/<倉庫名>/`。

## 加到手機主畫面

- **iPhone / iPad（Safari）**：打開網址 → 分享按鈕 → 「加入主畫面」。
- **Android（Chrome）**：打開網址 → 右上角選單 → 「安裝應用程式」或「加到主畫面」。

加到主畫面後會用全螢幕開啟；第一次開過之後，沒有網路也能玩。

## 更新版本

改了 `index.html` 後，把 `sw.js` 裡的 `CACHE = 'garden-v1'` 改成新的版本號（例如 `garden-v2`），玩家下次開啟就會拿到新版。
