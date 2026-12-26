// Package equations has the programs of T8 Chapter 10: cubic Thue equations,
// the equation x + y = 1 in S-units, and approximants of a cube root.
package equations

import (
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T8/logarithms"
)

// Iv is an interval with end points of denominator 2^320 (Chapter 6).
type Iv = logarithms.Iv

// Elem is x[0] + x[1] t + x[2] t^2 in the ring Z[t] with t^3 = 9t + 2.
type Elem [3]int64

// Mul returns u * v.
func (u Elem) Mul(v Elem) Elem {
	var w [5]int64
	for i, a := range u {
		for j, b := range v {
			w[i+j] += a * b
		}
	}
	return Elem{w[0] + 2*w[3], w[1] + 9*w[3] + 2*w[4], w[2] + 9*w[4]}
}

// Char returns the trace, the second coefficient and the norm of u.
func (u Elem) Char() (tr, e2, n int64) {
	a, b, c := u[0], u[1], u[2]
	v := u.Mul(u)
	tr = 3*a + 18*c
	e2 = (tr*tr - 3*v[0] - 18*v[2]) / 2
	// The columns of the matrix of u are u, ut and ut^2.
	p, q := u.Mul(Elem{0, 1, 0}), u.Mul(Elem{0, 0, 1})
	n = a*(p[1]*q[2]-p[2]*q[1]) - p[0]*(b*q[2]-c*q[1]) + q[0]*(b*p[2]-c*p[1])
	return tr, e2, n
}

// Pow returns u^k for a unit u of norm 1 and any integer k.
func (u Elem) Pow(k int) Elem {
	if k < 0 {
		tr, e2, n := u.Char()
		if n != 1 {
			panic("equations: the norm must be 1")
		}
		v := u.Mul(u)
		return Elem{v[0] - tr*u[0] + e2, v[1] - tr*u[1], v[2] - tr*u[2]}.Pow(-k)
	}
	r := Elem{1, 0, 0}
	for ; k > 0; k-- {
		r = r.Mul(u)
	}
	return r
}

// The two fundamental units of Section 10.3.
var (
	E1 = Elem{1, 9, -3}
	E2 = Elem{1, 4, -2}
)

// Roots returns the roots of t^3 - 9t - 2 in increasing order. Each interval
// has the length 2^-320, and the signs at its ends are exact.
func Roots() [3]Iv {
	d := new(big.Int).Lsh(big.NewInt(1), logarithms.Prec)
	d2 := new(big.Int).Mul(d, d)
	sign := func(x *big.Int) int {
		v := new(big.Int).Mul(x, x)
		v.Sub(v, new(big.Int).Mul(big.NewInt(9), d2)).Mul(v, x)
		return v.Sub(v, new(big.Int).Mul(big.NewInt(2), new(big.Int).Mul(d2, d))).Sign()
	}
	var out [3]Iv
	for i, e := range [3][2]int64{{-4, -2}, {-1, 0}, {2, 4}} {
		lo, hi := new(big.Int).Mul(big.NewInt(e[0]), d), new(big.Int).Mul(big.NewInt(e[1]), d)
		s := sign(lo)
		if s*sign(hi) >= 0 {
			panic("equations: no change of sign")
		}
		for new(big.Int).Sub(hi, lo).Cmp(big.NewInt(1)) > 0 {
			m := new(big.Int).Add(lo, hi)
			m.Rsh(m, 1)
			if sign(m) == s {
				lo = m
			} else {
				hi = m
			}
		}
		out[i] = Iv{Lo: lo, Hi: hi}
	}
	return out
}

// At returns the value of u at the root t.
func (u Elem) At(t Iv) Iv {
	k := func(n int64) *big.Int { return big.NewInt(n) }
	return logarithms.Int(u[0]).Add(t.Times(k(u[1]))).Add(t.Mul(t).Times(k(u[2])))
}

// Abs returns the absolute value of a number whose sign is known.
func Abs(x Iv) Iv {
	if x.Hi.Sign() < 0 {
		return Iv{Lo: new(big.Int).Neg(x.Hi), Hi: new(big.Int).Neg(x.Lo)}
	}
	if x.Lo.Sign() < 0 {
		panic("equations: the sign is not known")
	}
	return x
}

func pick(x, y Iv, s int) Iv {
	if x.Lo.Cmp(y.Lo)*s < 0 {
		x.Lo = y.Lo
	}
	if x.Hi.Cmp(y.Hi)*s < 0 {
		x.Hi = y.Hi
	}
	return x
}

// Max and Min return the larger and the smaller of two numbers.
func Max(x, y Iv) Iv { return pick(x, y, 1) }

// Min returns the smaller of two numbers.
func Min(x, y Iv) Iv { return pick(x, y, -1) }

// Data has the constants of Section 10.3 for s^3 - 9st^2 - 2t^3 = 1.
type Data struct {
	Theta, V1, V2   [3]Iv // the roots and the logarithmic vectors
	Reg, Gap        Iv    // the regulator and the smallest gap of two roots
	MuA, MuB, K0    Iv
	Height, A1, A2  Iv // the height of theta, and the numbers A_1, A_2 of Matveev
	A3, C           Iv
	First           *big.Int // the first bound for the exponents
	Rounds          [][]Step // the reductions
	BoundA, BoundB  int64    // the last bounds
	Tested          int      // the numbers of the last search
	Solutions       [][2]int64
	WithoutThetaSqr []Elem
}

// Step is one reduction: the index i0 (from 0), the exponent, and its result.
type Step struct {
	I0    int
	Var   string
	Q     *big.Int
	Eps   Iv
	Bound int64
}

// region solve

// Solve finds all integer solutions of s^3 - 9st^2 - 2t^3 = 1. The first bound
// is reduced twice.
func Solve() Data {
	one := logarithms.Int(1)
	d := Data{Theta: Roots()}
	n1, n2 := logarithms.Int(0), logarithms.Int(0)
	for i, t := range d.Theta {
		d.V1[i], d.V2[i] = Abs(E1.At(t)).Log(), Abs(E2.At(t)).Log()
		n1, n2 = n1.Add(Abs(d.V1[i])), n2.Add(Abs(d.V2[i]))
	}
	d.Reg = Abs(d.V1[0].Mul(d.V2[1]).Sub(d.V1[1].Mul(d.V2[0])))
	for i := range 3 {
		j, k := (i+1)%3, (i+2)%3
		a := Abs(d.V2[j]).Add(Abs(d.V2[k])).Div(d.Reg)
		b := Abs(d.V1[j]).Add(Abs(d.V1[k])).Div(d.Reg)
		g := Abs(d.Theta[j].Sub(d.Theta[k]))
		if i == 0 {
			d.MuA, d.MuB, d.Gap = a, b, g
		}
		d.MuA, d.MuB, d.Gap = Min(d.MuA, a), Min(d.MuB, b), Min(d.Gap, g)
	}
	d.K0 = logarithms.Int(0)
	for i := range 3 {
		for _, s := range [][2]int{{1, 2}, {2, 1}} {
			j, k := (i+s[0])%3, (i+s[1])%3
			den := Abs(d.Theta[i].Sub(d.Theta[j])).Mul(d.Gap.Sub(one))
			d.K0 = Max(d.K0, Abs(d.Theta[j].Sub(d.Theta[k])).Div(den))
		}
	}
	d.Height = Abs(d.Theta[0].Mul(d.Theta[2])).Log().Div(logarithms.Int(3))
	d.A1, d.A2 = n1.Times(big.NewInt(2)), n2.Times(big.NewInt(2))
	d.A3 = d.Height.Times(big.NewInt(2)).Add(logarithms.Int(2).Log()).Times(big.NewInt(12))
	d.C = logarithms.Matveev(6, d.A1, d.A2, d.A3)

	d.First = new(big.Int).Mul(big.NewInt(2), new(big.Int).Exp(big.NewInt(10), big.NewInt(18), nil))
	if !logarithms.FirstBound(one.Div(Max(d.MuA, d.MuB)), d.K0.Log(), d.C, d.First) {
		panic("equations: the first bound fails")
	}
	for m := d.First; len(d.Rounds) < 2; {
		r := d.round(m)
		a, b := int64(0), int64(0)
		for _, s := range r {
			if s.Var == "a" {
				a = max(a, s.Bound)
			} else {
				b = max(b, s.Bound)
			}
		}
		d.Rounds, d.BoundA, d.BoundB, m = append(d.Rounds, r), a, b, big.NewInt(max(a, b))
	}
	for a := -d.BoundA; a <= d.BoundA; a++ {
		for b := -d.BoundB; b <= d.BoundB; b++ {
			u := E1.Pow(int(a)).Mul(E2.Pow(int(b)))
			for _, v := range []Elem{u, {-u[0], -u[1], -u[2]}} {
				d.Tested++
				if v[2] != 0 {
					continue
				}
				d.WithoutThetaSqr = append(d.WithoutThetaSqr, v)
				if s, t := v[0], -v[1]; Value(1, 0, -9, -2, s, t) == 1 {
					d.Solutions = append(d.Solutions, [2]int64{s, t})
				}
			}
		}
	}
	return d
}

// round reduces the bound m for |a| and |b| once, for each index i0.
func (d *Data) round(m *big.Int) []Step {
	var out []Step
	for i := range 3 {
		j, k := (i+1)%3, (i+2)%3
		l1, l2 := d.V1[j].Sub(d.V1[k]), d.V2[j].Sub(d.V2[k])
		l3 := Abs(d.Theta[i].Sub(d.Theta[k])).Div(Abs(d.Theta[i].Sub(d.Theta[j]))).Log()
		for _, c := range []struct {
			name     string
			num, den Iv
			mu       Iv
		}{{"a", l1, l2, d.MuA}, {"b", l2, l1, d.MuB}} {
			// The signs of tau and nu do not change the number eps.
			tau, nu := Abs(c.num).Div(Abs(c.den)), l3.Div(Abs(c.den))
			a := d.K0.Times(big.NewInt(2)).Div(Abs(c.den))
			q := new(big.Int).Mul(m, big.NewInt(6))
			for {
				q = logarithms.Denominator(tau, q)
				if n, eps, ok := logarithms.Reduce(tau, nu, m, q, a, logarithms.Int(1).Div(c.mu)); ok {
					out = append(out, Step{i, c.name, q, eps, n})
					break
				}
			}
		}
	}
	return out
}

// endregion

// Value returns a x^3 + b x^2 y + c x y^2 + d y^3.
func Value(a, b, c, d, x, y int64) int64 { return ((a*x+b*y)*x+c*y*y)*x + d*y*y*y }

// Search lists the solutions of a x^3 + b x^2 y + c x y^2 + d y^3 = 1 with
// |x| <= n and |y| <= n.
func Search(a, b, c, d, n int64) [][2]int64 {
	var out [][2]int64
	for x := -n; x <= n; x++ {
		for y := -n; y <= n; y++ {
			if Value(a, b, c, d, x, y) == 1 {
				out = append(out, [2]int64{x, y})
			}
		}
	}
	return out
}

// SmallUnits lists the units u of Z[t] whose logarithmic vector has a square
// length of at most l. Floating numbers with a margin choose the candidates,
// and an exact norm decides.
func SmallUnits(l float64) []Elem {
	var t [3]float64
	for i, r := range Roots() {
		t[i] = r.Float()
	}
	y := math.Exp(math.Sqrt(2*l/3)) * 1.0001
	d := func(i, j int) float64 { return math.Abs(t[i] - t[j]) }
	n2 := int64(2*y*(1/d(1, 2)+1/d(0, 2))/d(0, 1)) + 2
	var out []Elem
	for x2 := -n2; x2 <= n2; x2++ {
		m, w := float64(x2)*t[2], 2*y/d(0, 1)
		for x1 := int64(m-w) - 2; x1 <= int64(m+w)+2; x1++ {
			lo, hi := math.Inf(-1), math.Inf(1)
			var s [3]float64
			for i, r := range t {
				s[i] = (float64(x1) + float64(x2)*r) * r
				lo, hi = max(lo, -y-s[i]), min(hi, y-s[i])
			}
			for x0 := int64(lo) - 2; x0 <= int64(hi)+2; x0++ {
				u := Elem{x0, x1, x2}
				if p := (float64(x0) + s[0]) * (float64(x0) + s[1]) * (float64(x0) + s[2]); math.Abs(p) > 2 {
					continue
				}
				if _, _, n := u.Char(); n != 1 && n != -1 {
					continue
				}
				sum := 0.0
				for i := range t {
					v := math.Log(math.Abs(float64(x0) + s[i]))
					sum += v * v
				}
				if sum <= l*1.0001 {
					out = append(out, u)
				}
			}
		}
	}
	return out
}
