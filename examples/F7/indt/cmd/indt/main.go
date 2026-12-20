// Command indt runs the programs of F7 Type Theory, Chapter 8.
//
//	indt -decl Tree                 positivity, recursor type and ι-rules of a declaration of the chapter
//	indt -decl "inductive D | lam : (f : D → D) → D"
//	indt -all                       the same for every declaration of the chapter
//	indt -t "add 2 3"               type, normal form and step counts of a term of System T
//	indt -t "R a g 3" -trace        each step, for a term with free variables
package main

import (
	"flag"
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/indt"
)

func report(src string) {
	if s, ok := indt.Chapter[src]; ok {
		src = s
	}
	d, err := indt.ParseDecl(src)
	if err != nil {
		fmt.Println("parse:", err)
		os.Exit(1)
	}
	fmt.Println(d)
	if err := indt.Positive(d); err != nil {
		fmt.Println("not strictly positive:", err)
		return
	}
	fmt.Println("strictly positive")
	fmt.Printf("%s.rec : %s\n", d.Name, d.Recursor())
	for _, r := range d.Iota() {
		fmt.Println("  " + r)
	}
}

func main() {
	decl := flag.String("decl", "", "a declaration, or the name of one of the chapter")
	all := flag.Bool("all", false, "report on every declaration of the chapter")
	term := flag.String("t", "", "a term of System T to normalize")
	trace := flag.Bool("trace", false, "print each step of -t")
	limit := flag.Int("limit", 1000000, "the largest number of steps")
	flag.Parse()
	switch {
	case *decl != "":
		report(*decl)
	case *all:
		for i, name := range indt.Names {
			if i > 0 {
				fmt.Println()
			}
			report(name)
		}
	case *term != "":
		m, err := indt.ParseT(*term)
		if err != nil {
			fmt.Println("parse:", err)
			os.Exit(1)
		}
		if a, err := indt.TypeOf(map[string]*indt.SType{}, m); err == nil {
			fmt.Println("type:", a)
		} else {
			fmt.Println("no type:", err)
		}
		var steps []string
		var tr *[]string
		if *trace {
			tr = &steps
		}
		nf, b, i, err := indt.Normalize(m, *limit, tr)
		if *trace {
			fmt.Println(strings.Join(steps, "\n→ "))
		}
		if err != nil {
			fmt.Println(err)
			os.Exit(1)
		}
		fmt.Printf("%s in %d steps: %d β, %d ι\n", indt.Show(nf), b+i, b, i)
	default:
		flag.Usage()
	}
}
