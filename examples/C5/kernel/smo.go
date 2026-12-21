package kernel

import "math"

// SVM is the solution of the dual of the soft-margin support vector machine: the multipliers, the offset and the
// number of steps of SMO.
type SVM struct {
	Lambda []float64
	Beta   float64
	Steps  int
}

// up and low say whether lambda_k may move by +y_k t and by -y_k t for a small t > 0 and stay in [0, C].
func up(y, lam float64, C float64) bool  { return (y > 0 && lam < C) || (y < 0 && lam > 0) }
func low(y, lam float64, C float64) bool { return (y > 0 && lam > 0) || (y < 0 && lam < C) }

// SMO maximizes sum_k lambda_k - 1/2 sum_kl lambda_k lambda_l y_k y_l K_kl over 0 <= lambda_k <= C with
// sum_k lambda_k y_k = 0. G_k is the partial derivative of the objective in lambda_k. Each step moves the pair
// with the largest violation of the KKT conditions, and the loop stops when the violation is at most tol or after
// maxSteps steps.
func SMO(K [][]float64, y []float64, C, tol float64, maxSteps int) SVM {
	n := len(y)
	lam := make([]float64, n)
	G := make([]float64, n)
	for k := range G {
		G[k] = 1
	}
	steps := 0
	// region krn-svm-smo
	for ; steps < maxSteps; steps++ {
		i, j := -1, -1
		for k := 0; k < n; k++ {
			if up(y[k], lam[k], C) && (i < 0 || y[k]*G[k] > y[i]*G[i]) {
				i = k
			}
			if low(y[k], lam[k], C) && (j < 0 || y[k]*G[k] < y[j]*G[j]) {
				j = k
			}
		}
		gap := y[i]*G[i] - y[j]*G[j]
		if gap <= tol {
			break
		}
		t := math.Inf(1)
		if a := K[i][i] + K[j][j] - 2*K[i][j]; a > 0 {
			t = gap / a
		}
		if y[i] > 0 {
			t = math.Min(t, C-lam[i])
		} else {
			t = math.Min(t, lam[i])
		}
		if y[j] > 0 {
			t = math.Min(t, lam[j])
		} else {
			t = math.Min(t, C-lam[j])
		}
		lam[i] += y[i] * t
		lam[j] -= y[j] * t
		for k := 0; k < n; k++ {
			G[k] -= t * y[k] * (K[k][i] - K[k][j])
		}
	}
	// endregion
	return SVM{Lambda: lam, Beta: offset(y, G, lam, C), Steps: steps}
}

// offset returns the mean of y_k G_k over the free multipliers, 0 < lambda_k < C, or the midpoint of the bounds
// on beta when no multiplier is free.
func offset(y, G, lam []float64, C float64) float64 {
	s, m := 0.0, 0
	for k := range y {
		if lam[k] > 0 && lam[k] < C {
			s += y[k] * G[k]
			m++
		}
	}
	if m > 0 {
		return s / float64(m)
	}
	hi, lo := math.Inf(-1), math.Inf(1)
	for k := range y {
		if up(y[k], lam[k], C) {
			hi = math.Max(hi, y[k]*G[k])
		}
		if low(y[k], lam[k], C) {
			lo = math.Min(lo, y[k]*G[k])
		}
	}
	return (hi + lo) / 2
}

// KKTGap returns the largest violation of the KKT conditions by lambda, computed afresh from K: the largest
// y_k G_k over the multipliers that may move up minus the least over those that may move down, or 0.
func KKTGap(K [][]float64, y, lam []float64, C float64) float64 {
	hi, lo := math.Inf(-1), math.Inf(1)
	for k := range y {
		g := 1.0
		for l := range y {
			g -= y[k] * lam[l] * y[l] * K[k][l]
		}
		if up(y[k], lam[k], C) {
			hi = math.Max(hi, y[k]*g)
		}
		if low(y[k], lam[k], C) {
			lo = math.Min(lo, y[k]*g)
		}
	}
	return math.Max(0, hi-lo)
}

// Decision returns sum_k lambda_k y_k K[t][k] + beta for each row t of the cross kernel matrix K.
func (s SVM) Decision(K [][]float64, y []float64) []float64 {
	f := make([]float64, len(K))
	for t, row := range K {
		f[t] = s.Beta
		for k, l := range s.Lambda {
			f[t] += l * y[k] * row[k]
		}
	}
	return f
}

// Errors counts the t with sign(f_t) different from y_t.
func Errors(f, y []float64) int {
	e := 0
	for t := range f {
		if (f[t] >= 0) != (y[t] > 0) {
			e++
		}
	}
	return e
}

// Support counts the multipliers above 0 and those equal to C.
func (s SVM) Support(C float64) (sv, atC int) {
	for _, l := range s.Lambda {
		if l > 0 {
			sv++
		}
		if l >= C {
			atC++
		}
	}
	return
}
