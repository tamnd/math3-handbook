// Package radicals solves equations by radicals, as in Chapter 8 of A5. It
// computes the roots of a cubic by Cardano's formula and of a quartic by
// Ferrari's method, in complex floating point, and checks them against the
// roots that Newton's method finds. It forms Lagrange resolvents of numeric
// roots, lists Pythagorean triples from Hilbert's Theorem 90, and computes
// the derived series of a group of permutations, such as the group of the
// maps x -> ax + b of Z/5 and the symmetric groups.
package radicals

import (
	"math"
	"math/cmplx"
	"sort"
)

// Omega is the primitive cube root of unity e^(2 pi i/3).
var Omega = cmplx.Exp(complex(0, 2*math.Pi/3))

// Cbrt returns the principal cube root of z, the one with argument in
// (-pi/3, pi/3].
func Cbrt(z complex128) complex128 {
	if z == 0 {
		return 0
	}
	r, t := cmplx.Polar(z)
	return cmplx.Rect(math.Cbrt(r), t/3)
}

// Cardano returns the three roots of x^3 + px + q.
func Cardano(p, q complex128) [3]complex128 {
	// region cardano
	d := cmplx.Sqrt(q*q/4 + p*p*p/27) // the square root in the formula
	u := Cbrt(-q/2 + d)
	if cmplx.Abs(u) < 1e-12 {
		u = Cbrt(-q/2 - d) // use the other sign when this cube root is 0
	}
	var v complex128
	if u != 0 {
		v = -p / (3 * u) // choose v so that uv = -p/3
	}
	w := Omega
	return [3]complex128{u + v, w*u + w*w*v, w*w*u + w*v}
	// endregion
}

// Cubic returns the roots of x^3 + ax^2 + bx + c, by the shift x = y - a/3
// and Cardano's formula.
func Cubic(a, b, c complex128) [3]complex128 {
	p := b - a*a/3
	q := 2*a*a*a/27 - a*b/3 + c
	r := Cardano(p, q)
	for i := range r {
		r[i] -= a / 3
	}
	return r
}

// Ferrari returns the roots of x^4 + ax^3 + bx^2 + cx + d.
func Ferrari(a, b, c, d complex128) [4]complex128 {
	// the depressed quartic y^4 + py^2 + qy + r, with x = y - a/4
	p := b - 3*a*a/8
	q := a*a*a/8 - a*b/2 + c
	r := -3*a*a*a*a/256 + a*a*b/16 - a*c/4 + d
	// region ferrari
	// the resolvent cubic 8m^3 + 8pm^2 + (2p^2 - 8r)m - q^2 = 0
	ms := Cubic(p, (p*p-4*r)/4, -q*q/8)
	m := ms[0]
	for _, x := range ms[1:] {
		if cmplx.Abs(x) > cmplx.Abs(m) {
			m = x // a root m != 0, the largest one for accuracy
		}
	}
	s := cmplx.Sqrt(2 * m)
	var t complex128 // then y^4 + py^2 + qy + r = (y^2 + p/2 + m)^2 - (sy - t)^2
	if s != 0 {
		t = q / (2 * s)
	} else {
		t = cmplx.Sqrt(p*p/4 - r) // q = 0, a quadratic in y^2
	}
	y := [4]complex128{}
	// y^2 - sy + (p/2 + m + t) = 0 and y^2 + sy + (p/2 + m - t) = 0
	y[0], y[1] = quadratic(-s, p/2+m+t)
	y[2], y[3] = quadratic(s, p/2+m-t)
	// endregion
	for i := range y {
		y[i] -= a / 4
	}
	return y
}

// quadratic returns the roots of y^2 + by + c.
func quadratic(b, c complex128) (complex128, complex128) {
	d := cmplx.Sqrt(b*b - 4*c)
	return (-b + d) / 2, (-b - d) / 2
}

// Eval evaluates c[0] + c[1]x + ... + c[n]x^n at x.
func Eval(c []complex128, x complex128) complex128 {
	var s complex128
	for i := len(c) - 1; i >= 0; i-- {
		s = s*x + c[i]
	}
	return s
}

func derivative(c []complex128) []complex128 {
	d := make([]complex128, len(c)-1)
	for i := 1; i < len(c); i++ {
		d[i-1] = complex(float64(i), 0) * c[i]
	}
	return d
}

func newton(c []complex128, x complex128) complex128 {
	d := derivative(c)
	for range 200 {
		fx, dx := Eval(c, x), Eval(d, x)
		if dx == 0 {
			x += complex(1e-3, 1e-3)
			continue
		}
		step := fx / dx
		x -= step
		if cmplx.Abs(step) < 1e-15*(1+cmplx.Abs(x)) {
			break
		}
	}
	return x
}

// NewtonRoots returns the roots of c[0] + c[1]x + ... + c[n]x^n, found one at
// a time by Newton's method, with deflation, and polished on the original.
func NewtonRoots(c []complex128) []complex128 {
	g := append([]complex128(nil), c...)
	var roots []complex128
	for len(g) > 1 {
		x := newton(g, complex(0.4, 0.9))
		x = newton(c, x)
		roots = append(roots, x)
		// divide g by x - root
		n := len(g) - 1
		h := make([]complex128, n)
		h[n-1] = g[n]
		for i := n - 1; i > 0; i-- {
			h[i-1] = g[i] + x*h[i]
		}
		g = h
	}
	return roots
}

// SameRoots reports whether a and b agree as lists of roots up to order,
// within tol.
func SameRoots(a, b []complex128, tol float64) bool {
	if len(a) != len(b) {
		return false
	}
	used := make([]bool, len(b))
	for _, x := range a {
		ok := false
		for j, y := range b {
			if !used[j] && cmplx.Abs(x-y) < tol {
				used[j], ok = true, true
				break
			}
		}
		if !ok {
			return false
		}
	}
	return true
}

// Resolvent returns the Lagrange resolvent r_0 + z r_1 + ... + z^(n-1) r_(n-1)
// of the roots r in the given order.
func Resolvent(r []complex128, z complex128) complex128 {
	// region resolvent
	var s complex128
	zk := complex(1, 0)
	for _, x := range r {
		s += zk * x // the weight z^k on the k-th root
		zk *= z
	}
	return s
	// endregion
}

// Pythagorean returns the triple (m^2 - n^2, 2mn, m^2 + n^2) that comes from
// beta = m + ni in Hilbert's Theorem 90: sigma(beta)/beta = (a - bi)/c.
func Pythagorean(m, n int) (a, b, c int) {
	return m*m - n*n, 2 * m * n, m*m + n*n
}

// Perm is a permutation of {0, ..., n-1}, as the list of images.
type Perm []int

func (p Perm) key() string {
	b := make([]byte, len(p))
	for i, x := range p {
		b[i] = byte(x)
	}
	return string(b)
}

// Mul returns the composite p after q.
func (p Perm) Mul(q Perm) Perm {
	r := make(Perm, len(p))
	for i := range q {
		r[i] = p[q[i]]
	}
	return r
}

// Inv returns the inverse of p.
func (p Perm) Inv() Perm {
	r := make(Perm, len(p))
	for i, x := range p {
		r[x] = i
	}
	return r
}

// Generate returns the group generated by gens, as a list of permutations.
func Generate(n int, gens []Perm) []Perm {
	id := make(Perm, n)
	for i := range id {
		id[i] = i
	}
	seen := map[string]bool{id.key(): true}
	group := []Perm{id}
	for i := 0; i < len(group); i++ {
		for _, g := range gens {
			h := g.Mul(group[i])
			if !seen[h.key()] {
				seen[h.key()] = true
				group = append(group, h)
			}
		}
	}
	return group
}

// Commutator returns the subgroup generated by the commutators of g.
func Commutator(n int, g []Perm) []Perm {
	seen := map[string]bool{}
	var gens []Perm
	for _, a := range g {
		for _, b := range g {
			c := a.Mul(b).Mul(a.Inv()).Mul(b.Inv())
			if !seen[c.key()] {
				seen[c.key()] = true
				gens = append(gens, c)
			}
		}
	}
	return Generate(n, gens)
}

// DerivedSeries returns the orders of G, its commutator subgroup, the commutator
// subgroup of that, and so on, until the group stops
// shrinking. G is solvable exactly when the last order is 1.
func DerivedSeries(n int, gens []Perm) []int {
	g := Generate(n, gens)
	orders := []int{len(g)}
	for len(g) > 1 {
		h := Commutator(n, g)
		if len(h) == len(g) {
			break
		}
		g = h
		orders = append(orders, len(g))
	}
	return orders
}

// Affine returns generators of the group of the maps x -> ax + b of Z/n with
// a a unit, as permutations of {0, ..., n-1}.
func Affine(n int) []Perm {
	var gens []Perm
	t := make(Perm, n)
	for x := range t {
		t[x] = (x + 1) % n
	}
	gens = append(gens, t)
	for a := 2; a < n; a++ {
		if gcd(a, n) == 1 {
			m := make(Perm, n)
			for x := range m {
				m[x] = a * x % n
			}
			gens = append(gens, m)
		}
	}
	return gens
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Symmetric returns generators of the symmetric group on n letters.
func Symmetric(n int) []Perm {
	s := make(Perm, n)
	c := make(Perm, n)
	for i := range s {
		s[i], c[i] = i, (i+1)%n
	}
	s[0], s[1] = 1, 0
	return []Perm{s, c}
}

// SortReal sorts the real parts of the roots, for printing.
func SortReal(r []complex128) []float64 {
	x := make([]float64, len(r))
	for i, z := range r {
		x[i] = real(z)
	}
	sort.Float64s(x)
	return x
}
