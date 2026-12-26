package metric

import "math/big"

func minRat(x *big.Rat, ys ...*big.Rat) *big.Rat {
	for _, y := range ys {
		if y.Cmp(x) < 0 {
			x = y
		}
	}
	return x
}

func add(x, y *big.Rat) *big.Rat { return new(big.Rat).Add(x, y) }
func sub(x, y *big.Rat) *big.Rat { return new(big.Rat).Sub(x, y) }
func mul(x, y *big.Rat) *big.Rat { return new(big.Rat).Mul(x, y) }

// Differences counts the pairs of a reduced fraction a/q and a reduced
// fraction b/r on the circle by their distance k/(qr).
func Differences(q, r int) map[int]int {
	count := map[int]int{}
	for a := 0; a < q; a++ {
		for b := 0; b < r; b++ {
			if gcd(a, q) == 1 && gcd(b, r) == 1 {
				k := ((a*r-b*q)%(q*r) + q*r) % (q * r)
				count[min(k, q*r-k)]++
			}
		}
	}
	return count
}

// Overlap returns the measure of the intersection of A_q and A_r from the
// distances of the fractions. The values s = psi(q) and t = psi(r) are at
// most 1/2.
func Overlap(q, r int, s, t *big.Rat) *big.Rat {
	x, y := mul(s, big.NewRat(1, int64(q))), mul(t, big.NewRat(1, int64(r)))
	sum := new(big.Rat)
	for k, n := range Differences(q, r) {
		part := minRat(add(x, x), add(y, y), sub(add(x, y), big.NewRat(int64(k), int64(q*r))))
		if part.Sign() > 0 {
			sum.Add(sum, mul(part, big.NewRat(int64(n), 1)))
		}
	}
	return sum
}

// Intervals returns A_q as disjoint intervals in [0, 1], from left to right.
func Intervals(q int, s *big.Rat) [][2]*big.Rat {
	w := mul(s, big.NewRat(1, int64(q)))
	var v [][2]*big.Rat
	for a := 1; a < q; a++ {
		if gcd(a, q) == 1 {
			c := big.NewRat(int64(a), int64(q))
			v = append(v, [2]*big.Rat{sub(c, w), add(c, w)})
		}
	}
	return v
}

// IntervalOverlap returns the same measure from the intervals, for q, r > 1.
func IntervalOverlap(q, r int, s, t *big.Rat) *big.Rat {
	sum := new(big.Rat)
	for _, x := range Intervals(q, s) {
		for _, y := range Intervals(r, t) {
			lo, hi := x[0], minRat(x[1], y[1])
			if y[0].Cmp(lo) > 0 {
				lo = y[0]
			}
			if hi.Cmp(lo) > 0 {
				sum.Add(sum, sub(hi, lo))
			}
		}
	}
	return sum
}
