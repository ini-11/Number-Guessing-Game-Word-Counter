# Number Guessing Game & Word Counter

**Project 02 – Python Programming | Beginner**

## Project overview
This terminal-based Python project combines two tools:
1. A number guessing game that selects a random number from 1 to 100.
2. A word counter that reads a text file and displays the total words, unique words, and 10 most common words.

## Requirements
- Python 3.10 or newer
- VS Code or IDLE
- No external Python packages are required.

## Files
- `main.py` – complete Python program
- `sample.txt` – sample text used by the word counter
- `README.md` – project instructions and scoring rule
- `sample_run.txt` – example output format

## How to run in VS Code
1. Extract the ZIP file.
2. Open VS Code.
3. Select **File → Open Folder** and choose the extracted `number_guessing_word_counter` folder.
4. Open `main.py`.
5. Open **Terminal → New Terminal**.
6. Run: `python main.py`
   - If that command does not work on Windows, try: `py main.py`.
7. Choose `1` to play, `2` to count words, or `3` to quit.

Keep `sample.txt` in the same folder as `main.py`. When choosing option 2, press Enter to use `sample.txt`, or type another text-file name/path.

## Scoring rule
- The player starts with 100 points.
- The player gets 10 valid attempts.
- Each incorrect valid guess reduces the score by 10 points.
- Invalid inputs and numbers outside 1–100 do not use an attempt and do not reduce the score.
- A correct guess wins the round. The best score is tracked while the program is running.

## Word counter
The program opens the selected file with UTF-8 encoding using a `with` block. It converts text to lowercase, removes punctuation, splits the text into words, and uses `collections.Counter` to count frequencies. It prints total words, unique words, and up to 10 most common words.

**Note:** The word counter counts common words such as “the” and “and” too. This is expected for this project; it does not remove stop words.

## Test checklist
- Try a non-number input in the guessing game.
- Try `1` and `100` as guesses.
- Try a correct guess and a round where all attempts are used.
- Run the word counter with `sample.txt`.
- Try an empty text file.
- Try a filename that does not exist.
- Check that menu choices 1, 2, and 3 work.

## What to submit
- GitHub repository link containing these files.
- Scoring rule (described above).
- A screenshot or text copy of one game run and one word-count run.

Before submitting, test the program on your own computer and make sure the repository is public or otherwise viewable by your mentor.
