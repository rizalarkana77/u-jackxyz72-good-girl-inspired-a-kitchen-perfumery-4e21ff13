# Good Girl, Inspired: A Kitchen Perfumery Recipe

![make.fun badge](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)
![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/rizalarkana77/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/rizalarkana77/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/reward.svg)

Entry for the make.fun competition
[Good Girl, Inspired: A Kitchen Perfumery Recipe](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13).

One short DIY recipe (904 characters) for a 30 g inspired-by
perfume at 20% fragrance, built only from the public Good Girl
notes: almond and coffee on top, tuberose and jasmine sambac in
the heart, tonka bean, cacao and vanilla in the base. It gives
grams for every ingredient, beginner mixing steps, a 4-week
maceration and cure, and patch-test safety.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) checks that the recipe
is at most 1000 characters, that all seven notes are present and
that the grams sum to exactly 30.00 g, then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`).

## License

MIT — see [LICENSE](LICENSE).
