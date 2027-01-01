// Command gysintable prints the cohomology groups of the circle bundles over
// CP^2 with the Euler classes k h for 0 <= k <= 6, and of the unit tangent
// bundles of the closed oriented surfaces of genus g <= 5, as in Section 3.9
// of G11.
package main

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/G11/gysin"
)

func row(gs []gysin.Group) string {
	var s []string
	for _, g := range gs {
		s = append(s, fmt.Sprintf("%-10s", g))
	}
	return strings.TrimRight(strings.Join(s, " "), " ")
}

func main() {
	fmt.Println("circle bundles over CP^2, e = k h; H^0 to H^5")
	for k := 0; k <= 6; k++ {
		fmt.Printf("k = %d   %s\n", k, row(gysin.CP2(k).SphereBundle()))
	}
	fmt.Println("unit tangent bundles of surfaces of genus g; H^0 to H^3")
	for g := 0; g <= 5; g++ {
		fmt.Printf("g = %d   %s\n", g, row(gysin.Surface(g, 2-2*g).SphereBundle()))
	}
}
