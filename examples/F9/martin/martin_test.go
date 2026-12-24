package martin

import (
	"slices"
	"testing"
)

func TestFirstTurns(t *testing.T) {
	want := [25][2]int{
		{0, 0},
		{0, 1}, {1, 1}, {1, 0},
		{0, 2}, {1, 2}, {2, 2}, {2, 1}, {2, 0},
		{0, 3}, {1, 3}, {2, 3}, {3, 3}, {3, 2}, {3, 1}, {3, 0},
		{0, 4}, {1, 4}, {2, 4}, {3, 4}, {4, 4}, {4, 3}, {4, 2}, {4, 1}, {4, 0},
	}
	for turn, w := range want {
		if b, c := Task(turn); b != w[0] || c != w[1] {
			t.Errorf("turn %d: task (%d, %d), want (%d, %d)", turn, b, c, w[0], w[1])
		}
	}
}

func TestTable(t *testing.T) {
	want := [5][5]int{
		{0, 1, 4, 9, 16},
		{3, 2, 5, 10, 17},
		{8, 7, 6, 11, 18},
		{15, 14, 13, 12, 19},
		{24, 23, 22, 21, 20},
	}
	for b, row := range want {
		for c, w := range row {
			if got := Turn(b, c); got != w {
				t.Errorf("Turn(%d, %d) = %d, want %d", b, c, got, w)
			}
		}
	}
}

// Each task gets exactly one turn, and not before it appears.
func TestEachTaskGetsItsTurn(t *testing.T) {
	const n = 300
	seen := make([]bool, n*n)
	for turn := 0; turn < n*n; turn++ {
		b, c := Task(turn)
		if b < 0 || c < 0 || b >= n || c >= n {
			t.Fatalf("turn %d: task (%d, %d) is outside the square", turn, b, c)
		}
		if b > turn {
			t.Errorf("turn %d: task (%d, %d) has not appeared", turn, b, c)
		}
		if Turn(b, c) != turn {
			t.Errorf("Turn(%d, %d) = %d, want %d", b, c, Turn(b, c), turn)
		}
		if seen[b*n+c] {
			t.Errorf("turn %d: task (%d, %d) has a second turn", turn, b, c)
		}
		seen[b*n+c] = true
	}
}

func TestLongestWait(t *testing.T) {
	for n := 1; n <= 100; n++ {
		if w, b, c := LongestWait(n); w != n*(n-1) || b != n-1 || c != 0 {
			t.Errorf("side %d: wait %d for the task (%d, %d)", n, w, b, c)
		}
	}
	if w, b, c := LongestWait(100); w != 9900 || Turn(b, c) != 9999 {
		t.Errorf("side 100: wait %d, turn %d", w, Turn(b, c))
	}
}

// The sum of the waits is n^2 times n(n-1)/2. The walk along the diagonals waits longer, by the exercise on waiting.
func TestAverageWaitAndDiagonals(t *testing.T) {
	const n = 100
	sum, longest, turn := 0, 0, 0
	for t0 := 0; t0 < n*n; t0++ {
		b, _ := Task(t0)
		sum += t0 - b
	}
	if sum != n*n*n*(n-1)/2 {
		t.Errorf("the waits have the sum %d", sum)
	}
	for d := 0; d <= 2*(n-1); d++ {
		for b := 0; b <= d; b++ {
			if b < n && d-b < n && turn-b > longest {
				longest = turn - b
			}
			turn++
		}
	}
	if longest != 19701 {
		t.Errorf("the longest wait on the diagonals is %d", longest)
	}
}

func TestBranch(t *testing.T) {
	for _, c := range []struct{ x, want []int }{
		{[]int{0, 0, 0, 0, 0}, []int{0, 1, 3, 7, 15, 31}},
		{[]int{1, 1, 1, 1, 1}, []int{0, 2, 6, 14, 30, 62}},
		{[]int{0, 1, 0, 1, 0}, []int{0, 1, 4, 9, 20, 41}},
	} {
		if got := Branch(c.x); !slices.Equal(got, c.want) {
			t.Errorf("Branch(%v) = %v, want %v", c.x, got, c.want)
		}
	}
}

// Two branches meet in the nodes before the first difference, and in no others.
func TestMeetings(t *testing.T) {
	if got, want := Meetings(4), []int{0, 64, 32, 16, 8}; !slices.Equal(got, want) {
		t.Errorf("Meetings(4) = %v, want %v", got, want)
	}
	for d := 1; d <= 8; d++ {
		got := Meetings(d)
		for k := 0; k < d; k++ {
			if want := 1 << (2*d - 2 - k); got[k+1] != want {
				t.Errorf("depth %d: %d pairs with %d common nodes, want %d", d, got[k+1], k+1, want)
			}
		}
		if got[0] != 0 {
			t.Errorf("depth %d: two branches without a common node", d)
		}
	}
}
