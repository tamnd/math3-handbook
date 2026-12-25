package schrodinger

import (
	"math"
	"testing"
)

func TestGroundState(t *testing.T) {
	e, err := RadialEigenvalues(0, 0.01, 200, 1)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(e[0]+0.25) > 1e-4 {
		t.Errorf("first eigenvalue %v, want -0.25", e[0])
	}
}

func TestSecondLevel(t *testing.T) {
	s, err := RadialEigenvalues(0, 0.01, 200, 2)
	if err != nil {
		t.Fatal(err)
	}
	p, err := RadialEigenvalues(1, 0.01, 200, 1)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(s[1]-p[0]) > 1e-4 {
		t.Errorf("n = 2: l = 0 gives %v, l = 1 gives %v", s[1], p[0])
	}
	if math.Abs(p[0]+0.0625) > 1e-4 {
		t.Errorf("n = 2, l = 1: %v, want -0.0625", p[0])
	}
}

func TestHermiteOrthonormal(t *testing.T) {
	const n, h, L = 30, 0.01, 14.0
	gram := make([][]float64, n+1)
	for i := range gram {
		gram[i] = make([]float64, n+1)
	}
	steps := int(math.Round(2 * L / h))
	for s := 0; s <= steps; s++ {
		x := -L + float64(s)*h
		p, err := Hermite(n, x)
		if err != nil {
			t.Fatal(err)
		}
		for i := range p {
			for j := range p {
				gram[i][j] += h * p[i] * p[j]
			}
		}
	}
	for i := range gram {
		for j := range gram[i] {
			want := 0.0
			if i == j {
				want = 1
			}
			if math.Abs(gram[i][j]-want) > 1e-12 {
				t.Errorf("<phi_%d, phi_%d> = %v", i, j, gram[i][j])
			}
		}
	}
}

func TestBadInput(t *testing.T) {
	if _, err := RadialMatrix(-1, 0.01, 10); err != ErrInput {
		t.Error("negative l accepted")
	}
	if _, err := RadialEigenvalues(0, 3, 1, 1); err != ErrInput {
		t.Error("empty grid accepted")
	}
	if _, err := Hermite(-1, 0); err != ErrInput {
		t.Error("negative n accepted")
	}
}
