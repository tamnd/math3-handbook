package propertyt

import (
	"math"
	"math/big"
)

// Group is a finite group with the elements 0, ..., n-1, where 0 is the
// neutral element.
type Group struct {
	Mul [][]int
	Inv []int
	Len []int // the word length for the generators S
	S   []int
}

// Metacyclic returns the group of the 21 maps x -> cx + d mod 7 with
// c = 1, 2, 4. The generators are a(x) = x + 1, t(x) = 2x and the inverses.
func Metacyclic() *Group {
	power := []int{1, 2, 4}
	const n = 21
	number := func(c, d int) int {
		for i, x := range power {
			if x == c {
				return 7*i + d
			}
		}
		panic("not in the group")
	}
	g := &Group{Inv: make([]int, n), Len: make([]int, n)}
	for x := range n {
		row := make([]int, n)
		for y := range n {
			c, d := power[x/7], x%7
			row[y] = number(c*power[y/7]%7, (c*(y%7)+d)%7)
			if row[y] == 0 {
				g.Inv[x] = y
			}
		}
		g.Mul = append(g.Mul, row)
	}
	a, t := number(1, 1), number(2, 0)
	g.S = []int{a, g.Inv[a], t, g.Inv[t]}
	g.setLengths()
	return g
}

func (g *Group) setLengths() {
	for i := range g.Len {
		g.Len[i] = -1
	}
	g.Len[0] = 0
	queue := []int{0}
	for len(queue) > 0 {
		x := queue[0]
		queue = queue[1:]
		for _, s := range g.S {
			if y := g.Mul[x][s]; g.Len[y] < 0 {
				g.Len[y] = g.Len[x] + 1
				queue = append(queue, y)
			}
		}
	}
}

// Element is an element of the group ring with rational coefficients.
type Element []*big.Rat

func (g *Group) zero() Element {
	e := make(Element, len(g.Inv))
	for i := range e {
		e[i] = new(big.Rat)
	}
	return e
}

// Laplacian returns |S| minus the sum of the elements of S.
func (g *Group) Laplacian() Element {
	e := g.zero()
	for _, s := range g.S {
		e[0].Add(e[0], big.NewRat(1, 1))
		e[s].Sub(e[s], big.NewRat(1, 1))
	}
	return e
}

// Product returns the product of x and y in the group ring.
func (g *Group) Product(x, y Element) Element {
	e := g.zero()
	for i := range x {
		for j := range y {
			if x[i].Sign() != 0 && y[j].Sign() != 0 {
				k := g.Mul[i][j]
				e[k].Add(e[k], new(big.Rat).Mul(x[i], y[j]))
			}
		}
	}
	return e
}

// Combine returns x + c y.
func Combine(x Element, c *big.Rat, y Element) Element {
	e := make(Element, len(x))
	for i := range e {
		e[i] = new(big.Rat).Mul(c, y[i])
		e[i].Add(e[i], x[i])
	}
	return e
}

// Matrix returns the matrix of the multiplication by x from the left. It is
// symmetric if the coefficients of h and h^-1 in x are equal.
func (g *Group) Matrix(x Element) [][]float64 {
	m := newMatrix(len(x))
	for i := range x {
		c, _ := x[i].Float64()
		for j := range x {
			m[g.Mul[i][j]][j] += c
		}
	}
	return m
}

// SquareRoot returns the coefficients of the positive square root of the
// positive element x, in floating point numbers.
func (g *Group) SquareRoot(x Element) []float64 {
	values, vectors := Eigen(g.Matrix(x))
	r := make([]float64, len(x))
	for k, v := range vectors {
		if values[k] > 0 {
			for i := range r {
				r[i] += math.Sqrt(values[k]) * v[i] * v[0]
			}
		}
	}
	return r
}

// region squares
// Certificate takes a floating point candidate q for the square root of
// D^2 - eps D, where D is the Laplacian. It rounds q to an element r with
// denominator d, and returns r and a number e such that D^2 - e D is a sum of
// squares. All steps after the rounding are exact.
func (g *Group) Certificate(eps *big.Rat, q []float64, d int64) (Element, *big.Rat) {
	r, sum := g.zero(), new(big.Rat)
	for x, y := range g.Inv {
		r[x] = big.NewRat(int64(math.Round((q[x]+q[y])/2*float64(d))), d)
		sum.Add(sum, r[x])
	}
	r[0].Sub(r[0], sum) // now the sum of the coefficients is 0

	lap, minus := g.Laplacian(), big.NewRat(-1, 1)
	c := Combine(g.Product(lap, lap), new(big.Rat).Neg(eps), lap)
	b := Combine(c, minus, g.Product(r, r)) // the residual
	loss := new(big.Rat)
	for x := range b {
		n := big.NewRat(int64(g.Len[x]*g.Len[x]), 1)
		loss.Add(loss, n.Mul(n, new(big.Rat).Abs(b[x])))
	}
	return r, new(big.Rat).Sub(eps, loss)
}

// endregion

// Definite says whether a symmetric rational matrix is positive semidefinite,
// by exact elimination.
func Definite(m [][]*big.Rat) bool {
	n := len(m)
	a := make([][]*big.Rat, n)
	for i := range a {
		for j := range n {
			a[i] = append(a[i], new(big.Rat).Set(m[i][j]))
		}
	}
	for k := range n {
		if a[k][k].Sign() < 0 {
			return false
		}
		if a[k][k].Sign() == 0 {
			for j := k; j < n; j++ {
				if a[k][j].Sign() != 0 {
					return false
				}
			}
			continue
		}
		for i := k + 1; i < n; i++ {
			c := new(big.Rat).Quo(a[i][k], a[k][k])
			for j := k; j < n; j++ {
				a[i][j].Sub(a[i][j], new(big.Rat).Mul(c, a[k][j]))
			}
		}
	}
	return true
}

// LinkForm returns the matrix of the quadratic form
// sum over the edges of (f(s) - f(t))^2 - lambda (sum n(s) f(s)^2 - N m^2),
// where m is the weighted mean of f and N the sum of the n(s).
func LinkForm(w [][]float64, lambda *big.Rat) [][]*big.Rat {
	size, total := len(w), 0.0
	n := make([]float64, size)
	for a := range w {
		for _, x := range w[a] {
			n[a] += x
			total += x
		}
	}
	rat := func(x float64) *big.Rat { return new(big.Rat).SetFloat64(x) }
	q := make([][]*big.Rat, size)
	for a := range q {
		for b := range size {
			e := new(big.Rat).Quo(rat(n[a]*n[b]), rat(total))
			if a == b {
				e.Sub(e, rat(n[a]))
			}
			e.Mul(e, lambda)
			if a == b {
				e.Add(e, rat(n[a]))
			}
			q[a] = append(q[a], e.Sub(e, rat(w[a][b])))
		}
	}
	return q
}
