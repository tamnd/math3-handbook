package sparse

import (
	"math"
	"math/rand"
	"testing"
)

func TestCSRMatVec(t *testing.T) {
	D := [][]float64{{4, 0, 0, 1, 0}, {2, 5, 0, 0, 0}, {0, 3, 6, 1, 0}, {1, 0, 2, 7, 3}, {0, 9, 0, 0, 8}}
	A := FromDense(D)
	wantPtr := []int{0, 2, 4, 7, 11, 13}
	for i, p := range wantPtr {
		if A.RowPtr[i] != p {
			t.Fatalf("RowPtr = %v, want %v", A.RowPtr, wantPtr)
		}
	}
	x := []float64{1, 2, 3, 4, 5}
	y := A.MatVec(x)
	for i := range D {
		s := 0.0
		for j := range D {
			s += D[i][j] * x[j]
		}
		if y[i] != s {
			t.Fatalf("y[%d] = %g, want %g", i, y[i], s)
		}
	}
}

func TestGridCounts(t *testing.T) {
	for _, c := range []struct{ k, nnz int }{{3, 33}, {10, 460}, {100, 49600}} {
		A := Grid(c.k)
		if A.NNZ() != c.nnz || c.nnz != c.k*c.k+4*c.k*(c.k-1) {
			t.Errorf("k = %d: nnz = %d, want %d", c.k, A.NNZ(), c.nnz)
		}
	}
	// storage of the 100 by 100 grid: 8 bytes per value and per index
	A := Grid(100)
	csr := 8*A.NNZ() + 8*A.NNZ() + 8*(A.N+1)
	if csr != 873608 || 8*A.N*A.N != 800000000 {
		t.Errorf("bytes: csr %d dense %d", csr, 8*A.N*A.N)
	}
}

func TestEtreeTridiagonalIsPath(t *testing.T) {
	n := 8
	D := make([][]float64, n)
	for i := range D {
		D[i] = make([]float64, n)
		D[i][i] = 2
		if i > 0 {
			D[i][i-1], D[i-1][i] = -1, -1
		}
	}
	p := FromDense(D).Etree()
	for j := 0; j < n; j++ {
		want := j + 1
		if j == n-1 {
			want = -1
		}
		if p[j] != want {
			t.Fatalf("parent = %v", p)
		}
	}
}

func arrow(n int, denseFirst bool) [][]float64 {
	D := make([][]float64, n)
	for i := range D {
		D[i] = make([]float64, n)
		D[i][i] = float64(n)
	}
	h := n - 1
	if denseFirst {
		h = 0
	}
	for i := 0; i < n; i++ {
		if i != h {
			D[i][h], D[h][i] = 1, 1
		}
	}
	return D
}

func TestArrow(t *testing.T) {
	first := FromDense(arrow(8, true))
	last := FromDense(arrow(8, false))
	if s := Sum(first.ColCounts()); s != 36 {
		t.Errorf("dense row first: nnz(L) = %d, want 36", s)
	}
	if s := Sum(last.ColCounts()); s != 15 {
		t.Errorf("dense row last: nnz(L) = %d, want 15", s)
	}
	for j, p := range last.Etree() {
		if j < 7 && p != 7 || j == 7 && p != -1 {
			t.Fatalf("dense row last: the tree is not a star")
		}
	}
	for j, p := range first.Etree() {
		if j < 7 && p != j+1 {
			t.Fatalf("dense row first: the tree is not a path")
		}
	}
}

// denseCounts counts the nonzeros of each column of L by elimination on the pattern, with no use of the tree.
func denseCounts(g [][]int) []int {
	n := len(g)
	adj := make([]map[int]bool, n)
	for v := range g {
		adj[v] = map[int]bool{}
		for _, w := range g[v] {
			adj[v][w] = true
		}
	}
	c := make([]int, n)
	for j := 0; j < n; j++ {
		later := []int{}
		for w := range adj[j] {
			if w > j {
				later = append(later, w)
			}
		}
		c[j] = len(later) + 1
		for _, a := range later {
			for _, b := range later {
				if a != b {
					adj[a][b] = true
				}
			}
		}
	}
	return c
}

func TestCountsAgainstElimination(t *testing.T) {
	for _, k := range []int{3, 5, 8, 12} {
		A := Grid(k)
		g := A.Graph()
		for _, o := range [][]int{Natural(k * k), RCM(g), MinDegree(g), NestedDissection(k)} {
			B := A.Permute(o)
			want := denseCounts(B.Graph())
			got := B.ColCounts()
			for j := range want {
				if got[j] != want[j] {
					t.Fatalf("k = %d: column %d has %d, want %d", k, j, got[j], want[j])
				}
			}
		}
	}
}

func TestOctagon(t *testing.T) {
	// the cycle 1..8 with the chord {1,5}, numbered from 0 here
	n := 8
	D := make([][]float64, n)
	for i := range D {
		D[i] = make([]float64, n)
		D[i][i] = 4
	}
	edge := func(a, b int) { D[a-1][b-1], D[b-1][a-1] = -1, -1 }
	for v := 1; v <= 8; v++ {
		edge(v, v%8+1)
	}
	edge(1, 5)
	A := FromDense(D)
	if A.NNZ() != 26 || Sum(A.ColCounts()) != 24 {
		t.Errorf("octagon: nnz(A) = %d, nnz(L) = %d", A.NNZ(), Sum(A.ColCounts()))
	}
	for j, p := range A.Etree() {
		if j < 7 && p != j+1 {
			t.Fatalf("octagon: the tree is not a path")
		}
	}
	if A.Bandwidth() != 7 || A.Envelope() != 16 {
		t.Errorf("natural: bandwidth %d envelope %d", A.Bandwidth(), A.Envelope())
	}
	// exercise spm-rcm-hand: the order 6, 7, 5, 8, 4, 1, 3, 2
	o := RCM(A.Graph())
	want := []int{5, 6, 4, 7, 3, 0, 2, 1}
	for i := range want {
		if o[i] != want[i] {
			t.Fatalf("RCM order %v", o)
		}
	}
	B := A.Permute(o)
	if B.Bandwidth() != 3 || B.Envelope() != 14 || Sum(B.ColCounts()) != 22 {
		t.Errorf("RCM: bandwidth %d envelope %d nnz(L) %d", B.Bandwidth(), B.Envelope(), Sum(B.ColCounts()))
	}
}

func TestExerciseNumbers(t *testing.T) {
	// spm-five-point-count: the lower triangle and the 1% threshold
	for _, k := range []int{3, 30} {
		A := Grid(k)
		if (A.NNZ()+k*k)/2 != 3*k*k-2*k {
			t.Errorf("k = %d: lower triangle", k)
		}
	}
	frac := func(k int) float64 { return float64(5*k*k-4*k) / float64(k*k*k*k) }
	if frac(21) < 0.01 || frac(22) >= 0.01 || 5*21*21-4*21 != 2121 || 5*22*22-4*22 != 2332 {
		t.Errorf("threshold: %v %v", frac(21), frac(22))
	}
	// chk:spm-storage and chk:spm-opening
	if 8*(7e6+7e6+1e6+1) != 120000008 || 8*(2*4996000+1e6+1) != 87936008 {
		t.Errorf("bytes")
	}
	// spm-half-bandwidth: the order by diagonals
	for _, k := range []int{3, 10, 30} {
		order := make([]int, 0, k*k)
		for s := 0; s <= 2*k-2; s++ {
			for i := 0; i < k; i++ {
				if j := s - i; j >= 0 && j < k {
					order = append(order, i*k+j)
				}
			}
		}
		B := Grid(k).Permute(order)
		if B.Bandwidth() != k {
			t.Errorf("k = %d: diagonal order bandwidth %d", k, B.Bandwidth())
		}
		if k == 10 && Sum(B.ColCounts()) != 805 {
			t.Errorf("diagonal order nnz(L) %d", Sum(B.ColCounts()))
		}
	}
	// spm-arrow-orders: L in the order 2, 3, 4, 1
	D := [][]float64{{4, 1, 1, 1}, {1, 4, 0, 0}, {1, 0, 4, 0}, {1, 0, 0, 4}}
	L, err := FromDense(D).Permute([]int{1, 2, 3, 0}).Cholesky()
	if err != nil {
		t.Fatal(err)
	}
	Ld := L.Dense()
	if Ld[0][0] != 2 || Ld[3][0] != 0.5 || math.Abs(Ld[3][3]-math.Sqrt(13)/2) > 1e-15 {
		t.Errorf("arrow L = %v", Ld)
	}
	if Sum(FromDense(D).ColCounts()) != 10 || Sum(FromDense(D).Permute([]int{1, 2, 3, 0}).ColCounts()) != 7 {
		t.Errorf("arrow counts")
	}
	// spm-compute-orders: the exponents from k = 50 to 100
	n50 := []float64{125049, 87025, 38269, 48619}
	n100 := []float64{1000099, 681550, 221032, 258661}
	w50 := []float64{6333447, 3377375, 1272379, 1688887}
	w100 := []float64{100666897, 52009750, 15328720, 15561079}
	an := []float64{3.00, 2.97, 2.53, 2.41}
	aw := []float64{3.99, 3.94, 3.59, 3.20}
	for i := range an {
		if math.Round(100*math.Log2(n100[i]/n50[i])) != math.Round(100*an[i]) || math.Round(100*math.Log2(w100[i]/w50[i])) != math.Round(100*aw[i]) {
			t.Errorf("exponent %d", i)
		}
	}
	if math.Round(100*(2+math.Log2(math.Log(100)/math.Log(50)))) != 224 {
		t.Errorf("k^2 log k exponent")
	}
	// spm-etree-tridiagonal: cyclic reduction has p levels for n = 2^p - 1
	for p := 3; p <= 5; p++ {
		n := 1<<p - 1
		D := make([][]float64, n)
		for i := range D {
			D[i] = make([]float64, n)
			D[i][i] = 2
			if i > 0 {
				D[i][i-1], D[i-1][i] = -1, -1
			}
		}
		order := []int{}
		for step := 1; step <= n; step *= 2 {
			for v := step; v <= n; v += 2 * step {
				order = append(order, v-1)
			}
		}
		if h := Height(FromDense(D).Permute(order).Etree()); h != p {
			t.Errorf("n = %d: height %d", n, h)
		}
	}
}

func TestThreeByThree(t *testing.T) {
	A := Grid(3)
	if s := Sum(A.ColCounts()); s != 29 {
		t.Errorf("natural: %d, want 29", s)
	}
	nd := NestedDissection(3)
	want := []int{0, 6, 3, 2, 8, 5, 1, 4, 7}
	for i := range want {
		if nd[i] != want[i] {
			t.Fatalf("nested dissection order %v, want %v", nd, want)
		}
	}
	B := A.Permute(nd)
	wantParent := []int{2, 2, 6, 5, 5, 6, 7, 8, -1}
	wantCount := []int{3, 3, 4, 3, 3, 4, 3, 2, 1}
	p, c := B.Etree(), B.ColCounts()
	for i := range wantParent {
		if p[i] != wantParent[i] || c[i] != wantCount[i] {
			t.Fatalf("parent %v counts %v", p, c)
		}
	}
	md := MinDegree(A.Graph())
	wantMD := []int{0, 2, 6, 8, 1, 3, 4, 5, 7}
	for i := range wantMD {
		if md[i] != wantMD[i] {
			t.Fatalf("minimum degree order %v, want %v", md, wantMD)
		}
	}
	if s := Sum(A.Permute(md).ColCounts()); s != 26 {
		t.Errorf("minimum degree: %d, want 26", s)
	}
}

func TestNaturalBand(t *testing.T) {
	for _, k := range []int{3, 10, 12, 30} {
		c := Grid(k).ColCounts()
		if Sum(c) != k*k*k+k-1 {
			t.Errorf("k = %d: nnz(L) = %d, want %d", k, Sum(c), k*k*k+k-1)
		}
		if Work(c) <= (k*k-1)*(k*k-1) {
			t.Errorf("k = %d: work %d is not above (k^2-1)^2", k, Work(c))
		}
	}
	if w := Work(Grid(10).ColCounts()); w != 10687 {
		t.Errorf("work for k = 10: %d", w)
	}
	if b := Grid(10).Bandwidth(); b != 10 {
		t.Errorf("bandwidth for k = 10: %d", b)
	}
}

func TestFourOrders30(t *testing.T) {
	nnz, work := Fill(30)
	wn := [4]int{27029, 19315, 10351, 13699}
	ww := [4]int{828067, 459825, 198771, 316301}
	if nnz != wn || work != ww {
		t.Errorf("k = 30: nnz %v work %v", nnz, work)
	}
	A := Grid(30)
	g := A.Graph()
	bw := [4]int{30, 30, 850, 742}
	env := [4]int{26129, 18415, 230501, 44537}
	ht := [4]int{900, 900, 109, 82}
	for t2, o := range [][]int{Natural(900), RCM(g), MinDegree(g), NestedDissection(30)} {
		B := A.Permute(o)
		if B.Bandwidth() != bw[t2] || B.Envelope() != env[t2] {
			t.Errorf("order %d: bandwidth %d envelope %d", t2, B.Bandwidth(), B.Envelope())
		}
		if h := Height(B.Etree()); h != ht[t2] {
			t.Errorf("order %d: height %d", t2, h)
		}
	}
}

func TestFourOrders10And50(t *testing.T) {
	// the table of exercise spm-compute-orders
	want := map[int][2][4]int{
		10: {{1009, 805, 656, 778}, {10687, 7075, 5152, 7146}},
		50: {{125049, 87025, 38269, 48619}, {6333447, 3377375, 1272379, 1688887}},
	}
	for k, w := range want {
		nnz, work := Fill(k)
		if nnz != w[0] || work != w[1] {
			t.Errorf("k = %d: nnz %v work %v", k, nnz, work)
		}
	}
}

func TestOddEvenPath(t *testing.T) {
	// exercise spm-etree-tridiagonal: the path 1, ..., 7 in the order 1, 3, 5, 7, 2, 4, 6
	D := make([][]float64, 7)
	for i := range D {
		D[i] = make([]float64, 7)
		D[i][i] = 2
		if i > 0 {
			D[i][i-1], D[i-1][i] = -1, -1
		}
	}
	B := FromDense(D).Permute([]int{0, 2, 4, 6, 1, 3, 5})
	parent := B.Etree()
	want := []int{4, 4, 5, 6, 5, 6, -1}
	for i := range want {
		if parent[i] != want[i] {
			t.Fatalf("parent = %v", parent)
		}
	}
	if Sum(B.ColCounts()) != 15 || Height(parent) != 4 {
		t.Errorf("nnz %d height %d", Sum(B.ColCounts()), Height(parent))
	}
}

func TestFourOrders100(t *testing.T) {
	if testing.Short() {
		t.Skip("long")
	}
	nnz, work := Fill(100)
	wn := [4]int{1000099, 681550, 221032, 258661}
	ww := [4]int{100666897, 52009750, 15328720, 15561079}
	if nnz != wn || work != ww {
		t.Errorf("k = 100: nnz %v work %v", nnz, work)
	}
}

func TestNestedDissectionBounds(t *testing.T) {
	want := map[int][2]int{3: {26, 82}, 7: {288, 1926}, 15: {2272, 29358}, 31: {14792, 349790},
		63: {85416, 3577502}, 127: {455560, 33262270}, 255: {2299784, 291440158}}
	for p := 2; p <= 8; p++ {
		k := 1<<p - 1
		c := Grid(k).Permute(NestedDissection(k)).ColCounts()
		nnz, w := Sum(c), Work(c)
		if nnz != want[k][0] || w != want[k][1] {
			t.Errorf("k = %d: nnz %d work %d", k, nnz, w)
		}
		m := float64(k + 1)
		if float64(nnz) >= 7.75*m*m*float64(p) || float64(w) >= 74.5*m*m*m {
			t.Errorf("k = %d: above the bounds", k)
		}
		if k == 255 {
			// the constants quoted in the text: 4.4 (k+1)^2 log2(k+1), 17.4 (k+1)^3, ratios 7.2 and more than 14
			r1, r2 := float64(nnz)/(m*m*8), float64(w)/(m*m*m)
			nat := k*k*k + k - 1
			if math.Round(r1*10) != 44 || math.Round(r2*10) != 174 || math.Round(float64(nat)/float64(nnz)*10) != 72 ||
				float64(k*k-1)*float64(k*k-1) <= 14*float64(w) {
				t.Errorf("k = 255: ratios %.2f %.2f", r1, r2)
			}
		}
	}
}

func TestRCMRandom(t *testing.T) {
	// the factor fills the envelope of the RCM order exactly, whatever the first numbering
	A := Grid(10)
	for seed := int64(1); seed <= 5; seed++ {
		r := rand.New(rand.NewSource(seed))
		B := A.Permute(r.Perm(100))
		C := B.Permute(RCM(B.Graph()))
		if C.Bandwidth() > 11 || Sum(C.ColCounts()) != C.Envelope()+100 {
			t.Errorf("seed %d: bandwidth %d envelope %d nnz(L) %d", seed, C.Bandwidth(), C.Envelope(), Sum(C.ColCounts()))
		}
	}
}

func TestCholeskyAgainstDense(t *testing.T) {
	for _, k := range []int{4, 7} {
		A := Grid(k)
		for _, o := range [][]int{Natural(k * k), RCM(A.Graph()), NestedDissection(k)} {
			B := A.Permute(o)
			L, err := B.Cholesky()
			if err != nil {
				t.Fatal(err)
			}
			got := L.Dense()
			want := denseCholesky(B.Dense())
			for i := range want {
				for j := range want {
					if math.Abs(got[i][j]-want[i][j]) > 1e-12 {
						t.Fatalf("k = %d: L[%d][%d] = %g, want %g", k, i, j, got[i][j], want[i][j])
					}
				}
			}
			if L.ColPtr[L.N] != Sum(B.ColCounts()) {
				t.Errorf("stored %d entries, counts give %d", L.ColPtr[L.N], Sum(B.ColCounts()))
			}
		}
	}
	if _, err := FromDense([][]float64{{1, 2}, {2, 1}}).Cholesky(); err != ErrNotPositive {
		t.Errorf("an indefinite matrix passed")
	}
}

func denseCholesky(A [][]float64) [][]float64 {
	n := len(A)
	L := make([][]float64, n)
	for i := range L {
		L[i] = make([]float64, n)
	}
	for j := 0; j < n; j++ {
		s := A[j][j]
		for k := 0; k < j; k++ {
			s -= L[j][k] * L[j][k]
		}
		L[j][j] = math.Sqrt(s)
		for i := j + 1; i < n; i++ {
			s := A[i][j]
			for k := 0; k < j; k++ {
				s -= L[i][k] * L[j][k]
			}
			L[i][j] = s / L[j][j]
		}
	}
	return L
}
