package maschke

import (
	"errors"
	"math"
	"math/big"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
	"github.com/tamnd/math3-handbook/examples/A8/groups"
)

func s4Perm(t *testing.T) (*fingroup.Group, []fingroup.Mat) {
	S4 := fingroup.Closure(groups.Cycles(4, []int{0, 1}), groups.Cycles(4, []int{0, 1, 2, 3}))
	mats := make([]fingroup.Mat, len(S4.Elems))
	for i, g := range S4.Elems {
		mats[i] = fingroup.PermMat(g)
	}
	return S4, mats
}

// s3Plane is S3 on the plane of the triangle in the basis v1, v2 of Chapter 1: r = (0 1 2) and s3 = (0 1).
func s3Plane(t *testing.T, p int) (*fingroup.Group, []fingroup.Mat) {
	S3 := fingroup.Closure(groups.Cycles(3, []int{0, 1, 2}), groups.Cycles(3, []int{0, 1}))
	gens := []fingroup.Mat{{{0, -1}, {1, -1}}, {{0, 1}, {1, 0}}}
	M, ok := fingroup.CheckRep(S3, gens, p)
	if !ok {
		t.Fatal("the plane of the triangle is not a representation")
	}
	return S3, M
}

func sum(v []*big.Rat) *big.Rat {
	s := new(big.Rat)
	for _, x := range v {
		s.Add(s, x)
	}
	return s
}

func TestComplementS4(t *testing.T) {
	S4, mats := s4Perm(t)
	K, err := Complement(S4, mats, [][]int{{1, 1, 1, 1}}, 0)
	if err != nil {
		t.Fatal(err)
	}
	if len(K) != 3 {
		t.Fatalf("complement has dimension %d, want 3", len(K))
	}
	for _, v := range K {
		if sum(v).Sign() != 0 {
			t.Errorf("complement vector %v does not have sum 0", v)
		}
	}
	vecs := zeros(3, 4)
	for i := range K {
		vecs[i] = K[i]
	}
	if Rank(vecs, 0) != 3 {
		t.Error("the complement vectors are dependent")
	}
	e, _ := Average(S4, mats, 0)
	if Rank(e, 0) != 1 {
		t.Errorf("dim V^G = %d, want 1", Rank(e, 0))
	}
}

func TestSwap(t *testing.T) {
	C2 := fingroup.Closure(groups.Cycles(2, []int{0, 1}))
	mats := []fingroup.Mat{{{1, 0}, {0, 1}}, {{0, 1}, {1, 0}}}
	K, err := Complement(C2, mats, [][]int{{1, 1}}, 0)
	if err != nil || len(K) != 1 {
		t.Fatal("no complement for the swap")
	}
	if new(big.Rat).Add(K[0][0], K[0][1]).Sign() != 0 {
		t.Errorf("complement %v is not the line of (1, -1)", K[0])
	}
}

func TestShearF2(t *testing.T) {
	C2 := fingroup.Closure(groups.Cycles(2, []int{0, 1}))
	mats := []fingroup.Mat{{{1, 0}, {0, 1}}, {{1, 1}, {0, 1}}}
	_, err := Complement(C2, mats, [][]int{{1, 0}}, 2)
	if !errors.Is(err, ErrCharacteristic) {
		t.Fatalf("over F_2 the average should not exist, got %v", err)
	}
	t.Log(err)
	if _, err := Average(C2, mats, 2); !errors.Is(err, ErrCharacteristic) {
		t.Fatal("the averaging element should not exist over F_2")
	}
}

func TestC4Oblique(t *testing.T) {
	C4 := fingroup.Closure(groups.Cycles(4, []int{0, 1, 2, 3}))
	mats, ok := fingroup.CheckRep(C4, []fingroup.Mat{{{0, -1}, {1, 0}}}, 0)
	if !ok {
		t.Fatal("rotation is not a representation of C4")
	}
	X := FromInt(fingroup.Mat{{1, -1}, {0, 0}}, 0)
	A, _ := Conjugate(C4, mats, X, 0)
	h := big.NewRat(1, 2)
	want := QMat{{h, new(big.Rat).Neg(h)}, {h, h}}
	if !Equal(A, want) {
		t.Errorf("average = %v, want (I + R)/2", A)
	}
	if Equal(Mul(A, A, 0), A) {
		t.Error("the average should not be a projection")
	}
}

func TestS3Tensor(t *testing.T) {
	S3, M := s3Plane(t, 0)
	want := []int{0, 1, 1}
	cur := M
	for k := 0; k < 3; k++ {
		e, _ := Average(S3, cur, 0)
		if Rank(e, 0) != want[k] {
			t.Errorf("dim of invariants in V^%d = %d, want %d", k+1, Rank(e, 0), want[k])
		}
		next := make([]fingroup.Mat, len(cur))
		for i := range cur {
			next[i] = Kron(cur[i], M[i])
		}
		cur = next
	}
	for _, p := range []int{5, 7} {
		S3p, Mp := s3Plane(t, p)
		e, err := Average(S3p, Mp, p)
		if err != nil || Rank(e, p) != 0 {
			t.Errorf("p = %d: the plane should have no invariant vector", p)
		}
	}
	S3p, Mp := s3Plane(t, 3)
	if _, err := Average(S3p, Mp, 3); err == nil {
		t.Error("p = 3 divides 6, the average should not exist")
	}
}

func TestS4Edges(t *testing.T) {
	S4, _ := s4Perm(t)
	var edges [][2]int
	for i := 0; i < 4; i++ {
		for j := i + 1; j < 4; j++ {
			edges = append(edges, [2]int{i, j})
		}
	}
	idx := func(a, b int) int {
		if a > b {
			a, b = b, a
		}
		for k, e := range edges {
			if e == [2]int{a, b} {
				return k
			}
		}
		return -1
	}
	mats := make([]fingroup.Mat, len(S4.Elems))
	for i, g := range S4.Elems {
		m := make(fingroup.Mat, 6)
		for r := range m {
			m[r] = make([]int, 6)
		}
		for k, e := range edges {
			m[idx(g[e[0]], g[e[1]])][k] = 1
		}
		mats[i] = m
	}
	e, _ := Average(S4, mats, 0)
	if Rank(e, 0) != 1 {
		t.Errorf("dim (C^6)^G = %d, want 1", Rank(e, 0))
	}
	// End_G(V) = Hom(V, V)^G, and X -> M(g) X M(g^{-1}) is Kron(M(g), M(g^{-1})^T) on the rows of X.
	hom := make([]fingroup.Mat, len(mats))
	for i, g := range S4.Elems {
		inv := mats[S4.Index(groups.Inv(g))]
		tr := make(fingroup.Mat, 6)
		for r := range tr {
			tr[r] = make([]int, 6)
			for c := range tr[r] {
				tr[r][c] = inv[c][r]
			}
		}
		hom[i] = Kron(mats[i], tr)
	}
	E, _ := Average(S4, hom, 0)
	if Rank(E, 0) != 3 {
		t.Errorf("dim End_G = %d, want 3", Rank(E, 0))
	}
}

func TestUnitarizeD3(t *testing.T) {
	_, M := s3Plane(t, 0)
	var mats []CMat
	for _, m := range M {
		c := make(CMat, 2)
		for i := range c {
			c[i] = []complex128{complex(float64(m[i][0]), 0), complex(float64(m[i][1]), 0)}
		}
		mats = append(mats, c)
	}
	H, _, U := Unitarize(mats)
	want := [][]float64{{4.0 / 3, -2.0 / 3}, {-2.0 / 3, 4.0 / 3}}
	for i := range H {
		for j := range H[i] {
			if cmplx.Abs(H[i][j]-complex(want[i][j], 0)) > 1e-12 {
				t.Errorf("H[%d][%d] = %v, want %v", i, j, H[i][j], want[i][j])
			}
		}
	}
	for _, u := range U {
		uu := cmul(Adjoint(u), u)
		for i := range uu {
			for j := range uu[i] {
				d := 0.0
				if i == j {
					d = 1
				}
				if cmplx.Abs(uu[i][j]-complex(d, 0)) > 1e-12 {
					t.Fatalf("U*U != I for %v", u)
				}
			}
		}
	}
	// The rotation r becomes the rotation through 120 degrees.
	r := U[1]
	if math.Abs(real(r[0][0])+0.5) > 1e-12 || math.Abs(real(r[1][0])-math.Sqrt(3)/2) > 1e-12 {
		t.Errorf("unitarized r = %v", r)
	}
}

// TestS4ProjectionAverage is the compute exercise: pi(x) = x_4 (1, 1, 1, 1), averaged over S4,
// is the matrix with all entries 1/4, and its kernel is the space V_0 of vectors of sum 0.
func TestS4ProjectionAverage(t *testing.T) {
	S4, mats := s4Perm(t)
	pi := zeros(4, 4)
	for i := 0; i < 4; i++ {
		pi[i][3].SetInt64(1)
	}
	bar, err := Conjugate(S4, mats, pi, 0)
	if err != nil {
		t.Fatal(err)
	}
	quarter := zeros(4, 4)
	for i := range quarter {
		for j := range quarter[i] {
			quarter[i][j].SetFrac64(1, 4)
		}
	}
	if !Equal(bar, quarter) {
		t.Errorf("average of pi is %v, want all entries 1/4", bar)
	}
	K := Kernel(bar, 0)
	if len(K) != 3 {
		t.Fatalf("kernel has dimension %d, want 3", len(K))
	}
	for _, v := range K {
		if sum(v).Sign() != 0 {
			t.Errorf("kernel vector %v does not have sum 0", v)
		}
	}
}
