"""Compare energy-selected solutions at equal per-start COBYLA budget caps."""
import argparse
import json
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def at_budget(row, budget):
    # Each start is independent. Keep its last feasible energy improvement,
    # then choose the best of all starts by energy, never by P(opt).
    candidates = []
    for run in row["runs"]:
        candidates.append([h for h in run["history"] if h["evaluation"] <= budget][-1])
    return min(candidates, key=lambda h: h["energy"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, default=Path("results/convergence_summary"))
    parser.add_argument("--figures", type=Path, default=Path("figures"))
    args = parser.parse_args()
    report = json.loads(args.input.read_text(encoding="utf-8"))
    rows = report["results"]
    maxeval = report["protocol"]["maxeval"]
    starts = report["protocol"]["starts"]
    assert maxeval == 300 and starts == 4
    for row in rows:
        for run in row["runs"]:
            history = run["history"]
            assert history[0]["evaluation"] == 0
            assert all(a["evaluation"] < b["evaluation"] and a["energy"] > b["energy"]
                       for a, b in zip(history, history[1:]))
            assert history[-1]["evaluation"] <= run["evaluations"]
        final = at_budget(row, maxeval)
        assert abs(final["energy"] - row["best"]["energy"]) < 1e-10
        assert abs(final["p_opt"] - row["best"]["p_opt"]) < 1e-10
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.figures.mkdir(parents=True, exist_ok=True)
    lines = ["# Evolucio de COBYLA: comprovacio del pressupost", "",
             "10 instancies TSP de quatre ciutats. XY i Row-Swap, p=1 i p=2; quatre inicis, maxim 300 avaluacions per inici.",
             "Mateixos angles inicials i parametres que l'experiment anterior. S'han repetit les cerques per registrar les millores; no es podien reconstruir dels resultats finals.", "",
             "## Com es comparen els pressupostos", "",
             "Per a cada pressupost b, es pren el millor resultat d'energia dels quatre inicis fins a b avaluacions cadascun. El maxim disponible es 4*b. Si un inici ja ha convergit, es conserva el seu resultat sense afegir avaluacions ficticies.",
             "Les histories registren nomes les millores factibles d'energia; entre millores el resultat es mante constant. P(opt) es la dels angles seleccionats per energia i pot baixar.",
             "Aquesta comparacio es per limit disponible igual, no per consum real exacte ni per temps de maquinari. Les mesures P(opt) son nomes diagnostics i no dirigeixen COBYLA.", "",
             "## Resultats mitjans", "",
             "| Mixer | p | Maxim per inici | Maxim total | Energia/optim - 1 | P(opt) | Avaluacions reals mitjanes |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    summaries = []
    for p in (1, 2):
        for name in ("XY", "Row-Swap"):
            group = [r for r in rows if r["layers"] == p and r["mixer"] == name]
            for b in (50, 100, 200, 300):
                selected = [at_budget(r, b) for r in group]
                gap = mean(h["energy"] / r["optimum"] - 1 for h, r in zip(selected, group))
                probability = mean(h["p_opt"] for h in selected)
                actual = mean(sum(min(b, run["evaluations"]) for run in r["runs"]) for r in group)
                summaries.append(dict(mixer=name, layers=p, budget_per_start=b, max_total=4*b,
                                      energy_excess=gap, p_opt=probability, mean_actual_evaluations=actual))
                lines.append(f"| {name} | {p} | {b} | {4*b} | {gap:.2%} | {probability:.2%} | {actual:.1f} |")
    lines += ["", "## Millora de 200 a 300 avaluacions per inici", ""]
    for p in (1, 2):
        for name in ("XY", "Row-Swap"):
            group = [r for r in rows if r["layers"] == p and r["mixer"] == name]
            improvements = [(at_budget(r,200)["energy"] - at_budget(r,300)["energy"])/r["optimum"] for r in group]
            pdiff = mean(at_budget(r,300)["p_opt"]-at_budget(r,200)["p_opt"] for r in group)
            lines.append(f"- {name}, p={p}: energia millora en {sum(x > 1e-10 for x in improvements)}/{len(group)} instancies; reduccio mitjana de l'exces d'energia: {100*mean(improvements):.3f} punts percentuals; canvi mitja de P(opt): {100*pdiff:+.3f} punts.")
    lines += ["", "## Limits", "",
              "Energia/optim - 1 inclou les penalitzacions de rutes invalides: NO es el gap condicionat a rutes valides. Es normalitza per comparar instancies amb longituds diferents.",
              "Els estats inicials de XY i Row-Swap son diferents. Aquesta comprovacio no ailla l'efecte del mixer.",
              "Les mitjanes poden ocultar instancies que necessiten mes avaluacions. No es canvia el pressupost final nomes a partir d'una mitjana.",
              "No es prova que 300 sigui suficient ni que una cerca que s'atura abans tingui millor qualitat. Simulacio ideal; sense avantatge quantic demostrat.", ""]
    args.output.with_suffix(".md").write_text("\n".join(lines), encoding="utf-8")
    args.output.with_suffix(".json").write_text(json.dumps(summaries, indent=2), encoding="utf-8")
    fig, axes = plt.subplots(2, 2, figsize=(12, 8), sharex=True)
    budgets = list(range(0, 301, 5))
    for col,p in enumerate((1,2)):
        for name in ("XY", "Row-Swap"):
            group = [r for r in rows if r["layers"] == p and r["mixer"] == name]
            gap, prob = [], []
            for b in budgets:
                chosen = [at_budget(r,b) for r in group]
                gap.append(100*mean(h["energy"]/r["optimum"]-1 for h,r in zip(chosen,group)))
                prob.append(100*mean(h["p_opt"] for h in chosen))
            axes[0,col].plot([4*b for b in budgets], gap, label=name, drawstyle="steps-post")
            axes[1,col].plot([4*b for b in budgets], prob, label=name, drawstyle="steps-post")
        axes[0,col].set_title(f"p={p}")
        axes[0,col].set_yscale("symlog", linthresh=.1)
        for ax in axes[:,col]:
            ax.grid(alpha=.25)
            ax.legend()
        axes[1,col].set_ylim(0,105)
        axes[1,col].set_xlabel("Pressupost maxim total (4 inicis)")
    axes[0,0].set_ylabel("Exces d'energia normalitzat mitja (%)\nEscala symlog; tram lineal fins a 0.1%")
    axes[1,0].set_ylabel("P(opt) mitjana dels angles escollits (%)")
    fig.suptitle("Evolucio de COBYLA: 10 TSP, mateix limit per inici\nSeleccio per energia; estats inicials diferents")
    fig.tight_layout()
    fig.savefig(args.figures / "convergence.png", dpi=170)
    fig.savefig(args.figures / "convergence.pdf")
    plt.close(fig)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
