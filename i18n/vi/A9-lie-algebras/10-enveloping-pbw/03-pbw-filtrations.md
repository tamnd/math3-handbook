---
title: "Bộ lọc và đại số phân bậc"
source: content/A9-lie-algebras/10-enveloping-pbw/03-pbw-filtrations.md
source_hash: "945a0a99"
translator: agent
reviewed_by: ""
---

## Bậc không quá p

Đại số tensor có một bậc: $T(L)$ là tổng trực tiếp của các phần $T^p(L)$. Hệ thức $xy - yx = [x, y]$ trộn lẫn các bậc $2$ và $1$, nên sự phân tích này không chuyển sang $U(L)$ khi có một móc khác $0$. Điều còn lại là phát biểu rằng một phần tử có bậc không quá $p$.

::: definition def:pbw-filtered (Đại số lọc)
Một **đại số lọc** là một đại số $A$ với các không gian con $A_0 \subseteq A_1 \subseteq A_2 \subseteq \cdots$ sao cho $1 \in A_0$, $\bigcup_p A_p = A$ và $A_pA_q \subseteq A_{p+q}$ với mọi $p, q \ge 0$. Ta đặt $A_{-1} = 0$.
:::

::: lean def:pbw-filtered
:::

Các đa thức $n$ biến được lọc theo bậc. Đại số Weyl $A_1(k)$ (@def:lmod-weyl-algebra) được lọc theo cấp của một toán tử vi phân, tức là lũy thừa lớn nhất của $\partial$ trong nó. Với $U(L)$ ta lấy
$$ U_p(L) = \text{không gian sinh bởi các tích } \iota(x_1) \cdots \iota(x_q) \text{ với } q \le p \text{ và } x_i \in L . $$ {#eq:pbw-filtration}
Đây là ảnh của $T^0(L) \oplus \dots \oplus T^p(L)$, và tích rỗng là $1$. Tích của $T(L)$ cộng các bậc, nên các điều kiện của định nghĩa được thỏa mãn. Ta có $U_0(L) = k$ và $U_1(L) = k + \iota(L)$.

## Đại số phân bậc liên kết

Hạng tử cao nhất của một đa thức bậc $p$ là phần còn lại của nó khi ta bỏ qua các hạng tử có bậc nhỏ hơn $p$. Định nghĩa tiếp theo làm điều này trong một đại số lọc.

::: definition def:pbw-graded (Đại số phân bậc liên kết) {lean="none: Mathlib has no associated graded algebra of a filtered algebra in the book form"}
Cho $A$ là một đại số lọc. Khi đó **đại số phân bậc liên kết** của $A$ là
$$ \operatorname{gr} A = \bigoplus_{p \ge 0} A_p/A_{p-1} \quad \text{với} \quad (a + A_{p-1})(b + A_{q-1}) = ab + A_{p+q-1} $$
với $a \in A_p$ và $b \in A_q$. Ta viết $\operatorname{gr}_p A$ cho $A_p/A_{p-1}$.
:::

Tích được xác định tốt: nếu $a$ thay đổi một phần tử của $A_{p-1}$, thì $ab$ thay đổi một phần tử của $A_{p-1}A_q \subseteq A_{p+q-1}$, và với $b$ cũng vậy. Nó có tính kết hợp vì tích của $A$ có tính kết hợp, và đơn vị của nó là lớp của $1$ trong $A_0$. Nếu các số chiều hữu hạn, thì
$$ \dim A_p = \sum_{q=0}^{p} \dim \operatorname{gr}_q A . $$ {#eq:pbw-gr-dim}
Vậy $\operatorname{gr} A$ có độ lớn của $A$, nhưng tích của nó chỉ giữ lại các hạng tử cao nhất.

::: example ex:pbw-weyl-graded (Đại số phân bậc của đại số Weyl)
Cho $k$ có đặc số $0$. Trong $A = A_1(k)$ các toán tử $x^i\partial^j$ lập thành một cơ sở. Thật vậy, cho $D = \sum_j g_j(x)\partial^j$ là một toán tử khác không, và cho $j$ là chỉ số nhỏ nhất với $g_j \neq 0$. Khi đó $D(x^j) = j!\, g_j \neq 0$. Vậy $A_p$ có cơ sở $x^i\partial^j$ với $j \le p$. Vì $\partial x - x\partial = 1 \in A_0$, lớp $\xi$ của $\partial$ trong $\operatorname{gr}_1 A$ giao hoán với $x$. Vậy $\operatorname{gr} A = k[x, \xi]$. Đại số $A$ không giao hoán, nhưng $\operatorname{gr} A$ là một vành đa thức.
:::

Điều tương tự xảy ra với $U(L)$, vì móc của hai phần tử có bậc nhỏ hơn tích của chúng.

::: proposition prop:pbw-surjection (Từ các đa thức lên đại số phân bậc) {lean="none: needs the associated graded algebra of the enveloping algebra, which Mathlib does not have"}
Cho $L$ là một đại số Lie, và cho $\operatorname{gr} U(L)$ có được từ bộ lọc @eq:pbw-filtration.

1. Đại số $\operatorname{gr} U(L)$ giao hoán và sinh bởi các lớp của các phần tử $\iota(x)$ trong $\operatorname{gr}_1 U(L)$.
2. Có đúng một đồng cấu đại số $\varphi \colon S(L) \to \operatorname{gr} U(L)$ đưa $x \in L$ đến lớp của $\iota(x)$ trong $\operatorname{gr}_1 U(L)$. Nó ánh xạ $S^p(L)$ lên toàn bộ $\operatorname{gr}_p U(L)$ với mỗi $p$.
:::

::: proof
1. Cho $\bar x$ là lớp của $\iota(x)$ trong $\operatorname{gr}_1 U(L)$. Theo @eq:pbw-filtration, $U_p(L)$ sinh bởi $U_{p-1}(L)$ và các tích $\iota(x_1) \cdots \iota(x_p)$. Lớp của một tích như vậy trong $\operatorname{gr}_p U(L)$ là $\bar x_1 \cdots \bar x_p$. Vậy các lớp $\bar x$ sinh ra đại số. Bây giờ $\iota(x)\iota(y) - \iota(y)\iota(x) = \iota([x, y])$ nằm trong $U_1(L)$, nên lớp của nó trong $\operatorname{gr}_2 U(L) = U_2(L)/U_1(L)$ là $0$. Điều này nói rằng $\bar x\bar y = \bar y\bar x$. Các phần tử sinh giao hoán, nên đại số giao hoán.
2. Ánh xạ $x \mapsto \bar x$ là tuyến tính và đi vào một đại số giao hoán. Theo phần thứ nhất của @thm:talg-polynomials nó mở rộng thành đúng một đồng cấu $\varphi$ trên $S(L)$. Nó đưa $x_1 \cdots x_p$ đến $\bar x_1 \cdots \bar x_p$, và theo phần 1 các phần tử này sinh ra không gian $\operatorname{gr}_p U(L)$.
:::

::: example ex:pbw-upper-bound (Một cận trên cho số chiều)
Cho $\dim L = n$. Khi đó $\dim S^p(L) = \binom{n+p-1}{p}$ theo @thm:talg-polynomials. Vậy mệnh đề trên và @eq:pbw-gr-dim cho
$$ \dim U_p(L) \le \sum_{q=0}^{p} \binom{n+q-1}{q} = \binom{n+p}{p} . $$
Với $\mathfrak{sl}_2$, $n = 3$ và các cận cho $p = 0, 1, 2, 3$ là $1$, $4$, $10$, $20$. @fig:pbw-filtration cho thấy các đơn thức sinh ra các không gian này. Mục tiếp theo chứng tỏ rằng các cận ấy chính là số chiều.
:::

::: figure fig:pbw-filtration {fig=a9-pbw-filtration width=0.95}
Bốn mảnh đầu tiên của bộ lọc của $U(\mathfrak{sl}_2)$, mảnh này nằm trong mảnh kia. Mỗi vành cho thấy các đơn thức mới có trong nó: $1$, $3$, $6$ và $10$ đơn thức. Vậy các mảnh sinh bởi $1$, $4$, $10$ và $20$ đơn thức.
:::

## Hạng tử cao nhất và ước của không

Các đại số phân bậc giúp chuyển các tính chất. Cho $A$ là một đại số lọc. Với $a \neq 0$ trong $A$, cho $p$ là chỉ số nhỏ nhất với $a \in A_p$. Lớp của $a$ trong $\operatorname{gr}_p A$ khác $0$. Ta gọi $p$ là bậc của $a$, và gọi lớp này là hạng tử cao nhất $\operatorname{lt}(a)$.

::: lemma lem:pbw-leading (Các hạng tử cao nhất nhân với nhau) {lean="none: needs the associated graded algebra of the enveloping algebra, which Mathlib does not have"}
Cho $A$ là một đại số lọc sao cho $\operatorname{gr} A$ không có ước của không. Khi đó $A$ không có ước của không. Với $a, b \neq 0$ trong $A$, $\deg(ab) = \deg a + \deg b$ và $\operatorname{lt}(ab) = \operatorname{lt}(a)\operatorname{lt}(b)$.
:::

::: proof
Cho $a$ có bậc $p$ và $b$ có bậc $q$. Khi đó $ab \in A_{p+q}$, và lớp của nó trong $\operatorname{gr}_{p+q} A$ là $\operatorname{lt}(a)\operatorname{lt}(b) \neq 0$. Vậy $ab \notin A_{p+q-1}$. Điều này cho thấy $ab \neq 0$, bậc của nó là $p + q$, và hạng tử cao nhất của nó là gì.
:::

Theo @ex:pbw-weyl-graded, đại số Weyl trong đặc số $0$ không có ước của không. Với $U(L)$, trước hết ta cần biết $\operatorname{gr} U(L)$.

::: check chk:pbw-filtrations
1. Cho $L$ như trong @ex:pbw-affine. Tìm hạng tử cao nhất của $xy - yx - y + 2yx^2$ trong $\operatorname{gr} U(L)$, dưới dạng một đa thức theo $\bar x$ và $\bar y$, nếu $\operatorname{gr} U(L)$ là $k[\bar x, \bar y]$.
2. @ex:pbw-upper-bound cho các cận nào với $\mathfrak{sl}_3$ và $p = 1, 2$?
3. Cho $A = k[t]/(t^2)$ với $A_0 = k$ và $A_p = A$ với $p \ge 1$. Tìm $\operatorname{gr} A$.
:::
