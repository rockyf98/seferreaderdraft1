# Sefer Reader (draft)
E-ink friendly Tanakh and Gemara reader: black on white, no animation, page-by-page turning instead of scrolling.
Texts come from Sefaria's public export (see Sefaria's license terms for each text).

## Publish it
1. Create a free GitHub account, then a new repository named `sefer-reader`.
2. Upload every file in this folder, including the hidden `.github` folder, to the repository.
3. In the repository, open Settings > Pages and set Source to "GitHub Actions".
4. Open the Actions tab, pick "Build and publish", and run it. When it finishes, your link appears under Settings > Pages.
5. Open the link on the Modita Compact and add it to your home screen if the browser allows.

To add more books, add a row to `BOOKS` in `build.py`.
