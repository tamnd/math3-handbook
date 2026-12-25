package auxiliary

import (
	"math"
	"math/big"
)

// powers returns the coordinates of lead^(k+1) alpha^s for s = 0, ..., k+1
// in the basis 1, alpha, ..., alpha^(n-1), where f = f[0] + ... + f[n] x^n is
// the minimal polynomial of alpha and lead = f[n].
func powers(f []int64, k int) [][]int64 {
	n, lead := len(f)-1, f[len(f)-1]
	cur := make([]int64, n) // coordinates of lead^s alpha^s
	cur[0] = 1
	pw := make([][]int64, k+2)
	for s := 0; s <= k+1; s++ {
		pw[s] = make([]int64, n)
		for i := range cur {
			pw[s][i] = cur[i] * ipow(lead, k+1-s)
		}
		top, next := cur[n-1], make([]int64, n)
		for i := range next {
			if i > 0 {
				next[i] = lead * cur[i-1]
			}
			next[i] -= top * f[i]
		}
		cur = next
	}
	return pw
}

func ipow(a int64, e int) int64 {
	r := int64(1)
	for ; e > 0; e-- {
		r *= a
	}
	return r
}

func binom(i, j int) int64 {
	r := int64(1)
	for t := 1; t <= j; t++ {
		r = r * int64(i-j+t) / int64(t)
	}
	return r
}

// region system

// System returns the equations for the coefficients g_0..g_k, h_0..h_k
// of P0, P1. Row (j, e) is lead^(k+1) times coordinate e of order j.
func System(f []int64, m, k int) [][]int64 {
	n := len(f) - 1
	pw := powers(f, k)
	var rows [][]int64
	for j := 0; j < m; j++ {
		for e := 0; e < n; e++ {
			row := make([]int64, 2*(k+1))
			for i := j; i <= k; i++ {
				row[i] = binom(i, j) * pw[i-j][e]
				row[k+1+i] = -binom(i, j) * pw[i-j+1][e]
			}
			rows = append(rows, row)
		}
	}
	return rows
}

// endregion

// Thue returns the polynomials P0 and P1 of the shortest vector of the
// basis that Kernel finds for System(f, m, k).
func Thue(f []int64, m, k int) (p0, p1 []int64) {
	v := Kernel(System(f, m, k))[0]
	return v[:k+1], v[k+1:]
}

// Height returns the largest absolute value of a coefficient.
func Height(p ...[]int64) int64 {
	var h int64
	for _, q := range p {
		for _, c := range q {
			h = max(h, abs(c))
		}
	}
	return h
}

// Poly is a polynomial with rational coefficients, constant term first.
type Poly []*big.Rat

// FromInts converts integer coefficients.
func FromInts(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, x := range c {
		p[i] = big.NewRat(x, 1)
	}
	return p.trim()
}

func (p Poly) trim() Poly {
	for len(p) > 0 && p[len(p)-1].Sign() == 0 {
		p = p[:len(p)-1]
	}
	return p
}

// Mul returns p q.
func (p Poly) Mul(q Poly) Poly {
	if len(p) == 0 || len(q) == 0 {
		return nil
	}
	r := make(Poly, len(p)+len(q)-1)
	for i := range r {
		r[i] = new(big.Rat)
	}
	for i, a := range p {
		for j, b := range q {
			r[i+j].Add(r[i+j], new(big.Rat).Mul(a, b))
		}
	}
	return r.trim()
}

// Sub returns p - q.
func (p Poly) Sub(q Poly) Poly {
	r := make(Poly, max(len(p), len(q)))
	for i := range r {
		r[i] = new(big.Rat)
		if i < len(p) {
			r[i].Add(r[i], p[i])
		}
		if i < len(q) {
			r[i].Sub(r[i], q[i])
		}
	}
	return r.trim()
}

// Deriv returns the derivative.
func (p Poly) Deriv() Poly {
	if len(p) == 0 {
		return nil
	}
	r := make(Poly, len(p)-1)
	for i := range r {
		r[i] = new(big.Rat).Mul(p[i+1], big.NewRat(int64(i+1), 1))
	}
	return r.trim()
}

// divMod divides p by q (q not zero).
func (p Poly) divMod(q Poly) (Poly, Poly) {
	r := append(Poly(nil), p...)
	for i := range r {
		r[i] = new(big.Rat).Set(r[i])
	}
	if len(r) < len(q) {
		return nil, r
	}
	quo := make(Poly, len(r)-len(q)+1)
	for i := len(quo) - 1; i >= 0; i-- {
		c := new(big.Rat).Quo(r[i+len(q)-1], q[len(q)-1])
		quo[i] = c
		for j := range q {
			r[i+j].Sub(r[i+j], new(big.Rat).Mul(c, q[j]))
		}
	}
	return quo.trim(), r.trim()
}

// Multiplicity returns the largest e with q^e dividing p (p not zero).
func (p Poly) Multiplicity(q Poly) int {
	e := 0
	for {
		quo, rem := p.divMod(q)
		if len(rem) != 0 {
			return e
		}
		p, e = quo, e+1
	}
}

// Wronskian returns W = P0 P1' - P0' P1.
func Wronskian(p0, p1 Poly) Poly {
	return p0.Mul(p1.Deriv()).Sub(p0.Deriv().Mul(p1))
}

// Exponent returns the tau with |alpha - p/q| = q^(-tau).
func Exponent(alpha float64, p, q int64) float64 {
	return -math.Log(math.Abs(alpha-float64(p)/float64(q))) / math.Log(float64(q))
}

// Exponents returns the exponents of Liouville, Thue, Siegel, Dyson and Roth
// for the degree n, and the s of Siegel's minimum (the least one if two agree).
func Exponents(n int) (ex [5]float64, s int) {
	ex[0], ex[1], ex[3], ex[4] = float64(n), float64(n)/2+1, math.Sqrt(2*float64(n)), 2
	ex[2] = math.Inf(1)
	for t := 0; t < n; t++ {
		if v := float64(n)/float64(t+1) + float64(t); v < ex[2]-1e-12 {
			ex[2], s = v, t
		}
	}
	return ex, s
}

// LiouvilleConstant returns c(alpha) = 1/(n^2 H (1+|alpha|)^(n-1)).
func LiouvilleConstant(n int, h, alpha float64) float64 {
	return 1 / (float64(n*n) * h * math.Pow(1+math.Abs(alpha), float64(n-1)))
}

// Constants holds the numbers of the proof of Thue's theorem, as logarithms.
type Constants struct {
	Tau, Delta, LogC, LogBigC, LogQ0 float64
	M0                               int
}

// ThueConstants computes the constants for the degree n, the height h of
// the minimal polynomial, |alpha| and eps <= 1.
func ThueConstants(n int, h, alpha, eps float64) Constants {
	var c Constants
	c.Tau = float64(n)/2 + 1 + eps
	c.Delta = eps / (2 * float64(n))
	c.LogC = float64(n) / c.Delta * math.Log(8*h)
	c.LogBigC = c.LogC + 2*float64(n)*math.Log(2+math.Abs(alpha))
	c.LogQ0 = 4 / eps * (3*(c.Tau-1)*c.LogC + math.Log(2) + c.LogBigC)
	c.M0 = int(math.Floor(2*c.Tau/eps)) + 1
	return c
}

// WorstExponent returns the largest exponent E of the proof for q_1 = Q_0
// and the given m, over all j that the bound of the order allows.
func (c Constants) WorstExponent(n, m int) float64 {
	k := math.Floor(float64(n) / 2 * (1 + c.Delta) * float64(m))
	theta := 3 * c.LogC / c.LogQ0
	gamma := (math.Log(2) + c.LogBigC) / c.LogQ0
	j := math.Floor(1 + theta*float64(m))
	fm := float64(m)
	return k - j + fm + 1 + gamma*fm - c.Tau*(fm-j)
}

// CountParts returns the three parts of the count of the solutions for an
// exponent tau: the solutions with q below q_s (by search), a bound for those
// from q_s to Q_0 by the gap principle, and a bound for those above Q_0.
// Here q_s is the least q with log2 q > 1/(tau-2).
func (c Constants) CountParts(alpha float64) (small, middle, large int) {
	lead := 1 / (c.Tau - 2)
	qs := int64(1)
	for math.Log2(float64(qs)) <= lead {
		qs++
	}
	for q := int64(1); q < qs; q++ {
		for p := int64(math.Floor(alpha*float64(q))) - 2; p <= int64(math.Ceil(alpha*float64(q)))+2; p++ {
			if gcd(p, q) == 1 && math.Abs(alpha-float64(p)/float64(q)) < math.Pow(float64(q), -c.Tau) {
				small++
			}
		}
	}
	u, top := math.Log2(float64(qs))-lead, c.LogQ0/math.Log(2)-lead
	for ; u < top; u *= c.Tau - 1 {
		middle++
	}
	large = 1 + int(math.Floor(math.Log(float64(c.M0))/math.Log(1.5)))
	return
}

// SliceVolume returns V_m(t), the volume of the points of [0, 1]^m with
// x_1 + ... + x_m <= t.
func SliceVolume(m int, t float64) float64 {
	var s float64
	for i := 0; i <= m; i++ {
		if t > float64(i) {
			term := math.Pow(t-float64(i), float64(m))
			for r := 1; r <= m; r++ {
				term /= float64(r)
			}
			term *= float64(binom(m, i))
			if i%2 == 1 {
				term = -term
			}
			s += term
		}
	}
	return s
}

// ManyVariables returns the exponent m/t of the count with m variables,
// where t solves n V_m(t) = 1.
func ManyVariables(n, m int) float64 {
	lo, hi := 0.0, float64(m)/2
	for range 200 {
		mid := (lo + hi) / 2
		if float64(n)*SliceVolume(m, mid) < 1 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return float64(m) / lo
}
