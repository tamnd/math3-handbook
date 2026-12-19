// Command seq runs the programs of F7, Chapter 4. With -prove it runs the G4ip prover on a sequent and prints the
// derivation or a failed branch; with -lj it also turns the derivation into LJ and removes the cuts; with -cut it
// translates a closed proof term into LJ, prints the derivation with its cuts, the trace of Eliminate and the
// cut-free result with its term; with -interpolate it prints an interpolant of Γ1 | Γ2 ⇒ C; with -lk it runs the
// classical prover; with -growth it prints the sizes for the family of Section 4.4; with -twenty it compares G4ip
// with the search of Chapter 3 on the twenty formulas of Exercise exr:cuho-twenty.
package main

import (
	"flag"
	"fmt"
	"os"

	"github.com/tamnd/math3-handbook/examples/F7/cuho"
	"github.com/tamnd/math3-handbook/examples/F7/seq"
)

func main() {
	prove := flag.String("prove", "", "a sequent Γ ⇒ C, or a formula")
	lj := flag.Bool("lj", false, "with -prove, turn the derivation into LJ and eliminate the cuts")
	cut := flag.String("cut", "", "a closed proof term")
	interpolate := flag.String("interpolate", "", "a sequent Γ1 | Γ2 ⇒ C")
	lk := flag.String("lk", "", "a sequent Γ ⇒ C, or a formula")
	growth := flag.Int("growth", -1, "the largest n")
	twenty := flag.Bool("twenty", false, "the twenty formulas")
	flag.Parse()
	fail := func(err error) {
		fmt.Fprintln(os.Stderr, "seq:", err)
		os.Exit(1)
	}
	sequent := func(src string) (seq.Sequent, int) {
		s, split, err := seq.ParseSequent(src)
		if err != nil {
			a, err2 := cuho.ParseProp(src)
			if err2 != nil {
				fail(err)
			}
			return seq.Sequent{C: a}, -1
		}
		return s, split
	}
	switch {
	case *prove != "":
		s, _ := sequent(*prove)
		d, failed, calls := seq.Prove(s.Gamma, s.C)
		if d == nil {
			fmt.Printf("no derivation, %d sequents tried; a failed branch:\n%s", calls, seq.Branch(failed))
			return
		}
		fmt.Printf("%srules %d, sequents tried %d\n", seq.Show(d), d.Size(), calls)
		if *lj {
			l := seq.ToLJ(d)
			e, log := seq.Eliminate(l)
			fmt.Printf("in LJ: rules %d, cuts %d\n%s", l.Size(), l.Cuts(), seq.Log(log))
			fmt.Printf("cut-free: rules %d\n%s", e.Size(), seq.Show(e))
		}
	case *cut != "":
		m, err := cuho.Parse(*cut)
		if err != nil {
			fail(err)
		}
		d, err := seq.FromTerm(nil, m)
		if err != nil {
			fail(err)
		}
		fmt.Printf("%srules %d, cuts %d\n", seq.Show(d), d.Size(), d.Cuts())
		e, log := seq.Eliminate(d)
		fmt.Print(seq.Log(log))
		n, err := seq.ToTerm(e, nil)
		if err != nil {
			fail(err)
		}
		fmt.Printf("cut-free: rules %d\n%sterm: %s\n", e.Size(), seq.Show(e), n)
	case *interpolate != "":
		s, split := sequent(*interpolate)
		if split < 0 {
			fail(fmt.Errorf("no bar in %q", *interpolate))
		}
		d, failed, _ := seq.Prove(s.Gamma, s.C)
		if d == nil {
			fmt.Printf("no derivation; a failed branch:\n%s", seq.Branch(failed))
			return
		}
		e, _ := seq.Eliminate(seq.ToLJ(d))
		in, err := seq.Interpolate(e, s.Gamma[:split])
		if err != nil {
			fail(err)
		}
		fmt.Printf("interpolant: %s\n", in)
	case *lk != "":
		s, _ := sequent(*lk)
		d, v := seq.ProveLK(s.Gamma, []*cuho.Prop{s.C})
		if d == nil {
			fmt.Printf("no derivation; refuted by %s\n", seq.Assignment(v))
			return
		}
		fmt.Print(seq.ShowLK(d))
	case *growth >= 0:
		fmt.Println("n  cuts  rules  cut-free  G4ip")
		for n := 0; n <= *growth; n++ {
			d := seq.Family(n)
			e, _ := seq.Eliminate(d)
			p, _, _ := seq.Prove(d.Seq.Gamma, d.Seq.C)
			fmt.Printf("%-2d %-5d %-6d %-9d %d\n", n, d.Cuts(), d.Size(), e.Size(), p.Size())
		}
	case *twenty:
		for i, src := range cuho.Twenty {
			a := cuho.MustProp(src)
			d, _, calls := seq.Prove(nil, a)
			_, n, _ := cuho.Inhabit(a)
			fmt.Printf("%-2d %-40s G4ip %-5v %4d sequents   search %4d nodes\n", i+1, a, d != nil, calls, size(n))
		}
	default:
		flag.Usage()
		os.Exit(2)
	}
}

func size(n *cuho.Node) int {
	if n == nil {
		return 0
	}
	s := 1
	for _, c := range n.Kids {
		s += size(c)
	}
	return s
}
