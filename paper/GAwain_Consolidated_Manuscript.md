# GAwain: Daily Study Task Prioritizer Using a Genetic Algorithm

Raven L. Cosning  
Department of Computer Science  
Mindanao State University-Iligan Institute of Technology  
Iligan City, Philippines

**Abstract—** Managing academic tasks with competing deadlines becomes difficult when students have limited study time. This study presents GAwain, a daily study task prioritizer using a genetic algorithm (GA). Academic tasks are divided into smaller study parts and prioritized according to remaining workload, deadline proximity, grade weight, and subject units. The algorithm selects study parts under a specified daily hour limit. Its performance was evaluated against exhaustive search using constructed workload scenarios and randomly generated task lists. The GA achieved optimal fitness in all ten runs for each of the three workload scenarios and in 198 of 200 random task lists. Exhaustive search was faster in the two smaller scenarios, while the GA required less execution time in the overloaded scenario. The daily simulation demonstrated how study plans adjust as workloads and deadlines change. These findings support the feasibility of using a GA for daily academic task prioritization under the tested conditions.

**Keywords—** genetic algorithm, study planning, task prioritization, constrained optimization, exhaustive search.

## I. INTRODUCTION

University students manage academic tasks from several courses, each with different deadlines, required effort, and contributions to their grades. Effective time management is associated with academic achievement and well-being [1], [2], while effective study strategies contribute to goal achievement without necessarily requiring longer study hours [3]. Academic demands, including examinations, assignments, and competing deadlines, also contribute to student fatigue and burnout [4]. In the Philippine context, Lagria and Grepo [5] identified academic requirements as recurring sources of workload and stress among university students during remote learning.

When available study time is limited, students must decide which tasks to prioritize and how much time to allocate to each. This presents an opportunity to apply computational optimization to daily study planning. The proposed approach aligns with Sustainable Development Goal (SDG) 4, Quality Education, through academic planning support [6], and SDG 3, Good Health and Well-Being, through consideration of daily study-hour limits [7].

Genetic algorithms (GAs), introduced by Holland [8], are population-based search methods that improve candidate solutions through selection, crossover, and mutation [9]. Previous applications in personal study planning include automated study timetable generation by Jatobá and Lacerda [10] and workload scheduling by Tordesillas Quintana [11]. Hernández et al. [12] applied a GA to educational material selection under study-time constraints, while Tsamis et al. [13] investigated constrained educational resource allocation. Other applications include pagkAIn for budget-constrained meal planning [14], Bundle AI for product selection under multiple constraints [15], and the binary puzzle [16].

Drawing inspiration from these applications, this study presents GAwain, a daily study task prioritizer using a genetic algorithm. Rather than constructing a complete study timetable or selecting educational resources, GAwain identifies which pending academic tasks to work on within a specified daily study-hour limit. Task priorities are determined by remaining workload, deadline proximity, grade weight, and subject units. The daily simulation updates the plan as workloads and deadlines change.

The study aims to evaluate the feasibility of using a genetic algorithm for daily academic task prioritization. Solution quality is assessed against exhaustive search using constructed workload scenarios and randomly generated task lists. The evaluation also examines the effects of varying daily study-hour limits, algorithm convergence, daily replanning, and search effort.

## II. METHODOLOGY

The conceptual framework of GAwain is presented in Fig. 1. The process begins with the academic task list and the daily study-hour cap. Tasks are divided into smaller study parts and assigned priority scores before being processed by the genetic algorithm. The algorithm searches for a daily plan based on the fitness function and returns the selected tasks with their allocated study hours. In the daily simulation, the remaining workload and deadlines are updated before generating the next day's plan.

[Insert approved conceptual framework here; visual refinement pending.]

Fig. 1. Conceptual framework of GAwain.

### A. Problem and Input

GAwain formulates daily study planning as a constrained task selection problem. Each academic task is represented by six attributes: name, subject, required hours, days remaining, grade weight (percentage of the course grade), and subject units. The user specifies a daily study-hour cap, with a default value of six hours. The objective is to maximize the total priority score of selected study parts while respecting the daily time constraint.

To accommodate tasks requiring more time than the available daily hours, each task is divided into two-hour parts, with the final part containing the remaining duration. For example, a five-hour task is divided into parts of two, two, and one hour. Each part retains the deadline, grade weight, and subject units of the original task. The total remaining hours of the original task are used when calculating urgency to account for its overall workload.

This representation allows partial completion of academic tasks and assumes that the required work is divisible into smaller study periods.

### B. Scoring and Fitness

The priority of each study part is determined by three factors: urgency, grade weight, and subject units. Urgency accounts for the remaining workload relative to the approaching deadline, while grade weight represents the contribution of a task to the course grade. Subject units account for the relative academic weight of each course.

The urgency of part $i$ is calculated as

$$u_i=\frac{H_i}{\max(d_i,0.5)}\tag{1}$$

where $H_i$ is the total remaining hours of the original task and $d_i$ is the number of days left before its deadline. A minimum denominator of 0.5 prevents division by zero and increases urgency as the deadline approaches, up to the urgency corresponding to a half-day remaining.

The priority score of each part is then calculated as

$$s_i=\frac{u_i g_i n_i}{\max_j(u_jg_jn_j)}\tag{2}$$

where $g_i$ is the grade weight and $n_i$ is the number of subject units. Dividing by the highest raw score normalizes the priority scores to a range of 0 to 1 for the positive task attributes used in the study. Parts belonging to the same task receive equal priority scores regardless of their individual durations.

A candidate daily plan is represented by a binary vector $\mathbf{x}$, where $x_i=1$ indicates selection of part $i$ and $x_i=0$ otherwise. The fitness function is defined as

$$F(\mathbf{x})=\sum_i s_ix_i-2\max\left(0,\sum_i h_ix_i-C\right)\tag{3}$$

where $h_i$ is the duration of part $i$ and $C$ is the daily study-hour cap. The first term rewards the selection of high-priority parts, while the second penalizes plans exceeding the time limit.

Rather than immediately discarding plans that violate the constraint, a penalty-based approach guides the search toward feasible solutions [17]. Since each normalized part score is at most 1, a penalty of 2 points per excess hour ensures that an over-cap plan cannot be globally optimal under the integer-hour conditions used in the experiments. Removing a selected part from an over-cap plan reduces its penalty by at least 2 points while reducing its priority score by at most 1 point.

### C. Genetic Algorithm

Each study part corresponds to a gene in the binary chromosome defined in Section II-B. The algorithm begins with a population of 100 randomly generated chromosomes, each evaluated using the fitness function in (3).

Tournament selection is used to select parents. Three individuals are randomly sampled from the population, and the individual with the highest fitness is selected. Offspring are generated through one-point crossover with a probability of 0.9, followed by bit-flip mutation with a probability of 0.03 per gene.

Elitism preserves the two highest-scoring individuals from each generation by transferring them unchanged to the next population. While crossover combines existing solutions, mutation introduces variation into the population.

The algorithm evaluates 200 generations and returns the chromosome with the highest fitness encountered throughout the search. The selected study parts are then combined into their respective tasks, with the allocated hours reported for each task.

Table I summarizes the default configuration used in the experiments.

TABLE I. GENETIC ALGORITHM SETTINGS

| Parameter | Value |
|---|---:|
| Population size | 100 |
| Generations | 200 |
| Crossover rate | 0.90 |
| Mutation rate per gene | 0.03 |
| Elites | 2 |
| Tournament size | 3 |
| Part size | 2 h |
| Default daily cap | 6 h |

### D. Daily Replanning

GAwain generates a study plan for one day at a time. At the end of each simulated day, the allocated study hours are deducted from the corresponding tasks, and the remaining time before each deadline is reduced by one day.

Completed tasks are removed from the task list, while unfinished tasks whose deadlines have passed are excluded from subsequent plans. Tasks due on the current day remain eligible for selection.

The remaining tasks are divided into study parts again, and their priority scores are recalculated based on the updated workload and deadlines. The genetic algorithm then generates a new daily plan using the updated task list.

The simulation assumes full completion of the allocated study hours for each day. This approach allows the daily plan to adapt to changes in the remaining academic workload.

### E. Experimental Setup

Three workload scenarios were constructed to evaluate GAwain under different academic demands: normal (11 parts), exam week (21 parts), and overloaded (30 parts). These scenarios were based on the author's academic subjects, with estimated task durations and grade weights and subject units obtained from course information where available. The remaining values were assigned for experimental purposes.

Exhaustive search was used to determine the optimal fitness by evaluating all $2^n$ possible plans, where $n$ is the number of study parts. A NumPy-vectorized implementation was used for the three workload scenarios and randomized experiments, while a pure Python implementation was used for the daily cap test and daily simulation. A GA run was considered to have achieved optimal fitness when its fitness differed from the maximum obtained through exhaustive search by less than $10^{-6}$.

Each workload scenario was evaluated using a six-hour daily cap across ten GA runs with random seeds from 0 to 9. The highest fitness, number of runs achieving optimal fitness, and mean execution time were recorded. For the execution-time comparison, exhaustive search was run three times per scenario following one untimed warm-up. Both solvers received the same precomputed study parts and priority scores, and elapsed times were measured in milliseconds using Python's `time.perf_counter()`. The GA timing includes initialization of the seeded random-number generator but excludes task preprocessing and final plan formatting.

The effect of varying the daily cap was examined using the exam-week scenario at four, six, eight, and ten hours, with ten GA runs per configuration. Convergence was examined by recording the best fitness at each generation for one run per scenario using seed 0.

A seven-day simulation was conducted using the exam-week scenario and random seed 0 to examine how GAwain responds to changes in workload and deadlines. A six-hour daily cap was maintained throughout the simulation, and the fitness of each daily plan was compared with the optimum for that day's remaining tasks.

To extend the evaluation beyond the three constructed scenarios, 200 random task lists containing four to eight tasks and a maximum of 20 study parts were generated using a fixed seed of 2026. Task durations, deadlines, grade weights, and subject units were sampled from predefined sets. Each list contained a total workload exceeding the six-hour cap and was evaluated using one GA run against exhaustive search.

Finally, the effect of search effort was examined using 100 selected random task lists generated through the same procedure. Cases with at least three maximum-scoring parts and an optimal fitness of 3.0 (within the matching tolerance) were excluded to focus the evaluation on instances outside this predefined category. Four population sizes (10, 20, 50, and 100) and five generation limits (5, 10, 25, 50, and 200) were evaluated, producing 20 parameter configurations and a total of 2,000 GA runs. The proportion of runs achieving optimal fitness was recorded for each configuration.

The experiments were implemented in Python 3.14 and executed on a Windows desktop with an AMD Ryzen 5 3500X processor and 16 GB of RAM. The revised timing benchmark used Python 3.14.5. Fixed random seeds were used throughout the GA experiments to support reproducibility.

## III. RESULTS AND DISCUSSION

### A. GA versus Exact Search

Table II presents the performance of GAwain across the three workload scenarios using a daily cap of six hours. The GA achieved the optimal fitness determined through exhaustive search in all ten runs for each scenario, including the overloaded scenario containing 30 study parts.

TABLE II. GA VERSUS EXACT SEARCH (CAP = 6 H)

| Scenario | Parts | Exact best | GA best | Matched | Mean time (ms) GA / Exact |
|---|---:|---:|---:|---:|---:|
| Normal | 11 | 3.1250 | 3.1250 | 10/10 | 182 / 0.1 |
| Exam week | 21 | 2.9921 | 2.9921 | 10/10 | 207 / 34 |
| Overloaded | 30 | 3.1310 | 3.1310 | 10/10 | 224 / 15,985 |

Exhaustive search was faster in the normal and exam-week scenarios, requiring mean execution times of 0.1 and 34 ms compared with 182 and 207 ms for the GA. In the overloaded scenario, which contained approximately 1.07 billion possible binary combinations, exhaustive search required 15,985 ms, while the GA required 224 ms. The increase in execution time across the three scenarios was considerably smaller for the GA. These observations describe the performance of the two implementations under the tested conditions rather than establish a general performance crossover point.

As an example, the first daily plan generated for the exam-week simulation allocated three hours to the CSC145 final examination review, two hours to the CSC171 project, and one hour to the CSC181 examination review. The resulting plan used the full six-hour allocation and achieved a fitness of 2.9921.

### B. Daily Cap and Convergence

Increasing the daily study-hour cap from four to six, eight, and ten hours increased the optimal fitness from 2.3968 to 2.9921, 3.5873, and 4.1825, respectively. The optimal solutions returned by exhaustive search used the full available study time at every tested cap, and the GA achieved optimal fitness in all ten runs per configuration. With additional available hours, more study parts could contribute to the total priority score.

Fig. 2 presents the convergence behavior of one GA run for each workload scenario. The highest recorded fitness was reached at generations 3, 11, and 17 for the normal, exam-week, and overloaded scenarios, respectively. In these runs, the algorithm achieved optimal fitness well before the specified limit of 200 generations.

[Insert original convergence graph, docs/fig1_convergence.png, here. Visual review pending.]

Fig. 2. Best fitness over generations for one GA run per scenario (six-hour cap; logarithmic generation axis).

### C. Seven-Day Simulation

The exam-week scenario was simulated over a maximum of seven days using a daily cap of six hours. The GA achieved optimal fitness on all six days for which study plans were generated.

Of the initial 38 hours of academic workload, 36 hours were allocated across six daily plans. The remaining two hours belonged to the FPE101 examination review, which was excluded on the fifth day after its deadline had passed.

This result illustrates how daily task selection operates under competing deadlines and limited study time. Although each daily plan achieved optimal fitness for its remaining task list, maximizing daily priority did not guarantee completion of every task before its deadline. Priority scores also changed throughout the simulation as the remaining workloads and deadlines were updated.

### D. Random Task Lists

The GA achieved optimal fitness in 198 of the 200 randomly generated task lists, corresponding to a match rate of 99%. The lists contained between 13 and 20 study parts, with an average of 18.3 parts.

Of the 200 lists, 120 satisfied the predefined criterion based on the number of maximum-scoring parts and an optimal fitness of 3.0. Both runs that missed the optimum occurred within this category. The GA achieved optimal fitness in all 80 remaining instances.

The largest recorded fitness difference was 0.6940, and the largest relative difference was 23.13%. Although the overall match rate was high, the two unsuccessful runs demonstrate variation in solution quality. Since each list was evaluated once, the experiment does not establish the frequency of unsuccessful runs for individual instances.

### E. Search Effort and Reliability

Table III presents the proportion of GA runs achieving optimal fitness across different population sizes and generation limits.

TABLE III. PERCENTAGE OF GA RUNS ACHIEVING OPTIMAL FITNESS

| Population / Generations | 5 | 10 | 25 | 50 | 200 |
|---:|---:|---:|---:|---:|---:|
| 10 | 1% | 1% | 12% | 13% | 64% |
| 20 | 2% | 7% | 25% | 46% | 87% |
| 50 | 5% | 33% | 79% | **92%** | **98%** |
| 100 | 10% | 58% | **93%** | **96%** | **100%** |

Higher population sizes and generation limits generally produced higher match rates. A population of 10 with five generations achieved optimal fitness in only 1% of the tested instances. Increasing the population to 50 and the generation limit to 200 resulted in a match rate of 98%.

The configuration of 100 individuals and 200 generations achieved optimal fitness across all 100 selected task lists. These findings support the use of the default GA configuration for the workload sizes examined in this study.

The random-list and search-effort experiments used the same instance generation procedure and included overlapping task lists. Their results therefore represent complementary evaluations rather than independent validation.

### F. Limitations

The evaluation used constructed workload scenarios and randomly generated task lists rather than academic records collected from students. Task durations were estimated, while some grade weights and subject units were assigned for experimental purposes.

The priority formulation and penalty coefficient were fixed throughout the experiments. Their individual effects were not examined through sensitivity analysis.

Exhaustive search served as the benchmark for evaluating solution quality. Although the GA required less execution time in the overloaded scenario, the results do not establish its general computational superiority. No additional optimization methods were included in the comparison.

GAwain focuses on daily task selection rather than optimization across an entire academic schedule. The present implementation also does not incorporate individual study preferences or actual task completion feedback. Evaluation with university students would provide further insight into its practical applicability.

## IV. CONCLUSION

This study presented GAwain, a genetic algorithm-based approach to daily academic task prioritization under a specified study-hour limit. The algorithm achieved optimal fitness in all ten runs for each of the three constructed workload scenarios and in 198 of 200 randomly generated task lists. The default configuration of 100 individuals and 200 generations also achieved optimal fitness across all 100 selected instances in the search-effort experiment.

Exhaustive search required less execution time in the normal and exam-week scenarios, while the GA required substantially less time in the overloaded scenario. The daily simulation demonstrated how study plans adjust to changes in workload and deadlines.

The findings support the feasibility of genetic algorithms for daily academic task prioritization under the conditions examined in this study. Future work includes evaluation using actual student workloads, comparison with other optimization methods, incorporation of individual study preferences and completion feedback, and development of a graphical user interface.

## USE OF GENERATIVE AI

The author used Claude and ChatGPT as assistive tools throughout the research and manuscript preparation process. The author reviewed and edited the resulting content and takes full responsibility for the final paper.

## ACKNOWLEDGMENT

The author would like to acknowledge Mindanao State University-Iligan Institute of Technology and the Department of Computer Science for their support in the conduct of this project.

## REFERENCES

**Working citation order only — final IEEE bibliographic metadata and BibTeX verification pending.**

[1] C. A. Wolters and A. C. Brady, “College students' time management: A self-regulated learning perspective,” 2021. https://doi.org/10.1007/s10648-020-09519-z

[2] B. Aeon, A. Faber, and A. Panaccio, “Does time management work? A meta-analysis,” 2021. https://doi.org/10.1371/journal.pone.0245066

[3] M. Theobald, “Study longer or study effectively? Better study strategies can compensate for less study time and predict goal achievement and lower negative affect,” 2025. https://doi.org/10.1111/bjep.12725

[4] Bakker and Mostert, “Study Demands–Resources Theory: Understanding Student Well-Being in Higher Education,” 2024. https://doi.org/10.1007/s10648-024-09940-8

[5] Lagria and Grepo, “Understanding Student Experiences in Remote Learning Setup: Qualitative Analysis of Causes and Coping Mechanisms for Workload, Stress and Fatigue,” 2025. https://doi.org/10.54941/ahfe1006649

[6] United Nations, SDG 4. https://sdgs.un.org/goals/goal4

[7] United Nations, SDG 3. https://sdgs.un.org/goals/goal3

[8] J. H. Holland, Adaptation in Natural and Artificial Systems, 1975.

[9] S. Katoch, S. S. Chauhan, and V. Kumar, “A review on genetic algorithm: Past, present, and future,” 2021. https://doi.org/10.1007/s11042-020-10139-6

[10] V. M. G. Jatobá and W. L. S. Lacerda, “Construção de um plano de estudos automatizado utilizando algoritmos genéticos,” 2014. https://www.academia.edu/29686582/Constru%C3%A7%C3%A3o_de_um_plano_de_estudos_automatizado_utilizando_algoritmos_gen%C3%A9ticos

[11] Tordesillas Quintana, iOS application for time management optimization using genetic algorithms, undergraduate thesis, 2020. https://oa.upm.es/63871/

[12] Hernández, Franulic, and Jiménez, “A Genetic Algorithm for Student Academic Resource Allocation,” preprint, 2026. https://arxiv.org/abs/2607.23316

[13] Tsamis et al., “A multi-constrained knapsack approach for educational resource allocation: Genetic algorithm with category-specific optimization,” 2025. https://doi.org/10.3390/electronics14193898

[14] L. K. S. Sistona and O. E. Llantos, “pagkAIn: Designing an AI-based meal planner for school food courts with genetic algorithm,” 2026. https://doi.org/10.1016/j.procs.2026.07.020

[15] A. N. Carloman, U. V. W. Bermudo, E. M. Estilloso, and O. E. Llantos, “Bundle AI: An application of multiple constraint knapsack problem (MCKP) through genetic algorithm (GA),” 2024. https://doi.org/10.1016/j.procs.2023.12.153

[16] R. A. B. Balagbis and O. E. Llantos, “Solving the binary puzzle with genetic algorithm,” 2024. https://doi.org/10.1016/j.procs.2024.03.084

[17] Lagaros et al., “Constraint handling techniques for metaheuristics: A state-of-the-art review and new variants,” 2023. https://doi.org/10.1007/s11081-022-09782-9
