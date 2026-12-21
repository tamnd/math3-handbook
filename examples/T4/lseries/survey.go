package lseries

import (
	"fmt"
	"slices"

	"github.com/tamnd/math3-handbook/examples/T4/ecfp"
)

// Class is an isogeny class found by Survey: its conductor, root number,
// analytic rank, and the first equation of the search that lies in it.
type Class struct {
	N     int64
	W     int
	Rank  int
	Curve ecfp.Curve
}

// conductor returns the conductor of an equation whose discriminant D is
// prime to 6, and false if it is not below Nmax or the equation is not
// known to be minimal. At a prime p >= 5 dividing D the exponent is 1 when
// p does not divide c4 (multiplicative reduction) and 2 when it does
// (additive reduction). Each prime of D divides the conductor, so only the
// primes below Nmax need to be tried.
func conductor(c ecfp.Curve, D, Nmax int64) (int64, bool) {
	b2 := c.A1*c.A1 + 4*c.A2
	b4 := 2*c.A4 + c.A1*c.A3
	c4 := b2*b2 - 24*b4
	if D < 0 {
		D = -D
	}
	N := int64(1)
	for p := int64(5); D > 1; p++ {
		if p >= Nmax || N*p >= Nmax {
			return 0, false
		}
		if D%p != 0 {
			continue
		}
		v := 0
		for D%p == 0 {
			D /= p
			v++
		}
		if v >= 12 {
			return 0, false
		}
		N *= p
		if mod(c4, p) == 0 {
			N *= p
		}
	}
	return N, N < Nmax
}

// region survey
// Survey searches the equations [a1, a2, a3, a4, a6] with a1, a3 in
// {0, 1}, a2 in {-1, 0, 1} and |a4|, |a6| <= B. It keeps those whose
// discriminant is prime to 6 and whose conductor is below Nmax, and groups
// them into isogeny classes by the conductor and the traces a_p for
// p < 200. For each class it confirms the conductor and finds the root
// number by the functional equation, and finds the analytic rank as the
// least r with (-1)^r = w and |L^(r)(E, 1)/r!| > 10^(-6).
func Survey(B, Nmax int64) ([]Class, error) {
	seen := map[string]bool{}
	var out []Class
	for a1 := int64(0); a1 <= 1; a1++ {
		for a2 := int64(-1); a2 <= 1; a2++ {
			for a3 := int64(0); a3 <= 1; a3++ {
				for a4 := -B; a4 <= B; a4++ {
					for a6 := -B; a6 <= B; a6++ {
						c := ecfp.Curve{A1: a1, A2: a2, A3: a3, A4: a4, A6: a6}
						D := c.Discriminant()
						if D == 0 || D%2 == 0 || D%3 == 0 {
							continue
						}
						N, ok := conductor(c, D, Nmax)
						if !ok {
							continue
						}
						key := fmt.Sprint(N, Coefficients(c, 200))
						if seen[key] {
							continue
						}
						seen[key] = true
						w, res := RootNumber(c, N)
						if res > 1e-8 {
							return nil, fmt.Errorf("lseries: %v fails the functional equation for N = %d", c, N)
						}
						r := 0
						if w < 0 {
							r = 1
						}
						for r < 4 && abs(Leading(c, N, r)) < 1e-6 {
							r += 2
						}
						out = append(out, Class{N: N, W: w, Rank: r, Curve: c})
					}
				}
			}
		}
	}
	slices.SortFunc(out, func(x, y Class) int { return int(x.N - y.N) })
	return out, nil
}

// endregion

func abs(x float64) float64 {
	if x < 0 {
		return -x
	}
	return x
}
