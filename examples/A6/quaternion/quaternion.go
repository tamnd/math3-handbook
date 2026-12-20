// Package quaternion computes in the quaternion algebras (a, b)_k of
// Chapter 13 of A6 Modules, over the rationals and over the fields F_p.
// An element x0 + x1 i + x2 j + x3 ij is stored by its four coordinates in
// the basis 1, i, j, ij, with i^2 = a, j^2 = b and ji = -ij. The package
// multiplies by the table of the algebra, finds the conjugate, the norm and
// the inverse, gives the matrix of a conjugation on the pure quaternions,
// and over F_p it searches for a zero of the norm form and builds from it an
// isomorphism (a, b)_{F_p} -> M_2(F_p). Each result is checked before it is
// returned.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package quaternion

import (
	"errors"
	"fmt"
	"math/big"
)

// Field is a field whose elements have the type E.
type Field[E any] interface {
	Zero() E
	One() E
	FromInt(n int64) E
	Add(x, y E) E
	Sub(x, y E) E
	Mul(x, y E) E
	Inv(x E) (E, error)
	Equal(x, y E) bool
	Format(x E) string
}

// ErrNotInvertible says that an element has no inverse.
var ErrNotInvertible = errors.New("quaternion: the element has norm 0")

// Fp is the field F_P for an odd or even prime P. Its elements are the
// int64 values 0, ..., P-1.
type Fp struct{ P int64 }

// NewFp returns F_p, or an error when p is not a prime.
func NewFp(p int64) (Fp, error) {
	if p < 2 || p > 1<<30 {
		return Fp{}, fmt.Errorf("quaternion: %d is not a prime in range", p)
	}
	for d := int64(2); d*d <= p; d++ {
		if p%d == 0 {
			return Fp{}, fmt.Errorf("quaternion: %d is not a prime", p)
		}
	}
	return Fp{P: p}, nil
}

func (f Fp) red(x int64) int64 {
	if x %= f.P; x < 0 {
		x += f.P
	}
	return x
}

func (f Fp) Zero() int64           { return 0 }
func (f Fp) One() int64            { return f.red(1) }
func (f Fp) FromInt(n int64) int64 { return f.red(n) }
func (f Fp) Add(x, y int64) int64  { return f.red(x + y) }
func (f Fp) Sub(x, y int64) int64  { return f.red(x - y) }
func (f Fp) Mul(x, y int64) int64  { return f.red(f.red(x) * f.red(y)) }
func (f Fp) Equal(x, y int64) bool { return f.red(x) == f.red(y) }
func (f Fp) Format(x int64) string { return fmt.Sprint(f.red(x)) }
func (f Fp) Inv(x int64) (int64, error) {
	if f.red(x) == 0 {
		return 0, ErrNotInvertible
	}
	// x^(p-2) is the inverse, by Fermat's little theorem.
	r, b, e := int64(1), f.red(x), f.P-2
	for ; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = f.Mul(r, b)
		}
		b = f.Mul(b, b)
	}
	if f.Mul(r, x) != 1 {
		return 0, fmt.Errorf("quaternion: no inverse of %d mod %d", x, f.P)
	}
	return r, nil
}

// Rat is the field Q, with elements *big.Rat. Its methods return new values.
type Rat struct{}

func (Rat) Zero() *big.Rat           { return new(big.Rat) }
func (Rat) One() *big.Rat            { return big.NewRat(1, 1) }
func (Rat) FromInt(n int64) *big.Rat { return big.NewRat(n, 1) }
func (Rat) Add(x, y *big.Rat) *big.Rat {
	return new(big.Rat).Add(x, y)
}
func (Rat) Sub(x, y *big.Rat) *big.Rat {
	return new(big.Rat).Sub(x, y)
}
func (Rat) Mul(x, y *big.Rat) *big.Rat {
	return new(big.Rat).Mul(x, y)
}
func (Rat) Equal(x, y *big.Rat) bool { return x.Cmp(y) == 0 }
func (Rat) Format(x *big.Rat) string { return x.RatString() }
func (Rat) Inv(x *big.Rat) (*big.Rat, error) {
	if x.Sign() == 0 {
		return nil, ErrNotInvertible
	}
	return new(big.Rat).Inv(x), nil
}

// Q is an element x0 + x1 i + x2 j + x3 ij of a quaternion algebra.
type Q[E any] [4]E

// Algebra is the quaternion algebra (A, B)_F: i^2 = A, j^2 = B, ji = -ij.
type Algebra[E any] struct {
	F    Field[E]
	A, B E
}

// New returns (a, b)_F. It needs a and b nonzero and 2 nonzero in F.
func New[E any](f Field[E], a, b E) (*Algebra[E], error) {
	if f.Equal(f.FromInt(2), f.Zero()) {
		return nil, errors.New("quaternion: the field has characteristic 2")
	}
	if f.Equal(a, f.Zero()) || f.Equal(b, f.Zero()) {
		return nil, errors.New("quaternion: a and b must be nonzero")
	}
	return &Algebra[E]{F: f, A: a, B: b}, nil
}

// Elem returns x0 + x1 i + x2 j + x3 ij with integer coordinates.
func (h *Algebra[E]) Elem(x0, x1, x2, x3 int64) Q[E] {
	f := h.F
	return Q[E]{f.FromInt(x0), f.FromInt(x1), f.FromInt(x2), f.FromInt(x3)}
}

// Equal says whether x = y.
func (h *Algebra[E]) Equal(x, y Q[E]) bool {
	for t := range 4 {
		if !h.F.Equal(x[t], y[t]) {
			return false
		}
	}
	return true
}

// region mul
// Mul returns the product x y, by the table
// i^2 = a, j^2 = b, ji = -ij, (ij)^2 = -ab,
// i(ij) = aj, (ij)i = -aj, j(ij) = -bi, (ij)j = bi.
func (h *Algebra[E]) Mul(x, y Q[E]) Q[E] {
	f, a, b := h.F, h.A, h.B
	m := f.Mul
	ab := m(a, b)
	c0 := f.Add(f.Add(m(x[0], y[0]), m(a, m(x[1], y[1]))),
		f.Sub(m(b, m(x[2], y[2])), m(ab, m(x[3], y[3]))))
	c1 := f.Add(f.Add(m(x[0], y[1]), m(x[1], y[0])),
		m(b, f.Sub(m(x[3], y[2]), m(x[2], y[3]))))
	c2 := f.Add(f.Add(m(x[0], y[2]), m(x[2], y[0])),
		m(a, f.Sub(m(x[1], y[3]), m(x[3], y[1]))))
	c3 := f.Add(f.Add(m(x[0], y[3]), m(x[3], y[0])),
		f.Sub(m(x[1], y[2]), m(x[2], y[1])))
	return Q[E]{c0, c1, c2, c3}
}

// endregion

// Conj returns the conjugate x0 - x1 i - x2 j - x3 ij.
func (h *Algebra[E]) Conj(x Q[E]) Q[E] {
	f := h.F
	z := f.Zero()
	return Q[E]{x[0], f.Sub(z, x[1]), f.Sub(z, x[2]), f.Sub(z, x[3])}
}

// region norm
// Norm returns N(x) = x0^2 - a x1^2 - b x2^2 + ab x3^2. It checks that
// x times its conjugate is N(x) times 1.
func (h *Algebra[E]) Norm(x Q[E]) (E, error) {
	f, a, b := h.F, h.A, h.B
	m := f.Mul
	n := f.Add(f.Sub(m(x[0], x[0]), m(a, m(x[1], x[1]))),
		f.Sub(m(m(a, b), m(x[3], x[3])), m(b, m(x[2], x[2]))))
	if p := h.Mul(x, h.Conj(x)); !h.Equal(p, Q[E]{n, f.Zero(), f.Zero(), f.Zero()}) {
		return n, errors.New("quaternion: x times its conjugate is not the norm")
	}
	return n, nil
}

// Inv returns x^{-1} = conj(x) / N(x), or ErrNotInvertible when N(x) = 0.
func (h *Algebra[E]) Inv(x Q[E]) (Q[E], error) {
	n, err := h.Norm(x)
	if err != nil {
		return Q[E]{}, err
	}
	ninv, err := h.F.Inv(n)
	if err != nil {
		return Q[E]{}, ErrNotInvertible
	}
	c := h.Conj(x)
	var y Q[E]
	for t := range 4 {
		y[t] = h.F.Mul(c[t], ninv)
	}
	one := h.Elem(1, 0, 0, 0)
	if !h.Equal(h.Mul(x, y), one) || !h.Equal(h.Mul(y, x), one) {
		return Q[E]{}, errors.New("quaternion: the inverse does not check")
	}
	return y, nil
}

// endregion

// Conjugation returns the 3 x 3 matrix of x -> u x u^{-1} on the pure
// quaternions, in the basis i, j, ij: column t holds the image of the t-th
// basis vector. It checks that each image is pure.
func (h *Algebra[E]) Conjugation(u Q[E]) ([3][3]E, error) {
	var r [3][3]E
	uinv, err := h.Inv(u)
	if err != nil {
		return r, err
	}
	for t := range 3 {
		var e Q[E]
		for s := range 4 {
			e[s] = h.F.Zero()
		}
		e[t+1] = h.F.One()
		img := h.Mul(h.Mul(u, e), uinv)
		if !h.F.Equal(img[0], h.F.Zero()) {
			return r, errors.New("quaternion: the image of a pure quaternion is not pure")
		}
		for s := range 3 {
			r[s][t] = img[s+1]
		}
	}
	return r, nil
}

// Mat is a 2 x 2 matrix over F_p.
type Mat [2][2]int64

func (f Fp) matMul(x, y Mat) Mat {
	var z Mat
	for r := range 2 {
		for c := range 2 {
			z[r][c] = f.Add(f.Mul(x[r][0], y[0][c]), f.Mul(x[r][1], y[1][c]))
		}
	}
	return z
}

func (f Fp) scalar(c int64) Mat { return Mat{{f.red(c), 0}, {0, f.red(c)}} }

// Splitting is an isomorphism (A, B)_{F_P} -> M_2(F_P). It sends i to I and
// j to J. The numbers X, Y satisfy X^2 - A Y^2 = B, so that X + Y i + j is a
// nonzero element of norm 0.
type Splitting struct {
	H        *Algebra[int64]
	F        Fp
	X, Y     int64
	I, J, IJ Mat
}

// Image returns the matrix of x0 + x1 i + x2 j + x3 ij.
func (s *Splitting) Image(x Q[int64]) Mat {
	f := s.F
	var z Mat
	for r := range 2 {
		for c := range 2 {
			z[r][c] = f.red(x[0]*f.scalar(1)[r][c] + x[1]*s.I[r][c] +
				x[2]*s.J[r][c] + x[3]*s.IJ[r][c])
		}
	}
	return z
}

// region split
// Split returns an isomorphism (a, b)_{F_p} -> M_2(F_p) for an odd prime p
// and a, b nonzero mod p. It searches for x, y with x^2 - a y^2 = b, puts
//
//	I = [0 a; 1 0],  J = [x -ay; y -x],
//
// and checks I^2 = a, J^2 = b, IJ = -JI, that 1, I, J, IJ are linearly
// independent, and that the map is multiplicative on the basis.
func Split(p, a, b int64) (*Splitting, error) {
	f, err := NewFp(p)
	if err != nil {
		return nil, err
	}
	h, err := New[int64](f, f.red(a), f.red(b))
	if err != nil {
		return nil, err
	}
	a, b = h.A, h.B
	s := &Splitting{H: h, F: f, X: -1}
search:
	for x := range p {
		for y := range p {
			if f.Sub(f.Mul(x, x), f.Mul(a, f.Mul(y, y))) == b {
				s.X, s.Y = x, y
				break search
			}
		}
	}
	if s.X < 0 {
		return nil, fmt.Errorf("quaternion: no zero of the norm form mod %d", p)
	}
	x, y := s.X, s.Y
	s.I = Mat{{0, a}, {1, 0}}
	s.J = Mat{{x, f.red(-a * y)}, {y, f.red(-x)}}
	s.IJ = f.matMul(s.I, s.J)
	return s, s.check()
}

// endregion

func (s *Splitting) check() error {
	f, h := s.F, s.H
	if f.matMul(s.I, s.I) != f.scalar(h.A) || f.matMul(s.J, s.J) != f.scalar(h.B) {
		return errors.New("quaternion: I^2 = a or J^2 = b fails")
	}
	ji := f.matMul(s.J, s.I)
	if ji != (Mat{{f.red(-s.IJ[0][0]), f.red(-s.IJ[0][1])}, {f.red(-s.IJ[1][0]), f.red(-s.IJ[1][1])}}) {
		return errors.New("quaternion: IJ = -JI fails")
	}
	if n, _ := h.Norm(h.Elem(s.X, s.Y, 1, 0)); n != 0 {
		return errors.New("quaternion: x + y i + j does not have norm 0")
	}
	// The 4 x 4 matrix whose columns are 1, I, J, IJ read row by row.
	var m [4][4]int64
	for t, e := range []Mat{f.scalar(1), s.I, s.J, s.IJ} {
		for r := range 4 {
			m[r][t] = e[r/2][r%2]
		}
	}
	if f.det4(m) == 0 {
		return errors.New("quaternion: 1, I, J, IJ are linearly dependent")
	}
	for u := range 4 {
		for v := range 4 {
			eu, ev := h.Elem(0, 0, 0, 0), h.Elem(0, 0, 0, 0)
			eu[u], ev[v] = 1, 1
			if s.Image(h.Mul(eu, ev)) != f.matMul(s.Image(eu), s.Image(ev)) {
				return fmt.Errorf("quaternion: the map is not multiplicative on e_%d e_%d", u, v)
			}
		}
	}
	return nil
}

// det4 returns the determinant of a 4 x 4 matrix over F_p, by elimination.
func (f Fp) det4(m [4][4]int64) int64 {
	d := int64(1)
	for c := range 4 {
		r := c
		for r < 4 && f.red(m[r][c]) == 0 {
			r++
		}
		if r == 4 {
			return 0
		}
		if r != c {
			m[r], m[c] = m[c], m[r]
			d = f.red(-d)
		}
		d = f.Mul(d, m[c][c])
		inv, _ := f.Inv(m[c][c])
		for r2 := c + 1; r2 < 4; r2++ {
			k := f.Mul(m[r2][c], inv)
			for c2 := c; c2 < 4; c2++ {
				m[r2][c2] = f.Sub(m[r2][c2], f.Mul(k, m[c][c2]))
			}
		}
	}
	return d
}

// CountZeros returns the number of pairs (x, y) in F_p^2 with
// x^2 - a y^2 = b.
func CountZeros(p, a, b int64) (int, error) {
	f, err := NewFp(p)
	if err != nil {
		return 0, err
	}
	n := 0
	for x := range p {
		for y := range p {
			if f.Sub(f.Mul(x, x), f.Mul(a, f.Mul(y, y))) == f.red(b) {
				n++
			}
		}
	}
	return n, nil
}
