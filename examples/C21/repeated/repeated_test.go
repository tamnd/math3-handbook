package repeated

import (
	"math"
	"math/big"
	"os"
	"testing"
)

func TestGrim(t *testing.T) {
	g := PD()
	if d := OneShot(g, Grim(), R(49, 100)); len(d) == 0 {
		t.Fatal("grim trigger passes the test at δ = 0.49")
	}
	for _, delta := range []*big.Rat{R(1, 2), R(51, 100), R(9, 10)} {
		if d := OneShot(g, Grim(), delta); len(d) != 0 {
			t.Fatalf("grim trigger fails at δ = %v: %v", delta, d)
		}
	}
	// grim trigger with δ = 0.4: the deviation to D in the state (C, C) gains 5·0.6 + 0.4 - 3 = 0.4.
	d := OneShot(g, Grim(), R(2, 5))
	if len(d) != 2 || d[0].Q != 0 || d[0].Action != 1 || d[0].Gain.Cmp(R(2, 5)) != 0 {
		t.Fatalf("grim trigger at δ = 0.4: %v", d)
	}
}

func TestTitForTat(t *testing.T) {
	g := PD()
	au := TitForTat()
	for _, delta := range []*big.Rat{R(66, 100), R(67, 100)} {
		V := StateValues(g, au, delta)
		want := new(big.Rat).Quo(R(5, 1), new(big.Rat).Add(R(1, 1), delta))
		if V[1][0].Cmp(want) != 0 { // the state CD
			t.Fatalf("V1(CD) = %v, want %v", V[1][0], want)
		}
		gain := Gain(g, au, V, delta, 0, 0, 1) // D in the state CC
		if (gain.Sign() > 0) != (delta.Cmp(R(2, 3)) < 0) {
			t.Fatalf("δ = %v: the gain of D in CC is %v", delta, gain)
		}
	}
	for _, delta := range []*big.Rat{R(1, 5), R(1, 4), R(1, 2), R(2, 3), R(9, 10), R(99, 100)} {
		if len(OneShot(g, au, delta)) == 0 {
			t.Fatalf("tit for tat passes the test at δ = %v", delta)
		}
	}
}

func TestPunish(t *testing.T) {
	g := PD()
	if len(OneShot(g, Punish(1), R(99, 100))) == 0 {
		t.Fatal("one period of punishment works at δ = 0.99")
	}
	if len(OneShot(g, Punish(2), R(61, 100))) == 0 || len(OneShot(g, Punish(2), R(62, 100))) != 0 {
		t.Fatal("two periods of punishment: wrong threshold")
	}
	// δ^6 - 2δ + 1 is positive at δ = 0.5 and negative at δ = 0.51
	if len(OneShot(g, Punish(5), R(1, 2))) == 0 || len(OneShot(g, Punish(5), R(51, 100))) != 0 {
		t.Fatal("five periods of punishment: wrong threshold")
	}
}

func TestFriedman(t *testing.T) {
	g := PD()
	e := [2]*big.Rat{R(1, 1), R(1, 1)}
	l := Lottery{[][2]int{{1, 0}, {0, 0}}, []*big.Rat{R(1, 2), R(1, 2)}}
	v := l.Payoff(g)
	if v[0].Cmp(R(4, 1)) != 0 || v[1].Cmp(R(3, 2)) != 0 {
		t.Fatalf("payoff %v", v)
	}
	if b := FriedmanBound(g, v, e); b.Cmp(R(10, 11)) != 0 {
		t.Fatalf("bound %v", b)
	}
	if b := FriedmanExact(g, l, e); b.Cmp(R(4, 5)) != 0 {
		t.Fatalf("exact %v", b)
	}
	cc := Lottery{[][2]int{{0, 0}}, []*big.Rat{R(1, 1)}}
	if FriedmanBound(g, cc.Payoff(g), e).Cmp(R(5, 7)) != 0 || FriedmanExact(g, cc, e).Cmp(R(1, 2)) != 0 {
		t.Fatal("v = (3, 3)")
	}
}

func eighths() []*big.Rat {
	var ps []*big.Rat
	for k := int64(0); k <= 8; k++ {
		ps = append(ps, R(k, 8))
	}
	return ps
}

func abs(x *big.Rat) *big.Rat { return new(big.Rat).Abs(x) }

func minRat(xs ...*big.Rat) *big.Rat {
	m := xs[0]
	for _, x := range xs[1:] {
		if x.Cmp(m) < 0 {
			m = x
		}
	}
	return m
}

func TestCav(t *testing.T) {
	ps := eighths()
	one := R(1, 1)
	for _, c := range []struct {
		name   string
		g      Incomplete
		u, cav func(p *big.Rat) *big.Rat
	}{
		{"hide", Hide(),
			func(p *big.Rat) *big.Rat { return new(big.Rat).Mul(p, new(big.Rat).Sub(one, p)) },
			func(p *big.Rat) *big.Rat { return new(big.Rat).Mul(p, new(big.Rat).Sub(one, p)) }},
		{"reveal", Reveal(),
			func(p *big.Rat) *big.Rat { return new(big.Rat).Neg(new(big.Rat).Mul(p, new(big.Rat).Sub(one, p))) },
			func(p *big.Rat) *big.Rat { return new(big.Rat) }},
		{"reveal in part", RevealPart(),
			func(p *big.Rat) *big.Rat {
				f := new(big.Rat).Mul(R(4, 1), p)
				return minRat(f, new(big.Rat).Sub(R(4, 1), f), abs(new(big.Rat).Sub(f, R(2, 1))))
			},
			func(p *big.Rat) *big.Rat {
				f := new(big.Rat).Mul(R(4, 1), p)
				return minRat(f, one, new(big.Rat).Sub(R(4, 1), f))
			}},
		{"root n", RootN(),
			func(p *big.Rat) *big.Rat { return new(big.Rat) },
			func(p *big.Rat) *big.Rat { return new(big.Rat) }},
	} {
		var us []*big.Rat
		for _, p := range ps {
			u := c.g.U(p)
			if u.Cmp(c.u(p)) != 0 {
				t.Fatalf("%s: u(%v) = %v, want %v", c.name, p, u, c.u(p))
			}
			us = append(us, u)
		}
		for k, v := range Cav(ps, us) {
			if v.Cmp(c.cav(ps[k])) != 0 {
				t.Fatalf("%s: cav u(%v) = %v, want %v", c.name, ps[k], v, c.cav(ps[k]))
			}
		}
	}
}

// bound returns (C/√n) Σ_k √(p^k(1 - p^k)) for two states.
func bound(g Incomplete, n int, p float64) float64 {
	C := 0.0
	for k := 0; k < 2; k++ {
		for _, row := range g.G[k] {
			for _, x := range row {
				f, _ := x.Float64()
				C = math.Max(C, math.Abs(f))
			}
		}
	}
	return C / math.Sqrt(float64(n)) * 2 * math.Sqrt(p*(1-p))
}

func check(t *testing.T, name string, g Incomplete, n int, p *big.Rat, cav *big.Rat) (lo, hi float64) {
	t.Helper()
	br, err := g.Value(n, p)
	if err != nil {
		t.Fatalf("%s n = %d p = %v: %v", name, n, p, err)
	}
	lo, _ = br.Lo.Float64()
	hi, _ = br.Hi.Float64()
	c, _ := cav.Float64()
	pf, _ := p.Float64()
	if br.Lo.Cmp(br.Hi) > 0 || hi-lo > 1e-6 {
		t.Fatalf("%s n = %d p = %v: bracket [%v, %v]", name, n, p, lo, hi)
	}
	if hi < c-1e-12 || lo > c+bound(g, n, pf)+1e-12 {
		t.Fatalf("%s n = %d p = %v: [%v, %v] against cav u = %v", name, n, p, lo, hi, c)
	}
	return lo, hi
}

func TestValuesSmall(t *testing.T) {
	for _, p := range []*big.Rat{R(1, 4), R(1, 2), R(5, 8)} {
		br, err := Hide().Value(1, p)
		if err != nil {
			t.Fatal(err)
		}
		want := minRat(p, new(big.Rat).Sub(R(1, 1), p))
		if br.Lo.Cmp(want) < 0 || br.Hi.Cmp(want) > 0 {
			t.Fatalf("hide v_1(%v) in [%v, %v], want %v", p, br.Lo, br.Hi, want)
		}
	}
	lo, hi := check(t, "reveal", Reveal(), 2, R(1, 2), new(big.Rat))
	if lo > 1e-9 || hi < -1e-9 {
		t.Fatalf("reveal v_2(1/2) in [%v, %v]", lo, hi)
	}
	check(t, "hide", Hide(), 2, R(3, 8), R(15, 64))
	check(t, "reveal in part", RevealPart(), 2, R(1, 2), R(1, 1))
}

// TestCavTable prints v_n(p) for n = 1, ..., 4 and p = 0, 1/8, ..., 1 in the examples hide and reveal in part, and
// v_n(1/2) in the example of the order 1/√n. It takes about five minutes, so it runs only if REPEATED_TABLE is set;
// run it with -timeout 30m.
func TestCavTable(t *testing.T) {
	if os.Getenv("REPEATED_TABLE") == "" {
		t.Skip("set REPEATED_TABLE=1 to compute the table")
	}
	ps := eighths()
	for _, c := range []struct {
		name string
		g    Incomplete
	}{{"hide", Hide()}, {"reveal in part", RevealPart()}} {
		var us []*big.Rat
		for _, p := range ps {
			us = append(us, c.g.U(p))
		}
		cav := Cav(ps, us)
		for k, p := range ps {
			uf, _ := us[k].Float64()
			cf, _ := cav[k].Float64()
			line := ""
			for n := 1; n <= 4; n++ {
				var lo, hi float64
				if p.Sign() == 0 || p.Cmp(R(1, 1)) == 0 {
					lo, _ = us[k].Float64() // the state is known, and v_n is the value of its matrix
					hi = lo
				} else {
					lo, hi = check(t, c.name, c.g, n, p, cav[k])
				}
				line += " " + fmt6(lo) + "/" + fmt6(hi)
			}
			t.Logf("%s p = %v: u = %.6f, cav u = %.6f, v_1..v_4 =%s", c.name, p, uf, cf, line)
		}
	}
	for n := 1; n <= 4; n++ {
		lo, hi := check(t, "root n", RootN(), n, R(1, 2), new(big.Rat))
		s := math.Sqrt(float64(n))
		if lo < 1/(45*s) || lo < 1/(4*s)-1e-9 || hi > 1/(2*s)+1e-9 {
			t.Fatalf("root n: v_%d(1/2) in [%v, %v]", n, lo, hi)
		}
		t.Logf("root n: v_%d(1/2) in [%.6f, %.6f], 1/(4√n) = %.6f, 1/(2√n) = %.6f", n, lo, hi, 1/(4*s), 1/(2*s))
	}
}

func fmt6(x float64) string { return big.NewFloat(x).Text('f', 6) }
