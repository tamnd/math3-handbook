package essential

import (
	"math"
	"testing"
)

func sech2(c float64) func(float64) float64 {
	return func(x float64) float64 {
		s := 1 / math.Cosh(x)
		return -c * s * s
	}
}

func TestSechWell(t *testing.T) {
	// -6 sech^2 x has the eigenvalues -4 and -1 on the line.
	e, err := BoxEigenvalues(sech2(6), 20, 1e-3, 3)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(e[0]+4) > 1e-6 || math.Abs(e[1]+1) > 1e-6 {
		t.Errorf("eigenvalues %v, want -4 and -1", e[:2])
	}
	if e[2] <= 0 || e[2] > 0.1 {
		t.Errorf("third box eigenvalue %v, want a small positive number", e[2])
	}
}

func TestFreeBox(t *testing.T) {
	// The matrix of -d^2/dx^2 on (-L, L) has the eigenvalues
	// (4/h^2) sin^2(k pi h / (4L)), k = 1, 2, ...
	L, h := 1.0, 0.01
	e, err := BoxEigenvalues(func(float64) float64 { return 0 }, L, h, 5)
	if err != nil {
		t.Fatal(err)
	}
	for k, got := range e {
		s := math.Sin(float64(k+1) * math.Pi * h / (4 * L))
		want := 4 / (h * h) * s * s
		if math.Abs(got-want) > 1e-9*want {
			t.Errorf("k=%d: got %v, want %v", k+1, got, want)
		}
	}
}

func TestPeriodTwoGap(t *testing.T) {
	for _, a := range []float64{0.5, 1, 2} {
		b, err := Bands([]float64{a, -a}, 1000)
		if err != nil {
			t.Fatal(err)
		}
		r := math.Sqrt(a*a + 4)
		want := [][2]float64{{-r, -a}, {a, r}}
		if len(b) != 2 {
			t.Fatalf("a=%v: bands %v", a, b)
		}
		for i := range want {
			for j := 0; j < 2; j++ {
				if math.Abs(b[i][j]-want[i][j]) > 1e-12 {
					t.Errorf("a=%v: bands %v, want %v", a, b, want)
				}
			}
		}
	}
}

func TestFreeBand(t *testing.T) {
	b, err := Bands([]float64{0}, 1000)
	if err != nil {
		t.Fatal(err)
	}
	if len(b) != 1 || math.Abs(b[0][0]+2) > 1e-12 || math.Abs(b[0][1]-2) > 1e-12 {
		t.Errorf("bands %v, want [-2, 2]", b)
	}
}

func TestBandEdgesPeriodic(t *testing.T) {
	// The band edges are eigenvalues of H(0) or H(pi): there Delta = 2 or -2.
	v := []float64{1, -0.5, 2}
	b, err := Bands(v, 3000)
	if err != nil {
		t.Fatal(err)
	}
	if len(b) != 3 {
		t.Fatalf("bands %v, want three", b)
	}
	for _, band := range b {
		for _, e := range band {
			if d := math.Abs(Discriminant(v, e)); math.Abs(d-2) > 1e-9 {
				t.Errorf("edge %v has |Delta| = %v", e, d)
			}
		}
	}
}

func TestKronigPenney(t *testing.T) {
	// For alpha > 0 the band number m ends at k = m pi.
	b, err := BandSet(KronigPenney(5), 0.01, 4*math.Pi+0.2, 4000)
	if err != nil {
		t.Fatal(err)
	}
	if len(b) != 4 {
		t.Fatalf("bands %v, want four", b)
	}
	for m, band := range b {
		if math.Abs(band[1]-float64(m+1)*math.Pi) > 1e-12 {
			t.Errorf("band %d ends at %v", m+1, band[1])
		}
	}
}

func TestBadInput(t *testing.T) {
	if _, err := BoxEigenvalues(sech2(2), 0, 0.1, 1); err == nil {
		t.Error("L = 0 accepted")
	}
	if _, err := Bands(nil, 10); err == nil {
		t.Error("empty period accepted")
	}
}
