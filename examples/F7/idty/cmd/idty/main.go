// Command idty runs the kernel of F7 Type Theory, Chapter 9, with the
// identity type Id, its eliminator J and the operations on paths of
// Chapter 11.
//
//	idty -env                                  check the environment and print each declaration
//	idty -laws                                 check the groupoid laws, each with its trace
//	idty -check "λ(α : Type). λ(x : α). Id.refl α x" -type "Π(α : Type). Π(x : α). Id α x x"
//	idty -whnf "transport Nat (λ(_ : Nat). Bool) 2 2 (Id.refl Nat 2) Bool.true"
//	idty -equivs 3                             the bi-invertible maps Fin n → Fin m for n, m ≤ 3
package main

import (
	"flag"
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cic"
	"github.com/tamnd/math3-handbook/examples/F7/idty"
)

func main() {
	env := flag.Bool("env", false, "check the environment and print it")
	laws := flag.Bool("laws", false, "check the groupoid laws and print their traces")
	check := flag.String("check", "", "a term to check, with -type")
	typ := flag.String("type", "", "the type to check the term against")
	whnf := flag.String("whnf", "", "a term to put in weak head normal form")
	equivs := flag.Int("equivs", -1, "count the bi-invertible maps Fin n → Fin m for n, m up to this bound")
	flag.Parse()
	e, err := idty.Env()
	if err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
	fail := func(err error) {
		if err != nil {
			fmt.Println("error:", err)
			os.Exit(1)
		}
	}
	switch {
	case *env:
		fmt.Println(strings.Join(e.Log, "\n"))
	case *laws:
		for _, l := range idty.Laws {
			tr, err := idty.Check(e, l[2], l[1])
			fmt.Println(l[0] + ":")
			fmt.Println("  " + strings.Join(tr, "\n  "))
			fail(err)
		}
		_, err := idty.Check(e, idty.UIPTry, idty.UIP)
		fmt.Println("UIP by based path induction refused:", err)
	case *check != "" && *typ != "":
		tr, err := idty.Check(e, *check, *typ)
		fmt.Println(strings.Join(tr, "\n"))
		fail(err)
	case *whnf != "":
		t, err := cic.Parse(*whnf)
		fail(err)
		var steps []string
		r := cic.NewKernel(e).Whnf(t, &steps)
		fmt.Println(cic.Show(r))
		fmt.Println(strings.Join(steps, ", "))
	case *equivs >= 0:
		for n := 0; n <= *equivs; n++ {
			for m := 0; m <= *equivs; m++ {
				fmt.Printf("Fin %d → Fin %d: %d of %d maps are bi-invertible\n", n, m, len(idty.Equivs(n, m)), len(idty.Maps(n, m)))
			}
		}
	default:
		flag.Usage()
		os.Exit(2)
	}
}
