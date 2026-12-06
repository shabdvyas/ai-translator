# ai-translator

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

A dictionary-based multi-language translator in pure Python. Translates common words and phrases between English, Hindi (Roman), Spanish, French and German using built-in phrase tables with longest-phrase matching, so multi-word expressions like "good morning" translate correctly.

## Features

- 5 languages: English, Hindi (Roman), Spanish, French, German
- Longest-phrase matching — "how are you" translates as one expression
- 40+ everyday words and 10 common phrases built in
- Unknown words are kept as-is and reported, so nothing is silently lost
- Demo mode shows one sentence in all languages at once
- No external libraries or API keys required

## How to run

Requires Python 3.10 or newer.

```
git clone https://github.com/shabdvyas/ai-translator.git
cd ai-translator
python ai_translator.py --demo
python ai_translator.py --to hi "good morning friend"
python ai_translator.py --to es "thank you"
python ai_translator.py --list
```

## Example output

```
EN : good morning friend
HI : Suprabhat dost
```

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
