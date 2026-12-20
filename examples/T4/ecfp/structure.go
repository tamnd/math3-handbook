package ecfp

import (
	"math/big"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/T1/qres"
	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// Random returns a uniform random point of y^2 = x^3 + ax + b over F_p for a
// prime p >= 5. It draws x from F_p or the extra value p, which stands for O,
// and a sign, and tries again when x^3 + ax + b is not a square. A point with
// y = 0, and O, are kept only for one of the two signs, so each of the
// #E(F_p) points has the same chance 1/(2(p + 1)) in each try.
func Random(a, b, p int64, rng *rand.Rand) ellcurve.Point[*big.Int] {
	E := Short(a, b).Over(p)
	for {
		x, s := rng.Int64N(p+1), rng.IntN(2)
		if x == p {
			if s == 0 {
				return E.O()
			}
			continue
		}
		f := mod((x*x%p+a)%p*x+b, p)
		y, ok := qres.Sqrt(uint64(f), uint64(p))
		switch {
		case !ok:
			continue
		case y == 0 && s == 1:
			continue
		case s == 1:
			y = uint64(p) - y
		}
		return E.PointInt(x, int64(y))
	}
}

// region structure
// Structure returns n1 and n2 with E(F_p) = Z/n1 x Z/n2 and n1 | n2, for
// y^2 = x^3 + ax + b and a prime p >= 5 of good reduction. The exponent n2 is
// the lcm of the orders of t random points; it is wrong with probability at
// most the sum of l^(-t) over the primes l dividing n2. Then n1 = N/n2.
func Structure(a, b, p int64, t int, rng *rand.Rand) (n1, n2 int64, err error) {
	N := Short(a, b).Count(p)
	E := Short(a, b).Over(p)
	n2 = 1
	for range t {
		P := Random(a, b, p, rng)
		d, err := Order(E, p, P)
		if err != nil {
			return 0, 0, err
		}
		n2 = n2 / gcd(n2, d) * d
	}
	return N / n2, n2, nil
}

// endregion

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
