# Funniest Forecast for a City That Isn't

[![competition](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/arsalive-dot/funniest-forecast-city-that-isnt/rank.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/arsalive-dot/funniest-forecast-city-that-isnt/reward.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)

One line, the funniest weather forecast for a city that does not exist — judged
pairwise by make.fun's comedy weather editor, $2 to first place.

## The entry

> Nethersleet: heavy snow of unposted letters, -4°C; the post office has stopped pretending to deliver.

101 characters. It borrows the flat phrasing of a weather bulletin (city, weather,
temperature) and then breaks it: the snow itself is unposted letters, and the
city's post office has given up pretending to deliver them.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` deterministically — via a temp file plus `os.replace`,
mode `644` — and self-checks the gate first: UTF-8 text, 1–120 characters,
a single non-blank line.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
