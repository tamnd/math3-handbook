// Command cic runs the kernel of F7 Type Theory, Chapter 9, in the
// environment of the chapter (Nat, Bool, Eq, List, Vec, TF, Nat.add, double).
//
//	cic -env                                   check the environment and print each declaration
//	cic -decl "inductive D | lam : (f : D → D) → D"
//	cic -check "λ(n : Nat). Eq.refl Nat n" -type "Π(n : Nat). Eq Nat (Nat.add n 0) n"
//	cic -whnf "Nat.add 2 1"                    weak head normal form, with each step
//	cic -conv "λ(m : Nat). Nat.add m 1" -with "Nat.succ"
package main

import (
	"flag"
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cic"
)

func main() {
	env := flag.Bool("env", false, "check the environment of the chapter and print it")
	decl := flag.String("decl", "", "an inductive declaration to check in the environment")
	check := flag.String("check", "", "a term to check, with -type")
	typ := flag.String("type", "", "the type to check the term against")
	whnf := flag.String("whnf", "", "a term to put in weak head normal form")
	conv := flag.String("conv", "", "a term to compare, with -with")
	with := flag.String("with", "", "the second term of -conv")
	flag.Parse()
	e, err := cic.Chapter()
	if err != nil {
		fmt.Println(err)
		os.Exit(1)
	}
	k := cic.NewKernel(e)
	fail := func(err error) {
		if err != nil {
			fmt.Println(err)
			os.Exit(1)
		}
	}
	switch {
	case *env:
		fmt.Println(strings.Join(e.Log, "\n"))
		for _, d := range cic.Rejected {
			_, err := e.AddInductive(d)
			fmt.Println("rejected:", err)
		}
	case *decl != "":
		n := len(e.Log)
		_, err := e.AddInductive(*decl)
		fmt.Println(strings.Join(e.Log[n:], "\n"))
		fail(err)
	case *check != "" && *typ != "":
		err := k.Run(*check, *typ)
		fmt.Println(strings.Join(k.Log, "\n"))
		fail(err)
	case *whnf != "":
		t, err := cic.Parse(*whnf)
		fail(err)
		var steps []string
		r := k.Whnf(t, &steps)
		fmt.Println(cic.Show(r))
		fmt.Println(strings.Join(steps, ", "))
	case *conv != "" && *with != "":
		a, err := cic.Parse(*conv)
		fail(err)
		b, err := cic.Parse(*with)
		fail(err)
		var steps []string
		ok := k.Conv(nil, a, b, &steps)
		fmt.Println(ok)
		fmt.Println(strings.Join(steps, ", "))
	default:
		flag.Usage()
		os.Exit(2)
	}
}
