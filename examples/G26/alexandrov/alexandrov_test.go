package alexandrov

import (
	"math"
	"math/big"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12f, want %.12f", name, got, want)
	}
	t.Logf("%-36s %.12f", name, got)
}

func regular(m int) []float64 {
	phi := make([]float64, m)
	for i := range phi {
		phi[i] = 2 * math.Pi * float64(i) / float64(m)
	}
	return phi
}

// Section 7.1: rectangles, with the normals e1, e2, -e1, -e2.
func TestRectangleClass(t *testing.T) {
	M := PolygonForm(regular(4))
	ev := SymEigen(M)
	for i, w := range []float64{2, 0, 0, -2} {
		near(t, "rectangles: eigenvalue of M", ev[i], w, 1e-9)
	}
	// R = 1 x 4 and S = 4 x 1 with a corner at 0.
	x := []float64{1, 4, 0, 0}
	y := []float64{4, 1, 0, 0}
	q := 0.0
	for i := range x {
		for j := range y {
			q += x[i] * M[i][j] * y[j]
		}
	}
	near(t, "rectangles: V(R, S)", q/2, 8.5, 1e-9)
}

// Section 7.4: the regular pentagon, M and A = P^(-1) M.
func TestPentagon(t *testing.T) {
	M := PolygonForm(regular(5))
	evM := SymEigen(M)
	near(t, "pentagon: top eigenvalue of M", evM[0], 2*math.Tan(math.Pi/5), 1e-9)
	near(t, "pentagon: second eigenvalue of M", evM[1], 0, 1e-9)
	near(t, "pentagon: third eigenvalue of M", evM[2], 0, 1e-9)
	near(t, "pentagon: least eigenvalue of M", evM[4],
		2*(math.Cos(4*math.Pi/5)-math.Cos(2*math.Pi/5))/math.Sin(2*math.Pi/5), 1e-9)
	h := []float64{1, 1, 1, 1, 1}
	ev := SymEigen(ScaledForm(M, h))
	phi := (1 + math.Sqrt(5)) / 2
	for i, w := range []float64{1, 0, 0, -phi, -phi} {
		near(t, "pentagon: eigenvalue of A", ev[i], w, 1e-9)
	}
}

// Exercise exr:alfe-hexagon.
func TestHexagon(t *testing.T) {
	M := PolygonForm(regular(6))
	ev := SymEigen(ScaledForm(M, []float64{1, 1, 1, 1, 1, 1}))
	for i, w := range []float64{1, 0, 0, -2, -2, -3} {
		near(t, "regular hexagon: eigenvalue of A", ev[i], w, 1e-9)
	}
	h := []float64{2, 3, 2, 3, 2, 3}
	for i := 0; i < 6; i++ {
		l := 0.0
		for j := 0; j < 6; j++ {
			l += M[i][j] * h[j]
		}
		near(t, "h = 2,3,...: edge length", l, map[bool]float64{true: 8 / math.Sqrt(3), false: 2 / math.Sqrt(3)}[i%2 == 0], 1e-9)
	}
	ev = SymEigen(ScaledForm(M, h))
	for i := range ev {
		t.Logf("h = 2,3,...: eigenvalue %d of A        %.12f", i+1, ev[i])
	}
	near(t, "h = 2,3,...: top eigenvalue", ev[0], 1, 1e-9)
	near(t, "h = 2,3,...: second", ev[1], 0, 1e-9)
	near(t, "h = 2,3,...: third", ev[2], 0, 1e-9)
	if ev[3] >= -1e-9 {
		t.Errorf("fourth eigenvalue %v is not negative", ev[3])
	}
}

// Section 7.4: the class of boxes in space, with C_3 = [-1, 1]^3.
func TestBoxClass(t *testing.T) {
	M := BoxForm([3]float64{2, 2, 2})
	near(t, "cube: M_12 (e1 and e2)", M[0][2], 1, 1e-12)
	near(t, "cube: M_11 (e1 and -e1)", M[0][1], 0, 1e-12)
	evM := SymEigen(M)
	for i, w := range []float64{4, 0, 0, 0, -2, -2} {
		near(t, "cube: eigenvalue of M", evM[i], w, 1e-9)
	}
	ev := SymEigen(ScaledForm(M, []float64{1, 1, 1, 1, 1, 1}))
	for i, w := range []float64{1, 0, 0, 0, -0.5, -0.5} {
		near(t, "cube: eigenvalue of A", ev[i], w, 1e-9)
	}
	// A box with sides 2, 4, 6: still one positive eigenvalue, equal to 1.
	ev = SymEigen(ScaledForm(BoxForm([3]float64{2, 4, 6}), []float64{1, 1, 2, 2, 3, 3}))
	for i := range ev {
		t.Logf("box 2 x 4 x 6: eigenvalue %d of A      %.12f", i+1, ev[i])
	}
	near(t, "box 2 x 4 x 6: top eigenvalue", ev[0], 1, 1e-9)
	if ev[1] > 1e-9 {
		t.Errorf("second eigenvalue %v is positive", ev[1])
	}
}

// Section 7.5: quermassintegrals of the box a x b x c and isoperimetry.
func TestBoxQuermass(t *testing.T) {
	a, b, c := 1.0, 2.0, 3.0
	W := []float64{a * b * c, 2 * (a*b + b*c + c*a) / 3, math.Pi * (a + b + c) / 3, 4 * math.Pi / 3}
	for i, w := range W {
		t.Logf("box 1 x 2 x 3: W_%d                  %.12f", i, w)
	}
	for i := 0; i < 4; i++ {
		for j := i + 1; j < 4; j++ {
			for k := j + 1; k < 4; k++ {
				l := float64(k-i) * math.Log(W[j])
				r := float64(k-j)*math.Log(W[i]) + float64(j-i)*math.Log(W[k])
				if l < r {
					t.Errorf("W_%d^%d < W_%d^%d W_%d^%d", j, k-i, i, k-j, k, j-i)
				}
			}
		}
	}
	S, V := 2*(a*b+b*c+c*a), a*b*c
	near(t, "box 1 x 2 x 3: S^3", S*S*S, 10648, 1e-9)
	near(t, "box 1 x 2 x 3: 36 pi V^2", 36*math.Pi*V*V, 1296*math.Pi, 1e-9)
	near(t, "box 1 x 2 x 3: W_1^3 / (W_0^2 W_3)", W[1]*W[1]*W[1]/(W[0]*W[0]*W[3]), 10648/(1296*math.Pi), 1e-12)
}

func rat(t *testing.T, name string, got *big.Rat, want string) {
	t.Helper()
	w, _ := new(big.Rat).SetString(want)
	if got.Cmp(w) != 0 {
		t.Errorf("%s: got %s, want %s", name, got.RatString(), want)
	}
	t.Logf("%-36s %s", name, got.RatString())
}

// Section 7.6: mixed discriminants of 2 x 2 and 3 x 3 matrices.
func TestDiscriminants(t *testing.T) {
	X := [][]int64{{1, 2}, {2, 1}}
	Y := [][]int64{{2, 1}, {1, 1}}
	I := [][]int64{{1, 0}, {0, 1}}
	rat(t, "D(X, X) = det X", MixedDiscriminant([][][]int64{X, X}), "-3")
	rat(t, "D(Y, Y) = det Y", MixedDiscriminant([][][]int64{Y, Y}), "1")
	rat(t, "D(X, Y)", MixedDiscriminant([][][]int64{X, Y}), "-1/2")
	rat(t, "D(X, I) = tr X / 2", MixedDiscriminant([][][]int64{X, I}), "1")
	Z := [][]int64{{3, 1}, {1, 1}}
	rat(t, "D(Z, Y)", MixedDiscriminant([][][]int64{Z, Y}), "3/2")
	rat(t, "D(Z, Z)", MixedDiscriminant([][][]int64{Z, Z}), "2")
	// D(e1 e1^T, A2, A3) = D(A2^(1), A3^(1)) / 3.
	E := [][]int64{{1, 0, 0}, {0, 0, 0}, {0, 0, 0}}
	A2 := [][]int64{{2, 1, 0}, {1, 3, 1}, {0, 1, 2}}
	A3 := [][]int64{{1, 0, 1}, {0, 2, 1}, {1, 1, 4}}
	left := MixedDiscriminant([][][]int64{E, A2, A3})
	right := MixedDiscriminant([][][]int64{{{3, 1}, {1, 2}}, {{2, 1}, {1, 4}}})
	right.Quo(right, big.NewRat(3, 1))
	rat(t, "D(e1 e1^T, A2, A3)", left, right.RatString())
	rat(t, "D(A2^(1), A3^(1)) / 3", right, "7/3")
}

// Section 7.6: D of diagonal matrices is per / n!, and exr:alfe-waerden.
func TestPermanent(t *testing.T) {
	a := [][]int64{{1, 2, 0}, {3, 1, 1}, {2, 0, 5}}
	var Ds [][][]int64
	for k := 0; k < 3; k++ {
		D := make([][]int64, 3)
		for i := range D {
			D[i] = make([]int64, 3)
			D[i][i] = a[k][i]
		}
		Ds = append(Ds, D)
	}
	per := Permanent(a)
	rat(t, "per(a)", new(big.Rat).SetInt(per), "39")
	rat(t, "D(diag rows of a)", MixedDiscriminant(Ds), "13/2")
	J := [][]int64{{1, 1, 1}, {1, 1, 1}, {1, 1, 1}}
	rat(t, "per(J_3)", new(big.Rat).SetInt(Permanent(J)), "6")
}

// Section 7.7: the poset 0 < 1 < 2, 3 < 4 < 5, 0 < 4.
func TestPoset(t *testing.T) {
	less := [][2]int{{0, 1}, {1, 2}, {3, 4}, {4, 5}, {0, 4}}
	total, N1 := ExtensionRows(6, less, 1)
	_, N4 := ExtensionRows(6, less, 4)
	near(t, "poset: linear extensions", float64(total), 16, 0)
	w1 := []int64{0, 4, 6, 4, 2, 0}
	w4 := []int64{0, 0, 6, 6, 4, 0}
	for i := 0; i < 6; i++ {
		near(t, "poset: N_i for the element 1", float64(N1[i]), float64(w1[i]), 0)
		near(t, "poset: N_i for the element 4", float64(N4[i]), float64(w4[i]), 0)
	}
	// Exercise exr:alfe-small-poset: 0 < 2, 1 < 2, 1 < 3.
	total, N := ExtensionRows(4, [][2]int{{0, 2}, {1, 2}, {1, 3}}, 1)
	near(t, "small poset: linear extensions", float64(total), 5, 0)
	for i, w := range []int64{3, 2, 0, 0} {
		near(t, "small poset: N_i for the element 1", float64(N[i]), float64(w), 0)
	}
}

// Section 7.8: the cut cube.
func TestCutCube(t *testing.T) {
	for _, c := range []float64{0.5, 1} {
		Q, L := CutCube(c)
		near(t, "cut cube: vol Q", HullVolume3(Q), 1, 1e-9)
		near(t, "cut cube: vol L", HullVolume3(L), 1-c*c*c/6, 1e-9)
		vQQL, vQLL := MixedVolumes3(Q, L)
		near(t, "cut cube: V(Q, Q, L)", vQQL, 1, 1e-9)
		near(t, "cut cube: V(Q, L, L)", vQLL, 1, 1e-9)
		var S [][3]float64
		for _, p := range Q {
			for _, q := range L {
				S = append(S, [3]float64{2*p[0] + 3*q[0], 2*p[1] + 3*q[1], 2*p[2] + 3*q[2]})
			}
		}
		near(t, "cut cube: vol(2Q + 3L)", HullVolume3(S), 125-27*c*c*c/6, 1e-9)
	}
}
