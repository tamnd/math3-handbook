package rot3

import (
	"math"
	"reflect"
	"testing"
)

const tol = 1e-9

// Rodrigues and AxisAngle undo each other, and the result is a rotation.
func TestRoundTrip(t *testing.T) {
	for _, n := range []Vec{{1, 0, 0}, {1, 2, 3}, {-2, 0.5, 1}, {0, 1, Phi}} {
		for _, th := range []float64{0.3, 1, 2, 3, math.Pi} {
			R := Rodrigues(n, th)
			if !Close(Mul(R, Transpose(R)), Identity, tol) || math.Abs(Det(R)-1) > tol {
				t.Fatalf("not a rotation: n = %v, theta = %v", n, th)
			}
			m, a := AxisAngle(R)
			if !Close(Rodrigues(m, a), R, 1e-7) {
				t.Errorf("n = %v, theta = %v: got axis %v, angle %v", n, th, m, a)
			}
			if v := Apply(R, Unit(n)); math.Abs(v[0]-Unit(n)[0])+math.Abs(v[1]-Unit(n)[1])+math.Abs(v[2]-Unit(n)[2]) > tol {
				t.Errorf("R does not fix its axis")
			}
		}
	}
}

// The turn by 2 pi/3 about (1, 1, 1) is the permutation matrix Cycle.
func TestCycle(t *testing.T) {
	if !Close(Rodrigues(Vec{1, 1, 1}, 2*math.Pi/3), Cycle, tol) {
		t.Error("Rodrigues((1,1,1), 2pi/3) is not Cycle")
	}
	n, a := AxisAngle(Cycle)
	s := 1 / math.Sqrt(3)
	if math.Abs(a-2*math.Pi/3) > tol || math.Abs(n[0]-s)+math.Abs(n[1]-s)+math.Abs(n[2]-s) > tol {
		t.Errorf("AxisAngle(Cycle) = %v, %v", n, a)
	}
}

// The three groups of the solids have the orders 12, 24, 60 and the class
// sizes of A4, S4, A5.
func TestGroups(t *testing.T) {
	cases := []struct {
		name    string
		gens    []Mat
		order   int
		classes []int
	}{
		{"tetrahedral", Tetrahedral(), 12, []int{1, 3, 4, 4}},
		{"octahedral", Octahedral(), 24, []int{1, 3, 6, 6, 8}},
		{"icosahedral", Icosahedral(), 60, []int{1, 12, 12, 15, 20}},
	}
	for _, c := range cases {
		G, ok := Closure(c.gens, tol, 200)
		if !ok || len(G) != c.order {
			t.Errorf("%s: %d elements, ok = %v", c.name, len(G), ok)
			continue
		}
		if got := ClassSizes(G, tol); !reflect.DeepEqual(got, c.classes) {
			t.Errorf("%s: class sizes %v, want %v", c.name, got, c.classes)
		}
	}
}

// The 60 icosahedral rotations: 1 identity, 15 half turns, 20 of order 3 and
// 24 of order 5, with the angles 2 pi/5 and 4 pi/5 in two classes of 12.
func TestIcosahedralOrders(t *testing.T) {
	G, _ := Closure(Icosahedral(), tol, 200)
	count := map[int]int{}
	for _, g := range G {
		count[Order(g, tol, 10)]++
	}
	want := map[int]int{1: 1, 2: 15, 3: 20, 5: 24}
	if !reflect.DeepEqual(count, want) {
		t.Errorf("orders %v, want %v", count, want)
	}
	small := 0
	for _, g := range G {
		if _, a := AxisAngle(g); math.Abs(a-2*math.Pi/5) < 1e-7 {
			small++
		}
	}
	if small != 12 {
		t.Errorf("%d rotations by 2pi/5, want 12", small)
	}
}

// With -I the cube group has 48 elements, and half of them have determinant -1.
func TestFullCube(t *testing.T) {
	gens := append(Octahedral(), Mat{{-1, 0, 0}, {0, -1, 0}, {0, 0, -1}})
	G, ok := Closure(gens, tol, 200)
	neg := 0
	for _, g := range G {
		if Det(g) < 0 {
			neg++
		}
	}
	if !ok || len(G) != 48 || neg != 24 {
		t.Errorf("full cube group: %d elements, %d with det -1", len(G), neg)
	}
}

// An infinite group makes Closure stop at the limit.
func TestInfinite(t *testing.T) {
	if _, ok := Closure([]Mat{Rodrigues(Vec{0, 0, 1}, 1)}, tol, 100); ok {
		t.Error("the turn by 1 radian generates an infinite group")
	}
}
