package pell

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T1/contfrac"
)

func isSquare(d int64) bool {
	r, _ := contfrac.Sqrt(d)
	return r*r == d
}

func norm(x, y *big.Int, d int64) *big.Int {
	n := new(big.Int).Mul(x, x)
	return n.Sub(n, new(big.Int).Mul(big.NewInt(d), new(big.Int).Mul(y, y)))
}

func TestSmall(t *testing.T) {
	want := map[int64][2]int64{2: {3, 2}, 3: {2, 1}, 5: {9, 4}, 6: {5, 2}, 7: {8, 3}, 13: {649, 180}, 29: {9801, 1820}}
	for d, w := range want {
		x, y := Fundamental(d)
		if x.Int64() != w[0] || y.Int64() != w[1] {
			t.Errorf("d=%d: got (%v, %v), want %v", d, x, y, w)
		}
	}
}

func TestBig(t *testing.T) {
	cases := []struct {
		d    int64
		x, y string
	}{
		{61, "1766319049", "226153980"},
		{109, "158070671986249", "15140424455100"},
	}
	for _, c := range cases {
		x, y := Fundamental(c.d)
		if x.String() != c.x || y.String() != c.y {
			t.Errorf("d=%d: got (%v, %v)", c.d, x, y)
		}
	}
}

// TestAgree checks for d <= 2000 that both methods give a solution of
// x^2 - d y^2 = 1, that they agree, that the chakravala triples satisfy
// a^2 - d b^2 = k, and that each pair (a, b) of the chakravala is a
// convergent of the square root of d.
func TestAgree(t *testing.T) {
	one := big.NewInt(1)
	for d := int64(2); d <= 2000; d++ {
		if isSquare(d) {
			continue
		}
		x, y := Fundamental(d)
		if norm(x, y, d).Cmp(one) != 0 {
			t.Fatalf("d=%d: (%v, %v) is not a solution", d, x, y)
		}
		steps := Chakravala(d)
		last := steps[len(steps)-1]
		if last.A.Cmp(x) != 0 || last.B.Cmp(y) != 0 {
			t.Fatalf("d=%d: chakravala gives (%v, %v), continued fraction (%v, %v)", d, last.A, last.B, x, y)
		}
		a0, period := contfrac.Sqrt(d)
		a := []int64{a0}
		for len(a) < 2*len(period)+2 {
			a = append(a, period...)
		}
		p, q := contfrac.Convergents(contfrac.Ints(a))
		conv := map[string]bool{}
		for i := range p {
			conv[p[i].String()+"/"+q[i].String()] = true
		}
		for _, s := range steps {
			if norm(s.A, s.B, d).Cmp(big.NewInt(s.K)) != 0 {
				t.Fatalf("d=%d: bad triple %v %v %d", d, s.A, s.B, s.K)
			}
			if !conv[s.A.String()+"/"+s.B.String()] {
				t.Fatalf("d=%d: %v/%v is not a convergent", d, s.A, s.B)
			}
		}
	}
}

// TestNegative checks for d <= 2000 that x^2 - d y^2 = -1 is solvable,
// by a search over the convergents of two periods, exactly when the period
// is odd, and that then the solution squared is the fundamental solution.
func TestNegative(t *testing.T) {
	minus := big.NewInt(-1)
	for d := int64(2); d <= 2000; d++ {
		if isSquare(d) {
			continue
		}
		a0, period := contfrac.Sqrt(d)
		a := append([]int64{a0}, period...)
		a = append(a, period...)
		p, q := contfrac.Convergents(contfrac.Ints(a))
		found := -1
		for i := range p {
			if norm(p[i], q[i], d).Cmp(minus) == 0 {
				found = i
				break
			}
		}
		if (found >= 0) != NegativeSolvable(d) {
			t.Fatalf("d=%d: found %d, period %d", d, found, len(period))
		}
		if found >= 0 {
			u, v := p[found], q[found]
			x := new(big.Int).Add(new(big.Int).Mul(u, u), new(big.Int).Mul(big.NewInt(d), new(big.Int).Mul(v, v)))
			y := new(big.Int).Mul(big.NewInt(2), new(big.Int).Mul(u, v))
			fx, fy := Fundamental(d)
			if x.Cmp(fx) != 0 || y.Cmp(fy) != 0 {
				t.Fatalf("d=%d: square of the -1 solution is not fundamental", d)
			}
		}
	}
}
