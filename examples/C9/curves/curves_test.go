package curves

import "testing"

func TestCounts(t *testing.T) {
	for _, c := range []struct {
		E    Curve
		want int64
	}{{PrimeCurve, 1021}, {SuperCurve, 1020}, {AnomCurve, 1019}} {
		if got := c.E.Count(); got != c.want {
			t.Errorf("count of %v = %d, want %d", c.E, got, c.want)
		}
		if got := int64(len(c.E.Points())) + 1; got != c.want {
			t.Errorf("listed points of %v = %d, want %d", c.E, got, c.want)
		}
	}
}

func TestDouble(t *testing.T) {
	P := Point{X: 2, Y: 166}
	if !PrimeCurve.On(P) {
		t.Fatal("(2,166) is not on the prime curve")
	}
	if Q, _ := PrimeCurve.Add(P, P); Q != (Point{X: 974, Y: 532}) {
		t.Errorf("2(2,166) = %v", Q)
	}
}

func TestPairingBaseOrder(t *testing.T) {
	if !SuperCurve.On(PairingBase) || SuperCurve.Order(PairingBase) != 17 {
		t.Errorf("(568,136) has order %d", SuperCurve.Order(PairingBase))
	}
}

func TestEdwards(t *testing.T) {
	E := Ed34
	if Legendre(E.D, E.P) != -1 {
		t.Fatal("d is a square")
	}
	pts := E.Points()
	if len(pts) != 1004 {
		t.Fatalf("count %d", len(pts))
	}
	M := MontgomeryOf(E)
	if M.A != 1019-33 || M.B != 1019-31 {
		t.Errorf("A, B = %d, %d", M.A, M.B)
	}
	seen := map[Point]bool{}
	for _, Q := range pts {
		if !E.On(Q) || !M.On(E.Psi(Q)) {
			t.Fatalf("point %v", Q)
		}
		seen[E.Psi(Q)] = true
	}
	if len(seen) != 1004 {
		t.Errorf("psi is not injective")
	}
	for _, Q1 := range pts {
		for _, Q2 := range pts {
			S, ok := E.Add(Q1, Q2)
			if !ok || !E.On(S) {
				t.Fatalf("sum of %v and %v fails", Q1, Q2)
			}
			if E.Psi(S) != M.Add(E.Psi(Q1), E.Psi(Q2)) {
				t.Fatalf("psi is not additive at %v, %v", Q1, Q2)
			}
		}
	}
	orders := map[EPoint]int64{{0, 1018}: 2, {1, 0}: 4, {2, 138}: 1004, {2, 881}: 1004,
		{3, 348}: 502, {3, 671}: 251, {4, 200}: 1004, {4, 819}: 1004}
	for Q, n := range orders {
		if got := E.Order(Q); got != n {
			t.Errorf("order of %v = %d, want %d", Q, got, n)
		}
	}
	if S, _ := E.Add(EPoint{2, 138}, EPoint{3, 671}); S != (EPoint{642, 467}) {
		t.Errorf("(2,138)+(3,671) = %v", S)
	}
	if S, _ := E.Add(EPoint{3, 671}, EPoint{3, 671}); S != (EPoint{620, 94}) {
		t.Errorf("2(3,671) = %v", S)
	}
	if E.Psi(EPoint{3, 671}) != (Point{X: 72, Y: 24}) {
		t.Errorf("psi(3,671) = %v", E.Psi(EPoint{3, 671}))
	}
}

func TestSquareD(t *testing.T) {
	// For a square d some pair of points has a zero denominator.
	E := Edwards{D: 4, P: 1019}
	bad := 0
	pts := E.Points()
	for _, Q1 := range pts {
		for _, Q2 := range pts {
			if _, ok := E.Add(Q1, Q2); !ok {
				bad++
			}
		}
	}
	if bad == 0 {
		t.Error("no exceptional pair for d = 4")
	}
}

func TestXLadder(t *testing.T) {
	M := MontgomeryOf(Ed34)
	G := Ed34.Psi(EPoint{3, 671})
	for n := int64(1); n < 251; n++ {
		u, ok := M.XLadder(n, G.X)
		if !ok || u != M.Mul(n, G).X {
			t.Fatalf("ladder %d: %d, want %d", n, u, M.Mul(n, G).X)
		}
	}
	if _, ok := M.XLadder(251, G.X); ok {
		t.Error("251 G is not O")
	}
	want := []int64{72, 503, 962, 1005}
	for i, n := range []int64{1, 2, 5, 11} {
		if u, _ := M.XLadder(n, G.X); u != want[i] {
			t.Errorf("u(%dG) = %d, want %d", n, u, want[i])
		}
	}
}
