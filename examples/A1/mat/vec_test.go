package mat

import (
	"math"
	"testing"
)

func near(a, b float64) bool { return math.Abs(a-b) < 1e-9 }

// The takings of the shop in Section 1.7, Example "A week of sales".
func TestDotShop(t *testing.T) {
	p := Vec{0.50, 2.00, 4.50, 1.25}
	days := []struct {
		q    Vec
		want float64
	}{
		{Vec{4, 1, 2, 3}, 16.75},
		{Vec{6, 0, 1, 2}, 10.00},
		{Vec{3, 2, 2, 5}, 20.75},
		{Vec{13, 3, 5, 10}, 47.50},
	}
	for _, d := range days {
		got, err := Dot(p, d.q)
		if err != nil || !near(got, d.want) {
			t.Errorf("Dot(p, %v) = %v, %v; want %v", d.q, got, err, d.want)
		}
	}
	if _, err := Dot(Vec{1, 2}, Vec{1, 2, 3}); err != ErrSize {
		t.Errorf("Dot of sizes 2 and 3: err = %v, want ErrSize", err)
	}
}

func TestAddScaleLength(t *testing.T) {
	w, err := Add(Scale(3, Vec{1, -1, 2}), Scale(-2, Vec{0, 1, 1}))
	if err != nil || w[0] != 3 || w[1] != -5 || w[2] != 4 {
		t.Errorf("3(1,-1,2) - 2(0,1,1) = %v, %v; want (3,-5,4)", w, err)
	}
	if got := Length(Vec{1, 2, 2}); !near(got, 3) {
		t.Errorf("Length(1,2,2) = %v, want 3", got)
	}
}

func TestAngle(t *testing.T) {
	a, err := Angle(Vec{4, 1, 2, 3}, Vec{3, 2, 2, 5})
	if err != nil || math.Abs(a*180/math.Pi-21.6) > 0.05 {
		t.Errorf("angle Monday, Wednesday = %v degrees, want about 21.6", a*180/math.Pi)
	}
	// acos is steep near 1, so the rounding of the quotient shows as about 1e-8 here.
	a, _ = Angle(Vec{1, 2}, Vec{2, 4})
	if a > 1e-6 {
		t.Errorf("angle of (1,2) and (2,4) = %v, want 0", a)
	}
	if _, err := Angle(Vec{0, 0}, Vec{1, 0}); err == nil {
		t.Error("angle with the zero vector: want an error")
	}
}

func TestCross(t *testing.T) {
	cases := []struct{ u, v, want Vec }{
		{Vec{-3, 2, 0}, Vec{-3, 0, 1}, Vec{2, 3, 6}},
		{Vec{1, 3, 0}, Vec{1, 1, 2}, Vec{6, -2, -2}},
		{Vec{1, 2, 3}, Vec{2, 4, 6}, Vec{0, 0, 0}},
	}
	for _, c := range cases {
		got, err := Cross(c.u, c.v)
		if err != nil {
			t.Fatal(err)
		}
		for i := range got {
			if got[i] != c.want[i] {
				t.Errorf("Cross(%v, %v) = %v, want %v", c.u, c.v, got, c.want)
				break
			}
		}
		du, _ := Dot(got, c.u)
		dv, _ := Dot(got, c.v)
		if du != 0 || dv != 0 {
			t.Errorf("Cross(%v, %v) is not orthogonal to both", c.u, c.v)
		}
	}
	// the triple product of Section 1.6: u . (v x w) = 12
	vw, _ := Cross(Vec{1, 3, 0}, Vec{1, 1, 2})
	if tp, _ := Dot(Vec{2, 0, 0}, vw); tp != 12 {
		t.Errorf("triple product = %v, want 12", tp)
	}
}
