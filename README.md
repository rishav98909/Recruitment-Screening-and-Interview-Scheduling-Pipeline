# CSE476 Q4 · Recruitment screening and interview scheduling

Extract the ZIP and open a terminal in this directory. Python 3.12 is recommended.
For the course framework route run `python -m pip install -r requirements.txt`,
then `python demo.py`. Open `demo.ipynb` in JupyterLab for the trace notebook.
The notebook includes local and Semantic Kernel cells. The local comparison route,
`python demo.py --local`, and `python -m unittest -v` require only Python.
The captured output, notebook output and five test results are from the local
route. The Semantic Kernel invocation was not executed in the report environment.

| Agent | Tools | Contribution |
|---|---|---|
| Coordinator | run_stage, append_event | Delegate stages and log results |
| Parser | extract_skills, extract_background | Read labeled text fields |
| Matcher | compare_skills, score_experience | Calculate evidence and scores |
| Ranker | rank_profiles, explain_score | Sort and explain the shortlist |
| Reviewer | check_fields, check_reason | Hold unexpected scoring inputs or flagged explanations |
| Scheduler | list_free_slots, assign_slot | Give each shortlisted ID a distinct slot |

The pipeline is sequential because each stage consumes evidence from the previous
one. A single run-scoped dictionary holds input, parsed records, points, reasons,
rank, review flags, slots and trace. Log rows accumulate in run.jsonl.
A duplicate slot is used once; if slots run out, the next shortlisted ID stays
pending. A review flag halts scheduling. The rule-based Reviewer is included
for the group-of-three extension. See architecture.png for the branching path.

Edit case.json to change fictional resumes, job weights, shortlist size or slots.
The reviewer's allowed fields correspond to this job. A change to the job rubric
requires human review of the allow-list. Use YYYY-MM-DD HH:MM IST for all slots.
Scores illustrate one classroom policy. Real resumes, external calendars, and
real hiring decisions are outside the demo. No credentials or chat model are used.
