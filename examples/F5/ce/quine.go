package ce

import "fmt"

func Quine() string {
	s := "package ce\n\nimport \"fmt\"\n\nfunc Quine() string {\n\ts := %q\n\treturn fmt.Sprintf(s, s)\n}\n"
	return fmt.Sprintf(s, s)
}
