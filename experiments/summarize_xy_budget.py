"""Sensitivity check of deeper XY to the per-start evaluation cap."""
import argparse
import json
from pathlib import Path
from statistics import mean
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def selected(row, limit):
    return min(([h for h in run['history'] if h['evaluation']<=limit][-1]
                for run in row['runs']), key=lambda h:h['energy'])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,default=Path('results/xy_budget_1000.json'))
    parser.add_argument('--previous',type=Path,default=Path('results/xy_deeper.json'))
    parser.add_argument('--output',type=Path,default=Path('results/xy_budget_summary.md'))
    parser.add_argument('--figures',type=Path,default=Path('figures'))
    args=parser.parse_args()
    report=json.loads(args.input.read_text(encoding='utf-8'))
    old=json.loads(args.previous.read_text(encoding='utf-8'))
    rows=report['results']
    assert len(rows)==3 and {r['seed'] for r in rows}=={11,22,33}
    assert report['protocol']['maxeval']==1000
    for k in ('starts','tol','optimizer_seed'):
        assert report['protocol'][k]==old['protocol'][k]
    lines=['# XY profund: efecte del pressupost de COBYLA','',
           'Comprovacio complementaria: tres instancies prefixades (11,22,33), XY p=7, quatre inicis, tol=1e-6, rhobeg=0.1. Sense graella ni warm-start.',
           'El maxim passa de 300 a 1.000 avaluacions per inici: de 1.200 a 4.000 per configuracio. No es una nova comparacio entre mixers a pressupost igual.',
           'Es repeteixen les cerques des dels mateixos angles inicials. Es registra cada millora factible i es selecciona sempre per energia, no per P(opt).','',
           '## Resultats per instancia','',
           '| Llavor | Maxim per inici | P(valid) | P(opt) | Energia | Gap valid | Avaluacions reals | Cerques convergides |',
           '|---|---:|---:|---:|---:|---:|---:|---:|']
    lookup={r['seed']:r for r in old['results'] if r['mixer']=='XY' and r['layers']==7}
    for row in rows:
        previous=lookup[row['seed']]
        assert all(a['start']==b['start'] for a,b in zip(row['runs'],previous['runs']))
        at300=selected(row,300)
        # Confirm that the larger cap has not changed the first 300 evaluations.
        assert abs(at300['energy']-previous['best']['energy'])<1e-9
        assert abs(at300['p_opt']-previous['best']['p_opt'])<1e-9
        assert abs(selected(row,1000)['energy']-row['best']['energy'])<1e-9
        for limit in (300,1000):
            m=selected(row,limit)
            actual=sum(min(limit,r['evaluations']) for r in row['runs'])
            converged=sum(r['converged'] for r in (previous if limit==300 else row)['runs'])
            lines.append(f"| {row['seed']} | {limit} | {m['p_valid']:.2%} | {m['p_opt']:.2%} | {m['energy']:.6f} | {m['valid_relative_gap']:.2%} | {actual} | {converged}/4 |")
    lines += ['', '## Mitjanes de les tres instancies','',
              '| Maxim per inici | Maxim total | P(valid) | P(opt) | Energia/optim - 1 | Avaluacions reals mitjanes |',
              '|---|---:|---:|---:|---:|---:|']
    summary=[]
    for limit in (300,500,750,1000):
        chosen=[selected(r,limit) for r in rows]
        item=dict(limit=limit,total_cap=4*limit,p_valid=mean(x['p_valid'] for x in chosen),
                  p_opt=mean(x['p_opt'] for x in chosen),
                  normalized_energy=mean(x['energy']/r['optimum']-1 for x,r in zip(chosen,rows)),
                  evaluations=mean(sum(min(limit,t['evaluations']) for t in r['runs']) for r in rows))
        summary.append(item)
        lines.append(f"| {limit} | {4*limit} | {item['p_valid']:.2%} | {item['p_opt']:.2%} | {item['normalized_energy']:.2%} | {item['evaluations']:.1f} |")
    lines += ['', '## Interpretacio i limits','',
              f"P(opt) mitjana: canvi de {100*(summary[-1]['p_opt']-summary[0]['p_opt']):+.2f} punts percentuals entre 300 i 1.000 avaluacions per inici.",
              f"Cerques convergides amb 1.000: {sum(r['converged_runs'] for r in rows)}/12.",
              'Les histories fins a 300 reprodueixen les energies i P(opt) de la prova anterior: els punts de partida son els mateixos.',
              'L\'energia del millor candidat no empitjora quan ampliem el prefix d\'una mateixa cerca. P(opt) pot baixar perque no es l\'objectiu optimitzat.',
              'Tres instancies no permeten generalitzar a les deu. El pressupost superior estudia sensibilitat a l\'esforc classic; no substitueix els resultats originals.',
              'Si no es declara convergencia amb 1.000, no es pot donar per esgotada la capacitat d\'optimitzacio ni concloure un limit teoric d\'XY.',
              'No s\'han canviat el mixer, l\'estat inicial, la penalitzacio, el nombre de capes o els limits dels angles. No s\'han recomptat les portes dels nous angles: aquesta prova tracta el pressupost classic.',
              'Simulacio ideal, sense shots ni maquinari real. No prova avantatge quantic.','']
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text('\n'.join(lines),encoding='utf-8')
    args.output.with_suffix('.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    args.figures.mkdir(parents=True,exist_ok=True)
    fig,axes=plt.subplots(1,2,figsize=(11,4.5))
    for row in rows:
        caps=list(range(0,1001,5))
        vals=[selected(row,b) for b in caps]
        axes[0].plot(caps,[100*(m['energy']/row['optimum']-1) for m in vals],label=f"Llavor {row['seed']}")
        axes[1].plot(caps,[100*m['p_opt'] for m in vals],label=f"Llavor {row['seed']}")
    for ax in axes:
        ax.axvline(300,color='gray',linestyle='--',label='Limit anterior')
        ax.set_xlabel('Maxim d\'avaluacions per inici (4 inicis)')
        ax.grid(alpha=.2)
        ax.legend(fontsize=8)
    axes[0].set_ylabel('Exces d\'energia normalitzat (%)')
    axes[1].set_ylabel('P(opt) dels angles seleccionats (%)')
    axes[1].set_ylim(0,105)
    fig.suptitle('XY amb 7 capes: sensibilitat al pressupost de COBYLA\nSeleccio per energia; tres instancies fixades previament')
    fig.tight_layout()
    fig.savefig(args.figures/'xy_budget.png',dpi=170)
    fig.savefig(args.figures/'xy_budget.pdf')
    plt.close(fig)
    print('\n'.join(lines))


if __name__=='__main__':
    main()
