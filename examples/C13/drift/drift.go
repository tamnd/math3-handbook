// Package drift holds the computations of C13, Chapter 8: drift constants checked by quadrature, the constants
// of Harris's theorem, total variation estimates from parallel chains, solutions of the Poisson equation on a
// grid, and batch means.
package drift

import (
	"math"
	"math/rand/v2"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C13/chains"
)

// Seeded returns the generator PCG with the seed (a, b).
func Seeded(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

// Simpson integrates g over [a, b] with m (even) panels.
func Simpson(g func(float64) float64, a, b float64, m int) float64 {
	if m%2 == 1 {
		m++
	}
	h := (b - a) / float64(m)
	s := g(a) + g(b)
	for i := 1; i < m; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * g(a+float64(i)*h)
	}
	return s * h / 3
}

// NormPDF is the standard normal density.
func NormPDF(z float64) float64 { return math.Exp(-z*z/2) / math.Sqrt(2*math.Pi) }

// AR1Drift returns the drift constants gamma = rho^2 and K = 2(1 - rho^2) of the AR(1) chain
// X' = rho X + sqrt(1 - rho^2) Z for V(x) = 1 + x^2.
func AR1Drift(rho float64) (gamma, K float64) { return rho * rho, 2 * (1 - rho*rho) }

// AR1PV computes PV(x) = E V(rho x + s Z) by quadrature, for a function V.
func AR1PV(v func(float64) float64, rho, x float64) float64 {
	s := math.Sqrt(1 - rho*rho)
	return Simpson(func(z float64) float64 { return v(rho*x+s*z) * NormPDF(z) }, -12, 12, 4000)
}

// Harris holds the data and the constants of Harris's theorem.
type Harris struct {
	Gamma, K, R, Eps, Eps0 float64 // the drift, the level, the minorization constant and the chosen eps0
	Beta, Gamma0, Alpha    float64 // beta = eps0/K, gamma0 = gamma + 2K/R, alphabar
	C                      float64 // 2 + beta K/(1 - gamma), the bound on 2 + beta pi(V)
}

// HarrisConstants returns beta = eps0/K, gamma0 = gamma + 2K/R and
// alphabar = max(1 - eps + eps0, (2 + beta gamma0 R)/(2 + beta R)).
func HarrisConstants(gamma, K, R, eps, eps0 float64) Harris {
	b := eps0 / K
	g0 := gamma + 2*K/R
	a := math.Max(1-eps+eps0, (2+b*g0*R)/(2+b*R))
	return Harris{gamma, K, R, eps, eps0, b, g0, a, 2 + b*K/(1-gamma)}
}

// HarrisBest chooses eps0 in (0, eps) where the two terms of alphabar are equal; this eps0 gives the least
// alphabar, since the first term increases and the second decreases in eps0.
func HarrisBest(gamma, K, R, eps float64) Harris {
	lo, hi := 0.0, eps
	for i := 0; i < 200; i++ {
		m := (lo + hi) / 2
		h := HarrisConstants(gamma, K, R, eps, m)
		if 1-eps+m < (2+h.Beta*h.Gamma0*R)/(2+h.Beta*R) {
			lo = m
		} else {
			hi = m
		}
	}
	return HarrisConstants(gamma, K, R, eps, (lo+hi)/2)
}

// AR1Harris returns the constants of Harris's theorem for AR(1) with V = 1 + x^2 at the level R > 4: the level set
// is [-c, c] with c = sqrt(R - 1), and eps = 2 Phi(-|rho| c/s) by prop:gssc-ar1-small.
func AR1Harris(rho, R float64) Harris {
	g, K := AR1Drift(rho)
	eps := chains.AR1{Rho: rho}.MinorEps(math.Sqrt(R - 1))
	return HarrisBest(g, K, R, eps)
}

// AR1HarrisOpt scans R = 4 (1 + 0.001 i), i = 1, ..., 20000, and returns the least alphabar.
func AR1HarrisOpt(rho float64) Harris {
	var best Harris
	for i := 1; i <= 20000; i++ {
		h := AR1Harris(rho, 4*(1+0.001*float64(i)))
		if i == 1 || h.Alpha < best.Alpha {
			best = h
		}
	}
	return best
}

// RWMRate is r(s) of the proof of thm:drmc-rwm-geometric for the uniform step density on [-b, b]:
// r(s) = 1 + (1/2b) int_0^b (e^{-sz} - 1 + e^{(s-a)z} - e^{-az}) dz, computed by quadrature.
func RWMRate(s, a, b float64) float64 {
	in := Simpson(func(z float64) float64 {
		return math.Exp(-s*z) - 1 + math.Exp((s-a)*z) - math.Exp(-a*z)
	}, 0, b, 2000)
	return 1 + in/(2*b)
}

// RWMDriftRatio computes PV(x)/V(x) for random walk Metropolis with the uniform step on [-b, b], the log density
// logpi and V(x) = e^{s|x|}, by quadrature.
func RWMDriftRatio(logpi func(float64) float64, s, b, x float64) float64 {
	lx := logpi(x)
	in := Simpson(func(z float64) float64 {
		y := x + z
		a := math.Min(1, math.Exp(logpi(y)-lx))
		return (math.Exp(s*(math.Abs(y)-math.Abs(x))) - 1) * a / (2 * b)
	}, -b, b, 4000)
	return 1 + in
}

// RWMDriftLimit is the limit of PV/V at infinity for the normal target and the uniform step on [-b, b]:
// 1/2 + (1 - e^{-sb})/(2sb).
func RWMDriftLimit(s, b float64) float64 { return 0.5 + (1-math.Exp(-s*b))/(2*s*b) }

// GaussLog and CauchyLog are the log densities of N(0, 1) and of the Cauchy law, up to constants.
func GaussLog(x float64) float64  { return -x * x / 2 }
func CauchyLog(x float64) float64 { return -math.Log1p(x * x) }

// GaussCDF and CauchyCDF are their distribution functions.
func GaussCDF(x float64) float64  { return chains.NormCDF(x) }
func CauchyCDF(x float64) float64 { return 0.5 + math.Atan(x)/math.Pi }

// RWMUniformStep makes one step of random walk Metropolis with the uniform step on [-b, b].
func RWMUniformStep(logpi func(float64) float64, x, b float64, r *rand.Rand) float64 {
	y := x + b*(2*r.Float64()-1)
	if math.Log(r.Float64()) < logpi(y)-logpi(x) {
		return y
	}
	return x
}

// BinnedTV runs nc chains of random walk Metropolis from x0 with the uniform step on [-b, b] for nmax steps and
// returns, for n = 0, ..., nmax, the distance (1/2) sum_j |p_j - 1/nb| between the fractions p_j of the chains in the
// nb bins of equal mass under pi and the masses 1/nb. The bins are found by the distribution function cdf of pi.
func BinnedTV(logpi, cdf func(float64) float64, x0, b float64, nc, nmax, nb int, r *rand.Rand) []float64 {
	x := make([]float64, nc)
	for i := range x {
		x[i] = x0
	}
	out := make([]float64, nmax+1)
	cnt := make([]int, nb)
	for n := 0; n <= nmax; n++ {
		if n > 0 {
			for i := range x {
				x[i] = RWMUniformStep(logpi, x[i], b, r)
			}
		}
		for j := range cnt {
			cnt[j] = 0
		}
		for _, v := range x {
			j := int(cdf(v) * float64(nb))
			if j >= nb {
				j = nb - 1
			}
			if j < 0 {
				j = 0
			}
			cnt[j]++
		}
		s := 0.0
		for _, c := range cnt {
			s += math.Abs(float64(c)/float64(nc) - 1/float64(nb))
		}
		out[n] = s / 2
	}
	return out
}

// BinnedTVFloor returns the mean of the binned distance over reps samples of nc independent draws from pi, where a
// draw from pi is a uniform variable on the scale of the bins. It is the level below which the estimate of BinnedTV
// cannot go.
func BinnedTVFloor(nc, nb, reps int, r *rand.Rand) float64 {
	cnt := make([]int, nb)
	tot := 0.0
	for k := 0; k < reps; k++ {
		for j := range cnt {
			cnt[j] = 0
		}
		for i := 0; i < nc; i++ {
			cnt[int(r.Float64()*float64(nb))]++
		}
		s := 0.0
		for _, c := range cnt {
			s += math.Abs(float64(c)/float64(nc) - 1/float64(nb))
		}
		tot += s / 2
	}
	return tot / float64(reps)
}

// Walk is the reflected walk on {0, 1, 2, ...} with P(x, x+1) = p, P(x, x-1) = 1 - p for x >= 1, and P(0, 0) = 1 - p,
// P(0, 1) = p, with p < 1/2.
type Walk struct{ P float64 }

// Drift returns z = sqrt(q/p), lambda = 2 sqrt(pq) and b = q + pz - lambda, so that V(x) = z^x satisfies
// PV <= lambda V + b 1_{0}.
func (w Walk) Drift() (z, lambda, b float64) {
	p, q := w.P, 1-w.P
	z = math.Sqrt(q / p)
	lambda = 2 * math.Sqrt(p*q)
	return z, lambda, q + p*z - lambda
}

// Laws returns the laws P^n(x0, .) for n = 0, ..., nmax on the states 0, ..., nmax + x0 + 1 (no mass goes further).
func (w Walk) Laws(x0, nmax int) [][]float64 {
	p, q := w.P, 1-w.P
	L := nmax + x0 + 2
	cur := make([]float64, L)
	cur[x0] = 1
	out := [][]float64{append([]float64(nil), cur...)}
	for n := 1; n <= nmax; n++ {
		nx := make([]float64, L)
		for x, m := range cur {
			if m == 0 {
				continue
			}
			if x == 0 {
				nx[0] += q * m
			} else {
				nx[x-1] += q * m
			}
			if x+1 < L {
				nx[x+1] += p * m
			}
		}
		cur = nx
		out = append(out, append([]float64(nil), cur...))
	}
	return out
}

// Pi returns the invariant law pi(x) = (1 - p/q)(p/q)^x at x.
func (w Walk) Pi(x int) float64 {
	r := w.P / (1 - w.P)
	return (1 - r) * math.Pow(r, float64(x))
}

// WalkProof holds the constants of the proof of prop:drmc-countable-geometric for the walk, with F = {0} and
// y0 = 0, N = 0.
type WalkProof struct {
	Z, Lambda, B float64 // the drift
	R            float64 // the level 2b/(1 - lambda) + 1
	Top          int     // the largest state in {V <= R}
	K            int     // the least k with R lambda^k <= 1/2
	M            int     // m = N + k
	Theta        float64 // min of P^n(0, 0) over 0 <= n <= m
	H            Harris  // the constants of Harris's theorem for P^m with eps = theta/2
	Rate         float64 // alphabar^(1/m)
}

// Proof computes the constants of WalkProof.
func (w Walk) Proof() WalkProof {
	z, l, b := w.Drift()
	R := 2*b/(1-l) + 1
	top := int(math.Floor(math.Log(R) / math.Log(z)))
	k := int(math.Ceil(math.Log(2*R) / -math.Log(l)))
	m := k
	laws := w.Laws(0, m)
	th := 1.0
	for n := 0; n <= m; n++ {
		th = math.Min(th, laws[n][0])
	}
	gm := math.Pow(l, float64(m))
	Km := b * (1 - gm) / (1 - l)
	h := HarrisBest(gm, Km, R, th/2)
	return WalkProof{z, l, b, R, top, k, m, th, h, math.Pow(h.Alpha, 1/float64(m))}
}

// TVFromZero returns d_TV(P^n(0, .), pi) for n = 0, ..., nmax.
func (w Walk) TVFromZero(nmax int) []float64 {
	laws := w.Laws(0, nmax)
	out := make([]float64, nmax+1)
	for n, law := range laws {
		s, tail := 0.0, 1.0
		for x, m := range law {
			s += math.Abs(m - w.Pi(x))
			tail -= w.Pi(x)
		}
		out[n] = (s + tail) / 2
	}
	return out
}

// Grid is random walk Metropolis with the uniform step on [-b, b], restricted to the grid x_i = -L + i h: the
// move from x_i to x_j (0 < |x_j - x_i| <= b) has the probability h/(2b) min(1, pi(x_j)/pi(x_i)) and the rest of the
// mass stays at x_i. This chain is reversible with respect to the weights pi(x_i) normalized.
type Grid struct {
	X, Pi []float64
	W     int         // the number of grid steps in b
	Move  [][]float64 // Move[i][d] is the probability to move from i to i + d - W
}

// NewGrid builds the grid chain for the log density logpi.
func NewGrid(logpi func(float64) float64, L, h, b float64) *Grid {
	n := int(math.Round(2*L/h)) + 1
	g := &Grid{X: make([]float64, n), Pi: make([]float64, n), W: int(math.Round(b / h))}
	tot := 0.0
	for i := range g.X {
		g.X[i] = -L + float64(i)*h
		g.Pi[i] = math.Exp(logpi(g.X[i]))
		tot += g.Pi[i]
	}
	for i := range g.Pi {
		g.Pi[i] /= tot
	}
	g.Move = make([][]float64, n)
	for i := range g.X {
		row := make([]float64, 2*g.W+1)
		stay := 1.0
		for d := -g.W; d <= g.W; d++ {
			j := i + d
			if d == 0 {
				continue
			}
			p := h / (2 * b)
			if j < 0 || j >= n {
				continue // a proposal off the grid is rejected
			}
			p *= math.Min(1, g.Pi[j]/g.Pi[i])
			row[d+g.W] = p
			stay -= p
		}
		row[g.W] = stay
		g.Move[i] = row
	}
	return g
}

// Apply returns P f on the grid.
func (g *Grid) Apply(f []float64) []float64 {
	out := make([]float64, len(f))
	for i, row := range g.Move {
		s := 0.0
		for d, p := range row {
			j := i + d - g.W
			if p != 0 {
				s += p * f[j]
			}
		}
		out[i] = s
	}
	return out
}

// Mean returns pi(f) on the grid.
func (g *Grid) Mean(f []float64) float64 {
	s := 0.0
	for i, v := range f {
		s += g.Pi[i] * v
	}
	return s
}

// Poisson returns the solution u = sum_n P^n (f - pi(f)) on the grid, summed until the terms are below tol in the
// maximum norm, with the number of terms used, and the asymptotic variance pi(u^2 - (Pu)^2).
func (g *Grid) Poisson(f []float64, tol float64, maxIt int) (u []float64, it int, sigma2 float64) {
	m := g.Mean(f)
	t := make([]float64, len(f))
	for i, v := range f {
		t[i] = v - m
	}
	u = make([]float64, len(f))
	for it = 0; it < maxIt; it++ {
		mx := 0.0
		for i, v := range t {
			u[i] += v
			mx = math.Max(mx, math.Abs(v))
		}
		if mx < tol {
			break
		}
		t = g.Apply(t)
	}
	pu := g.Apply(u)
	for i := range u {
		sigma2 += g.Pi[i] * (u[i]*u[i] - pu[i]*pu[i])
	}
	return u, it, sigma2
}

// BatchVar returns the batch means estimate b/(a - 1) sum_j (Ybar_j - Ybar)^2 of the asymptotic variance, with a =
// floor(n/b) batches of size b (the last n - ab values are not used).
func BatchVar(x []float64, b int) float64 {
	a := len(x) / b
	ms := make([]float64, a)
	mean := 0.0
	for j := 0; j < a; j++ {
		s := 0.0
		for _, v := range x[j*b : (j+1)*b] {
			s += v
		}
		ms[j] = s / float64(b)
		mean += ms[j]
	}
	mean /= float64(a)
	q := 0.0
	for _, m := range ms {
		q += (m - mean) * (m - mean)
	}
	return float64(b) * q / float64(a-1)
}

// AR1BlockVar returns V_m = m Var(mean of m consecutive values) for the stationary AR(1) chain with the
// coefficient rho and the stationary variance 1, that is 1 + 2 sum_{k<m} (1 - k/m) rho^k
// = (1 + rho)/(1 - rho) - 2 rho (1 - rho^m)/(m (1 - rho)^2).
func AR1BlockVar(rho float64, m int) float64 {
	fm := float64(m)
	return (1+rho)/(1-rho) - 2*rho*(1-math.Pow(rho, fm))/(fm*(1-rho)*(1-rho))
}

// AR1BatchVarMean returns the exact mean of BatchVar(x, b) for n values of the stationary AR(1) chain:
// with a = floor(n/b) it is b/(a - 1) (a V_b/b - V_ab/b) = V_b - (V_ab - V_b)/(a - 1).
func AR1BatchVarMean(rho float64, n, b int) float64 {
	a := n / b
	vb := AR1BlockVar(rho, b)
	return vb - (AR1BlockVar(rho, a*b)-vb)/float64(a-1)
}

// AR1Path returns n steps of AR(1) from a draw of pi = N(0, 1).
func AR1Path(rho float64, n int, r *rand.Rand) []float64 {
	a := chains.AR1{Rho: rho}
	x := r.NormFloat64()
	out := make([]float64, n)
	for k := range out {
		x = a.Step(x, r)
		out[k] = x
	}
	return out
}

// GibbsXPath returns the first coordinates after n sweeps of the systematic scan Gibbs sampler for the standard
// bivariate normal law with the correlation rho, from a draw of pi.
func GibbsXPath(rho float64, n int, r *rand.Rand) []float64 {
	s := math.Sqrt(1 - rho*rho)
	y := r.NormFloat64()
	out := make([]float64, n)
	for k := range out {
		x := rho*y + s*r.NormFloat64()
		y = rho*x + s*r.NormFloat64()
		out[k] = x
	}
	return out
}

// RWMPath returns n steps of random walk Metropolis with the uniform step on [-b, b] from x0.
func RWMPath(logpi func(float64) float64, x0, b float64, n int, r *rand.Rand) []float64 {
	out := make([]float64, n)
	x := x0
	for k := range out {
		x = RWMUniformStep(logpi, x, b, r)
		out[k] = x
	}
	return out
}

// MeanSE returns the mean of v and its standard error.
func MeanSE(v []float64) (mean, se float64) {
	for _, x := range v {
		mean += x
	}
	mean /= float64(len(v))
	q := 0.0
	for _, x := range v {
		q += (x - mean) * (x - mean)
	}
	return mean, math.Sqrt(q / float64(len(v)-1) / float64(len(v)))
}

// Quantile returns the p-quantile of v (sorted copy, nearest rank).
func Quantile(v []float64, p float64) float64 {
	w := append([]float64(nil), v...)
	sort.Float64s(w)
	i := int(math.Ceil(p*float64(len(w)))) - 1
	if i < 0 {
		i = 0
	}
	return w[i]
}

// TwoState returns, for the chain on {0, 1} with P(0, 1) = p and P(1, 0) = q and f = 1_{1}, the Poisson solution
// g = (f - pi(f))/(p + q) at 0 and 1 and the asymptotic variance pq(2 - p - q)/(p + q)^3.
func TwoState(p, q float64) (g0, g1, sigma2 float64) {
	m := p / (p + q)
	return -m / (p + q), (1 - m) / (p + q), p * q * (2 - p - q) / math.Pow(p+q, 3)
}
