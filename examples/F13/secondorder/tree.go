package secondorder

// maxLevel bounds the levels of a tree. Level n is found among 2^n strings.
const maxLevel = 16

// Tree is a set of strings of the digits 0 and 1 that has each initial
// segment of each of its strings. The program gets it as a test for strings.
type Tree func(node string) bool

func digits(node string) {
	for _, d := range node {
		must(d == '0' || d == '1', "the digit %q in a node", d)
	}
}

// region kleene

// Kleene is the tree of the text. A node of length n decides, for each
// program e < n, on which side e is. It must be 1 if program e halts within n
// steps with output 0, and 0 if program e halts within n steps with output 1.
func Kleene(l Language) Tree {
	must(l != nil, "no language")
	return func(node string) bool {
		digits(node)
		n := len(node)
		for e := range n {
			out, halted := l.Run(e, n)
			if halted && (out == 0 && node[e] != '1' || out == 1 && node[e] != '0') {
				return false
			}
		}
		return true
	}
}

// endregion kleene

// Level gives the nodes with n digits, in the order of the dictionary. It
// refuses a set that has a string of at most n digits without one of its
// initial segments. It does not look at longer strings.
func Level(t Tree, n int) []string {
	must(t != nil && n >= 0 && n <= maxLevel, "no tree, or the level %d", n)
	all, have := []string{""}, map[string]bool{"": t("")}
	for range n {
		var next []string
		for _, s := range all {
			for _, d := range []string{"0", "1"} {
				next = append(next, s+d)
				have[s+d] = t(s + d)
				must(have[s] || !have[s+d], "%q is in the tree and %q is not", s+d, s)
			}
		}
		all = next
	}
	var level []string
	for _, s := range all {
		if have[s] {
			level = append(level, s)
		}
	}
	return level
}

// Alive gives the nodes of level n that have an extension on level m. The
// other nodes of level n are dead ends, and level m is high enough to see it.
func Alive(t Tree, n, m int) []string {
	must(n >= 0 && n <= m, "the level %d is negative or above %d", n, m)
	long := map[string]bool{}
	for _, s := range Level(t, m) {
		long[s[:n]] = true
	}
	var alive []string
	for _, s := range Level(t, n) {
		if long[s] {
			alive = append(alive, s)
		}
	}
	return alive
}

// Search is a program with an oracle. It asks for the digits number From,
// From+1 and so on, one in each step, and halts at the first digit Want.
type Search struct {
	From int
	Want byte
}

func (p Search) check() {
	must(p.From >= 0 && (p.Want == '0' || p.Want == '1'), "a wrong search")
}

// Halts says if the program halts within len(node) steps when node answers
// its questions. A question after the end of node has no answer.
func (p Search) Halts(node string) bool {
	p.check()
	digits(node)
	for step := 1; step <= len(node); step++ {
		x := p.From + step - 1
		if x >= len(node) {
			return false
		}
		if node[x] == p.Want {
			return true
		}
	}
	return false
}

// Thin gives the nodes of t on which the program does not halt.
func Thin(t Tree, p Search) Tree {
	must(t != nil, "no tree")
	p.check()
	return func(node string) bool { return t(node) && !p.Halts(node) }
}
