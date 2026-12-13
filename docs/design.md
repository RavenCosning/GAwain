# GAwain: Frozen Design

| Item | Value |
| --- | --- |
| Daily cap | 6 hours (user input, default 6) |
| Part size | 2 hours |
| Urgency | hours remaining ÷ max(days left, 0.5); split parts use the whole task's remaining hours |
| Task score | (urgency × grade weight × units) ÷ largest such value in the list |
| Fitness | sum of chosen task scores − 2 × hours over the cap |
| Chromosome | 0/1 list, one bit per part (1 = do today) |
| Work style | focused blocks, plan recalculated every day |
| Language | Python; command-line core (a Streamlit GUI was planned but is not included) |

Out of scope: weekly planning, preferences, feedback.