package skew

import "math/big"

// Trunc is the ring F_p[y]/(y^M): polynomials in y of degree below M, with y^M = 0.
type Trunc struct {
	Z Zp
	M int
}

func (t Trunc) trim(a []int64) []int64 {
	if len(a) > t.M {
		a = a[:t.M]
	}
	for len(a) > 0 && t.Z.IsZero(a[len(a)-1]) {
		a = a[:len(a)-1]
	}
	return a
}

func (t Trunc) Zero() []int64 { return nil }
func (t Trunc) One() []int64  { return t.trim([]int64{t.Z.One()}) }

func (t Trunc) Add(a, b []int64) []int64 {
	r := make([]int64, max(len(a), len(b)))
	for i := range r {
		if i < len(a) {
			r[i] = t.Z.Add(r[i], a[i])
		}
		if i < len(b) {
			r[i] = t.Z.Add(r[i], b[i])
		}
	}
	return t.trim(r)
}

func (t Trunc) Neg(a []int64) []int64 {
	r := make([]int64, len(a))
	for i := range a {
		r[i] = t.Z.Neg(a[i])
	}
	return t.trim(r)
}

func (t Trunc) Mul(a, b []int64) []int64 {
	if len(a) == 0 || len(b) == 0 {
		return nil
	}
	r := make([]int64, len(a)+len(b)-1)
	for i := range a {
		for j := range b {
			r[i+j] = t.Z.Add(r[i+j], t.Z.Mul(a[i], b[j]))
		}
	}
	return t.trim(r)
}

func (t Trunc) IsZero(a []int64) bool { return len(t.trim(a)) == 0 }

// Y returns the class of y^n.
func (t Trunc) Y(n int) []int64 {
	r := make([]int64, n+1)
	r[n] = 1
	return t.trim(r)
}

// D is the derivative d/dy, which is well defined on F_p[y]/(y^p) because d/dy(y^p) = p y^(p-1) = 0.
func (t Trunc) D(a []int64) []int64 {
	if len(a) == 0 {
		return nil
	}
	r := make([]int64, len(a)-1)
	for n := 1; n < len(a); n++ {
		r[n-1] = t.Z.Mul(int64(n), a[n])
	}
	return t.trim(r)
}

// GaussRat is a + b i in Q(i).
type GaussRat struct{ Re, Im *big.Rat }

// G returns a + b i for integers a, b.
func G(a, b int64) GaussRat { return GaussRat{big.NewRat(a, 1), big.NewRat(b, 1)} }

// QI is the field Q(i), with complex conjugation as an automorphism.
type QI struct{}

func (QI) Zero() GaussRat { return G(0, 0) }
func (QI) One() GaussRat  { return G(1, 0) }
func (QI) Add(a, b GaussRat) GaussRat {
	return GaussRat{new(big.Rat).Add(a.Re, b.Re), new(big.Rat).Add(a.Im, b.Im)}
}
func (QI) Neg(a GaussRat) GaussRat { return GaussRat{new(big.Rat).Neg(a.Re), new(big.Rat).Neg(a.Im)} }
func (QI) Mul(a, b GaussRat) GaussRat {
	re := new(big.Rat).Sub(new(big.Rat).Mul(a.Re, b.Re), new(big.Rat).Mul(a.Im, b.Im))
	im := new(big.Rat).Add(new(big.Rat).Mul(a.Re, b.Im), new(big.Rat).Mul(a.Im, b.Re))
	return GaussRat{re, im}
}
func (QI) IsZero(a GaussRat) bool { return a.Re.Sign() == 0 && a.Im.Sign() == 0 }
func (QI) Inv(a GaussRat) GaussRat {
	n := new(big.Rat).Add(new(big.Rat).Mul(a.Re, a.Re), new(big.Rat).Mul(a.Im, a.Im))
	return GaussRat{new(big.Rat).Quo(a.Re, n), new(big.Rat).Neg(new(big.Rat).Quo(a.Im, n))}
}

// Conj is complex conjugation.
func Conj(a GaussRat) GaussRat { return GaussRat{new(big.Rat).Set(a.Re), new(big.Rat).Neg(a.Im)} }

func (a GaussRat) String() string { return a.Re.RatString() + " + " + a.Im.RatString() + "i" }

// Torus is the quantum torus k_q[x^(+-1), y^(+-1)] over F_p, with basis x^a y^b for integers a, b and the product
// (x^a y^b)(x^c y^d) = q^(bc) x^(a+c) y^(b+d), so that y x = q x y.
type Torus struct {
	Z Zp
	Q int64
}

// TElem maps the exponent pair (a, b) to the coefficient of x^a y^b; no value is zero.
type TElem map[[2]int]int64

func (t Torus) Mono(c int64, a, b int) TElem {
	if t.Z.IsZero(c) {
		return TElem{}
	}
	return TElem{{a, b}: t.Z.Of(c)}
}

func (t Torus) Add(f, g TElem) TElem {
	r := TElem{}
	for k, v := range f {
		r[k] = v
	}
	for k, v := range g {
		r[k] = t.Z.Add(r[k], v)
		if r[k] == 0 {
			delete(r, k)
		}
	}
	return r
}

func (t Torus) Scale(c int64, f TElem) TElem {
	r := TElem{}
	for k, v := range f {
		if w := t.Z.Mul(c, v); w != 0 {
			r[k] = w
		}
	}
	return r
}

func (t Torus) Mul(f, g TElem) TElem {
	r := TElem{}
	for k1, v1 := range f {
		for k2, v2 := range g {
			k := [2]int{k1[0] + k2[0], k1[1] + k2[1]}
			c := t.Z.Mul(t.Z.Mul(v1, v2), t.Z.PowInt(t.Q, int64(k1[1])*int64(k2[0])))
			r[k] = t.Z.Add(r[k], c)
			if r[k] == 0 {
				delete(r, k)
			}
		}
	}
	return r
}

func (t Torus) Equal(f, g TElem) bool { return len(t.Add(f, t.Scale(-1, g))) == 0 }

// QPoly is a polynomial in q with integer coefficients, the coefficient of q^i at index i.
type QPoly []int64

func qadd(a, b QPoly) QPoly {
	r := make(QPoly, max(len(a), len(b)))
	for i := range r {
		if i < len(a) {
			r[i] += a[i]
		}
		if i < len(b) {
			r[i] += b[i]
		}
	}
	for len(r) > 0 && r[len(r)-1] == 0 {
		r = r[:len(r)-1]
	}
	return r
}

func qmul(a, b QPoly) QPoly {
	if len(a) == 0 || len(b) == 0 {
		return nil
	}
	r := make(QPoly, len(a)+len(b)-1)
	for i := range a {
		for j := range b {
			r[i+j] += a[i] * b[j]
		}
	}
	return r
}

func qshift(a QPoly, i int) QPoly {
	if len(a) == 0 {
		return nil
	}
	return append(make(QPoly, i), a...)
}

// GaussBinom returns the Gaussian binomial [n over i]_q as a polynomial in q, by the recursion
// [n, 0] = [n, n] = 1 and [n, i] = [n-1, i-1] + q^i [n-1, i] for 0 < i < n; it is 0 for i < 0 or i > n.
func GaussBinom(n, i int) QPoly {
	if i < 0 || i > n {
		return nil
	}
	if i == 0 || i == n {
		return QPoly{1}
	}
	return qadd(GaussBinom(n-1, i-1), qshift(GaussBinom(n-1, i), i))
}

// QInt returns [n]_q = 1 + q + ... + q^(n-1), and QFact returns [n]_q! = [1]_q [2]_q ... [n]_q.
func QInt(n int) QPoly {
	r := make(QPoly, n)
	for i := range r {
		r[i] = 1
	}
	return r
}

func QFact(n int) QPoly {
	r := QPoly{1}
	for m := 1; m <= n; m++ {
		r = qmul(r, QInt(m))
	}
	return r
}

// Eval returns the value of a at q in F_p.
func (a QPoly) Eval(z Zp, q int64) int64 {
	var r int64
	for i := len(a) - 1; i >= 0; i-- {
		r = z.Add(z.Mul(r, q), z.Of(a[i]))
	}
	return r
}

// NullSpace returns a basis of the vectors v with M v = 0, for a matrix M over F_p given by its rows.
func NullSpace(z Zp, m [][]int64, cols int) [][]int64 {
	a := make([][]int64, len(m))
	for i := range m {
		a[i] = make([]int64, cols)
		for j := range cols {
			a[i][j] = z.Of(m[i][j])
		}
	}
	pivotCol := []int{}
	row := 0
	for c := 0; c < cols && row < len(a); c++ {
		p := -1
		for r := row; r < len(a); r++ {
			if a[r][c] != 0 {
				p = r
				break
			}
		}
		if p < 0 {
			continue
		}
		a[row], a[p] = a[p], a[row]
		inv := z.Inv(a[row][c])
		for j := range cols {
			a[row][j] = z.Mul(a[row][j], inv)
		}
		for r := range a {
			if r != row && a[r][c] != 0 {
				f := a[r][c]
				for j := range cols {
					a[r][j] = z.Add(a[r][j], z.Neg(z.Mul(f, a[row][j])))
				}
			}
		}
		pivotCol = append(pivotCol, c)
		row++
	}
	isPivot := make([]bool, cols)
	for _, c := range pivotCol {
		isPivot[c] = true
	}
	var basis [][]int64
	for free := range cols {
		if isPivot[free] {
			continue
		}
		v := make([]int64, cols)
		v[free] = 1
		for r, c := range pivotCol {
			v[c] = z.Neg(a[r][free])
		}
		basis = append(basis, v)
	}
	return basis
}
