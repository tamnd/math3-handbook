---
title: "Các trị riêng"
source: content/D3-graph-theory/11-strongly-regular/02-srg-eigenvalues.md
source_hash: "e9dcdbe5"
translator: agent
reviewed_by: ""
---

Định nghĩa đếm các hành trình độ dài 2. Ma trận kề cũng đếm chúng (@thm:walks), nên định nghĩa trở thành một phương trình ma trận.

::: theorem thm:srg-matrix-equation (Phương trình ma trận) {lean="none: thư viện này chỉ có phương trình cho đồ thị chính quy mạnh, chưa có chiều ngược lại"}
Một đồ thị $G$ không đầy đủ và có cạnh là chính quy mạnh với các tham số $(n, k, a, c)$ khi và chỉ khi ma trận kề $A$ của nó thỏa
$$ A^2 = kI + aA + c(J - I - A) . $$ {#eq:srg-matrix}
:::

::: proof
Phần tử của $A^2$ tại $(u, v)$ là số hành trình độ dài 2 từ $u$ tới $v$. Với $u = v$ đó là bậc của $u$. Với $u \ne v$ đó là số đỉnh kề chung của $u$ và $v$. Ma trận $J - I - A$ là ma trận kề của phần bù. Vậy ở vế phải, phần tử tại $(u, u)$ là $k$, phần tử tại một cặp kề nhau là $a$, và phần tử tại một cặp không kề nhau là $c$. Vậy hai vế bằng nhau đúng khi ba điều kiện của @def:srg-strongly-regular đều đúng.
:::

Vì $G$ là $k$-chính quy, $A\mathbf 1 = k\mathbf 1$, và $k$ là một trị riêng. Phương trình xác định các trị riêng còn lại.

::: theorem thm:srg-three-eigenvalues (Ba trị riêng) {lean="none: Mathlib has the matrix equation of a strongly regular graph as `IsSRGWith.matrix_eq`, but not the eigenvalues that follow from it"}
Cho $G$ là một đồ thị chính quy mạnh liên thông với các tham số $(n, k, a, c)$. Khi đó $G$ có đúng ba trị riêng phân biệt: $k$ với bội 1, và hai nghiệm $r > s$ của
$$ x^2 - (a - c)x - (k - c) = 0 . $$ {#eq:srg-quadratic}
Do đó $r$ và $s$ bằng $\frac12\big((a - c) \pm \sqrt{\Delta}\big)$ với $\Delta = (a - c)^2 + 4(k - c)$.
:::

::: proof
Theo @prop:gmx-perron-graph, $k$ là một trị riêng đơn, và không gian riêng của nó được sinh bởi $\mathbf 1$. Vì $A$ đối xứng, nó có một cơ sở trực giao gồm các vectơ riêng (@thm:spectral-real), và mọi vectơ $\mathbf x$ của cơ sở trừ $\mathbf 1$ đều trực giao với $\mathbf 1$. Vậy $J\mathbf x = \mathbf 0$. Đặt $A\mathbf x = \theta\mathbf x$. Áp dụng @eq:srg-matrix cho $\mathbf x$:
$$ \theta^2\mathbf x = k\mathbf x + a\theta\mathbf x - c\mathbf x - c\theta\mathbf x . $$
Vì $\mathbf x \ne \mathbf 0$, $\theta^2 - (a - c)\theta - (k - c) = 0$, và $\theta$ bằng $r$ hoặc $s$. Vì $a < k$ và $c \le k$, $\Delta > 0$ và $r \ne s$. Nếu chỉ một trong hai số $r$ và $s$ xuất hiện, thì $G$ có đúng hai trị riêng phân biệt và là đồ thị đầy đủ theo @exr:gmx-three-eigenvalues. Điều này sai, nên cả hai đều xuất hiện.
:::

Cho $f$ và $g$ là bội của $r$ và $s$. Hai phương trình tuyến tính xác định chúng. Có tất cả $n$ trị riêng, và tổng của chúng là vết của $A$, bằng 0:
$$ 1 + f + g = n , \qquad k + fr + gs = 0 . $$
Ta giải hệ này, với $r - s = \sqrt\Delta$ và $r + s = a - c$.

::: theorem thm:srg-multiplicities (Các bội) {lean="none: rests on thm:srg-three-eigenvalues and a count with traces"}
Các trị riêng $r$ và $s$ của @thm:srg-three-eigenvalues có các bội
$$ f, \ g = \frac12\left( (n - 1) \mp \frac{2k + (n - 1)(a - c)}{\sqrt\Delta} \right) . $$ {#eq:srg-multiplicities}
:::

::: proof
Từ hai phương trình, $f(r - s) = -k - (n - 1)s$ và $g(r - s) = k + (n - 1)r$. Thay $s = \frac12(a - c - \sqrt\Delta)$ và $r = \frac12(a - c + \sqrt\Delta)$, rồi chia cho $\sqrt\Delta$.
:::

Với đồ thị Petersen, @eq:srg-quadratic là $x^2 + x - 2 = 0$, nên $r = 1$ và $s = -2$. Khi đó $\Delta = 9$, và @eq:srg-multiplicities cho $f = \frac12(9 + 3/3) = 5$ và $g = 4$. Phổ là $3^1\, 1^5\, (-2)^4$, chính là phổ đã cho ở @sec:gmx-matrices. Bảng sau liệt kê phổ của các ví dụ, mỗi phổ viết dưới dạng $k^1\, r^f\, s^g$.

| đồ thị | $(n, k, a, c)$ | $r^f$ | $s^g$ |
| --- | --- | --- | --- |
| $C_5$ | $(5, 2, 0, 1)$ | $\big(\frac{-1 + \sqrt5}{2}\big)^2$ | $\big(\frac{-1 - \sqrt5}{2}\big)^2$ |
| $K_{3,3}$ | $(6, 3, 0, 3)$ | $0^4$ | $(-3)^1$ |
| đồ thị quân xe, $3 \times 3$ | $(9, 4, 1, 2)$ | $1^4$ | $(-2)^4$ |
| Petersen | $(10, 3, 0, 1)$ | $1^5$ | $(-2)^4$ |
| $T(5)$ | $(10, 6, 3, 4)$ | $1^4$ | $(-2)^5$ |
| $P(13)$ | $(13, 6, 2, 3)$ | $\big(\frac{-1 + \sqrt{13}}{2}\big)^6$ | $\big(\frac{-1 - \sqrt{13}}{2}\big)^6$ |
| Clebsch | $(16, 5, 0, 2)$ | $1^{10}$ | $(-3)^5$ |
| Hoffman-Singleton | $(50, 7, 0, 1)$ | $2^{28}$ | $(-3)^{21}$ |

Đồ thị $P(13)$ xuất hiện ở @sec:srg-paley, và đồ thị Hoffman-Singleton ở @sec:srg-moore. Đồ thị quân xe tổng quát và $T(m)$ nằm trong @exr:srg-families-spectra.

Chiều đảo của @thm:srg-three-eigenvalues cũng đúng. Một đồ thị chính quy liên thông có đúng ba trị riêng phân biệt là chính quy mạnh (@exr:srg-converse). Vậy các đồ thị chính quy mạnh là các đồ thị chính quy liên thông có ít trị riêng nhất sau các đồ thị đầy đủ.

::: check chk:srg-eigenvalues
1. Tìm các trị riêng và bội của chúng với đồ thị quân xe của bàn cờ $4 \times 4$, có các tham số $(16, 6, 2, 2)$.
2. Kiểm tra @eq:srg-matrix với $C_5$ tại phần tử ứng với hai đỉnh không kề nhau.
3. Tìm $\operatorname{tr} A^2$ từ phổ của đồ thị Petersen, và so sánh với @eq:gmx-traces.
:::
