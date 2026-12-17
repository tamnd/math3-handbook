// Package conic computes with conics of the plane that have rational
// coefficients. A conic is the polynomial
//
//	q(x, y) = XX x^2 + XY x y + YY y^2 + X x + Y y + One,
//
// up to a nonzero factor. The package finds the symmetric 3 x 3 matrix of a
// conic, its affine type by the signatures of two matrices, the conic through
// five points and the points where a line meets a conic. All arithmetic is
// exact, in the fractions of math/big.
package conic

import (
	"errors"
	"fmt"
	"math/big"
)

// Point is a point of the plane with rational coordinates.
type Point struct{ X, Y *big.Rat }

// Conic holds the six coefficients of a quadratic polynomial in x and y.
type Conic struct{ XX, XY, YY, X, Y, One *big.Rat }

// Kind is the affine type of a conic.
type Kind int

// The nine affine types of a conic.
const (
	Ellipse Kind = iota
	ImaginaryEllipse
	Hyperbola
	Parabola
	OnePoint
	CrossingLines
	ParallelLines
	ImaginaryParallelLines
	DoubleLine
)

func (k Kind) String() string {
	return [...]string{"ellipse", "imaginary ellipse", "hyperbola", "parabola", "point",
		"two crossing lines", "two parallel lines", "two imaginary parallel lines", "double line"}[k]
}

// R returns the rational number n/d.
func R(n, d int64) *big.Rat { return big.NewRat(n, d) }

// Pt returns the point (x, y) with integer coordinates.
func Pt(x, y int64) Point { return Point{R(x, 1), R(y, 1)} }

// New returns the conic with the given integer coefficients of x^2, xy, y^2,
// x, y and 1.
func New(xx, xy, yy, x, y, one int64) Conic {
	return Conic{R(xx, 1), R(xy, 1), R(yy, 1), R(x, 1), R(y, 1), R(one, 1)}
}

func add(a, b *big.Rat) *big.Rat { return new(big.Rat).Add(a, b) }
func sub(a, b *big.Rat) *big.Rat { return new(big.Rat).Sub(a, b) }
func mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }
func quo(a, b *big.Rat) *big.Rat { return new(big.Rat).Quo(a, b) }
func half(a *big.Rat) *big.Rat   { return mul(a, R(1, 2)) }

func (p Point) String() string { return fmt.Sprintf("(%s, %s)", p.X.RatString(), p.Y.RatString()) }

func (q Conic) String() string {
	return fmt.Sprintf("%s x^2 + %s xy + %s y^2 + %s x + %s y + %s", q.XX.RatString(), q.XY.RatString(),
		q.YY.RatString(), q.X.RatString(), q.Y.RatString(), q.One.RatString())
}

// At returns q(p).
func (q Conic) At(p Point) *big.Rat {
	s := mul(q.XX, mul(p.X, p.X))
	s = add(s, mul(q.XY, mul(p.X, p.Y)))
	s = add(s, mul(q.YY, mul(p.Y, p.Y)))
	s = add(s, mul(q.X, p.X))
	s = add(s, mul(q.Y, p.Y))
	return add(s, q.One)
}

// region matrix

// Matrix returns the symmetric matrix M of q, with q(x, y) = (x, y, 1) M (x, y, 1)^T.
// Its upper left 2 x 2 block is the matrix of the quadratic part.
func (q Conic) Matrix() [][]*big.Rat {
	return [][]*big.Rat{
		{q.XX, half(q.XY), half(q.X)},
		{half(q.XY), q.YY, half(q.Y)},
		{half(q.X), half(q.Y), q.One},
	}
}

// endregion matrix

// Signature returns the numbers of positive and of negative entries of a
// diagonal matrix congruent to the symmetric matrix m. It changes a copy of m
// by the same row and column operations, with exact pivots.
func Signature(m [][]*big.Rat) (pos, neg int) {
	n := len(m)
	a := make([][]*big.Rat, n)
	for i := range m {
		a[i] = make([]*big.Rat, n)
		for j := range m[i] {
			a[i][j] = new(big.Rat).Set(m[i][j])
		}
	}
	live := make([]bool, n)
	for i := range live {
		live[i] = true
	}
	for {
		p := -1
		for i := range n {
			if live[i] && a[i][i].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			// No pivot on the diagonal. If a[i][j] != 0, adding row and
			// column j to row and column i makes a[i][i] = 2 a[i][j].
			i, j := -1, -1
			for r := range n {
				for s := range n {
					if i < 0 && live[r] && live[s] && r != s && a[r][s].Sign() != 0 {
						i, j = r, s
					}
				}
			}
			if i < 0 {
				return pos, neg
			}
			for k := range n {
				a[i][k] = add(a[i][k], a[j][k])
			}
			for k := range n {
				a[k][i] = add(a[k][i], a[k][j])
			}
			p = i
		}
		if a[p][p].Sign() > 0 {
			pos++
		} else {
			neg++
		}
		live[p] = false
		for k := range n {
			if !live[k] || a[k][p].Sign() == 0 {
				continue
			}
			f := quo(a[k][p], a[p][p])
			for l := range n {
				a[k][l] = sub(a[k][l], mul(f, a[p][l]))
			}
			for l := range n {
				a[l][k] = sub(a[l][k], mul(f, a[l][p]))
			}
		}
	}
}

// sig is a signature with the sign chosen so that pos >= neg.
type sig struct{ pos, neg int }

// region classify

// The affine types by the signatures of the quadratic part and of the full
// matrix. The sign of q is chosen so that the first signature has pos >= neg,
// and the second one too when the first has pos = neg.
var table = map[[2]sig]Kind{
	{{2, 0}, {2, 1}}: Ellipse,
	{{2, 0}, {3, 0}}: ImaginaryEllipse,
	{{1, 1}, {2, 1}}: Hyperbola,
	{{1, 0}, {2, 1}}: Parabola,
	{{2, 0}, {2, 0}}: OnePoint,
	{{1, 1}, {1, 1}}: CrossingLines,
	{{1, 0}, {1, 1}}: ParallelLines,
	{{1, 0}, {2, 0}}: ImaginaryParallelLines,
	{{1, 0}, {1, 0}}: DoubleLine,
}

// Classify returns the affine type of q. It fails when q has no quadratic part.
func Classify(q Conic) (Kind, error) {
	m := q.Matrix()
	a := [][]*big.Rat{{m[0][0], m[0][1]}, {m[1][0], m[1][1]}}
	p, n := Signature(a)
	pp, nn := Signature(m)
	if p+n == 0 {
		return 0, errors.New("the polynomial has degree less than 2")
	}
	if n > p || (n == p && nn > pp) {
		p, n, pp, nn = n, p, nn, pp
	}
	k, ok := table[[2]sig{{p, n}, {pp, nn}}]
	if !ok {
		return 0, fmt.Errorf("no type has the signatures (%d, %d) and (%d, %d)", p, n, pp, nn)
	}
	return k, nil
}

// endregion classify

// region fivepoints

// FivePoints returns the conic through five points. It fails when the
// conditions do not fix the conic up to a factor, that is when four of the
// points lie on a line.
func FivePoints(p [5]Point) (Conic, error) {
	m := make([][]*big.Rat, 5)
	for i, v := range p {
		m[i] = []*big.Rat{mul(v.X, v.X), mul(v.X, v.Y), mul(v.Y, v.Y), v.X, v.Y, R(1, 1)}
	}
	pivots := reduce(m)
	if len(pivots) < 5 {
		return Conic{}, errors.New("the five points lie on more than one conic")
	}
	free := 5
	for k, col := range pivots {
		if col != k {
			free = k
			break
		}
	}
	// The null vector has the entry 1 at the free column and -m[r][free]
	// at the pivot column of row r.
	c := make([]*big.Rat, 6)
	for k := range c {
		c[k] = R(0, 1)
	}
	c[free] = R(1, 1)
	for r, col := range pivots {
		c[col] = new(big.Rat).Neg(m[r][free])
	}
	return Conic{c[0], c[1], c[2], c[3], c[4], c[5]}, nil
}

// reduce brings m to reduced row echelon form in place and returns the pivot
// column of each nonzero row.
func reduce(m [][]*big.Rat) []int {
	var pivots []int
	row := 0
	for col := 0; col < len(m[0]) && row < len(m); col++ {
		k := row
		for k < len(m) && m[k][col].Sign() == 0 {
			k++
		}
		if k == len(m) {
			continue
		}
		m[row], m[k] = m[k], m[row]
		inv := new(big.Rat).Inv(m[row][col])
		for j := range m[row] {
			m[row][j] = mul(m[row][j], inv)
		}
		for i := range m {
			if i != row && m[i][col].Sign() != 0 {
				f := new(big.Rat).Set(m[i][col])
				for j := range m[i] {
					m[i][j] = sub(m[i][j], mul(f, m[row][j]))
				}
			}
		}
		pivots = append(pivots, col)
		row++
	}
	return pivots
}

// endregion fivepoints

// region meet

// Restrict returns the coefficients of q(p + t v) = alpha t^2 + 2 beta t + gamma.
func Restrict(q Conic, p, v Point) (alpha, beta, gamma *big.Rat) {
	m := q.Matrix()
	ph := []*big.Rat{p.X, p.Y, R(1, 1)}
	vh := []*big.Rat{v.X, v.Y, R(0, 1)}
	form := func(x, y []*big.Rat) *big.Rat {
		s := R(0, 1)
		for i := range 3 {
			for j := range 3 {
				s = add(s, mul(x[i], mul(m[i][j], y[j])))
			}
		}
		return s
	}
	return form(vh, vh), form(ph, vh), form(ph, ph)
}

// Meets returns the number of points where the line p + t v meets q, or -1
// when the whole line lies on q.
func Meets(q Conic, p, v Point) int {
	alpha, beta, gamma := Restrict(q, p, v)
	switch {
	case alpha.Sign() != 0:
		disc := sub(mul(beta, beta), mul(alpha, gamma))
		return disc.Sign() + 1
	case beta.Sign() != 0:
		return 1
	case gamma.Sign() != 0:
		return 0
	}
	return -1
}

// endregion meet

// Invariants returns tr A, det A and det M, where A is the matrix of the
// quadratic part and M the matrix of q. An isometry does not change them.
func Invariants(q Conic) (tr, detA, detM *big.Rat) {
	m := q.Matrix()
	tr = add(m[0][0], m[1][1])
	detA = sub(mul(m[0][0], m[1][1]), mul(m[0][1], m[1][0]))
	detM = R(0, 1)
	for j := range 3 {
		minor := sub(mul(m[1][(j+1)%3], m[2][(j+2)%3]), mul(m[1][(j+2)%3], m[2][(j+1)%3]))
		detM = add(detM, mul(m[0][j], minor))
	}
	return tr, detA, detM
}
