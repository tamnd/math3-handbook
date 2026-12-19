package hom

import (
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/canonical"
	"github.com/tamnd/math3-handbook/examples/A4/smith"
	"github.com/tamnd/math3-handbook/examples/A6/tensor"
)

func ints(d []*big.Int) []int64 { return Int64s(d) }

func equal(a []int64, b ...int64) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

// The groups of Section 6.1 and of its check.
func TestHomGroups(t *testing.T) {
	d, maps := HomGroups([]int64{4}, []int64{6})
	if !equal(ints(d), 2) || maps[0].Mult != 3 || maps[0].Order != 2 {
		t.Errorf("Hom(Z/4, Z/6): %v %v", d, maps)
	}
	d, _ = HomGroups([]int64{2, 4}, []int64{2, 4})
	if !equal(ints(d), 2, 2, 2, 4) || Order(d).Int64() != 32 {
		t.Errorf("End(Z/2 + Z/4): %v", d)
	}
	d, maps = HomGroups([]int64{6}, []int64{9})
	if !equal(ints(d), 3) || maps[0].Mult != 3 {
		t.Errorf("Hom(Z/6, Z/9): %v %v", d, maps)
	}
	d, _ = HomGroups([]int64{3, 9}, []int64{3, 9})
	if Order(d).Int64() != 243 {
		t.Errorf("End(Z/3 + Z/9) has order %v", Order(d))
	}
	// Exercises z6-z4 and dual-z3.
	if d, maps = HomGroups([]int64{6}, []int64{4}); !equal(ints(d), 2) || maps[0].Mult != 2 {
		t.Errorf("Hom(Z/6, Z/4): %v %v", d, maps)
	}
	if d, maps = HomGroups([]int64{12}, []int64{18}); !equal(ints(d), 6) || maps[0].Mult != 3 {
		t.Errorf("Hom(Z/12, Z/18): %v %v", d, maps)
	}
	if d, _ = HomGroups([]int64{3}, []int64{3}); Order(d).Int64()*9 != 27 {
		t.Errorf("Hom(Z^2 + Z/3, Z/3)")
	}
	// Each map phi_ij is well defined: a_i Mult is a multiple of b_j, and
	// its order is b_j / gcd(b_j, Mult).
	a, b := []int64{2, 6, 12}, []int64{4, 8, 9}
	_, maps = HomGroups(a, b)
	for _, f := range maps {
		if a[f.I]*f.Mult%b[f.J] != 0 || b[f.J]/gcd(b[f.J], f.Mult) != f.Order {
			t.Errorf("map %v", f)
		}
	}
}

// Example hadj-cyclic-adjunction: Hom(Z/m (x) Z/n, Z/k) and
// Hom(Z/n, Hom(Z/m, Z/k)) both have order gcd(m, n, k).
func TestAdjunction(t *testing.T) {
	for m := int64(1); m <= 12; m++ {
		for n := int64(1); n <= 12; n++ {
			for k := int64(1); k <= 12; k++ {
				mn := Int64s(tensor.TensorGroups([]int64{m}, []int64{n}))
				left, _ := HomGroups(mn, []int64{k})
				mk, _ := HomGroups([]int64{m}, []int64{k})
				right, _ := HomGroups([]int64{n}, Int64s(mk))
				g := gcd(gcd(m, n), k)
				if Order(left).Int64() != g || Order(right).Int64() != g {
					t.Errorf("m=%d n=%d k=%d: %v %v", m, n, k, left, right)
				}
			}
		}
	}
}

func diag(xs ...int64) canonical.Matrix {
	m := canonical.Zero(len(xs))
	for i, x := range xs {
		m[i][i].SetInt64(x)
	}
	return m
}

func blocks(bs ...canonical.Matrix) canonical.Matrix { return canonical.BlockDiagonal(bs) }

func both(t *testing.T, name string, a, b canonical.Matrix, want int) {
	t.Helper()
	e, g := EliminationDim(a, b), GcdDim(a, b)
	if e != want || g != want {
		t.Errorf("%s: elimination %d, gcds %d, want %d", name, e, g, want)
	}
}

// The numbers of Section 6.6, its check and the exercises.
func TestText(t *testing.T) {
	n21 := blocks(Jordan(2, 0), Jordan(1, 0))
	both(t, "blocks (2, 1)", n21, n21, 5)
	both(t, "J_2(1) and diag(1, 2)", Jordan(2, 1), diag(1, 2), 1)
	a := blocks(canonical.Companion(smith.P(-1, 1)), canonical.Companion(smith.P(-2, 5, -4, 1)))
	b := blocks(canonical.Companion(smith.P(-2, 1)), canonical.Companion(smith.P(-4, 8, -5, 1)))
	both(t, "gcd table", a, b, 4)
	both(t, "commutant of A in the gcd table", a, a, 6)
	both(t, "commutant of B in the gcd table", b, b, 6)
	both(t, "J_4(0)", Jordan(4, 0), Jordan(4, 0), 4)
	both(t, "diag(2, 2, 3, 3, 3)", diag(2, 2, 3, 3, 3), diag(2, 2, 3, 3, 3), 13)
	both(t, "J_2(0)", Jordan(2, 0), Jordan(2, 0), 2)
	both(t, "X N = 0 X", Jordan(2, 0), diag(0), 1)
	both(t, "X N = 1 X", Jordan(2, 0), diag(1), 0)
	both(t, "diag(1, 1, 2)", diag(1, 1, 2), diag(1, 1, 2), 5)
	n321 := blocks(Jordan(3, 0), Jordan(2, 0), Jordan(1, 0))
	both(t, "blocks (3, 2, 1)", n321, n321, 14)
}

// conjugate returns P A P^-1 for a random product P of elementary matrices
// with integer entries.
func conjugate(r *rand.Rand, a canonical.Matrix, steps int) canonical.Matrix {
	n := len(a)
	for s := 0; s < steps; s++ {
		i, j := r.Intn(n), r.Intn(n)
		if i == j {
			continue
		}
		c := int64(r.Intn(5) - 2)
		e, f := canonical.Zero(n), canonical.Zero(n)
		for k := 0; k < n; k++ {
			e[k][k].SetInt64(1)
			f[k][k].SetInt64(1)
		}
		e[i][j].SetInt64(c)
		f[i][j].SetInt64(-c)
		a = canonical.Mul(canonical.Mul(e, a), f)
	}
	return a
}

// randomJordan returns a direct sum of Jordan blocks of total size n, with
// eigenvalues 0, 1 and 2, so that eigenvalues repeat.
func randomJordan(r *rand.Rand, n int) canonical.Matrix {
	var bs []canonical.Matrix
	for left := n; left > 0; {
		k := 1 + r.Intn(left)
		bs = append(bs, Jordan(k, int64(r.Intn(3))))
		left -= k
	}
	return canonical.BlockDiagonal(bs)
}

func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 40; trial++ {
		a := conjugate(r, randomJordan(r, 1+r.Intn(5)), 12)
		b := conjugate(r, randomJordan(r, 1+r.Intn(5)), 12)
		if e, g := EliminationDim(a, b), GcdDim(a, b); e != g {
			t.Errorf("trial %d: elimination %d, gcds %d", trial, e, g)
		}
		if e, g := EliminationDim(a, a), GcdDim(a, a); e != g || e < len(a) {
			t.Errorf("trial %d: commutant %d, gcds %d, n = %d", trial, e, g, len(a))
		}
	}
}

func derivative(p smith.Poly) smith.Poly {
	if len(p) <= 1 {
		return smith.Poly{}
	}
	d := make(smith.Poly, len(p)-1)
	for i := 1; i < len(p); i++ {
		d[i-1] = new(big.Rat).Mul(p[i], big.NewRat(int64(i), 1))
	}
	return smith.QX{}.Sub(d, smith.Poly{})
}

// Exercise hadj-compute.
func TestExercises(t *testing.T) {
	r := rand.New(rand.NewSource(66))
	distinct := 0
	for trial := 0; trial < 30; trial++ {
		rows := make([][]int64, 6)
		for i := range rows {
			rows[i] = make([]int64, 6)
			for j := range rows[i] {
				rows[i][j] = int64(r.Intn(7) - 3)
			}
		}
		a := canonical.FromInts(rows)
		chi := smith.P(1)
		for _, d := range canonical.InvariantFactors(a) {
			chi = smith.QX{}.Mul(chi, d)
		}
		e, g := EliminationDim(a, a), GcdDim(a, a)
		if e != g {
			t.Errorf("trial %d: elimination %d, gcds %d", trial, e, g)
		}
		if PolyGCD(chi, derivative(chi)).Deg() == 0 {
			distinct++
			if e != 6 {
				t.Errorf("trial %d: no repeated root, but dimension %d", trial, e)
			}
		}
	}
	if distinct == 0 {
		t.Errorf("no random matrix had distinct roots")
	}
	j := blocks(Jordan(2, 1), Jordan(1, 1), Jordan(2, 2), Jordan(1, 2))
	a := conjugate(r, j, 15)
	both(t, "exercise part 2", a, a, 10)
	both(t, "exercise part 3", a, diag(1, 1, 1, 2, 2, 2), 12)
}
