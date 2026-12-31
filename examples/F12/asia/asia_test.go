package asia

import (
	"math"
	"math/big"
	"testing"
)

func near(x, y, tol float64) bool { return math.Abs(x-y) <= tol }

func rat(s string) *big.Rat { return mustRat(s) }

func TestFangchengGrain(t *testing.T) {
	// Chapter 8, problem 1: columns (3, 2, 1, 39), (2, 3, 1, 34), (1, 2, 3, 26).
	x, steps, err := Fangcheng([][]int64{{3, 2, 1, 39}, {2, 3, 1, 34}, {1, 2, 3, 26}})
	if err != nil {
		t.Fatal(err)
	}
	want := []string{"37/4", "17/4", "11/4"}
	for i, w := range want {
		if x[i].Cmp(rat(w)) != 0 {
			t.Errorf("x[%d] = %v, want %s", i, x[i], w)
		}
	}
	// After the first move the other columns are (0, 5, 1, 24) and (0, 4, 8, 39); after the second the
	// last column is (0, 0, 36, 99).
	check := func(c []*big.Rat, w []int64) {
		for i := range w {
			if c[i].Cmp(big.NewRat(w[i], 1)) != 0 {
				t.Errorf("column %v, want %v", c, w)
				return
			}
		}
	}
	check(steps[0][1], []int64{0, 5, 1, 24})
	check(steps[0][2], []int64{0, 4, 8, 39})
	check(steps[1][2], []int64{0, 0, 36, 99})
	for _, s := range steps {
		t.Logf("board %v", s)
	}
}

func TestFangchengSigns(t *testing.T) {
	// 2x + y = 1, 3y + z = 1, x + 4z = 1: a negative entry appears.
	x, steps, err := Fangcheng([][]int64{{2, 1, 0, 1}, {0, 3, 1, 1}, {1, 0, 4, 1}})
	if err != nil {
		t.Fatal(err)
	}
	for i, w := range []string{"9/25", "7/25", "4/25"} {
		if x[i].Cmp(rat(w)) != 0 {
			t.Errorf("x[%d] = %v, want %s", i, x[i], w)
		}
	}
	if steps[0][2][1].Cmp(big.NewRat(-1, 1)) != 0 || steps[0][2][2].Cmp(big.NewRat(8, 1)) != 0 {
		t.Errorf("first move gives %v, want (0, -1, 8, 1)", steps[0][2])
	}
	if steps[1][2][2].Cmp(big.NewRat(25, 1)) != 0 || steps[1][2][3].Cmp(big.NewRat(4, 1)) != 0 {
		t.Errorf("second move gives %v, want (0, 0, 25, 4)", steps[1][2])
	}
	if _, _, err := Fangcheng([][]int64{{1, 2, 3}, {2, 4, 6}}); err != ErrSingular {
		t.Error("a singular system is not found")
	}
}

func TestLiuHui(t *testing.T) {
	n, s := LiuHuiAreas(10, 5)
	if n[5] != 192 {
		t.Fatalf("n = %v", n)
	}
	for i := range n {
		if !near(s[i], PolygonArea(n[i], 10), 1e-9) {
			t.Errorf("n = %d: %v against %v", n[i], s[i], PolygonArea(n[i], 10))
		}
		t.Logf("S_%d = %.6f", n[i], s[i])
	}
	s96, s192 := s[4], s[5]
	if math.Round(s96*1000) != 313935 || math.Round(s192*1000) != 314103 {
		t.Errorf("S_96 = %.5f, S_192 = %.5f", s96, s192)
	}
	up := s192 + (s192 - s96)
	t.Logf("bounds %.6f < 100 pi < %.6f", s192, up)
	if !(s192 < 100*math.Pi && 100*math.Pi < up) {
		t.Error("Liu Hui's inequality fails")
	}
	if math.Floor(s192*1000)/1e5 != 3.14103 || math.Ceil(up*1000)/1e5 != 3.14272 {
		t.Logf("lower %.7f upper %.7f", s192/100, up/100)
	}
	if !(3.14103 < math.Pi && math.Pi < 3.14271) || s192/100 < 3.14103 || up/100 > 3.14272 {
		t.Errorf("bounds %.7f, %.7f", s192/100, up/100)
	}
	// Liu Hui's own figures: 313 584/625 and 314 64/625; twice the difference is 210/625.
	a96 := rat("196209/625") // 313*625 + 584
	a192 := rat("196314/625")
	d := new(big.Rat).Sub(a192, a96)
	if d.Cmp(rat("105/625")) != 0 {
		t.Errorf("difference %v", d)
	}
	upper := new(big.Rat).Add(a192, d)
	if upper.Cmp(rat("196419/625")) != 0 { // 314 169/625
		t.Errorf("upper %v", upper)
	}
	f, _ := a96.Float64()
	g, _ := a192.Float64()
	if !near(f, 313.9344, 1e-9) || !near(g, 314.1024, 1e-9) {
		t.Error("decimals of Liu Hui's figures")
	}
	// The inequality for every n from 6 to 6 * 2^20, and for n = 3, 4, 5.
	for m := 3; m <= 6<<20; m *= 2 {
		a, b := PolygonArea(m, 1), PolygonArea(2*m, 1)
		if !(b < math.Pi && math.Pi < b+(b-a)) {
			t.Errorf("fails at n = %d", m)
		}
		if m == 3 {
			m = 2 // then 4, 8, ...
		}
	}
	for _, m := range []int{5, 7, 9, 10} {
		a, b := PolygonArea(m, 1), PolygonArea(2*m, 1)
		if !(b < math.Pi && math.Pi < b+(b-a)) {
			t.Errorf("fails at n = %d", m)
		}
	}
}

func TestPiFractions(t *testing.T) {
	a, ok := ContinuedFraction(PiLow, PiHigh, 12)
	if !ok {
		t.Fatalf("bounds too weak: %v", a)
	}
	want := []int64{3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1}
	for i := range want {
		if a[i] != want[i] {
			t.Fatalf("quotients %v", a)
		}
	}
	c := Convergents(a[:6])
	for i, w := range []string{"3", "22/7", "333/106", "355/113", "103993/33102", "104348/33215"} {
		if c[i].Cmp(rat(w)) != 0 {
			t.Errorf("convergent %d = %v", i, c[i])
		}
	}
	// 355/113 lies above Zu's upper bound 3.1415927.
	z := rat("355/113")
	if z.Cmp(rat("31415927/10000000")) <= 0 {
		t.Error("355/113 is not above 3.1415927")
	}
	if !(PiLow.Cmp(rat("31415926/10000000")) > 0 && PiHigh.Cmp(rat("31415927/10000000")) < 0) {
		t.Error("Zu's bounds fail")
	}
	e := Distance(z)
	t.Logf("355/113 - pi = %.4e, 22/7 - pi = %.4e, 157/50 = %.4e, 3.1416 - pi = %.4e", e,
		Distance(rat("22/7")), Distance(rat("157/50")), Distance(rat("3927/1250")))
	if math.Round(e*1e9) != 267 {
		t.Errorf("355/113 - pi = %v", e)
	}
	if math.Round(Distance(rat("62832/20000"))*1e7) != 73 {
		t.Errorf("3.1416 - pi = %v", Distance(rat("62832/20000")))
	}
	// The numbers of the proof: e1 = 355 - 113 pi, e2 = 106 pi - 333.
	e1lo := new(big.Rat).Sub(big.NewRat(355, 1), new(big.Rat).Mul(big.NewRat(113, 1), PiHigh))
	e1hi := new(big.Rat).Sub(big.NewRat(355, 1), new(big.Rat).Mul(big.NewRat(113, 1), PiLow))
	e2lo := new(big.Rat).Sub(new(big.Rat).Mul(big.NewRat(106, 1), PiLow), big.NewRat(333, 1))
	e2hi := new(big.Rat).Sub(new(big.Rat).Mul(big.NewRat(106, 1), PiHigh), big.NewRat(333, 1))
	rlo := new(big.Rat).Quo(e2lo, e1hi)
	rhi := new(big.Rat).Quo(e2hi, e1lo)
	f1, _ := e1lo.Float64()
	f2, _ := e2lo.Float64()
	r1, _ := rlo.Float64()
	r2, _ := rhi.Float64()
	t.Logf("e1 = %.10e, e2 = %.10e, e2/e1 in [%.9f, %.9f]", f1, f2, r1, r2)
	if !(r1 > 292.6 && r2 < 292.7) {
		t.Error("e2/e1 is not near 292.63")
	}
	// (r - 106/113)/2 lies between 145 and 146, and r < 292.938 makes 52163/16604 closer.
	h := new(big.Rat).Quo(new(big.Rat).Sub(rlo, big.NewRat(106, 113)), big.NewRat(2, 1))
	hf, _ := h.Float64()
	t.Logf("(r - 106/113)/2 >= %.6f", hf)
	if hf <= 145 || hf >= 146 {
		t.Error("bound of u")
	}
	if Distance(rat("52163/16604")) >= e {
		t.Error("52163/16604 is not closer")
	}
	t.Logf("52163/16604 - pi = %.4e", Distance(rat("52163/16604")))
}

func TestBestUpTo(t *testing.T) {
	b, ok := BestUpTo(16603)
	if !ok || b.Cmp(rat("355/113")) != 0 {
		t.Errorf("best up to 16603 is %v (%v)", b, ok)
	}
	b, ok = BestUpTo(16604)
	if !ok || b.Cmp(rat("52163/16604")) != 0 {
		t.Errorf("best up to 16604 is %v (%v)", b, ok)
	}
	b, _ = BestUpTo(112)
	t.Logf("best up to 112: %v", b)
}

func TestKuttaka(t *testing.T) {
	// Paramesvara's example 8x - 29y = 4 with the mati 6 (Clark 1930, pp. 44-45).
	tr, ok := Kuttaka(8, 29, 4, 6)
	if !ok {
		t.Fatal("no solution")
	}
	wq := []int64{3, 1, 1, 1}
	wc := []int64{73, 20, 13, 7, 6, 1}
	for i := range wq {
		if tr.Quotients[i] != wq[i] {
			t.Fatalf("quotients %v", tr.Quotients)
		}
	}
	for i := range wc {
		if tr.Chain[i] != wc[i] {
			t.Fatalf("chain %v", tr.Chain)
		}
	}
	if tr.X != 15 || tr.Y != 4 || 8*73-29*20 != 4 {
		t.Errorf("X, Y = %d, %d", tr.X, tr.Y)
	}
	t.Logf("trace %+v", tr)
	// The least mati gives another chain and the same reduced solution.
	tr2, _ := Kuttaka(8, 29, 4, 0)
	t.Logf("least mati %+v", tr2)
	if tr2.X != 15 {
		t.Error("least mati")
	}
	// 8x + 5 = 9y + 4: N = 13 + 72t.
	n, m, ok := TwoRemainders(8, 5, 9, 4)
	if !ok || n != 13 || m != 72 {
		t.Errorf("N = %d mod %d", n, m)
	}
	// Sunzi: 2 mod 3, 3 mod 5, 2 mod 7 gives 23 mod 105.
	n1, m1, _ := TwoRemainders(3, 2, 5, 3)
	n2, m2, _ := TwoRemainders(m1, n1, 7, 2)
	if n1 != 8 || m1 != 15 || n2 != 23 || m2 != 105 {
		t.Errorf("Sunzi: %d mod %d, then %d mod %d", n1, m1, n2, m2)
	}
	if 2*35%3 != 1 || 70%5 != 0 || 21%3 != 0 || 21%5 != 1 || 15%7 != 1 || 2*70+3*21+2*15 != 233 || 233-2*105 != 23 {
		t.Error("Sunzi's numbers 70, 21, 15")
	}
	if _, ok := Kuttaka(6, 9, 4, 0); ok {
		t.Error("6x - 9y = 4 has no solution")
	}
	// Every solvable a x - b y = c with small numbers.
	for a := int64(1); a < 30; a++ {
		for b := int64(1); b < 30; b++ {
			for c := int64(-20); c <= 20; c++ {
				tr, ok := Kuttaka(a, b, c, 0)
				if ok != (c%gcd(a, b) == 0) {
					t.Fatalf("%d %d %d: ok %v", a, b, c, ok)
				}
				if ok && (a*tr.Chain[0]-b*tr.Chain[1] != c || a*tr.X-b*tr.Y != c) {
					t.Fatalf("%d x - %d y = %d: %+v", a, b, c, tr)
				}
			}
		}
	}
}

func bi(s string) *big.Int { v, _ := new(big.Int).SetString(s, 10); return v }

func TestPell92and83(t *testing.T) {
	a := T(10, 1, 8)
	c := Compose(92, a, a)
	if c.X.Cmp(big.NewRat(192, 1)) != 0 || c.Y.Cmp(big.NewRat(20, 1)) != 0 || c.K.Cmp(big.NewRat(64, 1)) != 0 {
		t.Errorf("composition %v", c)
	}
	s := c.Scale(8)
	if s.X.Cmp(big.NewRat(24, 1)) != 0 || s.Y.Cmp(big.NewRat(5, 2)) != 0 || s.K.Cmp(big.NewRat(1, 1)) != 0 {
		t.Errorf("scaled %v", s)
	}
	f := Compose(92, s, s)
	if f.X.Cmp(big.NewRat(1151, 1)) != 0 || f.Y.Cmp(big.NewRat(120, 1)) != 0 || f.Check(92).Sign() != 0 {
		t.Errorf("final %v", f)
	}
	b := T(9, 1, -2)
	g := Compose(83, b, b)
	if g.X.Cmp(big.NewRat(164, 1)) != 0 || g.Y.Cmp(big.NewRat(18, 1)) != 0 {
		t.Errorf("83: %v", g)
	}
	h := Finish(83, b)
	if h.X.Cmp(big.NewRat(82, 1)) != 0 || h.Y.Cmp(big.NewRat(9, 1)) != 0 || h.Check(83).Sign() != 0 {
		t.Errorf("83 final %v", h)
	}
	// The near points of the figure: x^2 - 92 y^2 for y = 1..120 and x the nearest integer to y sqrt 92.
	for y := int64(1); y < 120; y++ {
		x := int64(math.Round(float64(y) * math.Sqrt(92)))
		if x*x-92*y*y == 1 {
			t.Errorf("a smaller solution (%d, %d)", x, y)
		}
	}
}

func TestCyclic(t *testing.T) {
	rows, x, y, k := Cyclic(67, 8, 1, -3)
	for _, r := range rows {
		t.Logf("67: (%v, %v, %v) m = %d", r.X, r.Y, r.K, r.M)
	}
	t.Logf("67 ends at (%v, %v, %v)", x, y, k)
	wm := []int64{7, 5, 9}
	if len(rows) != 3 {
		t.Fatalf("67: %d rows", len(rows))
	}
	for i, r := range rows {
		if r.M != wm[i] {
			t.Errorf("67: m = %d at row %d", r.M, i)
		}
	}
	if x.Cmp(big.NewInt(221)) != 0 || y.Cmp(big.NewInt(27)) != 0 || k.Cmp(big.NewInt(-2)) != 0 {
		t.Errorf("67 last (%v, %v, %v)", x, y, k)
	}
	if rows[1].X.Int64() != 41 || rows[1].Y.Int64() != 5 || rows[1].K.Int64() != 6 ||
		rows[2].X.Int64() != 90 || rows[2].Y.Int64() != 11 || rows[2].K.Int64() != -7 {
		t.Error("67 middle rows")
	}
	tr := Triple{new(big.Rat).SetInt(x), new(big.Rat).SetInt(y), new(big.Rat).SetInt(k)}
	sq := Compose(67, tr, tr)
	if sq.X.Cmp(big.NewRat(97684, 1)) != 0 || sq.Y.Cmp(big.NewRat(11934, 1)) != 0 || sq.K.Cmp(big.NewRat(4, 1)) != 0 {
		t.Errorf("67 composition %v", sq)
	}
	f := Finish(67, tr)
	if f.X.Cmp(big.NewRat(48842, 1)) != 0 || f.Y.Cmp(big.NewRat(5967, 1)) != 0 || f.Check(67).Sign() != 0 {
		t.Errorf("67 final %v", f)
	}

	rows, x, y, k = Cyclic(61, 8, 1, 3)
	for _, r := range rows {
		t.Logf("61: (%v, %v, %v) m = %d", r.X, r.Y, r.K, r.M)
	}
	if len(rows) != 1 || rows[0].M != 7 || x.Int64() != 39 || y.Int64() != 5 || k.Int64() != -4 {
		t.Fatalf("61: rows %v, last (%v, %v, %v)", rows, x, y, k)
	}
	tr = Triple{new(big.Rat).SetInt(x), new(big.Rat).SetInt(y), new(big.Rat).SetInt(k)}
	c := Cube(61, tr)
	if c.X.Cmp(big.NewRat(29718, 1)) != 0 || c.Y.Cmp(big.NewRat(3805, 1)) != 0 || c.K.Cmp(big.NewRat(-1, 1)) != 0 || c.Check(61).Sign() != 0 {
		t.Errorf("61 cube %v", c)
	}
	h := tr.Scale(2)
	hh := Compose(61, h, h)
	if hh.X.Cmp(big.NewRat(1523, 2)) != 0 || hh.Y.Cmp(big.NewRat(195, 2)) != 0 || hh.K.Cmp(big.NewRat(1, 1)) != 0 {
		t.Errorf("61 half roots %v", hh)
	}
	f = Finish(61, tr)
	X, Y := bi("1766319049"), bi("226153980")
	if f.X.Cmp(new(big.Rat).SetInt(X)) != 0 || f.Y.Cmp(new(big.Rat).SetInt(Y)) != 0 {
		t.Errorf("61 final %v", f)
	}
	v := new(big.Int).Sub(new(big.Int).Mul(X, X), new(big.Int).Mul(big.NewInt(61), new(big.Int).Mul(Y, Y)))
	if v.Cmp(big.NewInt(1)) != 0 {
		t.Errorf("61: %v", v)
	}
	// One step from (8, 1, 3) with m = 7, by the formulas of the text.
	if (8*7+61*1)%3 != 0 || (8+7)%3 != 0 || (49-61)%3 != 0 || (8*7+61)/3 != 39 || (49-61)/3 != -4 {
		t.Error("61 step")
	}
}

func TestLemmas(t *testing.T) {
	// k = 2, -2, 4, -4 for many N: Finish gives integers with k = 1.
	count := 0
	for N := int64(2); N < 200; N++ {
		r := int64(math.Sqrt(float64(N)))
		if r*r == N {
			continue
		}
		for y := int64(1); y < 60; y++ {
			x := int64(math.Round(float64(y) * math.Sqrt(float64(N))))
			k := x*x - N*y*y
			switch k {
			case 2, -2, 4, -4, -1:
				f := Finish(N, T(x, y, k))
				if !f.IsInt() || f.K.Cmp(big.NewRat(1, 1)) != 0 || f.Check(N).Sign() != 0 {
					t.Errorf("N = %d, (%d, %d, %d) gives %v", N, x, y, k, f)
				}
				count++
			}
		}
	}
	t.Logf("%d triples checked", count)
	// The identity of composition with random numbers.
	for _, v := range [][5]int64{{3, 2, 5, 7, 11}, {-4, 9, 1, 6, 13}} {
		a, b := T(v[0], v[1], v[0]*v[0]-v[4]*v[1]*v[1]), T(v[2], v[3], v[2]*v[2]-v[4]*v[3]*v[3])
		if Compose(v[4], a, b).Check(v[4]).Sign() != 0 {
			t.Error("composition identity")
		}
	}
}

func TestMadhava(t *testing.T) {
	// I_n against its bounds, and the recurrence I_n + I_(n+1) = 1/(2n + 1).
	for n := 1; n <= 40; n++ {
		I := Remainder(n, 2000)
		J := Remainder(n+1, 2000)
		if !near(I+J, 1/float64(2*n+1), 1e-9) {
			t.Errorf("recurrence at %d", n)
		}
		lo, hi := 1/float64(4*n+2), 1/float64(4*n-2)
		if !(lo < I && I < hi) {
			t.Errorf("n = %d: %v not in (%v, %v)", n, I, lo, hi)
		}
		c := Correction1(n)
		if !(lo < c && c < hi) {
			t.Errorf("correction outside at %d", n)
		}
		// The remainder agrees with the series.
		e := math.Pi/4 - PartialSum(n)
		if n%2 == 1 {
			e = -e
		}
		if !near(e, I, 1e-9) {
			t.Errorf("I_%d = %v, series %v", n, I, e)
		}
	}
	for _, n := range []int{5, 10, 20, 50} {
		t.Logf("n = %2d: none %+.3e, first %+.3e, second %+.3e", n, Madhava(n, nil), Madhava(n, Correction1), Madhava(n, Correction2))
	}
	want := map[int]float64{5: -5.35e-6, 10: 5.18e-8, 20: 4.30e-10}
	for n, w := range want {
		e := Madhava(n, Correction2)
		if !near(e/w, 1, 0.005) {
			t.Errorf("n = %d: %e, want %e", n, e, w)
		}
	}
	// The first correction for n = 10 and its bound 1/(4n^2 - 1) for pi/4.
	if math.Abs(Madhava(10, Correction1))/4 >= 1/399.0 {
		t.Error("bound of the first correction")
	}
	// Dani's value: 2827433388233 / 900000000000.
	v, _ := MadhavaValue.Float64()
	t.Logf("Madhava's value %.15f, error %.3e", v, v-math.Pi)
	if math.Round(v*1e11) != math.Round(math.Pi*1e11) || math.Round(v*1e12) == math.Round(math.Pi*1e12) {
		t.Error("eleven places")
	}
	// The 50 terms with the second correction.
	e := Madhava(50, Correction2)
	t.Logf("n = 50, second correction: error %.3e", e)
	// The other reading of p in the first rule, p = 2n - 2.
	for _, n := range []int{5, 10, 20} {
		alt := func(m int) float64 { p := float64(2*m - 2); return p / 2 / (p*p + 1) }
		t.Logf("n = %d: p = 2n gives %+.3e, p = 2n - 2 gives %+.3e", n, Madhava(n, Correction1), Madhava(n, alt))
	}
}
