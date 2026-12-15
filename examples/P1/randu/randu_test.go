package randu

import (
	"math/rand/v2"
	"testing"
)

func TestMultiplierSquare(t *testing.T) {
	if (a*a)%m != (6*a-9)%m {
		t.Fatal("65539^2 is not 6 * 65539 - 9 mod 2^31")
	}
}

func TestFifteenPlanes(t *testing.T) {
	g, err := New(1)
	if err != nil {
		t.Fatal(err)
	}
	x0, x1 := g.Next(), g.Next()
	count := map[int64]int{}
	for range 1000000 {
		x2 := g.Next()
		p, exact := Plane(x0, x1, x2)
		if !exact {
			t.Fatalf("9 x0 - 6 x1 + x2 is not a multiple of 2^31 for %d %d %d", x0, x1, x2)
		}
		count[p]++
		x0, x1 = x1, x2
	}
	lo, hi := int64(100), int64(-100)
	for p := range count {
		lo, hi = min(lo, p), max(hi, p)
	}
	t.Logf("%d planes, indices %d to %d; counts %v", len(count), lo, hi, count)
	if len(count) != 15 || lo != -5 || hi != 9 {
		t.Fatal("not 15 planes")
	}
}

func TestPeriod(t *testing.T) {
	n := Period(1)
	t.Logf("period from the seed 1: %d = 2^29", n)
	if n != 1<<29 {
		t.Fatal("the period is not 2^29")
	}
}

// TestSlab counts triples in a thin slab across the planes. A good
// generator puts about the volume of the slab there; RANDU misses it.
func TestSlab(t *testing.T) {
	g, _ := New(1)
	pcg := rand.New(rand.NewPCG(1, 2026))
	n := 300000
	in := func(u0, u1, u2 float64) bool {
		s := 9*u0 - 6*u1 + u2
		f := s - float64(int64(s+100)-100) // the fractional part of s
		return f > 0.4 && f < 0.6
	}
	r, p := 0, 0
	for range n {
		if in(g.Float64(), g.Float64(), g.Float64()) {
			r++
		}
		if in(pcg.Float64(), pcg.Float64(), pcg.Float64()) {
			p++
		}
	}
	t.Logf("triples with 9u0 - 6u1 + u2 within 0.1 of a half-integer: RANDU %d, PCG %d, expected about %d", r, p, n/5)
	if r != 0 || p < n/5-2000 {
		t.Fatal("slab test is off")
	}
}
