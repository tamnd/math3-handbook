package selection

import (
	"math"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C3/qr"
	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/linmodel"
)

// The simulated data of Section 6.2: SimN points uniform on [-1, 1] from the seed SimSeed, the truth
// f(x) = e^x cos 4x and the noise standard deviation SimSigma. Bias and variance are averaged over GridN equally
// spaced points of [-1, 1].
const (
	SimSeed  = 2
	SimN     = 50
	SimSigma = 0.5
	GridN    = 201
)

// Truth is the true regression function of the simulated data.
func Truth(x float64) float64 { return math.Exp(x) * math.Cos(4*x) }

// Simulated returns the SimN points x of the simulated design.
func Simulated() []float64 {
	r := cluster.NewRng(SimSeed)
	x := make([]float64, SimN)
	for i := range x {
		x[i] = 2*r.Float() - 1
	}
	return x
}

// Grid returns the GridN equally spaced points of [-1, 1].
func Grid() []float64 {
	g := make([]float64, GridN)
	for i := range g {
		g[i] = -1 + 2*float64(i)/float64(GridN-1)
	}
	return g
}

func truthAt(x []float64) []float64 {
	f := make([]float64, len(x))
	for i, v := range x {
		f[i] = Truth(v)
	}
	return f
}

// PolyBiasVar returns the squared bias and the variance of the least squares polynomial of degree d at the grid
// points, averaged, for responses f(x_i) + noise. With X = QR, the fit at x0 is w^T Q^T y with R^T w = p(x0), so the
// bias is f(x0) - w^T Q^T f and the variance is sigma^2 ||w||^2.
func PolyBiasVar(d int) (bias2, variance float64) {
	x := Simulated()
	h := qr.HouseholderQR(linmodel.Powers(x, d))
	c := h.QTVec(truthAt(x))
	p := d + 1
	for _, g := range Grid() {
		w := make([]float64, p)
		pw := 1.0
		for j := range p { // forward substitution with R^T
			s := pw
			for i := range j {
				s -= h.R.At(i, j) * w[i]
			}
			w[j] = s / h.R.At(j, j)
			pw *= g
		}
		fit, ww := 0.0, 0.0
		for j := range p {
			fit += w[j] * c[j]
			ww += w[j] * w[j]
		}
		bias2 += (Truth(g) - fit) * (Truth(g) - fit)
		variance += SimSigma * SimSigma * ww
	}
	return bias2 / GridN, variance / GridN
}

// KNNBiasVar returns the squared bias and the variance sigma^2 / k of k-nearest neighbour regression at the grid
// points, averaged. Ties in the distance go to the point that comes first.
func KNNBiasVar(k int) (bias2, variance float64) {
	x := Simulated()
	for _, g := range Grid() {
		idx := make([]int, len(x))
		for i := range idx {
			idx[i] = i
		}
		sort.SliceStable(idx, func(a, b int) bool { return math.Abs(g-x[idx[a]]) < math.Abs(g-x[idx[b]]) })
		m := 0.0
		for _, i := range idx[:k] {
			m += Truth(x[i]) / float64(k)
		}
		bias2 += (Truth(g) - m) * (Truth(g) - m)
	}
	return bias2 / GridN, SimSigma * SimSigma / float64(k)
}

// CpSimulation draws reps response vectors y = f + noise on the simulated design from the seed, fits the
// polynomial of degree d, and returns the mean of Cp with the known sigma^2, the mean of the error on a second,
// independent response vector at the same points, and the standard error of the mean of their difference.
func CpSimulation(d, reps int, seed uint64) (cp, test, se float64) {
	x := Simulated()
	f := truthAt(x)
	X := linmodel.Powers(x, d)
	r := cluster.NewRng(seed)
	n := float64(len(x))
	draw := func() []float64 {
		y := make([]float64, len(x))
		for i := range y {
			y[i] = f[i] + SimSigma*r.Normal()
		}
		return y
	}
	var diffs []float64
	for range reps {
		y, y2 := draw(), draw()
		fit := linmodel.FitQR(X, y)
		tr, te := 0.0, 0.0
		for i := range y {
			tr += fit.Resid[i] * fit.Resid[i] / n
			te += (y2[i] - fit.Fitted[i]) * (y2[i] - fit.Fitted[i]) / n
		}
		c := tr + 2*SimSigma*SimSigma*float64(d+1)/n
		cp += c / float64(reps)
		test += te / float64(reps)
		diffs = append(diffs, c-te)
	}
	return cp, test, SE(diffs)
}

// The simulated noise of Section 6.6: NoiseSets data sets with NoiseN rows and NoiseP features each.
const (
	NoiseN    = 50
	NoiseP    = 1000
	NoiseSets = 50
)

// Noise is one simulated data set: labels 0 or 1 from fair coins, standard normal features independent of the
// labels, and the folds of 10-fold cross-validation, all from the generator with the seed of the set.
type Noise struct {
	X     [][]float64
	Label []int
	Fold  []int
}

// NewNoise draws the data set with the seed: NoiseN uniforms for the labels (below 1/2 gives 1), then the
// features row by row, then the folds.
func NewNoise(seed uint64) *Noise {
	r := cluster.NewRng(seed)
	s := &Noise{X: make([][]float64, NoiseN), Label: make([]int, NoiseN)}
	for i := range s.Label {
		if r.Float() < 0.5 {
			s.Label[i] = 1
		}
	}
	for i := range s.X {
		s.X[i] = make([]float64, NoiseP)
		for j := range s.X[i] {
			s.X[i][j] = r.Normal()
		}
	}
	s.Fold = foldsFrom(r, NoiseN, KFolds)
	return s
}

// top returns the m features with the largest difference of the class means over the rows, largest first.
func (s *Noise) top(rows []int, m int) []int {
	var sum [2][]float64
	var cnt [2]float64
	sum[0], sum[1] = make([]float64, NoiseP), make([]float64, NoiseP)
	for _, i := range rows {
		l := s.Label[i]
		cnt[l]++
		for j, v := range s.X[i] {
			sum[l][j] += v
		}
	}
	score := make([]float64, NoiseP)
	idx := make([]int, NoiseP)
	for j := range score {
		score[j] = math.Abs(sum[1][j]/cnt[1] - sum[0][j]/cnt[0])
		idx[j] = j
	}
	sort.SliceStable(idx, func(a, b int) bool { return score[idx[a]] > score[idx[b]] })
	return idx[:m]
}

// errors returns the number of held-out rows that the nearest centroid rule on the features keep, fitted to the
// training rows, gets wrong; a tie goes to class 0.
func (s *Noise) errors(train, held, keep []int) int {
	var c [2][]float64
	var cnt [2]float64
	c[0], c[1] = make([]float64, len(keep)), make([]float64, len(keep))
	for _, i := range train {
		l := s.Label[i]
		cnt[l]++
		for k, j := range keep {
			c[l][k] += s.X[i][j]
		}
	}
	for l := range 2 {
		for k := range keep {
			c[l][k] /= cnt[l]
		}
	}
	wrong := 0
	for _, i := range held {
		var d [2]float64
		for l := range 2 {
			for k, j := range keep {
				d[l] += (s.X[i][j] - c[l][k]) * (s.X[i][j] - c[l][k])
			}
		}
		pred := 0
		if d[1] < d[0] {
			pred = 1
		}
		if pred != s.Label[i] {
			wrong++
		}
	}
	return wrong
}

// CV returns the 10-fold cross-validated error rates of the nearest centroid rule on m features chosen once on all
// rows (outside the folds) and chosen again from the training rows of each fold (inside).
func (s *Noise) CV(m int) (outside, inside float64) {
	all := make([]int, NoiseN)
	for i := range all {
		all[i] = i
	}
	keep := s.top(all, m)
	wo, wi := 0, 0
	for j := range KFolds {
		var train, held []int
		for i, f := range s.Fold {
			if f == j {
				held = append(held, i)
			} else {
				train = append(train, i)
			}
		}
		wo += s.errors(train, held, keep)
		wi += s.errors(train, held, s.top(train, m))
	}
	return float64(wo) / NoiseN, float64(wi) / NoiseN
}

// RidgeBiasVar returns the squared bias and the variance of ridge regression on the powers 1, x, ..., x^d of the
// simulated design, with the weight lam and the constant not penalized, at the grid points, averaged. The fit at x0
// is s(x0)^T y with s(x0) = X A^{-1} b(x0) and A = X^T X + lam Omega, so the bias is f(x0) - s(x0)^T f and the
// variance is sigma^2 ||s(x0)||^2 (eq:msel-smoother-bv).
func RidgeBiasVar(d int, lam float64) (bias2, variance float64) {
	x := Simulated()
	X := linmodel.Powers(x, d)
	A := mat.Mul(X.T(), X)
	for j := 1; j <= d; j++ {
		A.Set(j, j, A.At(j, j)+lam)
	}
	lu, err := mat.Factor(A)
	if err != nil {
		return math.NaN(), math.NaN()
	}
	f := truthAt(x)
	for _, g := range Grid() {
		b := make([]float64, d+1)
		pw := 1.0
		for j := range b {
			b[j] = pw
			pw *= g
		}
		s := X.MulVec(lu.Solve(b))
		bias := Truth(g) - mat.Dot(s, f)
		bias2 += bias * bias
		variance += SimSigma * SimSigma * mat.Dot(s, s)
	}
	return bias2 / GridN, variance / GridN
}
