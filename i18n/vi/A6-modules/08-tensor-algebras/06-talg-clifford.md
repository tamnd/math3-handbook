---
title: Đại số Clifford
source: content/A6-modules/08-tensor-algebras/06-talg-clifford.md
source_hash: "4f317267"
translator: agent
reviewed_by: ""
---

## Bình phương bằng một dạng

Clifford đặt $v^2$ bằng một số phụ thuộc vào $v$ [@clifford1878]. Trong mục này, $V$ là một không gian vectơ có số chiều $n$ trên một trường $F$, với một dạng toàn phương $q$ (@def:form-quadratic-field) và $B_q(u, v) = q(u + v) - q(u) - q(v)$.

::: definition def:talg-clifford-algebra (Đại số Clifford)
**Đại số Clifford** của $(V, q)$ là $\operatorname{Cl}(V, q) = T(V)/J_q$, trong đó $J_q$ là iđêan sinh bởi các $v \otimes v - q(v) \cdot 1$ với $v \in V$. Vậy $v^2 = q(v)$ trong $\operatorname{Cl}(V, q)$.
:::

::: lean def:talg-clifford-algebra
:::

Khai triển $(u + v)^2 = q(u + v)$ để được quy tắc
$$ uv + vu = B_q(u, v) \qquad (u, v \in V) . $$ {#eq:talg-clifford-rule}
Với $q = 0$ ta được $\Lambda(V)$. Với $q \neq 0$, các phần tử sinh của $J_q$ không thuần nhất, nên $\operatorname{Cl}(V, q)$ không có phân bậc theo bậc. Theo @thm:talg-universal, một ánh xạ tuyến tính $f: V \to A$ vào một $F$-đại số với $f(v)^2 = q(v) \cdot 1$ mở rộng được thành đúng một đồng cấu $\operatorname{Cl}(V, q) \to A$. Với $V = \mathbb{R}$ và $q(x) = -x^2$, ta có $J_q = (x^2 + 1)$ trong $T(\mathbb{R}) = \mathbb{R}[x]$, nên $\operatorname{Cl}(\mathbb{R}, -x^2) \cong \mathbb{C}$ (@ex:rquo-reals-mod-x2).

## Các quaternion

::: proposition prop:talg-clifford-quaternions (Các quaternion như một đại số Clifford)
Cho $q(x, y) = -x^2 - y^2$ trên $\mathbb{R}^2$. Ánh xạ $e_1 \mapsto i$, $e_2 \mapsto j$ mở rộng thành một đẳng cấu $\operatorname{Cl}(\mathbb{R}^2, q) \cong \mathbb{H}$, với $e_1 e_2 \mapsto k$.
:::

::: proof
Ở đây $e_1^2 = e_2^2 = -1$ và $B_q(e_1, e_2) = q(1, 1) + 2 = 0$, nên $e_2 e_1 = -e_1 e_2$. Vậy $1$, $e_1$, $e_2$, $e_1 e_2$ sinh ra đại số, và số chiều không quá $4$.

Đặt $f(a, b) = ai + bj \in \mathbb{H}$. Theo @eq:rng-hamilton-rules,
$$ f(a, b)^2 = a^2 i^2 + ab(ij + ji) + b^2 j^2 = -a^2 - b^2 = q(a, b) . $$
Vậy $f$ mở rộng thành $\Phi: \operatorname{Cl}(\mathbb{R}^2, q) \to \mathbb{H}$, với $\Phi(e_1 e_2) = k$. Nó là toàn ánh lên $\mathbb{H}$, có số chiều $4$, nên nó là một đẳng cấu.
:::

::: lean prop:talg-clifford-quaternions
:::

@fig:talg-clifford so sánh hai bảng. Bảng bên trái không dùng quy tắc nào của Hamilton: chẳng hạn $(e_1 e_2)^2 = -e_1 e_1 e_2 e_2 = -1$.

::: figure fig:talg-clifford {fig=a6-talg-clifford width=0.95}
(a) Các tích trong $\operatorname{Cl}(\mathbb{R}^2, -x^2 - y^2)$, hàng nhân cột, với $e_{12} = e_1 e_2$. (b) Các tích trong $\mathbb{H}$. Hai bảng tương ứng với nhau qua $e_1 \mapsto i$, $e_2 \mapsto j$.
:::

## Số chiều

Cho $e_1, \dots, e_n$ là một cơ sở trực giao, với $B_q(e_i, e_j) = 0$ khi $i \neq j$, và đặt $a_i = q(e_i)$. Với $S = \{s_1 < \dots < s_k\}$, đặt $e_S = e_{s_1} \cdots e_{s_k}$. Sắp xếp $e_S e_T$ như trong @ex:talg-lambda-r3; bây giờ mỗi $e_i e_i$ trở thành $a_i$:
$$ e_S \, e_T = (-1)^{N(S, T)} \Big( \prod_{i \in S \cap T} a_i \Big) e_{S \triangle T} , $$ {#eq:talg-blade}
trong đó $S \triangle T$ chứa các phần tử nằm trong đúng một trong hai tập $S$ và $T$.

::: theorem thm:talg-clifford-dimension (Một cơ sở của đại số Clifford)
Cho $e_1, \dots, e_n$ là một cơ sở trực giao của $(V, q)$. Khi đó $2^n$ tích $e_S$, với $S$ chạy qua các tập con của $\{1, \dots, n\}$, tạo thành một cơ sở của $\operatorname{Cl}(V, q)$. Nếu $1 + 1 \neq 0$ trong $F$, mỗi $(V, q)$ có một cơ sở trực giao, nên $\dim \operatorname{Cl}(V, q) = 2^{\dim V}$.
:::

::: proof
Theo @eq:talg-blade, các $e_S$ sinh ra đại số. Để chứng minh tính độc lập, cho đại số tác động lên $\Lambda(V)$, với cơ sở $e_S$ của @thm:talg-exterior-basis. Gọi $c_i$ là ánh xạ tuyến tính trên $\Lambda(V)$ với
$$ c_i(e_S) = (-1)^{|\{s \in S : s < i\}|} \, b \, e_{S \triangle \{i\}} , \qquad b = a_i \text{ nếu } i \in S , \quad b = 1 \text{ nếu } i \notin S . $$
Trong $c_i^2$, dấu xuất hiện hai lần và $a_i$ một lần, nên $c_i^2 = a_i$. Với $i < j$, dấu của $c_j$ đếm $i$ khi $c_i$ tác động trước, còn dấu của $c_i$ không bao giờ đếm $j$, nên $c_i c_j = -c_j c_i$. Do đó $f(\sum_i x_i e_i) = \sum_i x_i c_i$ thỏa mãn
$$ f(v)^2 = \sum_i a_i x_i^2 + \sum_{i < j} x_i x_j (c_i c_j + c_j c_i) = q(v) . $$
Vậy $f$ mở rộng thành $\Phi: \operatorname{Cl}(V, q) \to \operatorname{End}(\Lambda(V))$. Mỗi $c_{s_l}$ tác động lên $e_{\{s_{l+1}, \dots, s_k\}}$ với dấu $+1$ và không có $a_i$ nào, nên $\Phi(e_S)(1) = e_S$. Vậy một quan hệ $\sum_S \lambda_S e_S = 0$ trong $\operatorname{Cl}(V, q)$ cho cùng quan hệ đó trong $\Lambda(V)$, và mọi $\lambda_S = 0$. Nếu $1 + 1 \neq 0$, @thm:form-orthogonal-basis cho một cơ sở trực giao.
:::

::: lean thm:talg-clifford-dimension
:::

Với $q = x^2 + y^2$ trên $\mathbb{R}^2$, ta có $e_1^2 = e_2^2 = 1$ và $e_{12}^2 = -1$, và $\operatorname{Cl}(\mathbb{R}^2, q) \cong M_2(\mathbb{R})$, với $e_1 \mapsto \operatorname{diag}(1, -1)$ và $e_2 \mapsto E_{12} + E_{21}$.

## Tính toán với các lưỡi

Các tích $e_S$ được gọi là các lưỡi (blade).

::: algorithm alg:talg-clifford (Tích của hai lưỡi) {lean="none: chứng minh cần cơ sở gồm các tích của các phần tử sinh của một đại số Clifford, mà Lean chưa có"}
Đầu vào: $a_1, \dots, a_n$ và hai tập con $S$, $T$ của $\{1, \dots, n\}$. Đầu ra: $c$ với $e_S e_T = c\, e_{S \triangle T}$ trong đại số Clifford của $\sum_i a_i x_i^2$.

1. $c \gets 1$
2. với mỗi $i \in T$:
3. $\quad$ nếu có một số lẻ phần tử của $S$ lớn hơn $i$, thì $c \gets -c$
4. $\quad$ nếu $i \in S$, thì $c \gets a_i c$
5. trả về $c$ và $S \triangle T$
:::

Bước 3 đếm các cặp của $N(S, T)$ có chứa $i$, và bước 4 tạo ra tích trên $S \cap T$. Hàm `BladeMul` trong `examples/A6/algebras` lưu một tập dưới dạng một mặt nạ bit, và các phép thử của nó kiểm tra cả $16$ ô của @fig:talg-clifford và @exr:talg-clifford1878.

```go file=examples/A6/algebras/algebras.go region=blade
c := int64(1)
for i := range q {
    if t>>uint(i)&1 == 0 {
        continue
    }
    if bits.OnesCount(s>>uint(i+1))%2 == 1 {
        c = -c // e_i moves left past an odd number of e_a with a > i
    }
    if s>>uint(i)&1 == 1 {
        c *= q[i] // e_i meets e_i, and e_i e_i = q_i
    }
}
return c, s ^ t
```

::: check chk:talg-clifford
1. Trong $\operatorname{Cl}(\mathbb{R}^3, -x^2 - y^2 - z^2)$, tính $e_{12} e_{23}$ và $e_{123}^2$ bằng @eq:talg-blade.
2. Trong $\operatorname{Cl}(\mathbb{R}^2, x^2 + y^2)$, chứng minh rằng $(1 + e_1)^2 = 2(1 + e_1)$. Phần tử $1 + e_1$ có khả nghịch không?
3. Cho $q(x, y) = xy$ trên $F^2$. Tìm $e_1^2$, $e_2^2$ và $e_1 e_2 + e_2 e_1$ trong $\operatorname{Cl}(F^2, q)$.
:::
