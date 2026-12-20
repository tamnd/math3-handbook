// Command dept runs the programs of F7 Type Theory, Chapter 7.
//
//	dept -check "λn v. cons n zero v" -type "Π(n : Nat). Vec n → Vec (succ n)"
//	dept -nf "(λf x. f (f x)) (λy. succ y)"
//	dept -cube
//
// The checker works in the signature of vectors: Nat, zero, succ, Vec, nil,
// cons, and one := succ zero.
package main

import (
	"flag"
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/dept"
)

func main() {
	check := flag.String("check", "", "a term to check, with -type")
	typ := flag.String("type", "", "the type to check the term against")
	nf := flag.String("nf", "", "a term to normalize by evaluation")
	cube := flag.Bool("cube", false, "run the four test terms on the eight corners of the λ-cube")
	flag.Parse()
	switch {
	case *check != "" && *typ != "":
		k := dept.Vectors()
		err := k.Run(*check, *typ)
		fmt.Println(strings.Join(k.Log, "\n"))
		if err != nil {
			fmt.Println(err)
			os.Exit(1)
		}
	case *nf != "":
		t, err := dept.Parse(*nf)
		if err != nil {
			fmt.Println(err)
			os.Exit(1)
		}
		fmt.Println(dept.Show(dept.Normalize(t)))
	case *cube:
		fmt.Println("rule  (*,*) (□,*) (*,□) (□,□)")
		fmt.Println(strings.Join(dept.Table(), "\n"))
	default:
		flag.Usage()
		os.Exit(2)
	}
}
