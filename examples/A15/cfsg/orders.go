package cfsg

import (
	"fmt"
	"math/big"
	"slices"
	"strings"
)

// Simple is a finite simple group that is not abelian.
type Simple struct {
	Name  string
	Order *big.Int
}

// Family is a type of thm:liet-table with a rank. The formula of its order is
// q^Exponent times the product of the numbers q^d - sign, divided by a number
// c that depends on q, for example c = gcd(M+1, q-1) in type A.
type Family struct {
	Kind string
	M    int
}

// formula returns the exponent, the pairs (d, sign), and all values that c
// can have.
func (f Family) formula() (exponent int, factors [][2]int, values []int) {
	m := f.M
	minus := func(ds ...int) {
		for _, d := range ds {
			factors = append(factors, [2]int{d, 1})
		}
	}
	even := func(k int) {
		for i := 1; i <= k; i++ {
			minus(2 * i)
		}
	}
	divisors := func(n int) (ds []int) {
		for d := 1; d <= n; d++ {
			if n%d == 0 {
				ds = append(ds, d)
			}
		}
		return ds
	}
	switch f.Kind {
	case "A":
		for i := 2; i <= m+1; i++ {
			minus(i)
		}
		return m * (m + 1) / 2, factors, divisors(m + 1)
	case "2A":
		for i := 2; i <= m+1; i++ {
			factors = append(factors, [2]int{i, 1 - 2*(i%2)})
		}
		return m * (m + 1) / 2, factors, divisors(m + 1)
	case "B", "C":
		even(m)
		return m * m, factors, divisors(2)
	case "D":
		minus(m)
		even(m - 1)
		return m * (m - 1), factors, divisors(4)
	case "2D":
		factors = append(factors, [2]int{m, -1})
		even(m - 1)
		return m * (m - 1), factors, divisors(4)
	case "3D4":
		minus(6, 2) // Universal has one more factor
		return 12, factors, divisors(1)
	case "G2":
		minus(6, 2)
		return 6, factors, divisors(1)
	case "F4":
		minus(12, 8, 6, 2)
		return 24, factors, divisors(1)
	case "E6":
		minus(12, 9, 8, 6, 5, 2)
		return 36, factors, divisors(3)
	case "2E6":
		minus(12, 8, 6, 2)
		factors = append(factors, [2]int{9, -1}, [2]int{5, -1})
		return 36, factors, divisors(3)
	case "E7":
		minus(2, 6, 8, 10, 12, 14, 18)
		return 63, factors, divisors(2)
	case "E8":
		minus(2, 8, 12, 14, 18, 20, 24, 30)
		return 120, factors, divisors(1)
	case "2B2":
		return 2, [][2]int{{2, -1}, {1, 1}}, divisors(1)
	case "2G2":
		return 3, [][2]int{{3, -1}, {1, 1}}, divisors(1)
	case "2F4":
		return 12, [][2]int{{6, -1}, {4, 1}, {3, -1}, {1, 1}}, divisors(1)
	}
	panic("unknown type " + f.Kind)
}

// Universal returns the product before the division by c.
func (f Family) Universal(q *big.Int) *big.Int {
	exponent, factors, _ := f.formula()
	power := func(d int) *big.Int { return new(big.Int).Exp(q, big.NewInt(int64(d)), nil) }
	n := power(exponent)
	for _, x := range factors {
		n.Mul(n, new(big.Int).Sub(power(x[0]), big.NewInt(int64(x[1]))))
	}
	if f.Kind == "3D4" {
		x := power(8)
		n.Mul(n, x.Add(x, power(4)).Add(x, big.NewInt(1)))
	}
	return n
}

// Center returns the number c for the field with q elements.
func (f Family) Center(q *big.Int) int {
	gcd := func(a int, d, sign int) int {
		x := new(big.Int).Exp(q, big.NewInt(int64(d)), nil)
		x.Sub(x, big.NewInt(int64(sign)))
		return int(new(big.Int).GCD(nil, nil, big.NewInt(int64(a)), x).Int64())
	}
	switch f.Kind {
	case "A":
		return gcd(f.M+1, 1, 1)
	case "2A":
		return gcd(f.M+1, 1, -1)
	case "B", "C", "E7":
		return gcd(2, 1, 1)
	case "D":
		return gcd(4, f.M, 1)
	case "2D":
		return gcd(4, f.M, -1)
	case "E6":
		return gcd(3, 1, 1)
	case "2E6":
		return gcd(3, 1, -1)
	}
	return 1
}

// allowed reports whether the type gives a simple group for this q that has
// no earlier name in our list. So each group occurs once.
func (f Family) allowed(q, p *big.Int, e int) bool {
	is := func(n int64) bool { return q.Cmp(big.NewInt(n)) == 0 }
	odd := func(prime int64) bool { return p.Cmp(big.NewInt(prime)) == 0 && e%2 == 1 && e > 1 }
	switch f.Kind {
	case "A":
		switch f.M {
		case 1: // q = 2, 3: not simple; q = 4, 5, 9: A_5, A_5, A_6
			return !is(2) && !is(3) && !is(4) && !is(5) && !is(9)
		case 2, 3: // PSL_3(2) is PSL_2(7), and PSL_4(2) is A_8
			return !is(2)
		}
	case "2A": // PSU_3(2) is solvable, and PSU_4(2) is PSp_4(3)
		return !(f.M == 2 || f.M == 3) || !is(2)
	case "B": // for even q the group is the one of type C
		return p.Bit(0) == 1
	case "C": // Sp_4(2) is S_6
		return f.M > 2 || !is(2)
	case "G2": // the commutator subgroup of G_2(2) is PSU_3(3)
		return !is(2)
	case "2B2", "2F4":
		return odd(2)
	case "2G2": // the commutator subgroup for q = 3 is PSL_2(8)
		return odd(3)
	}
	return true
}

// Name returns the name of the group for the field with q elements.
func (f Family) Name(q *big.Int) string {
	switch f.Kind {
	case "A":
		return fmt.Sprintf("PSL_%d(%v)", f.M+1, q)
	case "2A":
		return fmt.Sprintf("PSU_%d(%v)", f.M+1, q)
	case "B":
		return fmt.Sprintf("PΩ_%d(%v)", 2*f.M+1, q)
	case "C":
		return fmt.Sprintf("PSp_%d(%v)", 2*f.M, q)
	case "D":
		return fmt.Sprintf("PΩ+_%d(%v)", 2*f.M, q)
	case "2D":
		return fmt.Sprintf("PΩ-_%d(%v)", 2*f.M, q)
	case "2B2":
		return fmt.Sprintf("Sz(%v)", q)
	}
	k := strings.IndexAny(f.Kind, "DEFG")
	return fmt.Sprintf("%s%c_%s(%v)", f.Kind[:k], f.Kind[k], f.Kind[k+1:], q)
}

// families returns the types whose smallest universal order is at most limit
// times the largest c.
func families(limit *big.Int) (fs []Family) {
	two := big.NewInt(2)
	add := func(f Family) bool {
		_, _, values := f.formula()
		bound := new(big.Int).Mul(limit, big.NewInt(int64(slices.Max(values))))
		if f.Universal(two).Cmp(bound) > 0 {
			return false
		}
		fs = append(fs, f)
		return true
	}
	for _, x := range []Family{{"A", 1}, {"2A", 2}, {"B", 3}, {"C", 2}, {"D", 4}, {"2D", 4}} {
		for add(x) {
			x.M++
		}
	}
	for _, kind := range []string{"3D4", "G2", "F4", "E6", "2E6", "E7", "E8", "2B2", "2G2", "2F4"} {
		add(Family{kind, 0})
	}
	return fs
}

// Tits is the order of the Tits group.
var Tits = big.NewInt(17971200)

// Below returns all nonabelian finite simple groups of order at most limit,
// by thm:cfsg-classification, in the order of their orders.
func Below(limit int64) (list []Simple) {
	bound := big.NewInt(limit)
	add := func(name string, order *big.Int) {
		if order.Cmp(bound) <= 0 {
			list = append(list, Simple{name, order})
		}
	}
	for n, order := int64(5), big.NewInt(60); order.Cmp(bound) <= 0; {
		add(fmt.Sprintf("A_%d", n), order)
		n++
		order = new(big.Int).Mul(order, big.NewInt(n))
	}
	for _, f := range families(bound) {
		_, _, values := f.formula()
		most := new(big.Int).Mul(bound, big.NewInt(int64(slices.Max(values))))
		for k := int64(2); ; k++ {
			q := big.NewInt(k)
			n := f.Universal(q)
			if n.Cmp(most) > 0 {
				break
			}
			if p, e := PrimePower(q); e > 0 && f.allowed(q, p, e) {
				add(f.Name(q), n.Div(n, big.NewInt(int64(f.Center(q)))))
			}
		}
	}
	add("2F_4(2)'", Tits)
	for _, s := range Sporadic() {
		add(s.Name, s.Order)
	}
	slices.SortStableFunc(list, func(a, b Simple) int { return a.Order.Cmp(b.Order) })
	return list
}
