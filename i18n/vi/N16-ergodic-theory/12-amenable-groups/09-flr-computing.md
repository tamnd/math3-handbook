---
title: "Tính toán"
source: content/N16-ergodic-theory/12-amenable-groups/09-flr-computing.md
source_hash: "d02397cb"
translator: agent
reviewed_by: ""
---

## Biên của các hình cầu

Cho $S$ là một danh sách hữu hạn các phần tử sinh, chứa nghịch đảo của mỗi phần tử của nó. Hình cầu $B_n$ là tập mọi tích của không quá $n$ phần tử của $S$. Nếu $x$ có độ dài $n$, tức là nếu $x \in B_n \setminus B_{n-1}$, thì $sx$ có độ dài không quá $n + 1$. Vậy phép nhân với $s$ chỉ đưa các phần tử có độ dài $n$ ra khỏi $B_n$.

::: algorithm alg:flr-ball-growth (Số phần tử và biên của các hình cầu)
*Đầu vào:* phép nhân của $\Gamma$, danh sách $S$, và một bán kính $R$. *Đầu ra:* với $n \le R$ số $\lvert B_n \rvert$, và $\lvert sB_n \setminus B_n \rvert$ với mỗi $s \in S$.

1. Cho phần tử đơn vị độ dài $0$. Thực hiện Bước 2 và Bước 3 với $n = 0, \dots, R$.
2. Số lượng tất cả các phần tử đã có độ dài là $\lvert B_n \rvert$.
3. Với mỗi $x$ có độ dài $n$ và mỗi $s \in S$ tính $y = sx$. Nếu $y$ chưa có độ dài, cho nó độ dài $n + 1$. Nếu bây giờ $y$ có độ dài $n + 1$, đếm thêm một cho $s$.
:::

```go file=examples/N16/groups/groups.go region=growth
// BallGrowth returns the number size[n] of the elements of the ball of
// radius n, for n from 0 to max, and the number out[n][i] of the x in this
// ball for which gens[i] times x is outside. The list gens must contain the
// inverse of each of its elements.
func BallGrowth[G comparable](one G, mul func(a, b G) G, gens []G, max int) (size []int, out [][]int) {
    length := map[G]int{one: 0}
    sphere := []G{one}
    for n := 0; n <= max; n++ {
        size = append(size, len(length))
        count := make([]int, len(gens))
        var next []G
        for _, x := range sphere {
            for i, g := range gens {
                y := mul(g, x)
                d, seen := length[y]
                if !seen {
                    length[y] = n + 1
                    next = append(next, y)
                }
                if !seen || d == n+1 {
                    count[i]++
                }
            }
        }
        out = append(out, count)
        sphere = next
    }
    return size, out
}
```

Tỉ lệ bị thay đổi là $2\lvert sB_n \setminus B_n \rvert / \lvert B_n \rvert$, vì $sB_n$ và $B_n$ có cùng số phần tử. @fig:flr-shares cho thấy tỉ lệ này với bốn nhóm. Trong $\mathbb{Z}^2$, hình cầu ứng với hai vectơ đơn vị và các nghịch đảo của chúng có $2n^2 + 2n + 1$ điểm. Với nhóm người thắp đèn, ta lấy $t$, $t^{-1}$ và $a$. Cả ba cho cùng một số:

| Bán kính $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Số điểm | $1$ | $4$ | $10$ | $22$ | $44$ | $84$ | $155$ |
| Tỉ lệ | $2$ | $1$ | $\frac45$ | $\frac8{11}$ | $\frac7{11}$ | $\frac{13}{21}$ | $\frac{18}{31}$ |

::: figure fig:flr-shares {fig=n16-flr-shares width=0.8}
Tỉ lệ của hình cầu bị thay đổi bởi một bước, theo bán kính, với bốn nhóm. Với $\mathbb{Z}$ và $\mathbb{Z}^2$ nó dần tới $0$. Với nhóm tự do nó dần tới $1$. Các hình cầu của nhóm người thắp đèn không phải là một dãy Følner, mặc dù nhóm này là amenable.
:::

Với nhóm người thắp đèn và bán kính $12$, tỉ lệ này là $0.5073$. Không bảng hữu hạn nào có thể cho ta biết rằng một nhóm vô hạn là amenable. Ở đây các tập của @eq:flr-lamp-folner cho thấy điều đó.

## Một điểm của hệ Ledrappier

::: algorithm alg:flr-ledrappier (Một hình vuông của một điểm)
*Đầu vào:* $n$ bit cho hàng dưới cùng, và $n - 1$ bit cho phần còn lại của cột bên phải. *Đầu ra:* hình vuông $n \times n$ duy nhất có các bit này mà trong đó mỗi tam giác nhỏ có tổng chẵn.

1. Với $j = 1, \dots, n - 1$ tính hàng $j$: đặt $x_{i,j} = x_{i,j-1} + x_{i+1,j-1}$ theo modulo $2$ với $i < n - 1$, và lấy $x_{n-1,j}$ từ đầu vào.
:::

```go file=examples/N16/groups/groups.go region=ledrappier
// Ledrappier returns the only square x[j][i] with 0 <= i, j < n of a point
// of Ledrappier's system that has the row bottom for j = 0 and the entries
// right[j-1] at the end of the rows j = 1, ..., n-1.
func Ledrappier(bottom, right []int) [][]int {
    n := len(bottom)
    x := [][]int{bottom}
    for j := 1; j < n; j++ {
        row := make([]int, n)
        for i := 0; i < n-1; i++ {
            row[i] = x[j-1][i] ^ x[j-1][i+1]
        }
        row[n-1] = right[j-1]
        x = append(x, row)
    }
    return x
}
```

Nếu các bit đầu vào là độc lập và cân đối, thì hình vuông có đúng phân phối mà $\mu$ cho. Lý do là các bit của $x$ tại các vị trí $(i, 0)$ và $(n - 1, j)$ là độc lập và cân đối (@exr:flr-ledrappier-patterns). Ta đã vẽ @fig:flr-ledrappier theo cách này. Một phép kiểm tra xét các tam giác có cạnh $1, 2, 4, \dots, 64$ trong một hình vuông cạnh $65$.

::: check chk:flr-computing
1. Thực hiện bằng tay các bước của thuật toán thứ nhất cho nhóm người thắp đèn với $n \le 1$, và kiểm tra các số $1$, $4$ và $10$ của bảng.
2. Vì sao thuật toán thứ nhất cần có nghịch đảo của mỗi phần tử sinh trong danh sách?
:::
