package kernel

import "math"

// SVM is the solution of the dual of the soft-margin support vector machine: the multipliers, the offset and the
// number of steps of SMO.
type SVM struct {
	Lambda []float64
	Beta   float64
	Steps  int
}

// up and low say whether lambda_i may move by +y_i t and by -y_i t for a small t > 0 and stay in [0, C].
func up(y, lam float64, C float64) bool  { return (y > 0 && lam < C) || (y < 0 && lam > 0) }
func low(y, lam float64, C float64) bool { return (y > 0 && lam > 0) || (y < 0 && lam < C) }

// SMO maximizes sum_i lambda_i - 1/2 sum_il lambda_i lambda_l y_i y_l K_il over 0 <= lambda_i <= C with
// sum_i lambda_i y_i = 0. G_i is the partial derivative of the objective in lambda_i. Each step moves the pair r, s
// with the largest violation of the KKT conditions, and the loop stops when the violation is at most tol or after
// maxSteps steps.
func SMO(K [][]float64, y []float64, C, tol float64, maxSteps int) SVM {
	n := len(y)
	lam := make([]float64, n)
	G := make([]float64, n)
	for i := range G {
		G[i] = 1
	}
	steps := 0
	for ; steps < maxSteps; steps++ {
		r, s := -1, -1
		for i := 0; i < n; i++ {
			if up(y[i], lam[i], C) && (r < 0 || y[i]*G[i] > y[r]*G[r]) {
				r = i
			}
			if low(y[i], lam[i], C) && (s < 0 || y[i]*G[i] < y[s]*G[s]) {
				s = i
			}
		}
		gap := y[r]*G[r] - y[s]*G[s]
		if gap <= tol {
			break
		}
		t := math.Inf(1)
		if a := K[r][r] + K[s][s] - 2*K[r][s]; a > 0 {
			t = gap / a
		}
		if y[r] > 0 {
			t = math.Min(t, C-lam[r])
		} else {
			t = math.Min(t, lam[r])
		}
		if y[s] > 0 {
			t = math.Min(t, lam[s])
		} else {
			t = math.Min(t, C-lam[s])
		}
		// region krn-svm-smo
		lam[r] += y[r] * t
		lam[s] -= y[s] * t
		for i := 0; i < n; i++ {
			G[i] -= t * y[i] * (K[i][r] - K[i][s])
		}
		// endregion
	}
	return SVM{Lambda: lam, Beta: offset(y, G, lam, C), Steps: steps}
}

// offset returns the mean of y_i G_i over the free multipliers, 0 < lambda_i < C, or the midpoint of the bounds
// on beta when no multiplier is free.
func offset(y, G, lam []float64, C float64) float64 {
	s, m := 0.0, 0
	for i := range y {
		if lam[i] > 0 && lam[i] < C {
			s += y[i] * G[i]
			m++
		}
	}
	if m > 0 {
		return s / float64(m)
	}
	hi, lo := math.Inf(-1), math.Inf(1)
	for i := range y {
		if up(y[i], lam[i], C) {
			hi = math.Max(hi, y[i]*G[i])
		}
		if low(y[i], lam[i], C) {
			lo = math.Min(lo, y[i]*G[i])
		}
	}
	return (hi + lo) / 2
}

// KKTGap returns the largest violation of the KKT conditions by lambda, computed afresh from K: the largest
// y_i G_i over the multipliers that may move up minus the least over those that may move down, or 0.
func KKTGap(K [][]float64, y, lam []float64, C float64) float64 {
	hi, lo := math.Inf(-1), math.Inf(1)
	for i := range y {
		g := 1.0
		for l := range y {
			g -= y[i] * lam[l] * y[l] * K[i][l]
		}
		if up(y[i], lam[i], C) {
			hi = math.Max(hi, y[i]*g)
		}
		if low(y[i], lam[i], C) {
			lo = math.Min(lo, y[i]*g)
		}
	}
	return math.Max(0, hi-lo)
}

// Decision returns sum_i lambda_i y_i K[t][i] + beta for each row t of the cross kernel matrix K.
func (s SVM) Decision(K [][]float64, y []float64) []float64 {
	f := make([]float64, len(K))
	for t, row := range K {
		f[t] = s.Beta
		for i, l := range s.Lambda {
			f[t] += l * y[i] * row[i]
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
