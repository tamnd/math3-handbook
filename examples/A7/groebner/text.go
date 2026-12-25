package groebner

import (
	"fmt"
	"math/big"
	"slices"
	"strconv"
	"strings"
)

// Parse reads a polynomial such as "x^2*y - 3/2*z + 1" in the given variables
// and sorts its terms by the order. Every sign has spaces around it, except
// for one in front of the first term.
func (o Order) Parse(text string, vars ...string) (Poly, error) {
	var f Poly
	sign := int64(1)
	for _, word := range strings.Fields(text) {
		if word == "+" || word == "-" {
			sign = 1
			if word == "-" {
				sign = -1
			}
			continue
		}
		if rest, ok := strings.CutPrefix(word, "-"); ok {
			word, sign = rest, -sign
		}
		t := Term{big.NewRat(sign, 1), make([]int, len(vars))}
		for _, factor := range strings.Split(word, "*") {
			name, power, found := strings.Cut(factor, "^")
			if i := slices.Index(vars, name); i >= 0 {
				e := 1
				if found {
					var err error
					if e, err = strconv.Atoi(power); err != nil || e < 0 {
						return nil, fmt.Errorf("bad exponent in %q", factor)
					}
				}
				t.E[i] += e
				continue
			}
			c, ok := new(big.Rat).SetString(factor)
			if !ok {
				return nil, fmt.Errorf("bad factor %q", factor)
			}
			t.C.Mul(t.C, c)
		}
		if t.C.Sign() != 0 {
			f = o.add(f, Poly{t})
		}
	}
	return f, nil
}

// Format writes f with the given names of the variables.
func Format(f Poly, vars ...string) string {
	if len(f) == 0 {
		return "0"
	}
	var b strings.Builder
	for i, t := range f {
		switch {
		case i > 0 && t.C.Sign() < 0:
			b.WriteString(" - ")
		case i > 0:
			b.WriteString(" + ")
		case t.C.Sign() < 0:
			b.WriteString("-")
		}
		var factors []string
		c := new(big.Rat).Abs(t.C)
		if c.Cmp(big.NewRat(1, 1)) != 0 || degree(t.E) == 0 {
			factors = append(factors, c.RatString())
		}
		for j, e := range t.E {
			switch {
			case e == 1:
				factors = append(factors, vars[j])
			case e > 1:
				factors = append(factors, fmt.Sprintf("%s^%d", vars[j], e))
			}
		}
		b.WriteString(strings.Join(factors, "*"))
	}
	return b.String()
}
