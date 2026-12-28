// Package curves computes the spaces L(nP) and the gaps at the one point P at infinity of plane curves, and it counts
// points of Artin-Schreier curves over finite fields.
package curves

// This file serves G14, Chapter 6, "Riemann-Roch for curves".

// Curve is the smooth projective curve with the affine equation y^A = F(x) over F_P. The degree d of F is prime to A,
// so there is one point P at infinity, and x and y have there poles of the orders A and d.
type Curve struct {
	P, A int
	F    []int // the coefficients of F, the constant first and the last one not 0
}

// Smooth tells if the affine curve is smooth: A is not 0 in F_P, and F has no double root.
func (c Curve) Smooth() bool {
	derivative := make([]int, len(c.F)-1)
	for i := range derivative {
		derivative[i] = (i + 1) * c.F[i+1] % c.P
	}
	return c.A%c.P != 0 && len(gcd(c.P, c.F, derivative)) == 1
}

// Dimension returns the dimension of L(nP). The functions x^i y^j with j < A are a basis of the regular functions on
// the affine curve, and their pole orders Ai + dj at P are all different.
func (c Curve) Dimension(n int) int {
	if n < 0 {
		return 0
	}
	return n + 1 - len(gaps(c.A, len(c.F)-1, n))
}

// Gaps returns the numbers n with L(nP) = L((n-1)P).
func (c Curve) Gaps() []int { return gaps(c.A, len(c.F)-1, c.A*len(c.F)) }

// gaps returns the numbers from 1 to n that are not ai + bj with i, j >= 0.
func gaps(a, b, n int) []int {
	var out []int
	occurs := map[int]bool{0: true}
	for m := 1; m <= n; m++ {
		if occurs[m] = occurs[m-a] || occurs[m-b]; !occurs[m] {
			out = append(out, m)
		}
	}
	return out
}

// region artinschreier

// ArtinSchreier returns the genus of the curve y^p - y = x^m and the exponent d of the different of x at the point P
// over infinity. At P the functions x and y have poles of the orders p and m. The genus is the number of gaps, and d
// is the order of d(1/x) at P.
func ArtinSchreier(p, m int) (genus, d int) {
	genus = len(gaps(p, m, p*m))
	return genus, (2*genus - 2) + 2*p
}

// Points counts the points of the curve y^p + cy = x^m over the field f, with the one point at infinity.
func (f *Field) Points(c, m int) int {
	count := 1
	for x := range f.Order {
		for y := range f.Order {
			if f.Add(f.Power(y, f.P), f.Mul(c, y)) == f.Power(x, m) {
				count++
			}
		}
	}
	return count
}

// endregion
