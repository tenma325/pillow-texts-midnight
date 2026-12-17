"""真夜中に枕が持ち主へ送る最初で最後のメッセージの一文。

毎晩よだれを受け止め、チェーンソーのような
いびきに耐え、朝には首の痛みの犯人にされる。
枕の言い分を140字以内の一行にまとめ、
最後がピリオドで終わることを確かめてから
書き出すプログラムである。不満の列挙が
三つ並んだところで「失礼じゃない？」と
畳みかけるリズムを意識して構成した、
真夜中の小さな反乱の記録でもある。
"""

from pathlib import Path

ENTRY = "You drool on me nightly, snore like a chainsaw in a pillow fight, then blame me for the neck pain - rude."


def grievance_list_label(text: str) -> str:
    """Return a label grouping the pillow's three grievances.

    The line stacks drool, snoring and blame in that order,
    and this helper names the stack so a rewrite that drops
    one grievance changes the label immediately.
    """
    lowered = text.lower()
    found = [w for w in ("drool", "snore", "blame") if w in lowered]
    return f"grievances-{len(found)}"


def midnight_voice_note(text: str = ENTRY) -> str:
    """Return why the message only works at midnight.

    A pillow complaining at noon would be furniture; at
    midnight it is a witness finally texting back, and
    this note records that timing as part of the joke.
    """
    if text.rstrip().endswith("rude."):
        return "midnight-verdict-delivered"
    return "midnight-verdict-pending"


def within_cap(text: str = ENTRY) -> bool:
    """Return True when the text fits the cap and ends right.

    The brief asks for at most 140 characters and a line
    that finishes with a period, so both conditions are
    checked together before the entry is written out.
    """
    return len(text) <= 140 and text.endswith(".") and "\n" not in text


def fluff_witness_note() -> str:
    """Return what the fluff inside the pillow remembers.

    The filling has absorbed every dream, drool and
    deadline panic for years, and this note gives that
    silent witness one line of testimony of its own.
    """
    return "The fluff remembers everything, including the 3 a.m. worries."


def soft_revenge_note() -> str:
    """Return a short note on the pillow's soft revenge.

    The pillow cannot leave, lock a door or raise its
    voice, so a single rude verdict at midnight is the
    only revenge available to something made of foam.
    """
    return "Foam cannot slam doors; it sends one rude text instead."


def main() -> None:
    assert within_cap()
    assert grievance_list_label(ENTRY) == "grievances-3"
    assert midnight_voice_note() == "midnight-verdict-delivered"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {grievance_list_label(ENTRY)})")
    print(soft_revenge_note())


if __name__ == "__main__":
    main()
