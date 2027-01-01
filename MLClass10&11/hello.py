import pymc as pm

with pm.Model() as model:

    win_probability = pm.Beta(
        "win_probability",
        alpha=1,
        beta=1
    )

    matches = pm.Binomial(
        "matches",
        n=10,
        p=win_probability,
        observed=7
    )

    results = pm.sample(
        draws=1000,
        tune=1000,
        chains=2,
        cores=1,
        random_seed=42
    )

print(results.posterior["win_probability"].mean().item())