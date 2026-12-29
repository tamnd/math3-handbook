// Package learn has the programs of D9 Chapter 5. It computes the exact acceptance probabilities of the BLR test,
// of the election test and of the noise test, and the success probability of self-correction. It also runs the three
// learning algorithms of the chapter on random examples or queries with a fixed seed: the low-degree algorithm, the
// Goldreich-Levin search and the Kushilevitz-Mansour learner.
package learn

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
	"sort"

	"github.com/tamnd/math3-handbook/examples/D9/walsh"
)

// A point x of {-1,1}^n is a number from 0 to 2^n - 1 with bit j equal to 1 when x_{j+1} = -1, as in package walsh.
// So the product xy of two points is the XOR x ^ y, and a set S of coordinates is also a number.

// Dim returns n for a table of 2^n values.
func Dim(v []int64) int { return bits.Len(uint(len(v))) - 1 }

// BLRAcceptance returns Pr[f(x) f(y) f(xy) = 1] for independent uniform x and y, by a count over all pairs.
func BLRAcceptance(v []int64) *big.Rat {
	// region blr
	var acc int64
	for x := range v {
		for y := range v {
			if v[x]*v[y]*v[x^y] == 1 {
				acc++
			}
		}
	}
	// endregion
	return big.NewRat(acc, int64(len(v))*int64(len(v)))
}

// CubeSum returns the sum of hat f(S)^3 over all sets S.
func CubeSum(c []*big.Rat) *big.Rat {
	s := new(big.Rat)
	for _, a := range c {
		s.Add(s, new(big.Rat).Mul(a, new(big.Rat).Mul(a, a)))
	}
	return s
}

// Half returns 1/2 + r/2.
func Half(r *big.Rat) *big.Rat {
	h := new(big.Rat).Add(big.NewRat(1, 1), r)
	return h.Mul(h, big.NewRat(1, 2))
}

// ParityDistance returns the distance from f to the nearest parity and one nearest set: (1 - max hat f(S)) / 2.
func ParityDistance(c []*big.Rat) (*big.Rat, int) {
	best := 0
	for s := range c {
		if c[s].Cmp(c[best]) > 0 {
			best = s
		}
	}
	d := new(big.Rat).Sub(big.NewRat(1, 1), c[best])
	return d.Mul(d, big.NewRat(1, 2)), best
}

// naeTriples lists the six triples of bits (a, b, c) that are not all equal, as the numbers 4a + 2b + c.
var naeTriples = []int{1, 2, 3, 4, 5, 6}

// NAEAcceptance returns the probability that the election test accepts f. For each coordinate i the test picks
// (x_i, y_i, z_i) uniformly from the six triples that are not all equal, independently over i, and it accepts when
// f(x), f(y), f(z) are not all equal. The count runs over all 6^n choices.
func NAEAcceptance(v []int64) *big.Rat {
	n := Dim(v)
	var acc, total int64
	idx := make([]int, n)
	for {
		x, y, z := 0, 0, 0
		for i, t := range idx {
			tr := naeTriples[t]
			x |= (tr >> 2 & 1) << i
			y |= (tr >> 1 & 1) << i
			z |= (tr & 1) << i
		}
		total++
		if !(v[x] == v[y] && v[y] == v[z]) {
			acc++
		}
		i := 0
		for i < n && idx[i] == 5 {
			idx[i] = 0
			i++
		}
		if i == n {
			break
		}
		idx[i]++
	}
	return big.NewRat(acc, total)
}

// Stab returns Stab_rho[f] = sum of rho^|S| hat f(S)^2.
func Stab(c []*big.Rat, rho *big.Rat) *big.Rat {
	s := new(big.Rat)
	for set, a := range c {
		p := new(big.Rat).SetInt64(1)
		for k := 0; k < bits.OnesCount(uint(set)); k++ {
			p.Mul(p, rho)
		}
		s.Add(s, p.Mul(p, new(big.Rat).Mul(a, a)))
	}
	return s
}

// NoiseAcceptance returns the probability that the noise test of Section 5.4 accepts f: x and y are uniform, each
// bit w_i of w is 1 with probability (1 + rho)/2 and -1 otherwise, z = xyw, and the test accepts when
// f(x) f(y) f(z) = 1. The count runs over all x, y, w with their weights.
func NoiseAcceptance(v []int64, rho *big.Rat) *big.Rat {
	n := Dim(v)
	plus := Half(rho)
	minus := new(big.Rat).Sub(big.NewRat(1, 1), plus)
	acc := new(big.Rat)
	for w := range v {
		pw := new(big.Rat).SetInt64(1)
		for i := 0; i < n; i++ {
			if w>>i&1 == 1 {
				pw.Mul(pw, minus)
			} else {
				pw.Mul(pw, plus)
			}
		}
		var cnt int64
		for x := range v {
			for y := range v {
				if v[x]*v[y]*v[x^y^w] == 1 {
					cnt++
				}
			}
		}
		acc.Add(acc, pw.Mul(pw, big.NewRat(cnt, int64(len(v))*int64(len(v)))))
	}
	return acc
}

// NoiseFormula returns 1/2 + (1/2) sum of rho^|S| hat f(S)^3.
func NoiseFormula(c []*big.Rat, rho *big.Rat) *big.Rat {
	s := new(big.Rat)
	for set, a := range c {
		p := new(big.Rat).SetInt64(1)
		for k := 0; k < bits.OnesCount(uint(set)); k++ {
			p.Mul(p, rho)
		}
		s.Add(s, p.Mul(p, new(big.Rat).Mul(a, new(big.Rat).Mul(a, a))))
	}
	return Half(s)
}

// CorrectionProbability returns Pr_y[f(y) f(xy) = chi_S(x)], the probability that one vote of self-correction at the
// point x gives the value of the parity chi_S.
func CorrectionProbability(v []int64, s, x int) *big.Rat {
	// region correction
	var good int64
	for y := range v {
		if v[y]*v[x^y] == walsh.Chi(s, x) {
			good++
		}
	}
	// endregion
	return big.NewRat(good, int64(len(v)))
}

// Example is a random example (x, f(x)).
type Example struct {
	X int
	Y int64
}

// Examples draws m independent uniform points of {-1,1}^n and labels them by f.
func Examples(rng *rand.Rand, n, m int, f func(int) int64) []Example {
	ex := make([]Example, m)
	for j := range ex {
		x := rng.IntN(1 << n)
		ex[j] = Example{x, f(x)}
	}
	return ex
}

// Estimate returns the empirical coefficient (1/m) sum of f(x) chi_S(x) over the examples.
func Estimate(ex []Example, s int) float64 {
	var t int64
	for _, e := range ex {
		t += e.Y * walsh.Chi(s, e.X)
	}
	return float64(t) / float64(len(ex))
}

// SetsUpTo returns the sets S of [n] with |S| <= d, in increasing order of the numbers.
func SetsUpTo(n, d int) []int {
	var out []int
	for s := 0; s < 1<<n; s++ {
		if bits.OnesCount(uint(s)) <= d {
			out = append(out, s)
		}
	}
	return out
}

// LowDegree is the low-degree algorithm: it estimates hat f(S) for every S with |S| <= d from the examples.
func LowDegree(n, d int, ex []Example) map[int]float64 {
	// region lowdegree
	g := map[int]float64{}
	for _, s := range SetsUpTo(n, d) {
		g[s] = Estimate(ex, s)
	}
	// endregion
	return g
}

// Eval returns g(x) = sum of g_S chi_S(x).
func Eval(g map[int]float64, x int) float64 {
	var t float64
	for s, a := range g {
		t += a * float64(walsh.Chi(s, x))
	}
	return t
}

// Sign returns sgn t with sgn 0 = 1.
func Sign(t float64) int64 {
	if t < 0 {
		return -1
	}
	return 1
}

// Error returns Pr_x[sgn g(x) != f(x)] over all 2^n points.
func Error(n int, g map[int]float64, f func(int) int64) float64 {
	bad := 0
	for x := 0; x < 1<<n; x++ {
		if Sign(Eval(g, x)) != f(x) {
			bad++
		}
	}
	return float64(bad) / float64(int(1)<<n)
}

// SquareError returns E[(f - g)^2] over all 2^n points.
func SquareError(n int, g map[int]float64, f func(int) int64) float64 {
	var t float64
	for x := 0; x < 1<<n; x++ {
		d := float64(f(x)) - Eval(g, x)
		t += d * d
	}
	return t / float64(int(1)<<n)
}

// Halfspace returns sgn(a0 + a_1 x_1 + ... + a_n x_n); the caller makes sure that the sum is never 0.
func Halfspace(a0 int64, a []int64) func(int) int64 {
	return func(x int) int64 {
		t := a0
		for i, ai := range a {
			if x>>i&1 == 1 {
				t -= ai
			} else {
				t += ai
			}
		}
		if t == 0 {
			panic("halfspace sum 0")
		}
		if t < 0 {
			return -1
		}
		return 1
	}
}

// PrefixWeight returns W_{S|k} = sum of hat f(S u T)^2 over the sets T of {k+1, ..., n}, for S a set of [k].
func PrefixWeight(c []*big.Rat, k, s int) *big.Rat {
	w := new(big.Rat)
	low := 1<<k - 1
	for u, a := range c {
		if u&low == s {
			w.Add(w, new(big.Rat).Mul(a, a))
		}
	}
	return w
}

// GLSamples returns the number m of samples for each estimate of the search: ceil((32/theta^4) ln(16n/(theta^2 eta))).
func GLSamples(n int, theta, eta float64) int {
	return int(math.Ceil(32 / math.Pow(theta, 4) * math.Log(16*float64(n)/(theta*theta*eta))))
}

// Search is the outcome of one run of the Goldreich-Levin search.
type Search struct {
	List      []int             // the sets that the search returns
	Queries   int               // the number of values of f that it reads
	Estimates int               // the number of weights that it estimates
	Levels    [][]int           // the kept prefixes at the levels 0, ..., n
	Weights   []map[int]float64 // the estimates at each level
	Failed    bool              // a level had more than 4/theta^2 kept prefixes
}

// GoldreichLevin runs the search of Section 5.8 with queries to f. At level k it estimates W_{S|k} for the two
// children of each kept prefix with m samples, and it keeps a child when its estimate is at least theta^2/2.
func GoldreichLevin(rng *rand.Rand, n int, theta, eta float64, query func(int) int64) Search {
	m := GLSamples(n, theta, eta)
	limit := int(math.Floor(4 / (theta * theta)))
	res := Search{Levels: [][]int{{0}}, Weights: []map[int]float64{{0: 1}}}
	live := []int{0}
	// region search
	for k := 1; k <= n; k++ {
		low := 1<<k - 1
		var next []int
		est := map[int]float64{}
		for _, s := range live {
			for _, child := range []int{s, s | 1<<(k-1)} {
				var t int64
				for j := 0; j < m; j++ {
					z := rng.IntN(1<<n) &^ low
					y, y2 := rng.IntN(1<<k), rng.IntN(1<<k)
					t += query(y|z) * walsh.Chi(child, y) * query(y2|z) * walsh.Chi(child, y2)
				}
				res.Queries += 2 * m
				res.Estimates++
				e := float64(t) / float64(m)
				est[child] = e
				if e >= theta*theta/2 {
					next = append(next, child)
				}
			}
		}
		res.Levels = append(res.Levels, next)
		res.Weights = append(res.Weights, est)
		if len(next) > limit {
			res.Failed = true
			return res
		}
		live = next
	}
	// endregion
	sort.Ints(live)
	res.List = live
	return res
}

// KushilevitzMansour learns f with a Fourier 1-norm of at most s with queries: it runs the search with
// theta = eps/(2s) and failure eta/2, and then it estimates each listed coefficient from m2 examples, with
// m2 = ceil((64 s^2/eps^3) ln(64 s^2/(eps^2 eta))).
func KushilevitzMansour(rng *rand.Rand, n int, s, eps, eta float64, query func(int) int64) (map[int]float64, Search, int) {
	sr := GoldreichLevin(rng, n, eps/(2*s), eta/2, query)
	m2 := int(math.Ceil(64 * s * s / (eps * eps * eps) * math.Log(64*s*s/(eps*eps*eta))))
	g := map[int]float64{}
	for _, set := range sr.List {
		ex := Examples(rng, n, m2, query)
		g[set] = Estimate(ex, set)
	}
	return g, sr, m2
}

// OneNorm returns the sum of |hat f(S)|.
func OneNorm(c []*big.Rat) *big.Rat {
	t := new(big.Rat)
	for _, a := range c {
		t.Add(t, new(big.Rat).Abs(a))
	}
	return t
}

// Tail returns W^{>k}[f] for k = 0, ..., n as floats.
func Tail(c []*big.Rat) []float64 {
	w := walsh.Weights(c)
	out := make([]float64, len(w))
	for k := range w {
		t := new(big.Rat)
		for j := k + 1; j < len(w); j++ {
			t.Add(t, w[j])
		}
		out[k], _ = t.Float64()
	}
	return out
}

// Clause is a set of literals: a literal is +(i+1) for x_i true and -(i+1) for x_i false, with -1 as true.
type Clause []int

// CNF returns the AND of the clauses, with -1 as true.
func CNF(cl []Clause) func(int) int64 {
	return func(x int) int64 {
		for _, c := range cl {
			sat := false
			for _, l := range c {
				i := l
				if i < 0 {
					i = -i
				}
				isTrue := x>>(i-1)&1 == 1
				if (l > 0) == isTrue {
					sat = true
					break
				}
			}
			if !sat {
				return 1
			}
		}
		return -1
	}
}
