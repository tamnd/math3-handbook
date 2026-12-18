// Command stlc checks, infers or normalizes a simply typed term.
//
//	go run ./F7/stlc/cmd/stlc 'λf:o→o.λx:o.f(fx)'
//	go run ./F7/stlc/cmd/stlc -infer 'λx.λy.λz.xz(yz)'
//	go run ./F7/stlc/cmd/stlc -weak '(λf:N.λx:o→o.f(fx))(λf:o→o.λx:o.f(fx))'
//
// With no flag it reads a term in the style of Church and prints its typing
// derivation. With -infer it reads an untyped term and prints the type
// equations, the steps of unification and the principal type. With -weak it
// reads a typed term of the → fragment and prints the trace of the proof of
// weak normalization. A term can use \ for λ, -> for →, and N for the type
// (o → o) → o → o.
package main

import (
	"flag"
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/stlc"
)

func main() {
	infer := flag.Bool("infer", false, "infer the principal type of an untyped term")
	weak := flag.Bool("weak", false, "print the weak normalization of a typed term")
	limit := flag.Int("n", 1000, "the largest number of steps")
	flag.Parse()
	src := strings.Join(flag.Args(), " ")
	if *infer {
		fmt.Print(stlc.Report(src))
		return
	}
	m, err := stlc.Parse(src)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(2)
	}
	d, err := stlc.Check(nil, m)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	if !*weak {
		fmt.Print(d)
		return
	}
	t, err := stlc.Index(m)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(2)
	}
	steps, ok := stlc.WeakNormalize(nil, t, *limit)
	fmt.Print(stlc.TraceWeak(steps))
	if !ok {
		fmt.Println("stopped after", *limit, "steps")
	}
}
