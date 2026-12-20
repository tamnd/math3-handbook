// Command univ runs the programs of F7 Type Theory, Chapter 10.
//
//	univ -leq "imax u v" -than "max u v"
//	univ -sub
//	univ -hurkens 2000 -every 250
package main

import (
	"flag"
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/indt"
	"github.com/tamnd/math3-handbook/examples/F7/univ"
)

func main() {
	l := flag.String("leq", "", "a level l, with -than m: decide l ≤ m for all values of the variables")
	m := flag.String("than", "", "the level m of -leq")
	sub := flag.Bool("sub", false, "run the subsingleton test on the propositions of the chapter")
	hk := flag.Int("hurkens", 0, "type Hurkens's paradox and reduce it for at most this many steps")
	every := flag.Int("every", 100, "with -hurkens, print the size of the term every this many steps")
	defs := flag.Bool("defs", false, "print the definitions of Hurkens's paradox")
	flag.Parse()
	switch {
	case *l != "" && *m != "":
		a, err1 := univ.ParseLevel(*l)
		b, err2 := univ.ParseLevel(*m)
		if err1 != nil || err2 != nil {
			fmt.Println(err1, err2)
			os.Exit(1)
		}
		ok, trace := univ.Leq(a, b)
		fmt.Println(strings.Join(trace, "\n"))
		fmt.Printf("%s ≤ %s: %v\n", a, b, ok)
	case *sub:
		for _, n := range univ.PropNames {
			ok, why := univ.LargeElim(indt.MustDecl(univ.Props[n]))
			s := "Prop only"
			if ok {
				s = "every sort"
			}
			fmt.Printf("%-9s %-11s %s\n", n, s, why)
		}
	case *defs:
		fmt.Println(strings.Join(univ.Defs(), "\n"))
	case *hk > 0:
		fmt.Println(strings.Join(univ.Hurkens(*hk, *every), "\n"))
	default:
		flag.Usage()
		os.Exit(2)
	}
}
