package sources

import (
	"fmt"
	"math/big"
	"strconv"
	"strings"
)

// A row of Plimpton 322 as the scribe wrote it, after the edition of Robson (2001), Table 1, with the seven errors of
// her Table 2 put back. Column I holds the places after the leading 1 of (d/l)^2, column II the short side b and
// column III the diagonal d, all in sexagesimal places separated by spaces. X is the generating number x = p/q of
// Robson's Table 4, with a semicolon after the units place.
type Row struct {
	N          int
	I, II, III string
	X          string
}

// Tablet is Plimpton 322 as written.
var Tablet = []Row{
	{1, "59 00 15", "1 59", "2 49", "2;24"},
	{2, "56 56 58 14 56 15", "56 07", "3 12 01", "2;22 13 20"},
	{3, "55 07 41 15 33 45", "1 16 41", "1 50 49", "2;20 37 30"},
	{4, "53 10 29 32 52 16", "3 31 49", "5 09 01", "2;18 53 20"},
	{5, "48 54 01 40", "1 05", "1 37", "2;15"},
	{6, "47 06 41 40", "5 19", "8 01", "2;13 20"},
	{7, "43 11 56 28 26 40", "38 11", "59 01", "2;09 36"},
	{8, "41 33 59 03 45", "13 19", "20 49", "2;08"},
	{9, "38 33 36 36", "9 01", "12 49", "2;05"},
	{10, "35 10 02 28 27 24 26 40", "1 22 41", "2 16 01", "2;01 30"},
	{11, "33 45", "45", "1 15", "2"},
	{12, "29 21 54 02 15", "27 59", "48 49", "1;55 12"},
	{13, "27 03 45", "7 12 01", "4 49", "1;52 30"},
	{14, "25 48 51 35 06 40", "29 31", "53 49", "1;51 06 40"},
	{15, "23 13 46 40", "56", "53", "1;48"},
}

// ParseSexagesimal reads places such as "2;22 13 20" or "1 20 25" as an exact rational number.
func ParseSexagesimal(s string) *big.Rat {
	whole, frac, _ := strings.Cut(s, ";")
	r := new(big.Rat)
	sixty := big.NewRat(60, 1)
	for _, f := range strings.Fields(whole) {
		r.Mul(r, sixty)
		r.Add(r, big.NewRat(int64(atoi(f)), 1))
	}
	scale := big.NewRat(1, 1)
	for _, f := range strings.Fields(frac) {
		scale.Quo(scale, sixty)
		r.Add(r, new(big.Rat).Mul(scale, big.NewRat(int64(atoi(f)), 1)))
	}
	return r
}

func atoi(s string) int {
	n, err := strconv.Atoi(s)
	if err != nil {
		panic("bad sexagesimal place " + s)
	}
	return n
}

// FractionPlaces returns the sexagesimal places of the fractional part of r, which must end after at most limit
// places.
func FractionPlaces(r *big.Rat, limit int) []int {
	f := new(big.Rat).Sub(r, new(big.Rat).SetInt(new(big.Int).Quo(r.Num(), r.Denom())))
	var out []int
	for i := 0; f.Sign() != 0; i++ {
		if i == limit {
			panic("the fraction does not end")
		}
		f.Mul(f, big.NewRat(60, 1))
		d := new(big.Int).Quo(f.Num(), f.Denom())
		out = append(out, int(d.Int64()))
		f.Sub(f, new(big.Rat).SetInt(d))
	}
	return out
}

// Places writes a list of places as the edition does, with two digits for each place after the first.
func Places(p []int) string {
	var b strings.Builder
	for i, d := range p {
		if i > 0 {
			fmt.Fprintf(&b, " %02d", d)
		} else {
			fmt.Fprintf(&b, "%d", d)
		}
	}
	return b.String()
}

// Triple returns the primitive triple (b, d, l) of x = p/q, with b = p^2 - q^2, d = p^2 + q^2, l = 2pq divided by
// their greatest common divisor.
func Triple(x *big.Rat) (b, d, l *big.Int) {
	p, q := x.Num(), x.Denom()
	pp := new(big.Int).Mul(p, p)
	qq := new(big.Int).Mul(q, q)
	b = new(big.Int).Sub(pp, qq)
	d = new(big.Int).Add(pp, qq)
	l = new(big.Int).Mul(big.NewInt(2), new(big.Int).Mul(p, q))
	g := new(big.Int).GCD(nil, nil, b, d)
	g.GCD(nil, nil, g, l)
	return b.Quo(b, g), d.Quo(d, g), l.Quo(l, g)
}

// regularInt reports whether n > 0 has no prime factor other than 2, 3 and 5.
func regularInt(n *big.Int) bool {
	m := new(big.Int).Set(n)
	for _, p := range []int64{2, 3, 5} {
		bp := big.NewInt(p)
		r := new(big.Int)
		for {
			q, rem := new(big.Int).QuoRem(m, bp, r)
			if rem.Sign() != 0 {
				break
			}
			m = q
		}
	}
	return m.Cmp(big.NewInt(1)) == 0
}

// Regular reports whether the positive rational r has a finite sexagesimal expansion and so does its reciprocal.
func Regular(r *big.Rat) bool {
	return regularInt(r.Num()) && regularInt(r.Denom())
}

// A Disagreement is a place where the tablet differs from the recomputed value.
type Disagreement struct {
	Row      int
	Column   string
	Tablet   string
	Computed string
}

// Recompute recomputes every row of the tablet from its generating number and returns the disagreements. In column I
// it compares the places of (d/l)^2 after the leading 1. In columns II and III it compares the tablet values with
// the primitive triple of x: a row is right when both columns are the same regular multiple of the triple.
func Recompute(tab []Row) []Disagreement {
	var out []Disagreement
	for _, r := range tab {
		// region recompute
		x := ParseSexagesimal(r.X)
		b, d, l := Triple(x)
		s := new(big.Rat).SetFrac(d, l)
		s.Mul(s, s)
		col1 := Places(FractionPlaces(s, 20))
		if col1 != r.I {
			out = append(out, Disagreement{r.N, "I", r.I, col1})
		}
		kb := new(big.Rat).Quo(ParseSexagesimal(r.II), new(big.Rat).SetInt(b))
		kd := new(big.Rat).Quo(ParseSexagesimal(r.III), new(big.Rat).SetInt(d))
		if kb.Cmp(kd) != 0 {
			switch {
			case Regular(kb) && !Regular(kd):
				out = append(out, Disagreement{r.N, "III", r.III, sexInt(kb, d)})
			case Regular(kd) && !Regular(kb):
				out = append(out, Disagreement{r.N, "II", r.II, sexInt(kd, b)})
			default:
				out = append(out, Disagreement{r.N, "II or III",
					r.II + ", " + r.III, sexInt(kd, b) + ", " + sexInt(kb, d)})
			}
		}
		// endregion
	}
	return out
}

// sexInt writes k*n in sexagesimal places, or the decimal fraction if k*n is not a whole number.
func sexInt(k *big.Rat, n *big.Int) string {
	v := new(big.Rat).Mul(k, new(big.Rat).SetInt(n))
	if !v.IsInt() {
		return v.RatString()
	}
	m := new(big.Int).Set(v.Num())
	if m.Sign() == 0 {
		return "0"
	}
	var p []int
	sixty := big.NewInt(60)
	r := new(big.Int)
	for m.Sign() > 0 {
		m.QuoRem(m, sixty, r)
		p = append([]int{int(r.Int64())}, p...)
	}
	return Places(p)
}
