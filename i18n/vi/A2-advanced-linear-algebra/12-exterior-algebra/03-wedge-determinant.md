---
title: Lại nói về định thức
source: content/A2-advanced-linear-algebra/12-exterior-algebra/03-wedge-determinant.md
source_hash: "d5e6edca"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính di chuyển các vectơ, nên nó di chuyển các tích ngoài của vectơ. Điều này cho một ánh xạ tuyến tính trên mỗi lũy thừa ngoài, và trên lũy thừa cao nhất $\Lambda^n V$, ánh xạ đó là định thức.

::: proposition prop:wedge-induced (Các lũy thừa ngoài của một ánh xạ tuyến tính)
Cho $T : V \to W$ là tuyến tính và $k \ge 1$. Có đúng một ánh xạ tuyến tính $\Lambda^k T : \Lambda^k V \to \Lambda^k W$ với
$$ \Lambda^k T \, (v_1 \wedge \dots \wedge v_k) = T v_1 \wedge \dots \wedge T v_k \quad \text{với mọi } v_1, \dots, v_k \in V . $$
Với các ánh xạ tuyến tính $S : U \to V$ và $T : V \to W$, $\Lambda^k (T S) = \Lambda^k T \circ \Lambda^k S$, và $\Lambda^k \mathrm{id}_V = \mathrm{id}$.
:::

::: proof
Ánh xạ $(v_1, \dots, v_k) \mapsto T v_1 \wedge \dots \wedge T v_k$ là $k$-tuyến tính vì $T$ tuyến tính và tích ngoài là $k$-tuyến tính, và nó thay phiên vì hai $v_i$ bằng nhau cho hai $T v_i$ bằng nhau. Tính chất phổ dụng của @def:wedge-exterior-power cho $\Lambda^k T$. Cả hai vế của $\Lambda^k(TS) = \Lambda^k T \circ \Lambda^k S$ đều biến $u_1 \wedge \dots \wedge u_k$ thành $TSu_1 \wedge \dots \wedge TSu_k$, và các tích ngoài sinh ra $\Lambda^k U$, nên hai ánh xạ tuyến tính trùng nhau. Cùng lập luận đó cho $\Lambda^k \mathrm{id} = \mathrm{id}$.
:::

::: lean prop:wedge-induced
:::

## Lũy thừa cao nhất

Cho $\dim V = n$. Theo @thm:wedge-basis, không gian $\Lambda^n V$ có số chiều $\binom{n}{n} = 1$. Một ánh xạ tuyến tính từ một đường thẳng vào chính nó là phép nhân với một số. Vậy với một toán tử $T$ trên $V$, có đúng một số $d$ với $\Lambda^n T(\omega) = d\, \omega$ với mọi $\omega \in \Lambda^n V$, và định nghĩa của nó không dùng cơ sở nào.

::: theorem thm:wedge-det-top (Định thức là tác động trên lũy thừa cao nhất)
Cho $T$ là một toán tử trên một không gian $V$ có số chiều $n \ge 1$, và cho $A$ là ma trận của $T$ trong một cơ sở $e_1, \dots, e_n$. Khi đó
$$ T v_1 \wedge \dots \wedge T v_n = \det A \; v_1 \wedge \dots \wedge v_n \quad \text{với mọi } v_1, \dots, v_n \in V . $$ {#eq:wedge-det-top}
Vậy số $d$ ở trên là $\det A$, và $\det A$ như nhau với các ma trận của $T$ trong mọi cơ sở.
:::

::: proof
Cột $j$ của $A$ chứa các tọa độ của $T e_j$. Theo @eq:wedge-coords với $k = n$, chỉ có một tập $S = \{1, \dots, n\}$, và $A_S = A$, nên $T e_1 \wedge \dots \wedge T e_n = \det A \; e_1 \wedge \dots \wedge e_n$. Vì $e_1 \wedge \dots \wedge e_n$ sinh ra $\Lambda^n V$, ánh xạ $\Lambda^n T$ là phép nhân với $\det A$, và đây là @eq:wedge-det-top. Số $d$ được định nghĩa không cần cơ sở, nên mọi cơ sở cho cùng một $\det A$.
:::

::: lean thm:wedge-det-top
:::

Ta định nghĩa định thức $\det T$ của một toán tử $T$ là số này. Vậy các ma trận đồng dạng có cùng định thức, vì định thức thuộc về toán tử. @fig:wedge-det-volume minh họa định lý trong mặt phẳng: hình vuông đơn vị đi tới một hình bình hành có diện tích có dấu bằng $\det T$.

::: figure fig:wedge-det-volume {fig=a2-wedge-det-volume width=0.95}
(a) $T = \begin{bmatrix} 1.5 & 0.5 \\ 0.25 & 1.75 \end{bmatrix}$ biến hình vuông đơn vị, màu xám, thành hình bình hành dựng trên $T e_1$ và $T e_2$, nên $T e_1 \wedge T e_2 = 2.5\, e_1 \wedge e_2$. (b) $S = \begin{bmatrix} 0.5 & 1.5 \\ 1.25 & 0.75 \end{bmatrix}$ cho $S e_1 \wedge S e_2 = -1.5\, e_1 \wedge e_2$: diện tích là $1.5$, và phép quay từ $S e_1$ tới $S e_2$ theo chiều kim đồng hồ.
:::

::: corollary cor:wedge-det-rules (Các quy tắc của định thức)
Cho $S$ và $T$ là các toán tử trên $V$, với $\dim V = n$.

1. $\det(ST) = \det S \det T$ và $\det \mathrm{id} = 1$.
2. $T$ khả nghịch khi và chỉ khi $\det T \ne 0$.
:::

::: proof
Theo @prop:wedge-induced, $\Lambda^n(ST) = \Lambda^n S \circ \Lambda^n T$. Vế phải nhân với $\det T$ rồi nhân với $\det S$, nên $\det(ST) = \det S \det T$, và $\Lambda^n \mathrm{id} = \mathrm{id}$ cho $\det \mathrm{id} = 1$. Nếu $T$ khả nghịch thì $\det T \det T^{-1} = \det \mathrm{id} = 1$, nên $\det T \ne 0$. Nếu $T$ không khả nghịch thì $T e_1, \dots, T e_n$ phụ thuộc với một cơ sở $e_i$, nên tích ngoài của chúng $\det T \; e_1 \wedge \dots \wedge e_n$ bằng 0 theo phần 4 của @prop:wedge-alternating-rules.
:::

::: lean cor:wedge-det-rules
:::

Trong A1, quy tắc tích @thm:det-product cần đến các ma trận sơ cấp và một lập luận riêng cho các ma trận suy biến. Ở đây nó là một trường hợp của $\Lambda^k(ST) = \Lambda^k S \circ \Lambda^k T$.

## Ma trận phức hợp

Với $k < n$, ánh xạ $\Lambda^k T$ cũng có một ma trận, trong các cơ sở $e_S$. Các phần tử của nó là các định thức con của ma trận của $T$. Ta viết $A[S, T]$ cho ma trận con $k \times k$ của $A$ trên các hàng trong $S$ và các cột trong $T$.

::: proposition prop:wedge-compound (Ma trận của $\Lambda^k A$) {lean="none: Mathlib có cơ sở của một lũy thừa ngoài, nhưng không có ma trận phức hợp của một ma trận"}
Cho $A$ là một ma trận $m \times n$, xem như một ánh xạ $F^n \to F^m$, và $1 \le k \le \min(m, n)$. Trong các cơ sở $e_T$ của $\Lambda^k F^n$ và $e_S$ của $\Lambda^k F^m$, ma trận của $\Lambda^k A$ có phần tử $\det A[S, T]$ ở hàng $S$ và cột $T$. Ma trận $\binom{m}{k} \times \binom{n}{k}$ này là ma trận phức hợp thứ $k$, $C_k(A)$, và $C_k(AB) = C_k(A)\, C_k(B)$.
:::

::: proof
Với $T = \{t_1 < \dots < t_k\}$, $\Lambda^k A (e_T) = A e_{t_1} \wedge \dots \wedge A e_{t_k}$, tích ngoài của các cột $t_1, \dots, t_k$ của $A$. Theo @eq:wedge-coords, hệ số của nó theo $e_S$ là định thức con của các cột này trên các hàng $S$, tức là $\det A[S, T]$. Quy tắc tích là $\Lambda^k(AB) = \Lambda^k A \circ \Lambda^k B$ viết bằng ma trận.
:::

@fig:wedge-compound cho thấy một phần tử của ma trận phức hợp của một ma trận $3 \times 3$.

::: figure fig:wedge-compound {fig=a2-wedge-compound width=0.95}
(a) $A = \begin{bmatrix} 1 & 2 & 0 \\ 3 & 1 & 2 \\ 0 & 1 & 1 \end{bmatrix}$ với các hàng $\{1, 2\}$ và các cột $\{1, 3\}$ được tô màu. (b) Ma trận phức hợp $C_2(A)$, ma trận của $\Lambda^2 A$ trong cơ sở $e_{12}, e_{13}, e_{23}$. Phần tử được tô màu ở hàng $12$ và cột $13$ là định thức con $\det \begin{bmatrix} 1 & 0 \\ 3 & 2 \end{bmatrix} = 2$. Ở đây $\det A = -7$ và $\det C_2(A) = 49$.
:::

Quy tắc tích cho ma trận phức hợp chứa một công thức cổ điển. Lấy $k$ bằng kích thước nhỏ hơn của tích.

::: corollary cor:wedge-cauchy-binet (Công thức Cauchy-Binet) {lean="none: Mathlib không có công thức Cauchy-Binet cho định thức của một tích các ma trận chữ nhật"}
Cho $A$ là một ma trận $k \times n$ và $B$ là một ma trận $n \times k$. Khi đó
$$ \det(AB) = \sum_{S} \det A[\{1, \dots, k\}, S] \; \det B[S, \{1, \dots, k\}] , $$ {#eq:wedge-cauchy-binet}
trong đó $S$ chạy trên các tập con $k$ phần tử của $\{1, \dots, n\}$. Nếu $k > n$ thì tổng là rỗng và $\det(AB) = 0$.
:::

::: proof
Không gian $\Lambda^k F^k$ có một phần tử cơ sở duy nhất $e_{\{1, \dots, k\}}$, nên $C_k(AB)$ là ma trận $1 \times 1$ $\det(AB)$ theo @thm:wedge-det-top. Ma trận $C_k(A)$ là một hàng với các phần tử $\det A[\{1, \dots, k\}, S]$, và $C_k(B)$ là một cột với các phần tử $\det B[S, \{1, \dots, k\}]$. Vậy @eq:wedge-cauchy-binet chính là $C_k(AB) = C_k(A) C_k(B)$. Với $k > n$, $\Lambda^k F^n = 0$, và $\Lambda^k(AB)$ phân tích qua không gian không.
:::

::: check chk:wedge-determinant
1. Với toán tử $T(x, y) = (x + y, 2y)$ trên $F^2$, hãy tính $T e_1 \wedge T e_2$ và đọc ra $\det T$.
2. Cho $A$ là ma trận $3 \times 3$. Kích thước của $C_2(A)$ là bao nhiêu, và $C_3(A)$ là gì?
3. Dùng @eq:wedge-cauchy-binet để tìm $\det(AB)$ với $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix}$ và $B = A^{\mathsf T}$.
:::
