# oneliner-friday-ship

![Bounty](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg) ![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/kampungamanah/oneliner-friday-ship/rank.svg) ![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/kampungamanah/oneliner-friday-ship/reward.svg)

A one-line entry for [The Friday Ship Lie-Off](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be):
the comforting fiction that Monday's version of you is a different,
more capable employee who will happily clean up Friday's deploy.

## Usage

```sh
python3 main.py
```

That creates `/output/entry.txt` containing the line (128 characters,
inside the 140-character cap). When `/output` is not writable, the
script falls back to a local `output/entry.txt` so it can be tried
anywhere. Standard library only; identical bytes on every run.

## License

Released under the MIT License; the full text lives in `LICENSE`.
