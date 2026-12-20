// Command tstr runs the programs of Chapter 13 of F7.
//
//	tstr -k 2 -card '(o→o)→o'
//	tstr -k 2 -table 4
//	tstr -k 3 -sound
//	tstr -canon 'Nat.add (choice Nat (Nonempty.intro Nat 0)) 1'
//
// With -card it prints the number of elements of the set of a simple type
// over a base set of k elements. With -table it prints the value of each
// numeral up to n as a table of f^n for each f of o → o. With -sound it runs
// every term of Chapter 2 in tstr.Terms through the model. With -canon it
// evaluates a closed term of type Nat in the kernel of Chapter 9, with the
// axiom choice of tstr.Choice added.
package main

import (
	"flag"
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cic"
	"github.com/tamnd/math3-handbook/examples/F7/stlc"
	"github.com/tamnd/math3-handbook/examples/F7/tstr"
)

func main() {
	k := flag.Int("k", 2, "the number of elements of the base set")
	card := flag.String("card", "", "print the number of elements of a type")
	table := flag.Int("table", -1, "print the values of the numerals up to n")
	sound := flag.Bool("sound", false, "check the model on the terms of Chapter 2")
	canon := flag.String("canon", "", "evaluate a closed term of type Nat")
	flag.Parse()
	s := tstr.Model{K: *k}
	switch {
	case *card != "":
		a, err := stlc.ParseType(*card)
		if err != nil {
			fail(err)
		}
		fmt.Println(s.Card(a))
	case *table >= 0:
		fmt.Print(s.Table(*table))
	case *sound:
		for _, t := range tstr.Terms {
			a, n, nf, err := s.Sound(t.G, t.M)
			if err != nil {
				fail(err)
			}
			fmt.Printf("%-9s %-17s %3d %-5s  %s\n", t.Name, a, n, tstr.Steps(n), nf)
		}
	case *canon != "":
		e, err := cic.Chapter()
		if err == nil {
			err = tstr.Choice(e)
		}
		if err != nil {
			fail(err)
		}
		r, err := tstr.Run(e, strings.TrimSpace(*canon))
		if err != nil {
			fail(err)
		}
		fmt.Println(r)
	default:
		flag.Usage()
		os.Exit(2)
	}
}

func fail(err error) {
	fmt.Fprintln(os.Stderr, err)
	os.Exit(1)
}
