"""Execute all teaching experiments and emit compact, machine-readable evidence."""
from pathlib import Path
import csv, json, platform, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from hardware_labs.experiments import *
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results'
def write_csv(name, rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def run():
    OUT.mkdir(exist_ok=True)
    profiles=json.loads((ROOT/'labs'/'synthetic_profiles.json').read_text())['profiles']
    rows=[]
    for x in profiles:
        for layers in [10,30,100]:
            rows.append({'profile':x['name'],'serial_2q_layers':layers,**platform_metrics(x,layers)})
    write_csv('platform_tradeoffs.csv',rows)
    fig,ax=plt.subplots(figsize=(8,4.5))
    for x in profiles:
        layers=np.arange(0,101); t=layers*x['gate_us']
        ax.plot(layers,coherence(t,x['t1_us'],x['t2_us'])[1],label=x['name'])
    ax.set(xlabel='Serial two-qubit layers (illustrative)',ylabel='Remaining transverse coherence',ylim=(0,1.03),title='Synthetic profiles: timescale trade-offs')
    ax.grid(alpha=.2);ax.legend();fig.tight_layout();fig.savefig(OUT/'platform_tradeoffs.png',dpi=160);plt.close(fig)

    logical=[('h',0),('cx',0,2),('cx',2,1)]
    topologies={'complete':[(0,1),(1,2),(0,2)],'line':[(0,1),(1,2)]}
    route_rows=[]
    for name,edges in topologies.items():
        compiled=native_h(0)+route_cx(3,edges,0,2)+route_cx(3,edges,2,1)
        equivalent=equivalent_up_to_phase(unitary(3,compiled),unitary(3,logical))
        assert equivalent
        route_rows.append({'topology':name,**circuit_metrics(3,compiled,edges),'unitary_equivalent':equivalent})
    write_csv('routing_metrics.csv',route_rows)
    fig,ax=plt.subplots(figsize=(7,4))
    x=np.arange(len(route_rows)); width=.24
    for k,metric in enumerate(['gate_count','cx_count','depth_layers']):
        ax.bar(x+(k-1)*width,[r[metric] for r in route_rows],width,label=metric.replace('_',' '))
    ax.set(xticks=x,xticklabels=[r['topology'] for r in route_rows],ylabel='Count / unit-duration layer',title='Exact unitary equivalence, different compilation cost')
    ax.legend();fig.tight_layout();fig.savefig(OUT/'routing_metrics.png',dpi=160);plt.close(fig)

    noise_rows=[]
    for p in [.01,.03,.05,.1,.2,.3,.5]:
        errors,estimate=simulate_repetition(p,shots=100000,seed=2026)
        low,high=wilson_interval(errors,100000)
        exact=repetition_failure(p)
        noise_rows.append({'physical_flip_probability':p,'logical_exact':exact,'logical_monte_carlo':estimate,'interval_low':low,'interval_high':high,'shots':100000,'seed':2026})
    write_csv('repetition_results.csv',noise_rows)
    fig,ax=plt.subplots(figsize=(7,4.5))
    p=np.linspace(0,.5,200);ax.plot(p,p,'--',label='Unencoded bit')
    ax.plot(p,3*p*p-2*p**3,label='Ideal 3-bit repetition')
    y=np.array([r['logical_monte_carlo'] for r in noise_rows])
    lo=np.array([r['interval_low'] for r in noise_rows]); hi=np.array([r['interval_high'] for r in noise_rows])
    ax.errorbar([r['physical_flip_probability'] for r in noise_rows],y,yerr=[y-lo,hi-y],fmt='o',ms=4,label='100,000 synthetic trials (95% Wilson CI)')
    ax.set(xlabel='Independent physical bit-flip probability',ylabel='Decoded bit error probability',title='Protected bit under idealized independent noise')
    ax.grid(alpha=.2);ax.legend();fig.tight_layout();fig.savefig(OUT/'repetition_results.png',dpi=160);plt.close(fig)

    plus=np.ones((2,2))/2; t=np.linspace(0,120,241); pop,coh=coherence(t,60,80)
    fig,ax=plt.subplots(figsize=(7,4))
    ax.plot(t,pop,label='Excited-state population, T1=60 μs');ax.plot(t,coh,label='Transverse amplitude, T2=80 μs')
    ax.set(xlabel='Idle duration (μs)',ylabel='Remaining normalized signal',title='Zero-temperature single-qubit decay model')
    ax.grid(alpha=.2);ax.legend();fig.tight_layout();fig.savefig(OUT/'coherence_decay.png',dpi=160);plt.close(fig)
    a=readout_matrix(.04,.10); true=np.array([.25,.75]); observed=a@true
    report={'scope':'synthetic local simulations, not hardware measurements','python':platform.python_version(),'numpy':np.__version__,'matplotlib':matplotlib.__version__,
            'platform_rows':len(rows),'routing':route_rows,'repetition_rows':len(noise_rows),
            'readout_example':{'true':true.tolist(),'expected_observed':observed.tolist(),'inverted_exact':readout_correct(observed,a).tolist()},
            'density_matrix_at_20us':[[float(x.real) for x in row] for row in thermal_channel(plus,20,60,80)]}
    (OUT/'experiment_summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
if __name__=='__main__': run()
