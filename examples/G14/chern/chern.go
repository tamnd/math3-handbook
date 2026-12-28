// Package chern computes with Chern classes: symmetric powers of a bundle of rank 2, Grassmannians of lines,
// products of two projective spaces, hypersurfaces, and the multiplicity at the common point of two planes and a third.
package chern

// This file serves G14, Chapter 13, "Chern classes and intersection theory".

// Poly is a polynomial in the Chern classes c_1 and c_2 of a bundle of rank 2. The key {i, j} stands for c_1^i c_2^j.
type Poly map[[2]int]int64

// Mul returns the product p q.
func (p Poly) Mul(q Poly) Poly {
	s := Poly{}
	for m, a := range p {
		for n, b := range q {
			s[[2]int{m[0] + n[0], m[1] + n[1]}] += a * b
		}
	}
	return s
}

// Part returns the part of degree k, where c_i has the degree i. It leaves out coefficients 0.
func (p Poly) Part(k int) Poly {
	s := Poly{}
	for m, a := range p {
		if a != 0 && m[0]+2*m[1] == k {
			s[m] = a
		}
	}
	return s
}

// region sym

// Sym returns the total Chern class of Sym^d E for E of rank 2.
// The roots ua + vb and va + ub with u + v = d come in pairs.
func Sym(d int) Poly {
	c := Poly{{0, 0}: 1}
	for u := 0; 2*u <= d; u++ {
		v := d - u
		f := Poly{{0, 0}: 1, {1, 0}: int64(d), {2, 0}: int64(u * v), {0, 1}: int64((u - v) * (u - v))}
		if u == v {
			f = Poly{{0, 0}: 1, {1, 0}: int64(u)}
		}
		c = c.Mul(f)
	}
	return c
}

// endregion

// Lines returns the degree of p on the Grassmannian Gr(2, n) of lines in P^(n-1), n >= 2, with c_i = c_i(S^dual).
// The class c_2 restricts to Gr(2, n-1), and c_(n-1) of the universal quotient is 0.
func Lines(n int, p Poly) int64 {
	var total int64
	for m, a := range p.Part(2 * (n - 2)) {
		total += a * lines(n, m[0], m[1])
	}
	return total
}

// lines returns the degree of c_1^i c_2^j on Gr(2, n) for i + 2j = 2(n-2).
func lines(n, i, j int) int64 {
	if j > n-2 {
		return 0
	}
	n -= j
	if n == 2 {
		return 1
	}
	// c_1^(n-1) minus the relation h_(n-1) = 0, with h_k = c_1 h_(k-1) - c_2 h_(k-2)
	h0, h1 := Poly{{0, 0}: 1}, Poly{{1, 0}: 1}
	for k := 2; k < n; k++ {
		h := h1.Mul(Poly{{1, 0}: 1})
		for m, a := range h0 {
			h[[2]int{m[0], m[1] + 1}] -= a
		}
		h0, h1 = h1, h
	}
	var total int64
	for m, a := range h1 {
		if m[1] > 0 {
			total -= a * lines(n, m[0]+i-(n-1), m[1])
		}
	}
	return total
}

// Class is an element of Z[g, h]/(g^(n+1), h^(m+1)), the ring of P^n x P^m. The entry [i][j] belongs to g^i h^j.
type Class [][]int64

// NewClass returns the class 0 on P^n x P^m.
func NewClass(n, m int) Class {
	c := make(Class, n+1)
	for i := range c {
		c[i] = make([]int64, m+1)
	}
	return c
}

// Mul returns the product of two classes on the same space.
func (c Class) Mul(d Class) Class {
	s := NewClass(len(c)-1, len(c[0])-1)
	for i := range c {
		for j := range c[i] {
			for k := 0; i+k < len(c); k++ {
				for l := 0; j+l < len(c[i]); l++ {
					s[i+k][j+l] += c[i][j] * d[k][l]
				}
			}
		}
	}
	return s
}

// Degree returns the coefficient of the point.
func (c Class) Degree() int64 { return c[len(c)-1][len(c[0])-1] }

// Tangent returns (1+g)^(n+1) (1+h)^(m+1), the total Chern class of the tangent sheaf of P^n x P^m.
func Tangent(n, m int) Class {
	c := NewClass(n, m)
	for i := range c {
		for j := range c[i] {
			c[i][j] = Binomial(n+1, i) * Binomial(m+1, j)
		}
	}
	return c
}

// Diagonal returns the class of the diagonal of P^n x P^n.
func Diagonal(n int) Class {
	c := NewClass(n, n)
	for i := range c {
		c[i][n-i] = 1
	}
	return c
}

// Binomial returns the number of subsets with k elements of a set with n >= 0 elements.
func Binomial(n, k int) int64 {
	b := int64(1)
	for i := range k {
		b = b * int64(n-i) / int64(i+1)
	}
	return b
}

// Hypersurface returns a_0, ..., a_n with c_i(T_X) = a_i h^i for a smooth hypersurface X of dimension n and degree d.
func Hypersurface(n, d int) []int64 {
	a := make([]int64, n+1)
	for i := range a {
		a[i] = Binomial(n+2, i)
		if i > 0 {
			a[i] -= int64(d) * a[i-1]
		}
	}
	return a
}

// Surface returns K^2, the degree of c_2 and the number (K^2 + c_2)/12 for a smooth surface of degree d in P^3.
func Surface(d int) (k2, c2, chi int64) {
	a := Hypersurface(2, d)
	k2, c2 = int64(d)*a[1]*a[1], int64(d)*a[2]
	return k2, c2, (k2 + c2) / 12
}

// Planes treats the planes x = y = 0 and z = w = 0 in the space of dimension 4 and the plane x = z, y = w.
// It returns the length of the intersection and the alternating sum of the lengths of Tor.
// The second number is the Euler characteristic of the Koszul complex of x - z and y - w, degree by degree.
func Planes() (length, number int) {
	// monomials x^a y^b z^c w^d outside the ideal (xz, xw, yz, yw), by degree
	var dim [6]int
	for a := range 6 {
		for b := range 6 - a {
			for c := range 6 - a - b {
				for d := range 6 - a - b - c {
					if a+b == 0 || c+d == 0 {
						dim[a+b+c+d]++
					}
				}
			}
		}
	}
	at := func(k int) int {
		if k < 0 {
			return 0
		}
		return dim[k]
	}
	for k := range dim {
		number += at(k) - 2*at(k-1) + at(k-2)
	}
	// with z = x and w = y the ideal is (x^2, xy, y^2)
	for a := range 6 {
		for b := range 6 {
			if a+b < 2 {
				length++
			}
		}
	}
	return length, number
}
