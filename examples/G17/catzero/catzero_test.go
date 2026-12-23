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
	near(t, "BS(1, 2) as a pentagon", ShortestLoop(Links([]string{"taTAA"})), 1.8, 1e-9)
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
	h := Hyperbolic{}
	m := Midpoint(tree, ts)
	_, r := Farthest(tree, m, ts)
	near(t, "tree radius", r, 15, 1e-9)
	var x TreePoint
	var y HypPoint
	for _, n := range []int{10, 100, 1000} {
		x, y = Centre(tree, ts, n), Centre(h, hs, n)
		_, rx := Farthest(tree, x, ts)
		_, ry := Farthest(h, y, hs)
		bound := r / math.Sqrt(float64(n+1))
		t.Logf("%5d steps: tree %.4f, off %.4f <= %.4f, plane %.4f", n, rx, tree.Dist(x, m), bound, ry)
		if tree.Dist(x, m) > bound+1e-9 {
			t.Errorf("tree: too far from the centre after %d steps", n)
		}
	}
	// Only points near the rim of the ball matter for a better value in the plane.
	var rim []HypPoint
	for _, p := range hs {
		if h.Dist(p, y) > 2.95 {
			rim = append(rim, p)
		}
	}
	_, rh := Farthest(h, Centre(h, rim, 10000), hs)
	near(t, "plane radius", rh, 2.998, 1e-3)
	// Half of the largest distance is a bound from below for the radius.
	half := 0.0
	for _, p := range rim {
		_, d := Farthest(h, p, rim)
		half = max(half, d/2)
	}
	near(t, "half of the largest distance", half, 2.996, 1e-3)
	t.Log(len(rim), "points near the rim, plane radius", rh, "half of the largest distance", half)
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
