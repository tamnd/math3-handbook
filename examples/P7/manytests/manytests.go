// Package manytests computes the examples of P7 Chapter 9 on many tests.
//
// It applies the rules of Bonferroni, Holm, Hochberg, Benjamini and Hochberg,
// Benjamini and Yekutieli, and Storey to a list of p-values, and finds the
// adjusted p-values. It simulates the rates of these rules for normal data
// with one common factor, with a fixed seed.
package manytests

import (
	"math"
	"math/rand/v2"
	"sort"
)

// Tail returns 1 - Phi(x) for the standard normal law.
func Tail(x float64) float64 { return math.Erfc(x/math.Sqrt2) / 2 }

// Cut returns the upper point z of the standard normal law with Tail(z) = a.
func Cut(a float64) float64 {
	return Root(func(z float64) float64 { return Tail(z) - a }, -40, 40)
}

// Root returns a root of the nonincreasing function f on [lo, hi].
func Root(f func(float64) float64, lo, hi float64) float64 {
	for i := 0; i < 80; i++ {
		if mid := (lo + hi) / 2; f(mid) > 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// Order returns the places of the p-values in increasing order.
func Order(p []float64) []int {
	idx := make([]int, len(p))
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(a, b int) bool { return p[idx[a]] < p[idx[b]] })
	return idx
}

// region stepup

// StepUp rejects the k smallest p-values for the largest k such that the
// k-th smallest one is at most crit(k). The function crit is nondecreasing.
func StepUp(p []float64, crit func(k int) float64) []bool {
	idx, k := Order(p), len(p)
	for k > 0 && p[idx[k-1]] > crit(k) {
		k--
	}
	reject := make([]bool, len(p))
	for _, i := range idx[:k] {
		reject[i] = true
	}
	return reject
}

// endregion

// Bonferroni rejects each p-value that is at most alpha/m.
func Bonferroni(p []float64, alpha float64) []bool {
	return StepUp(p, func(int) float64 { return alpha / float64(len(p)) })
}

// Holm goes up from the smallest p-value and stops at the first failure.
func Holm(p []float64, alpha float64) []bool {
	reject := make([]bool, len(p))
	for j, i := range Order(p) {
		if p[i] > alpha/float64(len(p)-j) {
			break
		}
		reject[i] = true
	}
	return reject
}

// Hochberg is the step-up rule with the critical numbers of Holm.
func Hochberg(p []float64, alpha float64) []bool {
	return StepUp(p, func(k int) float64 { return alpha / float64(len(p)-k+1) })
}

// BH is the rule of Benjamini and Hochberg with the level q.
func BH(p []float64, q float64) []bool {
	return StepUp(p, func(k int) float64 { return q * float64(k) / float64(len(p)) })
}

// Harmonic returns 1 + 1/2 + ... + 1/m.
func Harmonic(m int) float64 {
	s := 0.0
	for k := m; k > 0; k-- {
		s += 1 / float64(k)
	}
	return s
}

// BY is the rule of Benjamini and Yekutieli with the level q.
func BY(p []float64, q float64) []bool { return BH(p, q/Harmonic(len(p))) }

// Share returns Storey's estimate of the share of the true hypotheses.
func Share(p []float64, lambda float64) float64 {
	count := 1.0
	for _, x := range p {
		if x > lambda {
			count++
		}
	}
	return count / (float64(len(p)) * (1 - lambda))
}

// Storey is the rule of Benjamini and Hochberg with the level q/Share.
func Storey(p []float64, q, lambda float64) []bool { return BH(p, q/Share(p, lambda)) }

// Count returns the number of results of a rule.
func Count(reject []bool) int {
	n := 0
	for _, r := range reject {
		if r {
			n++
		}
	}
	return n
}

// region adjusted

// Adjusted returns the adjusted p-values of the step-up rule that compares
// factor(k) times the k-th smallest p-value with the level.
func Adjusted(p []float64, factor func(k int) float64) []float64 {
	idx, least := Order(p), 1.0
	adj := make([]float64, len(p))
	for k := len(p); k > 0; k-- {
		i := idx[k-1]
		least = math.Min(least, factor(k)*p[i])
		adj[i] = least
	}
	return adj
}

// endregion

// AdjustedHolm returns the adjusted p-values of the rule of Holm.
func AdjustedHolm(p []float64) []float64 {
	most, adj := 0.0, make([]float64, len(p))
	for j, i := range Order(p) {
		most = math.Max(most, math.Min(1, float64(len(p)-j)*p[i]))
		adj[i] = most
	}
	return adj
}

// NoResult returns the chance that a step-up rule with the critical numbers
// c[0] <= c[1] <= ... <= 1 rejects nothing for independent uniform p-values.
func NoResult(c []float64) float64 {
	n := len(c)
	none := make([]float64, n+1) // none[j]: the same for c[j:]
	none[n] = 1
	for start := n - 1; start >= 0; start-- {
		size, sum, choose := n-start, 0.0, 1.0
		for j := 1; j <= size; j++ { // j is the largest index that succeeds
			choose *= float64(size-j+1) / float64(j)
			sum += choose * math.Pow(c[start+j-1], float64(j)) * none[start+j]
		}
		none[start] = 1 - sum
	}
	return none[0]
}

// Model has m tests on one side for normal variables with the variance 1.
// The first True variables have the mean 0 and the others the mean Effect.
// All pairs have the correlation Rho >= 0.
type Model struct {
	M, True     int
	Effect, Rho float64
}

// Draw fills p with the p-values of one study.
func (s Model) Draw(p []float64, rng *rand.Rand) {
	a, b := math.Sqrt(s.Rho), math.Sqrt(1-s.Rho)
	common := a * rng.NormFloat64()
	for i := range p {
		x := common + b*rng.NormFloat64()
		if i >= s.True {
			x += s.Effect
		}
		p[i] = Tail(x)
	}
}

// Rates are means over the simulated studies: the share of the studies with a
// false result, the mean share of false results, and the mean share of the
// effects that are found. SE is the standard error of FDR.
type Rates struct{ FWER, FDR, SE, Power float64 }

// Simulate returns the rates of each rule in runs studies.
func (s Model) Simulate(rules []func([]float64) []bool, runs int, seed uint64) []Rates {
	rng := rand.New(rand.NewPCG(seed, 9))
	p, out, square := make([]float64, s.M), make([]Rates, len(rules)), make([]float64, len(rules))
	for n := 0; n < runs; n++ {
		s.Draw(p, rng)
		for j, rule := range rules {
			reject := rule(p)
			wrong, all := Count(reject[:s.True]), Count(reject)
			if wrong > 0 {
				share := float64(wrong) / float64(all)
				out[j].FWER++
				out[j].FDR += share
				square[j] += share * share
			}
			out[j].Power += float64(all-wrong) / float64(s.M-s.True)
		}
	}
	n := float64(runs)
	for j := range out {
		out[j].FWER /= n
		out[j].FDR /= n
		out[j].Power /= n
		out[j].SE = math.Sqrt((square[j]/n - out[j].FDR*out[j].FDR) / n)
	}
	return out
}

// Group is a part of a large set of two-sided tests with one common factor Z:
// the statistic is Mean + Load Z + sqrt(1 - Load^2) times its own noise.
type Group struct {
	Share, Mean, Load float64
	True              bool
}

// chance returns P(|X| > c) in the group, given Z = z.
func (g Group) chance(c, z float64) float64 {
	m, s := g.Mean+g.Load*z, math.Sqrt(1-g.Load*g.Load)
	return Tail((c-m)/s) + Tail((c+m)/s)
}

// LimitRate returns the limit of the false discovery rate of BH with the level
// q for two-sided tests, as the number of tests grows and the shares of the
// groups stay fixed. Given Z the share of false results has a limit; the
// integral over Z uses steps of the length 1/steps.
func LimitRate(groups []Group, q float64, steps int) float64 {
	sum, h := 0.0, 1/float64(steps)
	for j := -8 * steps; j <= 8*steps; j++ {
		z := float64(j) * h
		sum += h * math.Exp(-z*z/2) / math.Sqrt(2*math.Pi) * share(groups, q, z)
	}
	return sum
}

// share finds the smallest c with P(|X| > c | Z = z) >= 2 Tail(c)/q. Below
// it no cut of BH is possible, and the results are the |X| above it.
func share(groups []Group, q, z float64) float64 {
	gap := func(c float64) float64 {
		all := 0.0
		for _, g := range groups {
			all += g.Share * g.chance(c, z)
		}
		return 2*Tail(c)/q - all
	}
	const step = 0.02
	lo := Cut(q / 2)
	for lo < 9 && gap(lo) > 0 {
		lo += step
	}
	if lo >= 9 {
		return 0
	}
	c := lo
	if lo > Cut(q/2) {
		c = Root(gap, lo-step, lo)
	}
	all, wrong := 0.0, 0.0
	for _, g := range groups {
		part := g.Share * g.chance(c, z)
		all += part
		if g.True {
			wrong += part
		}
	}
	return wrong / all
}

// SimulateFactor returns the mean share of false results of BH with the level
// q and its standard error, for groups with sizes[i] two-sided tests each.
func SimulateFactor(groups []Group, sizes []int, q float64, runs int, seed uint64) (mean, se float64) {
	rng, m := rand.New(rand.NewPCG(seed, 9)), 0
	for _, n := range sizes {
		m += n
	}
	sum, square := 0.0, 0.0
	for n := 0; n < runs; n++ {
		f := factorStudy(groups, sizes, m, q, rng.NormFloat64(), rng)
		sum += f
		square += f * f
	}
	mean = sum / float64(runs)
	return mean, math.Sqrt((square/float64(runs) - mean*mean) / float64(runs))
}

// factorStudy returns the share of false results in one study, given Z = z.
func factorStudy(groups []Group, sizes []int, m int, q, z float64, rng *rand.Rand) float64 {
	type value struct {
		x     float64
		wrong bool
	}
	low := Cut(q / 2) // a two-sided p-value above q is never rejected
	var kept []value
	for i, g := range groups {
		a, b := g.Mean+g.Load*z, math.Sqrt(1-g.Load*g.Load)
		for j := 0; j < sizes[i]; j++ {
			if x := math.Abs(a + b*rng.NormFloat64()); x >= low {
				kept = append(kept, value{x, g.True})
			}
		}
	}
	sort.Slice(kept, func(i, j int) bool { return kept[i].x > kept[j].x })
	k := len(kept)
	for k > 0 && 2*Tail(kept[k-1].x) > q*float64(k)/float64(m) {
		k--
	}
	wrong := 0
	for _, v := range kept[:k] {
		if v.wrong {
			wrong++
		}
	}
	return float64(wrong) / math.Max(1, float64(k))
}

// TwoGroups is the two-groups model with N(0, 1) for a true hypothesis, which
// has the chance Pi, and N(Effect, 1) for a false one.
type TwoGroups struct{ Pi, Effect float64 }

// TailRate returns the chance that the hypothesis is true, given that the
// statistic is at least z.
func (g TwoGroups) TailRate(z float64) float64 {
	a, b := g.Pi*Tail(z), (1-g.Pi)*Tail(z-g.Effect)
	return a / (a + b)
}

// LocalRate returns this chance given that the statistic is equal to z.
func (g TwoGroups) LocalRate(z float64) float64 {
	return g.Pi / (g.Pi + (1-g.Pi)*math.Exp(g.Effect*z-g.Effect*g.Effect/2))
}

// MaxPower returns the power of the test of the level alpha on the largest of
// m normal variables if one of them has the mean sqrt(2 r ln m).
func MaxPower(m int, r, alpha float64) float64 {
	n := float64(m)
	c := Cut(-math.Expm1(math.Log1p(-alpha) / n))
	a := math.Sqrt(2 * r * math.Log(n))
	return 1 - math.Exp((n-1)*math.Log1p(-Tail(c)))*Tail(a-c)
}

// Boundary returns the least r for which a share m^(-beta) of effects of the
// size sqrt(2 r ln m) can be found, for 1/2 < beta < 1.
func Boundary(beta float64) float64 {
	if beta <= 0.75 {
		return beta - 0.5
	}
	return math.Pow(1-math.Sqrt(1-beta), 2)
}

// CoverageAfterChoice returns the chance that the 95 percent interval around X
// covers the mean theta, given that |X| > c, for X with the law N(theta, 1).
func CoverageAfterChoice(theta, c, z float64) float64 {
	between := func(a, b float64) float64 { return math.Max(0, Tail(a-theta)-Tail(b-theta)) }
	all := Tail(c-theta) + Tail(c+theta)
	good := between(math.Max(c, theta-z), theta+z) + between(theta-z, math.Min(-c, theta+z))
	return good / all
}

// Criticism returns the higher criticism of the p-values: the largest value of
// (N(t) - m t)/sqrt(m t (1 - t)) over the p-values t up to 1/2, where N(t) is
// the number of p-values up to t.
func Criticism(p []float64) float64 {
	m, best := float64(len(p)), math.Inf(-1)
	for j, i := range Order(p) {
		if t := p[i]; t > 0 && t <= 0.5 {
			best = math.Max(best, (float64(j+1)-m*t)/math.Sqrt(m*t*(1-t)))
		}
	}
	return best
}
