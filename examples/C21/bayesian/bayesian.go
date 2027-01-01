// Package bayesian has the programs of Chapter 6 of C21: the ex ante form of a finite Bayesian game, solved with
// the support enumeration of Chapter 4; the revenues of the second-price and first-price auctions in exact
// rational arithmetic, with a simulation; the iterated elimination of the investment game with normal noise; and
// the dialogue of Geanakoplos and Polemarchakis on finite partitions.
package bayesian

import (
	"math"
	"math/big"
	"math/rand"
	"strconv"

	"github.com/tamnd/math3-handbook/examples/C21/lemke"
)

// R returns the rational number p/q.
func R(p, q int64) *big.Rat { return big.NewRat(p, q) }

// ---------------------------------------------------------------------------------------------- the ex ante form

// ExAnte returns the ex ante form of a two-player Bayesian game in which player 1 has one type and player 2 has
// the types 0, ..., len(pr)-1 with the probabilities pr. In the type t the payoffs are u1[t] and u2[t], with the
// actions of player 1 as rows and those of player 2 as columns. A pure strategy of player 2 is a map s from types
// to columns; it has the index s(0) n^(T-1) + s(1) n^(T-2) + ... + s(T-1), so that the first type gives the
// first letter.
func ExAnte(pr []*big.Rat, u1, u2 [][][]*big.Rat) lemke.Game {
	T, m, n := len(pr), len(u1[0]), len(u1[0][0])
	maps := 1
	for t := 0; t < T; t++ {
		maps *= n
	}
	A := make([][]*big.Rat, m)
	B := make([][]*big.Rat, m)
	for i := 0; i < m; i++ {
		A[i] = make([]*big.Rat, maps)
		B[i] = make([]*big.Rat, maps)
		for s := 0; s < maps; s++ {
			a, b := new(big.Rat), new(big.Rat)
			for t, c := range columns(s, T, n) {
				a.Add(a, new(big.Rat).Mul(pr[t], u1[t][i][c]))
				b.Add(b, new(big.Rat).Mul(pr[t], u2[t][i][c]))
			}
			A[i][s], B[i][s] = a, b
		}
	}
	return lemke.Game{A: A, B: B}
}

// columns returns the map with the index s: the column of each of the T types.
func columns(s, T, n int) []int {
	out := make([]int, T)
	for t := T - 1; t >= 0; t-- {
		out[t] = s % n
		s /= n
	}
	return out
}

// Behavior turns a mixed strategy y of the ex ante form into a behavior strategy: out[t][c] is the probability
// that the type t plays the column c, the sum of y(s) over the maps s with s(t) = c.
func Behavior(y []*big.Rat, T, n int) [][]*big.Rat {
	out := make([][]*big.Rat, T)
	for t := range out {
		out[t] = make([]*big.Rat, n)
		for c := range out[t] {
			out[t][c] = new(big.Rat)
		}
	}
	for s, w := range y {
		for t, c := range columns(s, T, n) {
			out[t][c].Add(out[t][c], w)
		}
	}
	return out
}

// ---------------------------------------------------------------------------------------------- auctions

// Poly is a polynomial with rational coefficients: p[k] is the coefficient of v^k.
type Poly []*big.Rat

// P builds a polynomial from the pairs (numerator, denominator) of its coefficients, from the constant term up.
func P(c ...int64) Poly {
	out := make(Poly, 0, len(c)/2)
	for k := 0; k+1 < len(c); k += 2 {
		out = append(out, big.NewRat(c[k], c[k+1]))
	}
	return out
}

func (p Poly) coef(k int) *big.Rat {
	if k < len(p) {
		return p[k]
	}
	return new(big.Rat)
}

// Add returns p + q.
func (p Poly) Add(q Poly) Poly {
	n := max(len(p), len(q))
	out := make(Poly, n)
	for k := range out {
		out[k] = new(big.Rat).Add(p.coef(k), q.coef(k))
	}
	return out
}

// Scale returns c p.
func (p Poly) Scale(c *big.Rat) Poly {
	out := make(Poly, len(p))
	for k := range p {
		out[k] = new(big.Rat).Mul(c, p[k])
	}
	return out
}

// Mul returns p q.
func (p Poly) Mul(q Poly) Poly {
	if len(p) == 0 || len(q) == 0 {
		return Poly{}
	}
	out := make(Poly, len(p)+len(q)-1)
	for k := range out {
		out[k] = new(big.Rat)
	}
	for i := range p {
		for j := range q {
			out[i+j].Add(out[i+j], new(big.Rat).Mul(p[i], q[j]))
		}
	}
	return out
}

// Pow returns p^k.
func (p Poly) Pow(k int) Poly {
	out := P(1, 1)
	for ; k > 0; k-- {
		out = out.Mul(p)
	}
	return out
}

// Deriv returns p'.
func (p Poly) Deriv() Poly {
	if len(p) <= 1 {
		return Poly{}
	}
	out := make(Poly, len(p)-1)
	for k := 1; k < len(p); k++ {
		out[k-1] = new(big.Rat).Mul(big.NewRat(int64(k), 1), p[k])
	}
	return out
}

// Integral returns the antiderivative of p that vanishes at 0.
func (p Poly) Integral() Poly {
	out := make(Poly, len(p)+1)
	out[0] = new(big.Rat)
	for k := range p {
		out[k+1] = new(big.Rat).Mul(big.NewRat(1, int64(k+1)), p[k])
	}
	return out
}

// At returns p(v).
func (p Poly) At(v *big.Rat) *big.Rat {
	out := new(big.Rat)
	for k := len(p) - 1; k >= 0; k-- {
		out.Mul(out, v)
		out.Add(out, p[k])
	}
	return out
}

// Equal reports whether p and q are the same polynomial.
func (p Poly) Equal(q Poly) bool {
	for k := 0; k < max(len(p), len(q)); k++ {
		if p.coef(k).Cmp(q.coef(k)) != 0 {
			return false
		}
	}
	return true
}

var (
	one = P(1, 1)
	v   = P(0, 1, 1, 1)
)

// Pay returns the expected payment m(v) = v G(v) - (integral of G over [0, v]) of a bidder with the value v in the
// symmetric equilibrium of either auction, for n bidders whose values have the distribution function F. It is
// also beta(v) G(v) for the first-price bid beta of thm:bayg-first-price.
func Pay(F Poly, n int) Poly {
	G := F.Pow(n - 1)
	return v.Mul(G).Add(G.Integral().Scale(R(-1, 1)))
}

// FirstPriceRevenue returns E[beta(V_(1))], the expected highest bid of the first-price auction: the integral of
// beta n G f, that is of n m(v) f(v), over [0, 1].
func FirstPriceRevenue(F Poly, n int) *big.Rat {
	integrand := Pay(F, n).Mul(F.Deriv()).Scale(R(int64(n), 1))
	return integrand.Integral().At(R(1, 1))
}

// SecondPriceRevenue returns E[V_(2)], the expected second-highest value: the integral over [0, 1] of
// P(V_(2) > t) = 1 - F^n - n F^(n-1) (1 - F).
func SecondPriceRevenue(F Poly, n int) *big.Rat {
	Fn1 := F.Pow(n - 1)
	low := F.Pow(n).Add(Fn1.Mul(one.Add(F.Scale(R(-1, 1)))).Scale(R(int64(n), 1)))
	return one.Add(low.Scale(R(-1, 1))).Integral().At(R(1, 1))
}

// Simulate draws `count` auctions with n bidders and uniform values, and returns the mean and the standard error of
// the revenue of the second-price auction (the second-highest value) and of the first-price auction in its
// equilibrium (the bid (n-1)/n times the highest value).
func Simulate(rng *rand.Rand, n, count int) (second, seSecond, first, seFirst float64) {
	var s1, s2, f1, f2 float64
	for k := 0; k < count; k++ {
		hi, lo := -1.0, -1.0
		for i := 0; i < n; i++ {
			x := rng.Float64()
			if x > hi {
				hi, lo = x, hi
			} else if x > lo {
				lo = x
			}
		}
		b := float64(n-1) / float64(n) * hi
		s1, s2, f1, f2 = s1+lo, s2+lo*lo, f1+b, f2+b*b
	}
	c := float64(count)
	mean := func(a, b float64) (float64, float64) {
		m := a / c
		return m, math.Sqrt((b/c - m*m) / (c - 1))
	}
	second, seSecond = mean(s1, s2)
	first, seFirst = mean(f1, f2)
	return
}

// ---------------------------------------------------------------------------------------------- global games

// Phi is the standard normal distribution function.
func Phi(z float64) float64 { return 0.5 * math.Erfc(-z/math.Sqrt2) }

// Gain returns h(x, k) = x - Phi((k - x) / (sigma sqrt 2)), the gain of investing at the signal x against the
// threshold k.
func Gain(x, k, sigma float64) float64 { return x - Phi((k-x)/(sigma*math.Sqrt2)) }

// Best returns b(k), the zero of Gain(., k) in (0, 1), by bisection to 1e-13.
func Best(k, sigma float64) float64 {
	lo, hi := 0.0, 1.0
	for hi-lo > 1e-13 {
		mid := (lo + hi) / 2
		if Gain(mid, k, sigma) < 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// Orbit returns k, b(k), b(b(k)), ..., up to the first term within tol of 1/2.
func Orbit(k, sigma, tol float64) []float64 {
	out := []float64{k}
	for math.Abs(out[len(out)-1]-0.5) >= tol {
		out = append(out, Best(out[len(out)-1], sigma))
	}
	return out
}

// Slope returns b'(1/2) = a / (1 + a) with a = 1 / (2 sigma sqrt pi).
func Slope(sigma float64) float64 {
	a := 1 / (2 * sigma * math.Sqrt(math.Pi))
	return a / (1 + a)
}

// Estimate returns ln(2 tol) / ln b'(1/2), the number of steps that the factor b'(1/2) per step needs to shrink
// the distance 1/2 to tol.
func Estimate(sigma, tol float64) float64 { return math.Log(2*tol) / math.Log(Slope(sigma)) }

// ---------------------------------------------------------------------------------------------- dialogues

// Model is a finite model with a common prior: the states 0, ..., len(Weight)-1 have probabilities proportional to
// the positive weights, and Cell[i][w] is the cell of the state w in the partition of player i.
type Model struct {
	Weight []int64
	Cell   [2][]int
}

// Posterior returns P(E | the cell of player i that holds the state w).
func (m Model) Posterior(i int, E []bool, w int) *big.Rat {
	var in, all int64
	for u, c := range m.Cell[i] {
		if c == m.Cell[i][w] {
			all += m.Weight[u]
			if E[u] {
				in += m.Weight[u]
			}
		}
	}
	return big.NewRat(in, all)
}

// refine splits each cell of player `to` by the posterior of player `from`, the information of an announcement,
// and reports whether a cell split.
func (m *Model) refine(from, to int, E []bool) bool {
	ids := map[string]int{}
	cells := map[int]bool{}
	next := make([]int, len(m.Weight))
	for w := range next {
		key := strconv.Itoa(m.Cell[to][w]) + "|" + m.Posterior(from, E, w).RatString()
		if _, ok := ids[key]; !ok {
			ids[key] = len(ids)
		}
		next[w] = ids[key]
		cells[m.Cell[to][w]] = true
	}
	m.Cell[to] = next
	return len(ids) > len(cells)
}

// Dialogue lets the players announce their posteriors of E at the true state w in turn, player 1 first. Each
// announcement tells the listener the level set of the posterior of the speaker, so the listener splits her cells
// by it. The dialogue stops after two announcements in a row that split no cell. It returns the announcements.
func Dialogue(m Model, E []bool, w int) []*big.Rat {
	m.Cell = [2][]int{append([]int{}, m.Cell[0]...), append([]int{}, m.Cell[1]...)}
	var said []*big.Rat
	quiet := 0
	for speaker := 0; quiet < 2; speaker = 1 - speaker {
		said = append(said, m.Posterior(speaker, E, w))
		if m.refine(speaker, 1-speaker, E) {
			quiet = 0
		} else {
			quiet++
		}
	}
	return said
}
