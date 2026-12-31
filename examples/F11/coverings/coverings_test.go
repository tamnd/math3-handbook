package coverings

import (
	"math"
	"math/cmplx"
	"math/rand/v2"
	"slices"
	"testing"
)

// Example ex:hfib-circle-three: the coverings of the circle with fiber Fin 3 are the 6 permutations of three points,
// in 3 classes under conjugation. Two of them, the 3-cycles, act transitively, and they form one class.
func TestCircleThree(t *testing.T) {
	tuples, classes, tr, trClasses, subgroups := Census(3, 1)
	if tuples != 6 || classes != 3 || tr != 2 || trClasses != 1 || subgroups != 1 {
		t.Errorf("circle, 3 sheets: %d %d %d %d %d, want 6 3 2 1 1", tuples, classes, tr, trClasses, subgroups)
	}
}

// Example ex:hfib-figure-eight-three and exercise exr:hfib-count: 36 pairs of permutations of three points, 11
// classes, 26 transitive pairs in 7 classes, and 13 classes of transitive pairs with the sheet 0 chosen.
func TestFigureEightThree(t *testing.T) {
	tuples, classes, tr, trClasses, subgroups := Census(3, 2)
	if tuples != 36 || classes != 11 || tr != 26 || trClasses != 7 || subgroups != 13 {
		t.Errorf("figure eight, 3 sheets: %d %d %d %d %d, want 36 11 26 7 13", tuples, classes, tr, trClasses, subgroups)
	}
}

// For two sheets: 4 pairs, 4 classes, 3 transitive pairs, and 3 subgroups of index 2 of the free group on two letters.
func TestFigureEightTwo(t *testing.T) {
	tuples, classes, tr, trClasses, subgroups := Census(2, 2)
	if tuples != 4 || classes != 4 || tr != 3 || trClasses != 3 || subgroups != 3 {
		t.Errorf("figure eight, 2 sheets: %d %d %d %d %d, want 4 4 3 3 3", tuples, classes, tr, trClasses, subgroups)
	}
}

// Exercise exr:hfib-subgroups: the classes with a chosen sheet agree with the recursion of Hall for n <= 4, and
// each transitive tuple has a trivial stabilizer among the permutations that fix 0, so the count is tr/(n-1)!.
func TestHall(t *testing.T) {
	if got, want := Hall(2, 5), []int{1, 3, 13, 71, 461}; !slices.Equal(got, want) {
		t.Errorf("Hall(2, 5) = %v, want %v", got, want)
	}
	if got, want := Hall(1, 4), []int{1, 1, 1, 1}; !slices.Equal(got, want) {
		t.Errorf("Hall(1, 4) = %v, want %v", got, want)
	}
	fact := 1
	for n := 1; n <= 4; n++ {
		_, _, tr, _, subgroups := Census(n, 2)
		if subgroups != Hall(2, 4)[n-1] || subgroups*fact != tr {
			t.Errorf("n=%d: %d subgroups, %d transitive pairs, Hall %d", n, subgroups, tr, Hall(2, 4)[n-1])
		}
		fact *= n
	}
}

// Example ex:hfib-xor: the Hopf construction of (2, xor, 0) has the total space 2 * 2, a cycle of four edges, over
// the suspension of 2, a cycle of two edges. Each edge merid(a) has two edges above it, so the map is the double cover.
func TestXor(t *testing.T) {
	edges, over := XorJoin()
	if !IsCycle(4, edges) {
		t.Errorf("2 * 2 is not one cycle: %v", edges)
	}
	if !IsCycle(2, [][2]int{{0, 1}, {0, 1}}) {
		t.Errorf("the suspension of 2 is not one cycle")
	}
	count := [2]int{}
	for i, e := range edges {
		if e[0] >= 2 || e[1] < 2 {
			t.Errorf("edge %v does not go from N to S", e)
		}
		count[over[i]]++
	}
	if count != [2]int{2, 2} {
		t.Errorf("edges over merid(0) and merid(1): %v, want [2 2]", count)
	}
}

// Exercise exr:hfib-hopf-identity: |2 z conj(w)|^2 + (|z|^2 - |w|^2)^2 = (|z|^2 + |w|^2)^2, so h maps the
// 3-sphere to the 2-sphere. The points of a fiber all go to the same point, and the fiber over (0, 1) is
// the circle w = 0.
func TestHopfIdentity(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for range 1000 {
		z := complex(r.NormFloat64(), r.NormFloat64())
		w := complex(r.NormFloat64(), r.NormFloat64())
		c, s := Hopf(z, w)
		n := real(z*cmplx.Conj(z)) + real(w*cmplx.Conj(w))
		lhs := real(c*cmplx.Conj(c)) + s*s
		if math.Abs(lhs-n*n) > 1e-9*n*n {
			t.Fatalf("identity fails at %v %v: %v vs %v", z, w, lhs, n*n)
		}
	}
	for _, p := range []struct {
		c complex128
		t float64
	}{{0, 1}, {1, 0}, {complex(0.6, 0), 0.8}, {complex(0, -0.28), -0.96}} {
		z, w := FibrePoint(p.c, p.t)
		for j := range 12 {
			l := cmplx.Exp(complex(0, float64(j)))
			c, s := Hopf(l*z, l*w)
			if cmplx.Abs(c-p.c) > 1e-12 || math.Abs(s-p.t) > 1e-12 {
				t.Errorf("fiber over %v: h = %v %v", p, c, s)
			}
		}
	}
	if z, w := FibrePoint(0, 1); z != 1 || w != 0 {
		t.Errorf("fiber over (0, 1) starts at %v %v, want 1 0", z, w)
	}
}

// Section sec:hfib-classical: two fibers of h are linked once. With the orientations of Fibre the double sum is
// close to 1; reversing one fiber gives -1. Two fibers over the same point give two copies of one circle, which
// the test does not use.
func TestLinking(t *testing.T) {
	m := 400
	p := Fibre(0, 1, m)
	q := Fibre(1, 0, m)
	l := Linking(p, q)
	t.Logf("linking number of the fibers over (0, 1) and (1, 0) with %d steps: %.9f", m, l)
	if math.Abs(l-1) > 1e-3 {
		t.Errorf("linking number of two fibers: %v, want 1 within 0.001", l)
	}
	slices.Reverse(q)
	if r := Linking(p, q); math.Abs(r+1) > 1e-3 {
		t.Errorf("with one fiber reversed: %v, want -1 within 0.001", r)
	}
	if u := Linking(Fibre(complex(0.6, 0), 0.8, m), Fibre(complex(0, -0.28), -0.96, m)); math.Abs(u-1) > 1e-3 {
		t.Errorf("linking number of two other fibers: %v, want 1 within 0.001", u)
	}
}
