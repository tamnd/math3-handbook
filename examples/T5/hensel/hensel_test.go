package hensel

import (
	"fmt"
	"math/big"
	"math/rand"
	"testing"
)

func pow(p int64, n int) *big.Int {
	return new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(n)), nil)
}

func TestQuartic(t *testing.T) {
	f := New(1, 0, 0, 0, 1)
	for n, c := range map[int][2]int64{1: {2, 3}, 2: {7, 18}, 3: {57, 68}, 4: {182, 443}} {
		g, h := Lift(f, New(2, 0, 1), New(3, 0, 1), 5, n)
		if !g.Equal(New(c[0], 0, 1)) || !h.Equal(New(c[1], 0, 1)) {
			t.Errorf("modulo 5^%d: %v, %v", n, g, h)
		}
	}
}

func TestCubic(t *testing.T) {
	g, h := Lift(New(8, -2, 1, 1), New(0, 0, 1), New(1, 1), 2, 8)
	if !g.Equal(New(56, 170, 1)) || !h.Equal(New(87, 1)) {
		t.Error(g, h)
	}
}

func TestNotMonic(t *testing.T) {
	f := New(1, 1, 5)
	g, h := Lift(f, New(1, 1), New(1), 5, 64)
	if g.Deg() != 1 || h.Deg() != 1 || len(f.Add(g.Mul(h), -1).Mod(pow(5, 64))) > 0 {
		t.Error(g, h)
	}
}

func TestLift(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	random := func(d int, monic bool) Poly {
		f := make(Poly, d+1)
		for i := range f {
			f[i] = big.NewInt(rng.Int63n(2001) - 1000)
		}
		if monic {
			f[d] = big.NewInt(1)
		}
		return f.trim()
	}
	done := 0
	for done < 100 {
		p := []int64{2, 3, 5, 7, 101}[rng.Intn(5)]
		g, h := random(1+rng.Intn(5), true), random(1+rng.Intn(5), false)
		if len(h.Mod(big.NewInt(p))) == 0 {
			continue
		}
		if d, _, _ := GCD(g, h, big.NewInt(p)); d.Deg() > 0 {
			continue
		}
		f := g.Mul(h)
		// The start knows the factors only modulo p, with changed digits.
		g1, h1 := Lift(f, g.Mod(big.NewInt(p)), h.Mod(big.NewInt(p)), p, 64)
		if q := pow(p, 64); !g1.Equal(g.Mod(q)) || !h1.Equal(h.Mod(q)) {
			t.Fatalf("p = %d: %v %v", p, g1, h1)
		}
		done++
	}
}

func TestFactorAgain(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for done := 0; done < 100; {
		f, k := New(1), 2+rng.Intn(3)
		for i := 0; i < k; i++ {
			g := make(Poly, 2+rng.Intn(4))
			for j := range g {
				g[j] = big.NewInt(rng.Int63n(21) - 10)
			}
			g[len(g)-1] = big.NewInt(1)
			f = f.Mul(g)
		}
		if !Squarefree(f, 1000003) {
			continue
		}
		fs, _, _ := Factor(f)
		if len(fs) < k {
			t.Fatalf("%v: %d factors", f, len(fs))
		}
		g := New(1)
		for _, h := range fs {
			g = g.Mul(h)
			if hs, _, _ := Factor(h); len(hs) != 1 {
				t.Fatalf("%v splits", h)
			}
		}
		if !g.Equal(f) {
			t.Fatal(f, fs)
		}
		done++
	}
}

func TestSextic(t *testing.T) {
	f := New(1, 0, 0, 0, 1).Mul(New(2, -1, 1))
	if !f.Equal(New(2, -1, 1, 0, 2, -1, 1)) {
		t.Fatal(f)
	}
	if n := len(FactorMod(f, 5)); n != 3 {
		t.Fatal(n)
	}
	fs := LiftAll(f, []Poly{New(2, 0, 1), New(3, 0, 1), New(2, -1, 1)}, 5, 6)
	if s := fmt.Sprint(fs); s != "[[14557 0 1] [1068 0 1] [2 15624 1]]" {
		t.Error(s)
	}
	if s := fmt.Sprint(Recombine(f, fs, pow(5, 6))); s != "[[2 -1 1] [1 0 0 0 1]]" {
		t.Error(s)
	}
}

// Degree12 is the polynomial of the exercise.
var Degree12 = New(30, 5, 4, 16, 20, 9, -1, 15, 1, 3, 2, 0, 1)

func TestDegree12(t *testing.T) {
	fs, p, r := Factor(Degree12)
	if s := fmt.Sprint(fs); s != "[[3 -1 0 1] [2 1 1 0 1] [5 0 -1 2 0 1]]" || p != 11 || r != 5 {
		t.Error(fs, p, r)
	}
	if Bound(Degree12).Cmp(pow(2, 60)) != 0 || pow(11, 17).Cmp(pow(2, 61)) > 0 || pow(11, 18).Cmp(pow(2, 61)) < 0 {
		t.Error("the solution uses 18 digits")
	}
	for i, g := range LiftAll(Degree12, FactorMod(Degree12, 11), 11, 18) {
		_, rest := Degree12.DivMod(g.Centered(pow(11, 18)), nil)
		if (len(rest) == 0) != (i >= 3) {
			t.Error(i, g)
		}
	}
}

func TestQuarticEveryPrime(t *testing.T) {
	f := New(1, 0, 0, 0, 1)
	for p := int64(3); p < 200; p += 2 {
		if big.NewInt(p).ProbablyPrime(10) && len(FactorMod(f, p)) < 2 {
			t.Error(p)
		}
	}
	if fs, _, _ := Factor(f); len(fs) != 1 {
		t.Error(fs)
	}
}

func TestZeros(t *testing.T) {
	curve := func(x, y int64) int64 { return y*y - x*x*x - x - 1 }
	node := func(x, y int64) int64 { return y*y - x*x*x - x*x }
	circle := func(x, y int64) int64 { return x*x + y*y - 1 }
	hyperbola := func(x, y int64) int64 { return x*y - 5 }
	for _, c := range []struct {
		f    func(x, y int64) int64
		m    int64
		want int
	}{
		{curve, 5, 8}, {curve, 25, 40}, {curve, 125, 200},
		{node, 5, 4}, {node, 25, 40}, {node, 125, 300},
		{circle, 3, 4}, {circle, 9, 12}, {circle, 27, 36},
		{hyperbola, 5, 9}, {hyperbola, 25, 40}, {hyperbola, 125, 200},
	} {
		if n := Zeros(c.f, c.m); n != c.want {
			t.Errorf("modulo %d: %d, want %d", c.m, n, c.want)
		}
	}
}
