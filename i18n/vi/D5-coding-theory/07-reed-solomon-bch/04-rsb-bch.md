---
title: "Mã BCH"
source: content/D5-coding-theory/07-reed-solomon-bch/04-rsb-bch.md
source_hash: "1029a279"
translator: agent
reviewed_by: ""
---

Chứng minh trong Mục 7.3 đã dùng một dãy các không điểm liên tiếp. Một dãy không điểm như vậy cho một khoảng cách với mọi mã cyclic, trên mọi trường.

## Một cận từ các không điểm liên tiếp

::: theorem thm:rsb-bch-bound (Cận BCH)
Cho $\gcd(n, q) = 1$, và cho $\alpha$ là một phần tử cấp $n$ trong một mở rộng của $\mathbb{F}_q$. Cho $C \ne \{0\}$ là một mã cyclic độ dài $n$ trên $\mathbb{F}_q$ với tập xác định $T$ đối với $\alpha$. Nếu $T$ chứa $\delta - 1$ số mũ liên tiếp
$$ b, \ b + 1, \ \dots, \ b + \delta - 2 \pmod n $$
với một $b \in \mathbb{Z}$ và một $\delta$ nào đó thỏa $2 \le \delta \le n$, thì khoảng cách tối thiểu của $C$ ít nhất là $\delta$.
:::

::: lean thm:rsb-bch-bound
:::

Đây là **cận BCH**. Dãy số mũ có thể đi qua chỗ từ $n - 1$ sang 0.

::: proof
Giả sử một từ mã $c \ne 0$ có trọng số $w \le \delta - 1$, với các chữ cái khác không ở các vị trí $i_1, \dots, i_w$. Đặt $X_r = \alpha^{i_r}$. Các phần tử này phân biệt và khác không. Theo @thm:cycc-zeros, $c(\alpha^{b+s}) = 0$ với $0 \le s \le \delta - 2$. Ta dùng $w$ phương trình đầu tiên trong số đó:
$$ \sum_{r=1}^{w} c_{i_r} X_r^b \, X_r^s = 0 \qquad (s = 0, 1, \dots, w - 1) . $$ {#eq:rsb-bch-system}
Đây là một hệ tuyến tính cho các số $c_{i_r} X_r^b$, và ma trận của nó là một ma trận Vandermonde. Theo @prop:rsb-vandermonde, ma trận này khả nghịch. Vậy $c_{i_r} X_r^b = 0$ và $c_{i_r} = 0$ với mọi $r$, mâu thuẫn.
:::

::: example ex:rsb-golay-bound (Mã Golay)
Mã Golay cyclic của @prop:cycc-golay-cyclic có tập xác định $T = \{1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18\}$ modulo 23. Dãy $1, 2, 3, 4$ cho $d \ge 5$, như Chương 6 đã hứa. Giá trị đúng là 7, và cận căn bậc hai (@thm:cycc-square-root) chứng minh được $d \ge 7$. Vậy dãy dài nhất không phải lúc nào cũng cho khoảng cách.
:::

## Mã với một khoảng cách thiết kế

Bây giờ ta bắt đầu từ dãy số mũ. Tập xác định nhỏ nhất chứa dãy đó cho mã lớn nhất.

::: definition def:rsb-bch (Mã BCH)
Cho $\gcd(n, q) = 1$, cho $\alpha$ có cấp $n$ trong một mở rộng của $\mathbb{F}_q$, và cho $2 \le \delta \le n$ và $b \in \mathbb{Z}$. **Mã BCH** độ dài $n$ trên $\mathbb{F}_q$ với **khoảng cách thiết kế** $\delta$ và số mũ đầu $b$ là mã cyclic có tập xác định
$$ T = K_b \cup K_{b+1} \cup \dots \cup K_{b + \delta - 2} . $$ {#eq:rsb-bch-set}
Ở đây $K_s$ là lớp kề chia đường tròn của $q$ modulo $n$ chứa $s$.
:::

::: lean def:rsb-bch
:::

Nếu ta không nêu số mũ đầu thì $b = 1$. Trong trường hợp đó $0 \notin T$, vì một lớp kề chỉ chứa 0 khi nó là $\{0\}$. Vậy mã chứa từ $11 \cdots 1$ và khác $\{0\}$. Khoảng cách thiết kế thuộc về cách dựng chứ không thuộc về mã. Hai giá trị của $\delta$ có thể cho cùng một mã, và khoảng cách tối thiểu có thể lớn hơn $\delta$. Cận chỉ nói rằng $d \ge \delta$.

Với $q - 1 = n$, các lớp kề chỉ có một phần tử. Khi đó, nếu $q \ge 3$ thì theo @thm:rsb-cyclic-rs, mã BCH với khoảng cách thiết kế $\delta$ là $\operatorname{RS}_q[n, n - \delta + 1]$.

::: proposition prop:rsb-bch-dimension (Số chiều của một mã BCH) {lean="none: dựa trên thm:cycc-zeros"}
Cho $m$ là cấp của $q$ modulo $n$. Một mã BCH với khoảng cách thiết kế $\delta$ có số chiều ít nhất là $n - m(\delta - 1)$. Với $q = 2$, $b = 1$ và $\delta = 2t + 1 \le n$, số chiều ít nhất là $n - mt$.
:::

::: proof
Số chiều bằng $n - |T|$ theo @thm:cycc-zeros, và mỗi lớp kề có nhiều nhất $m$ phần tử (@prop:ffc-coset-degree). Điều này cho khẳng định thứ nhất. Với $q = 2$, ta có $K_{2i} = K_i$. Vậy các số mũ chẵn không thêm gì, và $T = K_1 \cup K_3 \cup \dots \cup K_{2t-1}$ là hợp của $t$ lớp kề.
:::

Nếu cận này âm hoặc bằng 0 thì nó không nói gì.

::: algorithm alg:rsb-bch (Đa thức sinh của một mã BCH)
1. đầu vào: $q$, một phần tử $\alpha$ cấp $n$, số mũ đầu $b$ và khoảng cách thiết kế $\delta$
2. $T \leftarrow \varnothing$ và $g \leftarrow 1$
3. với $i = b, b + 1, \dots, b + \delta - 2$, nếu $i \bmod n \notin T$:
4. $g \leftarrow g \, M_i$, với $M_i$ là đa thức tối tiểu của $\alpha^i$ trên $\mathbb{F}_q$
5. $T \leftarrow T \cup K_i$
6. trả về $T$ và $g$
:::

Trong chương trình, trường chứa $\alpha$, và `MinPoly` là hàm của Chương 5.

```go file=examples/D5/rs/rs.go region=bch
g = gf.Poly{1}
for i := b; i <= b+delta-2; i++ {
    s := i % n
    if slices.Contains(zeros, s) {
        continue // a conjugate of an earlier zero
    }
    g = f.PolyMul(g, f.MinPoly(f.Pow(alpha, s), q))
    for j := s; !slices.Contains(zeros, j); j = j * q % n {
        zeros = append(zeros, j)
    }
}
```

## Độ dài 15 và 31

Lấy $q = 2$ và $n = 15$, với $\alpha \in \mathbb{F}_{16}$ từ @ex:ffld-f16. Các lớp kề là $K_1 = \{1, 2, 4, 8\}$, $K_3 = \{3, 6, 9, 12\}$, $K_5 = \{5, 10\}$ và $K_7 = \{7, 11, 13, 14\}$, cùng với $K_0 = \{0\}$. @fig:rsb-bch cho thấy ba hợp của các lớp kề này.

::: figure fig:rsb-bch {fig=d5-rsb-bch width=1}
Tập xác định của các mã BCH nhị phân độ dài 15 với $\delta = 3$, $5$ và $7$. Các điểm tô đặc là các số mũ thuộc $T$. Cung đánh dấu dãy $1, \dots, \delta - 1$ mà cách dựng đòi hỏi.
:::

::: example ex:rsb-fifteen (Ba mã độ dài 15)
Với $\delta = 3$, ta cần các số mũ 1 và 2. Chúng nằm trong $K_1$, nên số chiều là $15 - 4 = 11$, và mệnh đề tiếp theo cho thấy đây là một mã Hamming. Với $\delta = 5$, ta cần các số mũ từ 1 đến 4. Chúng nằm trong $K_1 \cup K_3$, nên số chiều là $15 - 8 = 7$. Chương trình tìm được
$$ g = 1 + x^4 + x^6 + x^7 + x^8 . $$
Cận cho $d \ge 5$, và $g$ là một từ mã trọng số 5. Vậy đây là một mã $[15, 7, 5]$. Với $\delta = 7$, ta thêm $K_5$. Số chiều là 5, và $g = 1 + x + x^2 + x^4 + x^5 + x^8 + x^{10}$ có trọng số 7. Vậy đây là một mã $[15, 5, 7]$. Với độ dài 15 và $d = 5$, cận Hamming cho phép nhiều nhất 270 từ, còn mã thứ nhất có 128 từ.
:::

::: proposition prop:rsb-hamming-bch (Mã Hamming là mã BCH) {lean="none: dựa trên prop:cycc-hamming-cyclic"}
Cho $m \ge 2$ và $n = 2^m - 1$, và cho $\alpha$ sinh ra $\mathbb{F}_{2^m}^\times$. Mã BCH nhị phân độ dài $n$ với khoảng cách thiết kế 3 tương đương với $\operatorname{Ham}(m, 2)$.
:::

::: proof
Tập xác định là $K_1 \cup K_2 = K_1$. Đây là mã của @prop:cycc-hamming-cyclic.
:::

Bảng sau liệt kê các mã BCH nhị phân độ dài 31 với $\delta = 2t + 1$ lẻ. Một $\delta$ chẵn cho cùng mã với $\delta + 1$, vì số mũ mới $\delta$ nằm trong $K_{\delta/2}$. Chương trình tìm khoảng cách tối thiểu đúng $d$ bằng cách duyệt qua mọi từ mã, nhiều nhất là $2^{26}$ từ.

| $\delta$ | $k$ | $n - mt$ | $d$ |
| --- | --- | --- | --- |
| 3 | 26 | 26 | 3 |
| 5 | 21 | 21 | 5 |
| 7 | 16 | 16 | 7 |
| 9 | 11 | 11 | 11 |
| 11 | 11 | 6 | 11 |
| 13 | 6 | 1 | 15 |
| 15 | 6 | $-4$ | 15 |
| 17 đến 31 | 1 | âm | 31 |

Với $\delta = 9$, các số mũ là 1 đến 8. Lớp kề $K_5 = \{5, 10, 20, 9, 18\}$ còn chứa 9 và 10, nên dãy có độ dài 10. Mã này trùng với mã ứng với $\delta = 11$. Với $\delta = 5$, ta được mã $[31, 21, 5]$, mã này sửa được hai lỗi với 10 bit kiểm tra.

::: check chk:rsb-bch
1. Một mã cyclic nhị phân độ dài 15 có tập xác định $\{0\} \cup K_1$. Cận BCH cho khoảng cách nào?
2. Tìm số chiều của mã BCH nhị phân độ dài 63 với $\delta = 5$. Lớp kề $K_3$ modulo 63 có 6 phần tử.
3. Vì sao @thm:rsb-bch-bound cần $C \ne \{0\}$? Với mã cyclic nào thì $T$ chứa một dãy $n$ số mũ?
:::
