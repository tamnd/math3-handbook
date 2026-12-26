---
title: "Các môđun bất khả quy"
source: content/A9-lie-algebras/02-sl2-representations/03-sltw-irreducible.md
source_hash: "0a99cfbf"
translator: agent
reviewed_by: ""
---

## Các môđun V(m)

::: definition def:sltw-irreducible-module (Môđun $V(m)$) {lean="none: Mathlib has no explicit module V(m) of sl2 with its standard basis"}
Với một số nguyên $m \ge 0$, $V(m)$ là môđun các đa thức thuần nhất bậc $m$ theo $x$ và $y$ trên $\mathbb{C}$, với các toán tử @eq:sltw-operators. Cơ sở chuẩn của nó là
$$ v_i = \frac{1}{i!} f^i x^m = \binom{m}{i} x^{m-i} y^i, \qquad i = 0, 1, \dots, m . $$ {#eq:sltw-standard-basis}
:::

Đẳng thức thứ hai đúng vì $f^i x^m = m(m - 1) \cdots (m - i + 1)\, x^{m-i}y^i$. Các hệ số nhị thức khác $0$, nên các $v_i$ tạo thành một cơ sở, và $\dim V(m) = m + 1$. @fig:sltw-ladder cho thấy tác động trên cơ sở này với $m = 4$.

::: figure fig:sltw-ladder {fig=a9-sltw-ladder width=0.95}
Môđun $V(4)$ trên cơ sở chuẩn của nó, với các trọng $4, 2, 0, -2, -4$ ở bên dưới. Các hệ số của $f$, trên các mũi tên sang phải, là $1, 2, 3, 4$. Các hệ số của $e$, trên các mũi tên sang trái, là $4, 3, 2, 1$.
:::

## Phân loại

::: theorem thm:sltw-classification (Các môđun bất khả quy của $\mathfrak{sl}_2$ trên các số phức) {lean="none: thư viện này chỉ có việc trọng là một số tự nhiên, chưa có phân loại các môđun bất khả quy"}
1. Cho $V$ là một môđun trên $\mathfrak{sl}_2(\mathbb{C})$ với một vectơ nguyên thủy $v_0$ có trọng $\lambda$. Đặt $v_{-1} = 0$ và $v_i = f^iv_0/i!$ với $i \ge 0$. Khi đó với mọi $i \ge 0$
$$ h v_i = (\lambda - 2i) v_i, \qquad f v_i = (i + 1) v_{i+1}, \qquad e v_i = (\lambda - i + 1) v_{i-1} . $$ {#eq:sltw-action}
2. Nếu thêm vào đó $\dim V$ hữu hạn, thì $\lambda$ là một số nguyên $m \ge 0$. Các vectơ $v_0, \dots, v_m$ độc lập tuyến tính, $v_i = 0$ với $i > m$, và không gian sinh bởi $v_0, \dots, v_m$ là một môđun con bất khả quy của $V$.
3. Với mỗi $m \ge 0$ môđun $V(m)$ là bất khả quy, và mọi môđun bất khả quy có số chiều $m + 1$ trên $\mathfrak{sl}_2$ đẳng cấu với $V(m)$.
:::

::: proof
Với phần 1, quy tắc thứ nhất của @lem:sltw-commutation cho $hf^iv_0 = f^i(h - 2i)v_0 = (\lambda - 2i)f^iv_0$. Công thức cho $f$ chính là định nghĩa: $fv_i = f^{i+1}v_0/i! = (i + 1)v_{i+1}$. Với $i \ge 1$, @eq:sltw-ef-primitive cho $ev_i = i(\lambda - i + 1)f^{i-1}v_0/i! = (\lambda - i + 1)v_{i-1}$, và $ev_0 = 0$.

Với phần 2, các vectơ $v_i$ khác $0$ có các trọng $\lambda - 2i$ khác nhau, nên chúng độc lập tuyến tính. Vậy chỉ có hữu hạn vectơ trong số đó khác $0$. Nếu $v_i = 0$, thì $v_{i+1} = 0$ theo công thức cho $f$. Vậy có một $m \ge 0$ với $v_0, \dots, v_m$ đều khác không và $v_i = 0$ với $i > m$. Công thức cho $e$ với $i = m + 1$ trở thành $0 = ev_{m+1} = (\lambda - m)v_m$, và $v_m \ne 0$, nên $\lambda = m$. Theo @eq:sltw-action không gian $U$ sinh bởi $v_0, \dots, v_m$ là một môđun con.

Cho $W \ne 0$ là một môđun con của $U$, và lấy $w = a_0v_0 + \dots + a_Nv_N$ trong $W$ với $a_N \ne 0$ và $N \le m$. Áp dụng $e$ lên nó $N$ lần. Các số hạng với $i < N$ trở thành $0$, và
$$ e^Nw = a_N\, m(m - 1) \cdots (m - N + 1)\, v_0 . $$ {#eq:sltw-climb}
Hệ số này khác $0$, vì $N \le m$. Vậy $v_0 \in W$. Khi đó $v_i = f^iv_0/i! \in W$ với mọi $i$, và $W = U$. Vậy $U$ là bất khả quy.

Với phần 3, $x^m$ là một vectơ nguyên thủy có trọng $m$ trong $V(m)$, và các vectơ mà phần 1 dựng từ nó là cơ sở chuẩn @eq:sltw-standard-basis. Chúng sinh ra $V(m)$, nên $V(m)$ là bất khả quy theo phần 2. Cho $V$ là một môđun bất khả quy bất kỳ có số chiều $m + 1$. Theo @prop:sltw-primitive-exists nó có một vectơ nguyên thủy $v_0$, và theo phần 2 trọng của vectơ này là một số nguyên $n \ge 0$ và $v_0, \dots, v_n$ sinh ra một môđun con bất khả quy. Vì $V$ là bất khả quy, môđun con này là $V$. Vậy $n = m$. Ánh xạ tuyến tính $V \to V(m)$ đưa $v_i$ đến vectơ cơ sở chuẩn thứ $i$ là một song ánh, và nó giao hoán với $e$, $h$ và $f$, vì cả hai bên tuân theo @eq:sltw-action với $\lambda = m$. Vậy nó là một đẳng cấu.
:::

Vậy mọi vectơ nguyên thủy có trọng $m$ trong một môđun hữu hạn chiều bất kỳ sinh ra một bản sao của $V(m)$. Các trọng của bản sao đó là $m, m - 2, \dots, -m$, mỗi trọng có không gian trọng số chiều $1$. Môđun con mà $v_0$ sinh ra được gọi là [dây]{.idx} của $v_0$.

::: example ex:sltw-v2-v4 (Các ma trận cho V(2) và V(4))
Trong $V(2)$ cơ sở chuẩn là $v_0 = x^2$, $v_1 = 2xy$, $v_2 = y^2$. Theo @eq:sltw-action các toán tử có các ma trận
$$ e = \begin{bmatrix} 0 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}, \qquad h = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & -2 \end{bmatrix}, \qquad f = \begin{bmatrix} 0 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix} . $$
Ở đây $ef = \operatorname{diag}(2, 2, 0)$ và $fe = \operatorname{diag}(0, 2, 2)$, nên $ef - fe = h$.

Trong $V(4)$, @eq:sltw-action làm cho $ef$ là vô hướng $(i + 1)(4 - i)$ trên $v_i$, và $fe$ là vô hướng $i(5 - i)$. Các giá trị là $4, 6, 6, 4, 0$ và $0, 4, 6, 6, 4$. Các hiệu $4, 2, 0, -2, -4$ của chúng là các trọng.
:::

::: algorithm alg:sltw-matrices (Các ma trận của e, h và f trên V(m))
Đầu vào: một số nguyên $m \ge 0$. Đầu ra: các ma trận của $e$, $h$, $f$ trên $V(m)$ trong cơ sở chuẩn $v_0, \dots, v_m$, với các phần tử nguyên.

1. bắt đầu với ba ma trận không cỡ $m + 1$, có các hàng và các cột đánh số từ $0$ đến $m$.
2. với $i = 0, \dots, m$, đặt $m - 2i$ vào vị trí $(i, i)$ của $h$.
3. với $i = 1, \dots, m$, đặt $m - i + 1$ vào vị trí $(i - 1, i)$ của $e$, và $i$ vào vị trí $(i, i - 1)$ của $f$.
:::

```go file=examples/A9/sl2/sl2.go region=matrices
for i := 0; i <= m; i++ {
    h[i][i].SetInt64(int64(m - 2*i))
    if i > 0 {
        e[i-1][i].SetInt64(int64(m - i + 1)) // e v_i = (m-i+1) v_(i-1)
        f[i][i-1].SetInt64(int64(i))         // f v_(i-1) = i v_i
    }
}
```

Các phép thử của gói kiểm tra $[e, f] = h$, $[h, e] = 2e$ và $[h, f] = -2f$ trên $V(m)$ với $m \le 10$.

Vậy các trị riêng của $h$ trên một môđun bất khả quy là các số nguyên, dù không có gì trong định nghĩa của một môđun đòi hỏi điều này. Ngoài ra, số chiều xác định một môđun bất khả quy. Môđun phụ hợp của $\mathfrak{sl}_2$ là bất khả quy, vì $\mathfrak{sl}_2$ đơn (@thm:lalg-sl2-simple), và nó có số chiều $3$, nên nó là $V(2)$. @exr:sltw-adjoint tìm cơ sở chuẩn trong nó.

::: check chk:sltw-irreducible
1. Viết các ma trận của $e$ và $f$ trên $V(1)$, và so sánh chúng với @eq:lalg-efh.
2. Một môđun bất khả quy hữu hạn chiều có thể đồng thời có các trọng $3$ và $2$ không?
3. Một môđun hữu hạn chiều có một vectơ nguyên thủy có trọng $6$. Bạn nói được gì về số chiều của nó?
:::
