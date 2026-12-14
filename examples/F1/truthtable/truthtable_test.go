package truthtable

import (
	"strings"
	"testing"
)

// The table of the implication in Section 1.3.
func TestImplicationTable(t *testing.T) {
	var b strings.Builder
	if err := Table(&b, "p -> q"); err != nil {
		t.Fatal(err)
	}
	want := "p q | p -> q\nT T | T\nT F | F\nF T | T\nF F | T\n"
	if b.String() != want {
		t.Fatalf("got\n%s\nwant\n%s", b.String(), want)
	}
}

// The order of the rows for three letters: TTT first, FFF last.
func TestRowOrder(t *testing.T) {
	var got []string
	Rows([]string{"p", "q", "r"}, func(v map[string]bool) {
		got = append(got, tf(v["p"])+tf(v["q"])+tf(v["r"]))
	})
	want := []string{"TTT", "TTF", "TFT", "TFF", "FTT", "FTF", "FFT", "FFF"}
	if strings.Join(got, " ") != strings.Join(want, " ") {
		t.Fatalf("got %v, want %v", got, want)
	}
}

// The laws of Section 1.4 and the forms of Section 1.5.
func TestLaws(t *testing.T) {
	equiv := [][2]string{
		{"~(p & q)", "~p | ~q"},
		{"~(p | q)", "~p & ~q"},
		{"p -> q", "~p | q"},
		{"p -> q", "~q -> ~p"},
		{"~(p -> q)", "p & ~q"},
		{"p & (q | r)", "(p & q) | (p & r)"},
		{"p | (q & r)", "(p | q) & (p | r)"},
		{"p <-> q", "(p -> q) & (q -> p)"},
		{"~~p", "p"},
	}
	for _, e := range equiv {
		ok, err := Equivalent(e[0], e[1])
		if err != nil || !ok {
			t.Errorf("%s and %s: got %v, %v", e[0], e[1], ok, err)
		}
	}
	notEquiv := [][2]string{
		{"p -> q", "q -> p"},
		{"(p -> q) -> r", "p -> (q -> r)"},
	}
	for _, e := range notEquiv {
		if ok, _ := Equivalent(e[0], e[1]); ok {
			t.Errorf("%s and %s should differ", e[0], e[1])
		}
	}
	taut := map[string]bool{
		"p | ~p":                            true,
		"(p & (p -> q)) -> q":               true,
		"((p -> q) & ~q) -> ~p":             true,
		"((p -> q) & (q -> r)) -> (p -> r)": true,
		"((p -> q) & q) -> p":               false,
		"p & ~p":                            false,
	}
	for s, want := range taut {
		got, err := Tautology(s)
		if err != nil || got != want {
			t.Errorf("%s: got %v, %v, want %v", s, got, err, want)
		}
	}
}

func TestParseErrors(t *testing.T) {
	for _, s := range []string{"", "p &", "(p | q", "p q", "P"} {
		if _, err := Parse(s); err == nil {
			t.Errorf("%q: no error", s)
		}
	}
}
