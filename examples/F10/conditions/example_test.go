package conditions_test

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F10/conditions"
)

// Eight conditions with three places are pairwise incompatible, and no
// antichain of conditions with three places is larger. With four places
// the bound is 16, so 17 such conditions always hold a compatible pair.
func Example() {
	eight := conditions.WithEntries(3, 3)
	m, sum := conditions.Count(eight)
	fmt.Println("antichain:", conditions.IsAntichain(eight), len(eight))
	fmt.Println("places and extensions:", m, sum)
	fmt.Println("largest, three places on six:", conditions.MaxAntichain(3, 6))
	fmt.Println("largest, four places on five:", conditions.MaxAntichain(4, 5))
	// Output:
	// antichain: true 8
	// places and extensions: 3 8
	// largest, three places on six: 8
	// largest, four places on five: 16
}
