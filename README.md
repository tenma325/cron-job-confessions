# Cron Job Confessions: A 140-Character One-Line Excuse

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/tenma325/cron-job-confessions/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/tenma325/cron-job-confessions/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

Bounty: https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d

**Entry:** Sorry - my cron job thought monthly meant every minute with confidence, so it sent 43,200 reminders and one apology.

## About this entry

このエントリーは、月に一度のはずの cron ジョブが
毎分発火してしまったときの言い訳を、140字以内に
収めた一行です。「monthly」を自信満々に
「毎分」と読み替えた、という誤読の置き方と、
43,200回という一月分の毎分発火の数字が
事故の規模を一目で伝えます。最後に謝罪が
たった一つ、という比率の落差も狙いました。

## 43,200 という数字について

30日 × 24時間 × 60分 = 43,200回。月に一度の
はずの通知が毎分届いたら、受信箱はまさに
この数だけ埋まります。具体的な数字を置くことで、
言い訳が抽象的な反省ではなく、現場の
惨状として読めるようにしています。

## 実行方法

```bash
python3 main.py  # /output/entry.txt にエントリーを書き出します
```

プログラムは、140字以内であること、一行であること、43,200回という数字と自信満々な誤読の表現が残っていることを確かめてから書き出します。

MIT licensed.
