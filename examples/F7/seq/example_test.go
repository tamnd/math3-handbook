package seq

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F7/cuho"
)

func ExampleCheck() {
	p, q := cuho.V("p"), cuho.V("q")
	pq, qp := cuho.Cj(p, q), cuho.Cj(q, p)
	d := mk([]*P{pq}, qp, LAnd, pq,
		mk([]*P{p, q}, qp, RAnd, nil, mk([]*P{p, q}, q, Ax, q), mk([]*P{p, q}, p, Ax, p)))
	fmt.Print(Show(d))
	fmt.Println(Check(d))
	d.Prem[0].Prem[1] = mk([]*P{q}, p, Ax, p)
	fmt.Println(Check(d))
	// Output:
	// L∧   p ∧ q ⇒ q ∧ p
	//   R∧   p, q ⇒ q ∧ p
	//     Ax   p, q ⇒ q
	//     Ax   p, q ⇒ p
	// <nil>
	// Ax at q ⇒ p: the right side is not an atom of the left side
}

func ExampleEliminate() {
	d, _ := FromTerm(nil, cuho.MustParse("λx:p ∧ q.fst ⟨snd x, fst x⟩"))
	fmt.Print(Show(d))
	e, log := Eliminate(d)
	fmt.Print(Log(log))
	fmt.Print(Show(e))
	m, _ := ToTerm(e, nil)
	fmt.Println(m)
	// Output:
	// R→   ⇒ p ∧ q → q
	//   Cut  p ∧ q ⇒ q   cut formula q ∧ p
	//     R∧   p ∧ q ⇒ q ∧ p
	//       L∧   p ∧ q ⇒ q
	//         Ax   p, q ⇒ q
	//       L∧   p ∧ q ⇒ p
	//         Ax   p, q ⇒ p
	//     L∧   p ∧ q, q ∧ p ⇒ q
	//       Ax   p ∧ q, q, p ⇒ q
	// cut on q ∧ p: premises of 5 and 2 rules, 5 steps, 2 rules after
	// R→   ⇒ p ∧ q → q
	//   L∧   p ∧ q ⇒ q
	//     Ax   p, q ⇒ q
	// λx1:p ∧ q.snd x1
}

func ExampleProve() {
	for _, src := range []string{"((p → q) → p) → p", "((p → q) → p) → (p → q) → q"} {
		d, failed, calls := Prove(nil, cuho.MustProp(src))
		if d == nil {
			fmt.Printf("no derivation, %d sequents tried\n%s", calls, Branch(failed))
			continue
		}
		fmt.Printf("%srules %d, sequents tried %d\n", Show(d), d.Size(), calls)
	}
	// Output:
	// no derivation, 4 sequents tried
	// 0  ⇒ ((p → q) → p) → p
	// 1  (p → q) → p ⇒ p
	// 2  q → p ⇒ p → q
	// 3  q → p, p ⇒ q
	// R→   ⇒ ((p → q) → p) → (p → q) → q
	//   R→   (p → q) → p ⇒ (p → q) → q
	//     L→→  (p → q) → p, p → q ⇒ q
	//       R→   p → q, q → p ⇒ p → q
	//         L0→  p → q, q → p, p ⇒ q
	//           Ax   q → p, p, q ⇒ q
	//       L0→  p → q, p ⇒ q
	//         Ax   p, q ⇒ q
	// rules 8, sequents tried 8
}

func ExampleToLJ() {
	d, _, _ := Prove(nil, cuho.MustProp("((p → q) → p) → (p → q) → q"))
	l := ToLJ(d)
	e, log := Eliminate(l)
	fmt.Printf("rules %d, cuts %d\n%s", l.Size(), l.Cuts(), Log(log))
	fmt.Print(Show(e))
	m, _ := ToTerm(e, nil)
	fmt.Println(m)
	// Output:
	// rules 16, cuts 1
	// cut on q → p: premises of 5 and 4 rules, 4 steps, 4 rules after
	// R→   ⇒ ((p → q) → p) → (p → q) → q
	//   R→   (p → q) → p ⇒ (p → q) → q
	//     L→   (p → q) → p, p → q ⇒ q
	//       R→   (p → q) → p, p → q ⇒ p → q
	//         L→   (p → q) → p, p → q, p ⇒ q
	//           Ax   (p → q) → p, p → q, p ⇒ p
	//           Ax   (p → q) → p, p, q ⇒ q
	//       L→   p → q, p ⇒ q
	//         Ax   p → q, p ⇒ p
	//         Ax   p, q ⇒ q
	// λx1:(p → q) → p.λx2:p → q.x2 (x1 (λx3:p.x2 x3))
}

func ExampleInterpolate() {
	for _, src := range []string{"p ∧ q | q → r ⇒ r ∨ s", "p ∨ q, ¬p | q → r ⇒ r", "p → q | (p → q) → r ⇒ r"} {
		s, split, _ := ParseSequent(src)
		d, _, _ := Prove(s.Gamma, s.C)
		e, _ := Eliminate(ToLJ(d))
		in, _ := Interpolate(e, s.Gamma[:split])
		fmt.Printf("%-28s %s\n", src, in)
	}
	// Output:
	// p ∧ q | q → r ⇒ r ∨ s        q
	// p ∨ q, ¬p | q → r ⇒ r        q
	// p → q | (p → q) → r ⇒ r      p → q
}

func ExampleProveLK() {
	for _, src := range []string{"((p → q) → p) → p", "p ∨ ¬p", "((p → q) → q) → (q → p) → p"} {
		d, v := ProveLK(nil, []*P{cuho.MustProp(src)})
		if d == nil {
			fmt.Printf("%s: refuted by %s\n", src, Assignment(v))
			continue
		}
		fmt.Print(ShowLK(d))
	}
	// Output:
	// R→   ⇒ ((p → q) → p) → p
	//   L→   (p → q) → p ⇒ p
	//     R→   ⇒ p, p → q
	//       Ax   p ⇒ p, q
	//     Ax   p ⇒ p
	// R∨   ⇒ p ∨ ¬p
	//   R→   ⇒ p, ¬p
	//     Ax   p ⇒ p, ⊥
	// R→   ⇒ ((p → q) → q) → (q → p) → p
	//   L→   (p → q) → q ⇒ (q → p) → p
	//     R→   ⇒ (q → p) → p, p → q
	//       L→   q → p ⇒ p → q, p
	//         R→   ⇒ p → q, p, q
	//           Ax   p ⇒ p, q, q
	//         Ax   p ⇒ p → q, p
	//     R→   q ⇒ (q → p) → p
	//       L→   q, q → p ⇒ p
	//         Ax   q ⇒ p, q
	//         Ax   q, p ⇒ p
}

func ExampleFamily() {
	fmt.Print(Show(Family(1)))
	for n := 1; n <= 10; n++ {
		d := Family(n)
		e, _ := Eliminate(d)
		fmt.Printf("n = %-2d  with cuts %3d  cut-free %5d\n", n, d.Size(), e.Size())
	}
	// Output:
	// Cut  q0, a1 ∨ b1, q0 → a1 → q1, q0 → b1 → q1 ⇒ q1   cut formula q1
	//   L∨   q0, a1 ∨ b1, q0 → a1 → q1, q0 → b1 → q1 ⇒ q1
	//     L→   q0, q0 → a1 → q1, q0 → b1 → q1, a1 ⇒ q1
	//       Ax   q0, q0 → a1 → q1, q0 → b1 → q1, a1 ⇒ q0
	//       L→   q0, q0 → b1 → q1, a1, a1 → q1 ⇒ q1
	//         Ax   q0, q0 → b1 → q1, a1, a1 → q1 ⇒ a1
	//         Ax   q0, q0 → b1 → q1, a1, q1 ⇒ q1
	//     L→   q0, q0 → a1 → q1, q0 → b1 → q1, b1 ⇒ q1
	//       Ax   q0, q0 → a1 → q1, q0 → b1 → q1, b1 ⇒ q0
	//       L→   q0, q0 → a1 → q1, b1, b1 → q1 ⇒ q1
	//         Ax   q0, q0 → a1 → q1, b1, b1 → q1 ⇒ b1
	//         Ax   q0, q0 → a1 → q1, b1, q1 ⇒ q1
	//   Ax   q0, a1 ∨ b1, q0 → a1 → q1, q0 → b1 → q1, q1 ⇒ q1
	// n = 1   with cuts  13  cut-free    11
	// n = 2   with cuts  25  cut-free    31
	// n = 3   with cuts  37  cut-free    71
	// n = 4   with cuts  49  cut-free   151
	// n = 5   with cuts  61  cut-free   311
	// n = 6   with cuts  73  cut-free   631
	// n = 7   with cuts  85  cut-free  1271
	// n = 8   with cuts  97  cut-free  2551
	// n = 9   with cuts 109  cut-free  5111
	// n = 10  with cuts 121  cut-free 10231
}
