package catzero

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func TestLinks(t *testing.T) {
	near(t, "torus", ShortestLoop(Links(Torus)), 2, 1e-9)
	near(t, "cube", ShortestLoop(Links(Cube)), 1.5, 1e-9)
	near(t, "seven triangles", ShortestLoop(Links(Seven)), 2, 1e-9)
	near(t, "genus 2", ShortestLoop(Links(Genus2)), 6, 1e-9)
	if n := len(Links(Seven)); n != 21 {
		t.Errorf("the link has %d edges", n)
	}
	near(t, "one triangle aaa", ShortestLoop(Links([]string{"aaa"})), 2.0/3, 1e-9)
	near(t, "BS(1, 2) as a pentagon", ShortestLoop(Links([]string{"taTAA"})), 1.2, 1e-9)
}

// cn returns the right side minus the left side of the CN inequality.
func cn[P any](s Space[P], p, x, y P) float64 {
	m := s.Along(x, y, 0.5)
	near := func(a, b P) float64 { d := s.Dist(a, b); return d * d }
	return near(p, x)/2 + near(p, y)/2 - near(x, y)/4 - near(p, m)
}

func TestCN(t *testing.T) {
	rng := rand.New(rand.NewSource(9))
	tree := RandomTree(rng, 2000)
	leastH, leastT := math.Inf(1), math.Inf(1)
	for range 1000 {
		var h [3]HypPoint
		var v [3]TreePoint
		for i := range h {
			h[i] = Polar(4*rng.Float64(), 2*math.Pi*rng.Float64())
			v[i] = TreePoint{1 + rng.Intn(1999), rng.Float64()}
		}
		leastH = min(leastH, cn(Hyperbolic{}, h[0], h[1], h[2]))
		leastT = min(leastT, cn(tree, v[0], v[1], v[2]))
	}
	if leastH < -1e-9 || leastT < -1e-9 {
		t.Errorf("CN fails: %v %v", leastH, leastT)
	}
	t.Log("least differences", leastH, leastT)
}

func TestCentre(t *testing.T) {
	rng := rand.New(rand.NewSource(10))
	tree := RandomTree(rng, 5000)
	var ts []TreePoint
	var hs []HypPoint
	for range 1000 {
		ts = append(ts, TreePoint{rng.Intn(5000), 0})
		hs = append(hs, Polar(math.Acosh(1+(math.Cosh(3)-1)*rng.Float64()), 2*math.Pi*rng.Float64()))
	}
	m := Midpoint(tree, ts)
	_, r := Farthest(tree, m, ts)
	t.Log("tree radius", r)
	c := Centre(Hyperbolic{}, hs, 200000)
	_, rh := Farthest(Hyperbolic{}, c, hs)
	t.Log("plane radius", rh, "centre at", (Hyperbolic{}).Dist(c, Polar(0, 0)))
	for _, n := range []int{10, 100, 1000, 10000} {
		x := Centre(tree, ts, n)
		_, rx := Farthest(tree, x, ts)
		y := Centre(Hyperbolic{}, hs, n)
		_, ry := Farthest(Hyperbolic{}, y, hs)
		dt, dh := tree.Dist(x, m), (Hyperbolic{}).Dist(y, c)
		t.Logf("%6d steps: tree %.4f %.4f, plane %.4f %.4f, bound r/sqrt(i) %.4f %.4f", n, rx, dt, ry, dh,
			r/math.Sqrt(float64(n+1)), rh/math.Sqrt(float64(n+1)))
		if dt > r/math.Sqrt(float64(n+1))+1e-9 {
			t.Errorf("tree: %v from the centre after %d steps", dt, n)
		}
	}
}

func TestRegularTriangle(t *testing.T) {
	// The regular triangle with the circumradius 1 in the hyperbolic plane, and a tripod with legs of length 1.
	var ys []HypPoint
	for k := range 3 {
		ys = append(ys, Polar(1, 2*math.Pi*float64(k)/3))
	}
	h := Hyperbolic{}
	_, r := Farthest(h, Centre(h, ys, 3000), ys)
	near(t, "radius", r, 1, 0.02)
	side := h.Dist(ys[0], ys[1])
	t.Log("side", side, "half", side/2, "median", h.Dist(ys[2], h.Along(ys[0], ys[1], 0.5)), "plane", side*math.Sqrt(3)/2)
}
