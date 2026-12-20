// Command lkern runs the programs of F7 Type Theory, Chapter 12 on an
// export file of Lean 4, written by lean4export (format 3.1).
//
//	lkern -axioms tiny.ndjson        the line of #print axioms for each declaration
//	lkern -axioms em.ndjson -only t_em,t_add
//	lkern -tree two_eq tiny.ndjson   the type and value of a declaration as trees
//	lkern -check tiny.ndjson         replay the export in the kernel of Chapter 9
package main

import (
	"flag"
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/lkern"
)

func main() {
	axioms := flag.Bool("axioms", false, "print the axioms of each declaration, in the form of #print axioms")
	only := flag.String("only", "", "with -axioms, a comma-separated list of the declarations to print")
	tree := flag.String("tree", "", "print the type and value of this declaration as trees of constructors")
	check := flag.Bool("check", false, "replay the declarations in the kernel of Chapter 9")
	flag.Parse()
	if flag.NArg() != 1 {
		fmt.Fprintln(os.Stderr, "usage: lkern [-axioms [-only a,b]] [-tree name] [-check] file.ndjson")
		os.Exit(2)
	}
	f, err := os.Open(flag.Arg(0))
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	env, err := lkern.Read(f)
	f.Close()
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	fmt.Printf("read %d lines, %d declarations\n", env.Lines, len(env.Decls))
	if *tree != "" {
		d, ok := env.Find(*tree)
		if !ok {
			fmt.Fprintln(os.Stderr, "no declaration", *tree)
			os.Exit(1)
		}
		fmt.Printf("%s %s\ntype:\n%s", d.Kind, d.Name, lkern.Tree(d.Type))
		if d.Value != nil {
			fmt.Printf("value:\n%s", lkern.Tree(d.Value))
		}
	}
	if *axioms {
		axs := lkern.Axioms(env)
		if *only != "" {
			for _, s := range strings.Split(*only, ",") {
				if _, ok := env.Find(s); !ok {
					fmt.Fprintln(os.Stderr, "no declaration", s)
					os.Exit(1)
				}
				fmt.Println(lkern.PrintAxioms(s, axs[s]))
			}
		} else {
			for _, d := range env.Decls {
				s := d.Name.String()
				fmt.Println(lkern.PrintAxioms(s, axs[s]))
			}
		}
	}
	if *check {
		log, err := lkern.Check(env)
		fmt.Println(strings.Join(log, "\n"))
		if err != nil {
			fmt.Println("stopped:", err)
			os.Exit(1)
		}
		fmt.Println("all declarations checked")
	}
}
