"""月に一度のはずが毎分発火した cron ジョブの告白の一文。

スケジューラの設定を「monthly」と書いたつもりが、
ジョブ本人は自信満々に「毎分」と読み替えて、
43,200回ものリマインダを送り続けた。
このプログラムは、その言い訳を140字以内に
収め、一行であることと文字数を確かめてから
書き出す。数字の大きさが事故の規模を物語り、
最後に謝罪が一つだけ届くという落差で
笑いを取る構成にした記録である。
"""

from pathlib import Path

ENTRY = "Sorry - my cron job thought monthly meant every minute with confidence, so it sent 43,200 reminders and one apology."


def blast_radius_label(text: str) -> str:
    """Return a label for how many reminders escaped.

    The comedy scales with the damage, so this helper pulls
    the reminder count out of the line and names the blast
    radius, which a monthly schedule should never have had.
    """
    if "43,200" in text:
        return "blast-43200-reminders"
    return "blast-unlabelled"


def schedule_misread_note(text: str = ENTRY) -> str:
    """Return how the schedule word was misread.

    The whole accident rests on one confident misreading of
    the word monthly, and this note records that the job
    never doubted itself while firing every single minute.
    """
    if "every minute with confidence" in text:
        return "misread-confidently"
    return "misread-plainly"


def within_cap(text: str = ENTRY) -> bool:
    """Return True when the confession fits the 140 cap.

    The bounty caps the line at 140 characters, so the
    check enforces that cap and the single-line shape
    before anything is written to the output file.
    """
    return len(text) <= 140 and "\n" not in text


def inbox_witness_note() -> str:
    """Return what the inbox saw during the firing storm.

    The inbox is the only true witness to a month of
    every-minute reminders, and this note keeps its
    perspective next to the confession itself.
    """
    return "The inbox filed the complaint; the cron job filed one apology."


def apology_ratio_note() -> str:
    """Return a short note on the apology ratio.

    Forty-three thousand reminders against exactly one
    apology is the quiet second joke in the line, and
    this note keeps that ratio visible in the output.
    """
    return "43,200 reminders, one apology: the ratio is the confession."


def main() -> None:
    assert within_cap()
    assert blast_radius_label(ENTRY) == "blast-43200-reminders"
    assert schedule_misread_note() == "misread-confidently"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {blast_radius_label(ENTRY)})")
    print(apology_ratio_note())


if __name__ == "__main__":
    main()
