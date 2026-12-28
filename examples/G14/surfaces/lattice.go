// Package surfaces computes with the intersection form of a surface: the quadric, the plane with some points blown up,
// surfaces in projective space, and the lines on a cubic surface as classes. It also counts points on curves over a
// finite field.
package surfaces

// This file serves G14, Chapter 7, "Riemann-Roch for surfaces".

// Surface is a surface with a basis of its divisor classes. Form is the matrix of the intersection numbers, K is the
// canonical class, and Chi is the Euler characteristic of the structure sheaf.
type Surface struct {
	Form [][]int
	K    []int
	Chi  int
}

// Quadric returns the product of two projective lines with the classes of the two fibres.
func Quadric() Surface {
	return Surface{[][]int{{0, 1}, {1, 0}}, []int{-2, -2}, 1}
}

// Plane returns the projective plane with r points blown up. The basis is the class of a line and the r curves E_i.
func Plane(r int) Surface {
	s := Surface{[][]int{{1}}, []int{-3}, 1}
	for range r {
		s = s.BlowUp()
	}
	return s
}

// Space returns the lattice spanned by a plane section of a smooth surface of degree d in projective space.
func Space(d int) Surface {
	return Surface{[][]int{{d}}, []int{d - 4}, 1 + (d-1)*(d-2)*(d-3)/6}
}

// BlowUp returns the blow-up in a point. The new curve E is the last basis element.
func (s Surface) BlowUp() Surface {
	n := len(s.K)
	form := make([][]int, n+1)
	for i := range s.Form {
		form[i] = append(append([]int{}, s.Form[i]...), 0)
	}
	form[n] = make([]int, n+1)
	form[n][n] = -1
	return Surface{form, append(append([]int{}, s.K...), 1), s.Chi}
}

// Dot returns the intersection number of two classes.
func (s Surface) Dot(c, d []int) int {
	sum := 0
	for i := range c {
		for j := range d {
			sum += c[i] * s.Form[i][j] * d[j]
		}
	}
	return sum
}

// Euler returns the Euler characteristic of the invertible sheaf of the class d, by the theorem of Riemann and Roch.
func (s Surface) Euler(d []int) int {
	return (s.Dot(d, d)-s.Dot(d, s.K))/2 + s.Chi
}

// Genus returns the arithmetic genus of an effective divisor of the class c, by the adjunction formula.
func (s Surface) Genus(c []int) int {
	return (s.Dot(c, c)+s.Dot(c, s.K))/2 + 1
}

// Hodge returns the alternating sum of the Hodge numbers, by Noether's formula.
func (s Surface) Hodge() int {
	return 12*s.Chi - s.Dot(s.K, s.K)
}

// Classes returns the classes D on the plane with r <= 8 points blown up that have the given values D^2 and K.D. The
// coefficient of the line runs from -bound to bound. For the others the sum and the sum of the squares are known, and
// the search stops when the sum of the squares is too large.
func Classes(r, square, canonical, bound int) [][]int {
	var out [][]int
	d := make([]int, r+1)
	var search func(i, sum, squares int)
	search = func(i, sum, squares int) {
		if i > r {
			if sum == 0 && squares == 0 {
				out = append(out, append([]int{}, d...))
			}
			return
		}
		for b := 0; b*b <= squares; b++ {
			for _, v := range []int{b, -b} {
				d[i] = v
				search(i+1, sum-v, squares-b*b)
				if b == 0 {
					break
				}
			}
		}
	}
	for a := -bound; a <= bound; a++ {
		d[0] = a
		search(1, -3*a-canonical, a*a-square) // D = aL + sum of d[i]E_i has K.D = -3a - sum of d[i]
	}
	return out
}
