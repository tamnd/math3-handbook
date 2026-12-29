// Package sexagesimal holds the computations of F12, Chapter 2: numbers in base sixty, reciprocals of regular
// numbers and the method of factors, the rows of Plimpton 322 from one number, the greedy rule for unit fractions,
// and the 38 pairs of the reconstruction of Mansfield and Wildberger (2017). All arithmetic is exact.
package sexagesimal

import (
	"errors"
	"math/big"
	"sort"
	"strconv"
	"strings"
)

// Regular reports whether n >= 1 has no prime factor other than 2, 3 and 5.
func Regular(n int64) bool {
	if n < 1 {
		return false
	}
	for _, p := range []int64{2, 3, 5} {
		for n%p == 0 {
			n /= p
		}
	}
	return n == 1
}

// ReciprocalPlaces returns the least number k of sexagesimal places of 1/n, k = max(ceil(a/2), b, c) for
// n = 2^a 3^b 5^c, and false if n is not regular.
func ReciprocalPlaces(n int64) (int, bool) {
	if !Regular(n) {
		return 0, false
	}
	e := map[int64]int{}
	for _, p := range []int64{2, 3, 5} {
		for n%p == 0 {
			n /= p
			e[p]++
		}
	}
	return max((e[2]+1)/2, e[3], e[5]), true
}

// Digits returns the whole part of r >= 0 and the first k places of its fraction in base sixty, cut and not
// rounded, and reports whether the expansion ends within k places.
func Digits(r *big.Rat, k int) (*big.Int, []int, bool) {
	whole := new(big.Int).Quo(r.Num(), r.Denom())
	f := new(big.Rat).Sub(r, new(big.Rat).SetInt(whole))
	var places []int
	sixty := big.NewRat(60, 1)
	for i := 0; i < k && f.Sign() != 0; i++ {
		f.Mul(f, sixty)
		d := new(big.Int).Quo(f.Num(), f.Denom())
		places = append(places, int(d.Int64()))
		f.Sub(f, new(big.Rat).SetInt(d))
	}
	return whole, places, f.Sign() == 0
}

// Format writes r >= 0 with at most k places after the semicolon, as 1;24,51,10 or 14,30. The places are cut, not
// rounded.
func Format(r *big.Rat, k int) string {
	whole, places, _ := Digits(r, k)
	var w []string
	sixty := big.NewInt(60)
	m := new(big.Int).Set(whole)
	for {
		q, d := new(big.Int).QuoRem(m, sixty, new(big.Int))
		w = append([]string{d.String()}, w...)
		if q.Sign() == 0 {
			break
		}
		m = q
	}
	s := strings.Join(w, ",")
	if len(places) > 0 {
		p := make([]string, len(places))
		for i, d := range places {
			p[i] = strconv.Itoa(d)
		}
		s += ";" + strings.Join(p, ",")
	}
	return s
}

// Parse reads a number written as Format writes it, such as "1;24,51,10", "14,30" or "0;0,28,48".
func Parse(s string) (*big.Rat, error) {
	whole, frac, _ := strings.Cut(s, ";")
	r := new(big.Rat)
	sixty := big.NewRat(60, 1)
	for _, f := range strings.Split(whole, ",") {
		d, err := strconv.Atoi(f)
		if err != nil || d < 0 || d > 59 {
			return nil, errors.New("bad place " + f)
		}
		r.Mul(r, sixty)
		r.Add(r, big.NewRat(int64(d), 1))
	}
	if frac == "" {
		return r, nil
	}
	scale := big.NewRat(1, 1)
	for _, f := range strings.Split(frac, ",") {
		d, err := strconv.Atoi(f)
		if err != nil || d < 0 || d > 59 {
			return nil, errors.New("bad place " + f)
		}
		scale.Quo(scale, sixty)
		r.Add(r, new(big.Rat).Mul(scale, big.NewRat(int64(d), 1)))
	}
	return r, nil
}

// Standard is the standard Old Babylonian table of reciprocals: the 30 regular numbers from 2 to 1,21 = 81.
var Standard = []int64{2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25, 27, 30, 32, 36, 40, 45, 48, 50, 54, 60,
	64, 72, 75, 80, 81}

func inStandard(n int64) bool {
	for _, t := range Standard {
		if t == n {
			return true
		}
	}
	return false
}

// ByFactors finds 1/n by the method of factors. While n is not in the standard table, it splits off the largest
// table number that divides n. It returns the factors, whose product is n, and 1/n as their product of reciprocals.
func ByFactors(n int64) ([]int64, *big.Rat, error) {
	if !Regular(n) {
		return nil, nil, errors.New("not a regular number")
	}
	var fs []int64
	for n > 1 && !inStandard(n) {
		t := int64(0)
		for _, s := range Standard {
			if s < n && n%s == 0 {
				t = s
			}
		}
		fs = append(fs, t)
		n /= t
	}
	if n > 1 {
		fs = append(fs, n)
	}
	r := big.NewRat(1, 1)
	for _, f := range fs {
		r.Mul(r, big.NewRat(1, f))
	}
	return fs, r, nil
}

// Row returns, for a rational x > 1, the least whole numbers (b, l, d) in the ratio (x - 1/x)/2 : 1 : (x + 1/x)/2,
// and the value (d/l)^2 of column I of Plimpton 322.
func Row(x *big.Rat) (b, l, d *big.Int, col1 *big.Rat) {
	p, q := x.Num(), x.Denom()
	pp := new(big.Int).Mul(p, p)
	qq := new(big.Int).Mul(q, q)
	b = new(big.Int).Sub(pp, qq)
	d = new(big.Int).Add(pp, qq)
	l = new(big.Int).Mul(big.NewInt(2), new(big.Int).Mul(p, q))
	g := new(big.Int).GCD(nil, nil, b, d)
	g.GCD(nil, nil, g, l)
	b.Quo(b, g)
	d.Quo(d, g)
	l.Quo(l, g)
	col1 = new(big.Rat).SetFrac(d, l)
	col1.Mul(col1, col1)
	return b, l, d, col1
}

// Greedy writes a/b, with 0 < a < b, as a sum of unit fractions by the greedy rule: at each step it takes the
// largest unit fraction that is not more than what remains. It returns the denominators.
func Greedy(a, b *big.Int) []*big.Int {
	a, b = new(big.Int).Set(a), new(big.Int).Set(b)
	one := big.NewInt(1)
	var out []*big.Int
	for a.Sign() > 0 {
		// region greedy
		n := new(big.Int).Add(b, new(big.Int).Sub(a, one))
		n.Quo(n, a) // n = ceil(b/a), the least n with 1/n <= a/b
		out = append(out, n)
		a.Sub(new(big.Int).Mul(a, n), b) // a/b - 1/n = (an - b)/(bn)
		b.Mul(b, n)
		if a.Sign() > 0 {
			g := new(big.Int).GCD(nil, nil, a, b)
			a.Quo(a, g)
			b.Quo(b, g)
		}
		// endregion
	}
	return out
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Pairs returns the pairs (p, q) of regular numbers with no common factor, q <= maxQ and 1 < p/q <= maxX, sorted by
// falling p/q.
func Pairs(maxQ int64, maxX *big.Rat) [][2]int64 {
	var out [][2]int64
	for q := int64(1); q <= maxQ; q++ {
		if !Regular(q) {
			continue
		}
		for p := q + 1; big.NewRat(p, q).Cmp(maxX) <= 0; p++ {
			if Regular(p) && gcd(p, q) == 1 {
				out = append(out, [2]int64{p, q})
			}
		}
	}
	sort.Slice(out, func(i, j int) bool {
		return big.NewRat(out[i][0], out[i][1]).Cmp(big.NewRat(out[j][0], out[j][1])) > 0
	})
	return out
}
