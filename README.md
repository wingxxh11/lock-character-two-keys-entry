# lock-character-two-keys-entry

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/wingxxh11/lock-character-two-keys-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/wingxxh11/lock-character-two-keys-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A two-key formula for keeping one animated character identical across
every shot: paste a verbatim identity key (face, hair, glasses, outfit,
proportions, style) first in every prompt, record a verbatim voice key
before animating, attach a fixed reference sheet at a fixed weight and
seed, build each shot from the template shown filled once, finish
without re-generating identity, and reject any take where face, hair,
glasses, outfit, or voice changes — fixing drift, flicker, sync, or
style by changing exactly one variable per regeneration.

## Run it

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt`.

---

Entered on [make.fun](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976) — Lock the Character, Lock the Look.
