---
title: "Tất cả các hàm của ba biến"
source: content/D14-computational-complexity/06-circuits/01-ckts-opening.md
source_hash: "a11fb9e3"
translator: agent
reviewed_by: ""
---

Một *hàm Boole* của $n$ biến là một hàm $f \colon \{0, 1\}^n \to \{0, 1\}$. Có $2^{2^n}$ hàm như vậy (@prop:plf-truth-function-count). Với $n = 3$ số này là $2^8 = 256$, nên ta có thể xét tất cả.

Một cổng đọc hai bit và cho một bit. Ta cho phép dùng mỗi hàm trong số $2^4 = 16$ hàm của hai bit làm một cổng, và mỗi cổng có giá là $1$. Các biến và các hằng $0$ và $1$ là miễn phí. Một bit đã có thì có thể dùng nhiều lần. Chẳng hạn, đặt
$$ d = a \oplus b , \qquad e = b \oplus c , \qquad \operatorname{maj}(a, b, c) = (d \wedge e) \oplus b . $$ {#eq:ckts-majority}
Nếu $d = e = 1$, thì $a = c \neq b$, và đa số là $a = b \oplus 1$. Trong trường hợp còn lại, $b$ bằng $a$ hoặc bằng $c$, và đa số là $b$. Vậy bốn cổng là đủ.

Có mạch nào với ba cổng không? Một chương trình có thể thử tất cả các mạch. Chương trình giữ danh sách các hàm mà các cổng đã tính được cho đến lúc đó. Ở mỗi bước, chương trình thêm một cổng, và bỏ qua những cổng không cho hàm mới.

```go file=examples/D14/circuits/least.go region=least
// Least returns the least number of gates for each function of three variables. A function that
// needs more than limit gates gets the value -1.
func Least(limit int) [256]int {
    var size [256]int
    for f := range size {
        size[f] = -1
    }
    known := []Table{0, 0xff, X1, X2, X3}
    for _, f := range known {
        size[f] = 0
    }
    var extend func(s int)
    extend = func(s int) { // known contains the results of s-1 gates
        if s > limit {
            return
        }
        var tried [256]bool
        for _, f := range known {
            tried[f] = true
        }
        for i, f := range known {
            for _, g := range known[:i] {
                for o := range Op(16) {
                    if h := combine(o, f, g); !tried[h] {
                        tried[h] = true
                        if size[h] < 0 || size[h] > s {
                            size[h] = s
                        }
                        known = append(known, h)
                        extend(s + 1)
                        known = known[:len(known)-1]
                    }
                }
            }
        }
    }
    extend(1)
    return size
}
```

Có $5$ hàm không cần cổng nào: $0$, $1$, $a$, $b$ và $c$. Một cổng cho thêm $33$ hàm: $3$ phủ định của một biến, và với mỗi cặp trong $3$ cặp biến, $10$ hàm phụ thuộc vào cả hai biến. Chương trình cho mọi con số:

| Số cổng nhỏ nhất | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| Số hàm của ba biến | $5$ | $33$ | $114$ | $80$ | $24$ |

Vậy mỗi hàm của ba biến cần không quá bốn cổng (@fig:ckts-three-variables). Hàm đa số là một trong $24$ hàm cần đủ cả bốn cổng. Lấy phủ định của các đầu vào hoặc của đầu ra, ta được $8$ hàm thuộc loại này. Từ hàm “đúng một trong $a$, $b$, $c$ là $1$”, ta được $16$ hàm còn lại theo cùng cách. Hàm chẵn lẻ $a \oplus b \oplus c$ cũng phụ thuộc vào cả ba biến, nhưng chỉ cần hai cổng.

::: figure fig:ckts-three-variables {fig=d14-ckts-three-variables width=0.8}
Tất cả $256$ hàm của ba biến, xếp theo số cổng nhỏ nhất.
:::

Với $n = 6$ có $2^{64}$ hàm, quá nhiều đối với một chương trình. Ta đặt hai câu hỏi.

1. Một hàm của $n$ biến cần bao nhiêu cổng? @sec:ckts-counting đếm các mạch: với phần lớn các hàm, số cổng nằm giữa $2^n/(2n)$ và khoảng $2^n/n$.
2. Các mạch cho biết điều gì về các máy? Với một tập $A \subseteq \{0, 1\}^*$, ta lấy một mạch cho mỗi độ dài $n$. Nếu $A \in \mathrm{P}$, thì các mạch này chỉ cần một số cổng bị chặn bởi một đa thức (@sec:ckts-classes). Vậy nếu có một tập trong $\mathrm{NP}$ cần nhiều cổng hơn thế, thì $\mathrm{P} \neq \mathrm{NP}$.

::: check chk:ckts-opening
1. Viết hàm “đúng một trong $a$, $b$, $c$ là $1$” bằng bốn cổng. Gợi ý: bắt đầu với $a \oplus b \oplus c$.
2. Có bao nhiêu hàm của hai biến cần $0$ cổng, và bao nhiêu hàm cần $1$ cổng?
3. Các số $5, 33, 114, 80, 24$ có tổng là $256$. Có bao nhiêu hàm của ba biến phụ thuộc vào cả ba biến? Gợi ý: đếm các hàm phụ thuộc vào không quá hai biến.
:::
