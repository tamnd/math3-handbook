package jordan

import (
	"math"
	"math/big"
	"math/cmplx"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/minpoly"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

// The 4 by 4 matrix of the text: A = 2I + N with N nilpotent, Jordan form J_3(2) + J_1(2).
var textA = [][]int64{{2, -1, 0, 0}, {-1, 2, 1, 0}, {0, -1, 2, 0}, {-1, -2, 1, 2}}

func TestRankSequenceText(t *testing.T) {
	a := minpoly.FromInts(textA)
	r := RankSequence(a, rat(2, 1))
	if !slices.Equal(r, []int{4, 2, 1, 0, 0}) {
		t.Fatalf("ranks %v", r)
	}
	if s := BlockSizes(r); !slices.Equal(s, []int{3, 1}) {
		t.Fatalf("sizes %v", s)
	}
	if d := DotDiagram(r); !slices.Equal(d, []int{2, 1, 1}) || !slices.Equal(Conjugate(d), []int{3, 1}) {
		t.Fatalf("dot diagram %v", d)
	}
}

func TestStructureTwoEigenvalues(t *testing.T) {
	// J_2(1) + J_1(1) + J_2(-1), conjugated by a unimodular matrix S and its inverse.
	j := Form([]Block{{rat(1, 1), 2}, {rat(1, 1), 1}, {rat(-1, 1), 2}})
	s := minpoly.FromInts([][]int64{{1, 1, 0, 0, 0}, {0, 1, 1, 0, 0}, {0, 0, 1, 1, 0}, {0, 0, 0, 1, 1}, {0, 0, 0, 0, 1}})
	si := minpoly.FromInts([][]int64{{1, -1, 1, -1, 1}, {0, 1, -1, 1, -1}, {0, 0, 1, -1, 1}, {0, 0, 0, 1, -1}, {0, 0, 0, 0, 1}})
	if !minpoly.Equal(minpoly.Mul(s, si), minpoly.Identity(5)) {
		t.Fatal("si is not the inverse of s")
	}
	a := minpoly.Mul(minpoly.Mul(s, j), si)
	bs, err := Structure(a, []*big.Rat{rat(1, 1), rat(-1, 1)})
	if err != nil {
		t.Fatal(err)
	}
	if !minpoly.Equal(Form(bs), j) {
		t.Fatalf("blocks %v", bs)
	}
	if _, err := Structure(a, []*big.Rat{rat(1, 1)}); err != ErrNotSplit {
		t.Fatalf("want ErrNotSplit, got %v", err)
	}
}

// Each partition of n is the block sizes of one nilpotent Jordan form, and the ranks give it back.
func TestPartitionsRoundTrip(t *testing.T) {
	counts := []int{1, 1, 2, 3, 5, 7, 11, 15}
	for n := 1; n <= 7; n++ {
		ps := Partitions(n)
		if len(ps) != counts[n] {
			t.Fatalf("p(%d) = %d", n, len(ps))
		}
		for _, p := range ps {
			var bs []Block
			for _, s := range p {
				bs = append(bs, Block{rat(0, 1), s})
			}
			r := RankSequence(Form(bs), rat(0, 1))
			if got := BlockSizes(r); !slices.Equal(got, p) {
				t.Fatalf("partition %v gave %v", p, got)
			}
			if !slices.Equal(Conjugate(DotDiagram(r)), p) {
				t.Fatalf("dot diagram of %v", p)
			}
		}
	}
}

// e^{tJ} from the formula agrees with the series sum of (tJ)^k / k!.
func TestExpBlock(t *testing.T) {
	const n, lambda, tt = 4, -0.5, 1.7
	e := ExpBlock(lambda, n, tt)
	sum := make([][]float64, n)
	term := make([][]float64, n)
	for i := range n {
		sum[i] = make([]float64, n)
		term[i] = make([]float64, n)
		sum[i][i], term[i][i] = 1, 1
	}
	for k := 1; k < 60; k++ {
		next := make([][]float64, n)
		for i := range n {
			next[i] = make([]float64, n)
			for j := range n {
				v := lambda * term[i][j]
				if j > 0 {
					v += term[i][j-1]
				}
				next[i][j] = v * tt / float64(k)
				sum[i][j] += next[i][j]
			}
		}
		term = next
	}
	for i := range n {
		for j := range n {
			if math.Abs(e[i][j]-sum[i][j]) > 1e-12 {
				t.Fatalf("entry (%d, %d): %g against %g", i, j, e[i][j], sum[i][j])
			}
		}
	}
}

// det(M) by elimination with partial pivoting, in complex numbers.
func det(m [][]complex128) complex128 {
	n := len(m)
	a := make([][]complex128, n)
	for i := range m {
		a[i] = slices.Clone(m[i])
	}
	d := complex(1, 0)
	for c := range n {
		p := c
		for r := c + 1; r < n; r++ {
			if cmplx.Abs(a[r][c]) > cmplx.Abs(a[p][c]) {
				p = r
			}
		}
		if p != c {
			a[p], a[c] = a[c], a[p]
			d = -d
		}
		d *= a[c][c]
		for r := c + 1; r < n; r++ {
			f := a[r][c] / a[c][c]
			for k := c; k < n; k++ {
				a[r][k] -= f * a[c][k]
			}
		}
	}
	return d
}

// A perturbation of size 1e-10 in the corner of the nilpotent block of size 10 moves its eigenvalues from 0 to the
// circle of radius (1e-10)^(1/10) = 0.1: det(N + εE - zI) = z^10 - ε vanishes at z = 0.1 ω for ω^10 = 1.
func TestPerturbedBlock(t *testing.T) {
	const n, eps = 10, 1e-10
	m := make([][]complex128, n)
	at := func(z complex128) complex128 {
		for i := range n {
			m[i] = make([]complex128, n)
			m[i][i] = -z
			if i+1 < n {
				m[i][i+1] = 1
			}
		}
		m[n-1][0] = eps
		return det(m)
	}
	for k := range n {
		z := cmplx.Rect(0.1, 2*math.Pi*float64(k)/n)
		if d := at(z); cmplx.Abs(d) > 1e-20 {
			t.Fatalf("det at %v is %v", z, d)
		}
	}
	// z^10 - ε at z = 0.05 is about -1e-10, far from 0
	if d := at(0.05); math.Abs(real(d)+eps) > 1e-12 {
		t.Fatalf("det at 0.05 is %v", d)
	}
}

// The matrix of the computing exercise: Jordan form J_3(1) + J_1(1) + J_2(-2).
func TestExerciseMatrix(t *testing.T) {
	a := minpoly.FromInts([][]int64{{0, 1, 4, 2, -1, 3}, {11, -4, 6, 0, -4, 4}, {13, -7, -1, -4, -2, -2},
		{-13, 7, 2, 5, 2, 2}, {-3, 2, 3, 2, 0, 3}, {-7, 4, -1, 1, 2, 0}})
	if r := RankSequence(a, rat(1, 1)); !slices.Equal(r, []int{6, 4, 3, 2, 2}) {
		t.Fatalf("ranks for 1: %v", r)
	}
	if r := RankSequence(a, rat(-2, 1)); !slices.Equal(r, []int{6, 5, 4, 4}) {
		t.Fatalf("ranks for -2: %v", r)
	}
	bs, err := Structure(a, []*big.Rat{rat(1, 1), rat(-2, 1)})
	if err != nil {
		t.Fatal(err)
	}
	want := Form([]Block{{rat(1, 1), 3}, {rat(1, 1), 1}, {rat(-2, 1), 2}})
	if !minpoly.Equal(Form(bs), want) {
		t.Fatalf("blocks %v", bs)
	}
}
