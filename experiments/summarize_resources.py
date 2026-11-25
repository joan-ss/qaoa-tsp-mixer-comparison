"""Plot quality versus CX for optimized circuits; no Qiskit dependency."""
import argparse
import json
from pathlib import Path
from statistics import mean
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    parser.add_argument("--output",type=Path,default=Path("results/quality_resources.md"))
    parser.add_argument("--figures",type=Path,default=Path("figures"))
    args=parser.parse_args()
    report=json.loads(args.input.read_text(encoding="utf-8"))
    rows=report["results"]
    seeds=sorted(set(r["seed"] for r in rows))
    assert len(rows)==4*len(seeds)==40
    assert len({(r['seed'],r['mixer'],r['layers']) for r in rows})==40
    lines=["# Qualitat de QAOA respecte del cost del circuit", "",
           "10 instancies de quatre ciutats; angles optimitzats de l'experiment principal. No s'ha repetit COBYLA.",
           "S'han construit els circuits existents amb aquests angles, compilat i validat les 40 configuracions contra el simulador propi.", "",
           "## Protocol", "", f"Qiskit {report['compilation']['qiskit']}; base U/CX; optimization_level=1; seed_transpiler=11; connectivitat completa, sense routing ni soroll.",
           "El cost principal inclou preparacio inicial i totes les capes. S'utilitzen les mateixes condicions que a qiskit_validation.md, ara amb angles optimitzats en lloc d'angles generics.",
           "El pla inicial suggeria una altra base i nivell de compilacio; aqui mantenim el protocol U/CX ja utilitzat per donar continuitat als recomptes. Els resultats depenen del protocol escollit.", "",
           "## Resum", "",
           "| Mixer | p | P(opt) mitjana | CX totals min-max | CX preparacio | CX capes min-max | Profunditat min-max |",
           "|---|---:|---:|---:|---:|---:|---:|"]
    groups=[]
    for name in ("XY","Row-Swap"):
        for p in (1,2):
            group=[r for r in rows if r['mixer']==name and r['layers']==p]
            groups.append((name,p,group))
            def span(block,key):
                a=[r[block][key] for r in group]
                return f"{min(a)}-{max(a)}"
            lines.append(f"| {name} | {p} | {mean(r['p_opt'] for r in group):.2%} | {span('total','cx')} | {span('preparation','cx')} | {span('layers_only','cx')} | {span('total','depth')} |")
    lines += ["", "## Interpretacio", "",
              "Cada punt individual representa un circuit per a una instancia, un mixer i una profunditat. Mes a l'esquerra implica menys CX; mes amunt implica mes probabilitat optima ideal.",
              "No s'ha de dividir P(opt) per CX per declarar un guanyador: els dos objectius es comparen conjuntament.",
              "La preparacio es compta al circuit principal. El panell sense preparacio es nomes un diagnostic del seu pes i no descriu una execucio completa.", "",
              "## Comparacions per instancia", "",
              "Una configuracio domina una altra si no necessita mes CX, no dona menys P(opt), i es millor en almenys un dels dos objectius. La comparacio es fa nomes dins de la mateixa instancia.", ""]
    for name,p,group in groups:
        dominated=0
        for r in group:
            dominated += any(other['seed']==r['seed'] and other is not r and
                             other['total']['cx']<=r['total']['cx'] and other['p_opt']>=r['p_opt']-1e-10 and
                             (other['total']['cx']<r['total']['cx'] or other['p_opt']>r['p_opt']+1e-10) for other in rows)
        lines.append(f"- {name}, p={p}: dominada en {dominated}/10 instancies entre les quatre configuracions disponibles.")
    lines += ["", "## Resultats individuals", "",
              "| Llavor | Mixer | p | P(opt) | CX totals | CX preparacio | CX capes | Profunditat |",
              "|---|---|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        lines.append(f"| {r['seed']} | {r['mixer']} | {r['layers']} | {r['p_opt']:.2%} | {r['total']['cx']} | {r['preparation']['cx']} | {r['layers_only']['cx']} | {r['total']['depth']} |")
    lines += ["", "## Limits", "",
              "Preparacio Row-Swap sintetitzada genericament; no es una cota inferior del seu cost. Estats inicials diferents. Comptatges sense topologia fisica, errors o mesures.",
              "Els costos de components compilats separadament poden no sumar el total compilat conjuntament.",
              "P(opt) es ideal i no es deteriora per acumular portes en aquesta simulacio. No podem inferir fidelitat en maquinari ni temps d'execucio.",
              "CX es el cost d'una execucio del circuit final. El cost de totes les avaluacions de l'optimitzador i els shots no s'inclouen.",
              "Les configuracions p=1,2 no donen pressupostos CX iguals entre mixers. Aquesta figura mostra el compromis dels punts disponibles; no prova qui guanyaria amb profunditats ajustades a un mateix pressupost de portes.",
              "No es demostra avantatge quantic ni superioritat universal d'un mesclador.", ""]
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text("\n".join(lines),encoding="utf-8")
    args.figures.mkdir(parents=True,exist_ok=True)
    fig,axes=plt.subplots(1,2,figsize=(12,5),sharey=True)
    for name,p,group in groups:
        color={"XY":"#246baf","Row-Swap":"#df7926"}[name]
        marker={1:"o",2:"s"}[p]
        for ax,block in zip(axes,("total","layers_only")):
            ax.scatter([r[block]['cx'] for r in group],[100*r['p_opt'] for r in group],color=color,marker=marker,alpha=.5,s=35)
            ax.scatter([mean(r[block]['cx'] for r in group)],[100*mean(r['p_opt'] for r in group)],color=color,marker=marker,s=150,edgecolors="black",label=f"{name}, p={p}")
    for ax in axes:
        ax.set_xlabel("Portes CX per circuit")
        ax.set_ylim(0,105)
        ax.grid(alpha=.2)
        ax.legend(fontsize=9)
    axes[0].set_title("Circuit complet: comparacio principal")
    axes[1].set_title("Nomes capes: diagnostic sense preparacio")
    axes[0].set_ylabel("Probabilitat de ruta optima ideal (%)")
    fig.suptitle("Qualitat versus recursos: angles optimitzats, 10 TSP\nPunts petits: instancies; punts grans: mitjanes. Estats inicials diferents.")
    fig.tight_layout()
    fig.savefig(args.figures/"quality_vs_cx.png",dpi=170)
    fig.savefig(args.figures/"quality_vs_cx.pdf")
    plt.close(fig)
    print("\n".join(lines[:32]))


if __name__=="__main__":
    main()
