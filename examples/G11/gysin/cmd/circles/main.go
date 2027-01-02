// Command circles prints the cohomology of two families of circle bundles,
// for the exercises of Chapter 3 of G11: the bundles over CP^3 with the
// Euler classes k h, and the bundles over S^2 x S^2 with the Euler classes
// a x + b y.
package main

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/G11/gysin"
)

func row(gs []gysin.Group) string {
	var s []string
	for _, g := range gs {
		s = append(s, fmt.Sprintf("%-9s", g))
	}
	return strings.TrimRight(strings.Join(s, " "), " ")
}

// region table
func main() {
	fmt.Println("over CP^3, e = k h; H^0 to H^7")
	for _, k := range []int{0, 1, 2, 6} {
		b := gysin.Bundle{Ranks: []int{1, 0, 1, 0, 1, 0, 1}, K: 2,
			Cup: map[int][][]int{0: {{k}}, 2: {{k}}, 4: {{k}}}}
		fmt.Printf("k = %d:         %s\n", k, row(b.SphereBundle()))
	}
	fmt.Println("over S^2 x S^2, e = a x + b y; H^0 to H^5")
	for _, ab := range [][2]int{{0, 0}, {1, 0}, {2, 0}, {1, 1}, {2, 4}, {6, 9}, {0, 5}} {
		a, b := ab[0], ab[1]
		bd := gysin.Bundle{Ranks: []int{1, 0, 2, 0, 1}, K: 2,
			Cup: map[int][][]int{0: {{a}, {b}}, 2: {{b, a}}}}
		fmt.Printf("a = %d, b = %d:  %s\n", a, b, row(bd.SphereBundle()))
	}
}

// endregion
