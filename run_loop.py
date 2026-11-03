def send(q, m, selected, state):
    severity, label, key = selected

    # 法人資料尚未準備完成，不發報。
    if not CHIP_READY.is_set():
        return False

    chip_ok, net = bot.chip_check(q['code'], q['suffix'])

    # 必須確認法人淨買超；查不到、零買超、賣超都不發報。
    if chip_ok is not True or net is None:
        return False

    if not math.isfinite(net) or net <= 0:
        return False

    # 過期報價不發報。
    if any(
        (now() - q[t]).total_seconds() > MAX_AGE
        for t in ('quote_at', 'trade_at')
    ):
        return False

    code = q['code']
    name = html.escape(bot.WATCH_STOCKS[code])
    extra = ''

    if severity == 3:
        extra += (
            f"\n ↳ 量能倍數：{m['relative']:.1f}x"
            "；量價無法判定大戶買賣方向"
        )

    extra += (
        f"\n ↳ 🏦 法人近{bot.CHIP_LOOKBACK_DAYS}日"
        f"(外資+投信)：{net:+,.0f}張"
    )

    if not m['baseline_ready']:
        extra += (
            '\n ↳ 均量準備中：採原版保守預設門檻，'
            '暫停異常量能策略'
        )

    if state.get(code) and severity == 1:
        extra += f"\n ↳ 新波段：先前回檔{m['pullback']:.1f}pp"

    message = (
        f'🤖 <b>GPT｜MIS報價</b>\n'
        f'<a href="https://www.cmoney.tw/finance/{code}/stockmainkline">'
        f'{code} {name}</a> {label}\n'
        f" ↳ 現價：<code>{q['price']:.2f}元</code>"
        f"｜昨收漲跌：<code>{m['pct_prev']:+.2f}%</code>\n"
        f" ↳ 較開盤：<code>{m['pct_open']:+.2f}%</code>"
        f"（原策略判斷基準）\n"
        f" ↳ 盤中量：{q['lots']:,.0f}張"
        f"｜估算金額：{m['amount']:.2f}億\n"
        f" ↳ 報價：{q['quote_at']:%H:%M:%S}"
        f"｜成交：{q['trade_at']:%H:%M:%S}\n"
        f" ↳ 發送：{now():%H:%M:%S}{extra}"
    )

    if bot.send_telegram(message):
        state[code] = {
            'severity': severity,
            'wave_trough_key': key,
        }
        bot.save_alert_state(bot.ALERT_STATE_PATH, state)
        return True

    return False
