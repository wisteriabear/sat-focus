# SAT Focus: Hard Algebra

A small web app for timed practice on hard SAT algebra: 30 original questions across the five Algebra skills, with explanations, a retry list for missed questions, and a count of how often you left the tab.

## Run it
Open `index.html` in a browser. No install or server needed.

## Put it online with GitHub Pages
Upload all the files to the root of your repository, then go to Settings > Pages, choose "Deploy from a branch", and pick `main` and `/ (root)`.

## Add or change questions
Edit `build_questions.py`, then run `pip install sympy && python build_questions.py`. This rewrites `questions.js`. Each question carries a check, and the script stops if an answer does not match it.

## Note
The questions were written for this app and are not College Board questions. Difficulty was judged by the author and has not been tested on students. SAT is a trademark of College Board, which is not affiliated with this app.
