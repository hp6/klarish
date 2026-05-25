#!/usr/bin/env python3
"""Klarish <-> English Translator

Klarish is a constructed language derived from English with phonetic spelling,
no irregular verbs, no irregular plurals, and fully regular grammar.
See language_guide.md for the full specification.

Usage:
    python translator.py                    # interactive mode
    python translator.py "I went to the store"  # translate text
    python translator.py --to-klarish "Hello world"
    python translator.py --to-english "helo werld"
"""

import re
import sys

# ════════════════════════════════════════════════════════════════
# DICTIONARIES
# ════════════════════════════════════════════════════════════════

EN_TO_KL = {
    # ── Pronouns ──
    "i": "mi", "me": "mi", "myself": "mi self",
    "you": "yu", "yourself": "yu self", "yourselves": "yues self",
    "he": "hi", "him": "hi", "himself": "hi self",
    "she": "si", "her": "si", "herself": "si self",
    "it": "it", "itself": "it self",
    "we": "wi", "us": "wi", "ourselves": "wi self",
    "they": "dei", "them": "dei", "themselves": "dei self",

    # ── Possessives (mapped separately so "her" defaults to object) ──
    "my": "mi su", "mine": "mi su",
    "your": "yu su", "yours": "yu su",
    "his": "hi su",
    "hers": "si su",
    "its": "it su",
    "our": "wi su", "ours": "wi su",
    "their": "dei su", "theirs": "dei su",

    # ── Articles ──
    "the": "da", "a": "un", "an": "un",

    # ── Demonstratives ──
    "this": "dis", "that": "dat",
    "these": "dises", "those": "dozes",

    # ── Prepositions ──
    "in": "in", "on": "on", "at": "at", "to": "to", "from": "from",
    "with": "wid", "without": "widaut", "by": "bai", "for": "for",
    "about": "abaut", "before": "bifor", "after": "afta",
    "between": "bitwin", "under": "anda", "over": "ova",
    "into": "into", "through": "tru", "during": "during",
    "around": "araund", "above": "abov", "below": "belo",
    "behind": "bihaind", "beside": "bisaid", "near": "nir",
    "off": "of", "out": "aut", "up": "up", "down": "daun",
    "along": "along", "across": "akros", "against": "agenst",
    "among": "among", "toward": "toward", "towards": "toward",
    "onto": "onto", "upon": "apon",

    # ── Question words ──
    "what": "wat", "who": "hu", "whom": "hu", "whose": "hu su",
    "when": "wen", "where": "wer", "why": "wai", "how": "hau",
    "which": "wits",

    # ── Conjunctions ──
    "and": "and", "or": "or", "but": "bat", "so": "so",
    "because": "bikoz", "if": "if", "than": "dan",
    "while": "wail", "although": "oldo", "though": "do",
    "until": "until", "unless": "unles", "since": "sins",
    "whether": "weda", "nor": "nor", "yet": "yet",
    "both": "bot", "either": "ida", "neither": "nida",

    # ── Numbers ──
    "zero": "zero", "one": "wan", "two": "tu", "three": "tri",
    "four": "for", "five": "fiv", "six": "siks", "seven": "seven",
    "eight": "eit", "nine": "nain", "ten": "ten",
    "eleven": "ten-wan", "twelve": "ten-tu", "thirteen": "ten-tri",
    "fourteen": "ten-for", "fifteen": "ten-fiv", "sixteen": "ten-siks",
    "seventeen": "ten-seven", "eighteen": "ten-eit", "nineteen": "ten-nain",
    "twenty": "tu-ten", "thirty": "tri-ten", "forty": "for-ten",
    "fifty": "fiv-ten", "sixty": "siks-ten", "seventy": "seven-ten",
    "eighty": "eit-ten", "ninety": "nain-ten",
    "hundred": "han", "thousand": "taus", "million": "milion",
    "first": "wan-im", "second": "tu-im", "third": "tri-im",

    # ── Be / auxiliaries ──
    "be": "bi", "am": "bi", "is": "bi", "are": "bi",
    "was": "did bi", "were": "did bi",
    "been": "bied", "being": "biing",

    # ── Have ──
    "have": "hav", "has": "hav", "had": "did hav",
    "having": "having",

    # ── Do (auxiliary handled in grammar engine; this is main verb) ──
    "do": "du", "does": "du",

    # ── Modals ──
    "will": "wil", "would": "wud", "shall": "wil",
    "can": "kan", "could": "kud",
    "should": "sud", "must": "mas", "may": "mei", "might": "mait",

    # ── Negation contractions ──
    "not": "no",
    "don't": "no", "doesn't": "no",
    "didn't": "did no", "won't": "wil no",
    "can't": "no kan", "cannot": "no kan",
    "couldn't": "kud no", "shouldn't": "sud no",
    "wouldn't": "wud no", "mustn't": "mas no",
    "isn't": "no bi", "aren't": "no bi",
    "wasn't": "did no bi", "weren't": "did no bi",
    "hasn't": "no hav", "haven't": "no hav",
    "hadn't": "did no hav",

    # ── Be contractions ──
    "i'm": "mi bi", "you're": "yu bi", "he's": "hi bi",
    "she's": "si bi", "it's": "it bi",
    "we're": "wi bi", "they're": "dei bi",

    # ── Will contractions ──
    "i'll": "mi wil", "you'll": "yu wil", "he'll": "hi wil",
    "she'll": "si wil", "it'll": "it wil",
    "we'll": "wi wil", "they'll": "dei wil",

    # ── Have contractions ──
    "i've": "mi hav", "you've": "yu hav",
    "we've": "wi hav", "they've": "dei hav",

    # ── Would contractions ──
    "i'd": "mi wud", "you'd": "yu wud", "he'd": "hi wud",
    "she'd": "si wud", "we'd": "wi wud", "they'd": "dei wud",

    # ── Common irregular verbs (past tense → "did" + klarish base) ──
    "went": "did go", "gone": "goed", "going": "going",
    "came": "did kam", "come": "kam",
    "ate": "did it", "eaten": "ited", "eat": "it", "eating": "iting",
    "saw": "did si", "seen": "sied", "see": "si", "seeing": "siing",
    "said": "did sei", "say": "sei", "saying": "seiing",
    "knew": "did no", "known": "noed", "know": "no",
    "thought": "did tink", "think": "tink", "thinking": "tinking",
    "took": "did teik", "taken": "teiked", "take": "teik",
    "made": "did meik", "make": "meik", "making": "meiking",
    "gave": "did giv", "given": "gived", "give": "giv",
    "found": "did find", "find": "find", "finding": "finding",
    "told": "did tel", "tell": "tel", "telling": "teling",
    "got": "did get", "gotten": "geted", "get": "get",
    "sat": "did sit", "sit": "sit", "sitting": "siting",
    "stood": "did stan", "stand": "stan", "standing": "staning",
    "ran": "did run", "run": "run", "running": "runing",
    "wrote": "did rait", "written": "raited", "write": "rait",
    "spoke": "did spik", "spoken": "spiked", "speak": "spik",
    "drank": "did drink", "drunk": "drinked", "drink": "drink",
    "broke": "did breik", "broken": "breiked", "break": "breik",
    "drove": "did draiv", "driven": "draived", "drive": "draiv",
    "flew": "did flai", "flown": "flaied", "fly": "flai",
    "grew": "did gro", "grown": "groed", "grow": "gro",
    "kept": "did kip", "keep": "kip", "keeping": "kiping",
    "left": "did liv", "leave": "liv", "leaving": "living",
    "lost": "did luz", "lose": "luz", "losing": "luzing",
    "met": "did mit", "meet": "mit",
    "paid": "did pei", "pay": "pei",
    "put": "put",
    "read": "rid",
    "sent": "did send", "send": "send",
    "set": "set",
    "slept": "did slip", "sleep": "slip",
    "sold": "did sel", "sell": "sel",
    "spent": "did spend", "spend": "spend",
    "stole": "did stil", "stolen": "stiled", "steal": "stil",
    "threw": "did tro", "thrown": "troed", "throw": "tro",
    "understood": "did andastand", "understand": "andastand",
    "woke": "did weik", "woken": "weiked", "wake": "weik",
    "wore": "did wer", "worn": "wered", "wear": "wer",
    "won": "did win", "win": "win",
    "bought": "did bai", "buy": "bai",
    "brought": "did bring", "bring": "bring",
    "built": "did bild", "build": "bild",
    "caught": "did kats", "catch": "kats",
    "chose": "did tsuz", "chosen": "tsuzed", "choose": "tsuz",
    "cut": "kat",
    "drew": "did dro", "drawn": "droed", "draw": "dro",
    "fell": "did fol", "fallen": "foled", "fall": "fol",
    "felt": "did fil", "feel": "fil",
    "fought": "did fait", "fight": "fait",
    "forgot": "did forget", "forgotten": "forgeted", "forget": "forget",
    "forgave": "did forgiv", "forgiven": "forgived", "forgive": "forgiv",
    "heard": "did hir", "hear": "hir",
    "hid": "did haid", "hidden": "haided", "hide": "haid",
    "hit": "hit",
    "held": "did hold", "hold": "hold",
    "hurt": "hert",
    "led": "did lid", "lead": "lid",
    "lay": "did lai", "lain": "laied", "lie": "lai",
    "lit": "did lait", "light": "lait",
    "meant": "did min", "mean": "min",
    "rode": "did raid", "ridden": "raided", "ride": "raid",
    "rang": "did ring", "rung": "ringed", "ring": "ring",
    "rose": "did raiz", "risen": "raized", "rise": "raiz",
    "shook": "did seik", "shaken": "seiked", "shake": "seik",
    "shot": "did sut", "shoot": "sut",
    "shut": "sat",
    "sang": "did sing", "sung": "singed", "sing": "sing",
    "sank": "did sink", "sunk": "sinked", "sink": "sink",
    "slid": "did slaid", "slide": "slaid",
    "stuck": "did stik", "stick": "stik",
    "struck": "did straik", "strike": "straik",
    "swam": "did swim", "swum": "swimed", "swim": "swim",
    "swung": "did swing", "swing": "swing",
    "taught": "did tits", "teach": "tits",
    "tore": "did ter", "torn": "tered", "tear": "ter",
    "wept": "did wip", "weep": "wip",
    "wound": "did waind", "wind": "waind",

    # ── Common regular verbs ──
    "go": "go", "ask": "ask", "help": "help", "like": "laik",
    "live": "liv", "look": "luk", "love": "lav", "need": "nid",
    "start": "start", "stop": "stop", "talk": "tok", "thank": "tank",
    "use": "yuz", "call": "kol", "change": "tseinz", "clean": "klin",
    "cook": "kuk", "count": "kaunt", "create": "krieit", "dance": "dans",
    "die": "dai", "enjoy": "endzoi", "explain": "eksplein",
    "fill": "fil", "finish": "finis", "follow": "folo",
    "happen": "hapen", "hope": "hop", "imagine": "imadzin",
    "jump": "dzamp", "kill": "kil", "laugh": "laf",
    "listen": "lisen", "miss": "mis", "move": "muv",
    "open": "open", "close": "kloz", "play": "plei",
    "pull": "pul", "push": "pus", "learn": "lern",
    "remember": "rememba", "save": "seiv", "seem": "sim",
    "share": "ser", "smile": "smail", "stay": "stei",
    "study": "stadi", "support": "saport", "touch": "tats",
    "travel": "travel", "try": "trai", "turn": "tern",
    "visit": "visit", "wait": "weit", "walk": "wok",
    "want": "wont", "watch": "wots", "work": "werk",
    "worry": "wori", "wish": "wis", "wonder": "wonda",
    "show": "so", "let": "let", "pick": "pik",
    "plan": "plan", "point": "point", "reach": "rits",
    "serve": "serv", "order": "orda", "offer": "ofa",

    # ── Irregular plurals (English plural → Klarish regular plural) ──
    "men": "manes", "women": "wumanes", "children": "tsildes",
    "people": "persones", "mice": "mauses", "teeth": "tutes",
    "feet": "futes", "geese": "guses", "oxen": "okses",
    "leaves": "lifes", "lives": "laifes", "wolves": "wulfes",
    "knives": "naifes", "halves": "hafes", "shelves": "selfes",
    "loaves": "lofes",

    # ── Common nouns ──
    "man": "man", "woman": "wuman", "child": "tsild",
    "person": "person", "cat": "kat", "dog": "dog",
    "bird": "bird", "fish": "fis", "house": "haus", "home": "hom",
    "door": "dor", "window": "windo", "room": "rum",
    "table": "teibel", "chair": "tser", "bed": "bed",
    "book": "buk", "school": "skul", "water": "wota",
    "food": "fud", "tree": "tri", "flower": "flaua",
    "sun": "sun", "moon": "mun", "star": "star",
    "sky": "skai", "earth": "ert", "world": "werld",
    "country": "kantri", "city": "siti", "town": "taun",
    "street": "strit", "road": "rod", "car": "kar",
    "bus": "bas", "train": "trein", "plane": "plein",
    "ship": "sip", "money": "mani", "job": "dzob",
    "day": "dei", "night": "nait", "morning": "morning",
    "evening": "ivning", "week": "wik", "month": "mont",
    "year": "yir", "time": "taim", "hour": "aua",
    "minute": "minit", "today": "todei", "tomorrow": "tumoro",
    "yesterday": "yestadei",
    "name": "neim", "word": "werd", "language": "langwidz",
    "question": "kwesten", "answer": "ansa", "problem": "problem",
    "idea": "aidia", "story": "stori", "news": "nuz",
    "music": "muzik", "game": "geim", "picture": "pikta",
    "color": "kola", "number": "namba", "letter": "leta",
    "paper": "peipa", "pen": "pen", "key": "ki",
    "keys": "kies", "phone": "fon", "clock": "klok",
    "market": "market", "shop": "sop", "store": "stor",
    "piece": "pis", "part": "part", "side": "said",
    "end": "end", "type": "taip", "group": "grup",
    "example": "eksampel", "reason": "rizon", "fact": "fakt",
    "power": "paua", "death": "det", "life": "laif",
    "war": "wor", "peace": "pis", "truth": "trut",
    "fear": "fir", "pain": "pein", "joy": "dzoi",
    "age": "eidz", "chance": "tsans", "line": "lain",
    "hand": "hand", "head": "hed", "eye": "ai", "eyes": "aies",
    "ear": "ir", "nose": "noz", "mouth": "maut",
    "tooth": "tut", "finger": "finga", "arm": "arm",
    "leg": "leg", "foot": "fut", "heart": "hart",
    "blood": "blad", "brain": "brein", "hair": "her",
    "skin": "skin", "bone": "bon", "back": "bak",
    "tail": "telo", "body": "bodi", "face": "feis",
    "forest": "forest", "mountain": "mauntin", "river": "riva",
    "lake": "leik", "ocean": "osen", "rain": "rein",
    "snow": "sno", "fire": "faia", "stone": "ston",
    "ground": "graund", "garden": "garden", "park": "park",
    "leaf": "lif", "grass": "gras", "cloud": "klaud",
    "air": "er", "island": "ailand",
    "fruit": "frut", "bread": "bred", "meat": "mit",
    "milk": "milk", "tea": "ti", "coffee": "kofi",
    "sugar": "suga", "salt": "solt", "egg": "eg",
    "rice": "rais", "lunch": "lants", "dinner": "dina",
    "breakfast": "brekfast", "meal": "mil",
    "family": "famili", "father": "fada", "mother": "mada",
    "parent": "perent", "brother": "brada", "sister": "sista",
    "son": "san", "daughter": "dota", "baby": "beibi",
    "friend": "frend", "girl": "girl", "boy": "boi",
    "husband": "hasband", "wife": "waif",
    "king": "king", "queen": "kwin",
    "teacher": "titser", "student": "stadent",
    "doctor": "dokta", "police": "polis",
    "thing": "ting", "something": "samting", "anything": "eniting",
    "nothing": "nating", "everything": "evriting",
    "place": "pleis", "somewhere": "samwer", "anywhere": "eniwer",
    "nowhere": "nower", "everywhere": "evriwer",
    "someone": "samwan", "anyone": "eniwan",
    "everyone": "evriwan", "nobody": "nobodi",
    "everybody": "evribodi",

    # ── Common adjectives ──
    "good": "gud", "bad": "bad", "big": "big", "small": "smal",
    "old": "old", "new": "nu", "young": "yang",
    "long": "long", "short": "sort", "tall": "tol",
    "high": "hai", "low": "lo", "hot": "hot", "cold": "kold",
    "warm": "worm", "cool": "kul", "fast": "fast", "slow": "slo",
    "quick": "kwik", "easy": "izi", "hard": "hard", "soft": "soft",
    "strong": "strong", "weak": "wik",
    "happy": "hapi", "sad": "sad", "angry": "angri",
    "afraid": "afreid", "beautiful": "biutiful", "ugly": "agli",
    "dirty": "derti", "dark": "dark",
    "full": "ful", "empty": "empti", "rich": "rits",
    "poor": "por", "right": "rait", "wrong": "rong",
    "true": "tru", "false": "fols", "sure": "sur",
    "ready": "redi", "free": "fri", "busy": "bizi",
    "nice": "nais", "kind": "kaind",
    "important": "important", "possible": "posibal",
    "wonderful": "wondaful", "terrible": "teribal",
    "interesting": "intresting", "boring": "boring",
    "tired": "taird", "hungry": "hangri", "thirsty": "tersti",
    "sick": "sik", "healthy": "helti", "safe": "seif",
    "dangerous": "deindzerus", "late": "leit", "early": "erli",
    "real": "ril", "little": "litel", "own": "on",
    "next": "nekst", "last": "last", "great": "greit",
    "certain": "serten", "whole": "hol", "clear": "klir",
    "different": "diferent", "same": "seim",
    "other": "ada", "another": "anada",

    # ── Adverbs / particles ──
    "now": "nau", "then": "den", "here": "hir", "there": "der",
    "always": "olweis", "never": "neva", "sometimes": "samtaims",
    "often": "ofen", "again": "agen", "very": "veri",
    "too": "tu", "also": "olso", "only": "onli",
    "just": "dzast", "still": "stil", "already": "olredi",
    "enough": "enaf", "much": "mats", "many": "meni",
    "more": "mor", "most": "mos", "some": "sam",
    "any": "eni", "each": "its", "every": "evri",
    "all": "ol", "no": "no", "yes": "yes",
    "well": "gudli", "really": "rili", "quite": "kwait",
    "maybe": "meibi", "perhaps": "perhap", "probably": "probabli",
    "better": "mor gud", "best": "mos gud",
    "worse": "mor bad", "worst": "mos bad",

    # ── Greetings / common phrases ──
    "hello": "helo", "goodbye": "gudbai", "bye": "bai",
    "please": "pliz", "sorry": "sori", "welcome": "welkam",
    "okay": "okei", "ok": "okei",
    "there's": "der bi",
}

# Words where "her" is possessive (before a noun) — detection heuristic
_POSSESSIVE_HER_NEXT = set(EN_TO_KL.keys()) - {
    "i", "me", "you", "he", "him", "she", "her", "it", "we", "us",
    "they", "them", "the", "a", "an", "is", "am", "are", "was", "were",
    "do", "does", "did", "have", "has", "had", "will", "can", "could",
    "would", "should", "shall", "may", "might", "must", "not",
    "and", "or", "but", "if", "so", "because", "that", "than",
}

# ════════════════════════════════════════════════════════════════
# REVERSE DICTIONARY (Klarish → English)
# ════════════════════════════════════════════════════════════════

_KL_EN_PREFERRED = {
    "mi": "I", "yu": "you", "hi": "he", "si": "she",
    "it": "it", "wi": "we", "dei": "they", "yues": "you",
    "da": "the", "un": "a",
    "bi": "is", "hav": "have", "du": "do",
    "wil": "will", "kan": "can", "sud": "should",
    "mas": "must", "mei": "may", "mait": "might",
    "wud": "would", "kud": "could",
    "no": "not", "ke": "",
    "mi su": "my", "yu su": "your", "hi su": "his",
    "si su": "her", "it su": "its", "wi su": "our",
    "dei su": "their", "hu su": "whose",
    "mor": "more", "mos": "most",
    "did": "did",
    "and": "and", "or": "or", "bat": "but", "so": "so",
    "bikoz": "because", "if": "if", "dan": "than",
    "wail": "while", "oldo": "although", "do": "though",
    "until": "until", "unles": "unless", "sins": "since",
    "in": "in", "on": "on", "at": "at", "to": "to",
    "from": "from", "wid": "with", "widaut": "without",
    "bai": "by", "for": "for", "abaut": "about",
    "bifor": "before", "afta": "after", "bitwin": "between",
    "anda": "under", "ova": "over", "tru": "through",
    "into": "into", "akros": "across",
    "wat": "what", "hu": "who", "wen": "when",
    "wer": "where", "wai": "why", "hau": "how",
    "dis": "this", "dat": "that", "dises": "these", "dozes": "those",
    "yes": "yes",
}

KL_TO_EN = {}
for _en, _kl in EN_TO_KL.items():
    if " " not in _kl and _kl not in KL_TO_EN:
        KL_TO_EN[_kl] = _en
KL_TO_EN.update(_KL_EN_PREFERRED)

# Klarish base verb → English irregular past / past participle
KL_VERB_IRREGULAR = {
    "go": ("went", "gone"), "kam": ("came", "come"),
    "it": ("ate", "eaten"), "si": ("saw", "seen"),
    "sei": ("said", "said"), "no": ("knew", "known"),
    "tink": ("thought", "thought"), "teik": ("took", "taken"),
    "meik": ("made", "made"), "giv": ("gave", "given"),
    "faind": ("found", "found"), "tel": ("told", "told"),
    "get": ("got", "gotten"), "sit": ("sat", "sat"),
    "stan": ("stood", "stood"), "run": ("ran", "run"),
    "rait": ("wrote", "written"), "spik": ("spoke", "spoken"),
    "drink": ("drank", "drunk"), "breik": ("broke", "broken"),
    "draiv": ("drove", "driven"), "flai": ("flew", "flown"),
    "gro": ("grew", "grown"), "kip": ("kept", "kept"),
    "liv": ("left", "left"), "luz": ("lost", "lost"),
    "mit": ("met", "met"), "pei": ("paid", "paid"),
    "rid": ("read", "read"), "send": ("sent", "sent"),
    "slip": ("slept", "slept"), "sel": ("sold", "sold"),
    "spend": ("spent", "spent"), "stil": ("stole", "stolen"),
    "tro": ("threw", "thrown"), "andastand": ("understood", "understood"),
    "weik": ("woke", "woken"), "wer": ("wore", "worn"),
    "win": ("won", "won"), "bai": ("bought", "bought"),
    "bring": ("brought", "brought"), "bild": ("built", "built"),
    "kats": ("caught", "caught"), "tsuz": ("chose", "chosen"),
    "dro": ("drew", "drawn"), "fol": ("fell", "fallen"),
    "fil": ("felt", "felt"), "fait": ("fought", "fought"),
    "forget": ("forgot", "forgotten"), "forgiv": ("forgave", "forgiven"),
    "hir": ("heard", "heard"), "haid": ("hid", "hidden"),
    "hold": ("held", "held"), "lid": ("led", "led"),
    "lai": ("lay", "lain"), "lait": ("lit", "lit"),
    "min": ("meant", "meant"), "raid": ("rode", "ridden"),
    "ring": ("rang", "rung"), "raiz": ("rose", "risen"),
    "seik": ("shook", "shaken"), "sut": ("shot", "shot"),
    "sing": ("sang", "sung"), "sink": ("sank", "sunk"),
    "slaid": ("slid", "slid"), "stik": ("stuck", "stuck"),
    "straik": ("struck", "struck"), "swim": ("swam", "swum"),
    "swing": ("swung", "swung"), "tits": ("taught", "taught"),
    "ter": ("tore", "torn"), "wip": ("wept", "wept"),
    "bi": ("was", "been"), "hav": ("had", "had"),
    "du": ("did", "done"),
}

# ════════════════════════════════════════════════════════════════
# PHONETIC TRANSFORMATION (English spelling → Klarish spelling)
# ════════════════════════════════════════════════════════════════

_VOICED_TH = {
    "the", "this", "that", "these", "those", "they", "them", "their",
    "theirs", "there", "then", "than", "though", "thus", "therefore",
    "thereby", "thereafter", "themselves", "thereof",
    "other", "another", "either", "neither", "whether", "rather",
    "father", "mother", "brother", "gather", "weather", "feather",
    "leather", "together", "bother", "lather", "bathe", "breathe",
    "soothe", "smooth", "with", "within",
}


def _phonetic_transform(word):
    w = word.lower()
    if len(w) <= 1:
        return w

    rules = [
        (r'ight', 'ait'),
        (r'ough', 'of'),
        (r'augh', 'af'),
        (r'ould', 'ud'),
        (r'tion', 'sen'),
        (r'sion', 'zen'),
        (r'ture', 'tsa'),
        (r'tch', 'ts'),
        (r'dge', 'dz'),
        (r'ness$', 'nes'),
        (r'less$', 'les'),
        (r'ful$', 'ful'),
        (r'able$', 'abel'),
        (r'ible$', 'ibel'),
        (r'ment$', 'ment'),
        (r'ally$', 'ali'),
        (r'ely$', 'li'),
        (r'ly$', 'li'),
        (r'ous$', 'us'),
        (r'ious$', 'ius'),
        (r'ive$', 'iv'),
        (r'ing$', 'ing'),
        (r'sh', 's'),
        (r'ch', 'ts'),
        (r'ph', 'f'),
        (r'wh', 'w'),
        (r'wr', 'r'),
        (r'kn', 'n'),
        (r'gn', 'n'),
        (r'ck', 'k'),
        (r'qu', 'kw'),
        (r'x', 'ks'),
        (r'ee', 'i'),
        (r'ea', 'i'),
        (r'oo', 'u'),
        (r'ou', 'au'),
        (r'ow$', 'o'),
        (r'ow', 'au'),
        (r'ai', 'ei'),
        (r'ay$', 'ei'),
        (r'ey$', 'i'),
        (r'oi', 'oi'),
        (r'oy', 'oi'),
        (r'ue$', 'u'),
        (r'ie$', 'i'),
        (r'c([eiy])', r's\1'),
        (r'c', 'k'),
        (r'([bcdfghjklmnpqrstvwxyz])e$', r'\1'),
        (r'bb', 'b'), (r'dd', 'd'), (r'ff', 'f'), (r'gg', 'g'),
        (r'll', 'l'), (r'mm', 'm'), (r'nn', 'n'), (r'pp', 'p'),
        (r'rr', 'r'), (r'ss', 's'), (r'tt', 't'), (r'zz', 'z'),
    ]

    if word.lower() in _VOICED_TH:
        w = re.sub(r'th', 'd', w)
    else:
        w = re.sub(r'th', 't', w)

    for pattern, repl in rules:
        w = re.sub(pattern, repl, w)

    return w


def _reverse_phonetic(word):
    """Best-effort Klarish spelling → English-like spelling."""
    w = word.lower()
    if w in KL_TO_EN:
        return KL_TO_EN[w]
    return w

# ════════════════════════════════════════════════════════════════
# TOKENIZER
# ════════════════════════════════════════════════════════════════

_TOKEN_RE = re.compile(r"(\w[\w'-]*\w|\w+|[^\w\s]+|\s+)")


def _tokenize(text):
    """Split text into (token, is_word) pairs."""
    tokens = []
    for m in _TOKEN_RE.finditer(text):
        tok = m.group()
        is_word = bool(re.match(r'\w', tok))
        tokens.append((tok, is_word))
    return tokens


def _preserve_case(original, replacement):
    """Apply the casing pattern of original to replacement."""
    if original.isupper() and len(original) > 1:
        return replacement.upper()
    if original and original[0].isupper():
        return replacement[0].upper() + replacement[1:] if replacement else replacement
    return replacement


# ════════════════════════════════════════════════════════════════
# ENGLISH → KLARISH
# ════════════════════════════════════════════════════════════════

_QUESTION_WORDS = {"what", "who", "whom", "whose", "when", "where", "why", "how", "which"}
_DO_AUX = {"do", "does"}
_BE_FORMS = {"am", "is", "are"}
_BE_PAST = {"was", "were"}
_HAVE_FORMS = {"have", "has"}


def _en_word_to_kl(word):
    low = word.lower()
    if low in EN_TO_KL:
        return _preserve_case(word, EN_TO_KL[low])
    if low.endswith("'s"):
        base = low[:-2]
        if base in EN_TO_KL:
            return _preserve_case(word, EN_TO_KL[base] + " su")
        return _preserve_case(word, _phonetic_transform(base) + " su")
    if low.endswith("s") and low not in EN_TO_KL:
        singular = low[:-1]
        if singular in EN_TO_KL:
            return _preserve_case(word, EN_TO_KL[singular] + "es")
        if low.endswith("es"):
            singular2 = low[:-2]
            if singular2 in EN_TO_KL:
                return _preserve_case(word, EN_TO_KL[singular2] + "es")
        if low.endswith("ies"):
            singular3 = low[:-3] + "y"
            if singular3 in EN_TO_KL:
                return _preserve_case(word, EN_TO_KL[singular3] + "es")
    if low.endswith("ing") and len(low) > 4:
        base_candidates = [
            low[:-3],
            low[:-3] + "e",
            low[:-4] if len(low) > 4 and low[-4] == low[-5:-4] else None,
        ]
        for base in base_candidates:
            if base and base in EN_TO_KL:
                kl_base = EN_TO_KL[base]
                if " " not in kl_base:
                    if kl_base.endswith(("ai", "ei", "oi")):
                        return _preserve_case(word, kl_base[:-1] + "ing")
                    return _preserve_case(word, kl_base + "ing")
    if low.endswith("ed") and len(low) > 3:
        base_candidates = [
            low[:-2],
            low[:-1],
            low[:-2] + "e",
            low[:-3] if len(low) > 3 and low[-3] == low[-4:-3] else None,
        ]
        for base in base_candidates:
            if base and base in EN_TO_KL:
                kl_base = EN_TO_KL[base]
                if " " not in kl_base:
                    return _preserve_case(word, "did " + kl_base)
    if low.endswith("er") and len(low) > 3:
        base_candidates = [low[:-2], low[:-1], low[:-2] + "e"]
        for base in base_candidates:
            if base and base in EN_TO_KL:
                kl_base = EN_TO_KL[base]
                if " " not in kl_base:
                    return _preserve_case(word, kl_base + "er")
    if low.endswith("ly") and len(low) > 3:
        base = low[:-2]
        if base in EN_TO_KL:
            kl_base = EN_TO_KL[base]
            if " " not in kl_base:
                return _preserve_case(word, kl_base + "li")
    return _preserve_case(word, _phonetic_transform(word))


def english_to_klarish(text):
    tokens = _tokenize(text)
    words = [(t, iw) for t, iw in tokens]
    word_indices = [i for i, (t, iw) in enumerate(words) if iw]

    is_question = text.rstrip().endswith("?")

    out = []
    skip = set()
    add_ke = False

    wh_tense_marker = None
    wh_subject_idx = None

    if is_question and word_indices:
        first_w = words[word_indices[0]][0].lower()

        if first_w in _QUESTION_WORDS:
            if len(word_indices) > 1:
                second_w = words[word_indices[1]][0].lower()
                if second_w in _DO_AUX:
                    skip.add(word_indices[1])
                elif second_w == "did":
                    skip.add(word_indices[1])
                    wh_tense_marker = "did"
                elif second_w == "will":
                    skip.add(word_indices[1])
                    wh_tense_marker = "wil"
                elif second_w in {"can", "could", "would", "should"}:
                    skip.add(word_indices[1])
                    wh_tense_marker = EN_TO_KL.get(second_w, second_w)
                elif second_w in _BE_FORMS:
                    skip.add(word_indices[1])
                    wh_tense_marker = "bi"
                elif second_w in _BE_PAST:
                    skip.add(word_indices[1])
                    wh_tense_marker = "did bi"
                elif second_w in _HAVE_FORMS:
                    skip.add(word_indices[1])
                    wh_tense_marker = "hav"
            if wh_tense_marker:
                for wi in word_indices[2:]:
                    if wi not in skip:
                        wh_subject_idx = wi
                        break

        elif first_w in _DO_AUX:
            skip.add(word_indices[0])
            add_ke = True

        elif first_w == "did":
            skip.add(word_indices[0])
            add_ke = True

        elif first_w in _BE_FORMS:
            skip.add(word_indices[0])
            add_ke = True

        elif first_w in _BE_PAST:
            skip.add(word_indices[0])
            add_ke = True

        elif first_w in _HAVE_FORMS:
            skip.add(word_indices[0])
            add_ke = True

        elif first_w == "will":
            skip.add(word_indices[0])
            add_ke = True

        elif first_w in {"can", "could", "would", "should"}:
            skip.add(word_indices[0])
            add_ke = True

    ke_inserted = False
    first_wi = word_indices[0] if word_indices else -1
    first_w = words[first_wi][0].lower() if first_wi >= 0 else ""

    extra_skip = set()
    for s in skip:
        nxt = s + 1
        if nxt < len(words) and not words[nxt][1]:
            extra_skip.add(nxt)
    skip |= extra_skip

    for idx, (tok, is_word) in enumerate(words):
        if idx in skip:
            continue

        if not is_word:
            out.append(tok)
            continue

        if add_ke and not ke_inserted:
            ke_inserted = True
            translated = _en_word_to_kl(tok)
            if first_w == "did":
                out.append("Ke " + translated + " did")
                continue
            elif first_w in _BE_PAST:
                out.append("Ke " + translated + " did bi")
                continue
            elif first_w in _BE_FORMS:
                out.append("Ke " + translated + " bi")
                continue
            elif first_w in _HAVE_FORMS:
                out.append("Ke " + translated + " hav")
                continue
            elif first_w == "will":
                out.append("Ke " + translated + " wil")
                continue
            elif first_w in {"can", "could", "would", "should"}:
                modal_kl = EN_TO_KL.get(first_w, first_w)
                out.append("Ke " + translated + " " + modal_kl)
                continue
            else:
                out.append("Ke " + translated)
                continue

        if wh_subject_idx is not None and idx == wh_subject_idx:
            translated = _en_word_to_kl(tok)
            out.append(translated + " " + wh_tense_marker)
            wh_subject_idx = None
            continue

        low = tok.lower()

        if low == "her" and idx + 1 < len(words):
            next_word_idx = None
            for j in range(idx + 1, len(words)):
                if words[j][1]:
                    next_word_idx = j
                    break
            if next_word_idx is not None:
                nw = words[next_word_idx][0].lower()
                if nw in _POSSESSIVE_HER_NEXT or (nw not in EN_TO_KL and nw not in _DO_AUX):
                    out.append(_preserve_case(tok, "si su"))
                    continue

        out.append(_en_word_to_kl(tok))

    return "".join(out)


# ════════════════════════════════════════════════════════════════
# KLARISH → ENGLISH
# ════════════════════════════════════════════════════════════════

def _kl_word_to_en(word, pos_hint=None):
    low = word.lower()
    if low in KL_TO_EN:
        return _preserve_case(word, KL_TO_EN[low])
    if low.endswith("es") and len(low) > 3:
        base = low[:-2]
        if base in KL_TO_EN:
            en_base = KL_TO_EN[base]
            if en_base.endswith(("s", "sh", "ch", "x", "z")):
                return _preserve_case(word, en_base + "es")
            elif en_base.endswith("y") and en_base[-2:-1] not in "aeiou":
                return _preserve_case(word, en_base[:-1] + "ies")
            return _preserve_case(word, en_base + "s")
    if low.endswith("ing") and len(low) > 4:
        base = low[:-3]
        if base in KL_TO_EN:
            en_base = KL_TO_EN[base]
            if en_base.endswith("e"):
                return _preserve_case(word, en_base[:-1] + "ing")
            return _preserve_case(word, en_base + "ing")
    if low.endswith("ed") and len(low) > 3:
        base = low[:-2]
        if base in KL_TO_EN:
            en_base = KL_TO_EN[base]
            _, pp = KL_VERB_IRREGULAR.get(base, (None, None))
            if pp:
                return _preserve_case(word, pp)
            if en_base.endswith("e"):
                return _preserve_case(word, en_base + "d")
            return _preserve_case(word, en_base + "ed")
    if low.endswith("li") and len(low) > 3:
        base = low[:-2]
        if base in KL_TO_EN:
            en_base = KL_TO_EN[base]
            return _preserve_case(word, en_base + "ly")
    if low.endswith("er") and len(low) > 3:
        base = low[:-2]
        if base in KL_TO_EN:
            en_base = KL_TO_EN[base]
            return _preserve_case(word, en_base + "er")
    if low.endswith("nes") and len(low) > 4:
        base = low[:-3]
        if base in KL_TO_EN:
            en_base = KL_TO_EN[base]
            if en_base.endswith("y"):
                return _preserve_case(word, en_base[:-1] + "iness")
            return _preserve_case(word, en_base + "ness")
    if low.endswith("ful") and len(low) > 4:
        base = low[:-3]
        if base in KL_TO_EN:
            return _preserve_case(word, KL_TO_EN[base] + "ful")
    if low.endswith("les") and len(low) > 4:
        base = low[:-3]
        if base in KL_TO_EN:
            return _preserve_case(word, KL_TO_EN[base] + "less")
    if low.endswith("abel") and len(low) > 5:
        base = low[:-4]
        if base in KL_TO_EN:
            return _preserve_case(word, KL_TO_EN[base] + "able")
    return _preserve_case(word, word)


def klarish_to_english(text):
    tokens = _tokenize(text)
    words = [(t, iw) for t, iw in tokens]
    word_indices = [i for i, (_, iw) in enumerate(words) if iw]

    out = []
    skip = set()
    i = 0

    has_ke = False
    if word_indices and words[word_indices[0]][0].lower() == "ke":
        has_ke = True
        skip.add(word_indices[0])

    wi_pos = 0
    for idx, (tok, is_word) in enumerate(words):
        if idx in skip:
            continue

        if not is_word:
            out.append(tok)
            continue

        low = tok.lower()

        next_wi = None
        for j in range(idx + 1, len(words)):
            if words[j][1] and j not in skip:
                next_wi = j
                break

        next2_wi = None
        if next_wi is not None:
            for j in range(next_wi + 1, len(words)):
                if words[j][1] and j not in skip:
                    next2_wi = j
                    break

        if low == "su":
            out.append("'s" if out and out[-1].rstrip() else "'s")
            prev_text = "".join(out).rstrip()
            if prev_text:
                stripped = out[-1] if out else ""
                out[-1] = ""
                rebuilt = []
                for o in out:
                    rebuilt.append(o)
                result_so_far = "".join(rebuilt).rstrip()
                if result_so_far.endswith(("I", "i")):
                    out.clear()
                    out.append(result_so_far[:-1] + "my ")
                elif result_so_far.lower().endswith("he"):
                    out.clear()
                    out.append(result_so_far[:-2] + "his ")
                elif result_so_far.lower().endswith("she"):
                    out.clear()
                    out.append(result_so_far[:-3] + "her ")
                elif result_so_far.lower().endswith("we"):
                    out.clear()
                    out.append(result_so_far[:-2] + "our ")
                elif result_so_far.lower().endswith("they"):
                    out.clear()
                    out.append(result_so_far[:-4] + "their ")
                elif result_so_far.lower().endswith("you"):
                    out.clear()
                    out.append(result_so_far[:-3] + "your ")
                elif result_so_far.lower().endswith("it"):
                    out.clear()
                    out.append(result_so_far[:-2] + "its ")
                else:
                    out.clear()
                    out.append(result_so_far + "'s ")
            continue

        if low == "did":
            if next_wi is not None:
                next_low = words[next_wi][0].lower()
                if next_low == "bi":
                    if next2_wi is not None and words[next2_wi][0].lower().endswith("ing"):
                        out.append(_preserve_case(tok, "was") + " ")
                        skip.add(next_wi)
                        continue
                    else:
                        out.append(_preserve_case(tok, "was") + " ")
                        skip.add(next_wi)
                        continue
                elif next_low == "hav":
                    out.append(_preserve_case(tok, "had"))
                    skip.add(next_wi)
                    continue
                elif next_low == "no":
                    out.append(_preserve_case(tok, "didn't"))
                    skip.add(next_wi)
                    continue
                else:
                    en_base = KL_TO_EN.get(next_low, None)
                    if en_base:
                        past, _ = KL_VERB_IRREGULAR.get(next_low, (None, None))
                        if past:
                            out.append(_preserve_case(words[next_wi][0], past))
                        else:
                            if en_base.endswith("e"):
                                out.append(_preserve_case(words[next_wi][0], en_base + "d"))
                            else:
                                out.append(_preserve_case(words[next_wi][0], en_base + "ed"))
                        skip.add(next_wi)
                        continue
                    else:
                        out.append(_preserve_case(words[next_wi][0], words[next_wi][0] + "ed"))
                        skip.add(next_wi)
                        continue
            out.append(_kl_word_to_en(tok))
            continue

        if low == "bi":
            if next_wi is not None and words[next_wi][0].lower().endswith("ing"):
                out.append(_preserve_case(tok, "is"))
            else:
                out.append(_preserve_case(tok, "is"))
            continue

        if low == "hav":
            if next_wi is not None and words[next_wi][0].lower().endswith("ed"):
                out.append(_preserve_case(tok, "have"))
            else:
                out.append(_preserve_case(tok, "have"))
            continue

        if low == "wil":
            out.append(_preserve_case(tok, "will"))
            continue

        if low == "no":
            if next_wi is not None:
                next_low = words[next_wi][0].lower()
                if next_low in {"bi", "hav", "kan", "wil", "sud", "mas", "mei", "wud", "kud"}:
                    modal_en = KL_TO_EN.get(next_low, next_low)
                    out.append(_preserve_case(tok, modal_en) + " not")
                    skip.add(next_wi)
                    continue
                else:
                    out.append(_preserve_case(tok, "don't"))
                    continue
            out.append(_preserve_case(tok, "no"))
            continue

        if low == "mor":
            out.append(_preserve_case(tok, "more"))
            continue

        if low == "mos":
            out.append(_preserve_case(tok, "most"))
            continue

        out.append(_kl_word_to_en(tok))

    result = "".join(out)

    if has_ke:
        result = result.strip()
        r_words = result.split()
        if len(r_words) >= 2:
            subj = r_words[0]
            rest = r_words[1:]
            if rest and rest[0].lower() in ("will", "can", "could", "would", "should", "must", "may", "might"):
                modal = rest[0]
                verb_rest = " ".join(rest[1:]) if len(rest) > 1 else ""
                result = modal.capitalize() + " " + subj.lower() + (" " + verb_rest if verb_rest else "") + "?"
            elif rest and rest[0].lower() in ("was", "were", "is", "am", "are"):
                be_form = rest[0]
                pred = " ".join(rest[1:]) if len(rest) > 1 else ""
                result = be_form.capitalize() + " " + subj.lower() + (" " + pred if pred else "") + "?"
            elif rest and rest[0].lower() == "had":
                verb_rest = " ".join(rest[1:]) if len(rest) > 1 else ""
                result = "Had " + subj.lower() + (" " + verb_rest if verb_rest else "") + "?"
            elif rest and rest[0].lower() == "have":
                verb_rest = " ".join(rest[1:]) if len(rest) > 1 else ""
                result = "Have " + subj.lower() + (" " + verb_rest if verb_rest else "") + "?"
            elif rest and rest[0].lower() in ("didn't",):
                verb_rest = " ".join(rest[1:]) if len(rest) > 1 else ""
                result = "Didn't " + subj.lower() + (" " + verb_rest if verb_rest else "") + "?"
            else:
                verb_rest = " ".join(rest)
                result = "Do " + subj.lower() + " " + verb_rest + "?"

        if not result.endswith("?"):
            result = result.rstrip(".!") + "?"

    return result


# ════════════════════════════════════════════════════════════════
# LANGUAGE DETECTION
# ════════════════════════════════════════════════════════════════

_ENGLISH_MARKERS = {
    "the", "is", "am", "are", "was", "were", "she", "he", "they",
    "my", "your", "his", "our", "their", "this", "that", "these",
    "those", "would", "could", "should", "doesn't", "didn't",
    "won't", "can't", "don't", "an", "been", "being", "does",
}

_KLARISH_MARKERS = {
    "da", "mi", "yu", "hi", "wi", "dei", "bi", "hav", "wil",
    "ke", "su", "wid", "anda", "ova", "mor", "mos", "wat", "hu",
    "wer", "wen", "wai", "hau", "bai", "abaut", "afta", "bifor",
    "kat", "haus", "gud", "hapi", "nid", "nau", "olso", "veri",
    "yues", "dis", "dat", "bikoz", "meibi", "olweis", "neva",
    "smal", "kwik", "tsild", "tsildes", "widaut", "bitwin",
}


def detect_language(text):
    tokens = _tokenize(text)
    words = {t.lower() for t, iw in tokens if iw}

    en_score = len(words & _ENGLISH_MARKERS)
    kl_score = len(words & _KLARISH_MARKERS)

    if kl_score > en_score:
        return "klarish"
    if en_score > kl_score:
        return "english"

    for w in words:
        if w in EN_TO_KL and EN_TO_KL[w] != w:
            en_score += 0.5
        if w in KL_TO_EN and KL_TO_EN[w] != w:
            kl_score += 0.5

    if kl_score > en_score:
        return "klarish"
    return "english"


# ════════════════════════════════════════════════════════════════
# CLI
# ════════════════════════════════════════════════════════════════

HELP_TEXT = """
Commands:
  /en       Force English → Klarish mode
  /kl       Force Klarish → English mode
  /auto     Auto-detect language (default)
  /help     Show this help
  /quit     Exit

Type any text to translate it.
""".strip()


def translate(text, direction=None):
    if direction is None:
        direction = detect_language(text)

    if direction == "english":
        return english_to_klarish(text), "en→kl"
    else:
        return klarish_to_english(text), "kl→en"


def main():
    direction = None

    if len(sys.argv) > 1:
        args = sys.argv[1:]
        force = None
        text_parts = []

        for arg in args:
            if arg in ("--to-klarish", "--en", "-e"):
                force = "english"
            elif arg in ("--to-english", "--kl", "-k"):
                force = "klarish"
            elif arg in ("--help", "-h"):
                print(__doc__)
                return
            else:
                text_parts.append(arg)

        if text_parts:
            text = " ".join(text_parts)
            result, label = translate(text, force)
            print(result)
            return

    print("Klarish Translator")
    print("Type text to translate. Use /help for commands, /quit to exit.\n")

    mode = "auto"
    mode_label = "auto-detect"

    while True:
        try:
            line = input(f"[{mode_label}] > ")
        except (EOFError, KeyboardInterrupt):
            print()
            break

        line = line.strip()
        if not line:
            continue

        if line.lower() in ("/quit", "/exit", "/q"):
            break
        elif line.lower() == "/help":
            print(HELP_TEXT)
            continue
        elif line.lower() == "/en":
            mode = "english"
            mode_label = "en→kl"
            print("Mode: English → Klarish")
            continue
        elif line.lower() == "/kl":
            mode = "klarish"
            mode_label = "kl→en"
            print("Mode: Klarish → English")
            continue
        elif line.lower() == "/auto":
            mode = "auto"
            mode_label = "auto-detect"
            print("Mode: auto-detect")
            continue

        d = None if mode == "auto" else mode
        result, label = translate(line, d)
        if mode == "auto":
            print(f"  ({label})")
        print(f"  {result}\n")


if __name__ == "__main__":
    main()
