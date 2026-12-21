// Package lpdual computes with the duality of L^p spaces in N7 Chapter 6:
// the norming function of a step function, the modulus of convexity of l^p
// in the plane, and near-maximizers of a functional on C[0, 1]
// (alg:refl-norming, alg:refl-modulus and alg:refl-attain).
//
// Norming takes the values f_1, ..., f_m of a step function on [0, 1] with m
// equal intervals and returns the values of u_f = |f|^(p-1) sgn f/||f||_p^(p-1)
// and the pairing of f with u_f, which equals ||f||_p.
//
// Modulus returns the modulus of convexity of the plane with the norm
// ||.||_p at eps, as the least value of 1 - ||(x + y)/2||_p over K unit
// vectors x and the unit vectors y with ||x - y||_p = eps.
//
// Attain takes a step function w on [0, 1], with the value vals[i] on
// [cuts[i], cuts[i+1]], and returns the norm of f -> int f w on C[0, 1]
// and the value of this functional at the mean f_n of sgn w over intervals
// of the length 1/n.
package lpdual

import "math"

// Norming returns the values of u_f on the m intervals and the pairing
// (1/m) sum f_i g_i.
func Norming(p float64, f []float64) ([]float64, float64) {
	// region norming
	m := float64(len(f))
	n := 0.0
	for _, v := range f {
		n += math.Pow(math.Abs(v), p)
	}
	n = math.Pow(n/m, 1/p)
	g := make([]float64, len(f))
	pair := 0.0
	for i, v := range f {
		g[i] = math.Copysign(math.Pow(math.Abs(v)/n, p-1), v)
		pair += v * g[i] / m
	}
	return g, pair
	// endregion
}

// Vec is a point of the plane.
type Vec [2]float64

// norm returns the l^p norm of v.
func norm(p float64, v Vec) float64 {
	return math.Pow(math.Pow(math.Abs(v[0]), p)+math.Pow(math.Abs(v[1]), p), 1/p)
}

// unit returns the unit vector of the l^p norm in the direction of the angle t.
func unit(p, t float64) Vec {
	d := Vec{math.Cos(t), math.Sin(t)}
	r := norm(p, d)
	return Vec{d[0] / r, d[1] / r}
}

func sub(a, b Vec) Vec { return Vec{a[0] - b[0], a[1] - b[1]} }

func mid2(a, b Vec) Vec { return Vec{(a[0] + b[0]) / 2, (a[1] + b[1]) / 2} }

// Modulus returns the modulus of convexity of the plane with the l^p norm at
// eps in (0, 2), found over K angles.
func Modulus(p, eps float64, K int) float64 {
	// region modulus
	best := 1.0
	for k := 0; k < K; k++ {
		t := 2 * math.Pi * float64(k) / float64(K)
		x := unit(p, t)
		lo, hi := 0.0, math.Pi // the distance from x grows with the turn u
		for range 60 {
			mid := (lo + hi) / 2
			if norm(p, sub(x, unit(p, t+mid))) < eps {
				lo = mid
			} else {
				hi = mid
			}
		}
		y := unit(p, t+hi)
		best = math.Min(best, 1-norm(p, mid2(x, y)))
	}
	return best
	// endregion
}

// step returns the value of the step function at t, extended by its end
// values outside [0, 1].
func step(cuts, vals []float64, t float64) float64 {
	for i := range vals {
		if t < cuts[i+1] {
			return vals[i]
		}
	}
	return vals[len(vals)-1]
}

// sgnMean returns the mean of sgn w over [a, b], with w extended by its end
// values outside [0, 1].
func sgnMean(cuts, vals []float64, a, b float64) float64 {
	s := 0.0
	last := len(vals) - 1
	for i, v := range vals {
		lo, hi := cuts[i], cuts[i+1]
		if i == 0 {
			lo = math.Inf(-1)
		}
		if i == last {
			hi = math.Inf(1)
		}
		l, r := math.Max(lo, a), math.Min(hi, b)
		if r > l && v != 0 {
			s += math.Copysign(r-l, v)
		}
	}
	return s / (b - a)
}

// Attain returns int |w| and int f_n w, both by the midpoint rule with m
// points.
func Attain(cuts, vals []float64, n, m int) (float64, float64) {
	// region attain
	h := 1 / (2 * float64(n))
	total, value := 0.0, 0.0
	for j := 0; j < m; j++ {
		t := (float64(j) + 0.5) / float64(m)
		w := step(cuts, vals, t)
		total += math.Abs(w) / float64(m)
		value += sgnMean(cuts, vals, t-h, t+h) * w / float64(m)
	}
	return total, value
	// endregion
}
