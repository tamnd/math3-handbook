// Package threshold has the programs of D9 Chapter 8. It writes the measure mu_p(A) of a set A of points of
// {0,1}^n as a polynomial in p with integer coefficients, from the number of points of A of each weight. It checks the
// formula of Margulis and Russo in exact fractions, finds the critical probability and the window of an up-set by
// bisection, and counts graph properties on all graphs with up to 7 vertices. It also has the run property on a
// circle, the tribes, the majority, and samples of G(n, p) with a fixed seed for sec:shth-opening.
package threshold

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
	"sort"
)

// A point x of {0,1}^n is a number from 0 to 2^n - 1: bit j of the number is the coordinate x_{j+1}. A set A is
// given by its indicator, a function that says if a point is in A.

// Counts returns c with c[k] the number of points of A with exactly k coordinates equal to 1.
func Counts(n int, in func(x uint64) bool) []int64 {
	c := make([]int64, n+1)
	for x := uint64(0); x < 1<<n; x++ {
		if in(x) {
			c[bits.OnesCount64(x)]++
		}
	}
	return c
}

// Poly is a polynomial with integer coefficients: element k is the coefficient of p^k.
type Poly []*big.Int

// Binom returns the binomial coefficient C(n, k) as a big integer.
func Binom(n, k int) *big.Int { return new(big.Int).Binomial(int64(n), int64(k)) }

// FromCounts returns mu_p(A) = sum_k c[k] p^k (1 - p)^(n - k) as a polynomial in p.
func FromCounts(n int, c []*big.Int) Poly {
	a := make(Poly, n+1)
	for i := range a {
		a[i] = new(big.Int)
	}
	for k := 0; k <= n; k++ {
		if c[k].Sign() == 0 {
			continue
		}
		for j := 0; j <= n-k; j++ { // (1 - p)^(n-k) = sum_j C(n-k, j) (-p)^j
			t := new(big.Int).Mul(c[k], Binom(n-k, j))
			if j%2 == 1 {
				t.Neg(t)
			}
			a[k+j].Add(a[k+j], t)
		}
	}
	return a
}

// Big turns counts of type int64 into big integers.
func Big(c []int64) []*big.Int {
	b := make([]*big.Int, len(c))
	for i, v := range c {
		b[i] = big.NewInt(v)
	}
	return b
}

// Deriv returns the derivative of a.
func (a Poly) Deriv() Poly {
	if len(a) <= 1 {
		return Poly{new(big.Int)}
	}
	d := make(Poly, len(a)-1)
	for k := 1; k < len(a); k++ {
		d[k-1] = new(big.Int).Mul(a[k], big.NewInt(int64(k)))
	}
	return d
}

// EvalRat returns a(p) exactly.
func (a Poly) EvalRat(p *big.Rat) *big.Rat {
	s := new(big.Rat)
	for k := len(a) - 1; k >= 0; k-- {
		s.Mul(s, p)
		s.Add(s, new(big.Rat).SetInt(a[k]))
	}
	return s
}

// Values keeps the counts of a set, for values of mu_p(A) in floating point. The polynomial of FromCounts has large
// coefficients of both signs, which cancel in floating point; the counts do not.
type Values struct {
	N int
	C []*big.Int
}

// Mu returns mu_p(A) = sum_k c[k] p^k (1 - p)^(n - k) in floating point, with logarithms against overflow.
func (v Values) Mu(p float64) float64 {
	if p <= 0 {
		return bigf(v.C[0])
	}
	if p >= 1 {
		return bigf(v.C[v.N])
	}
	s := 0.0
	for k, c := range v.C {
		if c.Sign() == 0 {
			continue
		}
		s += math.Exp(logBig(c) + float64(k)*math.Log(p) + float64(v.N-k)*math.Log1p(-p))
	}
	return s
}

// Dmu returns the derivative of mu_p(A) in p in floating point.
func (v Values) Dmu(p float64) float64 {
	s := 0.0
	for k, c := range v.C {
		if c.Sign() == 0 {
			continue
		}
		l := logBig(c)
		if k > 0 {
			s += float64(k) * math.Exp(l+float64(k-1)*math.Log(p)+float64(v.N-k)*math.Log1p(-p))
		}
		if k < v.N {
			s -= float64(v.N-k) * math.Exp(l+float64(k)*math.Log(p)+float64(v.N-k-1)*math.Log1p(-p))
		}
	}
	return s
}

func bigf(c *big.Int) float64 { f, _ := new(big.Float).SetInt(c).Float64(); return f }

func logBig(c *big.Int) float64 {
	e := c.BitLen()
	if e <= 60 {
		return math.Log(bigf(c))
	}
	t := new(big.Int).Rsh(c, uint(e-60))
	return math.Log(bigf(t)) + float64(e-60)*math.Ln2
}

// Root returns the p in [0, 1] with mu(p) = t for an increasing function mu, by bisection.
func Root(mu func(float64) float64, t float64) float64 {
	lo, hi := 0.0, 1.0
	for range 200 {
		m := (lo + hi) / 2
		if mu(m) < t {
			lo = m
		} else {
			hi = m
		}
	}
	return (lo + hi) / 2
}

// Window returns p_eps and p_{1-eps}, the points where an increasing mu takes the values eps and 1 - eps.
func Window(mu func(float64) float64, eps float64) (float64, float64) {
	return Root(mu, eps), Root(mu, 1-eps)
}

// PivotalSum returns sum_i E[1_A(x^{i->1}) - 1_A(x^{i->0})] for x with the law mu_p, exactly. For an up-set each
// term is the probability that i is a pivotal coordinate.
func PivotalSum(n int, in func(uint64) bool, p *big.Rat) *big.Rat {
	s := new(big.Rat)
	q := new(big.Rat).Sub(big.NewRat(1, 1), p)
	for i := 0; i < n; i++ {
		b := uint64(1) << i
		for x := uint64(0); x < 1<<n; x++ {
			if x&b != 0 {
				continue
			}
			d := 0
			if in(x | b) {
				d++
			}
			if in(x) {
				d--
			}
			if d == 0 {
				continue
			}
			w := weight(n-1, bits.OnesCount64(x), p, q) // the law of the other n - 1 coordinates
			if d < 0 {
				w.Neg(w)
			}
			s.Add(s, w)
		}
	}
	return s
}

func weight(n, k int, p, q *big.Rat) *big.Rat {
	w := big.NewRat(1, 1)
	for range k {
		w.Mul(w, p)
	}
	for range n - k {
		w.Mul(w, q)
	}
	return w
}

// IsUpSet says if A is an up-set: x in A and x <= y give y in A.
func IsUpSet(n int, in func(uint64) bool) bool {
	for x := uint64(0); x < 1<<n; x++ {
		if !in(x) {
			continue
		}
		for i := 0; i < n; i++ {
			if !in(x | 1<<i) {
				return false
			}
		}
	}
	return true
}

// UpClosure returns the indicator of the smallest up-set that contains the points gens.
func UpClosure(n int, gens []uint64) func(uint64) bool {
	m := make([]bool, 1<<n)
	for x := range m {
		for _, g := range gens {
			if uint64(x)&g == g {
				m[x] = true
				break
			}
		}
	}
	return func(x uint64) bool { return m[x] }
}

// Majority returns the counts of the majority of n bits, n odd: the points with more than n/2 ones.
func Majority(n int) []*big.Int {
	c := make([]*big.Int, n+1)
	for k := range c {
		c[k] = new(big.Int)
		if 2*k > n {
			c[k] = Binom(n, k)
		}
	}
	return c
}

// MajorityDerivative returns n C(n-1, m) (p(1-p))^m with m = (n-1)/2, the derivative of mu_p of the majority.
func MajorityDerivative(n int, p *big.Rat) *big.Rat {
	m := (n - 1) / 2
	pq := new(big.Rat).Mul(p, new(big.Rat).Sub(big.NewRat(1, 1), p))
	r := new(big.Rat).SetInt(new(big.Int).Mul(big.NewInt(int64(n)), Binom(n-1, m)))
	for range m {
		r.Mul(r, pq)
	}
	return r
}

// Tribes returns the indicator of Tribes_{w,s} on n = ws bits: some block of w coordinates has only ones.
func Tribes(w, s int) func(uint64) bool {
	blk := uint64(1)<<w - 1
	return func(x uint64) bool {
		for c := 0; c < s; c++ {
			if x>>(c*w)&blk == blk {
				return true
			}
		}
		return false
	}
}

// TribesMu returns 1 - (1 - p^w)^s, and TribesDmu its derivative s w p^(w-1) (1 - p^w)^(s-1).
func TribesMu(w, s int, p float64) float64 {
	return -math.Expm1(float64(s) * math.Log1p(-math.Pow(p, float64(w))))
}

func TribesDmu(w, s int, p float64) float64 {
	pw := math.Pow(p, float64(w))
	return float64(s*w) * math.Pow(p, float64(w-1)) * math.Pow(1-pw, float64(s-1))
}

// Run returns the indicator of "x has r consecutive ones on the circle of n bits".
func Run(n, r int) func(uint64) bool {
	full := uint64(1)<<n - 1
	return func(x uint64) bool {
		y := x | x<<n
		m := y
		for j := 1; j < r; j++ {
			m &= y >> j
		}
		return m&full != 0
	}
}

// RunMu returns the probability of a run of r ones on a circle of n >= r + 1 bits under mu_p. A string with a zero
// starts with a ones and ends with b ones, a + b <= r - 1, then has a zero at each end of a middle part of length
// n - a - b - 2, and the middle part is a line with no run of r ones.
func RunMu(n, r int, p float64) float64 {
	q := 1 - p
	// line[m] = probability that a line of m bits has no run of r ones.
	line := make([]float64, n+1)
	// f[j] = probability of no run so far and a current run of length j.
	f := make([]float64, r)
	f[0] = 1
	line[0] = 1
	for m := 1; m <= n; m++ {
		g := make([]float64, r)
		for j, v := range f {
			g[0] += v * q
			if j+1 < r {
				g[j+1] += v * p
			}
		}
		f = g
		s := 0.0
		for _, v := range f {
			s += v
		}
		line[m] = s
	}
	none := 0.0
	for a := 0; a < r; a++ {
		for b := 0; a+b < r; b++ {
			if a+b+2 > n {
				continue
			}
			none += math.Pow(p, float64(a+b)) * q * q * line[n-a-b-2]
		}
	}
	if n-1 < r { // a single zero: a + b = n - 1
		none += float64(n) * math.Pow(p, float64(n-1)) * q
	}
	return 1 - none
}

// Edges returns the pairs {a, b} with a < b < v, in the order of the bits of a graph.
func Edges(v int) [][2]int {
	var e [][2]int
	for a := 0; a < v; a++ {
		for b := a + 1; b < v; b++ {
			e = append(e, [2]int{a, b})
		}
	}
	return e
}

// Adjacency returns the rows of the adjacency matrix of the graph x on v vertices, as bit masks.
func Adjacency(v int, x uint64) []uint32 {
	adj := make([]uint32, v)
	for j, e := range Edges(v) {
		if x>>j&1 == 1 {
			adj[e[0]] |= 1 << e[1]
			adj[e[1]] |= 1 << e[0]
		}
	}
	return adj
}

// GraphCounts returns the counts of a graph property on v vertices, over all 2^(v(v-1)/2) graphs.
func GraphCounts(v int, prop func(adj []uint32) bool) []int64 {
	n := v * (v - 1) / 2
	return Counts(n, func(x uint64) bool { return prop(Adjacency(v, x)) })
}

// Triangle says if the graph has three pairwise adjacent vertices.
func Triangle(adj []uint32) bool {
	for a := range adj {
		for b := a + 1; b < len(adj); b++ {
			if adj[a]>>b&1 == 1 && adj[a]&adj[b] != 0 {
				return true
			}
		}
	}
	return false
}

// Connected says if the graph is connected.
func Connected(adj []uint32) bool {
	seen, front := uint32(1), uint32(1)
	for front != 0 {
		var next uint32
		for u := range adj {
			if front>>u&1 == 1 {
				next |= adj[u]
			}
		}
		front = next &^ seen
		seen |= next
	}
	return seen == 1<<len(adj)-1
}

// Hamiltonian says if the graph has a cycle through all vertices, by the method of Held and Karp: reach[S] is the
// set of the last vertices of the paths that start at 0 and visit exactly the vertices of S.
func Hamiltonian(adj []uint32) bool {
	v := len(adj)
	if v < 3 {
		return false
	}
	reach := make([]uint32, 1<<v)
	reach[1] = 1
	for s := 1; s < 1<<v; s += 2 {
		for u := 0; u < v; u++ {
			if reach[s]>>u&1 == 0 {
				continue
			}
			nb := adj[u] &^ uint32(s)
			for nb != 0 {
				w := bits.TrailingZeros32(nb)
				nb &= nb - 1
				reach[s|1<<w] |= 1 << w
			}
		}
	}
	return reach[1<<v-1]&adj[0] != 0
}

// PerfectMatching says if the graph has a set of disjoint edges that covers all vertices.
func PerfectMatching(adj []uint32) bool {
	var rec func(m uint32) bool
	rec = func(m uint32) bool {
		if m == 0 {
			return true
		}
		u := bits.TrailingZeros32(m)
		rest := m &^ (1 << u)
		nb := adj[u] & rest
		for nb != 0 {
			w := bits.TrailingZeros32(nb)
			nb &= nb - 1
			if rec(rest &^ (1 << w)) {
				return true
			}
		}
		return false
	}
	return rec(1<<len(adj) - 1)
}

// HittingTimes returns, for each of k samples, the least p at which G(n, p) has the property, in the coupling where
// each pair has a uniform label U and G(n, p) has the pairs with U <= p. The property is "connected" (conn = true)
// or "has a triangle". Only labels below cut are drawn; a sample that needs more is drawn again with twice the cut.
func HittingTimes(n, k int, conn bool, cut float64, seed uint64) []float64 {
	r := rand.New(rand.NewPCG(seed, 8))
	out := make([]float64, 0, k)
	for len(out) < k {
		c := cut
		for {
			t, ok := hit(n, conn, c, r)
			if ok {
				out = append(out, t)
				break
			}
			c = math.Min(1, 2*c)
		}
	}
	return out
}

type edge struct {
	u    float64
	a, b int
}

func hit(n int, conn bool, cut float64, r *rand.Rand) (float64, bool) {
	var es []edge
	for a := 0; a < n; a++ {
		for b := a + 1; b < n; b++ {
			if u := r.Float64(); u <= cut {
				es = append(es, edge{u, a, b})
			}
		}
	}
	sort.Slice(es, func(i, j int) bool { return es[i].u < es[j].u })
	if conn {
		parent := make([]int, n)
		for i := range parent {
			parent[i] = i
		}
		var find func(int) int
		find = func(i int) int {
			for parent[i] != i {
				parent[i] = parent[parent[i]]
				i = parent[i]
			}
			return i
		}
		parts := n
		for _, e := range es {
			if x, y := find(e.a), find(e.b); x != y {
				parent[x] = y
				parts--
				if parts == 1 {
					return e.u, true
				}
			}
		}
		return 0, n == 1
	}
	nb := make([]map[int]bool, n)
	for i := range nb {
		nb[i] = map[int]bool{}
	}
	for _, e := range es {
		small, big := nb[e.a], nb[e.b]
		if len(small) > len(big) {
			small, big = big, small
		}
		for w := range small {
			if big[w] {
				return e.u, true
			}
		}
		nb[e.a][e.b] = true
		nb[e.b][e.a] = true
	}
	return 0, false
}

// KKLRatio returns p(1-p) I ln(1/lambda) / (ln(n) mu (1 - mu)) for an up-set with mu_p = mu and derivative d, where
// lambda = min(p, 1 - p). Part 2 of thm:shth-kkl says that it is at least 1/40 when the up-set is transitive.
func KKLRatio(n int, p, mu, d float64) float64 {
	lam := math.Min(p, 1-p)
	return p * (1 - p) * d * math.Log(1/lam) / (math.Log(float64(n)) * mu * (1 - mu))
}

// FKBound returns 320 ln(1/eps) lambda_c ln(1/lambda_c) / ln n, the bound of thm:shth-friedgut-kalai on the window.
func FKBound(n int, pc, eps float64) float64 {
	lc := math.Min(pc, 1-pc)
	return 320 * math.Log(1/eps) * lc * math.Log(1/lc) / math.Log(float64(n))
}

// Phi returns the two values phi(1) and phi(0) of the basis function (x - p)/sigma of one bit with bias p.
func Phi(p float64) (one, zero float64) {
	s := math.Sqrt(p * (1 - p))
	return (1 - p) / s, -p / s
}

// Coeffs returns the coefficients hat f(S) = E[f phi_S] of a real function on {0,1}^n under mu_p, with S coded as a
// number. It applies the change of basis of one coordinate at a time.
func Coeffs(n int, f []float64, p float64) []float64 {
	one, zero := Phi(p)
	c := append([]float64(nil), f...)
	for i := 0; i < n; i++ {
		b := 1 << i
		for x := range c {
			if x&b != 0 {
				continue
			}
			f0, f1 := c[x], c[x|b]
			c[x] = (1-p)*f0 + p*f1            // mean over x_i: the coefficient of 1
			c[x|b] = (1-p)*zero*f0 + p*one*f1 // mean of f phi(x_i): the coefficient of phi_i
		}
	}
	return c
}
