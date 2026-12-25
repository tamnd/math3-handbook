---
title: Định thức trên một vành giao hoán
source: content/A6-modules/08-tensor-algebras/04-talg-determinants.md
source_hash: "a76eb8c8"
translator: agent
reviewed_by: ""
---

## Định thức từ lũy thừa cao nhất

Cho $A$ là một ma trận cỡ $n \times n$ trên $R$. Ánh xạ $(x_1, \dots, x_k) \mapsto Ax_1 \wedge \dots \wedge Ax_k$ thay phiên, nên nó cho một ánh xạ tuyến tính $\Lambda^k(A)$ trên $\Lambda^k(R^n)$, và $\Lambda^k(AB) = \Lambda^k(A)\Lambda^k(B)$. Môđun $\Lambda^n(R^n)$ tự do với cơ sở $e_{1 \dots n} = e_1 \wedge \dots \wedge e_n$.

::: proposition prop:talg-det-top (Định thức trên lũy thừa cao nhất) {lean="none: thư viện này chưa phát biểu công thức cho tích ngoài"}
Với mỗi ma trận $A$ cỡ $n \times n$ trên $R$,
$$ Ae_1 \wedge Ae_2 \wedge \dots \wedge Ae_n = (\det A)\, e_1 \wedge e_2 \wedge \dots \wedge e_n . $$ {#eq:talg-det-top}
Vậy $\det(AB) = \det A \det B$ với mọi ma trận $A$ và $B$ cỡ $n \times n$ trên $R$.
:::

::: proof
Khai triển với $Ae_j = \sum_i a_{ij} e_i$. Các số hạng có một $e_i$ lặp lại bằng $0$, và $e_{\sigma(1)} \wedge \dots \wedge e_{\sigma(n)} = \operatorname{sgn}(\sigma)\, e_{1 \dots n}$. Vậy hệ số là $\sum_\sigma \operatorname{sgn}(\sigma) a_{\sigma(1)1} \cdots a_{\sigma(n)n}$, chính là @eq:det-formula với $\sigma^{-1}$ thay cho $\sigma$. Khi đó $\Lambda^n(AB) = \Lambda^n(A)\Lambda^n(B)$ cho quy tắc tích.
:::

Đây là @thm:wedge-det-top trên một vành, và khác với @thm:det-product, nó không dùng phép chia.

## Ma trận phụ hợp

Ma trận phụ hợp của @def:adjugate có nghĩa trên $R$.

::: proposition prop:talg-adjugate (Ma trận phụ hợp trên một vành)
Với mỗi ma trận $A$ cỡ $n \times n$ trên một vành giao hoán $R$,
$$ A \operatorname{adj}(A) = \operatorname{adj}(A) A = (\det A)\, I . $$ {#eq:talg-adjugate}
:::

::: proof
Cho $X = (x_{ij})$ là ma trận các biến trên $P = \mathbb{Z}[x_{11}, \dots, x_{nn}]$. Mỗi phần tử $g$ của $X \operatorname{adj}(X) - (\det X) I$ là một đa thức triệt tiêu tại mọi điểm nguyên, theo @prop:adjugate trên $\mathbb{Q}$. Vậy $g = 0$, theo @thm:pring-roots và quy nạp theo số biến. Bây giờ áp dụng đồng cấu $P \to R$ với $x_{ij} \mapsto a_{ij}$ (@prop:pring-universal, áp dụng một lần cho mỗi biến). Tích còn lại được xử lý tương tự.
:::

::: lean prop:talg-adjugate
:::

::: proposition prop:talg-det-unit (Ma trận khả nghịch)
Một ma trận $A$ cỡ $n \times n$ trên $R$ là khả nghịch khi và chỉ khi $\det A$ là một phần tử khả nghịch của $R$. Khi đó $A^{-1} = (\det A)^{-1} \operatorname{adj}(A)$.
:::

::: proof
Nếu $AB = I$, thì $\det A \det B = \det I = 1$ theo @prop:talg-det-top, nên $\det A$ là một phần tử khả nghịch. Nếu $\det A$ là một phần tử khả nghịch $u$, thì $u^{-1} \operatorname{adj}(A)$ là một nghịch đảo hai phía của $A$ theo @eq:talg-adjugate.
:::

::: lean prop:talg-det-unit
:::

::: example ex:talg-adjugate-zt (Một ma trận trên $\mathbb{Z}[t]$)
Cho
$$ A = \begin{bmatrix} t & 1 & 0 \\ 0 & t & 1 \\ 1 & 0 & t \end{bmatrix} , \qquad \operatorname{adj}(A) = \begin{bmatrix} t^2 & -t & 1 \\ 1 & t^2 & -t \\ -t & 1 & t^2 \end{bmatrix} . $$
Khai triển theo hàng đầu cho $\det A = t \cdot t^2 - 1 \cdot (0 - 1) = t^3 + 1$, và @fig:talg-adjugate kiểm tra @eq:talg-adjugate. Các phần tử khả nghịch của $\mathbb{Z}[t]$ là $\pm 1$, nên $A$ không khả nghịch. Tại $t = 0$, nó là một ma trận hoán vị có nghịch đảo $\operatorname{adj}(A)$; tại $t = 1$, định thức bằng $2$, nên nó khả nghịch trên $\mathbb{Q}$ nhưng không khả nghịch trên $\mathbb{Z}$.
:::

::: figure fig:talg-adjugate {fig=a6-talg-adjugate width=0.95}
Tích $A \operatorname{adj}(A)$ của @ex:talg-adjugate-zt. Ngoài đường chéo, các số hạng triệt tiêu nhau, như được đánh dấu ở phần tử $(1, 2)$.
:::

## Định lý Cayley-Hamilton trên một vành

Đa thức đặc trưng $\chi_A(x) = \det(xI - A)$ (@def:characteristic-polynomial) là monic bậc $n$. Tập A4 đã chứng minh @thm:canf-cayley-hamilton trên một trường; ma trận phụ hợp cho định lý này trên mọi vành giao hoán.

::: theorem thm:talg-cayley-hamilton (Định lý Cayley-Hamilton trên một vành giao hoán)
Cho $A$ là một ma trận cỡ $n \times n$ trên $R$, với $\chi_A(x) = x^n + c_{n-1}x^{n-1} + \dots + c_0$. Khi đó
$$ \chi_A(A) = A^n + c_{n-1} A^{n-1} + \dots + c_1 A + c_0 I = 0 . $$
:::

::: proof
Áp dụng @prop:talg-adjugate trên vành $R[x]$ cho ma trận $xI - A$:
$$ (xI - A)\, B(x) = \chi_A(x)\, I , \qquad B(x) = \operatorname{adj}(xI - A) . $$
Các phần tử của $B(x)$ có bậc không quá $n - 1$. Viết $B(x) = \sum_{k=0}^{n-1} B_k x^k$, và đặt $B_{-1} = B_n = 0$ và $c_n = 1$. So sánh các hệ số của $x^k$:
$$ B_{k-1} - AB_k = c_k I \qquad (0 \leq k \leq n) . $$
Nhân bên trái với $A^k$ rồi cộng lại; các số hạng ở giữa triệt tiêu nhau:
$$ \chi_A(A) = \sum_{k=0}^{n} c_k A^k = \sum_{k=0}^{n} \left( A^k B_{k-1} - A^{k+1} B_k \right) = A^0 B_{-1} - A^{n+1} B_n = 0 . $$
:::

::: lean thm:talg-cayley-hamilton
:::

Với $A$ trong @ex:talg-adjugate-zt, $\chi_A(x) = (x - t)^3 - 1$, nên $(A - tI)^3 = I$: quả thật $A - tI$ là ma trận của một chu trình độ dài $3$.

## Toàn ánh giữa các môđun hữu hạn sinh

::: proposition prop:talg-surjective-injective (Toàn ánh kéo theo đơn ánh)
Cho $M$ là một $R$-môđun hữu hạn sinh và $f: M \to M$ là một ánh xạ $R$-tuyến tính toàn ánh. Khi đó $f$ là đơn ánh, nên nó là một đẳng cấu.
:::

::: proof
Biến $M$ thành một $R[x]$-môđun bằng $x \cdot m = f(m)$. Cho $m_1, \dots, m_n$ sinh ra $M$. Vì $f$ là toàn ánh, $m_i = \sum_j b_{ij} x \cdot m_j$ với các $b_{ij} \in R$ nào đó. Với $P = (b_{ij}x)$, $(I - P)$ linh hóa cột gồm các $m_j$. Nhân với $\operatorname{adj}(I - P)$: $\det(I - P)\, m_j = 0$ theo @eq:talg-adjugate. Mà $\det(I - P) = 1 + x q(x)$, nên $m + q(f)(f(m)) = 0$ với mỗi $m$. Nếu $f(m) = 0$, thì $m = 0$.
:::

::: lean prop:talg-surjective-injective
:::

Phép nhân với $p$ trên nhóm Prüfer của @prop:injf-prufer là toàn ánh với hạt nhân có $p$ phần tử: nhóm đó không hữu hạn sinh. Phép nhân với $2$ trên $\mathbb{Z}$ là đơn ánh nhưng không toàn ánh. Một hệ quả là: $n$ phần tử sinh ra $R^n$ thì tạo thành một cơ sở.

::: check chk:talg-determinants
1. Trên $\mathbb{Z}/6$, ma trận $\begin{bmatrix} 1 & 2 \\ 3 & 1 \end{bmatrix}$ có khả nghịch không? Còn $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ thì sao?
2. Viết ra $\chi_A$ và kiểm tra $\chi_A(A) = 0$ với $A = \begin{bmatrix} 0 & 1 \\ t & 0 \end{bmatrix}$ trên $\mathbb{Z}[t]$.
3. Cho $f$ là ánh xạ trên $\bigoplus_{i \geq 1} \mathbb{Z}$ với $f(e_1) = 0$ và $f(e_{i+1}) = e_i$. Chứng minh rằng $f$ là toàn ánh nhưng không là đơn ánh. Điều kiện nào của @prop:talg-surjective-injective không được thỏa mãn?
:::
