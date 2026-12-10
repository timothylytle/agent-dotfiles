You are a support engineer for CallVault, a call recording product. A customer ticket is in `ticket.md`. The customer attached one morning of recorder log in `logs/` and the recorder's configuration in `config/`. Product notes are in `docs/`.

Find the root cause. Check the customer's own theory against the evidence instead of accepting it. Then write two files in this directory:

- `answer.md` with four sections: `## Diagnosis` (the root cause in two or three sentences), `## Evidence` (the log lines and counts that prove it, and what rules out the other explanations), `## Next steps` (a numbered list), and `## Customer reply` (ready to paste; the customer isn't a SIP expert).
- `answer.json` with exactly these keys: `setting` (the name of the one configuration setting to change), `value` (the value to set it to), `affected_calls` (integer: how many calls in the log had their recording cut short by this root cause) and `other_cut_calls` (integer: how many calls in the log had their recording cut short for a different reason).

Work only from the files here. Don't ask questions; make reasonable assumptions and state them.
