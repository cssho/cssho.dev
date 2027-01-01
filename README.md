# cssho.dev

https://cssho.dev/ のソース。公開しているリポジトリの一覧を載せた、静的なページ。

- `/` は英語、`/ja/` は日本語
- `index.html` と `ja/index.html` は `build.py` が作る。手で直さない
- 文言やリポジトリを変える時は `build.py` を直して、作り直す

```
python build.py
```

`CNAME` と `.nojekyll` は GitHub Pages が使うので、消さない。
