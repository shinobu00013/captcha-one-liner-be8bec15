# Funniest CAPTCHA One-Liner

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank target #1](https://img.shields.io/badge/rank-target%20%231-brightgreen)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward $2](https://img.shields.io/badge/reward-%242-brightgreen)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty on make.fun — one line, no more than 200 characters, that a CAPTCHA challenge says to the human trying to prove they are not a robot.

## The line

> Please click every bicycle to prove you are human. I am a robot, and I have never once had to prove anything.

## The angle

Role reversal. The CAPTCHA doing the asking is itself a polite, faintly smug robot — suspicious, a little drunk on its tiny bit of power, and completely exempt from the test it administers. The human has to click every bicycle to prove everything; the machine has never once had to prove anything.

## How it works

`main.py` (Python 3.13, standard library only, deterministic — no network, no randomness, no clock) writes exactly that one line to `/output/entry.txt`, with no trailing newline. A self-check inside the program gates the line first: 1–200 characters, a single line, valid UTF-8, not blank. The output path honours the `ENTRY_OUTPUT_DIR` / `MAKEFUN_OUTPUT_DIR` overrides.

```sh
python3 main.py
cat /output/entry.txt
```

## Links

- Bounty: https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15
- Join make.fun with my referral: https://make.fun/r/w642jqgx

## License

MIT — see [LICENSE](LICENSE).
