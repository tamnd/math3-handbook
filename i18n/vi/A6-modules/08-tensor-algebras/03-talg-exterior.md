---
title: Đại số ngoài trên một vành
source: content/A6-modules/08-tensor-algebras/03-talg-exterior.md
source_hash: "78371e9c"
translator: agent
reviewed_by: ""
---

## Các bình phương triệt tiêu

Cách dựng của @prop:wedge-construction áp dụng được trên mọi vành giao hoán. A2 chia cho các tensor có hai nhân tử bằng nhau ở vị trí bất kỳ; ở đây ta dùng bình phương của các nhân tử kề nhau, và theo @eq:talg-anticommute chúng cho cùng một iđêan. Cho $J$ là iđêan của $T(M)$ sinh bởi các bình phương $x \otimes x$ với $x \in M$. Cũng như với $I$, $J$ là tổng của các phần $J_k$ bậc $k$ của nó, và $J_0 = J_1 = 0$.

::: definition def:talg-exterior-algebra (Đại số ngoài trên một vành)
[[exterior-algebra|Đại số ngoài]] của một môđun $M$ là $\Lambda(M) = T(M)/J$. Ta viết $x_1 \wedge \dots \wedge x_k$ cho lớp của $x_1 \otimes \dots \otimes x_k$. Phần bậc $k$ là [[exterior-power|lũy thừa ngoài]] $\Lambda^k(M) = T^k(M)/J_k$.
:::

::: lean def:talg-exterior-algebra
:::

Trong $\Lambda(M)$ ta có $x \wedge x = 0$. Khai triển $(x + y) \wedge (x + y) = 0$, ta được
$$ x \wedge y = -\, y \wedge x \qquad (x, y \in M) . $$ {#eq:talg-anticommute}
Vậy đổi chỗ hai nhân tử kề nhau thì đổi dấu, và một nhân tử lặp lại cho $0$.

::: pitfall pit:talg-characteristic-two (Tính phản giao hoán yếu hơn trong đặc số 2)
Đừng định nghĩa $\Lambda(M)$ bằng @eq:talg-anticommute. Trên $\mathbb{F}_2$, quan hệ $x \otimes y + y \otimes x$ chính là $x \otimes y - y \otimes x$, nên thương đó là $S(M)$, trong đó $x^2 \neq 0$. Cái bẫy nằm ở chỗ $2$ không khả nghịch: với $M = \mathbb{Z}$, thương đó là $\mathbb{Z}[x]/(2x^2)$, trong đó $x^2 \neq 0$, còn $\Lambda(\mathbb{Z}) = \mathbb{Z} \oplus \mathbb{Z}$.
:::

Một ánh xạ $k$-tuyến tính $f$ là [[alternating-map|thay phiên]] khi $f(x_1, \dots, x_k) = 0$ mỗi khi có hai biến kề nhau bằng nhau. Một ánh xạ $f$ như vậy triệt tiêu trên $J_k$, nên nó cho một ánh xạ tuyến tính trên $\Lambda^k(M)$.

## Định thức trên một vành

Công thức @eq:det-formula chỉ dùng tổng và tích, nên nó định nghĩa $\det A$ trên một vành giao hoán. Định thức này $n$-tuyến tính và thay phiên theo các cột: nếu cột $i$ và cột $j$ bằng nhau, ta ghép mỗi $\sigma$ chẵn với $(i\ j) \circ \sigma$. Hai số hạng của một cặp có tích bằng nhau và dấu ngược nhau, nên chúng triệt tiêu nhau.

::: theorem thm:talg-exterior-basis (Cơ sở của các lũy thừa ngoài)
Cho $M$ tự do với cơ sở $e_1, \dots, e_n$. Với một tập con $S = \{s_1 < \dots < s_k\}$ của $\{1, \dots, n\}$, đặt $e_S = e_{s_1} \wedge \dots \wedge e_{s_k}$, với $e_\varnothing = 1$. Khi đó $\Lambda^k(M)$ tự do với cơ sở gồm các $e_S$ có $|S| = k$. Vậy $\Lambda^k(M)$ có hạng $\binom{n}{k}$, $\Lambda^k(M) = 0$ khi $k > n$, và $\Lambda(M)$ có hạng $2^n$.
:::

::: proof
Theo @lem:talg-words, các tích $e_{i_1} \wedge \dots \wedge e_{i_k}$ sinh ra môđun. Các tích có chỉ số lặp lại bằng $0$, và các tích còn lại bằng $\pm e_S$ theo @eq:talg-anticommute. Để chứng minh tính độc lập, cho $L_S(x_1, \dots, x_k)$ là định thức của các hàng $s_1, \dots, s_k$ của ma trận có các cột $x_1, \dots, x_k$. Nó thay phiên, nên nó là một dạng tuyến tính trên $\Lambda^k(M)$, với $L_S(e_T) = 1$ nếu $T = S$ và bằng $0$ nếu $T \neq S$. Áp dụng $L_S$ cho một quan hệ $\sum_T c_T e_T = 0$, ta được $c_S = 0$.
:::

::: lean thm:talg-exterior-basis
:::

Cùng lập luận về hệ sinh đó cho thấy: nếu $M$ có $n$ phần tử sinh, thì $\Lambda^k(M) = 0$ khi $k > n$.

## Ba chữ cái

::: example ex:talg-lambda-r3 (Đại số ngoài của $R^3$ qua các tập con)
Cho $M = R^3$. Theo @thm:talg-exterior-basis, $\Lambda(R^3)$ có cơ sở gồm $8$ tích
$$ 1, \quad e_1, e_2, e_3, \quad e_{12}, e_{13}, e_{23}, \quad e_{123} , $$
mỗi tích ứng với một tập con của $\{1, 2, 3\}$. Nếu $S$ và $T$ giao nhau, thì $e_S \wedge e_T = 0$. Nếu không, ta sắp xếp các nhân tử bằng các phép đổi chỗ hai nhân tử kề nhau; mỗi cặp $s \in S$, $t \in T$ với $s > t$ cần một phép đổi chỗ, nên
$$ e_S \wedge e_T = (-1)^{N(S, T)} e_{S \cup T} , \qquad N(S, T) = |\{(s, t) \in S \times T : s > t\}| . $$ {#eq:talg-subset-sign}
Chẳng hạn $e_2 \wedge e_{13} = -e_{123}$ và $e_3 \wedge e_{12} = e_{123}$ (@fig:talg-exterior).
:::

::: figure fig:talg-exterior {fig=a6-talg-exterior width=0.95}
(a) Các tích $e_S \wedge e_T$ trong $\Lambda(R^3)$; một ô trống là $0$, và một ô $\pm e_{S \cup T}$ mang dấu của @eq:talg-subset-sign. (b) Các tập con dưới dạng các đỉnh của một hình lập phương.
:::

Vậy các hệ số của $x \wedge y$ trong $\Lambda^2(R^3)$ là các định thức con cấp $2 \times 2$ của ma trận có các cột $x$ và $y$.

## Tổng trực tiếp và ba chuỗi

::: proposition prop:talg-exterior-sum (Đại số ngoài của một tổng trực tiếp) {lean="none: Mathlib không có phép tách đại số ngoài của một tổng trực tiếp thành các tích tensor của các lũy thừa ngoài"}
Cho $M$ và $N$ tự do có hạng hữu hạn. Khi đó với mỗi $k$,
$$ \Lambda^k(M \oplus N) \cong \bigoplus_{i + j = k} \Lambda^i(M) \otimes \Lambda^j(N) , $$
với $(x_1 \wedge \dots \wedge x_i) \otimes (y_1 \wedge \dots \wedge y_j) \mapsto x_1 \wedge \dots \wedge x_i \wedge y_1 \wedge \dots \wedge y_j$.
:::

::: proof
Lấy một cơ sở $e_1, \dots, e_m$ của $M$ và một cơ sở $e_{m+1}, \dots, e_{m+n}$ của $N$. Tách $S$ thành $A = S \cap \{1, \dots, m\}$ và $B = S \setminus A$. Khi đó $e_A \otimes e_B \mapsto e_A \wedge e_B = e_S$, nên theo @thm:tnsm-free và @thm:talg-exterior-basis, một cơ sở được đưa tới một cơ sở.
:::

Kết quả này đúng với mọi môđun $M$ và $N$ [@bourbaki1989]. Một chuỗi lũy thừa ghi lại hạng của cả ba đại số (@fig:talg-hilbert).

::: proposition prop:talg-hilbert-series (Chuỗi Hilbert) {lean="none: chứng minh cần hạng của các thành phần phân bậc và các đẳng thức chuỗi lũy thừa, một phép tính dài mà Lean chưa có"}
Cho $M$ tự do có hạng $n$. Các chuỗi lũy thừa $\sum_k (\operatorname{rank} A^k)\, t^k$ với $A^k = T^k(M)$, $S^k(M)$ và $\Lambda^k(M)$ lần lượt là
$$ \frac{1}{1 - nt} , \qquad \frac{1}{(1 - t)^n} , \qquad (1 + t)^n . $$ {#eq:talg-hilbert}
:::

::: proof
Các hạng là $n^k$, $\binom{n+k-1}{k}$ và $\binom{n}{k}$ (@lem:talg-words, @thm:talg-polynomials, @thm:talg-exterior-basis). Trong $1/(1 - t)^n = (1 + t + t^2 + \dots)^n$, hệ số của $t^k$ đếm các đơn thức bậc $k$. Hai chuỗi còn lại là chuỗi hình học và định lý nhị thức.
:::

::: figure fig:talg-hilbert {fig=a6-talg-hilbert width=0.85}
Hạng của $T^k$, $S^k$ và $\Lambda^k$ của $R^2$ với $k \leq 4$: các hệ số của $1/(1 - 2t)$, $1/(1 - t)^2$ và $(1 + t)^2$.
:::

::: check chk:talg-exterior
1. Trong $\Lambda(\mathbb{Z}^3)$, tính $(e_1 + e_3) \wedge (e_2 - e_1)$ và $e_{13} \wedge e_2$.
2. Tìm hạng của $\Lambda^2(\mathbb{Z}^4)$, và hạng của phần chẵn $\bigoplus_k \Lambda^{2k}(\mathbb{Z}^4)$.
3. Chứng minh rằng $\Lambda^2(\mathbb{Z}/6) = 0$ trên $\mathbb{Z}$.
:::
