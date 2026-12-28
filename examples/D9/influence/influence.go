// Package influence has the programs of D9 Chapter 2. It computes the influences of a function on the cube
// {-1,1}^n in two ways, by counting the edges where the value changes and by the Fourier coefficients, and it checks
// the inequality of Poincaré and the edge isoperimetric inequality on small cubes. It also gives the tribes functions
// of Section 2.7, with their probabilities and influences as exact fractions.
package influence

import (
	"math/big"
	"math/bits"
)

// A point x of {-1,1}^n is a number from 0 to 2^n - 1: bit j of the number is 1 when x_{j+1} = -1. A set S of
// coordinates is also a number: bit j is 1 when j+1 is in S. A function is the slice of its 2^n values in the order
// of the points. So x^(1<<i) is the point x with the sign of x_{i+1} changed.

// Values returns the 2^n values of f, in the order of the points.
func Values(n int, f func(x int) int64) []int64 {
	v := make([]int64, 1<<n)
	for x := range v {
		v[x] = f(x)
	}
	return v
}

// Dim returns n for a table of 2^n values.
func Dim(v []int64) int {
	return bits.TrailingZeros(uint(len(v)))
}

// Majority returns the majority of n bits, n odd: the value is -1 when more than half of the bits are -1.
func Majority(n int) func(x int) int64 {
	return func(x int) int64 {
		if 2*bits.OnesCount(uint(x)) > n {
			return -1
		}
		return 1
	}
}

// Parity returns chi_S, the product of the coordinates in the set s.
func Parity(s int) func(x int) int64 {
	return func(x int) int64 {
		if bits.OnesCount(uint(s&x))%2 == 1 {
			return -1
		}
		return 1
	}
}

// And returns AND of n bits: the value is -1 only when all n bits are -1.
func And(n int) func(x int) int64 {
	return func(x int) int64 {
		if x == 1<<n-1 {
			return -1
		}
		return 1
	}
}

// Committees returns the vote of Section 2.1 on 9 bits: three committees of three vote by majority, and the
// majority of the three results decides.
func Committees(x int) int64 {
	m := Majority(3)
	t := 0
	for c := range 3 {
		if m((x>>(3*c))&7) == -1 {
			t |= 1 << c
		}
	}
	return m(t)
}

// Tribes returns the tribes function with s tribes of w bits: the value is -1 (true) when all w bits of some tribe
// are -1. The tribe c has the bits cw+1, ..., cw+w.
func Tribes(w, s int) func(x int) int64 {
	all := 1<<w - 1
	return func(x int) int64 {
		for c := range s {
			if (x>>(c*w))&all == all {
				return -1
			}
		}
		return 1
	}
}

// PivotalCount returns, for each coordinate i, the number of points x with f(x) != f(x^{(+)i}). The influence
// Inf_i[f] of a Boolean f is this number over 2^n, and the edges of direction i with two values are half of it.
func PivotalCount(v []int64) []int {
	n := Dim(v)
	c := make([]int, n)
	// region pivotal
	for i := range n {
		for x := range v {
			if v[x] != v[x^(1<<i)] {
				c[i]++
			}
		}
	}
	// endregion
	return c
}

// InfluencesByEdges returns the influences of a Boolean f, by PivotalCount.
func InfluencesByEdges(v []int64) []*big.Rat {
	out := []*big.Rat{}
	for _, c := range PivotalCount(v) {
		out = append(out, big.NewRat(int64(c), int64(len(v))))
	}
	return out
}

// DerivativeInfluences returns E[(D_i f)^2] for each i, for a function with integer values. For a Boolean f this
// is the influence; for other functions it is the definition of Section 2.3.
func DerivativeInfluences(v []int64) []*big.Rat {
	n := Dim(v)
	out := make([]*big.Rat, n)
	for i := range n {
		var s int64
		for x := range v {
			d := v[x] - v[x^(1<<i)]
			s += d * d
		}
		// (D_i f)^2 = d^2/4, and the mean divides by 2^n.
		out[i] = big.NewRat(s, 4*int64(len(v)))
	}
	return out
}

// Transform returns the sums 2^n hat f(S) = sum_x f(x) chi_S(x) for all sets S, by the fast transform.
func Transform(v []int64) []int64 {
	a := append([]int64(nil), v...)
	for h := 1; h < len(a); h *= 2 {
		for x := range a {
			if x&h == 0 {
				a[x], a[x|h] = a[x]+a[x|h], a[x]-a[x|h]
			}
		}
	}
	return a
}

// Coefficients returns the Fourier coefficients hat f(S) as exact fractions.
func Coefficients(v []int64) []*big.Rat {
	t := Transform(v)
	out := make([]*big.Rat, len(t))
	for s := range t {
		out[s] = big.NewRat(t[s], int64(len(v)))
	}
	return out
}

// InfluencesByFourier returns sum over S containing i of hat f(S)^2, for each i.
func InfluencesByFourier(v []int64) []*big.Rat {
	n := Dim(v)
	t := Transform(v)
	den := new(big.Int).Lsh(big.NewInt(1), uint(2*n))
	out := make([]*big.Rat, n)
	// region fourier
	for i := range n {
		num := new(big.Int)
		for s, c := range t {
			if s&(1<<i) != 0 {
				num.Add(num, new(big.Int).Mul(big.NewInt(c), big.NewInt(c)))
			}
		}
		out[i] = new(big.Rat).SetFrac(num, den)
	}
	// endregion
	return out
}

// Total returns the sum of a list of fractions, as the total influence is the sum of the influences.
func Total(r []*big.Rat) *big.Rat {
	s := new(big.Rat)
	for _, x := range r {
		s.Add(s, x)
	}
	return s
}

// Variance returns Var(f) as an exact fraction.
func Variance(v []int64) *big.Rat {
	var s, q int64
	for _, y := range v {
		s += y
		q += y * y
	}
	N := int64(len(v))
	// Var = q/N - (s/N)^2 = (qN - s^2)/N^2
	return big.NewRat(q*N-s*s, N*N)
}

// BoundaryEdges returns the number of edges of the cube of dimension n with one end in the set a and one end
// outside. The set is a mask of 2^n bits, with n at most 6.
func BoundaryEdges(a uint64, n int) int {
	b := 0
	for x := range 1 << n {
		if a>>x&1 == 1 {
			for i := range n {
				if a>>(x^(1<<i))&1 == 0 {
					b++
				}
			}
		}
	}
	return b
}

// TribesS returns the number s of tribes of width w in Section 2.7: the largest s with (1 - 2^-w)^s >= 1/2, that
// is, with probability at most 1/2 for the value true. The test is exact: 2 (2^w - 1)^s >= 2^(ws).
func TribesS(w int) int {
	q := new(big.Int).Sub(new(big.Int).Lsh(big.NewInt(1), uint(w)), big.NewInt(1)) // 2^w - 1
	// region tribes-s
	s := 0
	pow := big.NewInt(2) // 2 (2^w - 1)^s for s = 0
	for {
		next := new(big.Int).Mul(pow, q)
		if next.Cmp(new(big.Int).Lsh(big.NewInt(1), uint(w*(s+1)))) < 0 {
			return s
		}
		pow, s = next, s+1
	}
	// endregion
}

// TribesFalse returns Pr[Tribes_{w,s} = 1] = (1 - 2^-w)^s, the probability that no tribe agrees on true.
func TribesFalse(w, s int) *big.Rat {
	q := new(big.Int).Sub(new(big.Int).Lsh(big.NewInt(1), uint(w)), big.NewInt(1))
	num := new(big.Int).Exp(q, big.NewInt(int64(s)), nil)
	den := new(big.Int).Lsh(big.NewInt(1), uint(w*s))
	return new(big.Rat).SetFrac(num, den)
}

// TribesInfluence returns the influence of each bit of Tribes_{w,s}: 2^(1-w) (1 - 2^-w)^(s-1).
func TribesInfluence(w, s int) *big.Rat {
	r := TribesFalse(w, s-1)
	return r.Mul(r, big.NewRat(2, int64(1)<<w))
}

// BalancedMinMax runs through all balanced Boolean functions on n bits, 1 <= n <= 5, and returns the smallest value
// of MaxInf[f] = max_i Inf_i[f], with the number of balanced functions that reach it. A function is the set of its
// 2^(n-1) points with the value -1, a number with 2^(n-1) bits 1 out of 2^n bits, in the order of Gosper's rule.
func BalancedMinMax(n int) (*big.Rat, int64) {
	masks := [5]uint64{0x55555555, 0x33333333, 0x0F0F0F0F, 0x00FF00FF, 0x0000FFFF}
	size := 1 << n
	full := uint64(1)<<size - 1
	best, count := size+1, int64(0)
	for v := uint64(1)<<(size/2) - 1; v <= full && v != 0; {
		mx := 0
		for i := range n {
			sh := uint(1) << i
			flip := ((v>>sh)&masks[i] | (v&masks[i])<<sh) & full // the values of f(x^(1<<i))
			mx = max(mx, bits.OnesCount64(v^flip))
		}
		if mx < best {
			best, count = mx, 0
		}
		if mx == best {
			count++
		}
		t := v | (v - 1)
		v = (t + 1) | (((^t & -^t) - 1) >> (bits.TrailingZeros64(v) + 1))
	}
	return big.NewRat(int64(best), int64(size)), count
}
