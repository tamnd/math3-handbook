package kolm

import (
	"fmt"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F5/tm"
)

func TestExplore(t *testing.T) {
	for _, n := range []int{64, 8192} {
		for name, x := range map[string]string{"pattern": Pattern(n), "pi": PiBits(n), "flips": Flips(n)} {
			fmt.Println(n, name, Upper(x), len(DescribeD(x)))
		}
	}
	fmt.Println(PiBits(64), Flips(64))
	for n := 1; n <= 16; n++ {
		fmt.Println("count", n, Count(n, 0), Count(n, 1), Count(n, min(4, n)), Incompressible(n))
	}
	om := OmegaStages(1024)
	for _, s := range []int{1, 2, 3, 4, 8, 16, 64, 256, 1024} {
		fmt.Println("omega", s, om[s].RatString(), om[s].FloatString(6))
	}
	seqs, steps := Crossings(tm.Pal(), PalWord("011"), 1000)
	fmt.Println("cross", steps, seqs[6], len(seqs[6]))
	for b := 0; b <= 12; b++ {
		fmt.Print(len(seqs[b]), " ")
	}
	fmt.Println()
	fmt.Println(CD(Pattern(16)), CD("0000000000000000"), DescribeD("0000000000000000"))
}
