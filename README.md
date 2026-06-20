# xed-case-sort-plugin

A plugin for [Xed](https://github.com/linuxmint/xed) (Linux Mint's text editor) that adds case-sensitive line sorting.

Unlike the built-in Sort plugin which ignores case, this plugin sorts using raw Unicode code points — so uppercase letters (A–Z) always sort before their lowercase equivalents (a–z).

**Example:** `NivUTrent` will appear above `NivUtrent` because `T` (U+0054) sorts before `t` (U+0074).

## Installation

1. Copy both files to your Xed user plugins directory:

```bash
mkdir -p ~/.local/share/xed/plugins
cp casesort.plugin casesort.py ~/.local/share/xed/plugins/
```

2. Restart Xed.

3. Go to **Edit → Plugins**, find **Sort (Case Sensitive)**, and enable it.

## Usage

- Select the lines you want to sort, or select nothing to sort the entire document.
- Go to **Edit → Sort Lines (Case Sensitive)**.

## How it works

The built-in Xed sort plugin is compiled C that hardcodes `g_utf8_casefold()`, making it permanently case-insensitive with no config option to change that. This plugin bypasses that by using Python's default `sorted()`, which compares raw Unicode code points and naturally places uppercase before lowercase.
