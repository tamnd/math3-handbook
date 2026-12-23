---
title: "Thuật toán Euclid của Sugiyama"
source: content/D5-coding-theory/08-berlekamp-welch/05-bwd-sugiyama.md
source_hash: "3ff0ad81"
translator: agent
reviewed_by: ""
---

Thuật toán Euclid cho $a$ và $b$ sinh ra các đa thức $r_i$ và $t_i$ có bậc nhỏ với $r_i \equiv t_i b \pmod a$ (@prop:ffc-euclid-degrees). Với $a = x^{2t}$ và $b = S$, đây là một nghiệm của phương trình khóa, một khi các bậc đủ nhỏ.

::: proposition prop:bwd-sugiyama-unique (Mọi nghiệm của phương trình khóa) {lean="none: rests on thm:bwd-key-equation"}
Cho $w \le t$. Các nghiệm của phương trình khóa @eq:bwd-key là các cặp
$$ (A, B) = (h\Lambda, h\Omega) , \qquad h \in \mathbb{F}_q[x] , \quad h \ne 0 , \quad \deg h \le t - w . $$
Vậy các nghiệm có $\deg A$ nhỏ nhất là các bội hằng của $(\Lambda, \Omega)$.
:::

::: proof
Các cặp này là nghiệm, vì $\deg(h\Lambda) \le t$ và $\deg(h\Omega) < t$. Ngược lại, cho $(A, B)$ là một nghiệm. Khi đó $A\Omega \equiv A \Lambda S \equiv \Lambda B \pmod{x^{2t}}$. Cả $A\Omega$ và $\Lambda B$ đều có bậc nhỏ hơn $t + w \le 2t$, nên $A\Omega = \Lambda B$. Theo @thm:bwd-key-equation, $\Lambda$ và $\Omega$ nguyên tố cùng nhau, nên $\Lambda$ là ước của $A$. Viết $A = h\Lambda$. Khi đó $B = h\Omega$, và $\deg h = \deg A - w \le t - w$.
:::

::: theorem thm:bwd-sugiyama (Sugiyama, Kasahara, Hirasawa và Namekawa) {lean="none: rests on prop:ffc-euclid-degrees"}
Cho $w \le t$ và $S \ne 0$. Chạy thuật toán Euclid @eq:ffc-euclid với $r_0 = x^{2t}$ và $r_1 = S$, và dừng tại chỉ số $i$ đầu tiên có $\deg r_i < t$. Khi đó $t_i = h\Lambda$ và $r_i = h\Omega$ với một hằng số $h \ne 0$.
:::

::: proof
Các bậc giảm dần từ $2t$, và số dư cuối cùng là 0, nên chỉ số $i$ tồn tại và $i \ge 1$. Theo cách chọn $i$, ta có $\deg r_{i-1} \ge t$. Vì $\deg S < 2t$, @prop:ffc-euclid-degrees cho $\deg t_i = 2t - \deg r_{i-1} \le t$ và $t_i \ne 0$. Từ $r_i = s_i x^{2t} + t_i S$, ta được $t_i S \equiv r_i \pmod{x^{2t}}$. Vậy $(t_i, r_i)$ là một nghiệm của phương trình khóa, và theo @prop:bwd-sugiyama-unique, $t_i = h\Lambda$ và $r_i = h\Omega$ với một $h \ne 0$ nào đó.

Còn phải chứng tỏ rằng $h$ là hằng số. Ta có $s_i x^{2t} = r_i - t_i S = h(\Omega - \Lambda S)$. Đa thức $\Omega - \Lambda S$ chia hết cho $x^{2t}$, nên $h$ là ước của $s_i$. Nó cũng là ước của $t_i$. Theo @eq:ffc-euclid, đa thức $s_i t_{i-1} - s_{i-1} t_i$ chỉ đổi dấu từ bước này sang bước sau. Với $i = 1$, nó bằng $-1$. Vậy $s_i$ và $t_i$ không có nhân tử chung bậc dương, và $h$ là hằng số.
:::

Nếu $S = 0$ và $w \le t$ thì $w = 0$ theo @thm:bwd-pgz, và chương trình trả về $(1, 0)$. @fig:bwd-euclid cho thấy một lần chạy.

::: figure fig:bwd-euclid {fig=d5-bwd-euclid width=0.95}
Thuật toán Euclid cho một từ của $\operatorname{RS}_{32}[31, 15]$ với $t = 8$ và 6 lỗi. Các thanh đậm là bậc của các số dư $r_i$, còn các thanh nhạt là bậc của các $t_i$. Thuật toán dừng tại số dư đầu tiên nằm dưới đường thẳng ở mức 8. Tại đó, $\deg t_i = 6$ chính là số lỗi.
:::

::: algorithm alg:bwd-sugiyama (Đa thức định vị và đa thức tính giá trị bằng thuật toán Euclid)
1. đầu vào: $S \ne 0$, với $\deg S < 2t$
2. $(r, u) \leftarrow (x^{2t}, 0)$ và $(r', u') \leftarrow (S, 1)$
3. trong khi $\deg r' \ge t$: chia $r = Q r' + \rho$, và thay $(r, u), (r', u')$ bằng $(r', u'), (\rho, u - Q u')$
4. đầu ra: $\Lambda = u'$ và $\Omega = r'$, đúng sai khác một nhân tử hằng chung
:::

Trong chương trình, một đa thức là danh sách các hệ số của nó, và `t0`, `t1` thay cho $u$, $u'$.

```go file=examples/D5/rsdecode/rsdecode.go region=sugiyama
r0, r1 := append(make([]int, 2*t), 1), trim(s) // x^(2t) and S(x)
t0, t1 := []int(nil), []int{1}
for len(r1) > t { // the degree of r1 is at least t
    quo, rem := c.divMod(r0, r1)
    r0, r1 = r1, rem
    t0, t1 = t1, c.subMul(t0, quo, t1)
}
```

::: example ex:bwd-sugiyama (Ví dụ xuyên suốt)
Với $S = 1 + x + 2x^2 + 2x^3$ trên $\mathbb{F}_7$ và $t = 2$, các hàng là

| $i$ | $r_i$ | $t_i$ |
| --- | --- | --- |
| 0 | $x^4$ | $0$ |
| 1 | $2x^3 + 2x^2 + x + 1$ | $1$ |
| 2 | $4x^2 + 4$ | $3x + 4$ |
| 3 | $6x + 6$ | $2x^2 + 6$ |

Thuật toán dừng tại $i = 3$. Ta có $t_3 = 6(1 + 5x^2) = 6\Lambda$ và $r_3 = 6(1 + x) = 6\Omega$.
:::

Một bước với thương $Q$ tốn $O(t (1 + \deg Q))$ phép toán. Bậc của các thương cộng lại bằng $\deg t_i \le t$, theo chứng minh của @prop:ffc-euclid-degrees. Vậy thuật toán cần $O(t^2)$ phép toán.

::: check chk:bwd-sugiyama
1. Cho $w \le t$. Trong một lần chạy với $t = 5$, bậc của $r_0, r_1, \dots$ là $10, 9, 8, 7, 2$. Có bao nhiêu lỗi?
2. Thuật toán dừng tại số dư đầu tiên có bậc nhỏ hơn $t$. Điều gì hỏng nếu ta đi thêm một bước?
:::
