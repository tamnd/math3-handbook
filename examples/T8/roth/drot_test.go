package roth

import (
	"fmt"
	"math"
	"math/big"
	"slices"
	"testing"
)

func ints(a []*big.Int) []int64 {
	var s []int64
	for _, x := range a {
		s = append(s, x.Int64())
	}
	return s
}

func trunc4(x float64) string { return fmt.Sprintf("%.4f", math.Floor(x*1e4)/1e4) }

// The partial quotients of the cube root of 2 in Sections 8.1 and 8.9.
func TestCubeRoot(t *testing.T) {
	a := PartialQuotients([]int64{-2, 0, 0, 1}, 100)
	got := ints(a)
	want := []int64{1, 3, 1, 5, 1, 1, 4, 1, 1, 8, 1, 14, 1, 10, 2, 1, 4, 12, 2, 3, 2, 1, 3, 4, 1, 1, 2, 14, 3, 12, 1, 15, 3, 1, 4, 534, 1, 1, 5, 1, 1, 121, 1, 2, 2}
	if !slices.Equal(got[:len(want)], want) {
		t.Fatalf("partial quotients %v", got[:len(want)])
	}
	if slices.Max(got) != 534 || slices.Index(got, 534) != 35 {
		t.Errorf("largest quotient %d at %d", slices.Max(got), slices.Index(got, 534))
	}
	ones := 0
	for _, x := range got {
		if x == 1 {
			ones++
		}
	}
	if ones != 39 {
		t.Errorf("%d ones", ones)
	}
	if s := fmt.Sprintf("%.1f", 100*math.Log2(4.0/3)); s != "41.5" {
		t.Errorf("Gauss-Kuzmin share %s", s)
	}
}

// The exponents of the convergents in Section 8.1 and in the check of 8.9.
func TestExponents(t *testing.T) {
	p, q := Convergents(PartialQuotients([]int64{-2, 0, 0, 1}, 120))
	P, Q := p[119], q[119]
	var got []string
	for n := 1; n <= 5; n++ {
		got = append(got, trunc4(Exponent(p[n], q[n], P, Q)))
	}
	if want := []string{"2.3772", "3.3276", "2.2199", "2.2211", "2.4147"}; !slices.Equal(got, want) {
		t.Errorf("exponents %v", got)
	}
	if q[12].Int64() != 76504 || trunc4(Exponent(p[12], q[12], P, Q)) != "2.2155" {
		t.Errorf("q_12 = %v", q[12])
	}
	if q[34].String() != "57348453460122131" || trunc4(Exponent(p[34], q[34], P, Q)) != "2.1627" {
		t.Errorf("q_34 = %v", q[34])
	}
	if e := Exponent(p[3], q[3], P, Q); fmt.Sprintf("%.2f", e) != "2.22" {
		t.Errorf("29/23: %v %v", p[3], e)
	}
	if s := fmt.Sprintf("%.6f", math.Cbrt(2)); s != "1.259921" {
		t.Error(s)
	}
}

// The counts of Section 8.3 and of the box in Section 8.2.
func TestCount(t *testing.T) {
	for _, c := range []struct {
		m          int
		eps        *big.Rat
		count, all string
		share, bnd string
	}{
		{2, big.NewRat(1, 10), "45", "121", "0.3719", "0.9608"},
		{4, big.NewRat(1, 10), "4341", "14641", "0.2965", "0.9231"},
		{8, big.NewRat(1, 10), "43792749", "214358881", "0.2043", "0.8521"},
		{2, big.NewRat(1, 5), "28", "121", "", ""},
		{4, big.NewRat(1, 5), "1800", "14641", "", ""},
		{8, big.NewRat(1, 5), "8891640", "214358881", "", ""},
	} {
		d := slices.Repeat([]int{10}, c.m)
		th := new(big.Rat).Mul(big.NewRat(int64(c.m), 1), new(big.Rat).Sub(big.NewRat(1, 2), c.eps))
		n := Count(d, th, false)
		all := new(big.Int).Exp(big.NewInt(11), big.NewInt(int64(c.m)), nil)
		if n.String() != c.count || all.String() != c.all {
			t.Errorf("m = %d: %v of %v", c.m, n, all)
		}
		e, _ := c.eps.Float64()
		share, _ := new(big.Rat).SetFrac(n, all).Float64()
		if c.share != "" && (fmt.Sprintf("%.4f", share) != c.share || fmt.Sprintf("%.4f", math.Exp(-2*e*e*float64(c.m))) != c.bnd) {
			t.Errorf("m = %d: share %v", c.m, share)
		}
	}
	d40 := slices.Repeat([]int{10}, 40)
	n := Count(d40, big.NewRat(16, 1), false)
	share, _ := new(big.Rat).SetFrac(n, new(big.Int).Exp(big.NewInt(11), big.NewInt(40), nil)).Float64()
	if fmt.Sprintf("%.3f %.3f", share, math.Exp(-0.8)) != "0.024 0.449" {
		t.Errorf("m = 40: %v", share)
	}
	// Example of Section 8.3 and its check: d = (4, 4), eps = 1/8.
	if n := Count([]int{4, 4}, big.NewRat(3, 4), false); n.Int64() != 10 || fmt.Sprintf("%.1f", 25*math.Exp(-1.0/16)) != "23.5" {
		t.Errorf("d = (4, 4): %v", n)
	}
	// The box of Section 8.2.
	box := []int{6, 4, 3}
	lt1 := Count(box, big.NewRat(1, 1), true)
	lt32 := Count(box, big.NewRat(3, 2), true)
	le32 := Count(box, big.NewRat(3, 2), false)
	if lt1.Int64() != 27 || lt32.Int64() != 66 || le32.Int64()-lt32.Int64() != 8 {
		t.Errorf("box: %v %v %v", lt1, lt32, le32)
	}
	// Hoeffding against Chebyshev in Figure 8.4: 10/m is smaller for 13 <= m <= 127.
	for m := 1; m <= 200; m++ {
		cheb := 10/float64(m) < math.Exp(-float64(m)/50)
		if cheb != (m >= 13 && m <= 127) {
			t.Errorf("crossing at m = %d", m)
		}
	}
}

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

// The indices of Sections 8.2 and 8.6.
func TestIndex(t *testing.T) {
	x1 := Linear(2, 0, rat(-1, 1), rat(1, 1))
	y1 := Linear(2, 1, rat(-1, 1), rat(1, 1))
	p := x1.Mul(x1).Mul(y1)
	one := []*big.Rat{rat(1, 1), rat(1, 1)}
	for _, c := range []struct {
		d    []int
		want string
	}{{[]int{2, 1}, "2/1"}, {[]int{1, 1}, "3/1"}, {[]int{3, 3}, "1/1"}} {
		if got := p.Index(one, c.d).String(); got != c.want {
			t.Errorf("(x-1)^2(y-1), d = %v: %s", c.d, got)
		}
	}
	// (x_1 - x_2)^5 has the index 1 at (3/7, 3/7) with d = (5, 5).
	diff := NewPoly([]int{1, 1})
	diff.C[diff.pos([]int{1, 0})].SetInt64(1)
	diff.C[diff.pos([]int{0, 1})].SetInt64(-1)
	q := diff
	for i := 1; i < 5; i++ {
		q = q.Mul(diff)
	}
	r := []*big.Rat{rat(3, 7), rat(3, 7)}
	if got := q.Index(r, []int{5, 5}).String(); got != "1/1" {
		t.Errorf("(x1 - x2)^5: %s", got)
	}
	// (x-1)(y-2)^3 with d = (1, 4) has the index 1 + 3/4 at (1, 2).
	x := Linear(2, 0, rat(-1, 1), rat(1, 1))
	y := Linear(2, 1, rat(-2, 1), rat(1, 1))
	s := x.Mul(y).Mul(y).Mul(y)
	if got := s.Index([]*big.Rat{rat(1, 1), rat(2, 1)}, []int{1, 4}).String(); got != "7/4" {
		t.Errorf("(x-1)(y-2)^3: %s", got)
	}
}

// The polynomial for the square root of 2 in Section 8.4: the 6 rational
// equations for the 9 coefficients have rank 6, and no nonzero solution has
// all coefficients in {-1, 0, 1}.
func TestRootTwo(t *testing.T) {
	// (sqrt 2)^e = a + b sqrt 2; the rows are the rational and the irrational
	// parts of P, d/dx P and d/dy P at (sqrt 2, sqrt 2).
	pow := func(e int) (int64, int64) {
		if e%2 == 0 {
			return 1 << (e / 2), 0
		}
		return 0, 1 << (e / 2)
	}
	var rows [6][9]int64
	for i := 0; i <= 2; i++ {
		for j := 0; j <= 2; j++ {
			k := i + 3*j
			a, b := pow(i + j)
			rows[0][k], rows[1][k] = a, b
			if i > 0 {
				a, b = pow(i - 1 + j)
				rows[2][k], rows[3][k] = int64(i)*a, int64(i)*b
			}
			if j > 0 {
				a, b = pow(i + j - 1)
				rows[4][k], rows[5][k] = int64(j)*a, int64(j)*b
			}
		}
	}
	if rk := rank(rows); rk != 6 {
		t.Errorf("rank %d", rk)
	}
	c := make([]int64, 9)
	found := 0
	var try func(k int)
	try = func(k int) {
		if k == 9 {
			if slices.ContainsFunc(c, func(v int64) bool { return v != 0 }) {
				ok := true
				for _, row := range rows {
					s := int64(0)
					for i := range c {
						s += row[i] * c[i]
					}
					ok = ok && s == 0
				}
				if ok {
					found++
				}
			}
			return
		}
		for v := int64(-1); v <= 1; v++ {
			c[k] = v
			try(k + 1)
		}
	}
	try(0)
	if found != 0 {
		t.Errorf("%d solutions of height 1", found)
	}
	// (x - y)^2 = x^2 - 2xy + y^2 is a solution.
	sol := []int64{0, 0, 1, 0, -2, 0, 1, 0, 0}
	for _, row := range rows {
		s := int64(0)
		for i := range sol {
			s += row[i] * sol[i]
		}
		if s != 0 {
			t.Errorf("(x - y)^2 is not a solution")
		}
	}
}

func rank(rows [6][9]int64) int {
	m := make([][]*big.Rat, len(rows))
	for i, row := range rows {
		for _, v := range row {
			m[i] = append(m[i], big.NewRat(v, 1))
		}
	}
	rk := 0
	for col := 0; col < 9 && rk < len(m); col++ {
		piv := -1
		for i := rk; i < len(m); i++ {
			if m[i][col].Sign() != 0 {
				piv = i
				break
			}
		}
		if piv < 0 {
			continue
		}
		m[rk], m[piv] = m[piv], m[rk]
		for i := rk + 1; i < len(m); i++ {
			f := new(big.Rat).Quo(m[i][col], m[rk][col])
			for j := col; j < 9; j++ {
				m[i][j].Sub(m[i][j], new(big.Rat).Mul(f, m[rk][j]))
			}
		}
		rk++
	}
	return rk
}

// The distances of the powers of 3/2 in Section 8.8.
func TestPowers(t *testing.T) {
	minN, minD := 0, 1.0
	var below []int
	for n := 1; n <= 200; n++ {
		x := new(big.Rat).SetFrac(new(big.Int).Exp(big.NewInt(3), big.NewInt(int64(n)), nil),
			new(big.Int).Exp(big.NewInt(2), big.NewInt(int64(n)), nil))
		fl := new(big.Int).Quo(x.Num(), x.Denom())
		frac := new(big.Rat).Sub(x, new(big.Rat).SetInt(fl))
		up := new(big.Rat).Sub(rat(1, 1), frac)
		dist := frac
		if up.Cmp(frac) < 0 {
			dist = up
		}
		q34 := new(big.Rat).SetFrac(new(big.Int).Exp(big.NewInt(3), big.NewInt(int64(n)), nil),
			new(big.Int).Exp(big.NewInt(4), big.NewInt(int64(n)), nil))
		if dist.Cmp(q34) < 0 {
			below = append(below, n)
		}
		half := new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Exp(big.NewInt(2), big.NewInt(int64(n)), nil))
		if dist.Cmp(half) < 0 {
			t.Errorf("n = %d below 2^-n", n)
		}
		// Waring: the fractional part is at most 1 - (3/4)^n for 2 <= n <= 200.
		if n >= 2 && up.Cmp(q34) < 0 {
			t.Errorf("Waring condition fails at %d", n)
		}
		if f, _ := dist.Float64(); f < minD {
			minN, minD = n, f
		}
	}
	if minN != 163 || fmt.Sprintf("%.4f", minD) != "0.0045" {
		t.Errorf("smallest distance %v at %d", minD, minN)
	}
	if !slices.Equal(below, []int{1, 2, 3, 4, 7}) {
		t.Errorf("below (3/4)^n: %v", below)
	}
	if math.Exp(-0.1*163) >= minD {
		t.Errorf("the check of Section 8.8")
	}
}

// The number with exponent 2.1 of Section 8.9.
func TestExponentTenth(t *testing.T) {
	a := []*big.Int{big.NewInt(0), big.NewInt(2)}
	for len(a) < 34 {
		_, q := Convergents(a)
		qn := q[len(q)-1]
		r := new(big.Int).Sqrt(new(big.Int).Sqrt(qn)) // start above the 10th root
		for new(big.Int).Exp(r, big.NewInt(10), nil).Cmp(qn) > 0 {
			r.Sub(r, big.NewInt(1))
		}
		a = append(a, r)
		small := qn.Cmp(big.NewInt(1024)) < 0 // qn is q_n for n = len(a)-2
		if (len(a) == 16 && !small) || (len(a) == 17 && small) {
			t.Errorf("q_%d = %v", len(a)-2, qn)
		}
	}
	want := []int64{0, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 4, 4, 5, 6, 7, 9, 11, 15, 19, 26, 37}
	if got := ints(a); !slices.Equal(got, want) {
		t.Errorf("quotients %v", got)
	}
}

// The numbers of Sections 8.4 and 8.7.
func TestChoices(t *testing.T) {
	least := func(x float64) int { return int(math.Floor(x)) + 1 }
	if least(math.Log(4)/0.01) != 139 || least(144*math.Log(4)) != 200 || least(144*math.Log(6)) != 259 {
		t.Errorf("m")
	}
	m, eta := 259.0, 1.0/12
	lower := m * (0.5 - eta)
	loss := m * (1 + eta) * (1 + eta) / 3
	if fmt.Sprintf("%.2f %.2f %.3f", lower, loss, lower-loss) != "107.92 101.32 6.595" {
		t.Errorf("%v %v %v", lower, loss, lower-loss)
	}
}
