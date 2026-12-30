// Package curves has the programs of G27 Chapter 1. It computes the maps, the cells, the corner values and the
// inverse of Hilbert's curve, its exact values at times with repeating base 4 digits, the cells and the values of
// Peano's curve, and the labels of Sperner's lemma on a triangle cut into small triangles.
package curves

import "math/big"

// region affine

// Affine is the map (x, y) -> (A x + B y + E, C x + D y + F) of the plane, with rational coefficients.
type Affine struct{ A, B, C, D, E, F *big.Rat }

// Point is a point of the plane with rational coordinates.
type Point struct{ X, Y *big.Rat }

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func add(a, b *big.Rat) *big.Rat { return new(big.Rat).Add(a, b) }

func mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }

// Compose returns the map f after g, that is p -> f(g(p)).
func Compose(f, g Affine) Affine {
	return Affine{
		A: add(mul(f.A, g.A), mul(f.B, g.C)),
		B: add(mul(f.A, g.B), mul(f.B, g.D)),
		C: add(mul(f.C, g.A), mul(f.D, g.C)),
		D: add(mul(f.C, g.B), mul(f.D, g.D)),
		E: add(add(mul(f.A, g.E), mul(f.B, g.F)), f.E),
		F: add(add(mul(f.C, g.E), mul(f.D, g.F)), f.F),
	}
}

// Apply returns f(p).
func Apply(f Affine, p Point) Point {
	return Point{add(add(mul(f.A, p.X), mul(f.B, p.Y)), f.E), add(add(mul(f.C, p.X), mul(f.D, p.Y)), f.F)}
}

// Fixed returns the fixed point of a map f whose linear part has no eigenvalue 1.
func Fixed(f Affine) Point {
	one := rat(1, 1)
	a := new(big.Rat).Sub(one, f.A)
	d := new(big.Rat).Sub(one, f.D)
	det := new(big.Rat).Sub(mul(a, d), mul(f.B, f.C))
	x := add(mul(f.E, d), mul(f.B, f.F))
	y := add(mul(a, f.F), mul(f.C, f.E))
	return Point{x.Quo(x, det), y.Quo(y, det)}
}

// endregion

// region hilbert

// HilbertMap returns the map w_i of Section 1.2: w_0(x, y) = (y/2, x/2), w_1(x, y) = (x/2, y/2 + 1/2),
// w_2(x, y) = (x/2 + 1/2, y/2 + 1/2) and w_3(x, y) = (1 - y/2, 1/2 - x/2).
func HilbertMap(i int) Affine {
	switch i {
	case 0:
		return Affine{rat(0, 1), rat(1, 2), rat(1, 2), rat(0, 1), rat(0, 1), rat(0, 1)}
	case 1:
		return Affine{rat(1, 2), rat(0, 1), rat(0, 1), rat(1, 2), rat(0, 1), rat(1, 2)}
	case 2:
		return Affine{rat(1, 2), rat(0, 1), rat(0, 1), rat(1, 2), rat(1, 2), rat(1, 2)}
	case 3:
		return Affine{rat(0, 1), rat(-1, 2), rat(-1, 2), rat(0, 1), rat(1, 1), rat(1, 2)}
	}
	panic("curves: a base 4 digit is 0, 1, 2 or 3")
}

// HilbertWord returns S_w = w_{i_1} after w_{i_2} after ... after w_{i_n} for the word w = i_1 ... i_n.
func HilbertWord(w []int) Affine {
	s := Affine{rat(1, 1), rat(0, 1), rat(0, 1), rat(1, 1), rat(0, 1), rat(0, 1)}
	for _, i := range w {
		s = Compose(s, HilbertMap(i))
	}
	return s
}

// Base4 returns the number with the base 4 digits 0.u v v v ..., where the block v repeats; an empty v means 0.
func Base4(u, v []int) *big.Rat {
	t, scale := rat(0, 1), rat(1, 1)
	for _, d := range u {
		scale.Quo(scale, rat(4, 1))
		t.Add(t, mul(scale, rat(int64(d), 1)))
	}
	if len(v) == 0 {
		return t
	}
	p, q := int64(0), int64(1)
	for _, d := range v {
		p, q = 4*p+int64(d), 4*q
	}
	return t.Add(t, mul(scale, rat(p, q-1)))
}

// HilbertAt returns H(t) for t = 0.u v v v ... in base 4. By H(J_w) = S_w(H(I)) the value is S_u(p), where p is
// the fixed point of S_v. An empty v means the digits 0 0 0 ..., and then the value is S_u(H(0)) = S_u(0, 0).
func HilbertAt(u, v []int) Point {
	p := Point{rat(0, 1), rat(0, 1)}
	if len(v) > 0 {
		p = Fixed(HilbertWord(v))
	}
	return Apply(HilbertWord(u), p)
}

func hilbertFloat(i int, x, y float64) (float64, float64) {
	switch i {
	case 0:
		return y / 2, x / 2
	case 1:
		return x / 2, y/2 + 0.5
	case 2:
		return x/2 + 0.5, y/2 + 0.5
	}
	return 1 - y/2, 0.5 - x/2
}

// digits returns the n digits of k in base b, the first digit first.
func digits(k, n, b int) []int {
	d := make([]int, n)
	for j := n - 1; j >= 0; j-- {
		d[j] = k % b
		k /= b
	}
	return d
}

func hilbertImage(k, n int, x, y float64) (float64, float64) {
	d := digits(k, n, 4)
	for j := n - 1; j >= 0; j-- {
		x, y = hilbertFloat(d[j], x, y)
	}
	return x, y
}

// HilbertValue returns H(k / 4^n) for 0 <= k <= 4^n. The values are dyadic, so float64 holds them exactly.
func HilbertValue(k, n int) (float64, float64) {
	if k == 1<<(2*n) {
		return 1, 0
	}
	return hilbertImage(k, n, 0, 0)
}

// HilbertCentre returns the centre of the cell Q_w, where w is the word of the n base 4 digits of k.
func HilbertCentre(k, n int) (float64, float64) { return hilbertImage(k, n, 0.5, 0.5) }

// HilbertCell returns the grid square of Q_w: the numbers a and b with Q_w = [a, a+1] x [b, b+1] / 2^n.
func HilbertCell(k, n int) (int, int) {
	x, y := HilbertCentre(k, n)
	s := float64(int(1) << n)
	return int(x * s), int(y * s)
}

// HilbertIndex is the inverse of HilbertCell: the k with HilbertCell(k, n) = (a, b). The first digit is the
// quadrant of the square, and the inverse of the map of that quadrant gives a square of level n - 1.
func HilbertIndex(n, a, b int) int {
	if n == 0 {
		return 0
	}
	h := 1 << (n - 1)
	var d, a1, b1 int
	switch {
	case a < h && b < h:
		d, a1, b1 = 0, b, a
	case a < h:
		d, a1, b1 = 1, a, b-h
	case b >= h:
		d, a1, b1 = 2, a-h, b-h
	default:
		d, a1, b1 = 3, h-1-b, 2*h-1-a
	}
	return d*(1<<(2*(n-1))) + HilbertIndex(n-1, a1, b1)
}

// PolygonAt returns the point at time t of the n-th polygon of centres: it is the centre c_k of the k-th cell at the
// time (k + 1/2) / 4^n, it is linear between these times, and it is constant before the first and after the last.
func PolygonAt(n int, t float64) (float64, float64) {
	m := 1 << (2 * n)
	s := t*float64(m) - 0.5
	if s <= 0 {
		return HilbertCentre(0, n)
	}
	if s >= float64(m-1) {
		return HilbertCentre(m-1, n)
	}
	k := int(s)
	f := s - float64(k)
	x0, y0 := HilbertCentre(k, n)
	x1, y1 := HilbertCentre(k+1, n)
	return x0 + f*(x1-x0), y0 + f*(y1-y0)
}

// endregion

// region peano

// PeanoCell returns the square [a, a+1] x [b, b+1] / 3^n of the k-th time interval of length 9^{-n} of Peano's
// curve. With t_1 ... t_{2n} the base 3 digits of k and k(d) = 2 - d, the digits of a and b are
// a_j = k^{t_2 + t_4 + ... + t_{2j-2}}(t_{2j-1}) and b_j = k^{t_1 + t_3 + ... + t_{2j-1}}(t_{2j}).
func PeanoCell(k, n int) (int, int) {
	t := digits(k, 2*n, 3)
	a, b, even, odd := 0, 0, 0, 0
	for j := 0; j < n; j++ {
		x := t[2*j]
		if even%2 == 1 {
			x = 2 - x
		}
		odd += t[2*j]
		y := t[2*j+1]
		if odd%2 == 1 {
			y = 2 - y
		}
		even += t[2*j+1]
		a, b = 3*a+x, 3*b+y
	}
	return a, b
}

// PeanoValue returns P(k / 9^n) for 0 <= k <= 9^n. After the digits of k all digits t are 0, and k^s(0) is 0 or 2
// as s is even or odd, so the tail of each coordinate is 0 0 0 ... or 2 2 2 ..., which adds 0 or 3^{-n}.
func PeanoValue(k, n int) (float64, float64) {
	m := 1
	for j := 0; j < 2*n; j++ {
		m *= 3
	}
	if k == m {
		return 1, 1
	}
	t := digits(k, 2*n, 3)
	a, b := PeanoCell(k, n)
	even, odd := 0, 0
	for j := 0; j < n; j++ {
		odd += t[2*j]
		even += t[2*j+1]
	}
	s := 1.0
	for j := 0; j < n; j++ {
		s *= 3
	}
	x, y := float64(a)/s, float64(b)/s
	if even%2 == 1 {
		x += 1 / s
	}
	if odd%2 == 1 {
		y += 1 / s
	}
	return x, y
}

// endregion

// region sperner

// A vertex of the triangle of side N is a pair (i, j) with i, j >= 0 and i + j <= N. Its barycentric coordinates
// are (i, j, N - i - j) / N, and the label c is allowed at it when coordinate c is positive.

// Allowed returns the labels allowed at the vertex (i, j) of the triangle of side N.
func Allowed(N, i, j int) []int {
	var out []int
	for c, v := range []int{i, j, N - i - j} {
		if v > 0 {
			out = append(out, c)
		}
	}
	return out
}

// Triangles returns the N^2 small triangles of the triangle of side N: the upward ones (i, j), (i+1, j), (i, j+1)
// and the downward ones (i+1, j), (i, j+1), (i+1, j+1).
func Triangles(N int) [][3][2]int {
	var out [][3][2]int
	for i := 0; i < N; i++ {
		for j := 0; i+j < N; j++ {
			out = append(out, [3][2]int{{i, j}, {i + 1, j}, {i, j + 1}})
			if i+j < N-1 {
				out = append(out, [3][2]int{{i + 1, j}, {i, j + 1}, {i + 1, j + 1}})
			}
		}
	}
	return out
}

// FullyLabelled counts the small triangles whose three labels are 0, 1 and 2.
func FullyLabelled(tris [][3][2]int, label func(v [2]int) int) int {
	n := 0
	for _, tr := range tris {
		var seen [3]bool
		for _, v := range tr {
			seen[label(v)] = true
		}
		if seen[0] && seen[1] && seen[2] {
			n++
		}
	}
	return n
}

// Doors counts the edges of the small triangle tr whose two labels are 0 and 1.
func Doors(tr [3][2]int, label func(v [2]int) int) int {
	n := 0
	for e := 0; e < 3; e++ {
		a, b := label(tr[e]), label(tr[(e+1)%3])
		if a+b == 1 && a*b == 0 {
			n++
		}
	}
	return n
}

// endregion
