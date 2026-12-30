// Package kkl has the programs of D9 Chapter 7. It computes the influences of Boolean functions, the bounds of the
// theorems of Kahn, Kalai and Linial, of Talagrand and of Friedgut, the best function of a given set of bits, the
// distance of tribes to the functions of fewer bits, a random read-once formula, and the increasing functions on few
// bits.
package kkl

import (
	"fmt"
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
)

// A point x of {-1,1}^n is a number from 0 to 2^n - 1: bit j of the number is 1 when x_{j+1} = -1, as in the
// package walsh. A set J of coordinates is also a number: bit j is 1 when j+1 is in J. A Boolean function is the
// slice of its 2^n values in the order of the points.

// Dim returns n for a slice of length 2^n.
func Dim(v []int64) int { return bits.Len(uint(len(v))) - 1 }

// Influences returns Inf_i[f], the fraction of the points x with f(x) != f(x^{(+)i}), for i = 1, ..., n.
func Influences(v []int64) []*big.Rat {
	n := Dim(v)
	r := make([]*big.Rat, n)
	for i := range n {
		c := 0
		for x := range v {
			if v[x] != v[x^(1<<i)] {
				c++
			}
		}
		r[i] = big.NewRat(int64(c), int64(len(v)))
	}
	return r
}

// Floats returns the numbers r as float64.
func Floats(r []*big.Rat) []float64 {
	f := make([]float64, len(r))
	for i, x := range r {
		f[i], _ = x.Float64()
	}
	return f
}

// Variance returns Var(f) = 1 - E[f]^2 for a Boolean f.
func Variance(v []int64) *big.Rat {
	var s int64
	for _, y := range v {
		s += y
	}
	m := big.NewRat(s, int64(len(v)))
	m.Mul(m, m)
	return m.Sub(big.NewRat(1, 1), m)
}

// EdgeBound returns the lower bound of MaxInf[f] in prop:kkln-edge for a Boolean f that is not constant.
func EdgeBound(total, variance float64) float64 {
	// region edge
	r := total / variance // I' = I[f]/Var(f), at least 1
	return 9 / (r * r) * math.Pow(9, -r)
	// endregion
}

// KKLBound returns Var(f) ln n / (n ln 81), the bound of thm:kkln-kkl.
func KKLBound(n int, variance float64) float64 {
	return variance * math.Log(float64(n)) / (float64(n) * math.Log(81))
}

// TalagrandSum returns the right side of thm:kkln-talagrand for a real function with the values v: the sum over i
// of 2 ||D_i f||_2^2 / (1 + ln(||D_i f||_2 / ||D_i f||_1)), where a coordinate with D_i f = 0 adds 0.
func TalagrandSum(v []float64) float64 {
	n := bits.Len(uint(len(v))) - 1
	sum := 0.0
	for i := range n {
		// region talagrand
		n1, n2 := 0.0, 0.0 // E|D_i f| and E[(D_i f)^2]
		for x := range v {
			d := (v[x] - v[x^(1<<i)]) / 2 // D_i f(x) up to its sign
			n1 += math.Abs(d)
			n2 += d * d
		}
		n1, n2 = n1/float64(len(v)), n2/float64(len(v))
		if n2 > 0 {
			sum += 2 * n2 / (1 + math.Log(math.Sqrt(n2)/n1))
		}
		// endregion
	}
	return sum
}

// TalagrandBoolean returns the sum over i of 4 Inf_i / ln(e^2 / Inf_i), with 0 for Inf_i = 0.
func TalagrandBoolean(inf []float64) float64 {
	s := 0.0
	for _, a := range inf {
		if a > 0 {
			s += 4 * a / (2 - math.Log(a))
		}
	}
	return s
}

// TalagrandFactor returns (1 + L) (1 - e^-L) / L, the ratio of the bound (1 - r)/ln(1/r) in the proof of
// thm:kkln-talagrand to 1/(1 + L), with r = e^-L.
func TalagrandFactor(L float64) float64 {
	if L == 0 {
		return 1
	}
	return (1 + L) * (1 - math.Exp(-L)) / L
}

// TalagrandExact returns (1 + L) times the integral over u in [0, 1] of r^(2 (1 - u)/(1 + u)), r = e^-L, by the
// midpoint rule with m steps. This is the integral of the proof before the step r^(2/(1+u)) <= r.
func TalagrandExact(L float64, m int) float64 {
	s := 0.0
	for j := range m {
		u := (float64(j) + 0.5) / float64(m)
		s += math.Exp(-2 * L * (1 - u) / (1 + u))
	}
	return (1 + L) * s / float64(m)
}

// BestJunta returns g = sgn E[f | x_J], with sgn 0 = 1, and the number of points where f and g differ. By
// prop:kkln-best-junta no function of the bits in J differs from f at fewer points.
func BestJunta(v []int64, j int) (int, []int64) {
	// region best-junta
	sum := make(map[int]int64) // 2^(n - |J|) E[f | x_J] for each value x & j of the bits in J
	for x, y := range v {
		sum[x&j] += y
	}
	g := make([]int64, len(v))
	wrong := 0
	for x, y := range v {
		g[x] = 1
		if sum[x&j] < 0 {
			g[x] = -1
		}
		if g[x] != y {
			wrong++
		}
	}
	return wrong, g
	// endregion
}

// BestBySize returns, for k = 0, ..., n, the smallest number of points where f differs from a function of k of its
// bits, and a set J of size k that reaches it. It looks at all 2^n sets J, so it takes about 3 n 4^n steps.
func BestBySize(v []int64) ([]int, []int) {
	n := Dim(v)
	best, arg := make([]int, n+1), make([]int, n+1)
	for k := range best {
		best[k] = len(v) + 1
	}
	cnt := make([]int64, len(v))
	for j := range 1 << n {
		for x, y := range v {
			cnt[x&j] += y
		}
		wrong := 0
		for x, y := range v {
			if (cnt[x&j] < 0) != (y < 0) {
				wrong++
			}
		}
		for x := range v {
			cnt[x&j] = 0
		}
		if k := bits.OnesCount(uint(j)); wrong < best[k] {
			best[k], arg[k] = wrong, j
		}
	}
	return best, arg
}

// Coefficients returns the Fourier coefficients of f as exact fractions, in the order of the sets.
func Coefficients(v []int64) []*big.Rat {
	c := append([]int64(nil), v...)
	for h := 1; h < len(c); h <<= 1 {
		for i := 0; i < len(c); i += h << 1 {
			for j := i; j < i+h; j++ {
				a, b := c[j], c[j+h]
				c[j], c[j+h] = a+b, a-b
			}
		}
	}
	r := make([]*big.Rat, len(c))
	for s := range c {
		r[s] = big.NewRat(c[s], int64(len(c)))
	}
	return r
}

// OutsideWeight returns the sum of hat f(S)^2 over the sets S that are not inside J.
func OutsideWeight(v []int64, j int) *big.Rat {
	w := new(big.Rat)
	for s, c := range Coefficients(v) {
		if s&^j != 0 {
			w.Add(w, new(big.Rat).Mul(c, c))
		}
	}
	return w
}

// TribesCut returns the distance from Tribes_{w,s} to the best function of the bits that remain, when r[c] of the
// w bits of tribe c are removed. Given the kept bits, a tribe is alive if all its kept bits are -1; this has
// probability 2^-(w - r). A live tribe with no removed bit makes f = -1. Otherwise f = 1 with probability the
// product of 1 - 2^-r over the live tribes. The distance is 1/2 - E|h|/2, with h = E[f | kept bits].
func TribesCut(w int, r []int) *big.Rat {
	// region tribes-cut
	cnt := make([]int, w+1) // cnt[k] = number of tribes with k removed bits
	for _, k := range r {
		cnt[k]++
	}
	absH := new(big.Rat) // E|h|
	var walk func(k int, prob, pFalse *big.Rat, sure bool)
	walk = func(k int, prob, pFalse *big.Rat, sure bool) {
		if k > w {
			h := big.NewRat(-1, 1) // a live tribe with no removed bit: f = -1
			if !sure {
				h = new(big.Rat).Mul(big.NewRat(2, 1), pFalse)
				h.Sub(h, big.NewRat(1, 1))
			}
			absH.Add(absH, new(big.Rat).Mul(prob, new(big.Rat).Abs(h)))
			return
		}
		alive := big.NewRat(1, int64(1)<<(w-k))        // Pr[a tribe with k removed bits is alive]
		stay := big.NewRat(int64(1)<<k-1, int64(1)<<k) // 1 - 2^-k
		for a := 0; a <= cnt[k]; a++ {
			p := new(big.Rat).SetInt(new(big.Int).Binomial(int64(cnt[k]), int64(a)))
			p.Mul(p, ratPow(alive, a))
			p.Mul(p, ratPow(new(big.Rat).Sub(big.NewRat(1, 1), alive), cnt[k]-a))
			q := new(big.Rat).Mul(pFalse, ratPow(stay, a))
			walk(k+1, new(big.Rat).Mul(prob, p), q, sure || (k == 0 && a > 0))
		}
	}
	walk(0, big.NewRat(1, 1), big.NewRat(1, 1), false)
	d := new(big.Rat).Sub(big.NewRat(1, 1), absH)
	return d.Mul(d, big.NewRat(1, 2))
	// endregion
}

func ratPow(x *big.Rat, k int) *big.Rat {
	r := big.NewRat(1, 1)
	for range k {
		r.Mul(r, x)
	}
	return r
}

// SharpBound returns t 2^-w q^(s-2) (q - (t - 1) 2^-(w+1)) with q = 1 - 2^-w, the lower bound of the proof of
// prop:kkln-sharp for a function of bits that miss t of the s tribes.
func SharpBound(w, s, t int) float64 {
	p := math.Pow(2, -float64(w))
	q := 1 - p
	return float64(t) * p * math.Pow(q, float64(s-2)) * (q - float64(t-1)*p/2)
}

// Friedgut returns the degree k = ceil(I/eps) - 1, the cut tau = eps^2 9^(1-k) / I^2 and the bound
// I^3 9^(k-1) / eps^2 on the number of bits of the proof of thm:kkln-friedgut, for I > 0 and 0 < eps <= 1.
func Friedgut(total, eps *big.Rat) (int, float64, float64) {
	// region friedgut
	q := new(big.Rat).Quo(total, eps)
	c := new(big.Int).Quo(q.Num(), q.Denom()) // floor(I/eps)
	if !q.IsInt() {
		c.Add(c, big.NewInt(1))
	}
	k := int(c.Int64()) - 1
	I, _ := total.Float64()
	e, _ := eps.Float64()
	tau := e * e * math.Pow(9, float64(1-k)) / (I * I)
	return k, tau, I / tau
	// endregion
}

// IsIncreasing reports if f(x) <= f(y) whenever x <= y in each coordinate. A bit 1 stands for -1, so x <= y means
// that the bits of x contain those of y.
func IsIncreasing(v []int64) bool {
	n := Dim(v)
	for x := range v {
		for i := range n {
			if x&(1<<i) == 0 && v[x|1<<i] > v[x] {
				return false
			}
		}
	}
	return true
}

// Increasing returns all increasing Boolean functions on n <= 4 bits.
func Increasing(n int) [][]int64 {
	var all [][]int64
	size := 1 << n
	for t := range 1 << size {
		v := make([]int64, size)
		for x := range v {
			v[x] = 1
			if t>>x&1 == 1 {
				v[x] = -1
			}
		}
		if IsIncreasing(v) {
			all = append(all, v)
		}
	}
	return all
}

// Selector returns the function of the worked example of Section 7.5 on 4 bits: the majority of x_2, x_3, x_4 when
// x_1 = 1, and x_2 when x_1 = -1.
func Selector(x int) int64 {
	b := func(i int) int64 { return 1 - 2*int64(x>>(i-1)&1) }
	if b(1) == 1 {
		if b(2)+b(3)+b(4) > 0 {
			return 1
		}
		return -1
	}
	return b(2)
}

// NoIsolated returns the property "the graph on m vertices has no isolated vertex" as a Boolean function of its
// m(m-1)/2 edges, with the value -1 (true) when no vertex is isolated. Bit e is 1 (x_e = -1) when the edge e is
// present; the edges are the pairs a < b in lexicographic order.
func NoIsolated(m int) []int64 {
	var ea, eb []int
	for a := range m {
		for b := a + 1; b < m; b++ {
			ea, eb = append(ea, a), append(eb, b)
		}
	}
	v := make([]int64, 1<<len(ea))
	for x := range v {
		deg := make([]int, m)
		for e := range ea {
			if x>>e&1 == 1 {
				deg[ea[e]]++
				deg[eb[e]]++
			}
		}
		v[x] = -1
		for _, d := range deg {
			if d == 0 {
				v[x] = 1
			}
		}
	}
	return v
}

// MajorityInfluence returns the influence of each bit of the majority of n bits, n odd: binom(n-1, (n-1)/2) 2^(1-n).
func MajorityInfluence(n int) float64 {
	lg, _ := math.Lgamma(float64(n))
	lh, _ := math.Lgamma(float64(n+1) / 2)
	return math.Exp(lg - 2*lh - float64(n-1)*math.Ln2)
}

// TribesWeights returns W^0, ..., W^K of Tribes_{w,s}. The weights of the sets S != {} are the coefficients of z^|S|
// in 4 (q^2 + 4^-w ((1 + z)^w - 1))^s, q = 1 - 2^-w, since 1 - A_T has the coefficient -(-1)^|U| 2^-w on chi_U
// for each nonempty U inside the tribe T, where A_T is the indicator that T is all -1.
func TribesWeights(w, s, K int) []float64 {
	q := 1 - math.Pow(2, -float64(w))
	base := make([]float64, K+1)
	base[0] = q * q
	for j := 1; j <= K && j <= w; j++ {
		base[j] = math.Pow(4, -float64(w)) * float64(binom(w, j))
	}
	mul := func(a, b []float64) []float64 {
		c := make([]float64, K+1)
		for i, x := range a {
			for j, y := range b {
				if i+j <= K {
					c[i+j] += x * y
				}
			}
		}
		return c
	}
	r := make([]float64, K+1)
	r[0] = 1
	for e := s; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = mul(r, base)
		}
		base = mul(base, base)
	}
	out := make([]float64, K+1)
	for j := 1; j <= K; j++ {
		out[j] = 4 * r[j]
	}
	out[0] = 1 - 4*math.Pow(q, float64(s))*(1-math.Pow(q, float64(s))) // E[f]^2 = 1 - Var
	return out
}

func binom(n, k int) int64 {
	b := int64(1)
	for i := 0; i < k; i++ {
		b = b * int64(n-i) / int64(i+1)
	}
	return b
}

// Formula returns the values and the text of a read-once formula on n bits, drawn at random with the given seed.
// It starts with the trees x_1, ..., x_n and joins two random trees with AND or OR, chosen at random, until one
// tree is left. As elsewhere, -1 is true: an AND is -1 when both parts are -1.
func Formula(n int, seed uint64) ([]int64, string) {
	rng := rand.New(rand.NewPCG(seed, seed+1))
	vals := make([][]int64, n)
	text := make([]string, n)
	for i := range n {
		vals[i] = make([]int64, 1<<n)
		for x := range 1 << n {
			vals[i][x] = 1 - 2*int64(x>>i&1)
		}
		text[i] = fmt.Sprintf("x%d", i+1)
	}
	for len(vals) > 1 {
		a := rng.IntN(len(vals))
		b := rng.IntN(len(vals) - 1)
		if b >= a {
			b++
		}
		and := rng.IntN(2) == 0
		u, v := vals[a], vals[b]
		joined := make([]int64, 1<<n)
		for x := range joined {
			joined[x] = 1
			if (and && u[x] < 0 && v[x] < 0) || (!and && (u[x] < 0 || v[x] < 0)) {
				joined[x] = -1
			}
		}
		op := " | "
		if and {
			op = " & "
		}
		t := "(" + text[a] + op + text[b] + ")"
		if a > b {
			a, b = b, a
		}
		vals = append(vals[:b], vals[b+1:]...)
		text = append(text[:b], text[b+1:]...)
		vals[a], text[a] = joined, t
	}
	return vals[0], text[0]
}
