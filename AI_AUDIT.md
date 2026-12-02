# AI_AUDIT — Team AI Verification Log

**Course:** CS 4379H Cryptography, Fall 2026  
**Team Name / Number:** Group 5  
**Paper:** LSB Steganography Using Pixel Locator Sequence with AES  
**AI Assistant(s) Used:** Claude Sonnet 5, Gemini Nano Banana, Claude Opus 5

---

## How to Use This Log

AI use in this project is **required, not banned**. Every AI output your team relies on (a claim you repeat, a citation you include, code you commit, an idea you adopt) must appear here as one row, whether or not it turned out to be correct. You do not need to log throwaway drafts or outputs you discarded without using.

One log per team, kept in the root of your GitHub repository and updated as you work, not reconstructed at the end. Commit history should show it growing over the semester. The completeness and honesty of this log is graded under Project Code; catching an AI error earns credit, hiding one costs it.

---

## Categories

| Code | Category Description |
| :--- | :--- |
| **FC** | Fabricated citation (paper, author, or venue that does not exist or does not say what was claimed) |
| **NA** | Nonexistent API or function (library, method, flag, or parameter that does not exist) |
| **MR** | Misstated result (real source, but the number, finding, or claim is wrong) |
| **CW** | Code runs but is wrong (executes without error, output is incorrect) |
| **OC** | Overclaim (true in a narrow case, stated as general) |
| **OK** | Verified correct (the output survived verification) |

---

## Log

*Roles include:* `Reviewer`, `Archaeologist`, `Student Researcher`, `Reproducibility Checker`, `Quanta Correspondent`. Add rows as needed.

| # | Date | Role | What the AI claimed or produced (short quote or summary) | Category | Verified? (yes / no / partially) | How you checked it (source, test, experiment) | Team Member |
|---|------|------|----------------------------------------------------------|----------|----------------------------------|---------------------------------------------|-------------|
| 1 | 2026-09-27 | Reproducibility Checker | A .md plaintext conversion of the AI_AUDIT.docx file provided for us | OK | yes | Text was copied and pasted into Obsidian to validate the .md format before being added to the repo | Aaron Espinoza |
| 2 | 2026-10-5 | Quantra Correspondent | A cartoon image demonstrating an application of our paper's steganographic techniques | OK | yes | Upon review, the image's portrayal was accurate and amused us | Aaron Espinoza |
| 3 | 2026-11-4 | Reproducibility Checker | Suggestions for how to reorganize repository directories and code for making the CLI tool.| OK | yes | I checked the AI response before writing code and reorganizing the repo structure to make sure it made sense. The AI output was not just copied and pasted. Ran the program to make sure my changes worked. | John Mattes |
| 4 | 2026-11-27 | Reproducibility Checker | Generated code to refactor original project to use password-seeded ordering of message bits instead of a separate PLS file. | OK | yes | Checked the generated code before implementing. After refactoring, ran the project with suggested code changes multiple times to ensure code works as intended. | John Mattes |
| 5 | 2026-11-27 | Reproducibility Checker | A guide to implement an improved bit-packing method for storing our PLS file. It contained a playbook and methods for me to use to help verifying the output. | OK | yes | Since I didn't have it code for me, I verified the claims by looking into the functions and steps that it was suggesting to ensure what it was telling me is true. | Aaron Espinoza |
| 6 | 2026-11-29 | Student Researcher | Claimed to find proper foundational and contemporary works from the original paper. | OK | yes | Looked into the papers given and verified that the proper citiations exists. | Aaron Espinoza |
| 7 | 2026-11-21 | Student Researcher |Claimed that dropping the hex encoding would significantly reduce distortion within the image. |OK  |yes |By removing hex encoding and switching to UTF-8, one byte of the message costs 2.7 pixels rather than 6. | Skylar McCauley| 
| 8 | 2026-11-29 |Reproducibility Checker |Claimed that removing hex encoding would also reduce the amount of memory required to encode a message within an image. |OK |yes |Using UTF-8 over hex yields a small improvement in memory usage. | Skylar McCauley |
| 9 | YYYY-MM-DD | | | | | | |
| 10 | YYYY-MM-DD | | | | | | |

---

## End-of-Semester Summary

* **Total AI outputs logged:** 8
* **Verified correct:** 8
* **Failed verification:** 0  

### The Two Most Consequential AI Failures
*(Present these in Task 6, lessons learned)*

* **Failure 1:** [Describe failure, impact, and how it was caught] 
* **Failure 2:** [Describe failure, impact, and how it was caught]  

### Verification Habit
* **Which verification habit saved your team the most time?** Doing our tests and analysis and asking an AI model to verify our findings helped as a quick sanity-check.
