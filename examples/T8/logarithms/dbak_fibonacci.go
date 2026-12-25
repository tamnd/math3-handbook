package logarithms

import "math/big"

// Golden returns the golden ratio.
func Golden() Iv { return Int(1).Add(Int(5).Sqrt()).Mul(Frac(1, 2)) }

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// RepdigitResult has the numbers of the example on Fibonacci numbers.
type RepdigitResult struct {
	Constant Iv         // the constant of Matveev's theorem
	First    *big.Int   // the first bound for n
	Q        *big.Int   // the denominator of the convergent
	Eps      [10]Iv     // eps for the digits 1, ..., 9
	Second   int64      // the bound for n after the reduction
	Found    []*big.Int // the numbers with at least two equal digits
}

// Repdigits finds the Fibonacci numbers with at least two digits, all equal.
func Repdigits() RepdigitResult {
	var r RepdigitResult
	phi, l10 := Golden(), Int(10).Log()
	lp := phi.Log()
	// d h(9/(c sqrt 5)) = log max(u, w) for 81/(5c^2) = u/w in lowest terms.
	big3 := int64(1)
	for c := int64(1); c <= 9; c++ {
		g := gcd(81, 5*c*c)
		big3 = max(big3, 81/g, 5*c*c/g)
	}
	r.Constant = Matveev(2, lp, l10.Add(l10), Int(big3).Log())
	// n log(phi) < log(2.3) + C (1 + log n), so n < 10^15.
	r.First = new(big.Int).Exp(big.NewInt(10), big.NewInt(15), nil)
	if !FirstBound(lp, Frac(23, 10).Log(), r.Constant, r.First) {
		panic("logarithms: the first bound is false")
	}
	tau := lp.Div(l10)
	r.Q = Denominator(tau, new(big.Int).Mul(big.NewInt(6), r.First))
	for c := int64(1); c <= 9; c++ {
		nu := Int(9).Div(Int(c).Mul(Int(5).Sqrt())).Log().Div(l10)
		n0, eps, ok := Reduce(tau, nu, r.First, r.Q, Int(2), lp)
		if !ok {
			panic("logarithms: take the next convergent")
		}
		r.Eps[c], r.Second = eps, max(r.Second, n0)
	}
	r.Found = EqualDigits(r.Second)
	return r
}

// EqualDigits lists the numbers F_n, n <= n0, with at least two digits, all equal.
func EqualDigits(n0 int64) []*big.Int {
	return fibWith(n0, func(s string) bool {
		for i := range s {
			if s[i] != s[0] {
				return false
			}
		}
		return true
	})
}

// Alternating lists the numbers F_n, n <= n0, with digits ababab..., a != b.
func Alternating(n0 int64) []*big.Int {
	return fibWith(n0, func(s string) bool {
		for i := 2; i < len(s); i++ {
			if s[i] != s[i-2] {
				return false
			}
		}
		return s[0] != s[1]
	})
}

func fibWith(n0 int64, good func(string) bool) []*big.Int {
	var out []*big.Int
	a, b := big.NewInt(0), big.NewInt(1)
	for n := int64(0); n <= n0; n++ {
		if s := a.String(); len(s) >= 2 && good(s) {
			out = append(out, new(big.Int).Set(a))
		}
		a, b = b, new(big.Int).Add(a, b)
	}
	return out
}

// AlternatingResult has the numbers of the exercise on alternating digits.
type AlternatingResult struct {
	Constant Iv
	First    *big.Int
	Second   int64
	Found    []*big.Int
}

// TwoDigits finds the Fibonacci numbers with the digits ababab..., a != b.
func TwoDigits() AlternatingResult {
	var r AlternatingResult
	lp, l10 := Golden().Log(), Int(10).Log()
	// d h(99/(w sqrt 5)) <= log(5 * 98^2) for w = 10a + b.
	r.Constant = Matveev(2, lp, l10.Add(l10), Int(5*98*98).Log())
	r.First = new(big.Int).Mul(big.NewInt(2), new(big.Int).Exp(big.NewInt(10), big.NewInt(15), nil))
	if !FirstBound(lp, Int(12).Log(), r.Constant, r.First) {
		panic("logarithms: the first bound is false")
	}
	tau := lp.Div(l10)
	q6 := Denominator(tau, new(big.Int).Mul(big.NewInt(6), r.First))
	top, logs := Int(99).Div(Int(5).Sqrt()).Log(), map[int64]Iv{}
	for w := int64(10); w <= 98; w++ {
		if w/10 == w%10 {
			continue
		}
		nu := top.Sub(logInt(w, logs)).Div(l10)
		q := q6
		n0, _, ok := Reduce(tau, nu, r.First, q, Int(6), lp)
		for !ok {
			q = Denominator(tau, q)
			n0, _, ok = Reduce(tau, nu, r.First, q, Int(6), lp)
		}
		r.Second = max(r.Second, n0)
	}
	r.Found = Alternating(r.Second)
	return r
}

// logInt returns log w as a sum of logarithms of primes, which it keeps in logs.
func logInt(w int64, logs map[int64]Iv) Iv {
	sum := Int(0)
	for p := int64(2); w > 1; p++ {
		for w%p == 0 {
			if _, ok := logs[p]; !ok {
				logs[p] = Int(p).Log()
			}
			sum, w = sum.Add(logs[p]), w/p
		}
	}
	return sum
}
