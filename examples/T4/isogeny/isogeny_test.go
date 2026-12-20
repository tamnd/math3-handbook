package isogeny

import (
	"math/big"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

func coeffs[E any](c *ellcurve.Curve[E]) []string {
	return []string{c.F.String(c.A2), c.F.String(c.A4), c.F.String(c.A6)}
}

func want(t *testing.T, got []string, w ...string) {
	t.Helper()
	if !slices.Equal(got, w) {
		t.Fatalf("got a2, a4, a6 = %v, want %v", got, w)
	}
}

// The 2-isogeny of y^2 = x^3 - x with kernel {O, (0, 0)} lands on y^2 = x^3 + 4x.
func TestTwoIsogenyX3MinusX(t *testing.T) {
	E := ellcurve.NewQ(0, 0, 0, -1, 0)
	k := OrderTwo(ellcurve.Rat(0, 1))
	D, err := Velu(E, k)
	if err != nil {
		t.Fatal(err)
	}
	want(t, coeffs(D), "0", "4", "0")
	// The kernels {O, (1, 0)} and {O, (-1, 0)} give the other two curves.
	for _, tc := range []struct {
		e  int64
		a6 string
	}{{1, "-14"}, {-1, "14"}} {
		D1, _ := Velu(E, OrderTwo(ellcurve.Rat(tc.e, 1)))
		want(t, coeffs(D1), "0", "-11", tc.a6)
	}
	img, err := Apply(E, D, k, E.PointInt(1, 0))
	if err != nil || !D.OnCurve(img) || img.X.Sign() != 0 {
		t.Fatalf("image of (1, 0) is %s, %v", D.FormatPoint(img), err)
	}
	// Over F_11 every point maps onto the new curve, and the kernel to O.
	E11 := ellcurve.NewFp(11, 0, 0, 0, -1, 0)
	k11 := OrderTwo(big.NewInt(0))
	D11, _ := Velu(E11, k11)
	pts, _ := E11.Points()
	for _, P := range pts {
		Q, err := Apply(E11, D11, k11, P)
		if err != nil || !D11.OnCurve(Q) {
			t.Fatalf("%s maps to %s", E11.FormatPoint(P), D11.FormatPoint(Q))
		}
		if !P.Inf && P.X.Sign() == 0 && !Q.Inf {
			t.Fatal("the kernel point does not map to O")
		}
	}
}

// For y^2 = x^3 + a x^2 + b x, Velu agrees with the curve of Chapter 4 after
// x -> x - a: here y^2 = x^3 + x^2 + x goes to (x + 1)(x^2 - 4).
func TestTwoIsogenyChapter4(t *testing.T) {
	E := ellcurve.NewQ(0, 1, 0, 1, 0)
	D, _ := Velu(E, OrderTwo(ellcurve.Rat(0, 1)))
	want(t, coeffs(D), "1", "-4", "-4")
}

// The rational 3-isogeny of y^2 = x^3 + 1 with kernel {O, (0, 1), (0, -1)}.
func TestThreeIsogenyQ(t *testing.T) {
	E := ellcurve.NewQ(0, 0, 0, 0, 1)
	D, _ := Velu(E, OrderThree(ellcurve.Rat(0, 1)))
	want(t, coeffs(D), "0", "0", "-27")
}

// The 3-isogenies of y^2 = x^3 + x + 1 over F_5 and over F_101.
func TestThreeIsogenyFp(t *testing.T) {
	cases := []struct {
		p     int64
		roots []string
		image [][]string
		count int
		j     []int64 // j-invariant of each image curve
		kern  []int   // rational points of each kernel
		img   []int   // size of the image of E(F_p)
	}{
		{5, []string{"1", "2"}, [][]string{{"0", "1", "1"}, {"0", "1", "4"}}, 9,
			[]int64{2, 2}, []int{1, 3}, []int{9, 3}},
		{101, []string{"17", "28"}, [][]string{{"0", "7", "62"}, {"0", "4", "84"}}, 105,
			[]int64{82, 15}, []int{1, 3}, []int{105, 35}},
	}
	for _, tc := range cases {
		E := ellcurve.NewFp(tc.p, 0, 0, 0, 1, 1)
		_, three := Roots(E, ellcurve.Fp(tc.p))
		var got []string
		for _, x := range three {
			got = append(got, x.String())
		}
		if !slices.Equal(got, tc.roots) {
			t.Fatalf("p = %d: roots of psi_3 %v", tc.p, got)
		}
		for i, x := range three {
			k := OrderThree(x)
			D, _ := Velu(E, k)
			want(t, coeffs(D), tc.image[i]...)
			pts, _ := D.Points()
			if len(pts) != tc.count {
				t.Fatalf("p = %d: image has %d points", tc.p, len(pts))
			}
			if j, err := jValue(D); err != nil || j != tc.j[i] {
				t.Fatalf("p = %d: j = %d, %v", tc.p, j, err)
			}
			src, _ := E.Points()
			kern, img := 0, map[string]bool{}
			for _, P := range src {
				Q, err := Apply(E, D, k, P)
				if err != nil || !D.OnCurve(Q) {
					t.Fatalf("p = %d: bad image", tc.p)
				}
				if Q.Inf {
					kern++
				}
				img[D.FormatPoint(Q)] = true
			}
			if kern != tc.kern[i] || len(img) != tc.img[i] {
				t.Fatalf("p = %d: kernel %d, image %d", tc.p, kern, len(img))
			}
		}
	}
}

// On y^2 = x^3 + 2 over F_7, where E[3] = E(F_7), the Weil pairing of
// P = (0, 3) and Q = (3, 1) is 4, a primitive cube root of 1.
func TestWeilThree(t *testing.T) {
	E := ellcurve.NewFp(7, 0, 0, 0, 0, 2)
	P, Q := E.PointInt(0, 3), E.PointInt(3, 1)
	PQ, _ := E.Add(P, Q)
	S := []ellcurve.Point[*big.Int]{P, Q, PQ}
	table := [][]int64{{1, 4, 4}, {2, 1, 2}, {2, 4, 1}}
	for i, A := range S {
		for j, B := range S {
			e, err := Weil(E, 3, A, B)
			if err != nil || e.Int64() != table[i][j] {
				t.Fatalf("e(%s, %s) = %v, %v", E.FormatPoint(A), E.FormatPoint(B), e, err)
			}
		}
	}
	// Bilinearity: e(aP + bQ, cP + dQ) = 4^(ad - bc) where defined.
	comb := func(a, b int64) ellcurve.Point[*big.Int] {
		X, _ := E.Mul(a, P)
		Y, _ := E.Mul(b, Q)
		Z, _ := E.Add(X, Y)
		return Z
	}
	pow := []int64{1, 4, 2}
	for a := range int64(3) {
		for b := range int64(3) {
			for c := range int64(3) {
				for d := range int64(3) {
					e, err := Weil(E, 3, comb(a, b), comb(c, d))
					if err != nil {
						continue
					}
					if e.Int64() != pow[((a*d-b*c)%3+3)%3] {
						t.Fatalf("bilinearity fails at %d %d %d %d", a, b, c, d)
					}
				}
			}
		}
	}
}

// The component of y^2 = x^3 + 2x + 3 in the 2-isogeny graph over F_101 is a
// volcano: a triangle 28, 30, 65 on top, three vertices below, six leaves.
func TestVolcano101(t *testing.T) {
	g, err := TwoGraph(ellcurve.NewFp(101, 0, 0, 0, 2, 3), 101)
	if err != nil {
		t.Fatal(err)
	}
	var js []int64
	for j := range g.Curve {
		js = append(js, j)
	}
	slices.Sort(js)
	if !slices.Equal(js, []int64{22, 27, 28, 30, 39, 45, 60, 62, 65, 68, 74, 98}) {
		t.Fatalf("vertices %v", js)
	}
	deg := map[int]int{}
	for _, j := range js {
		deg[len(g.Edges[j])]++
	}
	if deg[3] != 6 || deg[1] != 6 {
		t.Fatalf("degrees %v", deg)
	}
	for _, j := range []int64{28, 30, 65} {
		n := slices.Clone(g.Edges[j])
		slices.Sort(n)
		k := 0
		for _, m := range n {
			if m == 28 || m == 30 || m == 65 {
				k++
			}
		}
		if k != 2 {
			t.Fatalf("crater vertex %d has neighbours %v", j, n)
		}
	}
}
