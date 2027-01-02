// Command cherntable prints the Chern classes of some bundles made from a
// bundle E of rank 2 by their roots, the counts of lines of Section 5.7 of
// G11, the values of the powers of s_1 on Grassmannians, and the Euler
// characteristics and Chern numbers of complete intersections.
package main

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/G11/chern"
)

func classes(name string, roots []chern.Poly, k, deg int) {
	p, err := chern.Elementary(chern.Total(roots).Part(deg, false), k)
	if err != nil {
		panic(err)
	}
	fmt.Printf("  c_%d(%s) = %s\n", deg, name, p.Format("c", true))
}

// signed writes c as "+ c" or "- |c|".
func signed(c int64) string {
	if c < 0 {
		return fmt.Sprintf("- %d", -c)
	}
	return fmt.Sprintf("+ %d", c)
}

func value(name string, p chern.Poly, k, n int) {
	v, err := chern.Integral(p, k, n)
	if err != nil {
		panic(err)
	}
	fmt.Printf("  %-34s %s\n", name, v.RatString())
}

func main() {
	fmt.Println("classes of bundles made from E of rank 2, in c_i = c_i(E)")
	for d := 1; d <= 3; d++ {
		classes("Sym^2 E", chern.SymRoots(2, 2), 2, d)
	}
	for d := 1; d <= 4; d++ {
		classes("Sym^3 E", chern.SymRoots(2, 3), 2, d)
	}
	classes("Sym^5 E", chern.SymRoots(2, 5), 2, 6)
	for d := 1; d <= 4; d++ {
		classes("End E", chern.EndRoots(2), 2, d)
	}

	fmt.Println("values on Grassmannians, with s_i = c_i(gamma^*)")
	cubic, _ := chern.Elementary(chern.Total(chern.SymRoots(2, 3)).Part(4, false), 2)
	quintic, _ := chern.Elementary(chern.Total(chern.SymRoots(2, 5)).Part(6, false), 2)
	quadric, _ := chern.Elementary(chern.Total(chern.SymRoots(2, 2)).Part(3, false), 2)
	value("c_4(Sym^3 gamma^*) on Gr_2(C^4)", cubic, 2, 4)
	value("c_6(Sym^5 gamma^*) on Gr_2(C^5)", quintic, 2, 5)
	value("c_3(Sym^2 gamma^*)^2 on Gr_2(C^5)", quadric.Pow(2), 2, 5)
	s1 := chern.Var(0)
	for n := 3; n <= 7; n++ {
		value(fmt.Sprintf("s_1^%d on Gr_2(C^%d)", 2*(n-2), n), s1.Pow(2*(n-2)), 2, n)
	}

	fmt.Println("Euler characteristics of hypersurfaces of degree d")
	fmt.Println("  d   curve in CP^2   surface in CP^3   threefold in CP^4")
	for d := 1; d <= 6; d++ {
		fmt.Printf("  %d   %13d   %15d   %17d\n", d,
			chern.Euler(2, []int{d}), chern.Euler(3, []int{d}), chern.Euler(4, []int{d}))
	}

	fmt.Println("surfaces of degree d in CP^3: c(TX) and (c_1^2, c_2)")
	for d := 1; d <= 6; d++ {
		t := chern.TangentClass(3, []int{d})
		c11, _ := chern.ChernNumber(3, []int{d}, []int{1, 1})
		c2, _ := chern.ChernNumber(3, []int{d}, []int{2})
		fmt.Printf("  d = %d   c = 1 %s h %s h^2   (%d, %d)\n", d, signed(t[1]), signed(t[2]), c11, c2)
	}

	fmt.Println("curves cut out by degrees d and e in CP^3: chi")
	for d := 1; d <= 4; d++ {
		fmt.Printf("  d = %d  ", d)
		for e := 1; e <= 4; e++ {
			fmt.Printf(" %5d", chern.Euler(3, []int{d, e}))
		}
		fmt.Println()
	}
}
