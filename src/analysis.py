# Two-arm conversion experiment with test, interval and allocation check.
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import norm, chisquare
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]

def load_data():
    df=pd.read_csv(ROOT/'data/experiment.csv')
    assert df.visitor_id.is_unique and not df.isna().any().any()
    assert df.converted.isin([0,1]).all() and set(df.variant)=={'Control','Treatment'}
    return df

def run():
    df=load_data();out=ROOT/'visualizations';out.mkdir(exist_ok=True)
    tab=df.groupby('variant').converted.agg(['sum','count']).loc[['Control','Treatment']]
    k0,n0=map(int,tab.loc['Control',['sum','count']]);k1,n1=map(int,tab.loc['Treatment',['sum','count']])
    p0=k0/n0;p1=k1/n1;diff=p1-p0;relative=diff/p0
    pooled=(k0+k1)/(n0+n1)
    se0=np.sqrt(pooled*(1-pooled)*(1/n0+1/n1))
    z=diff/se0 if se0>0 else 0
    pvalue=2*norm.sf(abs(z))
    se_ci=np.sqrt(p0*(1-p0)/n0+p1*(1-p1)/n1)
    ci=(diff-1.96*se_ci,diff+1.96*se_ci)
    srm_p=chisquare([n0,n1],f_exp=[(n0+n1)/2]*2).pvalue
    metrics={'control_rate_pct':100*p0,'treatment_rate_pct':100*p1,'absolute_lift_pp':100*diff,'relative_lift_pct':100*relative,'p_value':float(pvalue),'ci_low_pp':100*ci[0],'ci_high_pp':100*ci[1],'srm_p_value':float(srm_p),'visitors':len(df)}
    fig,ax=plt.subplots(figsize=(6,5))
    means=np.array([p0,p1]);errs=np.array([1.96*np.sqrt(p*(1-p)/n) for p,n in [(p0,n0),(p1,n1)]])
    ax.bar(['Control','Treatment'],means*100,color=['#4b7aa1','#6b9f82'])
    ax.errorbar([0,1],means*100,yerr=100*errs,fmt='none',ecolor='black',capsize=5)
    ax.set(ylabel='Conversion rate (%)',title='Conversion rates with approximate 95% intervals')
    fig.tight_layout();fig.savefig(out/'conversion_rate_ci.png',dpi=150);plt.close(fig)
    cross=df.groupby(['variant','device']).converted.mean().unstack().loc[['Control','Treatment']]
    fig,ax=plt.subplots(figsize=(8,4));(100*cross).plot.bar(ax=ax)
    ax.set(ylabel='Observed conversion rate (%)',xlabel='Variant',title='Descriptive device breakdown');ax.tick_params(axis='x',rotation=0)
    fig.tight_layout();fig.savefig(out/'device_breakdown.png',dpi=150);plt.close(fig)
    verdict='The two-sided test rejects equal conversion rates at the 5% threshold.' if pvalue<.05 else 'The test does not reject equal conversion rates at the 5% threshold.'
    report=f'''# Marketing A/B Test — Results

**Scenario:** 3,200 synthetic visitors in a 50/50 randomized educational example. Not a real product experiment.

- Control: {k0}/{n0} = **{100*p0:.2f}%** conversion.
- Treatment: {k1}/{n1} = **{100*p1:.2f}%** conversion.
- Absolute treatment minus control: **{100*diff:+.2f} percentage points**.
- Relative lift vs control: **{100*relative:+.1f}%**.
- Two-sided pooled two-proportion z-test: **p = {pvalue:.4f}**.
- Approximate unpooled 95% CI for absolute difference: **[{100*ci[0]:+.2f}, {100*ci[1]:+.2f}] percentage points**.
- 50/50 sample-ratio check: **p = {srm_p:.3f}**.

## Decision
{verdict} Do not promote solely on p-value: evaluate purchase value, margins, sample size planning and risks before any real rollout.

## Assumptions
Independent visitor observations, fixed-analysis plan, randomized variants, binary outcome. Approximate Wald interval is for illustration; choose a more robust interval for rare outcomes or small samples. No evidence about real advertising effectiveness is implied.
'''
    (ROOT/'reports/results.md').write_text(report,encoding='utf-8')
    print(report);return metrics

if __name__=='__main__':run()
