package immersions

import "math"

// cylinder is the map (h, phi) -> (w, z) of the central part of the eversion,
// with p = 1, and its two derivatives.
func cylinder(h, phi, t float64) (g, gh, gphi [3]float64) {
	s, c := math.Sincos(phi)
	s2, c2 := math.Sincos(2 * phi)
	g = [3]float64{t*c - h*s + s, t*s + h*c + c, h*s2 - t/2*c2}
	gh = [3]float64{-s, c, s2}
	gphi = [3]float64{-t*s - h*c + c, t*c - h*s - s, 2*h*c2 + t*s2}
	return
}

// solve solves the linear system m x = b with six unknowns.
func solve(m [6][6]float64, b [6]float64) ([6]float64, bool) {
	for i := range 6 {
		p := i
		for r := i; r < 6; r++ {
			if math.Abs(m[r][i]) > math.Abs(m[p][i]) {
				p = r
			}
		}
		if math.Abs(m[p][i]) < 1e-11 {
			return b, false
		}
		m[i], m[p] = m[p], m[i]
		b[i], b[p] = b[p], b[i]
		for r := range 6 {
			if r == i {
				continue
			}
			k := m[r][i] / m[i][i]
			for c := i; c < 6; c++ {
				m[r][c] -= k * m[i][c]
			}
			b[r] -= k * b[i]
		}
	}
	for i := range 6 {
		b[i] /= m[i][i]
	}
	return b, true
}

// newton looks for three points of the cylinder with the same image, from the
// start x = (h1, phi1, h2, phi2, h3, phi3).
func newton(x [6]float64, t float64) ([6]float64, bool) {
	for range 40 {
		var m [6][6]float64
		var b [6]float64
		var g, gh, gp [3][3]float64
		for i := range 3 {
			g[i], gh[i], gp[i] = cylinder(x[2*i], x[2*i+1], t)
		}
		for i := range 2 {
			for k := range 3 {
				r := 3*i + k
				b[r] = g[i][k] - g[i+1][k]
				m[r][2*i], m[r][2*i+1] = gh[i][k], gp[i][k]
				m[r][2*i+2], m[r][2*i+3] = -gh[i+1][k], -gp[i+1][k]
			}
		}
		d, ok := solve(m, b)
		if !ok {
			return x, false
		}
		size := 0.0
		for i := range d {
			size += math.Abs(d[i])
		}
		for i := range x {
			x[i] -= d[i] / max(1, size)
		}
		if size < 1e-12 {
			return x, true
		}
	}
	return x, false
}

// apart says that two points of the cylinder are different.
func apart(h, phi, k, psi float64) bool {
	return math.Hypot(h-k, 2*math.Sin((phi-psi)/2)) > 1e-5
}

// TriplePoints gives the points of the plane w and the heights z where three
// sheets of the cylinder meet, found by the method of Newton from many
// starting points. A point can be missed, but each point of the list is one.
func TriplePoints(t float64) [][3]float64 {
	const n = 12
	angle := func(i int) float64 { return 2 * math.Pi * (float64(i) + 0.3) / n }
	var list [][3]float64
	for c := range n * n * n * 27 {
		i, j, k := c%n, c/n%n, c/n/n%n
		if i >= j || j >= k {
			continue
		}
		e := c / n / n / n
		x, ok := newton([6]float64{
			1.1 * float64(e%3-1), angle(i),
			1.1 * float64(e/3%3-1), angle(j),
			1.1 * float64(e/9-1), angle(k)}, t)
		if !ok || !apart(x[0], x[1], x[2], x[3]) ||
			!apart(x[2], x[3], x[4], x[5]) || !apart(x[0], x[1], x[4], x[5]) {
			continue
		}
		g, _, _ := cylinder(x[0], x[1], t)
		found := false
		for _, q := range list {
			found = found || math.Hypot(math.Hypot(g[0]-q[0], g[1]-q[1]), g[2]-q[2]) < 1e-6
		}
		if !found {
			list = append(list, g)
		}
	}
	return list
}
