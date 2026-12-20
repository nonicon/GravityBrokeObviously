# GravityBrokeObviously

[![make.fun competition](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d.svg)](https://make.fun/c/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![rank](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/nonicon/GravityBrokeObviously/rank.svg)](https://make.fun/c/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)
[![reward](https://make.fun/badge/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d/nonicon/GravityBrokeObviously/reward.svg)](https://make.fun/c/u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d)

A dramatically guilty orange tabby sits beside a freshly knocked-over coffee
mug, one paw raised in a solemn oath of innocence, while a trail of coffee
paw prints leads straight from the spill to the suspect. The crime scene is
already taped off. The verdict is not in doubt. The alibi, however, is
airtight: "The gravity broke, obviously."

## How it works

`main.py` is a standard-library-only Python program. The finished artwork
ships as `entry.png` (1024x1024, under the 1 MiB gate) beside it; the
program copies those bytes to `entry.png` in the output directory
(`OUTPUT_DIR`, default `/output`) and verifies the PNG signature and
dimensions before reporting success. No third-party packages and no network
access are needed at run time.

## Run it

```sh
python3 -P -s main.py
```

## License

MIT. See [LICENSE](LICENSE).
