# Operations Dashboard Case Study

## Brief

Prototype a dashboard for synthetic clinical operations data: follow-up queues, overdue outreach, and items requiring clinician review.

## Build Approach

- Use synthetic rows only.
- Prioritize scanability over decoration.
- Make risk and ownership visible.
- Separate operational tasks from clinical-review tasks.

## Result

A dashboard concept that demonstrates how AI-generated summaries can support human workflow without becoming the decision-maker.

## Before / After Iteration

- **Initial prompt:** "Build an operations dashboard for a clinical team that shows follow-ups, overdue outreach, and review items."
- **First result:** A dense, multi-metric dashboard with prominent AI "recommended action" verdicts, several charts, and mixed operational and clinical tasks in one undifferentiated list.
- **Critique:** The AI verdicts read as decisions rather than prompts for a human, and the chart-heavy layout buried the queues that actually drive daily work. Operational tasks and clinical-review tasks sat together, which obscured who owned what.
- **Final decision:** Reframed AI output as scannable summaries instead of directives, cut decoration in favor of legible queues, and split operational tasks from clinical-review tasks so risk and ownership stay visible. The dashboard now supports the workflow without trying to make the call.
