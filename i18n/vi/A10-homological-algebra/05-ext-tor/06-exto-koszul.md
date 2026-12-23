---
title: "Phức Koszul của một dãy"
source: content/A10-homological-algebra/05-ext-tor/06-exto-koszul.md
source_hash: "b6ca144c"
translator: agent
reviewed_by: ""
---

## Một giải thức từ một tích tensor

A6 đã lấy giải thức của $k$ trên $k[x, y]$ bằng một phức có các hạng $1, 2, 1$ (@thm:proj-koszul). Tích tensor của các phức cho thấy nó đến từ đâu, và nó cho điều tương tự với $n$ biến. Trong mục này $R$ là một vành giao hoán.

Với $x \in R$ cho $K(x)$ là phức $R \xrightarrow{x} R$ ở các bậc $-1$ và $0$. Với một dãy $x_1, \dots, x_n$ trong $R$ và một $R$-môđun $M$ đặt
$$ K(x_1, \dots, x_n) = K(x_1) \otimes_R \cdots \otimes_R K(x_n), \qquad H_i(x_1, \dots, x_n; M) = H_i(K(x_1, \dots, x_n) \otimes_R M) . $$ {#eq:exto-koszul}
Đây là [[koszul-complex|phức Koszul]] của dãy, và các môđun ở bên phải là *đồng điều Koszul* của nó với hệ số trong $M$.

Cho $e_i$ là phần tử sinh của $K(x_i)$ ở bậc $-1$. Với $S = \{i_1 < \dots < i_p\}$ cho $e_S$ là tích tensor của các $e_i$ với $i \in S$ và của các phần tử sinh $1$ bậc $0$ ở các chỗ còn lại. Các phần tử này là một cơ sở ở bậc $-p$. Các dấu của @def:chcx-tensor-complex cho
$$ d(e_S) = \sum_{j=1}^p (-1)^{j-1} x_{i_j}\, e_{S \setminus \{i_j\}} . $$ {#eq:exto-koszul-d}
Vậy môđun ở bậc $-p$ là $\Lambda^p(R^n)$, với $e_S = e_{i_1} \wedge \dots \wedge e_{i_p}$ (@thm:talg-exterior-basis), và nó tự do có hạng $\binom{n}{p}$ (@fig:exto-koszul). Với $n = 2$ ta được $d(e_{12}) = x_1e_2 - x_2e_1$, như trong A6.

::: figure fig:exto-koszul {fig=a10-exto-koszul width=0.95}
Phức Koszul trên hai và trên ba phần tử. Các đỉnh là các tập $S$, và một cạnh bỏ đi một phần tử của $S$. Các cạnh có màu có dấu $-1$. Mỗi hình vuông có một số lẻ cạnh có màu, nên $d^2 = 0$.
:::

Môđun đồng điều đầu tiên và cuối cùng là
$$ H_0(x_1, \dots, x_n; M) = M/(x_1, \dots, x_n)M, \qquad H_n(x_1, \dots, x_n; M) = \{m \in M : x_im = 0 \text{ với mọi } i\} . $$
Mỗi $x_i$ tác động như $0$ trên mọi môđun đồng điều. Thật vậy $d(e_i \wedge u) = x_iu - e_i \wedge du$, nên $e_i \wedge -$ là một đồng luân từ phép nhân với $x_i$ đến $0$.

## Các dãy chính quy

Một dãy $x_1, \dots, x_n$ là *chính quy* trên $M$ khi với mỗi $i$ phép nhân với $x_i$ là đơn ánh trên $M/(x_1, \dots, x_{i-1})M$. Ví dụ, các biến của $R = k[x_1, \dots, x_n]$ là chính quy trên $R$, vì $R/(x_1, \dots, x_{i-1})$ là một vành đa thức theo các biến còn lại.

::: lemma lem:exto-koszul-step (Thêm một phần tử) {lean="none: phát biểu dùng phức Koszul như một giải thức, mà Mathlib không có"}
Cho $C$ là một phức các $R$-môđun và $y \in R$. Với mọi $i$ có một dãy khớp
$$ 0 \to H_i(C)/yH_i(C) \to H_i(K(y) \otimes_R C) \to \{h \in H_{i-1}(C) : yh = 0\} \to 0 . $$ {#eq:exto-koszul-step}
:::

::: proof
Bậc $0$ của $K(y)$ là một phức con. Vậy $C$ là một phức con của $K(y) \otimes_R C$, và thương là $C[1]$. Cho $c \in C$ là một chu trình, và cho $e$ là phần tử sinh của $K(y)$ ở bậc $-1$. Phần tử $e \otimes c$ nâng $c$, và $d(e \otimes c) = yc$. Vậy ánh xạ nối $H_{i-1}(C) \to H_{i-1}(C)$ là phép nhân với $y$ (@prop:lexh-delta-formula). Dãy khớp dài cho điều cần chứng minh.
:::

::: theorem thm:exto-koszul-regular (Phức Koszul của một dãy chính quy) {lean="none: chứng minh cần tính khớp của phức Koszul của một dãy chính quy, mà Mathlib không có"}
Cho $x_1, \dots, x_n$ là chính quy trên $M$. Khi đó $H_i(x_1, \dots, x_n; M) = 0$ với $i > 0$. Với $M = R$ phức $K(x_1, \dots, x_n)$ là một giải thức tự do của $R/(x_1, \dots, x_n)$.
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$ phức là $M$ ở bậc $0$. Cho $C = K(x_1, \dots, x_{n-1}) \otimes_R M$. Thứ tự của các nhân tử không quan trọng, sai khác đẳng cấu (@exr:chcx-swap), nên $K(x_1, \dots, x_n) \otimes_R M \cong K(x_n) \otimes_R C$. Theo quy nạp $H_i(C) = 0$ với $i > 0$ và $H_0(C) = M/(x_1, \dots, x_{n-1})M$. Trong @eq:exto-koszul-step cả hai số hạng ngoài đều là $0$ với $i \geq 2$. Với $i = 1$ số hạng bên trái là $0$, và số hạng bên phải là hạt nhân của $x_n$ trên $H_0(C)$, và nó là $0$.
:::

Phức Koszul không thấy thứ tự của dãy, nhưng điều kiện chính quy thì thấy. Vậy mệnh đề đảo của định lý là sai nói chung (@exr:exto-order).

::: corollary cor:exto-koszul-tor (Tor và Ext của trường trên vành đa thức) {lean="none: phát biểu dùng phức Koszul như một giải thức, mà Mathlib không có"}
Cho $k$ là một trường và $S = k[x_1, \dots, x_n]$, và cho các biến tác động lên $k$ như $0$.

1. $\operatorname{Tor}_i^S(k, M) \cong H_i(x_1, \dots, x_n; M)$ với mọi $S$-môđun $M$, và nhóm này là $0$ với $i > n$.
2. $\operatorname{Tor}_i^S(k, k) \cong \Lambda^i(k^n)$, và $\operatorname{Ext}_S^i(k, k)$ có số chiều $\binom{n}{i}$ trên $k$.
3. $\operatorname{pd}_S k = n$.
:::

::: proof
Phức $K = K(x_1, \dots, x_n)$ là một giải thức tự do của $k = S/(x_1, \dots, x_n)$ có độ dài $n$. Vậy $\operatorname{Tor}_i^S(k, M) = H_i(K \otimes_S M)$. Với $M = k$ các vi phân của $K \otimes_S k$ và của $\operatorname{Hom}(K, k)$ là $0$, vì các ma trận của chúng có các phần tử $\pm x_i$ và $0$. Các số chiều là số chiều của các số hạng. Vì $\operatorname{Ext}_S^n(k, k) \neq 0$, độ dài $n$ là nhỏ nhất (@prop:exto-dimension).
:::

Với $n = 2$ các số chiều của $\operatorname{Tor}_i^S(k, k)$ là $1, 2, 1$.

::: check chk:exto-koszul
1. Viết phức Koszul trên $(a, b, c)$ với ba ma trận.
2. Tìm $H_i(2; \mathbb{Z}/4)$ với mọi $i$. $2$ có chính quy trên $\mathbb{Z}/4$ không?
3. Cho iđêan $(x_1, \dots, x_n)$ là toàn bộ $R$. Chỉ ra rằng đồng điều Koszul là $0$ ở mọi bậc.
:::
