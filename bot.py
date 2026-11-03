def send_telegram(message):
    """關閉連結預覽；所有目標發送成功才回傳 True。"""
    url = f'https://api.telegram.org/bot{TOKEN}/sendMessage'
    all_ok = True
    sent_any_target = False

    for chat_id in CHAT_IDS:
        chat_id = chat_id.strip()
        if not chat_id:
            continue

        sent_any_target = True

        payload = {
            'chat_id': chat_id,
            'text': message,
            'parse_mode': 'HTML',
            'link_preview_options': json.dumps({
                'is_disabled': True
            }),
        }

        try:
            resp = requests.post(url, data=payload, timeout=10)

            if resp.status_code == 200:
                print("✅ Telegram發送成功")
            else:
                print(f"❌ Telegram發送失敗，狀態碼：{resp.status_code}")
                all_ok = False

        except Exception as e:
            print(f"❌ Telegram發送失敗：{type(e).__name__}")
            all_ok = False

    if not sent_any_target:
        print("❌ 沒有設定有效的 TELEGRAM_CHAT_ID")
        return False

    return all_ok
