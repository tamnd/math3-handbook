// Command ulc reads a λ-term and prints its reduction, one term on each line,
// with the form of the term with indices first.
//
//	go run ./F7/ulc/cmd/ulc '(λx.xx)((λy.y)z)'
//	go run ./F7/ulc/cmd/ulc -a -n 10 '(λx.y)Ω'
//
// The flag -a chooses applicative order in place of normal order, and -n
// bounds the number of steps. A term can use \ for λ, and the combinators
// I, K, S, B, ω, Ω and Y of the text.
package main

import (
	"flag"
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

func main() {
	app := flag.Bool("a", false, "applicative order")
	limit := flag.Int("n", 100, "the largest number of steps")
	flag.Parse()
	m, err := ulc.Parse(strings.Join(flag.Args(), " "))
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(2)
	}
	t := ulc.ToIndex(m)
	s := ulc.NormalOrder
	if *app {
		s = ulc.ApplicativeOrder
	}
	fmt.Println("indices:", t)
	ts, normal := ulc.Reduce(s, t, *limit)
	fmt.Print(ulc.Trace(ts))
	if normal {
		fmt.Println("normal form after", len(ts)-1, "steps")
	} else {
		fmt.Println("not in normal form after", len(ts)-1, "steps")
	}
}
