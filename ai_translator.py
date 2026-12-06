#!/usr/bin/env python3
"""
AI Translator
-------------
A dictionary-based multi-language translator in pure Python. Translates
common words and phrases between English, Hindi (Roman), Spanish, French
and German using built-in phrase tables, with longest-phrase matching so
multi-word expressions translate correctly. Unknown words are kept as-is
and marked, so you always know what was translated.

Usage:
    python ai_translator.py --demo                      # demo translations
    python ai_translator.py --to hi "good morning"      # English -> Hindi
    python ai_translator.py --to es "thank you friend"  # English -> Spanish
    python ai_translator.py --list                      # list languages
"""

import argparse
import re

LANGUAGES = {
    "en": "English",
    "hi": "Hindi (Roman)",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
}

# English phrase -> {lang: translation}
PHRASES = {
    "good morning": {"hi": "suprabhat", "es": "buenos días", "fr": "bonjour", "de": "guten Morgen"},
    "good night": {"hi": "shubh ratri", "es": "buenas noches", "fr": "bonne nuit", "de": "gute Nacht"},
    "thank you": {"hi": "dhanyavaad", "es": "gracias", "fr": "merci", "de": "danke"},
    "how are you": {"hi": "aap kaise hain", "es": "¿cómo estás?", "fr": "comment allez-vous ?", "de": "wie geht es dir?"},
    "my name is": {"hi": "mera naam hai", "es": "mi nombre es", "fr": "je m'appelle", "de": "mein Name ist"},
    "i love you": {"hi": "main tumse pyaar karta hun", "es": "te quiero", "fr": "je t'aime", "de": "ich liebe dich"},
    "see you later": {"hi": "phir milenge", "es": "hasta luego", "fr": "à plus tard", "de": "bis später"},
    "good luck": {"hi": "shubhkamnayein", "es": "buena suerte", "fr": "bonne chance", "de": "viel Glück"},
    "happy birthday": {"hi": "janamdin mubarak", "es": "feliz cumpleaños", "fr": "joyeux anniversaire", "de": "alles Gute zum Geburtstag"},
    "what is your name": {"hi": "aapka naam kya hai", "es": "¿cuál es tu nombre?", "fr": "comment vous appelez-vous ?", "de": "wie heißt du?"},
}

WORDS = {
    "hello": {"hi": "namaste", "es": "hola", "fr": "bonjour", "de": "hallo"},
    "hi": {"hi": "namaste", "es": "hola", "fr": "salut", "de": "hallo"},
    "bye": {"hi": "alvida", "es": "adiós", "fr": "au revoir", "de": "tschüss"},
    "yes": {"hi": "haan", "es": "sí", "fr": "oui", "de": "ja"},
    "no": {"hi": "nahi", "es": "no", "fr": "non", "de": "nein"},
    "friend": {"hi": "dost", "es": "amigo", "fr": "ami", "de": "Freund"},
    "water": {"hi": "paani", "es": "agua", "fr": "eau", "de": "Wasser"},
    "food": {"hi": "khaana", "es": "comida", "fr": "nourriture", "de": "Essen"},
    "house": {"hi": "ghar", "es": "casa", "fr": "maison", "de": "Haus"},
    "school": {"hi": "vidyalaya", "es": "escuela", "fr": "école", "de": "Schule"},
    "book": {"hi": "kitaab", "es": "libro", "fr": "livre", "de": "Buch"},
    "love": {"hi": "pyaar", "es": "amor", "fr": "amour", "de": "Liebe"},
    "happy": {"hi": "khush", "es": "feliz", "fr": "heureux", "de": "glücklich"},
    "good": {"hi": "accha", "es": "bueno", "fr": "bon", "de": "gut"},
    "bad": {"hi": "bura", "es": "malo", "fr": "mauvais", "de": "schlecht"},
    "big": {"hi": "bada", "es": "grande", "fr": "grand", "de": "groß"},
    "small": {"hi": "chota", "es": "pequeño", "fr": "petit", "de": "klein"},
    "cat": {"hi": "billi", "es": "gato", "fr": "chat", "de": "Katze"},
    "dog": {"hi": "kutta", "es": "perro", "fr": "chien", "de": "Hund"},
    "sun": {"hi": "suraj", "es": "sol", "fr": "soleil", "de": "Sonne"},
    "moon": {"hi": "chaand", "es": "luna", "fr": "lune", "de": "Mond"},
    "computer": {"hi": "computer", "es": "ordenador", "fr": "ordinateur", "de": "Computer"},
    "student": {"hi": "vidyarthi", "es": "estudiante", "fr": "étudiant", "de": "Student"},
    "teacher": {"hi": "shikshak", "es": "profesor", "fr": "professeur", "de": "Lehrer"},
    "time": {"hi": "samay", "es": "tiempo", "fr": "temps", "de": "Zeit"},
    "money": {"hi": "paisa", "es": "dinero", "fr": "argent", "de": "Geld"},
    "please": {"hi": "kripya", "es": "por favor", "fr": "s'il vous plaît", "de": "bitte"},
    "sorry": {"hi": "maaf kijiye", "es": "lo siento", "fr": "désolé", "de": "Entschuldigung"},
    "welcome": {"hi": "swagat hai", "es": "bienvenido", "fr": "bienvenue", "de": "willkommen"},
    "today": {"hi": "aaj", "es": "hoy", "fr": "aujourd'hui", "de": "heute"},
    "tomorrow": {"hi": "kal", "es": "mañana", "fr": "demain", "de": "morgen"},
    "i": {"hi": "main", "es": "yo", "fr": "je", "de": "ich"},
    "you": {"hi": "aap", "es": "tú", "fr": "vous", "de": "du"},
    "my": {"hi": "mera", "es": "mi", "fr": "mon", "de": "mein"},
    "is": {"hi": "hai", "es": "es", "fr": "est", "de": "ist"},
    "and": {"hi": "aur", "es": "y", "fr": "et", "de": "und"},
    "the": {"hi": "", "es": "el", "fr": "le", "de": "der"},
    "a": {"hi": "ek", "es": "un", "fr": "un", "de": "ein"},
}


def translate(text, target):
    if target == "en":
        return text, []
    lower = text.lower()
    unknown = []

    # Longest-phrase matching first
    result = lower
    placeholders = {}
    for i, (phrase, table) in enumerate(sorted(PHRASES.items(), key=lambda x: -len(x[0]))):
        if phrase in result and target in table:
            key = f"\x00{i}\x00"
            placeholders[key] = table[target]
            result = result.replace(phrase, key)

    # Word-by-word translation
    def swap(match):
        word = match.group(0)
        entry = WORDS.get(word)
        if entry and target in entry:
            return entry[target]
        unknown.append(word)
        return word

    result = re.sub(r"[a-z']+", swap, result)

    for key, value in placeholders.items():
        result = result.replace(key, value)

    result = re.sub(r"\s+", " ", result).strip()
    if result:
        result = result[0].upper() + result[1:]
    return result, unknown


def demo():
    samples = ["good morning friend", "thank you", "hello, how are you", "my name is Shabd", "good luck student"]
    print("=" * 60)
    print("AI TRANSLATOR — DEMO")
    print("=" * 60)
    for text in samples:
        print(f"\nEN: {text}")
        for code in ["hi", "es", "fr", "de"]:
            translated, _ = translate(text, code)
            print(f"  {code.upper()}: {translated}")


def main():
    parser = argparse.ArgumentParser(description="Dictionary-based translator in pure Python")
    parser.add_argument("text", nargs="*", help="text to translate (English)")
    parser.add_argument("--to", default="hi", choices=list(LANGUAGES), help="target language code")
    parser.add_argument("--list", action="store_true", help="list supported languages")
    parser.add_argument("--demo", action="store_true", help="show demo translations")
    args = parser.parse_args()

    if args.list:
        for code, name in LANGUAGES.items():
            print(f"  {code} — {name}")
    elif args.demo:
        demo()
    elif args.text:
        text = " ".join(args.text)
        translated, unknown = translate(text, args.to)
        print(f"EN : {text}")
        print(f"{args.to.upper()} : {translated}")
        if unknown:
            print(f"(kept as-is: {', '.join(sorted(set(unknown)))})")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
