---
title: "Tính toán"
source: content/F9-forcing/09-martins-axiom/09-itma-computing.md
source_hash: "e1fd5e48"
translator: agent
reviewed_by: ""
---

Các bộ lọc của chương này là vô hạn. Nhưng hai công cụ của chương là những hàm trên các số tự nhiên mà một chương trình có thể tính: sổ phân lượt và họ hầu rời nhau. Các chương trình nằm trong `examples/F9/martin`.

## Một hàm phân lượt trên các cặp số

Một nhiệm vụ $(\beta, \gamma)$ xuất hiện ở bước $\beta$ và có số thứ tự $\gamma$ ở đó. Với $\kappa = \omega$, ta có thể đi qua các nhiệm vụ dọc theo các cạnh của những hình vuông lớn dần. Đoạn đường ứng với một số $m$ đi qua mọi nhiệm vụ với $\max(\beta, \gamma) = m$. Đoạn đường này bắt đầu ở $(0, m)$, đi đến $(m, m)$, rồi từ đó đến $(m, 0)$. Trước đoạn đường này là $m^2$ nhiệm vụ của hình vuông nhỏ hơn.

::: algorithm alg:itma-bookkeeping (Sổ phân lượt trên ω × ω)
Đầu vào: một lượt $t \in \omega$. Đầu ra: nhiệm vụ $\pi(t) = (\beta, \gamma)$.

1. Cho $m$ là số lớn nhất với $m^2 \le t$, và đặt $j = t - m^2$. Vậy $0 \le j \le 2m$.
2. Nếu $j \le m$, trả về $(j, m)$.
3. Nếu $j > m$, trả về $(m, 2m - j)$.
:::

*Vì sao thuật toán đúng.* Với $m$ cố định, các giá trị $j = 0, \dots, m$ cho $(0, m), \dots, (m, m)$, và các giá trị $j = m + 1, \dots, 2m$ cho $(m, m - 1), \dots, (m, 0)$. Vậy mỗi nhiệm vụ với $\max(\beta, \gamma) = m$ xuất hiện đúng một lần, và $\pi$ là một song ánh từ $\omega$ lên $\omega \times \omega$. Lượt của $(\beta, \gamma)$ là
$$ t = \begin{cases} \gamma^2 + \beta & \text{nếu } \beta \le \gamma, \\ \beta^2 + 2 \beta - \gamma & \text{nếu } \beta > \gamma . \end{cases} $$ {#eq:itma-turn}
Trong cả hai trường hợp, ta có $\beta \le \beta^2 \le t$ hoặc $\beta \le \gamma^2 + \beta = t$. Vậy không có nhiệm vụ nào được xử lý trước khi nó xuất hiện, và $\pi$ có hai tính chất của @lem:itma-bookkeeping.

```go file=examples/F9/martin/martin.go region=task
// Task returns the task (beta, gamma) that is treated at turn t. The number t is at least 0.
func Task(t int) (beta, gamma int) {
    m := root(t)
    j := t - m*m
    if j <= m {
        return j, m
    }
    return m, 2*m - j
}

// Turn returns the turn at which the task (beta, gamma) is treated.
func Turn(beta, gamma int) int {
    if m := gamma; beta <= m {
        return m*m + beta
    }
    m := beta
    return m*m + 2*m - gamma
}
```

::: example ex:itma-turns (25 lượt đầu tiên)
Những lượt đầu tiên xử lý $(0, 0)$, rồi $(0, 1), (1, 1), (1, 0)$, rồi $(0, 2), (1, 2), (2, 2), (2, 1), (2, 0)$. Bảng dưới đây cho lượt của mỗi nhiệm vụ với $\beta, \gamma \le 4$.

| | $\gamma = 0$ | $1$ | $2$ | $3$ | $4$ |
|---|---:|---:|---:|---:|---:|
| $\beta = 0$ | 0 | 1 | 4 | 9 | 16 |
| $\beta = 1$ | 3 | 2 | 5 | 10 | 17 |
| $\beta = 2$ | 8 | 7 | 6 | 11 | 18 |
| $\beta = 3$ | 15 | 14 | 13 | 12 | 19 |
| $\beta = 4$ | 24 | 23 | 22 | 21 | 20 |

Nhiệm vụ $(4, 0)$ xuất hiện ở bước $4$ và được xử lý ở lượt $24$. Nhiệm vụ này chờ $20$ bước. Không nhiệm vụ nào khác của hình vuông này chờ lâu hơn.
:::

## Các nhánh như những tập số

Trong @lem:itma-branches, các tập hầu rời nhau là những tập con của tập đếm được $2^{<\omega}$. Ta đánh số các đỉnh theo từng tầng: gốc là $0$, và đỉnh $a$ có các đỉnh kế tiếp trực tiếp $2a + 1$ (ứng với số hạng $0$) và $2a + 2$ (ứng với số hạng $1$). Khi đó một nhánh là một tập số tự nhiên:
$$ \begin{aligned} 00000\dots &: \ 0, 1, 3, 7, 15, 31, \dots \\ 11111\dots &: \ 0, 2, 6, 14, 30, 62, \dots \\ 01010\dots &: \ 0, 1, 4, 9, 20, 41, \dots \end{aligned} $$ {#eq:itma-branch-numbers}
Tập $X$ của @ex:itma-ones là tập các số chẵn khác $0$.

Có $16$ dãy có độ dài $4$, nên có $120$ cặp nhánh hữu hạn. Nếu chỗ khác nhau đầu tiên là $k$, thì hai nhánh có $k + 1$ đỉnh chung. Có $2^k$ phần đầu chung, và ở mỗi bên, phần còn lại có $3 - k$ chỗ tự do. Vậy có
$$ 2^k \cdot 2^{3 - k} \cdot 2^{3 - k} = 2^{6 - k} $$
cặp như vậy: $64$, $32$, $16$ và $8$ cặp với $k = 0, 1, 2, 3$. Chương trình cũng đếm được các số này. Vậy phần lớn các cặp tách nhau sớm, và một số cặp đi chung với nhau lâu tùy ý. Không có số nào chặn được mọi giao của họ này, mặc dù mỗi giao là hữu hạn.

::: check chk:itma-computing
1. Nhiệm vụ nào được xử lý ở lượt $30$? Nhiệm vụ $(5, 2)$ được xử lý ở lượt nào?
2. Một người bạn dùng đường đi theo các đường chéo $\beta + \gamma = 0, 1, 2, \dots$, từ $(0, d)$ đến $(d, 0)$. Có phải mỗi nhiệm vụ được xử lý sau khi nó xuất hiện không?
3. Nhánh nào chứa đỉnh có số $11$, và đỉnh tiếp theo trên nhánh đi tiếp bằng các số không là đỉnh nào?
:::
