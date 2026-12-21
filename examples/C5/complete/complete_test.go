package complete

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/C5/dataset"
)

func TestPrint(t *testing.T) {
	d, err := dataset.Digits("../data")
	if err != nil {
		t.Fatal(err)
	}
	X := d.X
	for _, p := range []float64{0.5} {
		M := Mask(MaskSeed, len(X), 64, p)
		mu, Y := Centre(X, M)
		lams := Grid(Y, M, GridSteps)
		t.Logf("p %v obs %d lammax %.4f", p, Count(M), lams[0]/Ratio)
		H := Not(M)
		for j, r := range Path(Y, M, lams) {
			t.Logf("%2d lam %.3f steps %d rank %d te %.4f tr %.4f rel %.4f", j+1, lams[j], r.Steps, r.Rank, RMSE(r.Z, Y, H), RMSE(r.Z, Y, M), RelErr(AddMeans(r.Z, mu), X, H))
		}
	}
	A := LowRank(SimSeed, 200, 200, 5)
	M := Mask(SimMaskSeed, 200, 200, 0.4)
	lm := LamMax(A, M)
	t.Logf("sim obs %d lammax %.4f sv %.2f", Count(M), lm, SingularValues(A)[:6])
	L0 := LowRank(LowSeed, 30, 30, 2)
	S0 := SparseNoise(SparseSeed, 30, 30, 0.1, 10)
	Xr := Zeros(30, 30)
	for i := range Xr {
		for j := range Xr[i] {
			Xr[i][j] = L0[i][j] + S0[i][j]
		}
	}
	L, S, it := RPCA(Xr, 1/5.477225575051661, 1e-7, 1000)
	t.Logf("rpca it %d relL %.3g relS %.3g", it, RelErr(L, L0, nil), RelErr(S, S0, nil))
}
