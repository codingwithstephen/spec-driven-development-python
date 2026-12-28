# Tasks: the command line

One outcome and one check each. The app works after every task.
T7 comes after T6 because its check needs clear mistakes.

| Task | Outcome | Rules | Check |
|---|---|---|---|
| T1 | Read and show amounts exactly | R2 | pytest -k r2 |
| T2 | Make a group, in a chosen file | R1, R7 | pytest -k "r1 or r7" |
| T3 | Add and list expenses | R3 | pytest -k r3 |
| T4 | Show balances | R4 | pytest -k r4 |
| T5 | Show who pays whom | R5 | pytest -k r5 |
| T6 | Turn every mistake into one clear line | R6 | pytest -k r6 |
| T7 | Remove an expense | R8 | pytest -k r8 |

## For every task
1. Give the assistant this task and the rules it names. Not the whole list.
2. Run its check, then all the earlier ones.
3. Read the change. Commit it.
4. Start the next task with the spec, not with the old conversation.
