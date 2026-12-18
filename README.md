# Claude 盤中哨兵

台股盤中當沖雷達：交易日 09:00 起每分鐘掃一次即時報價，找「洗盤後再次轉強」的波段，發 Telegram 通知。

- 程式：`monitor.py`（12/18 從 dutylife/realtime 搬過來；原本的 GPT 版 bot.py、run_loop.py、CircleCI 叫醒設定已拿掉）
- 排程：`.github/workflows/main.yml`，**目前是關的**，要開再開
- 金鑰放在 GitHub Secrets：`TELEGRAM_BOT_TOKEN`（機器人）、`TELEGRAM_CHAT_ID`（要發到哪個聊天／群組，多個用逗號隔開）
- 手動執行時勾「只發測試訊息」，只會發一則訊息確認設定
- 公開 repo 的 Actions 不收費；改成私人就會自動停跑（一天約 280 分鐘，私人 repo 的免費額度不夠）
