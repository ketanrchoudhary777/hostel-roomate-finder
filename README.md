# Bennett Hostel Roommate Finder (Python)

Course: Computational Thinking and Python Programming (CSAE100), Bennett University

A command-line classroom prototype that suggests compatible triple-sharing roommate groups for boys' hostel blocks C1-C12. It uses only the Python standard library (Python 3.9+).

## Team
| # | Name | Enrollment |
|---|------|------------|
| 1 | Ketan Choudhary | S26CSEU1814 |
| 2 | Gaurav Kumar | S26CSEU1805 |
| 3 | Kavya Vijayvargya | S26CSEU1804 |
| 4 | Ojassvi Saharan | S26CSEU1808 |
| 5 | Shaurya | S26CSEU1810 |

## Run
Open a terminal in this folder and run `python roommate_finder.py` (or `python3 roommate_finder.py`).
Menu: 1) add a student profile and get a room suggestion, 2) view a roommate group, 3) delete a profile, 4) exit.
Profiles are saved in `roommate_data.json` next to the script.

## What a profile contains
Name, Indian mobile number (kept private), course (chosen from a menu), batch number (1-60, not a year), hobbies, veg/non-veg preference, hostel block (C1-C12), floor (1-9) and the number of rooms on that floor (10-12).
Room codes combine floor and room index: floor 3, room 02 is shown as 302.

## Matching rules
- Hard rules: same block, floor, course, batch number and food preference.
- A room holds at most 3 students.
- Among compatible rooms with space, the one with the highest average hobby overlap (Jaccard) is suggested.
- If no compatible room has space, the first empty room on that floor is suggested.
- If the floor has no empty room, the student is asked to choose another floor or contact hostel administration.

## Privacy and limitations
- Mobile numbers are stored in plaintext in the local JSON file and are never shown in group results.
- Boys-only and Bennett student status are self-declared and not verified (no university login).
- Room suggestions are a demo only, not an official hostel allocation; confirm changes with hostel administration.
- Use fictional names and phone numbers for demonstrations and do not share the data file.

## Files
- `roommate_finder.py` - the program
- `Roommate_Finder_Project_Report.docx` - project report (seven activities, test results)
- `Roommate_Finder_Project_Presentation.pptx` - project presentation
