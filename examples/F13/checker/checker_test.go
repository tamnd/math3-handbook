package checker

import "testing"

func mustParse(t *testing.T, s string) *Term {
	t.Helper()
	u, err := Parse(s)
	if err != nil {
		t.Fatal(err)
	}
	return u
}

func eq(t *testing.T, l, r string) Eq { return Eq{mustParse(t, l), mustParse(t, r)} }

func twoPlusTwo(t *testing.T) []Line {
	return []Line{
		{eq(t, "SS0+SS0", "S(SS0+S0)"), "addS", nil},
		{eq(t, "SS0+S0", "S(SS0+0)"), "addS", nil},
		{eq(t, "SS0+0", "SS0"), "add0", nil},
		{eq(t, "S(SS0+0)", "SSS0"), "succ", []int{2}},
		{eq(t, "SS0+S0", "SSS0"), "trans", []int{1, 3}},
		{eq(t, "S(SS0+S0)", "SSSS0"), "succ", []int{4}},
		{eq(t, "SS0+SS0", "SSSS0"), "trans", []int{0, 5}},
	}
}

func TestTwoPlusTwo(t *testing.T) {
	d := twoPlusTwo(t)
	if err := Check(d); err != nil {
		t.Fatal(err)
	}
	for i := range d { // a derivation with a wrong right side is refused
		bad := twoPlusTwo(t)
		bad[i].R = S(bad[i].R)
		if Check(bad) == nil {
			t.Errorf("the checker accepts a wrong line %d", i)
		}
	}
}

func TestCounts(t *testing.T) {
	want := []int{1, 1, 2, 4, 9, 21, 51, 127}
	got := make([]int, 9)
	for _, u := range Terms(8) {
		got[u.Signs()]++
		if v, err := Parse(u.String()); err != nil || !Same(u, v) {
			t.Errorf("%v is not read back", u)
		}
	}
	for k, w := range want {
		if got[k+1] != w {
			t.Errorf("%d terms with %d signs, want %d", got[k+1], k+1, w)
		}
	}
}

func trueEquations(n int) int {
	count := 0
	for _, l := range Terms(n) {
		for _, r := range Terms(n) {
			if l.CountS() == r.CountS() {
				count++
			}
		}
	}
	return count
}

func TestEquations(t *testing.T) {
	if n := len(Terms(5)); n != 17 {
		t.Errorf("%d terms, want 17", n)
	}
	if n := trueEquations(5); n != 83 {
		t.Errorf("%d equations with the same number of signs S on both sides, want 83", n)
	}
	for n := 1; n <= 7; n++ {
		found := Search(n)
		for _, e := range found {
			if e.L.CountS() != e.R.CountS() {
				t.Errorf("the search derives %v", e)
			}
		}
		t.Logf("at most %d signs: %d terms, %d equations, %d true, %d found by the search", n, len(Terms(n)),
			len(Terms(n))*len(Terms(n)), trueEquations(n), len(found))
	}
}

func TestDerive(t *testing.T) {
	for _, u := range Terms(7) {
		d := Derive(u)
		last := d[len(d)-1].Eq
		if err := Check(d); err != nil || !Same(last.L, u) || !Same(last.R, Num(u.CountS())) {
			t.Errorf("%v: %v", u, err)
		}
	}
	u := mustParse(t, "SS0+SS0")
	t.Logf("the general method needs %d lines for %v", len(Derive(u)), u)
}

func TestProve(t *testing.T) {
	for _, c := range []struct {
		name string
		f    *Fun
		x, y int
		want int
	}{{"add", Plus, 2, 2, 4}, {"add", Plus, 20, 30, 50}, {"mul", Times, 3, 4, 12}, {"mul", Times, 6, 7, 42},
		{"pow", Pow, 2, 5, 32}, {"pow", Pow, 2, 10, 1024}} {
		d := Prove(c.f, c.x, c.y)
		if err := CheckValues(d); err != nil || d[len(d)-1].Val != c.want {
			t.Errorf("%s(%d, %d): %v", c.name, c.x, c.y, err)
		}
		t.Logf("%s(%d, %d) = %d needs %d lines", c.name, c.x, c.y, c.want, len(d))
		if c.want < 100 {
			for i := range d {
				d[i].Val++
				if CheckValues(d) == nil {
					t.Errorf("%s(%d, %d): a wrong value in line %d is accepted", c.name, c.x, c.y, i)
				}
				d[i].Val--
			}
		}
	}
}
