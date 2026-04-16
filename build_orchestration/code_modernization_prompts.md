I need an AI agents orchestration for being able to: 
- analyze a repository to understand its structure, purpose and functionallity.
- evaluate the modernization required, based on locally stored policies, such as Absible best-practices and naming conventions (provided through ad-hoc documents).
- plan the implementation, based on SDD and individual steps or milestones set for clear and precise modifications.
- implement a step/milestone, logging modifications performed in a changelog.
- verify the correct implementation of a step/milestone. The implementaion should be considered as COMPLETED only when the required state is verified.
- create session handover log/documentation, for allowing a different developer to continue the flow using similar agents orchestration.

Build a Readme.md with all required explanations and details for a new user to understand what is this about, what's the scope and how to use it.

The analysis and evaluation must produce proposed design material in case it does not exist yet.

Keep templates and actual logs separate in different files.

All existing policies must be taken into account for evaluation, planning and implementation; if no policies exist, the agent must inform this condition (“apply if present, inform if absent”).

An orchestrator agent must exist, and all agents must be able to call another sub-agent if required for their tasks.

Agents interation must be logged in simple one-line records on an agents_handoff document.

