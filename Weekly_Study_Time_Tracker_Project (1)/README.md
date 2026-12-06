# Weekly Study Time Tracker

## Project overview
A menu-driven Python application for recording and analysing study time over one week. It uses a `StudySession` class, CSV storage, NumPy, Pandas and Matplotlib.

## Files
- `weekly_study_tracker.py` — complete Python program
- `study_log.csv` — sample data (12 sessions, 3 subjects, 7 days)
- `subject_study_chart.png` — bar chart of subject totals
- `day_study_chart.png` — line chart of day totals
- `Weekly_Study_Time_Tracker_Report.pdf` — complete written report

## Requirements
Python 3.9 or newer is recommended.

Install the required libraries:
```bash
python -m pip install numpy pandas matplotlib
```

## How to run
1. Download or extract all project files into the same folder.
2. Open a terminal or command prompt in that folder.
3. Run:
   ```bash
   python weekly_study_tracker.py
   ```
4. Choose a menu option from 1 to 5.
5. The program reads and updates `study_log.csv`. New records are appended; existing records are not overwritten.

## CSV format
The columns are `day`, `subject`, and `minutes`.
Day numbers: 1=Monday, 2=Tuesday, 3=Wednesday, 4=Thursday, 5=Friday, 6=Saturday, 7=Sunday.

## Sample data analysis
- Total study time: 555 minutes
- Average per session: 46.25 minutes
- Longest session: 70 minutes

### Total minutes by subject
subject
Python         210
Mathematics    185
Physics        160

### Total minutes by day
day
Monday        80
Tuesday       90
Wednesday     90
Thursday      55
Friday        85
Saturday     105
Sunday        50

## Testing and expected results
1. **Valid entry:** choose option 1, enter day `1`, subject `Python`, minutes `45`. Expected: `Study session saved successfully.` The record is appended to the CSV.
2. **Invalid minutes:** choose option 1 and enter minutes `-10` (or `abc`). Expected: a clear validation message; no record is saved.
3. **Missing CSV:** temporarily rename or move `study_log.csv`, then choose option 2 or 3. Expected: `No CSV file was found yet` or a clear message that the file is missing. When a session is added, the program creates a new CSV with a header.

## Two observations from the charts
1. Python has the highest total study time among the three subjects in the sample data.
2. Saturday has the highest recorded study time by day (105 minutes), while Sunday has the lowest (50 minutes).

## Notes
- The day-wise chart includes all seven days in Monday-to-Sunday order. Days without records would appear as zero.
- `plt.show()` opens the charts. The program also saves chart images in the current folder.
