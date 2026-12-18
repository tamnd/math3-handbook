// Package tensor computes tensor products of modules, as in Chapter 5 of
// A6 Modules. It finds the invariant factors of the tensor product of two
// finite abelian groups, and the factors of the tensor product of two number
// fields Q[x]/(f) and Q[y]/(g), which is a product of fields. It also has the
// small algebras of the chapter: the Kronecker product of matrix units, the
// algebra C (x) C over R, and Z[i] (x) Z/p.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package tensor

import (
	"errors"
	"math"
	"math/big"
	"math/cmplx"
	"sort"

	a2 "github.com/tamnd/math3-handbook/examples/A2/tensor"
	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// TensorGroups returns the invariant factors of A (x) B, where A is the sum of
// the Z/a_i and B the sum of the Z/b_j. Since the tensor product commutes with
// direct sums and Z/m (x) Z/n is Z/gcd(m, n), A (x) B is the sum of the
// Z/gcd(a_i, b_j). The Smith form of the diagonal matrix of these gcds puts
// them into invariant factors.
func TensorGroups(a, b []int64) []*big.Int {
	// region groups
	var d []int64
	for _, x := range a {
		for _, y := range b {
			d = append(d, gcd(x, y))
		}
	}
	if len(d) == 0 {
		return nil
	}
	m := make([][]int64, len(d))
	for i := range m {
		m[i] = make([]int64, len(d))
		m[i][i] = d[i]
	}
	return smith.StructureOf(m).Invariant
	// endregion
}

func gcd(a, b int64) int64 {
	if a < 0 {
		a = -a
	}
	if b < 0 {
		b = -b
	}
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Order returns the product of a list of invariant factors.
func Order(d []*big.Int) *big.Int {
	n := big.NewInt(1)
	for _, x := range d {
		n.Mul(n, x)
	}
	return n
}

// companion returns the companion matrix of a monic integer polynomial with
// the coefficients c (constant term first, leading 1 last), as floats, which
// hold small integers exactly.
func companion(c []int64) a2.Matrix {
	n := len(c) - 1
	m := a2.Zero(n, n)
	for i := 1; i < n; i++ {
		m[i][i-1] = 1
	}
	for i := 0; i < n; i++ {
		m[i][n-1] = float64(-c[i])
	}
	return m
}

func identity(n int) a2.Matrix {
	m := a2.Zero(n, n)
	for i := 0; i < n; i++ {
		m[i][i] = 1
	}
	return m
}

// charPoly returns the characteristic polynomial det(tI - M) of an integer
// matrix by the Faddeev-LeVerrier recursion over Q, the constant term first.
func charPoly(m [][]*big.Rat) smith.Poly {
	n := len(m)
	c := make([]*big.Rat, n+1)
	c[n] = big.NewRat(1, 1)
	// N_1 = I; c_{n-k} = -tr(M N_k) / k; N_{k+1} = M N_k + c_{n-k} I.
	N := make([][]*big.Rat, n)
	for i := range N {
		N[i] = make([]*big.Rat, n)
		for j := range N[i] {
			N[i][j] = new(big.Rat)
			if i == j {
				N[i][j].SetInt64(1)
			}
		}
	}
	for k := 1; k <= n; k++ {
		MN := make([][]*big.Rat, n)
		for i := range MN {
			MN[i] = make([]*big.Rat, n)
			for j := range MN[i] {
				s := new(big.Rat)
				for l := 0; l < n; l++ {
					if m[i][l].Sign() != 0 && N[l][j].Sign() != 0 {
						s.Add(s, new(big.Rat).Mul(m[i][l], N[l][j]))
					}
				}
				MN[i][j] = s
			}
		}
		tr := new(big.Rat)
		for i := 0; i < n; i++ {
			tr.Add(tr, MN[i][i])
		}
		ck := new(big.Rat).Quo(tr, big.NewRat(int64(-k), 1))
		c[n-k] = ck
		for i := 0; i < n; i++ {
			MN[i][i].Add(MN[i][i], ck)
		}
		N = MN
	}
	return smith.Poly(c)
}

var qx smith.QX

func derivative(p smith.Poly) smith.Poly {
	if len(p) <= 1 {
		return smith.Poly{}
	}
	d := make(smith.Poly, len(p)-1)
	for i := 1; i < len(p); i++ {
		d[i-1] = new(big.Rat).Mul(p[i], big.NewRat(int64(i), 1))
	}
	return qx.Sub(d, smith.Poly{})
}

func polyGCD(a, b smith.Poly) smith.Poly {
	for !qx.IsZero(b) {
		_, r := qx.DivMod(a, b)
		a, b = b, r
	}
	return a
}

// Norm returns h(t) = det(tI - (X (x) I + s I (x) Y)) for the companion
// matrices X of f and Y of g. Its roots are the a_i + s b_j for the roots a_i
// of f and b_j of g, so h is the resultant Res_y(g(y), f(t - s y)) up to sign.
// The matrix is built with the Kronecker product of A2.
func Norm(f, g []int64, s int64) smith.Poly {
	// region norm
	X, Y := companion(f), companion(g)
	A := a2.Kron(X, identity(len(g)-1))
	B := a2.Kron(identity(len(f)-1), Y)
	n := len(A)
	m := make([][]*big.Rat, n)
	for i := range m {
		m[i] = make([]*big.Rat, n)
		for j := range m[i] {
			m[i][j] = new(big.Rat).SetInt64(int64(A[i][j]) + s*int64(B[i][j]))
		}
	}
	return charPoly(m)
	// endregion
}

// FieldFactors returns the irreducible factors over Q of h = Norm(f, g, s) for
// the least s = 1, 2, ... for which h is squarefree. When f and g are monic
// and irreducible over Q, the element t = x + s y generates the algebra
// Q[x]/(f) (x) Q[y]/(g) of dimension deg f deg g, so the algebra is Q[t]/(h),
// and by the Chinese remainder theorem it is the product of the fields
// Q[t]/(h_k) for the factors h_k. The factors are found by grouping the
// complex roots of h into sets whose polynomial has integer coefficients and
// divides h exactly. Each set contains the first root, which is enough, since
// the factor through that root is found first and then removed. The search
// stops at s = 20; the examples of the chapter need s = 1 or s = 2.
func FieldFactors(f, g []int64) ([]smith.Poly, int64, error) {
	for s := int64(1); s <= 20; s++ {
		h := Norm(f, g, s)
		if polyGCD(h, derivative(h)).Deg() > 0 {
			continue
		}
		fs, err := factorByRoots(h)
		return fs, s, err
	}
	return nil, 0, errors.New("tensor: no s up to 20 makes the norm squarefree")
}

// roots finds the complex roots of a monic polynomial by the Durand-Kerner
// iteration.
func roots(p smith.Poly) []complex128 {
	n := p.Deg()
	c := make([]complex128, n+1)
	for i, x := range p {
		f, _ := x.Float64()
		c[i] = complex(f, 0)
	}
	z := make([]complex128, n)
	for i := range z {
		z[i] = cmplx.Pow(complex(0.4, 0.9), complex(float64(i), 0)) * complex(1+float64(n)/4, 0)
	}
	ev := func(x complex128) complex128 {
		v := complex(0, 0)
		for i := n; i >= 0; i-- {
			v = v*x + c[i]
		}
		return v
	}
	for it := 0; it < 5000; it++ {
		moved := 0.0
		for i := range z {
			d := complex(1, 0)
			for j := range z {
				if j != i {
					d *= z[i] - z[j]
				}
			}
			step := ev(z[i]) / d
			z[i] -= step
			moved = math.Max(moved, cmplx.Abs(step))
		}
		if moved < 1e-14 {
			break
		}
	}
	return z
}

// fromRoots rounds the coefficients of the product of (t - r) to integers.
func fromRoots(rs []complex128) (smith.Poly, bool) {
	c := []complex128{1}
	for _, r := range rs {
		d := make([]complex128, len(c)+1)
		for i, x := range c {
			d[i+1] += x
			d[i] -= r * x
		}
		c = d
	}
	p := make(smith.Poly, len(c))
	for i, x := range c {
		if math.Abs(imag(x)) > 1e-6 || math.Abs(real(x)-math.Round(real(x))) > 1e-6 {
			return nil, false
		}
		p[i] = new(big.Rat).SetInt64(int64(math.Round(real(x))))
	}
	return p, true
}

func factorByRoots(h smith.Poly) ([]smith.Poly, error) {
	rs := roots(h)
	rest := h
	var out []smith.Poly
	for len(rs) > 0 {
		found := false
		// The factor through rs[0] of least degree is irreducible.
		for size := 1; size <= len(rs) && !found; size++ {
			idx := make([]int, size)
			var try func(pos, start int) bool
			try = func(pos, start int) bool {
				if pos == size {
					sub := []complex128{}
					for _, i := range idx {
						sub = append(sub, rs[i])
					}
					p, ok := fromRoots(sub)
					if !ok {
						return false
					}
					q, r := qx.DivMod(rest, p)
					if !qx.IsZero(r) {
						return false
					}
					out = append(out, p)
					rest = q
					keep := []complex128{}
					in := map[int]bool{}
					for _, i := range idx {
						in[i] = true
					}
					for i, z := range rs {
						if !in[i] {
							keep = append(keep, z)
						}
					}
					rs = keep
					return true
				}
				for i := start; i < len(rs); i++ {
					if pos == 0 && i != 0 {
						break
					}
					idx[pos] = i
					if try(pos+1, i+1) {
						return true
					}
				}
				return false
			}
			found = try(0, 0)
		}
		if !found {
			return out, errors.New("tensor: no factor found")
		}
	}
	sort.SliceStable(out, func(i, j int) bool { return out[i].Deg() < out[j].Deg() })
	return out, nil
}

// Degrees returns the degrees of a list of polynomials.
func Degrees(ps []smith.Poly) []int {
	d := make([]int, len(ps))
	for i, p := range ps {
		d[i] = p.Deg()
	}
	return d
}

// CC is an element of C (x)_R C in the basis 1(x)1, i(x)1, 1(x)i, i(x)i.
type CC [4]float64

// MulCC multiplies in C (x)_R C: (a (x) b)(c (x) d) = ac (x) bd.
func MulCC(u, v CC) CC {
	// Each basis vector is i^p (x) i^q with (p, q) = (0,0), (1,0), (0,1), (1,1).
	pq := [4][2]int{{0, 0}, {1, 0}, {0, 1}, {1, 1}}
	var w CC
	for a := 0; a < 4; a++ {
		for b := 0; b < 4; b++ {
			p, q := pq[a][0]+pq[b][0], pq[a][1]+pq[b][1]
			sign := 1.0
			if p == 2 {
				p, sign = 0, -sign
			}
			if q == 2 {
				q, sign = 0, -sign
			}
			k := map[[2]int]int{{0, 0}: 0, {1, 0}: 1, {0, 1}: 2, {1, 1}: 3}[[2]int{p, q}]
			w[k] += sign * u[a] * v[b]
		}
	}
	return w
}

// SquareRootsOfMinusOne returns the x in Z/p with x^2 = -1. Z[i] (x) Z/p is
// F_p[x]/(x^2 + 1): a field when there is no root, F_p x F_p when there are two,
// and a ring with a nilpotent when there is one double root (p = 2).
func SquareRootsOfMinusOne(p int64) []int64 {
	var r []int64
	for x := int64(0); x < p; x++ {
		if (x*x+1)%p == 0 {
			r = append(r, x)
		}
	}
	return r
}

// MatrixUnit returns the n by n matrix with 1 at (i, j) and 0 elsewhere.
func MatrixUnit(n, i, j int) a2.Matrix {
	m := a2.Zero(n, n)
	m[i][j] = 1
	return m
}
