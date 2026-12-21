package complete

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C5/dataset"
)

// digits returns the digits, the mask of seed 12 at the fraction, the observed column means and the centred matrix.
func digits(t *testing.T, frac float64) ([][]float64, [][]bool, []float64, [][]float64) {
	t.Helper()
	d, err := dataset.Digits("../data")
	if err != nil {
		t.Fatal(err)
	}
	M := Mask(MaskSeed, len(d.X), 64, frac)
	mu, Y := Centre(d.X, M)
	return d.X, M, mu, Y
}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g", name, got, want)
	}
}

func rankOf(A [][]float64) int {
	s := SingularValues(A)
	r := 0
	for _, x := range s {
		if x > 1e-6*s[0] {
			r++
		}
	}
	return r
}

// SVT of a diagonal matrix soft thresholds its diagonal.
func TestSVTDiagonal(t *testing.T) {
	t.Parallel()
	A := [][]float64{{3, 0, 0}, {0, 0.5, 0}, {0, 0, -2}, {0, 0, 0}}
	Z, k, nuc := SVT(A, 1)
	want := [][]float64{{2, 0, 0}, {0, 0, 0}, {0, 0, -1}, {0, 0, 0}}
	for i := range want {
		for j := range want[i] {
			near(t, "Z", Z[i][j], want[i][j], 1e-12)
		}
	}
	if k != 2 {
		t.Errorf("rank %d, want 2", k)
	}
	near(t, "nuclear norm", nuc, 3, 1e-12)
	// The exercise: the singular values 5, 2 and 0.5 thresholded at 1.
	_, k, nuc = SVT([][]float64{{5, 0, 0}, {0, 2, 0}, {0, 0, 0.5}}, 1)
	if k != 2 {
		t.Errorf("rank %d, want 2", k)
	}
	near(t, "nuclear norm", nuc, 5, 1e-12)
}

// The masks and the counts that the text quotes.
func TestMasks(t *testing.T) {
	t.Parallel()
	for _, c := range []struct {
		frac float64
		want int
	}{{0.3, 34565}, {0.5, 57646}, {0.7, 80635}} {
		if got := Count(Mask(MaskSeed, 1797, 64, c.frac)); got != c.want {
			t.Errorf("fraction %v: %d observed, want %d", c.frac, got, c.want)
		}
	}
	small := Mask(MaskSeed, 10, 10, 0.5)
	if Count(small) != 47 || small[0][0] {
		t.Errorf("10 by 10 mask: %d observed, entry (0, 0) %v", Count(small), small[0][0])
	}
	if got := Count(Mask(SimMaskSeed, 200, 200, 0.4)); got != 16015 {
		t.Errorf("simulated mask: %d observed, want 16015", got)
	}
}

// The path of the digits at the fraction 1/2: the penalties, the ranks, the errors and the singular values.
func TestDigitsPath(t *testing.T) {
	t.Parallel()
	X, M, mu, Y := digits(t, 0.5)
	H := Not(M)
	lams := Grid(Y, M, GridSteps)
	near(t, "lam_max", LamMax(Y, M), 308.75, 0.005)
	for _, c := range []struct {
		j    int
		want float64
	}{{0, 216.13}, {2, 105.90}, {6, 25.43}, {13, 2.09}} {
		near(t, "lam", lams[c.j], c.want, 0.005)
	}
	above := 0
	for _, s := range SingularValues(Fill(Y, M, Zeros(len(Y), 64))) {
		if s > lams[2] {
			above++
		}
	}
	if above != 33 {
		t.Errorf("%d singular values above lam_3, want 33", above)
	}
	path := Path(Y, M, lams)
	steps := 0
	for _, r := range path {
		steps += r.Steps
	}
	if steps != 257 {
		t.Errorf("%d steps along the path, want 257", steps)
	}
	for j, want := range map[int]int{0: 4, 2: 16, 6: 48, 13: 57} {
		if path[j].Rank != want {
			t.Errorf("rank at lam_%d is %d, want %d", j+1, path[j].Rank, want)
		}
	}
	for j, want := range map[int]float64{0: 4.014, 2: 3.412, 13: 3.171} {
		near(t, "hidden RMSE", RMSE(path[j].Z, Y, H), want, 5e-4)
	}
	near(t, "observed RMSE", RMSE(path[13].Z, Y, M), 0.066, 5e-4)
	zero := Zeros(len(Y), 64)
	near(t, "column means RMSE", RMSE(zero, Y, H), 4.332, 5e-4)
	near(t, "soft-impute error", RelErr(AddMeans(path[13].Z, mu), X, H), 0.406, 5e-4)
	near(t, "column means error", RelErr(AddMeans(zero, mu), X, H), 0.555, 5e-4)
}

// The errors of fig:mcp-error at the fractions 0.3 and 0.7.
func TestErrorFractions(t *testing.T) {
	t.Parallel()
	for _, c := range []struct{ frac, soft, mean float64 }{{0.3, 0.458, 0.559}, {0.7, 0.367, 0.554}} {
		X, M, mu, Y := digits(t, c.frac)
		H := Not(M)
		path := Path(Y, M, Grid(Y, M, GridSteps))
		near(t, "soft-impute error", RelErr(AddMeans(path[GridSteps-1].Z, mu), X, H), c.soft, 5e-4)
		near(t, "column means error", RelErr(AddMeans(Zeros(len(Y), 64), mu), X, H), c.mean, 5e-4)
	}
}

// Soft-impute decreases its objective at each step (thm:mcp-soft-impute), here from zero at lam_7.
func TestSoftImputeDecreases(t *testing.T) {
	t.Parallel()
	_, M, _, Y := digits(t, 0.5)
	lam := Grid(Y, M, GridSteps)[6]
	r := SoftImpute(Y, M, lam, nil, 0, 400)
	for k := 1; k < len(r.Objs); k++ {
		if r.Objs[k] > r.Objs[k-1]+1e-9 {
			t.Fatalf("step %d: f rises from %.10g to %.10g", k+1, r.Objs[k-1], r.Objs[k])
		}
	}
	fstar := r.Objs[len(r.Objs)-1]
	near(t, "f(Z_1)", r.Objs[0], 152889.3, 0.05)
	near(t, "f*", fstar, 142162.45, 0.005)
	if r.Rank != 48 {
		t.Errorf("rank %d, want 48", r.Rank)
	}
	if gap := r.Objs[99] - fstar; gap >= 1e-2 {
		t.Errorf("gap after 100 steps %.3g, want below 1e-2", gap)
	}
}

// A simulated 200 by 200 matrix of rank 5 with 40 percent of its entries is recovered to a relative error below
// 10^-4 along 30 penalties of the path.
func TestRecoverRankFive(t *testing.T) {
	t.Parallel()
	A := LowRank(SimSeed, 200, 200, 5)
	M := Mask(SimMaskSeed, 200, 200, 0.4)
	path := Path(A, M, Grid(A, M, 30))
	e14, e30 := RelErr(path[13].Z, A, nil), RelErr(path[29].Z, A, nil)
	near(t, "error at j = 14", e14, 1.02e-2, 5e-5)
	if e30 >= 1e-4 || math.Abs(e30-3.73e-5) > 5e-7 {
		t.Errorf("error at j = 30 is %.4g, want 3.73e-5", e30)
	}
}

// ALS at lam_3: the value f* of soft-impute, the gaps of the 20 starts for k = 12, 16 and 20, and the descent.
func TestALS(t *testing.T) {
	t.Parallel()
	_, M, _, Y := digits(t, 0.5)
	lams := Grid(Y, M, GridSteps)
	var Z [][]float64
	var r Result
	for _, lam := range lams[:3] {
		r = SoftImpute(Y, M, lam, Z, 1e-13, 3000)
		Z = r.Z
	}
	fstar := r.Objs[len(r.Objs)-1]
	near(t, "f*", fstar, 406745.80, 0.005)
	if r.Rank != 16 {
		t.Errorf("rank %d, want 16", r.Rank)
	}
	for _, c := range []struct {
		k                  int
		seed1, lo, hi, tol float64
	}{
		{12, 362.7, 362.70, 362.75, 0.005},
		{16, 8.7e-5, 1.1e-7, 2.9, 0.05},
		{20, 8.0e-3, 3.6e-3, 8.7e-3, 0.05},
	} {
		lo, hi := math.Inf(1), math.Inf(-1)
		for s := uint64(1); s <= 20; s++ {
			_, _, objs := ALS(Y, M, lams[2], Start(s, 64, c.k), 100)
			for i := 1; i < len(objs); i++ {
				if objs[i] > objs[i-1]+1e-9 {
					t.Fatalf("k %d seed %d: F rises at step %d", c.k, s, i+1)
				}
			}
			g := objs[99] - fstar
			if g <= 0 {
				t.Errorf("k %d seed %d: F below f*", c.k, s)
			}
			if s == 1 && math.Abs(g/c.seed1-1) > 0.05 {
				t.Errorf("k %d seed 1: gap %.4g, want %.4g", c.k, g, c.seed1)
			}
			lo, hi = min(lo, g), max(hi, g)
		}
		if math.Abs(lo/c.lo-1) > c.tol || math.Abs(hi/c.hi-1) > c.tol {
			t.Errorf("k %d: gaps from %.4g to %.4g, want %.4g to %.4g", c.k, lo, hi, c.lo, c.hi)
		}
	}
}

// Principal component pursuit on the simulated 30 by 30 matrix of rank 2: exact at 10 percent of wrong entries,
// a failure at 15 percent.
func TestRPCA(t *testing.T) {
	t.Parallel()
	L0 := LowRank(LowSeed, 30, 30, 2)
	lam := 1 / math.Sqrt(30)
	for _, c := range []struct {
		frac  float64
		wrong int
	}{{0.1, 86}, {0.15, 143}} {
		S0 := SparseNoise(SparseSeed, 30, 30, c.frac, 10)
		X := Zeros(30, 30)
		wrong := 0
		for i := range X {
			for j := range X[i] {
				X[i][j] = L0[i][j] + S0[i][j]
				if S0[i][j] != 0 {
					wrong++
				}
			}
		}
		if wrong != c.wrong {
			t.Errorf("fraction %v: %d wrong entries, want %d", c.frac, wrong, c.wrong)
		}
		L, S, steps := RPCA(X, lam, 1e-7, 1000)
		if c.frac == 0.1 {
			if steps != 41 || RelErr(L, L0, nil) >= 1e-6 || RelErr(S, S0, nil) >= 1e-6 || rankOf(L) != 2 {
				t.Errorf("10 percent: %d steps, errors %.3g and %.3g, rank %d", steps, RelErr(L, L0, nil),
					RelErr(S, S0, nil), rankOf(L))
			}
			for i := range S {
				for j := range S[i] {
					if (math.Abs(S[i][j]) > 1e-6) != (S0[i][j] != 0) {
						t.Fatalf("10 percent: support differs at (%d, %d)", i, j)
					}
				}
			}
		} else if rankOf(L) != 4 {
			t.Errorf("15 percent: rank %d, want 4", rankOf(L))
		}
	}
}
