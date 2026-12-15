package smith

import (
	"math/big"
	"math/rand"
	"testing"
)

// diagonal returns the diagonal of d as int64 values.
func diagonal(d Matrix) []int64 {
	var out []int64
	for k := 0; k < len(d) && k < len(d[0]); k++ {
		out = append(out, d[k][k].Int64())
	}
	return out
}

func equal(a, b Matrix) bool {
	for i := range a {
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// check tests that p a q = d, that p and q have determinant 1 or -1, and
// that d is in Smith form.
func check(t *testing.T, a Matrix) Matrix {
	t.Helper()
	p, d, q := Form(a)
	if !equal(p.Mul(a).Mul(q), d) {
		t.Fatalf("PAQ is not D for %v", a)
	}
	for _, m := range []Matrix{p, q} {
		if x := Det(m); x.CmpAbs(big.NewInt(1)) != 0 {
			t.Fatalf("a transforming matrix has determinant %v", x)
		}
	}
	for i := range d {
		for j := range d[i] {
			if i != j && d[i][j].Sign() != 0 {
				t.Fatalf("D is not diagonal: %v", d)
			}
		}
	}
	diag := diagonal(d)
	for k := range diag {
		if diag[k] < 0 {
			t.Fatalf("negative entry in %v", diag)
		}
		if k > 0 && diag[k-1] == 0 && diag[k] != 0 {
			t.Fatalf("a zero before a nonzero entry in %v", diag)
		}
		if k > 0 && diag[k-1] != 0 && diag[k]%diag[k-1] != 0 {
			t.Fatalf("%d does not divide %d", diag[k-1], diag[k])
		}
	}
	return d
}

func TestExamples(t *testing.T) {
	cases := []struct {
		a    [][]int64
		want []int64
	}{
		{[][]int64{{2, 4}, {6, 8}}, []int64{2, 4}}, // Z^2 / <(2, 4), (6, 8)>
		{[][]int64{{2, 4}, {4, 2}}, []int64{2, 6}}, // the torus of fig:fab-torus
		{[][]int64{{6, 0, 0}, {0, 10, 0}, {0, 0, 15}}, []int64{1, 30, 30}},
		{[][]int64{{4, 0}, {0, 6}}, []int64{2, 12}}, // Z/4 x Z/6
		{[][]int64{{2, 4, 4}, {-6, 6, 12}, {10, -4, -16}}, []int64{2, 6, 12}},
	}
	for _, c := range cases {
		d := check(t, FromInts(c.a))
		got := diagonal(d)
		for k := range c.want {
			if got[k] != c.want[k] {
				t.Errorf("Smith form of %v is %v, want %v", c.a, got, c.want)
				break
			}
		}
	}
}

// gcdMinors returns the gcd of the j by j minors of a.
func gcdMinors(a Matrix, j int) *big.Int {
	g := new(big.Int)
	var rows, cols []int
	var pick func(set *[]int, from, n int, done func())
	pick = func(set *[]int, from, n int, done func()) {
		if len(*set) == j {
			done()
			return
		}
		for x := from; x < n; x++ {
			*set = append(*set, x)
			pick(set, x+1, n, done)
			*set = (*set)[:len(*set)-1]
		}
	}
	pick(&rows, 0, len(a), func() {
		pick(&cols, 0, len(a[0]), func() {
			m := make(Matrix, j)
			for r, i := range rows {
				m[r] = make([]*big.Int, j)
				for c, k := range cols {
					m[r][c] = a[i][k]
				}
			}
			g.GCD(nil, nil, g, new(big.Int).Abs(Det(m)))
		})
	})
	return g
}

func TestMinors(t *testing.T) {
	// prop:fab-smith-minors: d_1 d_2 ... d_j is the gcd of the j by j minors.
	rng := rand.New(rand.NewSource(8))
	for trial := 0; trial < 300; trial++ {
		m, n := 2+rng.Intn(3), 2+rng.Intn(3)
		rows := make([][]int64, m)
		for i := range rows {
			rows[i] = make([]int64, n)
			for j := range rows[i] {
				rows[i][j] = int64(rng.Intn(19) - 9)
				if trial%3 == 0 {
					rows[i][j] *= 6
				}
			}
		}
		a := FromInts(rows)
		diag := diagonal(check(t, a))
		prod := big.NewInt(1)
		for j := 1; j <= len(diag); j++ {
			prod.Mul(prod, big.NewInt(diag[j-1]))
			if g := gcdMinors(a, j); g.Cmp(prod) != 0 {
				t.Fatalf("%v: gcd of the %d-minors is %v, product of the d is %v", rows, j, g, prod)
			}
		}
	}
}

func TestStructure(t *testing.T) {
	// Z^3 modulo the rows (2, 4, 4) and (-6, 6, 12) is Z x Z/2 x Z/6.
	free, f := Structure(FromInts([][]int64{{2, 4, 4}, {-6, 6, 12}}))
	if free != 1 || len(f) != 2 || f[0].Int64() != 2 || f[1].Int64() != 6 {
		t.Errorf("got Z^%d and %v, want Z^1 and [2 6]", free, f)
	}
	// Z/6 x Z/10 x Z/15 is Z/30 x Z/30.
	free, f = Structure(FromInts([][]int64{{6, 0, 0}, {0, 10, 0}, {0, 0, 15}}))
	if free != 0 || len(f) != 2 || f[0].Int64() != 30 || f[1].Int64() != 30 {
		t.Errorf("got Z^%d and %v, want [30 30]", free, f)
	}
}

func TestCount(t *testing.T) {
	want := map[int]int{1: 1, 8: 3, 16: 5, 32: 7, 36: 4, 72: 6, 100: 4, 64: 11, 96: 7}
	for n, w := range want {
		if got := CountAbelian(n); got != w {
			t.Errorf("%d abelian groups of order %d, want %d", got, n, w)
		}
	}
}
