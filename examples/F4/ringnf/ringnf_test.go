package ringnf

import (
	"math/big"
	"testing"
)

func nf(t *testing.T, s string) string {
	t.Helper()
	p, err := Parse(s)
	if err != nil {
		t.Fatalf("parse %q: %v", s, err)
	}
	return p.String()
}

func TestNormalForms(t *testing.T) {
	cases := []struct{ in, want string }{
		{"(a+b)^2", "a^2 + 2*a*b + b^2"},
		{"(a+b)*(a-b)", "a^2 - b^2"},
		{"(a-b)*(a+b) + b*b", "a^2"},
		{"(a+b)^3", "a^3 + 3*a^2*b + 3*a*b^2 + b^3"},
		{"(a+b)*(b+c)", "a*b + a*c + b^2 + b*c"},
		{"(x+1)^2 - (x-1)^2", "4*x"},
		{"2*x - x - x", "0"},
	}
	for _, c := range cases {
		if got := nf(t, c.in); got != c.want {
			t.Errorf("%s: got %s, want %s", c.in, got, c.want)
		}
	}
}

func TestEqual(t *testing.T) {
	same := [][2]string{
		{"(a+b)^2", "a^2 + 2*a*b + b^2"},
		{"(a+b+c)^4", "(c+b+a)^4"},
		{"(a+b)^2 - (a-b)^2", "4*a*b"},
		{"(x*y+1)*(x*y-1)", "y*x*x*y - 1"},
	}
	for _, s := range same {
		if nf(t, s[0]) != nf(t, s[1]) {
			t.Errorf("%s and %s should have the same form", s[0], s[1])
		}
	}
	differ := [][2]string{
		{"(a+b)^2", "a^2 + b^2"},
		{"a*b", "a+b"},
		{"(a-b)^2", "(b-a)^2 + 1"},
	}
	for _, s := range differ {
		if nf(t, s[0]) == nf(t, s[1]) {
			t.Errorf("%s and %s should differ", s[0], s[1])
		}
	}
}

func TestSize(t *testing.T) {
	// (a+b+c)^n has (n+1)(n+2)/2 monomials.
	for n := 0; n <= 12; n++ {
		p, _ := Parse("(a+b+c)^" + itoa(n))
		if len(p) != (n+1)*(n+2)/2 {
			t.Errorf("n=%d: %d monomials", n, len(p))
		}
	}
	p, _ := Parse("(a+b+c)^6")
	t.Logf("(a+b+c)^6 has %d monomials; coefficient of a^2*b^2*c^2 is %s", len(p), p["a*a*b*b*c*c"])
}

func itoa(n int) string {
	if n < 10 {
		return string(rune('0' + n))
	}
	return itoa(n/10) + string(rune('0'+n%10))
}

// region count
// counts returns the number of monomials and the sum of the coefficients
// of the normal form of (x1 + ... + xk)^n, with the variables a, b, c, d.
func counts(k, n int) (int, *big.Int) {
	vars := []string{"a", "b", "c", "d"}
	sum := variable(vars[0])
	for _, v := range vars[1:k] {
		sum = Add(sum, variable(v))
	}
	p := Pow(sum, n)
	total := new(big.Int)
	for _, c := range p {
		total.Add(total, c)
	}
	return len(p), total
}

// endregion

// The solution of the exercise on (x1 + ... + xk)^n: the number of monomials
// is C(n+k-1, k-1), and the sum of the coefficients is k^n.
func TestCounts(t *testing.T) {
	for k := 1; k <= 4; k++ {
		for n := 1; n <= 6; n++ {
			m, total := counts(k, n)
			t.Logf("k=%d n=%d monomials=%d sum=%s", k, n, m, total)
			if int64(m) != new(big.Int).Binomial(int64(n+k-1), int64(k-1)).Int64() {
				t.Errorf("k=%d n=%d: %d monomials", k, n, m)
			}
			if total.Cmp(new(big.Int).Exp(big.NewInt(int64(k)), big.NewInt(int64(n)), nil)) != 0 {
				t.Errorf("k=%d n=%d: sum %s", k, n, total)
			}
		}
	}
}
