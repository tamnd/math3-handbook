// Package curves computes with plane curves over the field of p elements: the
// multiplicity of a point, its lowest part, and the type of a double point. It
// goes with Chapter 6 of volume G7, Algebraic Varieties.
package curves

// Poly is a polynomial in x and y: c[i][j] is the coefficient of x^i y^j.
type Poly [][]int

// Multiplicity returns the multiplicity m of the point (a, b) on f and the
// coefficients of the lowest part there. The polynomial f is not 0, and p is a
// prime.
func Multiplicity(f Poly, a, b, p int) (int, []int) {
	// region multiplicity
	g := f.Shift(a, b, p) // f(a + x, b + y)
	for m := 0; ; m++ {
		low := make([]int, m+1) // low[i] is the coefficient of x^i y^(m-i)
		found := false
		for i := range low {
			low[i] = g.at(i, m-i)
			found = found || low[i] != 0
		}
		if found {
			return m, low
		}
	}
	// endregion
}

// DoubleType returns n if the origin is a double point of type A_n on f with
// n+1 < prec. Otherwise it returns 0. The origin has multiplicity 2 on f, the
// coefficient of y^2 is not 0, and p is an odd prime. If the coefficient of
// y^2 is 0, use Shear first.
func DoubleType(f Poly, prec, p int) int {
	// region type
	half := inverse(2*f.at(0, 2), p) // f has a term c y^2 with c != 0
	fy := f.derivativeY(p)
	a := make([]int, prec) // the power series a(x) modulo x^prec
	for range prec {
		for i, c := range fy.series(a, p) { // the coefficients of f_y(x, a(x))
			a[i] = mod(a[i]-half*c, p)
		}
	}
	for i, c := range f.series(a, p) { // the coefficients of f(x, a(x))
		if c != 0 {
			return i - 1
		}
	}
	return 0
	// endregion
}

// Shift returns f(a + x, b + y).
func (f Poly) Shift(a, b, p int) Poly {
	return f.substitute(Poly{{a}, {1}}, Poly{{b, 1}}, p)
}

// Shear returns f(x + ty, y).
func (f Poly) Shear(t, p int) Poly {
	return f.substitute(Poly{{0, t}, {1}}, Poly{{0, 1}}, p)
}

// substitute returns f(u, v), by Horner's rule in both variables.
func (f Poly) substitute(u, v Poly, p int) Poly {
	r := Poly{}
	for i := len(f) - 1; i >= 0; i-- {
		row := Poly{}
		for j := len(f[i]) - 1; j >= 0; j-- {
			row = row.times(v, p).plus(Poly{{f[i][j]}}, p)
		}
		r = r.times(u, p).plus(row, p)
	}
	return r
}

func (f Poly) at(i, j int) int {
	if i < len(f) && j < len(f[i]) {
		return f[i][j]
	}
	return 0
}

func (f Poly) plus(g Poly, p int) Poly {
	r := make(Poly, max(len(f), len(g)))
	for i := range r {
		n := 0
		if i < len(f) {
			n = len(f[i])
		}
		if i < len(g) {
			n = max(n, len(g[i]))
		}
		r[i] = make([]int, n)
		for j := range r[i] {
			r[i][j] = mod(f.at(i, j)+g.at(i, j), p)
		}
	}
	return r
}

func (f Poly) times(g Poly, p int) Poly {
	r := Poly{}
	for i := range f {
		for j, c := range f[i] {
			if c == 0 {
				continue
			}
			part := make(Poly, i+len(g))
			for k := range g {
				part[i+k] = make([]int, j+len(g[k]))
				for l, d := range g[k] {
					part[i+k][j+l] = mod(c*d, p)
				}
			}
			r = r.plus(part, p)
		}
	}
	return r
}

func (f Poly) derivativeY(p int) Poly {
	r := make(Poly, len(f))
	for i := range f {
		for j := 1; j < len(f[i]); j++ {
			r[i] = append(r[i], mod(j*f[i][j], p))
		}
	}
	return r
}

// series returns f(x, a(x)) modulo x^len(a).
func (f Poly) series(a []int, p int) []int {
	sum := make([]int, len(a))
	power := make([]int, len(a)) // a(x)^j
	power[0] = 1
	width := 0
	for _, row := range f {
		width = max(width, len(row))
	}
	for j := range width {
		for i := range f {
			for k := 0; i+k < len(a); k++ {
				sum[i+k] = mod(sum[i+k]+f.at(i, j)*power[k], p)
			}
		}
		next := make([]int, len(a))
		for k, c := range power {
			for l := 0; k+l < len(a); l++ {
				next[k+l] = mod(next[k+l]+c*a[l], p)
			}
		}
		power = next
	}
	return sum
}

func mod(a, p int) int { return ((a % p) + p) % p }

// inverse returns the inverse of a modulo the prime p, as a^(p-2).
func inverse(a, p int) int {
	r := 1
	for range p - 2 {
		r = mod(r*mod(a, p), p)
	}
	return r
}
