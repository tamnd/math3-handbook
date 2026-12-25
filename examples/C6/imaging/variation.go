package imaging

import "math"

// Diff returns the forward differences of u along the rows and the columns,
// with 0 in the last column and the last row.
func Diff(u Image) (x, y Image) {
	m, n := len(u), len(u[0])
	x = New(m, n, func(i, j int) float64 { return u.At(i, j+1) - u[i][j] })
	y = New(m, n, func(i, j int) float64 { return u.At(i+1, j) - u[i][j] })
	return x, y
}

// DiffT returns D^T p, where p = (x, y) and D is the map of Diff.
func DiffT(x, y Image) Image {
	m, n := len(x), len(x[0])
	return New(m, n, func(i, j int) float64 {
		s := 0.0
		if j < n-1 {
			s -= x[i][j]
		}
		if j > 0 {
			s += x[i][j-1]
		}
		if i < m-1 {
			s -= y[i][j]
		}
		if i > 0 {
			s += y[i-1][j]
		}
		return s
	})
}

// Variation returns the discrete total variation of u.
func Variation(u Image) float64 {
	x, y := Diff(u)
	s := 0.0
	for i := range x {
		for j := range x[i] {
			s += math.Hypot(x[i][j], y[i][j])
		}
	}
	return s
}

// Denoise minimizes |u-f|^2/2 + l TV(u) by the accelerated projected gradient
// method on the dual problem.
func Denoise(f Image, l float64, steps int) Image {
	m, n := len(f), len(f[0])
	px, py := New(m, n, nil), New(m, n, nil)
	qx, qy := New(m, n, nil), New(m, n, nil)
	// region chambolle
	primal := func(x, y Image) Image { // u = f - l D^T p
		v := DiffT(x, y)
		return New(m, n, func(i, j int) float64 { return f[i][j] - l*v[i][j] })
	}
	t := 1.0
	for step := 0; step < steps; step++ {
		dx, dy := Diff(primal(qx, qy))
		next := (1 + math.Sqrt(1+4*t*t)) / 2
		for i := range px {
			for j := range px[i] {
				x := qx[i][j] + dx[i][j]/(8*l)
				y := qy[i][j] + dy[i][j]/(8*l)
				r := math.Max(1, math.Hypot(x, y))
				x, y = x/r, y/r // the projection onto the unit disc
				qx[i][j] = x + (t-1)/next*(x-px[i][j])
				qy[i][j] = y + (t-1)/next*(y-py[i][j])
				px[i][j], py[i][j] = x, y
			}
		}
		t = next
	}
	return primal(px, py)
	// endregion
}
