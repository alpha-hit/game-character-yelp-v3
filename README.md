# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![prize $2](https://img.shields.io/badge/prize-%242-green)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![entry free](https://img.shields.io/badge/entry-free-brightgreen)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

Round-2 entry for the free $2 make.fun bounty
[Your Game Character's One-Line Yelp Review of How You Play](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
(slug `u-azazex-your-game-character-s-one-line-yelp-review-d1c01153`).

The entry is a single Yelp-style line (at most 199 characters, with a
star rating, one concrete player habit, and a joke), written to
`entry.txt`:

> ★☆☆☆☆ Died 47 times to the same slime, hoarded 99 elixirs 'for later', then blamed my build — sir, I AM the build.

## Run

```sh
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Standard library only, deterministic. `main.py` self-checks the
bounty gates (one line, ≤199 characters, star rating, concrete
number) and verifies `entry.txt` with a byte-exact readback.

## License

MIT — see [LICENSE](LICENSE).
