// Command girsn runs the programs of F7 Type Theory, Chapter 6.
//
//	girsn -nu "(λx.x x) (λy.y)"    ν of a pure term, the longest reduction
//	girsn -least "x ((λy.y) z)"     the universe of a term and its least set
//	girsn -ack 2,3                  the Ackermann-Péter function in System F
package main

import (
	"flag"
	"fmt"
	"os"

	"github.com/tamnd/math3-handbook/examples/F7/girsn"
	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

func main() {
	nu := flag.String("nu", "", "print ν of a pure term")
	least := flag.String("least", "", "print the universe of a pure term and its least set")
	ack := flag.String("ack", "", "normalize ack m n, given as m,n")
	limit := flag.Int("limit", 100000, "the largest number of terms or steps")
	flag.Parse()
	parse := func(src string) *ulc.Term {
		m, err := ulc.Parse(src)
		if err != nil {
			fmt.Println("parse:", err)
			os.Exit(1)
		}
		return ulc.ToIndex(m)
	}
	switch {
	case *nu != "":
		l := girsn.NewLongest(*limit)
		v, err := l.Nu(parse(*nu))
		if err != nil {
			fmt.Println(err)
			os.Exit(1)
		}
		fmt.Printf("ν = %d (%d terms)\n", v, l.Terms())
	case *least != "":
		u, err := girsn.Close([]*ulc.Term{parse(*least)}, *limit)
		if err != nil {
			fmt.Println(err)
			os.Exit(1)
		}
		r := u.Least()
		for i, m := range u.Terms {
			fmt.Printf("ν %2d  neutral %-5v  least %-5v  %s\n", u.Nu[i], girsn.Neutral(m), r[i], ulc.Show(m))
		}
	case *ack != "":
		var m, n int
		if _, err := fmt.Sscanf(*ack, "%d,%d", &m, &n); err != nil {
			fmt.Println("ack: want m,n")
			os.Exit(1)
		}
		v, k, ok := girsn.AckF(m, n, *limit)
		fmt.Printf("A(%d,%d) = %d in %d steps; normal %v; recursion %d\n", m, n, v, k, ok, girsn.AckSpec(m, n))
	default:
		flag.Usage()
	}
}
