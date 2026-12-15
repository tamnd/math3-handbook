package decimals

import "testing"

func TestExpand(t *testing.T) {
	cases := []struct {
		p, q        int
		head, block string
	}{
		{1, 7, "", "142857"},
		{3, 7, "", "428571"},
		{1, 3, "", "3"},
		{1, 4, "25", "0"},
		{1, 6, "1", "6"},
		{1, 12, "08", "3"},
		{5, 22, "2", "27"},
		{1, 13, "", "076923"},
		{1, 17, "", "0588235294117647"},
	}
	for _, c := range cases {
		head, block := Expand(c.p, c.q)
		if head != c.head || block != c.block {
			t.Errorf("Expand(%d, %d) = %q, %q; want %q, %q", c.p, c.q, head, block, c.head, c.block)
		}
	}
}

// The repeating block of p/q has at most q - 1 digits.
func TestBlockLength(t *testing.T) {
	for q := 2; q <= 200; q++ {
		for p := 1; p < q; p++ {
			head, block := Expand(p, q)
			if block != "0" && len(block) > q-1 {
				t.Errorf("Expand(%d, %d): block of %d digits", p, q, len(block))
			}
			if len(head)+len(block) > q {
				t.Errorf("Expand(%d, %d): %d digits before the repeat", p, q, len(head)+len(block))
			}
		}
	}
}
