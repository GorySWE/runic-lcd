# Runic LCD

Version 1.000 · © 2026 Göran Lindqvist · SIL Open Font License 1.1 (Reserved Font Name "Runic LCD")

Runic LCD is a monospaced typeface that draws runes the way a segment (LCD) display would. Every character is built from the same set of 55 segments and 5 dots on a 4 × 4 grid of 2 : 3 cells.

## Styles

| Style | Slant | Segment width | Dot radius |
|---|---|---|---|
| Regular | 0° | 6.4 | 22 |
| Italic | 8° | 6.4 | 22 |
| Bold | 0° | 9.5 | 28 |
| Bold Italic | 8° | 9.5 | 28 |

(Widths in grid units; one grid cell is 50 × 75.) All styles share the same advance width, so text does not reflow when the style changes.

## Files

- `fonts/ttf/` – TrueType, for installing on Windows, macOS and Linux
- `fonts/otf/` – OpenType (CFF), for installing
- `fonts/webfonts/` – WOFF2 and WOFF, for web pages and HTML apps
- `specimen/` – character set sheets and a text sample
- `source/` – segment definitions (JSON) and the build script

## Character set

- The whole Unicode Runic block, U+16A0–U+16F8 (89 characters)
- Punctuation: U+FE32 ︲, U+2051 ⁑, U+00D7 ×, U+205D ⁝, U+2E2A ⸪, U+2999 ⦙
- U+E000 (also U+2588 █): all segments lit. Set it in a light colour behind text to show the unlit segments.
- U+E001: maker's mark, a GL bind rune
- U+E002: medieval c (used for Latin c)
- Space U+0020 and no-break space U+00A0: blank cell

## Latin letters

Latin letters are mapped to medieval Swedish runes, so ordinary text can be typed directly. Upper and lower case give the same rune.

| Key | Rune |
|---|---|
| a A | ᛆ U+16C6 |
| b B | ᛒ U+16D2 |
| c C | U+E002 (c glyph) |
| d D | ᛑ U+16D1 |
| ð Ð | ᚧ U+16A7 |
| e E | ᛂ U+16C2 |
| f F | ᚠ U+16A0 |
| g G | ᚵ U+16B5 |
| h H | ᚼ U+16BC |
| i I | ᛁ U+16C1 |
| j J | ᛁ U+16C1 |
| k K | ᚴ U+16B4 |
| l L | ᛚ U+16DA |
| m M | ᛘ U+16D8 |
| n N | ᚿ U+16BF |
| o O | ᚮ U+16AE |
| p P | ᛔ U+16D4 |
| q Q | ᚴ U+16B4 |
| r R | ᚱ U+16B1 |
| s S | ᛋ U+16CB |
| t T | ᛐ U+16D0 |
| þ Þ | ᚦ U+16A6 |
| u U | ᚢ U+16A2 |
| v V | ᚡ U+16A1 |
| w W | ᚥ U+16A5 |
| x X | ᛪ U+16EA |
| y Y | ᚤ U+16A4 |
| z Z | ᛍ U+16CD |
| æ Æ | ᛅ U+16C5 |
| ä Ä | ᛅ U+16C5 |
| ø Ø | ᚯ U+16AF |
| ö Ö | ᚯ U+16AF |
| å Å | ᚰ U+16B0 |
| .  | ᛫ U+16EB |
| :  | ᛬ U+16EC |
| +  | ᛭ U+16ED |

## Web use

```css
@font-face {
  font-family: "Runic LCD";
  src: url("RunicLCD-Regular.woff2") format("woff2"), url("RunicLCD-Regular.woff") format("woff");
  font-weight: 400; font-style: normal;
}
@font-face {
  font-family: "Runic LCD";
  src: url("RunicLCD-Italic.woff2") format("woff2"), url("RunicLCD-Italic.woff") format("woff");
  font-weight: 400; font-style: italic;
}
@font-face {
  font-family: "Runic LCD";
  src: url("RunicLCD-Bold.woff2") format("woff2"), url("RunicLCD-Bold.woff") format("woff");
  font-weight: 700; font-style: normal;
}
@font-face {
  font-family: "Runic LCD";
  src: url("RunicLCD-BoldItalic.woff2") format("woff2"), url("RunicLCD-BoldItalic.woff") format("woff");
  font-weight: 700; font-style: italic;
}
```

## Licence

This Font Software is licensed under the SIL Open Font License, Version 1.1 (see `OFL.txt`). "Runic LCD" is a Reserved Font Name: modified versions must be distributed under a different name.
