// Package densities computes the mass of small balls for self-similar
// measures, full loads on dyadic squares, energies of finite stages and the
// mass of balls on the light cone.
package densities

import (
	"math"
	"math/big"
)

// region distribution
// Distribution returns the mass of [0, t] for the natural measure of the set
// of all numbers in [0, 1] with digits from the given list in the given base.
// The list has at least two digits. The remainders of a rational t repeat, and
// then the mass x beyond the repeated remainder solves a linear equation.
func Distribution(base int64, digits []int64, t *big.Rat) *big.Rat {
	one := big.NewRat(1, 1)
	if t.Sign() <= 0 {
		return new(big.Rat)
	}
	if t.Cmp(one) >= 0 {
		return one
	}
	sum, w := new(big.Rat), one
	seen := map[string][2]*big.Rat{}
	for {
		if p, ok := seen[t.RatString()]; ok {
			x := new(big.Rat).Sub(sum, p[0])
			x.Quo(x, new(big.Rat).Sub(p[1], w))
			return x.Add(p[0], x.Mul(x, p[1]))
		}
		seen[t.RatString()] = [2]*big.Rat{sum, w}
		u := new(big.Rat).Mul(t, big.NewRat(base, 1))
		a := new(big.Int).Quo(u.Num(), u.Denom()).Int64()
		t = u.Sub(u, big.NewRat(a, 1))
		below, hit := int64(0), false
		for _, d := range digits {
			if d < a {
				below++
			}
			hit = hit || d == a
		}
		w = new(big.Rat).Mul(w, big.NewRat(1, int64(len(digits))))
		sum = new(big.Rat).Add(sum, new(big.Rat).Mul(w, big.NewRat(below, 1)))
		if !hit {
			return sum
		}
	}
}

// endregion

// region quotient
// Quotient returns the mass of the closed ball around x with radius r, and
// this mass divided by (2r)^s, where s is the dimension of the set.
func Quotient(base int64, digits []int64, x, r *big.Rat) (*big.Rat, float64) {
	right := Distribution(base, digits, new(big.Rat).Add(x, r))
	left := Distribution(base, digits, new(big.Rat).Sub(x, r))
	mass := right.Sub(right, left)
	s := math.Log(float64(len(digits))) / math.Log(float64(base))
	m, _ := mass.Float64()
	d, _ := r.Float64()
	return mass, m / math.Pow(2*d, s)
}

// endregion

// Corner returns a lower and an upper bound for the natural measure of the
// four-corner set in the ball with radius r around the corner 0. It counts
// squares of the given level.
func Corner(level int, r float64) (lo, hi float64) {
	var visit func(x, y, side, mass float64, k int)
	visit = func(x, y, side, mass float64, k int) {
		switch {
		case math.Hypot(x+side, y+side) <= r:
			lo += mass
			hi += mass
		case math.Hypot(x, y) > r:
		case k == level:
			hi += mass
		default:
			q := side / 4
			for _, a := range []float64{0, 3 * q} {
				for _, b := range []float64{0, 3 * q} {
					visit(x+a, y+b, q, mass/4, k+1)
				}
			}
		}
	}
	visit(0, 0, 1, 1, 0)
	return lo, hi
}

// region loads
// Loads puts a full load on the marked squares with the side 2^-level in the
// unit square, one after the other. A dyadic square with the side 2^-k has the
// capacity 2^-k. All loads are in units of 2^-level. The result has one map
// for each size: load[j] belongs to the squares with the side 2^(j-level).
func Loads(level int, marked [][2]int) []map[[2]int]int {
	load := make([]map[[2]int]int, level+1)
	for j := range load {
		load[j] = map[[2]int]int{}
	}
	for _, q := range marked {
		t := 1
		for j := range load {
			t = min(t, 1<<j-load[j][[2]int{q[0] >> j, q[1] >> j}])
		}
		for j := range load {
			load[j][[2]int{q[0] >> j, q[1] >> j}] += t
		}
	}
	return load
}

// endregion

// region energy
// Energy returns the mean of |x-y|^-t over all pairs of the 2^k left end
// points of step k of the Cantor set, where the pairs x = y count as 0.
func Energy(k int, t float64) float64 {
	p := []float64{0}
	for range k {
		for i, n := 0, len(p); i < n; i++ {
			p[i] /= 3
			p = append(p, p[i]+2.0/3)
		}
	}
	sum := 0.0
	for i, x := range p {
		for _, y := range p[:i] {
			sum += 2 * math.Pow(math.Abs(x-y), -t)
		}
	}
	return sum / float64(len(p)*len(p))
}

// endregion

// ConeBall integrates the mass of the light cone in the ball of radius r
// around a point (a, 1) with |a| = 1, with the midpoint rule in |x'|. It uses
// the distances to the two sheets and not the closed formula.
func ConeBall(r float64, steps int) float64 {
	top := 1 + r/math.Sqrt2
	h, sum := top/float64(steps), 0.0
	for i := range steps {
		q := (float64(i) + 0.5) * h
		for _, height := range []float64{q, -q} {
			// q^2 - 2 q c + 1 + (height-1)^2 <= r^2 for the cosine c.
			c := (q*q + 1 + (height-1)*(height-1) - r*r) / (2 * q)
			sum += q * q * min(2, max(0, 1-c))
		}
	}
	return math.Sqrt2 * 2 * math.Pi * sum * h
}
