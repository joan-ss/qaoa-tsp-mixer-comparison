"""Compare deeper XY against the existing Row-Swap references."""
import argparse
import json
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base",type=Path,default=Path("results/experiments_10_instances.json"))
    parser.add_argument("--deeper",type=Path,default=Path("results/xy_deeper.json"))
    parser.add_argument("--base-resources",type=Path,default=Path("results/circuit_resources.json"))
    parser.add_argument("--deeper-resources",type=Path,default=Path("results/xy_deeper_resources.json"))
    parser.add_argument("--output",type=Path,default=Path("results/xy_deeper_summary.md"))
    parser.add_argument("--figures",type=Path,default=Path("figures"))
    args=parser.parse_args()
    base,deep=[json.loads(p.read_text(encoding="utf-8")) for p in (args.base,args.deeper)]
    resource_reports=[json.loads(p.read_text(encoding="utf-8")) for p in (args.base_resources,args.deeper_resources)]
    for k in ("starts","maxeval","tol","optimizer_seed"):
        assert base['protocol'][k]==deep['protocol'][k]
    assert resource_reports[0]['compilation']==resource_reports[1]['compilation']
    rows=base['results']+deep['results']
    resources=resource_reports[0]['results']+resource_reports[1]['results']
    index=lambda r:(r['seed'],r['mixer'],r['layers'])
    lookup={index(r):r for r in resources}
    assert len(rows)==len(lookup)==80
    assert len(deep['results'])==40
    seeds=sorted({r['seed'] for r in rows})
    assert len(seeds)==10
    groups=[]
    for name,depths in (("XY",(1,2,3,5,7,9)),("Row-Swap",(1,2))):
        for p in depths:
            group=[r for r in rows if r['mixer']==name and r['layers']==p]
            assert len(group)==10
            groups.append((name,p,group))
    lines=["# XY amb mes capes: qualitat respecte del cost", "",
           "Ampliacio limitada: XY p=3,5,7,9 a les deu instancies n=4. Es reutilitzen XY p=1,2 i Row-Swap p=1,2 anteriors.",
           "Quatre inicis independents, COBYLA amb maxim 300 avaluacions per inici (1.200 per configuracio), tol=1e-6, rhobeg=0.1, angles [0,2*pi]. Seleccio per energia, sense graella ni warm-start.",
           "Els angles inicials es generen amb Random(11+p), com abans. El nombre d'angles creix de 2p i el pressupost de cerca es mante: es compara el protocol sota aquest limit, no la millor qualitat teoricament assolible.", "",
           "## Resultats mitjans", "",
           "| Mixer | p | Angles | P(valid) | P(opt) | Gap valid | CX totals min-max | Profunditat min-max | Avaluacions mitjanes | Convergides |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    summary=[]
    for name,p,group in groups:
        costs=[lookup[index(r)] for r in group]
        cx=[r['total']['cx'] for r in costs]
        depth=[r['total']['depth'] for r in costs]
        pv=mean(r['best']['p_valid'] for r in group)
        po=mean(r['best']['p_opt'] for r in group)
        gap=mean(r['best']['valid_relative_gap'] for r in group)
        ev=mean(r['evaluations'] for r in group)
        conv=sum(r['converged_runs'] for r in group)
        summary.append(dict(mixer=name,layers=p,p_valid=pv,p_opt=po,valid_gap=gap,cx_mean=mean(cx),cx_min=min(cx),cx_max=max(cx),evaluations=ev,converged=conv))
        lines.append(f"| {name} | {p} | {2*p} | {pv:.2%} | {po:.2%} | {gap:.2%} | {min(cx)}-{max(cx)} | {min(depth)}-{max(depth)} | {ev:.1f} | {conv}/40 |")
    rlookup={index(r):r for r in rows}
    lines += ["", "## Comparacions properes en CX", ""]
    for xp,rp in ((7,1),(9,2)):
        pairs=[(rlookup[s,'XY',xp],rlookup[s,'Row-Swap',rp]) for s in seeds]
        wins=sum(a['best']['p_opt']>b['best']['p_opt']+1e-10 for a,b in pairs)
        diff=mean(a['best']['p_opt']-b['best']['p_opt'] for a,b in pairs)
        cx_diff=[lookup[index(a)]['total']['cx']-lookup[index(b)]['total']['cx'] for a,b in pairs]
        lines.append(f"- XY p={xp} vs Row-Swap p={rp}: XY te mes P(opt) en {wins}/10 instancies; diferencia mitjana XY menys Row-Swap = {100*diff:+.2f} punts. Diferencia de CX (XY menys RS): de {min(cx_diff)} a {max(cx_diff)}.")
    dominated = sum(lookup[s,'Row-Swap',1]['total']['cx'] < lookup[s,'XY',9]['total']['cx'] and
                    rlookup[s,'Row-Swap',1]['best']['p_opt'] > rlookup[s,'XY',9]['best']['p_opt']
                    for s in seeds)
    lines.append(f"- Row-Swap p=1 te menys CX i mes P(opt) que XY p=9 en {dominated}/10 instancies. Aquesta dominancia nomes es refereix a CX i P(opt); XY p=9 te menys profunditat.")
    lines += ["", "## Evolucio de XY", ""]
    for xp in (3,5,7,9):
        energy_better=sum(rlookup[s,'XY',xp]['best']['energy']<rlookup[s,'XY',2]['best']['energy']-1e-10 for s in seeds)
        pbetter=sum(rlookup[s,'XY',xp]['best']['p_opt']>rlookup[s,'XY',2]['best']['p_opt']+1e-10 for s in seeds)
        lines.append(f"- p={xp} respecte p=2: energia inferior en {energy_better}/10; P(opt) superior en {pbetter}/10.")
    lines += ["", "## Interpretacio i limits", "",
              "Els circuits p=7 i p=9 s'han escollit per acostar el cost de XY al de RS p=1 i p=2, respectivament. Els recomptes reals es comproven amb Qiskit; no s'assumeix igualtat exacta. p=9 pot excedir lleugerament el cost de RS p=2, i mes en alguna instancia amb simplificacions.",
              "Augmentar p amplia la familia de circuits, pero no garanteix que COBYLA trobi millors angles. En les profunditats mes grans, el mateix limit de 300 avaluacions pot ser mes restrictiu: una baixada observada no demostra que el circuit sigui menys expressiu.",
              "Comencem cada cerca amb angles independents. No s'han incorporat les solucions de p menor com a punt de partida o candidat: el millor resultat trobat pot empitjorar en augmentar p.",
              "Comptatges U/CX, nivell 1, seed 11, connectivitat completa. Preparacio inclosa. S'ha validat l'estat compilat i les metriques contra el simulador propi per a cada circuit nou.",
              "Els estats inicials continuen sent diferents. Els recomptes no inclouen totes les avaluacions ni shots i no impliquen rendiment amb soroll, temps fisic o avantatge quantic.",
              "La figura mostra punts disponibles, no una frontera optima global de tots els circuits possibles. No es declara un guanyador dividint P(opt) per CX.", "",
              "## Resultats per instancia", "",
              "| Llavor | p XY | P(valid) | P(opt) | Energia | CX totals | Avaluacions | Convergides |",
              "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in deep['results']:
        lines.append(f"| {r['seed']} | {r['layers']} | {r['best']['p_valid']:.2%} | {r['best']['p_opt']:.2%} | {r['best']['energy']:.6f} | {lookup[index(r)]['total']['cx']} | {r['evaluations']} | {r['converged_runs']}/4 |")
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text("\n".join(lines),encoding="utf-8")
    args.output.with_suffix('.json').write_text(json.dumps(summary,indent=2),encoding="utf-8")
    args.figures.mkdir(parents=True,exist_ok=True)
    fig,axes=plt.subplots(1,2,figsize=(12,5))
    xyrows=[r for r in summary if r['mixer']=='XY']
    axes[0].plot([r['layers'] for r in xyrows],[100*r['p_opt'] for r in xyrows],'-o',label='XY')
    for p,style in ((1,'--'),(2,':')):
        rs=next(r for r in summary if r['mixer']=='Row-Swap' and r['layers']==p)
        axes[0].axhline(100*rs['p_opt'],color='#df7926',linestyle=style,label=f'Row-Swap p={p}')
    axes[0].set_xlabel('Capes XY')
    axes[0].set_ylabel('P(opt) mitjana (%)')
    for name,p,group in groups:
        color='#246baf' if name=='XY' else '#df7926'
        x=[lookup[index(r)]['total']['cx'] for r in group]
        y=[100*r['best']['p_opt'] for r in group]
        axes[1].scatter(x,y,color=color,alpha=.25,s=20)
        axes[1].scatter([mean(x)],[mean(y)],color=color,marker='o' if name=='XY' else 's',edgecolors='black',s=80)
        axes[1].annotate(f'{name} {p}',(mean(x),mean(y)),xytext=(-5,7) if mean(x)>800 else (4,7),textcoords='offset points',fontsize=8,ha='right' if mean(x)>800 else 'left')
    axes[1].set_xlabel('CX totals (preparacio inclosa)')
    axes[1].set_ylabel('P(opt) ideal (%)')
    axes[0].legend(fontsize=9)
    for ax in axes:
        ax.set_ylim(0,105)
        ax.grid(alpha=.2)
    fig.suptitle('XY amb mes capes: 10 TSP, pressupost COBYLA fix\nAngles independents; estats inicials diferents entre mixers')
    fig.tight_layout()
    fig.savefig(args.figures/'xy_deeper.png',dpi=170)
    fig.savefig(args.figures/'xy_deeper.pdf')
    plt.close(fig)
    print('\n'.join(lines[:38]))


if __name__=='__main__':
    main()
