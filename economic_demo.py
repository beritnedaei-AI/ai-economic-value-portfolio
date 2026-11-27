"""Synthetic demonstration only. No empirical research data or results."""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

def net_value(wage, human_hours, assisted_minutes, success, review=.1, rework=.5, fee=1):
    if not (0 <= success <= 1 and 0 <= review <= 1 and 0 <= rework <= 1) or min(wage,human_hours,assisted_minutes,fee)<0:
        raise ValueError('Invalid scenario')
    return wage*(human_hours-assisted_minutes/60-human_hours*(review+(1-success)*rework))-fee

def synthetic_data(seed=42,n=240):
    rng=np.random.default_rng(seed)
    skill=rng.integers(1,6,n); wage=15+skill*8+rng.uniform(0,20,n)
    human=rng.uniform(.5,5,n); assisted=human*rng.uniform(.1,.8,n)*60
    df=pd.DataFrame(dict(skill=skill,wage=wage,human_hours=human,assisted_minutes=assisted,employment=rng.integers(50,5000,n)))
    df['saving_hours']=human-assisted/60
    return df

def fit_models(df):
    formula='saving_hours ~ np.log(wage) + C(skill)'
    return {'OLS':smf.ols(formula,df).fit(cov_type='HC3'),'WLS':smf.wls(formula,df,weights=df.employment).fit(cov_type='HC3')}

if __name__=='__main__':
    print('SYNTHETIC DEMO — not empirical evidence')
    for name,fit in fit_models(synthetic_data()).items():
        print(name,fit.summary().tables[1])
    print('Illustrative net time value:',net_value(40,2,30,.8))
