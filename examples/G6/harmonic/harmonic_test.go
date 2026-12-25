package harmonic

import (
	"math"
	"testing"
)

// grid returns an (n+1) x (n+1) grid on the unit square with the values of g
// at the boundary and 0 inside. The point (i, j) has x = i/n and y = j/n.
func grid(n int, g func(x, y float64) float64) [][]float64 {
	u := make([][]float64, n+1)
	for i := range u {
		u[i] = make([]float64, n+1)
		for j := range u[i] {
			if i == 0 || j == 0 || i == n || j == n {
				u[i][j] = g(float64(i)/float64(n), float64(j)/float64(n))
			}
		}
	}
	return u
}

// deviation returns the largest distance between u and g on the grid.
func deviation(u [][]float64, g func(x, y float64) float64) float64 {
	n, d := len(u)-1, 0.0
	for i := range u {
		for j := range u[i] {
			d = max(d, math.Abs(u[i][j]-g(float64(i)/float64(n), float64(j)/float64(n))))
		}
	}
	return d
}

// The boundary values of x, xy and x^2 - y^2 give these functions, since each
// is the mean of its four neighbours on a grid of squares.
func TestRelaxExact(t *testing.T) {
	for name, g := range map[string]func(x, y float64) float64{
		"x":         func(x, y float64) float64 { return x },
		"xy":        func(x, y float64) float64 { return x * y },
		"x^2 - y^2": func(x, y float64) float64 { return x*x - y*y },
	} {
		u := grid(10, g)
		Relax(u, 1e-13)
		if d := deviation(u, g); d > 1e-11 {
			t.Errorf("%s: deviation %g", name, d)
		}
	}
}

// TestRelaxExp is the computation of exr:hodg-compute-dirichlet: the error for
// e^x cos y has the values that the solution prints, and it falls by about 4
// when the step is halved.
func TestRelaxExp(t *testing.T) {
	g := func(x, y float64) float64 { return math.Exp(x) * math.Cos(y) }
	prev := 0.0
	want := []float64{1.06e-3, 2.76e-4, 7.07e-5, 1.77e-5}
	for i, n := range []int{4, 8, 16, 32} {
		u := grid(n, g)
		sweeps := Relax(u, 1e-13)
		d := deviation(u, g)
		t.Logf("n = %2d: error %.3g after %d sweeps, centre %.8f, exact %.8f", n, d, sweeps, u[n/2][n/2], g(0.5, 0.5))
		if math.Abs(d-want[i]) > 0.005*want[i] {
			t.Errorf("n = %d: error %g, want %g", n, d, want[i])
		}
		if prev != 0 && (prev/d < 3.5 || prev/d > 4.5) {
			t.Errorf("n = %d: error %g after %g", n, d, prev)
		}
		prev = d
	}
}

// One sweep never raises the energy, and other functions with the same
// boundary values have more energy than the limit.
func TestEnergy(t *testing.T) {
	g := func(x, y float64) float64 { return math.Sin(7*x) + y*y }
	u := grid(12, g)
	e := Energy(u)
	for range 40 {
		Relax(u, math.Inf(1))
		if f := Energy(u); f > e+1e-12 {
			t.Fatalf("the energy rose from %g to %g", e, f)
		} else {
			e = f
		}
	}
	Relax(u, 1e-13)
	e = Energy(u)
	u[5][6] += 0.1
	if d := Energy(u) - e; math.Abs(d-4*0.01) > 1e-9 {
		t.Errorf("moving one value by 0.1 costs %g, want 0.04", d)
	}
}

// torus returns the n x n grid on the square torus.
func torus(n int) (right, up []int) {
	for i := range n * n {
		x, y := i%n, i/n
		right = append(right, (x+1)%n+n*y)
		up = append(up, x+n*((y+1)%n))
	}
	return right, up
}

// ell returns the surface X_{1,1} of ex:hodg-l-shape with each of its three
// unit squares cut into k x k squares.
func ell(k int) (right, up []int) {
	id := map[[2]int]int{}
	var at [][2]int
	for y := range 2 * k {
		for x := range 2 * k {
			if x < k || y < k {
				id[[2]int{x, y}] = len(at)
				at = append(at, [2]int{x, y})
			}
		}
	}
	for _, p := range at {
		r, ok := id[[2]int{p[0] + 1, p[1]}]
		if !ok {
			r = id[[2]int{0, p[1]}]
		}
		u, ok := id[[2]int{p[0], p[1] + 1}]
		if !ok {
			u = id[[2]int{p[0], 0}]
		}
		right, up = append(right, r), append(up, u)
	}
	return right, up
}

func TestHarmonicDim(t *testing.T) {
	for n := 1; n <= 5; n++ {
		s, err := Translation(torus(n))
		if err != nil {
			t.Fatal(err)
		}
		if s.Vertices != n*n {
			t.Errorf("torus %d: %d vertices", n, s.Vertices)
		}
		if d, err := HarmonicDim(s); err != nil || d != 2 {
			t.Errorf("torus %d: dimension %d, %v, want 2", n, d, err)
		}
	}
	for k := 1; k <= 4; k++ {
		s, err := Translation(ell(k))
		if err != nil {
			t.Fatal(err)
		}
		if s.Vertices != 3*k*k-2 || len(s.Edges) != 6*k*k || len(s.Squares) != 3*k*k {
			t.Errorf("L %d: V, E, F = %d, %d, %d", k, s.Vertices, len(s.Edges), len(s.Squares))
		}
		if d, err := HarmonicDim(s); err != nil || d != 4 {
			t.Errorf("L %d: dimension %d, %v, want 4", k, d, err)
		}
	}
}

// The cube: vertex v has the coordinates (v&1, v>>1&1, v>>2).
func TestCube(t *testing.T) {
	s := Surface{Vertices: 8}
	edge := map[[2]int]int{}
	for v := range 8 {
		for _, b := range []int{1, 2, 4} {
			if v&b == 0 {
				edge[[2]int{v, v | b}] = len(s.Edges)
				s.Edges = append(s.Edges, [2]int{v, v | b})
			}
		}
	}
	for _, f := range [][4]int{{0, 2, 3, 1}, {4, 5, 7, 6}, {0, 1, 5, 4}, {2, 6, 7, 3}, {0, 4, 6, 2}, {1, 3, 7, 5}} {
		var sq [4]int
		for i := range f {
			a, b := f[i], f[(i+1)%4]
			if a < b {
				sq[i] = edge[[2]int{a, b}]
			} else {
				sq[i] = ^edge[[2]int{b, a}]
			}
		}
		s.Squares = append(s.Squares, sq)
	}
	if d, err := HarmonicDim(s); err != nil || d != 0 {
		t.Errorf("cube: dimension %d, %v, want 0", d, err)
	}
	s.Squares[0][0] = ^s.Squares[0][0]
	if _, err := HarmonicDim(s); err == nil {
		t.Error("a square whose sides do not close up was accepted")
	}
}

func TestBadGluing(t *testing.T) {
	if _, err := Translation([]int{0, 0}, []int{0, 1}); err == nil {
		t.Error("a map that is not a permutation was accepted")
	}
}
