package kolm

import (
	"math/big"
	"os"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F5/tm"
)

func TestStrings(t *testing.T) {
	for n := 0; n < 5000; n++ {
		if Num(Str(n)) != n || len(Str(n)) != len(Str(n+1)) && len(Str(n+1)) != len(Str(n))+1 {
			t.Fatalf("Str/Num at %d", n)
		}
		s, rest, ok := DecodeCode(Code(Str(n)) + "01")
		if !ok || s != Str(n) || rest != "01" {
			t.Fatalf("code of %d", n)
		}
	}
	if Str(4) != "01" || Str(10) != "011" || Num("110") != 13 || Code("110") != "1110110" {
		t.Error("chk:kolm-descriptions values")
	}
	if Str(32) != "00001" || Code(Str(32)) != "11111000001" {
		t.Error("the code of 32")
	}
	if x, ok := RunD("01001"); !ok || x != "1" {
		t.Error("D on 0 100 1")
	}
	if _, ok := RunD("010"); ok {
		t.Error("D on 0 10 has no output")
	}
}

func TestUpper(t *testing.T) {
	want := map[int][3]Bounds{
		64:   {{14, 72}, {65, 120}, {65, 112}},
		8192: {{28, 112}, {8193, 8272}, {8193, 8272}},
	}
	for n, w := range want {
		got := [3]Bounds{Upper(Pattern(n)), Upper(PiBits(n)), Upper(Flips(n))}
		if got != w {
			t.Errorf("Upper at %d: %v", n, got)
		}
		for _, x := range []string{Pattern(n), PiBits(n), Flips(n)} {
			if y, ok := RunD(DescribeD(x)); !ok || y != x {
				t.Errorf("DescribeD does not describe")
			}
		}
	}
	if PiBits(64) != "1100100100001111110110101010001000100001011010001100001000110100" {
		t.Error("PiBits(64)")
	}
	if Flips(64) != "0100011110110110000010101000100000010100000101010001000100000001" {
		t.Error("Flips(64)")
	}
	if Pattern(64) != strings.Repeat("01", 32) || len(DescribeD(Pattern(64))) != 14 {
		t.Error("pattern")
	}
	if DescribeD(strings.Repeat("0", 16)) != "0111000100" || CD(strings.Repeat("0", 16)) != 10 {
		t.Error("C_D(0^16)")
	}
	// exr:kolm-go-program: the Go program of the solution.
	const prog = "package main\n\nimport (\n\t\"fmt\"\n\t\"strings\"\n)\n\nfunc main() { fmt.Print(strings.Repeat(\"01\", 4096)) }\n"
	if len(prog) != 98 {
		t.Errorf("Go program has %d bytes", len(prog))
	}
	src, err := os.ReadFile("pattern/main.go")
	if err != nil || string(src) != "// region program\n"+prog+"\n// endregion\n" {
		t.Error("pattern/main.go is not the program of the solution")
	}
}

// shortD counts the strings of length n with C_D(x) < n - c, by DescribeD.
func shortD(n, c int) int {
	k := 0
	for v := 0; v < 1<<n; v++ {
		if CD(Str(1<<n-1+v)) < n-c {
			k++
		}
	}
	return k
}

func TestCount(t *testing.T) {
	short0 := []int{10: 34, 11: 2, 12: 76, 13: 2, 14: 130, 15: 38, 16: 256}
	for n := 1; n <= 16; n++ {
		for c := 0; c <= min(4, n); c++ {
			r := Count(n, c)
			if r.Short > r.Bound || r.Bound != 1<<(n-c)-1 {
				t.Errorf("Count(%d, %d) = %v", n, c, r)
			}
			if n <= 12 && r.Short != shortD(n, c) {
				t.Errorf("Count(%d, %d) disagrees with DescribeD", n, c)
			}
		}
		if Count(n, 0).Short != short0[n] {
			t.Errorf("Count(%d, 0).Short = %d", n, Count(n, 0).Short)
		}
	}
	if r := Count(16, 4); r.Short != 16 || r.Bound != 4095 {
		t.Error("Count(16, 4)")
	}
	if Count(16, 0).Bound != 65535 || Incompressible(16) != 65280 {
		t.Error("n = 16")
	}
}

func TestOmega(t *testing.T) {
	om := OmegaStages(1024)
	want := map[int]string{1: "1/2", 2: "5/8", 3: "3/4", 4: "25/32", 8: "113/128", 16: "481/512",
		64: "8017/8192", 256: "129573/131072", 1024: "2078365/2097152"}
	for s, w := range want {
		if om[s].RatString() != w {
			t.Errorf("Omega_%d = %s", s, om[s].RatString())
		}
	}
	if om[1024].FloatString(6) != "0.991042" {
		t.Error("float")
	}
	first := func(q *big.Rat) int {
		for s, v := range om {
			if v.Cmp(q) >= 0 {
				return s
			}
		}
		return -1
	}
	if first(big.NewRat(3, 4)) != 3 || first(big.NewRat(7, 8)) != 7 {
		t.Error("first stages")
	}
	for s := 1; s < 1024; s++ {
		if om[s].Cmp(om[s+1]) > 0 {
			t.Fatal("not monotone")
		}
	}
	if Pending(1024) != 153 {
		t.Errorf("Pending(1024) = %d", Pending(1024))
	}
	if _, ok := RunH(Code(Str(0)), 10); !ok {
		t.Error("P_0 halts")
	}
	// fig:kolm-kraft: the codes of e = 0..6 and their measure.
	sum := new(big.Rat)
	var codes []string
	for e := 0; e <= 6; e++ {
		codes = append(codes, Code(Str(e)))
		sum.Add(sum, Measure(Weight(e)))
	}
	if strings.Join(codes, " ") != "0 100 101 11000 11001 11010 11011" || sum.RatString() != "7/8" {
		t.Error("kraft figure", codes, sum)
	}
}

func TestCrossings(t *testing.T) {
	w := PalWord("011")
	seqs, steps := Crossings(tm.Pal(), w, 10000)
	if w != "011000000110" || steps != 92 || 13*14/2+1 != 92 {
		t.Errorf("Pal on %s: %d steps", w, steps)
	}
	want := []int{0, 3, 5, 7, 9, 11, 15, 12, 10, 8, 6, 4, 2}
	total, low := 0, 1000
	for b, k := range want {
		if len(seqs[b]) != k {
			t.Errorf("boundary %d: %d", b, len(seqs[b]))
		}
		total += k
		if b >= 3 && b <= 9 {
			low = min(low, k)
		}
	}
	if total != steps || len(seqs) != 12 || low != 7 {
		t.Errorf("total %d, %d boundaries, low %d", total, len(seqs), low)
	}
	// The cut-and-paste step: at each boundary of the middle zone the
	// crossing sequences of the words w_x are distinct.
	for n := 2; n <= 4; n++ {
		for b := n; b <= 3*n; b++ {
			seen := map[string]bool{}
			for v := 0; v < 1<<n; v++ {
				s, _ := Crossings(tm.Pal(), PalWord(Str(1<<n-1+v)), 100000)
				k := strings.Join(s[b], " ")
				if seen[k] {
					t.Errorf("n = %d, b = %d: repeated sequence", n, b)
				}
				seen[k] = true
			}
		}
	}
}
