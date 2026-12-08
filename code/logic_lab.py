#!/usr/bin/env python3
"""Logic & Statistical Fallacy Verification Lab.

Companion script for:
  The "Pro Enough" Guide to Logical Fallacies & Debate Strategies

Runs pure-Python (stdlib only) checks for:
  1. Propositional truth tables (Modus Ponens, Modus Tollens,
     Affirming the Consequent, Denying the Antecedent)
  2. Syllogistic counterexample check (Undistributed Middle)
  3. Base-Rate Neglect & the Prosecutor's Fallacy (exact Bayes math)
  4. Simpson's Paradox (PatchBot A vs. PatchBot B)
  5. Maplewood Transit vs. Highway Expansion criteria-weighting sensitivity

Run:
    python3 code/logic_lab.py
"""
from __future__ import annotations

from itertools import product


def implies(p: bool, q: bool) -> bool:
    return (not p) or q


def verify_propositional_forms() -> None:
    print("=== 1. Propositional Logic Truth-Table Verification ===")
    forms = [
        (
            "Modus Ponens (P -> Q, P |- Q)",
            lambda p, q: implies(p, q) and p,
            lambda p, q: q,
        ),
        (
            "Modus Tollens (P -> Q, not Q |- not P)",
            lambda p, q: implies(p, q) and (not q),
            lambda p, q: not p,
        ),
        (
            "Affirming the Consequent (P -> Q, Q |- P)",
            lambda p, q: implies(p, q) and q,
            lambda p, q: p,
        ),
        (
            "Denying the Antecedent (P -> Q, not P |- not Q)",
            lambda p, q: implies(p, q) and (not p),
            lambda p, q: not q,
        ),
    ]

    for name, premises_fn, conclusion_fn in forms:
        counterexamples: list[tuple[bool, bool]] = []
        for p, q in product([True, False], repeat=2):
            if premises_fn(p, q) and not conclusion_fn(p, q):
                counterexamples.append((p, q))
        status = "VALID" if not counterexamples else f"INVALID (counterexample: P={counterexamples[0][0]}, Q={counterexamples[0][1]})"
        print(f"  {name:<50} -> {status}")
    print()


def verify_syllogism_undistributed_middle() -> None:
    print("=== 2. Syllogism Check: Fallacy of the Undistributed Middle ===")
    # Premise 1: All A are B.
    # Premise 2: All C are B.
    # Fallacious Conclusion: Therefore, all A are C.
    mammals = {"cat", "dog", "whale", "bat"}
    dogs = {"dog"}
    whales = {"whale"}

    p1 = dogs.issubset(mammals)
    p2 = whales.issubset(mammals)
    conclusion = dogs.issubset(whales)
    print(f"  Premise 1 (All dogs are mammals):   {p1}")
    print(f"  Premise 2 (All whales are mammals): {p2}")
    print(f"  Conclusion (All dogs are whales):   {conclusion}")
    assert p1 and p2 and not conclusion
    print("  Result: True premises + false conclusion -> structurally INVALID.\n")


def verify_base_rate_and_prosecutor() -> None:
    print("=== 3. Base-Rate Neglect & Prosecutor's Fallacy (Exact Bayes) ===")
    # Screening test: 1% prevalence, 99% sensitivity, 99% specificity
    population = 1000
    prevalence = 0.01
    sensitivity = 0.99
    specificity = 0.99

    truly_positive = population * prevalence          # 10
    truly_negative = population * (1 - prevalence)    # 990
    true_positives = truly_positive * sensitivity     # 9.9
    false_positives = truly_negative * (1 - specificity)  # 9.9
    total_positive_tests = true_positives + false_positives  # 19.8
    ppv = true_positives / total_positive_tests       # 0.50 exact

    print(f"  Population: {population:,} | Prevalence: {prevalence:.1%}")
    print(f"  Truly affected: {truly_positive:.1f} | Unaffected: {truly_negative:.1f}")
    print(f"  True positives (99% sensitivity):  {true_positives:.1f}")
    print(f"  False positives (1% false-alarm):  {false_positives:.1f}")
    print(f"  Total positive tests:              {total_positive_tests:.1f}")
    print(f"  P(Affected | Positive test) [PPV]: {ppv:.1%}")
    assert abs(ppv - 0.50) < 1e-12

    # Scaled to 10,000 people for exact integers
    pop_10k = 10_000
    tp_10k = int(round(pop_10k * prevalence * sensitivity))
    fp_10k = int(round(pop_10k * (1 - prevalence) * (1 - specificity)))
    ppv_10k = tp_10k / (tp_10k + fp_10k)
    print(f"  In {pop_10k:,} people: {tp_10k} true positives vs. {fp_10k} false positives -> PPV = {ppv_10k:.1%}")

    # Prosecutor's Fallacy: 1-in-100,000 random match in a 1,000,000 metro area
    metro_pop = 1_000_000
    random_match_rate = 1 / 100_000
    guilty_matches = 1
    innocent_matches = (metro_pop - 1) * random_match_rate  # ~10
    p_guilty_given_match = guilty_matches / (guilty_matches + innocent_matches)
    print(
        f"  Prosecutor's Fallacy (1-in-100k match, 1M city): "
        f"~{innocent_matches:.1f} innocent matches + 1 guilty -> "
        f"P(Guilty | Match alone) = {p_guilty_given_match:.1%}\n"
    )


def verify_simpsons_paradox() -> None:
    print("=== 4. Simpson's Paradox: PatchBot A vs. PatchBot B ===")
    data = {
        "PatchBot A": {"easy": (360, 400), "hard": (40, 100)},
        "PatchBot B": {"easy": (95, 100), "hard": (240, 400)},
    }

    for bucket in ("easy", "hard"):
        a_ok, a_n = data["PatchBot A"][bucket]
        b_ok, b_n = data["PatchBot B"][bucket]
        a_rate = a_ok / a_n
        b_rate = b_ok / b_n
        winner = "PatchBot B" if b_rate > a_rate else "PatchBot A"
        print(
            f"  {bucket.title():<8} tickets: "
            f"A = {a_ok:>3}/{a_n} ({a_rate:5.1%}) | "
            f"B = {b_ok:>3}/{b_n} ({b_rate:5.1%}) -> Winner: {winner}"
        )
        assert b_rate > a_rate

    a_tot_ok = sum(v[0] for v in data["PatchBot A"].values())
    a_tot_n = sum(v[1] for v in data["PatchBot A"].values())
    b_tot_ok = sum(v[0] for v in data["PatchBot B"].values())
    b_tot_n = sum(v[1] for v in data["PatchBot B"].values())
    a_all = a_tot_ok / a_tot_n
    b_all = b_tot_ok / b_tot_n
    overall_winner = "PatchBot A" if a_all > b_all else "PatchBot B"
    print(
        f"  Combined total: "
        f"A = {a_tot_ok:>3}/{a_tot_n} ({a_all:5.1%}) | "
        f"B = {b_tot_ok:>3}/{b_tot_n} ({b_all:5.1%}) -> Winner: {overall_winner}"
    )
    assert a_all > b_all
    print("  Result: B beats A in every subgroup, yet A leads overall by 13.0 points.\n")


def verify_maplewood_criteria_sensitivity() -> None:
    print("=== 5. Maplewood Debate: How Decision Criteria Weights Flip the Winner ===")
    # Normalized 1-10 scores from Maplewood Corridor Study (Part 5)
    scores = {
        "BRT ($120M)": {
            "peak_person_throughput": 9,
            "freight_truck_relief": 4,
            "ten_yr_operating_cost": 5,
            "neighborhood_impact": 8,
            "delivery_speed": 8,
        },
        "Route 14 Widening ($120M)": {
            "peak_person_throughput": 5,
            "freight_truck_relief": 9,
            "ten_yr_operating_cost": 8,
            "neighborhood_impact": 4,
            "delivery_speed": 5,
        },
    }
    frameworks = {
        "Commuter-Throughput Priority": {
            "peak_person_throughput": 0.40,
            "freight_truck_relief": 0.10,
            "ten_yr_operating_cost": 0.15,
            "neighborhood_impact": 0.20,
            "delivery_speed": 0.15,
        },
        "Freight & Low-OpEx Priority": {
            "peak_person_throughput": 0.15,
            "freight_truck_relief": 0.40,
            "ten_yr_operating_cost": 0.25,
            "neighborhood_impact": 0.10,
            "delivery_speed": 0.10,
        },
    }

    for fw_name, weights in frameworks.items():
        assert abs(sum(weights.values()) - 1.0) < 1e-9
        totals = {
            option: sum(scores[option][k] * w for k, w in weights.items())
            for option in scores
        }
        winner = max(totals, key=totals.get)
        print(
            f"  {fw_name:<30} -> "
            f"BRT: {totals['BRT ($120M)']:.2f} | "
            f"Route 14: {totals['Route 14 Widening ($120M)']:.2f} -> Winner: {winner}"
        )


def main() -> None:
    verify_propositional_forms()
    verify_syllogism_undistributed_middle()
    verify_base_rate_and_prosecutor()
    verify_simpsons_paradox()
    verify_maplewood_criteria_sensitivity()
    print("\nAll logical and statistical verifications passed.")


if __name__ == "__main__":
    main()
