# Marketing A/B Test — Results

**Scenario:** 3,200 synthetic visitors in a 50/50 randomized educational example. Not a real product experiment.

- Control: 133/1600 = **8.31%** conversion.
- Treatment: 203/1600 = **12.69%** conversion.
- Absolute treatment minus control: **+4.37 percentage points**.
- Relative lift vs control: **+52.6%**.
- Two-sided pooled two-proportion z-test: **p = 0.0001**.
- Approximate unpooled 95% CI for absolute difference: **[+2.26, +6.49] percentage points**.
- 50/50 sample-ratio check: **p = 1.000**.

## Decision
The two-sided test rejects equal conversion rates at the 5% threshold. Do not promote solely on p-value: evaluate purchase value, margins, sample size planning and risks before any real rollout.

## Assumptions
Independent visitor observations, fixed-analysis plan, randomized variants, binary outcome. Approximate Wald interval is for illustration; choose a more robust interval for rare outcomes or small samples. No evidence about real advertising effectiveness is implied.
