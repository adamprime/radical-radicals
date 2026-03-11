# 部 🏄 首 Radical Radicals

**A stupidly fun way to memorize 175 simplified Chinese radicals.**

Meet 部 (bù) and 首 (shǒu) -- two Chinese characters who traded their day jobs as radical components for the surfer lifestyle. They're here to help you shred through the building blocks of Chinese, one gnarly flashcard at a time.

Why "Radical Radicals"? Because the characters *are* radicals. And they *are* radical. Get it? ... Look, 部 and 首 thought it was funny.

**[Start surfing](https://radicals.adamtervort.com/)**

---

## What Is This Thing

A single-page web app for drilling simplified Chinese radicals. No accounts. No backend. No npm install. Just one HTML file, 175 radicals, and two mascots who believe in you.

You pick a range of radicals, choose your quiz modes, and go. The app uses spaced repetition to make sure the ones you're getting wrong keep coming back -- like a wave that won't let you forget 鬼 (ghost radical) exists.

## Features

- **175 simplified Chinese radicals** with pinyin, English names, stroke counts, and descriptions
- **4 quiz modes** -- flashcards and multiple choice, both directions (character-to-pinyin and pinyin-to-character)
- **3-box Leitner spaced repetition** -- get it right and it fades away, get it wrong and it haunts you (just like 鬼 would want)
- **Alternate radical forms** tested as separate cards (e.g., 水 also shows up as 氵 and 氺, because radicals contain multitudes)
- **Dark mode** with OS auto-detection, for those late-night cram sessions
- **Mobile-first** -- works on your phone, your tablet, your fridge if it has a browser
- **Zero dependencies at runtime** -- it's one HTML file, served straight, no chaser

## How Spaced Repetition Works Here

Every card starts in Box 1 (shows up constantly, very needy). Get it right and it moves to Box 2 (checks in occasionally). Get it right again and it graduates to Box 3 (practically retired). Get it wrong at any point and it's back to Box 1, humbled.

Your session ends when every card reaches Box 3. 部 and 首 will be waiting at the finish line with a celebratory shaka.

```
Box 1: 🟢 "Hey! Hey! Remember me??"
Box 2: 🟡 "Oh hi, it's been a while"
Box 3: 🟣 "I trust you now"
```

## Tech Stack

This is aggressively simple on purpose:

- **One `index.html` file** -- all HTML, CSS, and JS inline
- **Tailwind CSS** via the Play CDN
- **Vanilla JS** with a tiny custom `h()` function for DOM construction
- **No build step, no framework, no bundler** -- just vibes and radicals

The radical data lives in `radicals.json` (the source of truth) and is also embedded directly in the HTML for zero-fetch loading. The `parse_radicals.py` script is a one-time utility that originally parsed the data from a teaching document.

## Running Locally

```bash
# Literally just open the file
open index.html

# Or serve it if you're fancy
python3 -m http.server 8000
```

## Project Structure

```
index.html          The entire app. Yes, really.
radicals.json       175 radicals as structured JSON
parse_radicals.py   One-time parser that generated radicals.json
og-image.png        Social sharing image (部 and 首 looking cool)
llms.txt            For our AI crawler friends
robots.txt          Everyone's welcome
sitemap.xml         Just the one page, but it's a good page
```

## Why Radicals Matter

Chinese characters aren't random squiggles -- most are built from a set of ~200 recurring components called radicals. Learn the radicals and characters stop being mysterious. You start seeing 水 (water) hiding inside 河 (river), or 心 (heart) lurking beneath 想 (to think).

部 and 首 know this because they literally *are* radicals. 部 shows up in characters related to sections and divisions. 首 appears in characters about heads and leadership. They're not just mascots -- they're the real deal.

## License

[Elastic License 2.0](./LICENSE) -- use it, learn from it, fork it, just don't wrap it in a SaaS and sell it. 部 and 首 surf for the love of the sport, not for venture capital.

## Author

Built by [Adam Tervort](https://github.com/adamprime) with help from AI coding tools and a deep fondness for Chinese characters that just want to hang ten.

---

*部 says: "Dude, just go study." 首 says: "Yeah bro, those radicals aren't gonna memorize themselves."* 🤙
