package radical

import (
	"fmt"
	"math/big"
	"slices"
	"testing"
)

// cyclicFormula returns the layers of F_p[C_n] given in the text: with
// n = p^a m and p not dividing m there are p^a layers, each of dimension m.
func cyclicFormula(p, n int) []int {
	m, pa := n, 1
	for m%p == 0 {
		m /= p
		pa *= p
	}
	out := make([]int, pa)
	for i := range out {
		out[i] = m
	}
	return out
}

func layersFp(t *testing.T, a *AlgFp) []int {
	t.Helper()
	j, err := RadicalFp(a)
	if err != nil {
		t.Fatal(err)
	}
	l, err := LayersFp(a, j)
	if err != nil {
		t.Fatal(err)
	}
	return l
}

func TestCyclicLayers(t *testing.T) {
	for _, c := range []struct{ p, maxN int }{{2, 12}, {3, 7}, {5, 5}, {7, 4}} {
		for n := 1; n <= c.maxN; n++ {
			got := layersFp(t, CyclicFp(c.p, n))
			if want := cyclicFormula(c.p, n); !slices.Equal(got, want) {
				t.Errorf("F_%d[C_%d]: layers %v, want %v", c.p, n, got, want)
			}
		}
	}
}

func TestNamedExamples(t *testing.T) {
	klein := [][]int{{0, 1, 2, 3}, {1, 0, 3, 2}, {2, 3, 0, 1}, {3, 2, 1, 0}}
	cases := []struct {
		name string
		a    *AlgFp
		want []int
	}{
		{"F_3[C_3]", CyclicFp(3, 3), []int{1, 1, 1}},
		{"F_2[C_4]", CyclicFp(2, 4), []int{1, 1, 1, 1}},
		{"F_2[C_6]", CyclicFp(2, 6), []int{3, 3}},
		{"F_2[C_2 x C_2]", GroupFp(2, klein), []int{1, 2, 1}},
		{"F_3[C_2 x C_2]", GroupFp(3, klein), []int{4}},
		{"F_2[S_3]", GroupFp(2, S3()), []int{5, 1}},
		{"F_3[S_3]", GroupFp(3, S3()), []int{2, 2, 2}},
		{"F_5[S_3]", GroupFp(5, S3()), []int{6}},
		{"T_2(F_2)", TriangularFp(2, 2), []int{2, 1}},
		{"T_3(F_2)", TriangularFp(2, 3), []int{3, 2, 1}},
		{"T_4(F_2)", TriangularFp(2, 4), []int{4, 3, 2, 1}},
	}
	for _, c := range cases {
		if got := layersFp(t, c.a); !slices.Equal(got, c.want) {
			t.Errorf("%s: layers %v, want %v", c.name, got, c.want)
		}
	}
}

func TestS3IsAGroup(t *testing.T) {
	mul := S3()
	r, s := 1, 3
	if mul[r][s] != mul[s][mul[r][r]] {
		t.Error("r s != s r^2")
	}
	if mul[r][mul[r][r]] != 0 || mul[s][s] != 0 {
		t.Error("r^3 or s^2 is not 1")
	}
	for x := range 6 {
		row := slices.Clone(mul[x])
		slices.Sort(row)
		if !slices.Equal(row, []int{0, 1, 2, 3, 4, 5}) {
			t.Errorf("row %d is not a permutation", x)
		}
	}
	if mul[r][s] == mul[s][r] {
		t.Error("S_3 came out commutative")
	}
}

// The radical of T_n(F_2) is the set of strictly upper triangular matrices.
func TestTriangularRadical(t *testing.T) {
	a := TriangularFp(2, 3)
	_, idx := triangularTable(3)
	j, err := RadicalFp(a)
	if err != nil {
		t.Fatal(err)
	}
	for _, b := range j {
		for c, v := range b {
			if v != 0 && idx[c][0] == idx[c][1] {
				t.Errorf("radical element %v has a diagonal entry", b)
			}
		}
	}
	if len(j) != 3 {
		t.Errorf("dim J(T_3) = %d, want 3", len(j))
	}
}

func TestCheckRadicalFpRejects(t *testing.T) {
	a := TriangularFp(2, 2) // basis E11, E12, E22
	e11, e12, zero := []int{1, 0, 0}, []int{0, 1, 0}, []int{0, 0, 0}
	bad := map[string][][]int{
		"not an ideal":    {zero, e11},
		"not a subspace":  {zero, e11, e12},
		"not nilpotent":   a.Elements(),
		"missing element": {e12},
	}
	for name, s := range bad {
		if _, err := CheckRadicalFp(a, s); err == nil {
			t.Errorf("%s: CheckRadicalFp accepted %v", name, s)
		}
	}
	if _, err := CheckRadicalFp(a, [][]int{zero, e12}); err != nil {
		t.Errorf("CheckRadicalFp rejected J(T_2): %v", err)
	}
}

func TestLayersFpRejects(t *testing.T) {
	a := CyclicFp(2, 2) // F_2[C_2], basis 1, t
	if _, err := LayersFp(a, [][]int{{1, 0}}); err == nil {
		t.Error("LayersFp accepted the ideal A")
	}
}

func TestRadicalQ(t *testing.T) {
	cases := []struct {
		name string
		a    *AlgQ
		dim  int
	}{
		{"T_3(Q)", TriangularQ(3), 3},
		{"T_4(Q)", TriangularQ(4), 6},
		{"Q[x]/(x^3)", TruncatedQ(3), 2},
		{"Q[C_4]", CyclicQ(4), 0},
		{"Q[C_6]", CyclicQ(6), 0},
	}
	for _, c := range cases {
		j, err := RadicalQ(c.a)
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		if len(j) != c.dim {
			t.Errorf("%s: dim J = %d, want %d", c.name, len(j), c.dim)
		}
	}
}

func TestCheckRadicalQRejects(t *testing.T) {
	a := TriangularQ(2)
	r := func(v ...int64) []*big.Rat {
		out := make([]*big.Rat, len(v))
		for i := range v {
			out[i] = big.NewRat(v[i], 1)
		}
		return out
	}
	if err := CheckRadicalQ(a, [][]*big.Rat{r(1, 0, 0)}); err == nil {
		t.Error("CheckRadicalQ accepted the span of E11")
	}
	if err := CheckRadicalQ(a, [][]*big.Rat{r(1, 0, 0), r(0, 1, 0), r(0, 0, 1)}); err == nil {
		t.Error("CheckRadicalQ accepted T_2(Q)")
	}
	if err := CheckRadicalQ(a, [][]*big.Rat{r(0, 1, 0)}); err != nil {
		t.Errorf("CheckRadicalQ rejected J(T_2(Q)): %v", err)
	}
}

// Over F_2 the trace test of the text fails: tr(L_1) = 2 = 0 in F_2[C_2].
func TestTraceFailsInCharP(t *testing.T) {
	a := CyclicFp(2, 2)
	tr := 0
	for k := range a.N {
		tr += a.Mul(unitInt(2, 0), unitInt(2, k))[k]
	}
	if tr%2 != 0 {
		t.Errorf("tr(L_1) = %d in F_2[C_2], want 0", tr)
	}
}

func TestLiftZMod(t *testing.T) {
	cases := []struct{ m, d, a, want int }{
		{72, 6, 3, 9},
		{72, 6, 4, 64},
		{100, 10, 5, 25},
		{100, 10, 6, 76},
	}
	for _, c := range cases {
		in := func(x int) bool { return x%c.d == 0 }
		e, err := Lift[int](ZMod{c.m}, c.a, in, 10)
		if err != nil || e != c.want {
			t.Errorf("Z/%d: lift of %d = %d (%v), want %d", c.m, c.a, e, err, c.want)
		}
	}
}

func TestLiftSteps(t *testing.T) {
	z := ZMod{72}
	in := func(x int) bool { return x%6 == 0 }
	var seen []int
	e := 3
	for range 3 {
		seen = append(seen, e)
		e2 := z.Mul(e, e)
		e = z.Sub(z.Scale(3, e2), z.Scale(2, z.Mul(e2, e)))
	}
	if !slices.Equal(seen, []int{3, 45, 9}) {
		t.Errorf("steps %v, want [3 45 9]", seen)
	}
	for i, x := range seen {
		if !in(z.Sub(x, 3)) {
			t.Errorf("step %d gives %d, which is not in the class of 3", i, x)
		}
	}
	if z.Mul(seen[2], seen[2]) != seen[2] {
		t.Errorf("%d is not idempotent mod 72", seen[2])
	}
	if e, err := Lift[int](z, 3, in, 10); err != nil || e != 9 {
		t.Errorf("Lift of 3 = %d (%v), want 9", e, err)
	}
}

// The radical of F_2[S_3] has dimension 1 and is spanned by the sum of the group.
func TestS3RadicalF2(t *testing.T) {
	j, err := RadicalFp(GroupFp(2, S3()))
	if err != nil {
		t.Fatal(err)
	}
	if len(j) != 1 || !slices.Equal(j[0], []int{1, 1, 1, 1, 1, 1}) {
		t.Errorf("J(F_2[S_3]) has basis %v, want the all-ones vector", j)
	}
}

func TestLiftMat2(t *testing.T) {
	m := Mat2{4}
	a := [4]int{3, 2, 2, 0}
	in := func(x [4]int) bool { return x[0]%2 == 0 && x[1]%2 == 0 && x[2]%2 == 0 && x[3]%2 == 0 }
	e, err := Lift[[4]int](m, a, in, 10)
	if err != nil {
		t.Fatal(err)
	}
	if m.Mul(e, e) != e || !in(m.Sub(e, a)) {
		t.Errorf("lift %v is wrong", e)
	}
}

func TestLiftRejects(t *testing.T) {
	z := ZMod{72}
	mult6 := func(x int) bool { return x%6 == 0 }
	if _, err := Lift[int](z, 2, mult6, 10); err == nil {
		t.Error("Lift accepted a = 2, which is not idempotent mod 6")
	}
	if _, err := Lift[int](z, 3, mult6, 1); err == nil {
		t.Error("Lift claimed an idempotent after 1 step")
	}
	notIdeal := func(x int) bool { return x == 0 || x == 6 }
	if _, err := Lift[int](z, 3, notIdeal, 10); err == nil {
		t.Error("Lift accepted N = {0, 6}, which is not an ideal")
	}
}

// Example prints the data of the Compute exercise: the layers of the radical
// series of F_p[C_n].
func Example() {
	for _, p := range []int{2, 3} {
		for n := 2; n <= 9; n++ {
			a := CyclicFp(p, n)
			j, _ := RadicalFp(a)
			l, _ := LayersFp(a, j)
			fmt.Printf("F_%d[C_%d] %v\n", p, n, l)
		}
	}
	// Output:
	// F_2[C_2] [1 1]
	// F_2[C_3] [3]
	// F_2[C_4] [1 1 1 1]
	// F_2[C_5] [5]
	// F_2[C_6] [3 3]
	// F_2[C_7] [7]
	// F_2[C_8] [1 1 1 1 1 1 1 1]
	// F_2[C_9] [9]
	// F_3[C_2] [2]
	// F_3[C_3] [1 1 1]
	// F_3[C_4] [4]
	// F_3[C_5] [5]
	// F_3[C_6] [2 2 2]
	// F_3[C_7] [7]
	// F_3[C_8] [8]
	// F_3[C_9] [1 1 1 1 1 1 1 1 1]
}
