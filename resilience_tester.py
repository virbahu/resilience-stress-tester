import numpy as np
SCENARIOS={"pandemic":{"demand_shock":1.5,"supply_shock":0.4,"lead_time_mult":3.0,"duration_weeks":26,"prob":0.02},
           "port_closure":{"demand_shock":1.0,"supply_shock":0.1,"lead_time_mult":2.5,"duration_weeks":8,"prob":0.05},
           "supplier_bankruptcy":{"demand_shock":1.0,"supply_shock":0.0,"lead_time_mult":4.0,"duration_weeks":12,"prob":0.03},
           "natural_disaster":{"demand_shock":0.7,"supply_shock":0.3,"lead_time_mult":2.0,"duration_weeks":4,"prob":0.08},
           "cyber_attack":{"demand_shock":1.0,"supply_shock":0.5,"lead_time_mult":1.5,"duration_weeks":2,"prob":0.10}}
def stress_test(baseline, scenarios=None, n_sims=5000, seed=42):
    rng=np.random.default_rng(seed); results={}
    for name,sc in (scenarios or SCENARIOS).items():
        losses=[]
        for _ in range(n_sims):
            hit=rng.random()<sc["prob"]
            if not hit: losses.append(0); continue
            weekly_rev=baseline["weekly_revenue"]
            lost_rev=weekly_rev*(1-sc["supply_shock"])*sc["duration_weeks"]
            extra_cost=baseline["weekly_cost"]*sc["lead_time_mult"]*sc["duration_weeks"]*0.1
            losses.append(lost_rev+extra_cost)
        losses=np.array(losses)
        results[name]={"expected_loss":round(np.mean(losses),0),"p95_loss":round(np.percentile(losses,95),0),
                       "max_loss":round(np.max(losses),0),"frequency":f"{sc['prob']*100:.0f}%"}
    return results
if __name__=="__main__":
    baseline={"weekly_revenue":500000,"weekly_cost":350000}
    for name,r in stress_test(baseline).items(): print(f"{name}: E[loss]=${r['expected_loss']:,.0f}, P95=${r['p95_loss']:,.0f}")
