package rref

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

// example is a worked example of the chapter: an augmented matrix with
// integer entries and the exact reduced form that the text prints.
type example struct {
	name   string
	a      [][]int64
	rref   [][]string // the exact reduced form, entries as fractions
	pivots []int
}

var examples = []example{
	{"two-by-two", // section 2.1: x - 2y = 1, 3x + 2y = 11
		[][]int64{{1, -2, 1}, {3, 2, 11}},
		[][]string{{"1", "0", "3"}, {"0", "1", "1"}},
		[]int{0, 1}},
	{"three-by-three", // section 2.2: the running example
		[][]int64{{1, 1, 1, 6}, {2, 1, -1, 1}, {1, -1, 2, 5}},
		[][]string{{"1", "0", "0", "1"}, {"0", "1", "0", "2"}, {"0", "0", "1", "3"}},
		[]int{0, 1, 2}},
	{"nine-chapters", // section 2.2: the grain problem
		[][]int64{{3, 2, 1, 39}, {2, 3, 1, 34}, {1, 2, 3, 26}},
		[][]string{{"1", "0", "0", "37/4"}, {"0", "1", "0", "17/4"}, {"0", "0", "1", "11/4"}},
		[]int{0, 1, 2}},
	{"free-variables", // section 2.3: two free variables
		[][]int64{{1, 3, 0, 2, 1}, {2, 6, 1, 7, 4}, {1, 3, 2, 8, 5}},
		[][]string{{"1", "3", "0", "2", "1"}, {"0", "0", "1", "3", "2"}, {"0", "0", "0", "0", "0"}},
		[]int{0, 2}},
	{"no-solution", // section 2.4: the same matrix with b = (1, 4, 6)
		[][]int64{{1, 3, 0, 2, 1}, {2, 6, 1, 7, 4}, {1, 3, 2, 8, 6}},
		[][]string{{"1", "3", "0", "2", "0"}, {"0", "0", "1", "3", "0"}, {"0", "0", "0", "0", "1"}},
		[]int{0, 2, 4}},
	{"circuit", // section 2.6: Kirchhoff's laws
		[][]int64{{1, -1, 1, 0}, {2, 4, 0, 14}, {0, 4, 2, 6}},
		[][]string{{"1", "0", "0", "3"}, {"0", "1", "0", "2"}, {"0", "0", "1", "-1"}},
		[]int{0, 1, 2}},
	{"traffic", // section 2.6: four junctions, one loop
		[][]int64{{1, 0, 0, -1, 200}, {1, -1, 0, 0, 400}, {0, -1, 1, 0, 100}, {0, 0, -1, 1, 100}},
		[][]string{{"1", "0", "0", "-1", "200"}, {"0", "1", "0", "-1", "-200"},
			{"0", "0", "1", "-1", "-100"}, {"0", "0", "0", "0", "0"}},
		[]int{0, 1, 2}},
	{"propane", // section 2.6: C3H8 + O2 -> CO2 + H2O, a homogeneous system
		[][]int64{{3, 0, -1, 0}, {8, 0, 0, -2}, {0, 2, -2, -1}},
		[][]string{{"1", "0", "0", "-1/4"}, {"0", "1", "0", "-5/4"}, {"0", "0", "1", "-3/4"}},
		[]int{0, 1, 2}},
	{"parabola", // exercise: y = a + b x + c x^2 through (1,2), (2,3), (3,6)
		[][]int64{{1, 1, 1, 2}, {1, 2, 4, 3}, {1, 3, 9, 6}},
		[][]string{{"1", "0", "0", "3"}, {"0", "1", "0", "-2"}, {"0", "0", "1", "1"}},
		[]int{0, 1, 2}},
}

func toFloat(a [][]int64) Matrix {
	m := make(Matrix, len(a))
	for i, row := range a {
		m[i] = make([]float64, len(row))
		for j, v := range row {
			m[i][j] = float64(v)
		}
	}
	return m
}

func rat(s string) *big.Rat {
	r, ok := new(big.Rat).SetString(s)
	if !ok {
		panic(s)
	}
	return r
}

func samePivots(a, b []int) bool {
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

// TestExamples checks the exact and the float reduced forms of each
// worked example against the text, and against each other.
func TestExamples(t *testing.T) {
	for _, e := range examples {
		t.Run(e.name, func(t *testing.T) {
			r, piv := RREFRat(NewRat(e.a))
			if !samePivots(piv, e.pivots) {
				t.Fatalf("exact pivots %v, want %v", piv, e.pivots)
			}
			f, fpiv := RREF(toFloat(e.a), 1e-9)
			if !samePivots(fpiv, e.pivots) {
				t.Fatalf("float pivots %v, want %v", fpiv, e.pivots)
			}
			for i := range e.rref {
				for j := range e.rref[i] {
					want := rat(e.rref[i][j])
					if r[i][j].Cmp(want) != 0 {
						t.Errorf("exact [%d][%d] = %s, want %s", i, j, r[i][j].RatString(), want.RatString())
					}
					w, _ := want.Float64()
					if math.Abs(f[i][j]-w) > 1e-12 {
						t.Errorf("float [%d][%d] = %g, want %g", i, j, f[i][j], w)
					}
				}
			}
		})
	}
}

// TestSpecialSolutions checks that each special solution of the
// coefficient matrix solves A x = 0 exactly.
func TestSpecialSolutions(t *testing.T) {
	for _, e := range examples {
		a := NewRat(e.a)
		n := len(a[0])
		coef := make(RatMatrix, len(a))
		for i := range a {
			coef[i] = a[i][:n-1]
		}
		if e.name == "propane" {
			coef = a // the propane system is homogeneous: all columns are unknowns
		}
		r, piv := RREFRat(coef)
		ss := SpecialSolutionsRat(r, piv)
		if len(piv)+len(ss) != len(coef[0]) {
			t.Errorf("%s: %d pivots and %d special solutions for %d unknowns", e.name, len(piv), len(ss), len(coef[0]))
		}
		for _, s := range ss {
			for i := range coef {
				sum := new(big.Rat)
				for j := range s {
					sum.Add(sum, new(big.Rat).Mul(coef[i][j], s[j]))
				}
				if sum.Sign() != 0 {
					t.Errorf("%s: row %d of A s is %s", e.name, i, sum.RatString())
				}
			}
		}
	}
}

// TestFreeVariableExample checks the special solutions that section 2.3 prints.
func TestFreeVariableExample(t *testing.T) {
	r, piv := RREF(Matrix{{1, 3, 0, 2}, {2, 6, 1, 7}, {1, 3, 2, 8}}, 1e-9)
	got := SpecialSolutions(r, piv)
	want := [][]float64{{-3, 1, 0, 0}, {-2, 0, -3, 1}}
	if len(got) != len(want) {
		t.Fatalf("got %d special solutions, want %d", len(got), len(want))
	}
	for k := range want {
		for j := range want[k] {
			if got[k][j] != want[k][j] {
				t.Errorf("s%d = %v, want %v", k+1, got[k], want[k])
				break
			}
		}
	}
}

// TestSolve checks forward elimination and back substitution on the
// square worked examples.
func TestSolve(t *testing.T) {
	for _, e := range examples {
		n := len(e.a)
		if len(e.a[0]) != n+1 || len(e.pivots) != n || e.pivots[n-1] != n-1 || e.name == "propane" {
			continue // not a square system with one solution
		}
		a := toFloat(e.a)
		coef := make(Matrix, n)
		b := make([]float64, n)
		for i := range a {
			coef[i] = a[i][:n]
			b[i] = a[i][n]
		}
		for _, piv := range []bool{false, true} {
			x, err := Solve(coef, b, piv)
			if err != nil {
				t.Fatalf("%s: %v", e.name, err)
			}
			for i := range x {
				w, _ := rat(e.rref[i][n]).Float64()
				if math.Abs(x[i]-w) > 1e-12 {
					t.Errorf("%s (pivoting %v): x[%d] = %g, want %g", e.name, piv, i, x[i], w)
				}
			}
		}
	}
}

// TestPivoting is the example of section 2.7: without row swaps a tiny
// pivot destroys the answer; with partial pivoting it is right.
func TestPivoting(t *testing.T) {
	a := Matrix{{1e-20, 1}, {1, 1}}
	b := []float64{1, 2}
	x, err := Solve(a, b, false)
	if err != nil {
		t.Fatal(err)
	}
	if x[0] != 0 || x[1] != 1 {
		t.Errorf("without pivoting x = %v, want the wrong answer [0 1]", x)
	}
	x, err = Solve(a, b, true)
	if err != nil {
		t.Fatal(err)
	}
	if x[0] != 1 || x[1] != 1 {
		t.Errorf("with pivoting x = %v, want [1 1]", x)
	}
}

// TestCounts checks the operation counts against the closed forms of
// section 2.7 and of the exercise on Gauss-Jordan elimination.
func TestCounts(t *testing.T) {
	for n := 1; n <= 40; n++ {
		if got, want := ForwardOps(n), (n-1)*n*(4*n+7)/6; got != want {
			t.Errorf("ForwardOps(%d) = %d, want %d", n, got, want)
		}
		if got, want := BackOps(n), n*n; got != want {
			t.Errorf("BackOps(%d) = %d, want %d", n, got, want)
		}
		if got, want := GaussJordanOps(n), (2*n-1)*n*(n+1)/2; got != want {
			t.Errorf("GaussJordanOps(%d) = %d, want %d", n, got, want)
		}
	}
}

// TestRandom compares the float and the exact reduced forms on random
// small integer matrices, some of them with dependent rows.
func TestRandom(t *testing.T) {
	g := rand.New(rand.NewPCG(2, 148))
	for trial := 0; trial < 500; trial++ {
		m, n := 1+g.IntN(5), 1+g.IntN(6)
		a := make([][]int64, m)
		for i := range a {
			a[i] = make([]int64, n)
			for j := range a[i] {
				a[i][j] = int64(g.IntN(7) - 3)
			}
		}
		if m > 1 && g.IntN(2) == 0 { // copy a combination of rows 0 and 1 into the last row
			for j := 0; j < n; j++ {
				a[m-1][j] = 2*a[0][j] - a[1%m][j]
			}
		}
		r, piv := RREFRat(NewRat(a))
		f, fpiv := RREF(toFloat(a), 1e-9)
		if !samePivots(piv, fpiv) {
			t.Fatalf("%v: exact pivots %v, float pivots %v", a, piv, fpiv)
		}
		for i := range r {
			for j := range r[i] {
				w, _ := r[i][j].Float64()
				if math.Abs(f[i][j]-w) > 1e-9 {
					t.Fatalf("%v: entry [%d][%d] float %g exact %s", a, i, j, f[i][j], r[i][j].RatString())
				}
			}
		}
	}
}

// ExampleRREFRat prints the reduced form of the running example of
// section 2.2. The Lean module Math3/A1/Ch02Systems.lean evaluates the
// same matrix with #eval and gets the same rows.
func ExampleRREFRat() {
	r, piv := RREFRat(NewRat([][]int64{{1, 1, 1, 6}, {2, 1, -1, 1}, {1, -1, 2, 5}}))
	for _, row := range r {
		for j, v := range row {
			if j > 0 {
				fmt.Print(" ")
			}
			fmt.Print(v.RatString())
		}
		fmt.Println()
	}
	fmt.Println("pivots", piv)
	// Output:
	// 1 0 0 1
	// 0 1 0 2
	// 0 0 1 3
	// pivots [0 1 2]
}

func randomSystem(n int, g *rand.Rand) (Matrix, []float64) {
	a := make(Matrix, n)
	b := make([]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = g.Float64()*2 - 1
		}
		b[i] = g.Float64()
	}
	return a, b
}

// BenchmarkSolve times elimination and back substitution for the
// figure of section 2.7.
func BenchmarkSolve(b *testing.B) {
	for _, n := range []int{25, 50, 100, 200, 400, 800} {
		g := rand.New(rand.NewPCG(uint64(n), 7))
		a, rhs := randomSystem(n, g)
		b.Run(fmt.Sprintf("n=%d", n), func(b *testing.B) {
			for b.Loop() {
				if _, err := Solve(a, rhs, true); err != nil {
					b.Fatal(err)
				}
			}
		})
	}
}
