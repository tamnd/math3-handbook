package posets

import (
	"fmt"
	"testing"
)

func TestShow(t *testing.T) {
	for _, n := range []int{1, 2, 3} {
		P := FnPoset(n, 2)
		all, max := P.CountAntichains()
		h := map[int]int{}
		for _, m := range max {
			h[m]++
		}
		ro := P.RegularOpen()
		fmt.Println(n, P.Len(), all, len(max), h, len(ro), len(Atoms(ro)))
	}
	P := FnPoset(2, 2)
	fmt.Println(len(P.GenericFilters()))
	P.Antichains(func(a uint64, m bool) {
		if m {
			for c := 0; c < 9; c++ {
				if a>>c&1 == 1 {
					fmt.Print(Decode(c, 2), " ")
				}
			}
			fmt.Println()
		}
	})
	for i := 0; i < 5; i++ {
		fmt.Println(FiveDemands[i].Name)
	}
	for _, p := range Generic(nil, FiveDemands) {
		fmt.Println(p)
	}
}
