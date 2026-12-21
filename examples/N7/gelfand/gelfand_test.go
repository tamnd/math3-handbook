package gelfand

import (
	"math"
	"math/cmplx"
	"testing"
)

func TestConvolveNorm(t *testing.T) {
	x := Seq{Lo: -1, C: []float64{1, -2, 3}}
	y := Seq{Lo: 2, C: []float64{0.5, 4}}
	z := Convolve(x, y)
	if z.Lo != 1 || len(z.C) != 4 {
		t.Fatalf("support: %v", z)
	}
	want := []float64{0.5, 3, -6.5, 12}
	for i, w := range want {
		if z.C[i] != w {
			t.Errorf("z_%d = %v, want %v", z.Lo+i, z.C[i], w)
		}
	}
	if z.Norm() > x.Norm()*y.Norm() {
		t.Errorf("norm %v > %v", z.Norm(), x.Norm()*y.Norm())
	}
}

func TestInverseGeometric(t *testing.T) {
	// e_0 - e_1/2 has the inverse sum_n 2^(-n) e_n; with N samples the
	// computed c_n is 2^(-n) for 0 <= n <= N/2 and 2^(-n-N) for n < 0, up to
	// a factor 1/(1 - 2^(-N))
	x := Seq{Lo: 0, C: []float64{1, -0.5}}
	c, err := Inverse(x, 128)
	if err != nil {
		t.Fatal(err)
	}
	for n := -63; n <= 64; n++ {
		want := math.Pow(2, -float64(n))
		if n < 0 {
			want = math.Pow(2, -float64(n+128))
		}
		if cmplx.Abs(c[n+63]-complex(want, 0)) > 1e-15 {
			t.Errorf("c_%d = %v, want %v", n, c[n+63], want)
		}
	}
	// a truncated inverse times x is e_0 - 2^(-40) e_40
	y := Seq{Lo: 0, C: make([]float64, 40)}
	for n := range y.C {
		y.C[n] = real(c[n+63])
	}
	z := Convolve(x, y)
	for n := range z.C {
		want := 0.0
		switch n {
		case 0:
			want = 1
		case 40:
			want = -math.Pow(2, -40)
		}
		if math.Abs(z.C[n]-want) > 1e-15 {
			t.Errorf("(x*y)_%d = %v", n, z.C[n])
		}
	}
}

func TestInverseTwoPlusCos(t *testing.T) {
	// 2 + cos t = 2 e_0 + (e_1 + e_(-1))/2, and 1/f has c_n = (-r)^|n|/sqrt 3
	x := Seq{Lo: -1, C: []float64{0.5, 2, 0.5}}
	r := 2 - math.Sqrt(3)
	c, err := Inverse(x, 64)
	if err != nil {
		t.Fatal(err)
	}
	norm := 0.0
	for n := -31; n <= 32; n++ {
		want := math.Pow(-r, math.Abs(float64(n))) / math.Sqrt(3)
		if cmplx.Abs(c[n+31]-complex(want, 0)) > 1e-12 {
			t.Errorf("c_%d = %v, want %v", n, c[n+31], want)
		}
		norm += cmplx.Abs(c[n+31])
	}
	if math.Abs(norm-1) > 1e-12 {
		t.Errorf("norm of 1/f = %v, want 1", norm)
	}
	// the error in c_0 from 8 samples, by the aliasing formula of the text
	c8, err := Inverse(x, 8)
	if err != nil {
		t.Fatal(err)
	}
	r8 := math.Pow(r, 8)
	got := real(c8[3]) - 1/math.Sqrt(3)
	want := 2 / math.Sqrt(3) * r8 / (1 - r8)
	if math.Abs(got-want) > 1e-14 {
		t.Errorf("aliasing error %v, want %v", got, want)
	}
}

func TestInverseZero(t *testing.T) {
	// 1 + cos t vanishes at t = pi, a sample point when N is even
	x := Seq{Lo: -1, C: []float64{0.5, 1, 0.5}}
	if _, err := Inverse(x, 16); err != ErrZero {
		t.Errorf("err = %v, want ErrZero", err)
	}
}

func TestSqrt(t *testing.T) {
	m := Mat2{{5, 2}, {2, 2}}
	s6 := math.Sqrt(6)
	want := Mat2{{(4*s6 + 1) / 5, (2*s6 - 2) / 5}, {(2*s6 - 2) / 5, (s6 + 4) / 5}}
	e, err := SqrtEigen(m)
	if err != nil {
		t.Fatal(err)
	}
	n := SqrtNewton(m, 8)
	sq := e.Mul(e)
	for i := range 2 {
		for j := range 2 {
			if math.Abs(e[i][j]-want[i][j]) > 1e-14 {
				t.Errorf("eigen [%d][%d] = %v, want %v", i, j, e[i][j], want[i][j])
			}
			if math.Abs(n[i][j]-want[i][j]) > 1e-14 {
				t.Errorf("newton [%d][%d] = %v, want %v", i, j, n[i][j], want[i][j])
			}
			if math.Abs(sq[i][j]-m[i][j]) > 1e-13 {
				t.Errorf("square [%d][%d] = %v", i, j, sq[i][j])
			}
		}
	}
	if _, err := SqrtEigen(Mat2{{1, 2}, {2, 1}}); err != ErrNotPositive {
		t.Errorf("err = %v, want ErrNotPositive", err)
	}
}
