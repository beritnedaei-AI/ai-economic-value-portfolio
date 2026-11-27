# AI Economic Value Observatory
Independent research portfolio — Dr. Bahareh Hosseinnezhad Nedaei

An independent research project focusing on labour economics, human capital, occupational wage distributions and the conditional economic value of AI-assisted work. No firm-size focus.

## Public demonstration
`index.html` is a static, responsive GitHub Pages site. Its simulator uses illustrative assumptions only. `economic_demo.py` is a standalone synthetic Python demonstration of cost accounting and HC3 OLS/WLS. No private research datasets, empirical coefficients, unpublished results or manuscript are included.

```bash
python3 -m pip install -r requirements.txt
python3 economic_demo.py
python3 -m unittest -v test_economic_demo
```

## Research methodology
The separate private research project links Anthropic Economic Index task-level summaries with US BLS wage/employment data and O*NET occupational characteristics. It explores employment-weighted models, conditional quantile regressions, wage/time decomposition, sensitivity to task coverage, break-even scenarios and Monte Carlo uncertainty. Model-estimated task times are not observed productivity; wage-equivalent values are not cash returns. Global AI usage is valued using US wages; no US adoption or causal job-loss estimates are claimed.

## Publish
Create a public GitHub repository named `ai-economic-value-portfolio`. Upload the contents of this folder to the repository root, then Settings → Pages → Deploy from a branch → main / root. No backend or API keys required. The private research archive must not be uploaded here.

## Sources
- https://huggingface.co/datasets/Anthropic/EconomicIndex
- https://www.bls.gov/oes/tables.htm
- https://www.bls.gov/emp/tables.htm
- https://www.onetcenter.org/database.html
