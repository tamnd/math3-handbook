package classify

import "sort"

// ROC returns the points (false positive rate, true positive rate) of the ROC curve of the scores s for the labels
// y in {0, 1} by alg:clf-roc: the threshold moves down through the distinct scores, and a group of tied scores
// moves the curve by one straight segment. The curve starts at (0, 0) and ends at (1, 1).
func ROC(s []float64, y []int) (fpr, tpr []float64) {
	idx := make([]int, len(s))
	pos, neg := 0, 0
	for i := range s {
		idx[i] = i
		if y[i] == 1 {
			pos++
		} else {
			neg++
		}
	}
	sort.SliceStable(idx, func(a, b int) bool { return s[idx[a]] > s[idx[b]] })
	fpr, tpr = []float64{0}, []float64{0}
	tp, fp := 0, 0
	for a := 0; a < len(idx); {
		b := a
		for b < len(idx) && s[idx[b]] == s[idx[a]] {
			if y[idx[b]] == 1 {
				tp++
			} else {
				fp++
			}
			b++
		}
		fpr = append(fpr, float64(fp)/float64(neg))
		tpr = append(tpr, float64(tp)/float64(pos))
		a = b
	}
	return fpr, tpr
}

// Trapezoid returns the area under the polygon through the points (x_i, y_i), by the trapezoid rule.
func Trapezoid(x, y []float64) float64 {
	a := 0.0
	for i := 1; i < len(x); i++ {
		a += (x[i] - x[i-1]) * (y[i] + y[i-1]) / 2
	}
	return a
}

// AUCPairs returns the fraction of the pairs (malignant i, benign j) with s_i > s_j, a tie counting one half.
func AUCPairs(s []float64, y []int) float64 {
	c, m := 0.0, 0
	for i := range s {
		if y[i] != 1 {
			continue
		}
		for j := range s {
			if y[j] == 1 {
				continue
			}
			m++
			switch {
			case s[i] > s[j]:
				c++
			case s[i] == s[j]:
				c += 0.5
			}
		}
	}
	return c / float64(m)
}
