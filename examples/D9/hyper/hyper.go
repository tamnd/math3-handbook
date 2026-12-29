// Package hyper has the programs of D9 Chapter 6. It computes p-norms of functions on the cube {-1,1}^n, the
// noise operator in floating point, exact fourth moments, the two-point inequality on grids of values, the binomial
// coefficients of the proof of Section 6.4, the stability of subcubes and of Hamming balls, the threshold functions
// of the theorem of Friedgut, Kalai and Naor, and the constants of biased bits.
package hyper

import (
	"math"
	"math/big"
)

// A point x of {-1,1}^n is a number from 0 to 2^n - 1: bit j of the number is 1 when x_{j+1} = -1, as in the
// package walsh. A real function is the slice of its 2^n values in the order of the points.

// Coeffs returns the Fourier coefficients hat f(S) of a real function, with the set S coded as a number.
func Coeffs(v []float64) []float64 {
	c := append([]float64(nil), v...)
	for h := 1; h < len(c); h <<= 1 {
		for i := 0; i < len(c); i += h << 1 {
			for j := i; j < i+h; j++ {
				a, b := c[j], c[j+h]
				c[j], c[j+h] = a+b, a-b
			}
		}
	}
	for i := range c {
		c[i] /= float64(len(c))
	}
	return c
}

// Values returns the function with the Fourier coefficients c.
func Values(c []float64) []float64 {
	v := append([]float64(nil), c...)
	for h := 1; h < len(v); h <<= 1 {
		for i := 0; i < len(v); i += h << 1 {
			for j := i; j < i+h; j++ {
				a, b := v[j], v[j+h]
				v[j], v[j+h] = a+b, a-b
			}
		}
	}
	return v
}

func popcount(s int) int {
	k := 0
	for ; s > 0; s &= s - 1 {
		k++
	}
	return k
}

// Noise returns T_rho f: the coefficient of the set S is multiplied by rho^|S|.
func Noise(v []float64, rho float64) []float64 {
	c := Coeffs(v)
	for s := range c {
		c[s] *= math.Pow(rho, float64(popcount(s)))
	}
	return Values(c)
}

// Norm returns (E |f|^p)^(1/p) for the uniform measure on the points.
func Norm(v []float64, p float64) float64 {
	m := 0.0
	for _, y := range v {
		m += math.Pow(math.Abs(y), p)
	}
	return math.Pow(m/float64(len(v)), 1/p)
}

// Degree returns the largest |S| with hat f(S) not 0, up to the tolerance tol.
func Degree(v []float64, tol float64) int {
	d := 0
	for s, c := range Coeffs(v) {
		if math.Abs(c) > tol && popcount(s) > d {
			d = popcount(s)
		}
	}
	return d
}

// Moment returns E f^k exactly, for a function with integer values.
func Moment(v []int64, k int) *big.Rat {
	s := new(big.Int)
	for _, y := range v {
		s.Add(s, new(big.Int).Exp(big.NewInt(y), big.NewInt(int64(k)), nil))
	}
	return new(big.Rat).SetFrac(s, big.NewInt(int64(len(v))))
}

// FourthRatio returns E f^4 / (E f^2)^2, for a function with integer values that is not 0.
func FourthRatio(v []int64) *big.Rat {
	m2 := Moment(v, 2)
	return new(big.Rat).Quo(Moment(v, 4), new(big.Rat).Mul(m2, m2))
}

func sign(x, i int) int64 {
	return 1 - 2*int64(x>>i&1)
}

// SumOfProducts returns sum_{i<j} x_i x_j on n bits.
func SumOfProducts(n int) []int64 {
	v := make([]int64, 1<<n)
	for x := range v {
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				v[x] += sign(x, i) * sign(x, j)
			}
		}
	}
	return v
}

// QFourth returns the formula (15n^2 - 63n + 68)/(n(n-1)) for E Q_n^4.
func QFourth(n int64) *big.Rat {
	return big.NewRat(15*n*n-63*n+68, n*(n-1))
}

// GenBinom returns the binomial coefficient C(r, k) = r(r-1)...(r-k+1)/k! for a rational r.
func GenBinom(r *big.Rat, k int) *big.Rat {
	c := big.NewRat(1, 1)
	for j := 0; j < k; j++ {
		c.Mul(c, new(big.Rat).Sub(r, big.NewRat(int64(j), 1)))
		c.Quo(c, big.NewRat(int64(j+1), 1))
	}
	return c
}

// OneBitNorm returns ||a + b x||_p for a uniform sign x.
func OneBitNorm(a, b, p float64) float64 {
	return math.Pow((math.Pow(math.Abs(a+b), p)+math.Pow(math.Abs(a-b), p))/2, 1/p)
}

// StarRho returns sqrt((p-1)/(q-1)).
func StarRho(p, q float64) float64 {
	return math.Sqrt((p - 1) / (q - 1))
}

// TwoPointGap returns ||a + b x||_p - ||a + rho b x||_q.
func TwoPointGap(a, b, p, q, rho float64) float64 {
	return OneBitNorm(a, b, p) - OneBitNorm(a, rho*b, q)
}

// SubcubeStab returns Stab_rho[1_A] = 2^(-m) ((1+rho)/2)^m for a subcube A of codimension m.
func SubcubeStab(m int, rho float64) float64 {
	return math.Pow(0.5, float64(m)) * math.Pow((1+rho)/2, float64(m))
}

// SmallSetBound returns alpha^(2/(1+rho)).
func SmallSetBound(alpha, rho float64) float64 {
	return math.Pow(alpha, 2/(1+rho))
}

// LevelBound returns ((2e/k) ln(1/alpha))^k alpha^2, the bound of the level-k inequality.
func LevelBound(alpha float64, k int) float64 {
	return math.Pow(2*math.E/float64(k)*math.Log(1/alpha), float64(k)) * alpha * alpha
}

// SharpLevelOne returns 2 alpha^2 ln(1/alpha).
func SharpLevelOne(alpha float64) float64 {
	return 2 * alpha * alpha * math.Log(1/alpha)
}

func binomRat(n, k int) *big.Rat {
	if k < 0 || k > n {
		return new(big.Rat)
	}
	return new(big.Rat).SetFrac(new(big.Int).Binomial(int64(n), int64(k)), new(big.Int).Lsh(big.NewInt(1), uint(n)))
}

// SumAtLeast returns Pr[x_1 + ... + x_n >= t] for uniform signs.
func SumAtLeast(n, t int) *big.Rat {
	p := new(big.Rat)
	for b := 0; b <= n; b++ { // b coordinates equal 1, the sum is 2b - n
		if 2*b-n >= t {
			p.Add(p, binomRat(n, b))
		}
	}
	return p
}

// SumEquals returns Pr[x_1 + ... + x_n = s].
func SumEquals(n, s int) *big.Rat {
	if (s+n)%2 != 0 {
		return new(big.Rat)
	}
	return binomRat(n, (s+n)/2)
}

// Ball returns alpha = mu(A) and W^1[1_A] for the set A of the points with x_1 + ... + x_n >= t, with n and t odd.
// The coefficient of x_i is half the probability that the other n-1 coordinates have the sum t-1.
func Ball(n, t int) (alpha, w1 *big.Rat) {
	c := new(big.Rat).Mul(big.NewRat(1, 2), SumEquals(n-1, t-1))
	w1 = new(big.Rat).Mul(c, c)
	w1.Mul(w1, big.NewRat(int64(n), 1))
	return SumAtLeast(n, t), w1
}

// Threshold returns the data of f = sgn(t x_1 + x_2 + ... + x_{m+1}) for m even and t odd: hat f(1), hat f(j) for
// j >= 2, W^1[f], eps = 1 - W^1[f] and Pr[f != x_1] = (1 - hat f(1))/2.
func Threshold(m, t int) (f1, fj, w1, eps, dist *big.Rat) {
	f1 = new(big.Rat) // Pr[|Y| < t] for Y the sum of the m other signs
	for s := -m; s <= m; s += 2 {
		if s > -t && s < t {
			f1.Add(f1, SumEquals(m, s))
		}
	}
	fj = SumEquals(m-1, t) // x_j decides when t x_1 + (the other m - 1) = 0
	w1 = new(big.Rat).Mul(f1, f1)
	w1.Add(w1, new(big.Rat).Mul(big.NewRat(int64(m), 1), new(big.Rat).Mul(fj, fj)))
	eps = new(big.Rat).Sub(big.NewRat(1, 1), w1)
	dist = new(big.Rat).Sub(big.NewRat(1, 1), f1)
	dist.Quo(dist, big.NewRat(2, 1))
	return
}

// Dist returns the least Pr[f != s x_i] over the coordinates i and the signs s, for a Boolean table.
func Dist(v []int64) float64 {
	n := 0
	for 1<<n < len(v) {
		n++
	}
	best := 1.0
	for i := 0; i < n; i++ {
		agree := 0
		for x, y := range v {
			if y == sign(x, i) {
				agree++
			}
		}
		d := float64(agree) / float64(len(v))
		best = math.Min(best, math.Min(d, 1-d))
	}
	return best
}

// LevelOne returns W^1[f] of a table.
func LevelOne(v []int64) float64 {
	f := make([]float64, len(v))
	for i, y := range v {
		f[i] = float64(y)
	}
	w := 0.0
	for s, c := range Coeffs(f) {
		if popcount(s) == 1 {
			w += c * c
		}
	}
	return w
}

// FKNConst is 9 (1 + 3^(1/4))^2, the constant of the bound Var[l^2] <= FKNConst (1 - W^1[f]).
var FKNConst = 9 * math.Pow(1+math.Pow(3, 0.25), 2)

// FKNDistance returns the bound (1 - m)/2 of Section 6.7, with m = W - FKNConst eta/(2W), W = 1 - eta.
func FKNDistance(eta float64) float64 {
	w := 1 - eta
	return (1 - (w - FKNConst*eta/(2*w))) / 2
}

// BiasedBit returns E X^3 and E X^4 for the standardized bit X that is sqrt((1-p)/p) with probability p and
// -sqrt(p/(1-p)) with probability 1-p.
func BiasedBit(p float64) (m3, m4 float64) {
	a, b := math.Sqrt((1-p)/p), -math.Sqrt(p/(1-p))
	return p*a*a*a + (1-p)*b*b*b, p*a*a*a*a + (1-p)*b*b*b*b
}

// BestBiasedRho returns sqrt(sinh(u/q)/sinh(u/q')) with e^{-u} = lambda/(1-lambda), the best rho for (2, q) of a
// bit with least probability lambda < 1/2 (Theorem 10.18 of O'Donnell's book).
func BestBiasedRho(lambda, q float64) float64 {
	u := math.Log((1 - lambda) / lambda)
	qq := q / (q - 1)
	return math.Sqrt(math.Sinh(u/q) / math.Sinh(u/qq))
}

// ProductNorm returns ||prod_{i<=k}(1 + eps x_i)||_p = ||1 + eps x||_p^k.
func ProductNorm(eps, p float64, k int) float64 {
	return math.Pow(OneBitNorm(1, eps, p), float64(k))
}
