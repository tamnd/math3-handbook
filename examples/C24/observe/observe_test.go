package observe

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C24/linsys"
)

// satellite returns the matrix A of eq:obsv-hill with omega = 1 and the
// state (r, r', s, s').
func satellite() linsys.Rat {
	return linsys.Ints([][]int64{{0, 1, 0, 0}, {3, 0, 0, 2}, {0, 0, 0, 1}, {0, -2, 0, 0}})
}

// The station of the angle sees the whole state, and the station of the
// distance and the station of the speed of the angle do not (sec:obsv-opening).
func TestSatelliteRanks(t *testing.T) {
	a := satellite()
	for _, tc := range []struct {
		row  []int64
		want int
	}{{[]int64{0, 0, 1, 0}, 4}, {[]int64{1, 0, 0, 0}, 3}, {[]int64{0, 0, 0, 1}, 3}} {
		c := linsys.Ints([][]int64{tc.row})
		if got := linsys.RankRat(ObsvRat(c, a)); got != tc.want {
			t.Errorf("C = %v: rank %d, want %d", tc.row, got, tc.want)
		}
	}
}

// ex:obsv-car: M_1 and M_2 of the car with y = x_1.
func TestGramianCar(t *testing.T) {
	a := linsys.Matrix{{0, 1}, {0, 0}}
	c := linsys.Matrix{{1, 0}}
	m1 := Gramian(c, a, 1, 100)
	want := linsys.Matrix{{1, 0.5}, {0.5, 1.0 / 3}}
	for i := range want {
		for j := range want[i] {
			if math.Abs(m1[i][j]-want[i][j]) > 1e-12 {
				t.Errorf("M_1[%d][%d] = %g, want %g", i, j, m1[i][j], want[i][j])
			}
		}
	}
	if d := linsys.Det(Gramian(c, a, 2, 100)); math.Abs(d-4.0/3) > 1e-12 {
		t.Errorf("det M_2 = %g, want 4/3", d)
	}
}

// eq:obsv-recover with exact data: the car of exr:obsv-known-control, and
// the satellite seen by the station of the angle.
func TestRecover(t *testing.T) {
	sat := satellite()
	as := linsys.New(4, 4)
	for i := range sat {
		for j := range sat[i] {
			as[i][j], _ = sat[i][j].Float64()
		}
	}
	for _, tc := range []struct {
		a, c linsys.Matrix
		x0   []float64
	}{
		{linsys.Matrix{{0, 1}, {0, 0}}, linsys.Matrix{{1, 0}}, []float64{1, 2}},
		{as, linsys.Matrix{{0, 0, 1, 0}}, []float64{0.1, 0, 0, 0}},
	} {
		x0 := linsys.Matrix{}
		for _, v := range tc.x0 {
			x0 = append(x0, []float64{v})
		}
		z := func(s float64) []float64 {
			y := linsys.Mul(linsys.Mul(tc.c, linsys.Expm(linsys.Scale(s, tc.a))), x0)
			return []float64{y[0][0]}
		}
		got := Recover(tc.c, tc.a, 1, 200, z)
		for i := range got {
			if math.Abs(got[i]-tc.x0[i]) > 1e-9 {
				t.Errorf("x0[%d] = %.12g, want %g", i, got[i], tc.x0[i])
			}
		}
	}
}

// The opening system of sec:obsv-external and exr:obsv-diagonal-parts.
func TestFourParts(t *testing.T) {
	a := linsys.Ints([][]int64{{0, 1}, {-2, -3}})
	b := linsys.Ints([][]int64{{0}, {1}})
	c := linsys.Ints([][]int64{{1, 1}})
	if n1, n2, n3, n4 := FourParts(a, b, c); n1 != 1 || n2 != 1 || n3 != 0 || n4 != 0 {
		t.Errorf("opening system: %d %d %d %d, want 1 1 0 0", n1, n2, n3, n4)
	}
	a = linsys.Ints([][]int64{{-1, 0, 0, 0}, {0, -2, 0, 0}, {0, 0, -3, 0}, {0, 0, 0, -4}})
	b = linsys.Ints([][]int64{{1}, {1}, {0}, {0}})
	c = linsys.Ints([][]int64{{1, 0, 1, 0}})
	if n1, n2, n3, n4 := FourParts(a, b, c); n1 != 1 || n2 != 1 || n3 != 1 || n4 != 1 {
		t.Errorf("diagonal system: %d %d %d %d, want 1 1 1 1", n1, n2, n3, n4)
	}
}

func scalars(v ...int64) []linsys.Rat {
	h := make([]linsys.Rat, len(v))
	for i, x := range v {
		h[i] = linsys.Ints([][]int64{{x}})
	}
	return h
}

// ex:obsv-fibonacci: h_1, ..., h_4 = 1, 1, 2, 3 give A = [[0, 1], [1, 1]],
// B = e_1 and C = [1 1], and the system gives all Fibonacci numbers.
func TestFibonacci(t *testing.T) {
	a, b, c := HoKalman(scalars(1, 1, 2, 3), 2)
	if !linsys.EqualRat(a, linsys.Ints([][]int64{{0, 1}, {1, 1}})) ||
		!linsys.EqualRat(b, linsys.Ints([][]int64{{1}, {0}})) ||
		!linsys.EqualRat(c, linsys.Ints([][]int64{{1, 1}})) {
		t.Fatalf("A = %v, B = %v, C = %v", a, b, c)
	}
	f, g := int64(1), int64(1)
	for k, h := range Markov(a, b, c, 40) {
		if h[0][0].Cmp(linsys.Ints([][]int64{{f}})[0][0]) != 0 {
			t.Fatalf("h_%d = %v, want %d", k+1, h[0][0], f)
		}
		f, g = g, f+g
	}
}

// ex:obsv-hankel-short: h_3 = 1 and all other h_k = 0. With K = 2 the
// rank of H_{2,2} is 1 < 3, and B = 0, C = 0 do not realize the sequence.
// With K = 3 the construction gives a system of dimension 3 for 1/s^3.
func TestHankelShort(t *testing.T) {
	h := scalars(0, 0, 1, 0, 0, 0)
	_, b, c := HoKalman(h, 2)
	if b[0][0].Sign() != 0 || c[0][0].Sign() != 0 {
		t.Errorf("K = 2: B = %v, C = %v, want 0 and 0", b, c)
	}
	a, b, c := HoKalman(h, 3)
	if len(a) != 3 {
		t.Fatalf("K = 3: dimension %d, want 3", len(a))
	}
	for k, m := range Markov(a, b, c, 10) {
		want := int64(0)
		if k == 2 {
			want = 1
		}
		if m[0][0].Cmp(linsys.Ints([][]int64{{want}})[0][0]) != 0 {
			t.Errorf("h_%d = %v, want %d", k+1, m[0][0], want)
		}
	}
}
