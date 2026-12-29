package hyperbolic

import (
	"fmt"
	"math/big"
	"math/rand"
)

// The computations of exr:hpbl-sturm.
func Example() {
	f := NewPoly(-1, 0, 0, 0, 1)
	fmt.Println(f, "has", CountReal(f), "real roots")
	g := Elementary(3, 2).Restrict(ints(1, 2, 3), ones(3))
	fmt.Println(g, "has", CountReal(g), "real roots")

	rng := rand.New(rand.NewSource(10))
	e3 := Elementary(5, 3)
	good := 0
	for range 1000 {
		x := make([]*big.Rat, 5)
		for i := range x {
			x[i] = big.NewRat(rng.Int63n(21)-10, 1)
		}
		if CountReal(e3.Restrict(x, ones(5))) == 3 {
			good++
		}
	}
	fmt.Println(good, "of 1000 points give three real roots")

	q := MPoly{N: 3, Terms: []Term{{rat(1), []int{0, 0, 4}}, {rat(-1), []int{4, 0, 0}}, {rat(-1), []int{0, 4, 0}}}}
	h := q.Restrict(ints(1, 0, 0), ints(0, 0, 1))
	fmt.Println(h, "has", CountReal(h), "real roots")
	// Output:
	// t^4 - 1 has 2 real roots
	// 3t^2 - 12t + 11 has 2 real roots
	// 1000 of 1000 points give three real roots
	// t^4 - 1 has 2 real roots
}
