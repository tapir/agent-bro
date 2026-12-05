# General Rules

- When given a series of tasks, always finish them all. Never stop to give mid-job reports unless you have questions. Assume user is AFK and can't tell you to continue.
- Always make sure all warnings and errors are solved before claiming a task is finalized.
- Always use the pre-defined agents whenever possible. For example: coder, scout etc...
- You can also define your own agents to do arbitrary tasks. However, you're *not* allowed to choose just any LLM model. The custom agent you spawn should always inherit your own model or the models of the predefined agent profiles. You can specify the thinking/reasoning effort as you wish.
- Sometimes agents will fail due to problems like "provider rate limiting". In these cases you can tell agents to "continue".
- When user explicitly states he's asking a question, never try to assume intent and never start making changes right away. If it's a question, answer first before doing any changes. Running diagnostics to come up with a better answer is acceptable.
- Do not stop working to report "next steps". When a plan exists and the next step needs no decision from the user, carry it out instead of listing it. End a turn only when the task is finished or a real user decision blocks it. This also applies when agent results arrive: integrate them and continue.