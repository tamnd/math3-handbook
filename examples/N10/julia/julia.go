// Package julia computes with the quadratic maps f(z) = z^2 + c of the
// complex plane (N10 Chapter 13). Escape gives the escape time of a point
// with the escape radius R = max(2, |c|), and Grid draws it on a grid
// (alg:jul-escape). InM tests the critical orbit for the Mandelbrot set, and
// Area estimates the area of M by counting the cells of a grid. Inverse
// iterates the inverse branches +-sqrt(z - c) with a random choice of branch
// (alg:jul-inverse). Centre finds the parameters c for which 0 is periodic,
// Cycle the periodic points of z^2 + c, and NewtonRoot follows Newton's
// method for z^3 - 1.
package julia

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
)

// Radius returns the escape radius max(2, |c|).
func Radius(c complex128) float64 { return math.Max(2, cmplx.Abs(c)) }

// Escape returns the first n in 1..nmax with |f^n(z)| > R for f(z) = z^2 + c
// and R = Radius(c), and true; or nmax and false if the orbit stays in the
// disc of radius R for nmax steps.
func Escape(c, z complex128, nmax int) (int, bool) {
	// region escape
	R2 := Radius(c) * Radius(c)
	for n := 1; n <= nmax; n++ {
		z = z*z + c
		if real(z)*real(z)+imag(z)*imag(z) > R2 {
			return n, true
		}
	}
	return nmax, false
	// endregion
}

// Grid returns the escape times of the ny by nx grid of points x + iy with
// x from x0 to x1 and y from y0 to y1, row by row from y0; a point that does
// not escape in nmax steps gets 0.
func Grid(c complex128, x0, x1, y0, y1 float64, nx, ny, nmax int) [][]int {
	out := make([][]int, ny)
	for j := range out {
		out[j] = make([]int, nx)
		y := y0 + (y1-y0)*float64(j)/float64(ny-1)
		for i := range out[j] {
			x := x0 + (x1-x0)*float64(i)/float64(nx-1)
			if n, esc := Escape(c, complex(x, y), nmax); esc {
				out[j][i] = n
			}
		}
	}
	return out
}

// InM reports whether |f_c^n(0)| <= 2 for n = 1..nmax, the test of
// thm:jul-mandelbrot-disc cut off after nmax steps.
func InM(c complex128, nmax int) bool {
	if cmplx.Abs(c) > 2 {
		return false
	}
	_, esc := Escape(c, 0, nmax)
	return !esc
}

// InCardioidOrDisc reports whether c lies in the main cardioid or in the disc
// |c + 1| < 1/4, where z^2 + c has an attracting fixed point or 2-cycle.
func InCardioidOrDisc(c complex128) bool {
	if cmplx.Abs(c+1) < 0.25 {
		return true
	}
	// c = l/2 - l^2/4 gives l = 1 - sqrt(1 - 4c), the multiplier of the
	// fixed point (1 - sqrt(1 - 4c))/2
	return cmplx.Abs(1-cmplx.Sqrt(1-4*c)) < 1
}

// Area counts the cells of side h of the rectangle [-2, 1/2] x [0, 5/4]
// whose centres c pass InM(c, nmax), and returns twice their area (M is
// symmetric about the real axis), together with twice the area of the cells
// that differ from one of their four neighbours, a measure of the error.
func Area(h float64, nmax int) (area, border float64) {
	nx, ny := int(math.Round(2.5/h)), int(math.Round(1.25/h))
	in := make([][]bool, ny)
	for j := range in {
		in[j] = make([]bool, nx)
		for i := range in[j] {
			c := complex(-2+(float64(i)+0.5)*h, (float64(j)+0.5)*h)
			in[j][i] = InCardioidOrDisc(c) || InM(c, nmax)
		}
	}
	var nin, nb int
	for j := range in {
		for i := range in[j] {
			if in[j][i] {
				nin++
			}
			for _, d := range [][2]int{{0, 1}, {0, -1}, {1, 0}, {-1, 0}} {
				jj, ii := j+d[0], i+d[1]
				if jj >= 0 && jj < ny && ii >= 0 && ii < nx && in[jj][ii] != in[j][i] {
					nb++
					break
				}
			}
		}
	}
	return 2 * float64(nin) * h * h, 2 * float64(nb) * h * h
}

// Inverse returns n points of inverse iteration z <- +-sqrt(z - c), with the
// sign chosen at random, after skip steps from z0 (alg:jul-inverse).
func Inverse(c, z0 complex128, n, skip int, rng *rand.Rand) []complex128 {
	// region inverse
	out := make([]complex128, 0, n)
	z := z0
	for k := 0; k < n+skip; k++ {
		z = cmplx.Sqrt(z - c)
		if rng.IntN(2) == 1 {
			z = -z
		}
		if k >= skip {
			out = append(out, z)
		}
	}
	// endregion
	return out
}

// Iterate returns f_c^n(z).
func Iterate(c, z complex128, n int) complex128 {
	for ; n > 0; n-- {
		z = z*z + c
	}
	return z
}

// Centre finds by Newton's method, from c0, a parameter c with f_c^p(0) = 0,
// so that 0 lies on a superattracting cycle whose period divides p.
func Centre(p int, c0 complex128) complex128 {
	c := c0
	for it := 0; it < 100; it++ {
		// z_{k+1} = z_k^2 + c and dz_{k+1}/dc = 2 z_k dz_k/dc + 1
		z, dz := complex128(0), complex128(0)
		for k := 0; k < p; k++ {
			z, dz = z*z+c, 2*z*dz+1
		}
		step := z / dz
		c -= step
		if cmplx.Abs(step) < 1e-15 {
			break
		}
	}
	return c
}

// Cycle finds by Newton's method, from z0, a point z with f_c^p(z) = z, and
// returns it with the multiplier 2^p z_0 z_1 ... z_{p-1} of its orbit.
func Cycle(c, z0 complex128, p int) (z, multiplier complex128) {
	z = z0
	for it := 0; it < 100; it++ {
		w, dw := z, complex128(1)
		for k := 0; k < p; k++ {
			w, dw = w*w+c, 2*w*dw
		}
		step := (w - z) / (dw - 1)
		z -= step
		if cmplx.Abs(step) < 1e-15 {
			break
		}
	}
	multiplier = 1
	w := z
	for k := 0; k < p; k++ {
		multiplier *= 2 * w
		w = w*w + c
	}
	return z, multiplier
}

// NewtonRoot follows Newton's method z <- z - (z^3 - 1)/(3 z^2) from z for
// at most steps steps, and returns k when it comes within 1e-9 of the root
// exp(2 pi i k/3), with the number of steps; it returns -1 otherwise.
func NewtonRoot(z complex128, steps int) (int, int) {
	for n := 0; n <= steps; n++ {
		for k := 0; k < 3; k++ {
			if cmplx.Abs(z-cmplx.Rect(1, 2*math.Pi*float64(k)/3)) < 1e-9 {
				return k, n
			}
		}
		if z == 0 {
			return -1, n
		}
		z -= (z*z*z - 1) / (3 * z * z)
	}
	return -1, steps
}
