package imaging

import "math"

// Ellipse adds the value V on the ellipse with center (X, Y) and half axes A
// and B, where the first axis has the angle Turn with the direction of x.
type Ellipse struct{ X, Y, A, B, Turn, V float64 }

// Phantom is the test picture for the reconstruction, inside the unit disc.
var Phantom = []Ellipse{
	{0, 0, 0.7, 0.9, 0, 1},
	{0, 0, 0.64, 0.84, 0, -0.6},
	{-0.25, 0.1, 0.16, 0.36, 0.3, -0.2},
	{0.26, 0.1, 0.12, 0.3, -0.3, -0.2},
	{0, 0.5, 0.16, 0.12, 0, 0.3},
	{0, -0.45, 0.06, 0.06, 0, 0.4},
	{-0.2, -0.6, 0.04, 0.07, 0, 0.4},
}

// Value returns the sum of the ellipses at the point (x, y).
func Value(e []Ellipse, x, y float64) float64 {
	s := 0.0
	for _, p := range e {
		c, d := math.Cos(p.Turn), math.Sin(p.Turn)
		a, b := (c*(x-p.X)+d*(y-p.Y))/p.A, (-d*(x-p.X)+c*(y-p.Y))/p.B
		if a*a+b*b <= 1 {
			s += p.V
		}
	}
	return s
}

// Project returns the integral of the ellipses over the line with the normal
// angle phi and the signed distance s from the origin.
func Project(e []Ellipse, phi, s float64) float64 {
	sum := 0.0
	for _, p := range e {
		a, b := p.A*math.Cos(phi-p.Turn), p.B*math.Sin(phi-p.Turn)
		w, r := a*a+b*b, s-p.X*math.Cos(phi)-p.Y*math.Sin(phi)
		if r*r < w {
			sum += 2 * p.V * p.A * p.B * math.Sqrt(w-r*r) / w
		}
	}
	return sum
}

// Sinogram returns the projections at the angles pi k/angles, sampled at the
// points s = l d for |l| <= r. The entry [k][l+r] belongs to l.
func Sinogram(e []Ellipse, angles, r int, d float64) Image {
	return New(angles, 2*r+1, func(k, l int) float64 {
		return Project(e, math.Pi*float64(k)/float64(angles), float64(l-r)*d)
	})
}

// Kernel returns d times the samples at the points l d of the inverse
// transform of |sigma| on the band |sigma| <= 1/(2d).
func Kernel(l int, d float64) float64 {
	switch {
	case l == 0:
		return 1 / (4 * d)
	case l%2 == 0:
		return 0
	}
	return -1 / (math.Pi * math.Pi * float64(l*l) * d)
}

// Rebuild returns the picture of the ellipses on n by n pixels of the square
// from -1 to 1, and the picture from its projections at the given number of
// angles. The samples of the projections have the distance 1/n.
func Rebuild(e []Ellipse, angles, n int) (f, g Image) {
	// region rebuild
	d := 1 / float64(n)
	x := func(j int) float64 { return float64(2*j+1-n) * d }
	back := BackProject(Sinogram(e, angles, n, d), d)
	f = New(n, n, func(i, j int) float64 { return Value(e, x(j), -x(i)) })
	g = New(n, n, func(i, j int) float64 { return back(x(j), -x(i)) })
	// endregion
	return f, g
}

// BackProject returns the function that filtered back-projection computes from
// the projections p, which have the layout of Sinogram.
func BackProject(p Image, d float64) func(x, y float64) float64 {
	angles, r := len(p), len(p[0])/2
	// region backprojection
	q := New(angles, 2*r+1, func(k, l int) float64 { // filter each projection
		s := 0.0
		for j := range p[k] {
			s += Kernel(l-j, d) * p[k][j]
		}
		return s
	})
	return func(x, y float64) float64 {
		s := 0.0
		for k := range q { // add the value on the line through (x, y) with the angle phi
			phi := math.Pi * float64(k) / float64(angles)
			at := (x*math.Cos(phi)+y*math.Sin(phi))/d + float64(r)
			l := int(math.Floor(at))
			if l >= 0 && l < 2*r {
				s += q[k][l] + (at-float64(l))*(q[k][l+1]-q[k][l])
			}
		}
		return s * math.Pi / float64(angles)
	}
	// endregion
}
