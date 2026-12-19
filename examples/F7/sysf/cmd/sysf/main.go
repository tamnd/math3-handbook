// Command sysf runs the programs of F7 Type Theory, Chapter 5, on System F.
//
//	sysf -check "ΛX.λx:X.x"      the typing derivation of a closed term
//	sysf -trace "not true"       the reduction of a typed term, step by step
//	sysf -norm "add 2 3"         the type, the steps and the normal form
//	sysf -defs                   the library of encodings with their types
//	sysf -free                   the free theorem of lists on three terms
package main

import (
	"flag"
	"fmt"
	"os"

	"github.com/tamnd/math3-handbook/examples/F7/sysf"
	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

func main() {
	check := flag.String("check", "", "print the typing derivation of a closed term")
	trace := flag.String("trace", "", "print the reduction of a closed term")
	norm := flag.String("norm", "", "normalize a closed term, typed and erased")
	defs := flag.Bool("defs", false, "print the library of encodings")
	free := flag.Bool("free", false, "check the free theorem of lists")
	limit := flag.Int("limit", 10000, "the largest number of steps")
	flag.Parse()
	parse := func(src string) *sysf.Term {
		m, err := sysf.Parse(src)
		if err != nil {
			fmt.Println("parse:", err)
			os.Exit(1)
		}
		return m
	}
	switch {
	case *check != "":
		d, err := sysf.Check(nil, parse(*check))
		if err != nil {
			fmt.Println("no type:", err)
			os.Exit(1)
		}
		fmt.Print(d)
	case *trace != "":
		fmt.Print(sysf.Reduce(parse(*trace), *limit))
	case *norm != "":
		m := parse(*norm)
		a, err := sysf.TypeOf(m)
		if err != nil {
			fmt.Println("no type:", err)
			os.Exit(1)
		}
		r := sysf.Reduce(m, *limit)
		b, t := r.Count()
		n, k, ok := sysf.Normalize(m, *limit)
		fmt.Printf("type      %s\n", a)
		fmt.Printf("typed     %d steps: %d β, %d β∀; normal %v\n", b+t, b, t, r.Normal)
		fmt.Printf("typed nf  %s\n", r.Terms[len(r.Terms)-1])
		fmt.Printf("erased    %d steps in normal order; normal %v\n", k, ok)
		fmt.Printf("value     %s\n", sysf.Value(a, n))
	case *defs:
		for _, d := range sysf.Defs {
			m, _ := sysf.Lookup(d[0])
			a, err := sysf.TypeOf(m)
			if err != nil {
				fmt.Printf("%-8s no type: %v\n", d[0], err)
				continue
			}
			fmt.Printf("%-8s : %s\n", d[0], a)
		}
	case *free:
		for _, src := range []string{"ΛX.id [List X]", "rev", "twice"} {
			r := parse(src)
			a, _ := sysf.TypeOf(r)
			lhs, rhs, eq := sysf.FreeTheorem(r)
			fmt.Printf("r = %s : %s\n  map f (r l)    %s\n  r l′ cons nil  %s\n  equal %v\n",
				src, a, ulc.Show(lhs), ulc.Show(rhs), eq)
		}
	default:
		flag.Usage()
	}
}
