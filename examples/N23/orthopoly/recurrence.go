// Package orthopoly computes with orthogonal polynomials through the numbers
// a_n and b_n of their recurrence. See N23, Chapter 8.
package orthopoly

import (
	"errors"
	"math"
	"math/big"
)

// A Recurrence holds the numbers of x p_n = a_{n+1} p_{n+1} + b_n p_n + a_n p_{n-1}
// and the total mass of the measure. A[k] is a_{k+1} and B[k] is b_k.
type Recurrence struct {
	A, B []float64
	Mass float64
}

// Jacobi returns the first n numbers b_k and a_{k+1} for the weight
// (1-x)^alpha (1+x)^beta on (-1, 1).
func Jacobi(n int, alpha, beta float64) Recurrence {
	s := alpha + beta
	r := Recurrence{A: make([]float64, n), B: make([]float64, n)}
	la, _ := math.Lgamma(alpha + 1)
	lb, _ := math.Lgamma(beta + 1)
	ls, _ := math.Lgamma(s + 2)
	r.Mass = math.Exp((s+1)*math.Ln2 + la + lb - ls)
	for k := range n {
		m := float64(k + 1) // the index of a
		t := 2*m + s
		if k == 0 {
			r.B[0] = (beta - alpha) / (s + 2)
			r.A[0] = math.Sqrt(4 * (1 + alpha) * (1 + beta) / (t * t * (t + 1)))
			continue
		}
		r.B[k] = (beta*beta - alpha*alpha) / ((t - 2) * t)
		r.A[k] = math.Sqrt(4 * m * (m + alpha) * (m + beta) * (m + s) / (t * t * (t + 1) * (t - 1)))
	}
	return r
}

// Laguerre returns the numbers for the weight x^alpha e^{-x} on (0, inf).
func Laguerre(n int, alpha float64) Recurrence {
	r := Recurrence{A: make([]float64, n), B: make([]float64, n), Mass: math.Gamma(alpha + 1)}
	for k := range n {
		m := float64(k + 1)
		r.A[k] = math.Sqrt(m * (m + alpha))
		r.B[k] = 2*float64(k) + alpha + 1
	}
	return r
}

// Hermite returns the numbers for the weight e^{-x^2} on the real line.
func Hermite(n int) Recurrence {
	r := Recurrence{A: make([]float64, n), B: make([]float64, n), Mass: math.Sqrt(math.Pi)}
	for k := range n {
		r.A[k] = math.Sqrt(float64(k+1) / 2)
	}
	return r
}

// Values returns p_0(x), ..., p_n(x) for n at most len(r.A).
func (r Recurrence) Values(n int, x float64) []float64 {
	p := make([]float64, n+1)
	p[0] = 1 / math.Sqrt(r.Mass)
	for k := range n {
		p[k+1] = (x - r.B[k]) * p[k]
		if k > 0 {
			p[k+1] -= r.A[k-1] * p[k-1]
		}
		p[k+1] /= r.A[k]
	}
	return p
}

// Christoffel returns lambda_n(x).
func (r Recurrence) Christoffel(n int, x float64) float64 {
	sum := 0.0
	for _, v := range r.Values(n-1, x) {
		sum += v * v
	}
	return 1 / sum
}

// Gauss returns the nodes and the weights of the Gauss rule with n nodes. The
// nodes are not sorted.
//
// region gauss
func (r Recurrence) Gauss(n int) (x, w []float64, err error) {
	d := append([]float64(nil), r.B[:n]...)              // the diagonal
	e := append(append([]float64(nil), r.A[:n-1]...), 0) // beside the diagonal
	z := make([]float64, n)                              // first row of the eigenvectors
	z[0] = 1
	for l := range n {
		for step := 0; ; step++ {
			m := l // find a small number beside the diagonal
			for m < n-1 && math.Abs(e[m]) > 1e-16*(math.Abs(d[m])+math.Abs(d[m+1])) {
				m++
			}
			if m == l {
				break // d[l] is an eigenvalue
			}
			if step == 60 {
				return nil, nil, errors.New("orthopoly: no convergence")
			}
			g := (d[l+1] - d[l]) / (2 * e[l])
			g = d[m] - d[l] + e[l]/(g+math.Copysign(math.Hypot(g, 1), g))
			s, c, p := 1.0, 1.0, 0.0
			for i := m - 1; i >= l; i-- { // rotations of the rows i and i+1
				f, b := s*e[i], c*e[i]
				h := math.Hypot(f, g)
				e[i+1] = h
				if h == 0 {
					s, c = 0, 1
				} else {
					s, c = f/h, g/h
				}
				g = d[i+1] - p
				h = (d[i]-g)*s + 2*c*b
				p = s * h
				d[i+1] = g + p
				g = c*h - b
				z[i], z[i+1] = c*z[i]-s*z[i+1], s*z[i]+c*z[i+1]
			}
			d[l] -= p
			e[l], e[m] = g, 0
		}
	}
	for k := range z {
		z[k] *= r.Mass * z[k]
	}
	return d, z, nil
}

// endregion

// FromMoments returns b_0, ..., b_{n-1} and a_1^2, ..., a_{n-1}^2 as exact
// fractions from the moments s_0, ..., s_{2n-1}.
func FromMoments(s []*big.Rat) (b, a2 []*big.Rat) {
	n := len(s) / 2
	// inner returns the integral of x^shift f g.
	inner := func(f, g []*big.Rat, shift int) *big.Rat {
		sum, t := new(big.Rat), new(big.Rat)
		for i, u := range f {
			for j, v := range g {
				t.Mul(u, v)
				sum.Add(sum, t.Mul(t, s[i+j+shift]))
			}
		}
		return sum
	}
	var old []*big.Rat
	cur := []*big.Rat{big.NewRat(1, 1)} // monic, cur[i] is the coefficient of x^i
	oldNorm := new(big.Rat)
	for k := range n {
		norm := inner(cur, cur, 0)
		bk := inner(cur, cur, 1)
		bk.Quo(bk, norm)
		b = append(b, bk)
		if k > 0 {
			a2 = append(a2, new(big.Rat).Quo(norm, oldNorm))
		}
		next := make([]*big.Rat, len(cur)+1)
		for i := range next {
			next[i] = new(big.Rat)
			if i > 0 {
				next[i].Add(next[i], cur[i-1])
			}
			if i < len(cur) {
				next[i].Sub(next[i], new(big.Rat).Mul(bk, cur[i]))
			}
			if i < len(old) {
				next[i].Sub(next[i], new(big.Rat).Mul(a2[k-1], old[i]))
			}
		}
		old, cur, oldNorm = cur, next, norm
	}
	return b, a2
}

// Legendre returns P_n(x).
func Legendre(n int, x float64) float64 {
	old, cur := 0.0, 1.0
	for k := range n {
		old, cur = cur, (float64(2*k+1)*x*cur-float64(k)*old)/float64(k+1)
	}
	return cur
}

// LegendreAsymptotic returns the leading term of P_n(cos theta) for large n.
func LegendreAsymptotic(n int, theta float64) float64 {
	m := float64(n)
	return math.Sqrt(2/(math.Pi*m*math.Sin(theta))) * math.Cos((m+0.5)*theta-math.Pi/4)
}

// ShiftedLegendre returns the coefficients of P_n(2x-1), which are integers,
// from the constant term up.
func ShiftedLegendre(n int) []*big.Int {
	c := make([]*big.Int, n+1)
	for k := range c {
		c[k] = new(big.Int).Binomial(int64(n), int64(k))
		c[k].Mul(c[k], new(big.Int).Binomial(int64(n+k), int64(k)))
		if (n-k)%2 == 1 {
			c[k].Neg(c[k])
		}
	}
	return c
}

// RootsBetween counts the different real zeros in (lo, hi] of the polynomial
// with the coefficients c, from the constant term up, with a Sturm sequence.
func RootsBetween(c []*big.Rat, lo, hi *big.Rat) int {
	seq := [][]*big.Rat{c, derivative(c)}
	for {
		r := negRemainder(seq[len(seq)-2], seq[len(seq)-1])
		if len(r) == 0 {
			break
		}
		seq = append(seq, r)
	}
	changes := func(x *big.Rat) int {
		n, last := 0, 0
		for _, f := range seq {
			v := new(big.Rat)
			for i := len(f) - 1; i >= 0; i-- {
				v.Add(v.Mul(v, x), f[i])
			}
			if s := v.Sign(); s != 0 {
				if s == -last {
					n++
				}
				last = s
			}
		}
		return n
	}
	return changes(lo) - changes(hi)
}

func derivative(c []*big.Rat) []*big.Rat {
	d := make([]*big.Rat, len(c)-1)
	for i := range d {
		d[i] = new(big.Rat).Mul(c[i+1], big.NewRat(int64(i+1), 1))
	}
	return d
}

// negRemainder returns -(f mod g), scaled by a positive number.
func negRemainder(f, g []*big.Rat) []*big.Rat {
	r := make([]*big.Rat, len(f))
	for i := range f {
		r[i] = new(big.Rat).Neg(f[i])
	}
	for len(r) >= len(g) {
		q := new(big.Rat).Quo(r[len(r)-1], g[len(g)-1])
		shift := len(r) - len(g)
		for i := range g {
			r[i+shift].Sub(r[i+shift], new(big.Rat).Mul(q, g[i]))
		}
		r = r[:len(r)-1]
	}
	for len(r) > 0 && r[len(r)-1].Sign() == 0 {
		r = r[:len(r)-1]
	}
	if len(r) > 0 {
		scale := new(big.Rat).Inv(new(big.Rat).Abs(r[len(r)-1]))
		for i := range r {
			r[i].Mul(r[i], scale)
		}
	}
	return r
}
