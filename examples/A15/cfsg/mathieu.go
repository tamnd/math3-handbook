package cfsg

import (
	"github.com/tamnd/math3-handbook/examples/A15/linear"
	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// The twelve points of Section 11.3. The number 0 is the zero of the field
// with nine elements, and k+1 is the power z^k of an element z with
// z^2 = 1 - z. The last three are the added points.
const (
	Inf1 = 9 + iota
	Inf2
	Inf3
)

// plusOne[k] is the number of z^k + 1.
var plusOne = func() (t [8]int) {
	a, b := [8]int{1}, [8]int{} // z^k = a[k] + b[k] z
	for k := 1; k < 8; k++ {
		a[k], b[k] = b[k-1], (a[k-1]+2*b[k-1])%3
	}
	for k := range t {
		for j := range t {
			if a[j] == (a[k]+1)%3 && b[j] == b[k] {
				t[k] = j + 1
			}
		}
	}
	return t
}()

// Add returns the number of the sum of two elements of the field.
func Add(x, y int) int {
	if x == 0 || y == 0 {
		return x + y
	}
	// x + y = y (x/y + 1)
	z := plusOne[(x-y+8)%8]
	if z == 0 {
		return 0
	}
	return (z-1+y-1)%8 + 1
}

// onNine returns the permutation of the twelve points with z^k -> z^{f(k)},
// where 0 and the added points stay fixed.
func onNine(f func(k int) int) perm.Perm {
	p := perm.Identity(12)
	for k := range 8 {
		p[k+1] = (f(k)%8+8)%8 + 1
	}
	return p
}

// exchange returns p after x and y have exchanged their places.
func exchange(p perm.Perm, x, y int) perm.Perm {
	t := perm.Identity(len(p))
	t[x], t[y] = y, x
	return perm.Mul(t, p)
}

// Shift returns the translation by the element with the number c.
func Shift(c int) perm.Perm {
	p := perm.Identity(12)
	for x := range 9 {
		p[x] = Add(x, c)
	}
	return p
}

// Quaternion returns the permutations a and b of Section 11.3.
func Quaternion() (a, b perm.Perm) {
	// region quaternion
	a = onNine(func(k int) int { return k + 2 })   // y -> z^2 y
	b = onNine(func(k int) int { return 3*k + 1 }) // y -> z y^3
	// endregion
	return a, b
}

// SmallChain returns the three steps from nine points to M_10, M_11, M_12.
func SmallChain() []Step {
	a, b := Quaternion()
	// region small
	h1 := exchange(onNine(func(k int) int { return -k }), 0, Inf1)
	h2 := exchange(onNine(func(k int) int { return [8]int{0, 2, 1, 7, 4, 6, 5, 3}[k] }), Inf1, Inf2)
	h3 := exchange(onNine(func(k int) int { return 3 * k }), Inf2, Inf3)
	// endregion
	m9 := []perm.Perm{Shift(1), a, b}
	m10 := append(m9[:3:3], h1)
	m11 := append(m10[:4:4], h2)
	return []Step{
		{Name: "M_10", Gens: m9, G: Shift(3), H: h1, New: Inf1},
		{Name: "M_11", Gens: m10, G: h1, H: h2, New: Inf2},
		{Name: "M_12", Gens: m11, G: h2, H: h3, New: Inf3},
	}
}

// LargeChain returns the three steps from the 21 points of the plane over the
// field with four elements to M_22, M_23, M_24. The points 21, 22, 23 are the
// added ones.
func LargeChain() []Step {
	f := linear.NewField(2, 2)
	points := f.Points(3)
	at := map[[3]int]int{}
	for i, v := range points {
		for c := 1; c < 4; c++ {
			at[[3]int{f.Mul[c][v[0]], f.Mul[c][v[1]], f.Mul[c][v[2]]}] = i
		}
	}
	on := func(g func(l, m, n int) [3]int) perm.Perm {
		p := perm.Identity(24)
		for i, v := range points {
			p[i] = at[g(v[0], v[1], v[2])]
		}
		return p
	}
	sq := func(x int) int { return f.Mul[x][x] }
	const alpha = 2
	x := at[[3]int{1, 0, 0}]
	// region large
	g := on(func(l, m, n int) [3]int { return [3]int{m, l, n} })
	h1 := exchange(on(func(l, m, n int) [3]int { return [3]int{f.Add[sq(l)][f.Mul[m][n]], sq(m), sq(n)} }), x, 21)
	h2 := exchange(on(func(l, m, n int) [3]int { return [3]int{sq(l), sq(m), f.Mul[alpha][sq(n)]} }), 21, 22)
	h3 := exchange(on(func(l, m, n int) [3]int { return [3]int{sq(l), sq(m), sq(n)} }), 22, 23)
	// endregion
	var plane []perm.Perm
	for _, s := range f.OnPoints(f.SL(3)...) {
		p := perm.Identity(24)
		copy(p, s)
		plane = append(plane, p)
	}
	m22 := append(plane[:len(plane):len(plane)], h1)
	m23 := append(m22[:len(m22):len(m22)], h2)
	return []Step{
		{Name: "M_22", Gens: plane, G: g, H: h1, New: 21},
		{Name: "M_23", Gens: m22, G: h1, H: h2, New: 22},
		{Name: "M_24", Gens: m23, G: h2, H: h3, New: 23},
	}
}

// Transitive returns the lengths of the orbits along a chain with the base
// points last, last-1, ...: the largest point first.
func Transitive(gens []perm.Perm, last int) []int {
	n := last + 1
	var out []perm.Perm
	for _, s := range gens {
		p := make(perm.Perm, n)
		for x := range p {
			p[n-1-x] = n - 1 - s[x]
		}
		out = append(out, p)
	}
	return permgroup.New(n, out).Orbits()
}
