# Quran in Dark Mode

A simple website for reading the Quran at night, in the familiar 13 line Indo-Pak print: soft white on black.

**Live site: [qurandarkmode.pages.dev](https://qurandarkmode.pages.dev/)**

![The surah list, Surah Al-Mulk and Surah Yaseen in dark mode at phone size](screenshots/preview.png)

## Why

Most online Qurans have a white background, which is harsh at night. The ones with a dark mode often don't use the 13 line page layout many readers know. This site puts the two together and leaves everything else out.

## What it does

- A page for each of the 114 surahs, starting at its heading and ending at its last ayah
- The full Quran on one scrolling page, and a page for each of the 30 paras
- Surah search that accepts common spellings, such as "yasin" and "yaseen"
- A menu for jumping to any surah or para, which hides while you read
- Designed for phones, with no ads, accounts or tracking code

## How it works

The site is plain HTML, CSS and JavaScript, with no framework. Python scripts prepare the pages and generate the site.

1. **Convert the scans.** `convert.py` finds the printed frame on each of 847 scanned pages, aligns it, recolours it for dark mode and dims the decorative border so the text stands out.
2. **Find the surahs.** `surah.py` locates surah headings by matching the shape of the printed heading banner. The positions were then checked by eye.
3. **Generate the site.** `site.py` writes all 146 pages. When a surah starts or ends partway down a printed page, CSS crops the image, so no page is stored twice.

Images load as you scroll. Each page has its own title, description and canonical link, and is listed in the sitemap.

## Build it

Generating the HTML needs only Python 3:

```bash
python3 scripts/site.py . site https://example.com/
```

Converting scans also needs `pymupdf`, `pillow` and `numpy`, and the 30 para PDFs named `1.pdf` to `30.pdf` in a `pdfs` folder:

```bash
python3 scripts/convert.py pdfs scripts site/pages
```

## About the page scans

The scanned pages are not included in this repository, because they are not my work. Without them, a local build has no page images.
