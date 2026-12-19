// Command cuho runs the programs of F7, Chapter 3. With -extract it reads a derivation in the text format of
// examples/F2/nd and prints its proof term; with -derive it reads a closed term and prints its derivation; with
// -normalize it prints the reduction trace of a closed term; with -inhabit it searches for a term of a formula and
// prints the search tree; with -kripke it searches for a countermodel; with -twenty it runs the search and the
// countermodel search on the twenty formulas of Exercise exr:cuho-twenty; with -canonical it prints the canonical
// model of a formula.
package main

import (
	"flag"
	"fmt"
	"os"

	"github.com/tamnd/math3-handbook/examples/F2/nd"
	"github.com/tamnd/math3-handbook/examples/F7/cuho"
)

func main() {
	extract := flag.String("extract", "", "a derivation in the text format of examples/F2/nd")
	derive := flag.String("derive", "", "a closed proof term")
	normalize := flag.String("normalize", "", "a closed proof term")
	inhabit := flag.String("inhabit", "", "a formula built with →, ∧ and ⊥")
	kripke := flag.String("kripke", "", "a formula")
	canonical := flag.String("canonical", "", "a formula built with →, ∧ and ⊥")
	twenty := flag.Bool("twenty", false, "the twenty formulas")
	flag.Parse()
	fail := func(err error) {
		fmt.Fprintln(os.Stderr, "cuho:", err)
		os.Exit(1)
	}
	switch {
	case *extract != "":
		d, err := nd.Parse(*extract)
		if err != nil {
			fail(err)
		}
		m, g, err := cuho.Extract(d)
		if err != nil {
			fail(err)
		}
		a, _ := cuho.TypeOf(g, m)
		fmt.Printf("%v ⊢ %s : %s\n", g, m, a)
	case *derive != "":
		m, err := cuho.Parse(*derive)
		if err != nil {
			fail(err)
		}
		d, err := cuho.Derive(nil, m)
		if err != nil {
			fail(err)
		}
		fmt.Print(cuho.Show(d))
	case *normalize != "":
		m, err := cuho.Parse(*normalize)
		if err != nil {
			fail(err)
		}
		ts, ks, ok := cuho.Normalize(nil, m, 100)
		fmt.Print(cuho.Trace(ts, ks))
		if !ok {
			fail(fmt.Errorf("no normal form within 100 steps"))
		}
	case *inhabit != "":
		a, err := cuho.ParseProp(*inhabit)
		if err != nil {
			fail(err)
		}
		m, tree, err := cuho.Inhabit(a)
		if err != nil {
			fail(err)
		}
		fmt.Print(tree)
		if m == nil {
			fmt.Println("no closed term")
		} else {
			fmt.Println("term:", m)
		}
	case *kripke != "":
		a, err := cuho.ParseProp(*kripke)
		if err != nil {
			fail(err)
		}
		if k := cuho.Countermodel(a, 5); k != nil {
			fmt.Println(k)
		} else {
			fmt.Println("no countermodel with at most 5 worlds")
		}
	case *canonical != "":
		a, err := cuho.ParseProp(*canonical)
		if err != nil {
			fail(err)
		}
		k, ws := cuho.Canonical(a)
		for i, w := range ws {
			fmt.Printf("w%d = {%s}, forces %s: %v\n", i, cuho.Join(w), a, k.Forces(i, a))
		}
		fmt.Println(k)
	case *twenty:
		for i, s := range cuho.Twenty {
			a := cuho.MustProp(s)
			m, _, _ := cuho.Inhabit(a)
			if m != nil {
				fmt.Printf("%2d  %-34s %s\n", i+1, a, m)
				continue
			}
			fmt.Printf("%2d  %-34s none; %v\n", i+1, a, cuho.Countermodel(a, 5))
		}
	default:
		flag.Usage()
		os.Exit(2)
	}
}
