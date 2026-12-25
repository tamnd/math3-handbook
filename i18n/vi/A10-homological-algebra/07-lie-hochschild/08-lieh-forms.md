---
title: "Vành đa thức và dạng vi phân"
source: content/A10-homological-algebra/07-lie-hochschild/08-lieh-forms.md
source_hash: "675f9d81"
translator: agent
reviewed_by: ""
---

## Đồng điều Hochschild

Một song môđun $M$ cũng là một $A^e$-môđun phải, với $m(a \otimes b) = bma$. **Đồng điều Hochschild** của $A$ là
$$ HH_n(A, M) = \operatorname{Tor}_n^{A^e}(M, A), \qquad HH_n(A) = HH_n(A, A) . $$ {#eq:lieh-homology}
Với giải thức @eq:lieh-bar, nó là đồng điều của phức có các số hạng $M \otimes_k A^{\otimes n}$ và vi phân
$$ \begin{aligned} b(m \otimes a_1 \otimes \dots \otimes a_n) = {} & ma_1 \otimes a_2 \otimes \dots \otimes a_n + \sum_{i=1}^{n-1} (-1)^i m \otimes \dots \otimes a_ia_{i+1} \otimes \dots \\ & + (-1)^n a_nm \otimes a_1 \otimes \dots \otimes a_{n-1} . \end{aligned} $$ {#eq:lieh-b-homology}
Với $n = 1$, đây là $m \otimes a \mapsto ma - am$. Vậy $HH_0(A) = A/[A, A]$, trong đó $[A, A]$ là không gian sinh bởi mọi $ab - ba$. Với các ma trận, đây là vết (@exr:lieh-trace).

## Vành đa thức

::: theorem thm:lieh-polynomial (Vành đa thức) {lean="none: phát biểu dùng đối đồng điều Hochschild, mà Mathlib không có"}
Cho $S = k[x_1, \dots, x_n]$. Khi đó $HH_q(S)$ và $HH^q(S)$ đẳng cấu với $S \otimes_k \Lambda^q(k^n)$ với mọi $q$. Vậy chúng là các $S$-môđun tự do có hạng $\binom{n}{q}$.
:::

::: proof
Ta có $S^e = S \otimes_k S = k[x_1, \dots, x_n, y_1, \dots, y_n]$, trong đó $y_i$ là $x_i$ ở nhân tử thứ hai. Phép nhân $S^e \to S$ là toàn ánh, và hạt nhân của nó sinh bởi $x_1 - y_1, \dots, x_n - y_n$. Các phần tử này cùng $y_1, \dots, y_n$ lại là các biến của một vành đa thức, nên chúng lập thành một dãy chính quy. Theo @thm:exto-koszul-regular, phức Koszul $K$ của chúng là một giải thức của $S$ gồm các $S^e$-môđun tự do, với $K_q = S^e \otimes_k \Lambda^q(k^n)$. Trên môđun $S$, mỗi $x_i - y_i$ tác động như $0$. Vậy mọi vi phân của $S \otimes_{S^e} K$ và của $\operatorname{Hom}_{S^e}(K, S)$ là $0$.
:::

Viết $dx_1, \dots, dx_n$ cho cơ sở của $k^n$ trong trường hợp đồng điều. Khi đó một phần tử của $HH_q(S)$ là một *dạng vi phân* $\sum g\,dx_{i_1} \wedge \dots \wedge dx_{i_q}$ với $g \in S$, như trong @fig:lieh-koszul. Cơ sở của $HH^1(S)$ gồm các phép suy dẫn $\partial/\partial x_i$.

::: figure fig:lieh-koszul {fig=a10-lieh-koszul width=0.9}
Giải thức Koszul của $S = k[x_1, x_2]$ trên $S \otimes_k S$, với $u_i = x_i - y_i$. Sau tích tensor với $S$, mọi $u_i$ là $0$, và các số hạng là các hàm, các dạng bậc $1$ và các dạng bậc $2$.
:::

Điều tương tự đúng khi các không điểm của các phương trình lập thành một đa tạp trơn. Cho $A = k[x_1, \dots, x_n]/(f_1, \dots, f_c)$, và giả sử các định thức con cỡ $c$ của ma trận $(\partial f_i/\partial x_j)$ sinh ra iđêan $A$. Cho $\Omega^1_A$ là $A$-môđun với các phần tử sinh $dx_1, \dots, dx_n$ và các hệ thức $\sum_j (\partial f_i/\partial x_j)\,dx_j = 0$. Với $a \in A$, cho $da = \sum_j (\partial a/\partial x_j)\,dx_j$.

::: theorem thm:lieh-hkr (Hochschild, Kostant và Rosenberg) {lean="none: phát biểu dùng đối đồng điều Hochschild, mà Mathlib không có"}
Với $A$ như trên, ánh xạ
$$ a_0\,da_1 \wedge \dots \wedge da_q \mapsto \sum_{\pi} \operatorname{sgn}(\pi)\, a_0 \otimes a_{\pi(1)} \otimes \dots \otimes a_{\pi(q)} , $$ {#eq:lieh-hkr}
với tổng trên mọi hoán vị $\pi$ của $1, \dots, q$, cho một đẳng cấu $\Lambda^q_A(\Omega^1_A) \to HH_q(A)$ với mỗi $q \geq 0$.
:::

Ta không chứng minh định lý này. Chứng minh đầu tiên ở trong [@hochschildkostantrosenberg1962], và [@loday1998, Section 3.4] có một chứng minh cho các đại số trơn.

## Một điểm có bội hai

Đại số $A = k[x]/(x^2)$ không thỏa điều kiện về các đạo hàm, vì $2x$ không sinh ra $A$.

::: proposition prop:lieh-dual-numbers (Các số đối ngẫu) {lean="none: phát biểu dùng đối đồng điều Hochschild, mà Mathlib không có"}
Cho $A = k[x]/(x^2)$. Nếu $2 \neq 0$ trong $k$, thì các số chiều của $HH^0(A), HH^1(A), HH^2(A), \dots$ là $2, 1, 1, 1, \dots$. Nếu $2 = 0$ trong $k$, thì chúng là $2, 2, 2, 2, \dots$. Các nhóm $HH_n(A)$ có cùng các số chiều.
:::

::: proof
Ở đây $A^e = k[x, y]/(x^2, y^2)$, có số chiều $4$. Ta có $(x - y)(x + y) = 0$. Mỗi iđêan trong hai iđêan $(x - y)$ và $(x + y)$ có số chiều $2$, với các cơ sở $x - y, xy$ và $x + y, xy$. Vậy hạt nhân của $x - y$ có số chiều $4 - 2 = 2$ và chứa $(x + y)$, do đó nó là $(x + y)$. Tương tự, hạt nhân của $x + y$ là $(x - y)$. Hạt nhân của $A^e \to A$ là $(x - y)$. Vậy
$$ \cdots \xrightarrow{x - y} A^e \xrightarrow{x + y} A^e \xrightarrow{x - y} A^e \to A \to 0 $$ {#eq:lieh-periodic}
là một giải thức tự do. Trên $A$, phần tử $x - y$ tác động như $0$ và $x + y$ như $2x$. Vậy $\operatorname{Hom}_{A^e}(-, A)$ cho phức $A \to A \to A \to \cdots$ với các ánh xạ $0, 2x, 0, 2x, \dots$, và tích tensor với $A$ cho cùng các ánh xạ theo chiều ngược lại. Nếu $2 \neq 0$, thì hạt nhân và ảnh của $2x$ đều là $kx$, có số chiều $1$. Nếu $2 = 0$, thì mọi ánh xạ là $0$.
:::

::: algorithm alg:lieh-hochschild (Đối đồng điều Hochschild từ các hằng số cấu trúc)
Đầu vào: các số $c_{ij}^l$ với $e_ie_j = \sum_l c_{ij}^le_l$ với một cơ sở $e_1, \dots, e_r$ của $A$, và một bậc $N$. Đầu ra: $\dim HH^n(A)$ với $n \leq N$.

1. Với $n \leq N + 1$, đánh số các cặp $(I, l)$, trong đó $I$ là một danh sách gồm $n$ chỉ số từ $1$ đến $r$. Một đối xích $f$ là danh sách các hệ số của $e_l$ trong $f(e_{i_1}, \dots, e_{i_n})$. Có $r^{n+1}$ hệ số như vậy.
2. Với $n \leq N$, viết ma trận của $b\colon C^n \to C^{n+1}$ theo @eq:lieh-b.
3. Với các hạng $r_n$ và $r_{-1} = 0$, trả về $r^{n+1} - r_n - r_{n-1}$ với mỗi $n$.
:::

Ma trận có $r^{n+2}$ hàng, nên cách này dành cho các trường hợp nhỏ. Hàm `Hochschild` của `examples/A10/lieh` cho kết quả trên $\mathbb{Q}$:

| Đại số | $HH^0$ | $HH^1$ | $HH^2$ | $HH^3$ |
| --- | --- | --- | --- | --- |
| $k \times k$ | 2 | 0 | 0 | 0 |
| $k[x]/(x^2)$ | 2 | 1 | 1 | 1 |
| $k[x]/(x^2 - 1)$ | 2 | 0 | 0 | 0 |
| $M_2(k)$ | 1 | 0 | 0 | 0 |

::: check chk:lieh-forms
1. Tính $HH_0(A)$ với các ma trận $2 \times 2$ tam giác trên.
2. @eq:lieh-hkr cho gì với $S = k[x]$ và $q = 1$?
3. Tìm $\dim HH^n$ của $k[x]/(x^2 - 1)$ trong đặc số $2$ với mọi $n$.
:::
