package nondivergence

import (
	"math"
	"testing"
)

func turned(lo, hi, angle float64) Matrix {
	s, c := math.Sincos(angle)
	return Matrix{hi*c*c + lo*s*s, (hi - lo) * s * c, hi*s*s + lo*c*c}
}

// The weights give the matrix back, and their sign is that of a11 - |a12| and
// a22 - |a12|. The ratio of the eigenvalues (1 + sqrt 2)^2 is the limit.
func TestWeights(t *testing.T) {
	limit := (1 + math.Sqrt2) * (1 + math.Sqrt2)
	for _, ratio := range []float64{1, 2, 5, limit - 1e-9, limit + 1e-3, 100} {
		all := true
		for k := 0; k < 3200; k++ {
			m := turned(1, ratio, math.Pi*float64(k)/3200)
			w, ok := Weights(m)
			if ok != (m.A11 >= math.Abs(m.A12) && m.A22 >= math.Abs(m.A12)) {
				t.Fatalf("wrong sign test for %v", m)
			}
			b := Matrix{w[0] + w[2] + w[3], w[2] - w[3], w[1] + w[2] + w[3]}
			if math.Abs(b.A11-m.A11)+math.Abs(b.A12-m.A12)+math.Abs(b.A22-m.A22) > 1e-12*ratio {
				t.Fatalf("the weights of %v give %v", m, b)
			}
			all = all && ok
		}
		if all != (ratio < limit) {
			t.Errorf("ratio %v: weights >= 0 for all angles is %v", ratio, all)
		}
	}
	m := Matrix{80.2, 39.6, 20.8}
	w, ok := Weights(m)
	if ok || math.Abs(w[1]+18.8) > 1e-12 {
		t.Errorf("the matrix with the eigenvalues 1 and 100 has the weights %v", w)
	}
	// One interior point, the value 1 above and below it, and 0 elsewhere.
	v := 2 * w[1] / (2 * (w[0] + w[1] + w[2] + w[3]))
	t.Logf("value at the center %.4f", v)
	if v >= 0 {
		t.Errorf("the value at the center is %v", v)
	}
}

// The error for a smooth solution falls by 4 when h is halved.
func TestOrder(t *testing.T) {
	last := 0.0
	for _, n := range []int{8, 16, 32} {
		at := func(i, j int) (x, y float64) { return float64(i) / float64(n), float64(j) / float64(n) }
		a := func(i, j int) Matrix {
			x, y := at(i, j)
			return turned(1, 5, 3*x+2*y)
		}
		exact := func(i, j int) float64 {
			x, y := at(i, j)
			return math.Sin(2*x+y) * math.Exp(y)
		}
		f := func(i, j int) float64 {
			x, y := at(i, j)
			s, c := math.Sincos(2*x + y)
			e, m := math.Exp(y), a(i, j)
			return -(m.A11*(-4*s) + 2*m.A12*(2*c-2*s) + m.A22*2*c) * e
		}
		u, ok := Solve(n, a, f, exact, 1e-11)
		if !ok {
			t.Fatal("a weight is negative")
		}
		worst := 0.0
		for i := range u {
			for j := range u[i] {
				worst = math.Max(worst, math.Abs(u[i][j]-exact(i, j)))
			}
		}
		t.Logf("n = %d: error %.3g, quotient %.3g", n, worst, last/worst)
		if n > 8 && last/worst < 3.5 {
			t.Errorf("n = %d: error %v after %v", n, worst, last)
		}
		last = worst
	}
}

// The discrete principle: with f <= 0 the largest value is on the boundary.
func TestPrinciple(t *testing.T) {
	n := 24
	for seed := int64(1); seed <= 5; seed++ {
		g := func(i, j int) float64 { return math.Sin(float64(7*i*i + 3*j*int(seed))) }
		f := func(i, j int) float64 { return -float64((i*j)%5) * 10 }
		u, ok := Solve(n, Field(n, 1, 5, seed), f, g, 1e-11)
		if !ok {
			t.Fatal("a weight is negative")
		}
		in, out := math.Inf(-1), math.Inf(-1)
		for i := range u {
			for j := range u[i] {
				if i == 0 || j == 0 || i == n || j == n {
					out = math.Max(out, u[i][j])
				} else {
					in = math.Max(in, u[i][j])
				}
			}
		}
		if in > out {
			t.Errorf("seed %d: %v inside, %v on the boundary", seed, in, out)
		}
	}
}

func disk(n int, f func(x, y float64) float64) (xs, ys []float64, u [][]float64, edge []Point) {
	for i := 0; i <= n; i++ {
		xs = append(xs, -1+2*float64(i)/float64(n))
	}
	ys = xs
	u = make([][]float64, n+1)
	for i, x := range xs {
		u[i] = make([]float64, n+1)
		for j, y := range ys {
			u[i][j] = math.NaN()
			if x*x+y*y < 1 {
				u[i][j] = f(x, y)
			}
		}
	}
	for k := 0; k < 1000; k++ {
		s, c := math.Sincos(2 * math.Pi * float64(k) / 1000)
		edge = append(edge, Point{c, s, f(c, s)})
	}
	return
}

func slopes(m int, top float64) []float64 {
	ps := make([]float64, m)
	for i := range ps {
		ps[i] = -top + 2*top*(float64(i)+0.5)/float64(m)
	}
	return ps
}

// The slopes of 1 - |x|^2 fill the disk of radius 2, of area 4 pi, and every
// point is a contact point.
func TestSlopes(t *testing.T) {
	xs, ys, u, edge := disk(200, func(x, y float64) float64 { return 1 - x*x - y*y })
	ps := slopes(400, 2.2)
	env, inner := Contact(xs, ys, u, edge, ps, ps)
	d := ps[1] - ps[0]
	area := float64(inner) * d * d
	t.Logf("area %.4f, 4 pi = %.4f", area, 4*math.Pi)
	if math.Abs(area-4*math.Pi) > 0.01*4*math.Pi {
		t.Errorf("area %v", area)
	}
	for i := range xs {
		for j := range ys {
			if gap := env[i][j] - u[i][j]; !math.IsNaN(u[i][j]) && (gap < -1e-12 || gap > 1e-3) {
				t.Fatalf("gap %v at (%v, %v)", gap, xs[i], ys[j])
			}
		}
	}
}

// The function of the figure with two tops: the contact set misses a band, and
// the area of the slopes is the integral of |det D^2 u| over the contact set.
func TestBand(t *testing.T) {
	k := 2.2
	f := func(x, y float64) float64 { return (1 - x*x - y*y) * (1 + k*x*x) }
	xs, ys, u, edge := disk(200, f)
	ps := slopes(260, 6.5)
	env, inner := Contact(xs, ys, u, edge, ps, ps)
	d, h := ps[1]-ps[0], xs[1]-xs[0]
	area, mass, points, all := float64(inner)*d*d, 0.0, 0, 0
	for i, x := range xs {
		for j, y := range ys {
			if math.IsNaN(u[i][j]) {
				continue
			}
			all++
			if env[i][j]-u[i][j] > 1e-3 {
				continue
			}
			points++
			s, w := 1-x*x-y*y, 1+k*x*x
			xx, yy, xy := -2*w-8*k*x*x+2*k*s, -2*w, -4*k*x*y
			mass += math.Abs(xx*yy-xy*xy) * h * h
		}
	}
	t.Logf("area of the slopes %.3f, integral %.3f, contact part %.3f", area, mass, float64(points)/float64(all))
	if math.Abs(area-mass) > 0.05*area {
		t.Errorf("area %v, integral %v", area, mass)
	}
	if c := env[100][100] - u[100][100]; c < 0.1 {
		t.Errorf("the center has the gap %v", c)
	}
}

// The oscillation of the solution of exr:eks-compute near the center.
func TestField(t *testing.T) {
	n := 64
	zero := func(i, j int) float64 { return 0 }
	g := func(i, j int) float64 {
		if 2*i > n {
			return 1
		}
		return 0
	}
	mean := 0.0
	for seed := int64(1); seed <= 4; seed++ {
		u, ok := Solve(n, Field(n, 1, 5, seed), zero, g, 1e-8)
		if !ok {
			t.Fatal("a weight is negative")
		}
		for i := range u {
			for j := range u[i] {
				if u[i][j] < 0 || u[i][j] > 1 {
					t.Fatalf("u = %v", u[i][j])
				}
			}
		}
		var os []float64
		for r := 2; r <= 16; r *= 2 {
			os = append(os, Oscillation(u, n/2, n/2, r))
		}
		t.Logf("seed %d: oscillations %.4f, exponents %.2f %.2f %.2f", seed, os,
			math.Log2(os[1]/os[0]), math.Log2(os[2]/os[1]), math.Log2(os[3]/os[2]))
		mean += math.Log2(os[3]/os[0]) / 3 / 4
	}
	t.Logf("mean exponent %.3f", mean)
	if mean < 0.85 || mean > 1.15 {
		t.Errorf("mean exponent %v", mean)
	}
}
