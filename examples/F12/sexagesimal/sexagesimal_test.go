package sexagesimal

import (
	"math/big"
	"strings"
	"testing"
)

func mustParse(t *testing.T, s string) *big.Rat {
	t.Helper()
	r, err := Parse(s)
	if err != nil {
		t.Fatalf("Parse(%q): %v", s, err)
	}
	return r
}

func TestRegularAndPlaces(t *testing.T) {
	count := 0
	for n := int64(1); n <= 60; n++ {
		k, ok := ReciprocalPlaces(n)
		if ok != Regular(n) {
			t.Fatalf("n = %d: ReciprocalPlaces and Regular disagree", n)
		}
		_, places, exact := Digits(big.NewRat(1, n), 10)
		if ok {
			count++
			if !exact || len(places) != k {
				t.Errorf("1/%d has %d places, want %d", n, len(places), k)
			}
		} else if exact {
			t.Errorf("1/%d ends, but %d is not regular", n, n)
		}
	}
	if count != 26 {
		t.Errorf("%d regular numbers up to 60, want 26", count)
	}
}

func TestReciprocals(t *testing.T) {
	cases := map[int64]string{125: "0;0,28,48", 64: "0;0,56,15", 81: "0;0,44,26,40", 45: "0;1,20", 7: "0;8,34,17,8,34,17"}
	for n, want := range cases {
		if got := Format(big.NewRat(1, n), 6); got != want {
			t.Errorf("1/%d = %s, want %s", n, got, want)
		}
	}
	if got := Format(big.NewRat(870, 1), 0); got != "14,30" {
		t.Errorf("870 = %s, want 14,30", got)
	}
	if got := Format(big.NewRat(3, 2), 3); got != "1;30" {
		t.Errorf("3/2 = %s, want 1;30", got)
	}
}

func TestByFactors(t *testing.T) {
	fs, r, err := ByFactors(125)
	if err != nil || len(fs) != 2 || fs[0]*fs[1] != 125 || Format(r, 4) != "0;0,28,48" {
		t.Errorf("ByFactors(125) = %v, %v, %v", fs, r, err)
	}
	for _, n := range []int64{4096, 3456, 216000, 405} {
		fs, r, err := ByFactors(n)
		if err != nil || r.Cmp(big.NewRat(1, n)) != 0 {
			t.Errorf("ByFactors(%d) = %v, %v, %v", n, fs, r, err)
		}
	}
	if _, _, err := ByFactors(7); err == nil {
		t.Error("ByFactors(7) gives no error")
	}
}

func TestYBC7289(t *testing.T) {
	v := mustParse(t, "1;24,51,10")
	sq := new(big.Rat).Mul(v, v)
	if got := Format(sq, 10); got != "1;59,59,59,38,1,40" {
		t.Errorf("square = %s", got)
	}
	w := mustParse(t, "1;24,51,11")
	if new(big.Rat).Mul(w, w).Cmp(big.NewRat(2, 1)) <= 0 {
		t.Error("1;24,51,11 squared is not above 2")
	}
	if got := Format(big.NewRat(577, 408), 3); got != "1;24,51,10" {
		t.Errorf("577/408 cut = %s", got)
	}
	if got := Format(mustParse(t, "42;25,35"), 3); got != "42;25,35" {
		t.Errorf("Format(Parse) = %s", got)
	}
	d := new(big.Rat).Mul(big.NewRat(30, 1), v)
	if got := Format(d, 3); got != "42;25,35" {
		t.Errorf("30 times the value = %s", got)
	}
}

var plimpton = []struct {
	p, q    int64
	b, d, l string
}{
	{12, 5, "1 59", "2 49", "2 00"},
	{64, 27, "56 07", "1 20 25", "57 36"},
	{75, 32, "1 16 41", "1 50 49", "1 20 00"},
	{125, 54, "3 31 49", "5 09 01", "3 45 00"},
	{9, 4, "1 05", "1 37", "1 12"},
	{20, 9, "5 19", "8 01", "6 00"},
	{54, 25, "38 11", "59 01", "45 00"},
	{32, 15, "13 19", "20 49", "16 00"},
	{25, 12, "8 01", "12 49", "10 00"},
	{81, 40, "1 22 41", "2 16 01", "1 48 00"},
	{2, 1, "3", "5", "4"},
	{48, 25, "27 59", "48 49", "40 00"},
	{15, 8, "2 41", "4 49", "4 00"},
	{50, 27, "29 31", "53 49", "45 00"},
	{9, 5, "28", "53", "45"},
}

func whole(t *testing.T, s string) *big.Int {
	t.Helper()
	r := mustParse(t, strings.ReplaceAll(s, " ", ","))
	return r.Num()
}

func TestRows(t *testing.T) {
	for i, row := range plimpton {
		b, l, d, _ := Row(big.NewRat(row.p, row.q))
		if b.Cmp(whole(t, row.b)) != 0 || d.Cmp(whole(t, row.d)) != 0 || l.Cmp(whole(t, row.l)) != 0 {
			t.Errorf("row %d: got (%v, %v, %v)", i+1, b, l, d)
		}
	}
	_, _, _, c := Row(big.NewRat(12, 5))
	if got := Format(c, 8); got != "1;59,0,15" {
		t.Errorf("column I of row 1 = %s", got)
	}
	_, _, _, c = Row(big.NewRat(2, 1))
	if got := Format(c, 8); got != "1;33,45" {
		t.Errorf("column I of row 11 = %s", got)
	}
	if got := Format(big.NewRat(169, 120), 4); got != "1;24,30" {
		t.Errorf("169/120 = %s", got)
	}
	if got := Format(big.NewRat(119, 120), 4); got != "0;59,30" {
		t.Errorf("119/120 = %s", got)
	}
}

func check(t *testing.T, a, b int64, want []string) {
	t.Helper()
	got := Greedy(big.NewInt(a), big.NewInt(b))
	if len(got) != len(want) {
		t.Fatalf("Greedy(%d/%d) = %v, want %v", a, b, got, want)
	}
	if int64(len(got)) > a {
		t.Errorf("Greedy(%d/%d) has %d terms, more than %d", a, b, len(got), a)
	}
	sum := new(big.Rat)
	for i, n := range got {
		if n.String() != want[i] {
			t.Errorf("Greedy(%d/%d)[%d] = %v, want %s", a, b, i, n, want[i])
		}
		if i > 0 && got[i-1].Cmp(n) >= 0 {
			t.Errorf("Greedy(%d/%d): denominators do not increase", a, b)
		}
		sum.Add(sum, new(big.Rat).SetFrac(big.NewInt(1), n))
	}
	if sum.Cmp(big.NewRat(a, b)) != 0 {
		t.Errorf("Greedy(%d/%d) sums to %v", a, b, sum)
	}
}

func TestGreedy(t *testing.T) {
	check(t, 2, 7, []string{"4", "28"})
	check(t, 2, 13, []string{"7", "91"})
	check(t, 2, 101, []string{"51", "5151"})
	check(t, 4, 13, []string{"4", "18", "468"})
	check(t, 3, 7, []string{"3", "11", "231"})
	check(t, 5, 121, []string{"25", "757", "763309", "873960180913", "1527612795642093418846225"})
	for b := int64(3); b <= 101; b += 2 {
		check2 := Greedy(big.NewInt(2), big.NewInt(b))
		if len(check2) != 2 || check2[0].Int64() != (b+1)/2 {
			t.Errorf("2/%d greedy = %v", b, check2)
		}
	}
}

func TestPapyrusForms(t *testing.T) {
	forms := map[int64][]int64{7: {4, 28}, 13: {8, 52, 104}, 101: {101, 202, 303, 606}}
	for n, ds := range forms {
		sum := new(big.Rat)
		for _, d := range ds {
			sum.Add(sum, big.NewRat(1, d))
		}
		if sum.Cmp(big.NewRat(2, n)) != 0 {
			t.Errorf("papyrus form of 2/%d sums to %v", n, sum)
		}
	}
}

// Table 8 of Mansfield and Wildberger (2017), p. 406, as pairs (r, s).
var table8 = [][2]int64{{2, 1}, {3, 2}, {4, 3}, {5, 3}, {5, 4}, {9, 4}, {6, 5}, {8, 5}, {9, 5}, {12, 5}, {9, 8},
	{15, 8}, {10, 9}, {16, 9}, {20, 9}, {25, 12}, {16, 15}, {32, 15}, {25, 16}, {27, 16}, {25, 18}, {27, 20},
	{25, 24}, {27, 25}, {32, 25}, {36, 25}, {48, 25}, {54, 25}, {32, 27}, {40, 27}, {50, 27}, {64, 27}, {45, 32},
	{75, 32}, {81, 40}, {64, 45}, {81, 50}, {125, 54}}

func TestPairs(t *testing.T) {
	ps := Pairs(60, big.NewRat(12, 5))
	if len(ps) != 38 || len(table8) != 38 {
		t.Fatalf("%d pairs, table 8 has %d, want 38", len(ps), len(table8))
	}
	seen := map[[2]int64]bool{}
	for _, p := range ps {
		seen[p] = true
	}
	for _, p := range table8 {
		if !seen[p] {
			t.Errorf("pair %v of table 8 is missing", p)
		}
	}
	for i, row := range plimpton {
		if ps[i] != [2]int64{row.p, row.q} {
			t.Errorf("pair %d = %v, want %d/%d", i+1, ps[i], row.p, row.q)
		}
	}
}
