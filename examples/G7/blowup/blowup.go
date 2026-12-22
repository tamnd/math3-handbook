// Package blowup resolves the singular points of plane curves over the
// rational numbers by blow-ups, and computes the geometric genus. It goes with
// Chapter 9 of volume G7, Algebraic Varieties.
package blowup

import (
	"errors"
	"math/big"
)

// Poly is a polynomial in x and y: f[{i, j}] is the coefficient of x^i y^j.
// The coefficients in the map are not 0.
type Poly map[[2]int]*big.Rat

// Lowest is the lowest part of a polynomial at the origin, a form of degree m
// in x and y: l[j] is the coefficient of x^(m-j) y^j.
type Lowest []*big.Rat

// Node is a point of a curve or an infinitely near point. Mult is its
// multiplicity. Near holds the points over it that can be singular.
type Node struct {
	Mult int
	Near []*Node
}

// Form is a form in x, y and z: F[{i, j, k}] is the coefficient of x^i y^j z^k.
type Form map[[3]int]int64

// Point is a point of the projective plane with integer coordinates.
type Point [3]int64

var errRoot = errors.New("blowup: a multiple root of the lowest part is not rational")

// Resolve returns the tree of the infinitely near points of the origin on the
// curve f = 0. The polynomial f is not 0 and has no repeated factors.
func Resolve(f Poly) (*Node, error) {
	// region resolve
	m, low := f.Lowest()
	node := &Node{Mult: m}
	if m <= 1 {
		return node, nil
	}
	roots, err := low.MultipleRoots() // directions y = cx
	if err != nil {
		return nil, err
	}
	for _, c := range roots {
		next, err := Resolve(f.Chart(c, m))
		if err != nil {
			return nil, err
		}
		node.Near = append(node.Near, next)
	}
	if low.VerticalOrder() >= 2 { // the direction x = 0
		next, err := Resolve(f.Swap().Chart(new(big.Rat), m))
		if err != nil {
			return nil, err
		}
		node.Near = append(node.Near, next)
	}
	return node, nil
	// endregion
}

// Delta returns the sum of m(m-1)/2 over the points of the tree.
func (n *Node) Delta() int {
	sum := n.Mult * (n.Mult - 1) / 2
	for _, q := range n.Near {
		sum += q.Delta()
	}
	return sum
}

// Genus returns the geometric genus of the irreducible plane curve F = 0. The
// list holds the singular points of the curve.
func Genus(F Form, singular []Point) (int, error) {
	g := (F.degree() - 1) * (F.degree() - 2) / 2
	for _, p := range singular {
		node, err := Resolve(F.At(p))
		if err != nil {
			return 0, err
		}
		g -= node.Delta()
	}
	return g, nil
}

func (F Form) degree() int {
	for e := range F {
		return e[0] + e[1] + e[2]
	}
	return 0
}

// At returns the equation of the curve F = 0 in an affine plane with the
// origin p. The first coordinate of p that is not 0 becomes 1.
func (F Form) At(p Point) Poly {
	one := 0
	for p[one] == 0 {
		one++
	}
	u, v := (one+1)%3, (one+2)%3
	a, b := big.NewRat(p[u], p[one]), big.NewRat(p[v], p[one])
	f := Poly{}
	for e, c := range F { // c (a + x)^e[u] (b + y)^e[v]
		s, t := binomial(a, e[u]), binomial(b, e[v])
		for i := range s {
			for j := range t {
				d := new(big.Rat).Mul(s[i], t[j])
				f.add(i, j, d.Mul(d, new(big.Rat).SetInt64(c)))
			}
		}
	}
	return f
}

// Lowest returns the multiplicity of the origin and the lowest part of f.
func (f Poly) Lowest() (int, Lowest) {
	m := -1
	for e := range f {
		if m < 0 || e[0]+e[1] < m {
			m = e[0] + e[1]
		}
	}
	low := make(Lowest, m+1)
	for j := range low {
		low[j] = new(big.Rat)
		if c, ok := f[[2]int{m - j, j}]; ok {
			low[j].Set(c)
		}
	}
	return m, low
}

// Chart returns f(x, x(c + v))/x^m as a polynomial in x and v. The
// multiplicity of the origin on f is at least m.
func (f Poly) Chart(c *big.Rat, m int) Poly {
	g := Poly{}
	for e, a := range f {
		for j, b := range binomial(c, e[1]) {
			g.add(e[0]+e[1]-m, j, b.Mul(b, a))
		}
	}
	return g
}

// Swap returns f(y, x).
func (f Poly) Swap() Poly {
	g := Poly{}
	for e, a := range f {
		g[[2]int{e[1], e[0]}] = a
	}
	return g
}

func (f Poly) add(i, j int, c *big.Rat) {
	e := [2]int{i, j}
	sum := new(big.Rat).Set(c)
	if old, ok := f[e]; ok {
		sum.Add(sum, old)
	}
	if sum.Sign() == 0 {
		delete(f, e)
	} else {
		f[e] = sum
	}
}

// binomial returns the coefficients of (c + v)^n.
func binomial(c *big.Rat, n int) []*big.Rat {
	r := []*big.Rat{big.NewRat(1, 1)}
	for range n {
		next := make([]*big.Rat, len(r)+1)
		for i := range next {
			next[i] = new(big.Rat)
			if i < len(r) {
				next[i].Mul(c, r[i])
			}
			if i > 0 {
				next[i].Add(next[i], r[i-1])
			}
		}
		r = next
	}
	return r
}

// VerticalOrder returns the exponent of the factor x in the lowest part.
func (l Lowest) VerticalOrder() int {
	return len(l) - len(trim(l))
}

// MultipleRoots returns the different multiple roots of the polynomial l(1, Y).
// It returns an error if one of them is not rational.
func (l Lowest) MultipleRoots() ([]*big.Rat, error) {
	h := trim(l)
	g := gcd(h, derivative(h)) // the roots of g are the multiple roots of h
	want := len(g) - len(gcd(g, derivative(g)))
	roots, err := rationalRoots(g)
	if err != nil {
		return nil, err
	}
	if len(roots) != want {
		return nil, errRoot
	}
	return roots, nil
}

// The functions below work with polynomials in one variable: h[i] is the
// coefficient of Y^i, and the last coefficient is not 0.

func trim(h []*big.Rat) []*big.Rat {
	for len(h) > 0 && h[len(h)-1].Sign() == 0 {
		h = h[:len(h)-1]
	}
	return h
}

func derivative(h []*big.Rat) []*big.Rat {
	var d []*big.Rat
	for i := 1; i < len(h); i++ {
		d = append(d, new(big.Rat).Mul(big.NewRat(int64(i), 1), h[i]))
	}
	return d
}

// gcd returns a greatest common divisor by the Euclidean algorithm.
func gcd(g, h []*big.Rat) []*big.Rat {
	for len(h) > 0 {
		g, h = h, remainder(g, h)
	}
	return g
}

func remainder(g, h []*big.Rat) []*big.Rat {
	r := make([]*big.Rat, len(g))
	for i := range g {
		r[i] = new(big.Rat).Set(g[i])
	}
	for len(r) >= len(h) {
		q := new(big.Rat).Quo(r[len(r)-1], h[len(h)-1])
		shift := len(r) - len(h)
		for i := range h {
			r[shift+i].Sub(r[shift+i], new(big.Rat).Mul(q, h[i]))
		}
		r = trim(r)
	}
	return r
}

// rationalRoots returns the different rational roots of h. A root a/b in
// lowest terms of a polynomial with integer coefficients has a numerator that
// divides the first coefficient and a denominator that divides the last one.
func rationalRoots(h []*big.Rat) ([]*big.Rat, error) {
	var roots []*big.Rat
	if h[0].Sign() == 0 {
		roots = append(roots, new(big.Rat))
		for h[0].Sign() == 0 {
			h = h[1:]
		}
	}
	common := big.NewInt(1)
	for _, c := range h {
		common.Mul(common, c.Denom())
	}
	scale := new(big.Rat).SetInt(common)
	first, last := new(big.Rat).Mul(scale, h[0]).Num(), new(big.Rat).Mul(scale, h[len(h)-1]).Num()
	if !first.IsInt64() || !last.IsInt64() {
		return nil, errors.New("blowup: the coefficients of the lowest part are too large")
	}
	seen := map[string]bool{}
	for _, a := range divisors(first.Int64()) {
		for _, b := range divisors(last.Int64()) {
			for _, sign := range []int64{1, -1} {
				c := big.NewRat(sign*a, b)
				if !seen[c.String()] && value(h, c).Sign() == 0 {
					roots = append(roots, c)
				}
				seen[c.String()] = true
			}
		}
	}
	return roots, nil
}

func divisors(n int64) []int64 {
	n = max(n, -n)
	var ds []int64
	for d := int64(1); d*d <= n; d++ {
		if n%d == 0 {
			ds = append(ds, d)
			if d*d != n {
				ds = append(ds, n/d)
			}
		}
	}
	return ds
}

func value(h []*big.Rat, c *big.Rat) *big.Rat {
	v := new(big.Rat)
	for i := len(h) - 1; i >= 0; i-- {
		v.Mul(v, c).Add(v, h[i])
	}
	return v
}
