package mapping_class

import (
	"math/big"
	"math/rand"
)

// region growth

// Growth starts with the curve a, applies random twists, and returns the number of digits of the
// intersection number with a after each 100 steps. The curve has the class p*a + q*b.
func Growth(seed int64, steps int) []int {
	rng := rand.New(rand.NewSource(seed))
	p, q := big.NewInt(1), big.NewInt(0)
	var digits []int
	for i := 1; i <= steps; i++ {
		switch rng.Intn(4) {
		case 0:
			p.Add(p, q) // the twist about a
		case 1:
			p.Sub(p, q)
		case 2:
			q.Sub(q, p) // the twist about b
		case 3:
			q.Add(q, p)
		}
		if i%100 == 0 {
			digits = append(digits, len(new(big.Int).Abs(q).String()))
		}
	}
	return digits
}

// endregion
