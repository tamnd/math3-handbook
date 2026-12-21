package modular

import (
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
	"github.com/tamnd/math3-handbook/examples/A8/groups"
)

// TestJordan checks that the submodules of J_k over F_p form a chain, for p = 2, 3, 5 and k = 1, ..., p: exactly
// p^d - p^(d-1) vectors span the submodule of dimension d, and it is the span of e_1, ..., e_d.
func TestJordan(t *testing.T) {
	for _, p := range []int{2, 3, 5} {
		for k := 1; k <= p; k++ {
			count, ok := Chain(k, p)
			if !ok {
				t.Fatalf("J_%d over F_%d: a cyclic submodule is not in the chain", k, p)
			}
			pd := 1
			for d := 1; d <= k; d++ {
				if count[d] != pd*p-pd {
					t.Errorf("J_%d over F_%d: %d vectors of dimension %d", k, p, count[d], d)
				}
				pd *= p
			}
		}
	}
}

// TestS3Permutation checks the permutation module of S_3: over F_2 the factors have dimensions 1 and 2, and over
// F_3 they are three lines.
func TestS3Permutation(t *testing.T) {
	gens := []fingroup.Mat{fingroup.PermMat(groups.Cycles(3, []int{0, 1})), fingroup.PermMat(groups.Cycles(3, []int{0, 1, 2}))}
	for p, want := range map[int][]int{2: {1, 2}, 3: {1, 1, 1}} {
		var dims []int
		for _, S := range Factors(gens, p) {
			dims = append(dims, len(S[0]))
		}
		if !reflect.DeepEqual(dims, want) {
			t.Errorf("p = %d: factors of dimensions %v", p, dims)
		}
	}
}

func symmetric(n int) (*fingroup.Group, []groups.Perm) {
	cyc := make([]int, n)
	for i := range cyc {
		cyc[i] = i
	}
	gens := []groups.Perm{groups.Cycles(n, []int{0, 1}), groups.Cycles(n, cyc)}
	return fingroup.Closure(gens...), gens
}

func spechts(gens []groups.Perm, shapes ...[]int) [][]fingroup.Mat {
	var reps [][]fingroup.Mat
	for _, lam := range shapes {
		reps = append(reps, Specht(lam, gens))
	}
	return reps
}

func run(t *testing.T, n, p int, shapes ...[]int) Result {
	G, gens := symmetric(n)
	for _, rep := range spechts(gens, shapes...) {
		if _, ok := fingroup.CheckRep(G, rep, 0); !ok {
			t.Fatalf("S_%d: a Specht module is not a representation", n)
		}
	}
	res, err := Decompose(G, spechts(gens, shapes...), p)
	if err != nil {
		t.Fatal(err)
	}
	if len(res.Phi) != len(res.Regular) {
		t.Errorf("S_%d at p = %d: %d simple modules and %d p-regular classes", n, p, len(res.Phi), len(res.Regular))
	}
	return res
}

func dims(res Result) []int {
	var d []int
	for _, phi := range res.Phi {
		d = append(d, phi[0])
	}
	return d
}

// TestS3 checks D and C for S_3 with the characters 1, sgn and chi_2 of degree 2.
func TestS3(t *testing.T) {
	shapes := [][]int{{3}, {1, 1, 1}, {2, 1}}
	r2 := run(t, 3, 2, shapes...)
	if !reflect.DeepEqual(r2.D, [][]int{{1, 0}, {1, 0}, {0, 1}}) || !reflect.DeepEqual(r2.C, [][]int{{2, 0}, {0, 1}}) {
		t.Errorf("S_3 at p = 2: D = %v, C = %v", r2.D, r2.C)
	}
	r3 := run(t, 3, 3, shapes...)
	if !reflect.DeepEqual(r3.D, [][]int{{1, 0}, {0, 1}, {1, 1}}) || !reflect.DeepEqual(r3.C, [][]int{{2, 1}, {1, 2}}) {
		t.Errorf("S_3 at p = 3: D = %v, C = %v", r3.D, r3.C)
	}
}

// TestS4 checks D and C for S_4 with the characters 1, sgn, chi_2, chi_3 and chi_3' of Chapter 4.
func TestS4(t *testing.T) {
	shapes := [][]int{{4}, {1, 1, 1, 1}, {2, 2}, {3, 1}, {2, 1, 1}}
	r2 := run(t, 4, 2, shapes...)
	if !reflect.DeepEqual(r2.D, [][]int{{1, 0}, {1, 0}, {0, 1}, {1, 1}, {1, 1}}) ||
		!reflect.DeepEqual(r2.C, [][]int{{4, 2}, {2, 3}}) || Det(r2.C).RatString() != "8" {
		t.Errorf("S_4 at p = 2: D = %v, C = %v", r2.D, r2.C)
	}
	if !reflect.DeepEqual(r2.Phi, [][]int{{1, 1}, {2, -1}}) {
		t.Errorf("S_4 at p = 2: Brauer characters %v", r2.Phi)
	}
	r3 := run(t, 4, 3, shapes...)
	if !reflect.DeepEqual(dims(r3), []int{1, 1, 3, 3}) || Det(r3.C).RatString() != "3" {
		t.Errorf("S_4 at p = 3: dimensions %v, C = %v", dims(r3), r3.C)
	}
	if !reflect.DeepEqual(r3.D, [][]int{{1, 0, 0, 0}, {0, 1, 0, 0}, {1, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}}) {
		t.Errorf("S_4 at p = 3: D = %v", r3.D)
	}
}

// TestS5 checks D and C for S_5, with the characters of degrees 1, 1, 4, 4, 5, 5, 6 from the Specht modules of
// the partitions 5, 1^5, 41, 21^3, 32, 2^21 and 31^2.
func TestS5(t *testing.T) {
	shapes := [][]int{{5}, {1, 1, 1, 1, 1}, {4, 1}, {2, 1, 1, 1}, {3, 2}, {2, 2, 1}, {3, 1, 1}}
	r2 := run(t, 5, 2, shapes...)
	D2 := [][]int{{1, 0, 0}, {1, 0, 0}, {0, 1, 0}, {0, 1, 0}, {1, 0, 1}, {1, 0, 1}, {2, 0, 1}}
	if !reflect.DeepEqual(r2.D, D2) || !reflect.DeepEqual(dims(r2), []int{1, 4, 4}) || Det(r2.C).RatString() != "16" {
		t.Errorf("S_5 at p = 2: D = %v, C = %v", r2.D, r2.C)
	}
	r3 := run(t, 5, 3, shapes...)
	D3 := [][]int{{1, 0, 0, 0, 0}, {0, 1, 0, 0, 0}, {0, 0, 1, 0, 0}, {0, 0, 0, 1, 0}, {0, 1, 1, 0, 0}, {1, 0, 0, 1, 0}, {0, 0, 0, 0, 1}}
	if !reflect.DeepEqual(r3.D, D3) || !reflect.DeepEqual(dims(r3), []int{1, 1, 4, 4, 6}) || Det(r3.C).RatString() != "9" {
		t.Errorf("S_5 at p = 3: D = %v, C = %v", r3.D, r3.C)
	}
}

// TestBrauerC7 checks that the method of Brauer refuses the field with 8 elements, where Phi_7 splits mod 2, and
// that it gives -1 for an element of order 3 on the plane over F_2.
func TestBrauerC7(t *testing.T) {
	x := fingroup.Mat{{0, 0, 1}, {1, 0, 1}, {0, 1, 0}} // multiplication by x in F_2[x]/(x^3 + x + 1)
	if _, ok := Brauer(x, 7, 2); ok {
		t.Error("Phi_7 is reducible mod 2")
	}
	w := fingroup.Mat{{0, 1}, {1, 1}}
	if v, ok := Brauer(w, 3, 2); !ok || v != -1 {
		t.Errorf("order 3 on F_2^2: %d", v)
	}
}
