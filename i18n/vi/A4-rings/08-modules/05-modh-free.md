---
title: Môđun tự do
source: content/A4-rings/08-modules/05-modh-free.md
source_hash: "1963dbcf"
translator: agent
reviewed_by: ""
---

## Cơ sở

Các thuật ngữ của A1 được chuyển sang. Một họ $(e_i)_{i \in I}$ các phần tử của một $R$-môđun $M$ *sinh ra* $M$ khi mọi phần tử là một tổ hợp $r_1 e_{i_1} + \dots + r_k e_{i_k}$ của hữu hạn phần tử trong họ. Họ đó *độc lập tuyến tính* khi một tổ hợp như vậy của các $e_i$ phân biệt bằng $0$ chỉ khi mọi hệ số của nó bằng $0$. Một *cơ sở* là một họ độc lập tuyến tính sinh ra $M$.

::: definition def:modh-free (Môđun tự do)
Một $R$-môđun là một **môđun tự do** khi nó có một cơ sở.
:::

::: lean def:modh-free
:::

Nếu $(e_i)$ là một cơ sở của $M$, thì mỗi $m \in M$ là một tổ hợp của các $e_i$ theo đúng một cách, như trong A1. Vậy $M$ đẳng cấu với tổng trực tiếp của các bản sao của $R$, mỗi bản cho một $i$. Khi cơ sở có $n$ phần tử, $M \cong R^n$.

::: example ex:modh-free (Tự do và không tự do)
1. $R^n$ tự do, với cơ sở $e_1, \dots, e_n$ gồm các cột chuẩn. $R[x]$ tự do, với cơ sở $1, x, x^2, \dots$.
2. Một nhóm abel tự do của A3, Chương 8 là một $\mathbb{Z}$-môđun tự do, và ngược lại.
3. Với $n \geq 2$, $\mathbb{Z}/n$ không tự do trên $\mathbb{Z}$. Mỗi phần tử $m$ có $nm = 0$ với $n \neq 0$, nên không phần tử nào độc lập tuyến tính, và môđun duy nhất có cơ sở rỗng là $0$.
4. Vành $\mathbb{Z}/6$ tự do như một môđun trên chính nó, với cơ sở $1$. Môđun con $\{0, 2, 4\}$ của nó không tự do trên $\mathbb{Z}/6$: mỗi phần tử $m$ của nó có $3m = 0$ với $3 \neq 0$ trong $\mathbb{Z}/6$.
:::

Vậy một môđun con của một môđun tự do không nhất thiết tự do. Trên một miền iđêan chính thì nó tự do, theo Chương 9.

::: pitfall pit:modh-basis (Tập sinh và tập độc lập)
Trong một không gian vectơ, mọi tập sinh đều chứa một cơ sở, và mọi tập độc lập đều nằm trong một cơ sở. Trên $\mathbb{Z}$ cả hai đều sai. Tập $\{2, 3\}$ sinh ra $\mathbb{Z}$, vì $3 - 2 = 1$, nhưng nó không độc lập, vì $3 \cdot 2 - 2 \cdot 3 = 0$. Không tập con nào của nó là một cơ sở: $\{2\}$ và $\{3\}$ đều không phải tập sinh. Tập $\{2\}$ độc lập, nhưng nó không nằm trong cơ sở nào. Các cơ sở duy nhất của $\mathbb{Z}$ là $\{1\}$ và $\{-1\}$.
:::

## Tính chất phổ dụng

Ý nghĩa của một cơ sở là các ánh xạ đi ra từ một môđun tự do có thể được dựng một cách tự do.

::: theorem thm:modh-free-universal (Ánh xạ đi ra từ một môđun tự do)
Cho $M$ là một $R$-môđun tự do với cơ sở $(e_i)_{i \in I}$, và cho $N$ là một $R$-môđun. Với mỗi họ $(n_i)_{i \in I}$ các phần tử của $N$ có đúng một đồng cấu $\varphi: M \to N$ với $\varphi(e_i) = n_i$ với mọi $i$.
:::

::: proof
Mỗi $m \in M$ bằng $\sum_i r_i e_i$ với đúng một họ $(r_i)$ chỉ có hữu hạn $r_i \neq 0$. Đặt $\varphi(m) = \sum_i r_i n_i$. Ánh xạ này được xác định tốt nhờ tính duy nhất của các $r_i$. Nó là một đồng cấu, vì các hệ số của $m + m'$ và của $rm$ là $r_i + r'_i$ và $r r_i$. Nó biến $e_i$ thành $n_i$. Mọi đồng cấu $\psi$ với $\psi(e_i) = n_i$ có $\psi(m) = \sum_i r_i \psi(e_i) = \varphi(m)$, nên $\varphi$ là đồng cấu duy nhất.
:::

::: lean thm:modh-free-universal
:::

Định lý cho thấy mọi môđun là một thương của một môđun tự do.

::: proposition prop:modh-quotient-of-free (Mọi môđun là một thương của một môđun tự do)
Cho $(m_i)_{i \in I}$ là một họ sinh ra $R$-môđun $M$, và cho $F$ tự do với cơ sở $(e_i)_{i \in I}$. Đồng cấu $\pi: F \to M$ với $\pi(e_i) = m_i$ là toàn ánh, và $M \cong F / \ker \pi$. Nếu $M$ được sinh bởi $n$ phần tử, thì $M \cong R^n / K$ với một môđun con $K$ của $R^n$.
:::

::: proof
Ánh xạ $\pi$ tồn tại theo @thm:modh-free-universal. Ảnh của nó chứa mọi $m_i$, nên nó là $M$. Áp dụng định lý đẳng cấu thứ nhất (@thm:modh-isomorphism-theorems).
:::

::: lean prop:modh-quotient-of-free
:::

## Ma trận

Một đồng cấu $\varphi: R^m \to R^n$ được cố định bởi các cột $\varphi(e_1), \dots, \varphi(e_m)$ của $R^n$. Đặt chúng cạnh nhau thành một ma trận $A$ cỡ $n \times m$ trên $R$. Khi đó $\varphi(v) = Av$ với mọi cột $v$.

::: proposition prop:modh-free-matrices (Đồng cấu của môđun tự do là ma trận)
Ánh xạ $A \mapsto (v \mapsto Av)$ là một đẳng cấu $R$-môđun từ các ma trận cỡ $n \times m$ trên $R$ đến $\operatorname{Hom}_R(R^m, R^n)$. Hợp của $v \mapsto Bv$ và $v \mapsto Av$ là $v \mapsto ABv$. Ánh xạ $v \mapsto Av$ trên $R^n$ là một đẳng cấu khi và chỉ khi $\det A$ là một phần tử khả nghịch của $R$.
:::

::: proof
Theo @thm:modh-free-universal mỗi đồng cấu đến từ đúng một ma trận, ma trận gồm các cột $\varphi(e_j)$ của nó. Tổng, bội vô hướng và phép hợp khớp nhau, như trong A1. Với phần cuối, định thức và ma trận phụ hợp được định nghĩa trên mọi vành giao hoán bằng cùng các công thức như trên một trường. Các đồng nhất thức $\det(AB) = \det A \det B$ và $A \operatorname{adj}(A) = \operatorname{adj}(A) A = (\det A) I$ cũng đúng ở đó. Mỗi phần tử của mỗi vế là một đa thức theo các phần tử của $A$ và $B$, với hệ số nguyên. Hai vế bằng nhau với mọi phần tử thực, nên chúng bằng nhau như các đa thức, và do đó chúng bằng nhau với các phần tử trong một vành giao hoán bất kỳ. Nếu $\det A = u$ là một phần tử khả nghịch, thì $u^{-1}\operatorname{adj}(A)$ là một nghịch đảo của $A$. Nếu $AB = I$, thì $\det A \det B = 1$, nên $\det A$ là một phần tử khả nghịch.
:::

::: lean prop:modh-free-matrices
:::

Vậy các tự đẳng cấu của $\mathbb{Z}^n$ là các ma trận nguyên có định thức $\pm 1$, như trong A3 (@prop:fab-unimodular). Trên $F[x]$ chúng là các ma trận đa thức có định thức là một hằng số khác không.

## Hạng

Trên một trường, một không gian có một cơ sở gồm $m$ vectơ và một cơ sở gồm $n$ vectơ thì $m = n$. Trên một vành giao hoán khác không điều tương tự đúng, và chứng minh đưa câu hỏi về một trường.

Với một iđêan $I$ của $R$ và một môđun $M$, cho $IM$ là môđun con sinh bởi các tích $am$ với $a \in I$ và $m \in M$. Thương $M/IM$ là một môđun trên $R/I$, với $(r + I)(m + IM) = rm + IM$. Phép nhân này được xác định tốt, vì $am \in IM$ với $a \in I$.

::: theorem thm:modh-rank (Hạng được xác định tốt)
Cho $R$ là một vành giao hoán khác không. Nếu $R^m \cong R^n$, thì $m = n$. Vậy mọi cơ sở của một môđun tự do có một cơ sở hữu hạn đều có cùng số phần tử.
:::

::: proof
Vành $R$ có một iđêan tối đại $\mathfrak{m}$, theo @prop:rquo-maximal-exists, và $k = R/\mathfrak{m}$ là một trường (@thm:rquo-prime-maximal). Trong $R^n$ môđun con $\mathfrak{m}R^n$ là tập các cột có mọi phần tử nằm trong $\mathfrak{m}$. Vậy phép rút gọn mỗi phần tử modulo $\mathfrak{m}$ cho một đẳng cấu $R^n / \mathfrak{m}R^n \cong k^n$ giữa các không gian vectơ trên $k$.

Cho $\varphi: R^m \to R^n$ là một đẳng cấu. Nó biến $\mathfrak{m}R^m$ vào $\mathfrak{m}R^n$, vì $\varphi(am) = a\varphi(m)$, và nghịch đảo của nó biến $\mathfrak{m}R^n$ vào $\mathfrak{m}R^m$. Vậy $\varphi$ cảm sinh một đẳng cấu $R^m/\mathfrak{m}R^m \to R^n/\mathfrak{m}R^n$, và đẳng cấu này $k$-tuyến tính. Vậy $k^m \cong k^n$ như các không gian vectơ trên $k$, và $m = n$ theo số chiều của A1.

Nếu $M$ có các cơ sở với $m$ và với $n$ phần tử, thì $R^m \cong M \cong R^n$, và do đó $m = n$.
:::

::: lean thm:modh-rank
:::

::: definition def:modh-rank (Hạng của môđun tự do)
**Hạng của môđun tự do** $M$ có một cơ sở hữu hạn là số phần tử của một cơ sở.
:::

::: lean def:modh-rank
:::

Với $R = \mathbb{Z}$, hạng là hạng của một nhóm abel tự do (A3, @thm:fab-rank-invariant). Chứng minh ở đó rút gọn modulo $2$, đó là cùng chứng minh này với $\mathfrak{m} = 2\mathbb{Z}$.

## Số hữu tỉ không tự do

Một nhóm abel không xoắn không nhất thiết tự do. Các số hữu tỉ là ví dụ tiêu chuẩn.

::: proposition prop:modh-q-not-free (Số hữu tỉ không tự do trên số nguyên)
$\mathbb{Z}$-môđun $\mathbb{Q}$ không tự do.
:::

::: proof
Hai phần tử khác không bất kỳ $a/b$ và $c/d$ của $\mathbb{Q}$ phụ thuộc tuyến tính trên $\mathbb{Z}$:
$$ bc \cdot \frac{a}{b} - ad \cdot \frac{c}{d} = ac - ac = 0 , $$
và $bc \neq 0$. Vậy một cơ sở của $\mathbb{Q}$ có tối đa một phần tử. Nó không rỗng, vì $\mathbb{Q} \neq 0$. Nếu $\{q\}$ là một cơ sở, thì $q \neq 0$ và $\mathbb{Q} = \mathbb{Z}q$. Nhưng $q/2 \notin \mathbb{Z}q$, vì $q/2 = nq$ cho $n = 1/2$.
:::

::: lean prop:modh-q-not-free
:::

@fig:modh-q-not-free cho thấy ý tưởng của chứng minh. Mọi môđun con cyclic $\mathbb{Z}q$ đều thiếu $q/2$, và dãy $\mathbb{Z} \subset \tfrac12\mathbb{Z} \subset \tfrac14\mathbb{Z} \subset \cdots$ không bao giờ dừng bên trong $\mathbb{Q}$. Cùng chứng minh đó cho thấy $\mathbb{Q}$ không hữu hạn sinh trên $\mathbb{Z}$ (@exr:modh-q-not-free).

::: figure fig:modh-q-not-free {fig=a4-modh-q-not-free width=0.8}
Các môđun con $\mathbb{Z}$, $\tfrac12\mathbb{Z}$, $\tfrac14\mathbb{Z}$ và $\tfrac18\mathbb{Z}$ của $\mathbb{Q}$, vẽ trên bốn bản sao của khoảng từ $0$ đến $2$. Mỗi hàng có các điểm của hàng trên, và một điểm mới ở chính giữa mỗi hai điểm đó. Không hàng nào chứa mọi điểm của hàng kế tiếp.
:::

::: check chk:modh-free
1. Tìm một cơ sở của môđun con $\{(a, b) \in \mathbb{Z}^2 : a + b \text{ chẵn}\}$ của $\mathbb{Z}^2$.
2. $\begin{pmatrix} 2 & 3 \\ 1 & 2 \end{pmatrix}$ có phải một tự đẳng cấu của $\mathbb{Z}^2$ không? $\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ thì sao?
3. $\mathbb{Z}[x]$ có tự do trên $\mathbb{Z}$ không? $\mathbb{Z}[\tfrac12]$, tập các phân số $a/2^k$, thì sao?
:::
