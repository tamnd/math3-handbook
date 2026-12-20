---
title: Nguyên tử và đại số Boole hữu hạn
source: content/F2-logic/02-boolean-algebras-sat/04-bool-atoms.md
source_hash: "9aa30ebe"
translator: agent
reviewed_by: ""
---

Trong $\mathcal{P}(X)$, mỗi tập là hợp của các tập một phần tử nằm trong nó. Mục này tìm những viên gạch như vậy trong mỗi đại số Boole hữu hạn, và chứng minh rằng một đại số Boole hữu hạn thực chất là một tập lũy thừa.

## Nguyên tử

::: definition def:bool-atom (Nguyên tử)
Một **nguyên tử** của một đại số Boole $B$ là một phần tử $a \neq 0$ sao cho $b \leq a$ kéo theo $b = 0$ hoặc $b = a$. Ta viết $\operatorname{At}(B)$ cho tập các nguyên tử.
:::

::: lean def:bool-atom
:::

Các nguyên tử của $\mathcal{P}(X)$ là các tập $\{x\}$ với $x \in X$, và nguyên tử của $\mathbf{2}$ là 1. Trong $\mathcal{L}_V$ với $V = \{p_1, \dots, p_n\}$, các nguyên tử là $2^n$ lớp $[\mu_v]$ của các phép hội trong chứng minh của @thm:bool-normal-form. Mỗi lớp được thỏa bởi đúng một phép gán trên $V$, và một công thức nằm dưới nó được thỏa bởi phép gán đó hoặc không được phép gán nào thỏa. @fig:bool-cube vẽ $\mathcal{P}(\{a, b, c\})$ với ba nguyên tử của nó.

::: figure fig:bool-cube {fig=f2-bool-cube width=0.55}
Đại số Boole $\mathcal{P}(\{a, b, c\})$ vẽ thành một hình lập phương, với $\varnothing$ ở đáy và $\{a, b, c\}$ ở đỉnh. Một cạnh đi lên từ $A$ đến $A \cup \{x\}$. Ba nguyên tử $\{a\}$, $\{b\}$ và $\{c\}$ nằm ở mức thứ nhất, và mỗi phần tử là hợp của các nguyên tử nằm dưới nó.
:::

::: lemma lem:bool-atom-split (Nguyên tử và phần bù)
Cho $a$ là một nguyên tử và $b$ là một phần tử của $B$. Khi đó đúng một trong hai điều $a \leq b$ và $a \leq b'$ xảy ra. Hai nguyên tử khác nhau $a$ và $c$ có $a \wedge c = 0$.
:::

::: proof
Vì $a \wedge b \leq a$ nên hoặc $a \wedge b = a$, và khi đó $a \leq b$, hoặc $a \wedge b = 0$. Trong trường hợp thứ hai $a = a \wedge (b \vee b') = (a \wedge b) \vee (a \wedge b') = a \wedge b'$, nên $a \leq b'$. Hai điều không thể cùng xảy ra, vì khi đó $a \leq b \wedge b' = 0$. Với hai nguyên tử, $a \wedge c \leq a$, nên $a \wedge c$ là $0$ hoặc $a$; nếu nó là $a$ thì $0 \neq a \leq c$ và do đó $a = c$.
:::

::: lean lem:bool-atom-split
:::

Nếu $B$ hữu hạn và $b \neq 0$ thì có một nguyên tử nằm dưới $b$: trong hữu hạn phần tử khác không nằm dưới $b$, lấy một phần tử không có phần tử khác không nào khác nằm dưới nó.

## Biểu diễn các đại số hữu hạn

::: definition def:bool-homomorphism (Đồng cấu đại số Boole)
Một **đồng cấu đại số Boole** là một hàm $h \colon B \to C$ với $h(a \vee b) = h(a) \vee h(b)$, $h(a \wedge b) = h(a) \wedge h(b)$, $h(a') = h(a)'$, $h(0) = 0$ và $h(1) = 1$. Một đẳng cấu là một đồng cấu song ánh.
:::

::: lean def:bool-homomorphism
:::

Theo luật De Morgan, một hàm giữ $\wedge$ và phần bù thì cũng giữ $\vee$, vì $a \vee b = (a' \wedge b')'$. Nó cũng giữ 0 và 1, vì $0 = a \wedge a'$ và $1 = 0'$.

::: theorem thm:bool-finite-representation (Đại số Boole hữu hạn)
Cho $B$ là một đại số Boole hữu hạn và $A = \operatorname{At}(B)$. Hàm $h(b) = \{a \in A : a \leq b\}$ là một đẳng cấu từ $B$ lên $\mathcal{P}(A)$. Vậy $B$ có $2^n$ phần tử, với $n$ là số nguyên tử.
:::

::: proof
Với mỗi nguyên tử $a$, $a \leq b \wedge c$ khi và chỉ khi $a \leq b$ và $a \leq c$, nên $h(b \wedge c) = h(b) \cap h(c)$. Theo @lem:bool-atom-split, $h(b') = A \setminus h(b)$. Vậy $h$ là một đồng cấu.

Ta chứng minh mỗi $b$ là hợp $c$ của các nguyên tử thuộc $h(b)$. Mỗi nguyên tử của $h(b)$ nằm dưới $b$, nên $c \leq b$. Nếu $b \wedge c' \neq 0$ thì có một nguyên tử $a$ nằm dưới $b \wedge c'$. Khi đó $a \leq b$, nên $a \in h(b)$ và $a \leq c$; và $a \leq c'$. Điều này mâu thuẫn với @lem:bool-atom-split. Vậy $b \wedge c' = 0$, và $b = b \wedge (c \vee c') = b \wedge c$, tức là $b \leq c$. Do đó $b = c$, và $h(b) = h(b_1)$ cho $b = b_1$: $h$ là đơn ánh.

Với mỗi $S \subseteq A$, gọi $b$ là hợp của $S$. Mỗi nguyên tử của $S$ nằm dưới $b$. Nếu một nguyên tử $a \notin S$ nằm dưới $b$ thì theo tính phân phối, $a = a \wedge b$ là hợp của các phần tử $a \wedge s$ với $s \in S$, và mỗi phần tử này bằng 0 theo @lem:bool-atom-split, mâu thuẫn. Vậy $h(b) = S$, và $h$ là toàn ánh.
:::

::: lean thm:bool-finite-representation
:::

Trường hợp vô hạn thì khác. Đại số Boole của các tập con hữu hạn và đối hữu hạn của $\mathbb{N}$ có các nguyên tử $\{n\}$. Cùng hàm $h$ đó ánh xạ nó vào $\mathcal{P}(\mathbb{N})$, nhưng không phải toàn ánh, vì tập các số chẵn không phải là một giá trị (@exr:bool-finite-cofinite). Còn $\mathcal{L}_V$ với $V$ vô hạn đếm được thì không có nguyên tử nào (@exr:bool-atomless).

## Đại số Boole tự do

Với $V = \{p_1, \dots, p_n\}$, đại số $\mathcal{L}_V$ có $2^n$ nguyên tử, nên theo @thm:bool-finite-representation nó có $2^{2^n}$ phần tử. Chúng ứng với $2^{2^n}$ hàm Boole của @prop:plf-truth-function-count, và mỗi phần tử là hợp của các nguyên tử nằm dưới nó, chính là DNF của @thm:bool-normal-form. Vậy định lý dạng chuẩn là định lý biểu diễn hữu hạn cho $\mathcal{L}_V$.

Mỗi phép gán chân trị $v$ cho một đồng cấu $\mathcal{L}_V \to \mathbf{2}$, cụ thể là $[\varphi] \mapsto \overline{v}(\varphi)$. Đồng cấu này được định nghĩa tốt, vì các công thức tương đương có cùng giá trị, và nó giữ các phép toán theo các bảng chân trị. Theo chiều ngược lại, một đồng cấu $g \colon \mathcal{L}_V \to \mathbf{2}$ cho phép gán $v(p) = g([p])$, và bằng quy nạp theo công thức, $g([\varphi]) = \overline{v}(\varphi)$ với mọi $\varphi$. Vậy các đồng cấu vào $\mathbf{2}$ chính là các phép gán chân trị. Tổng quát hơn, mỗi hàm từ $V$ vào một đại số Boole $C$ mở rộng thành đúng một đồng cấu $\mathcal{L}_V \to C$, và vì lý do này $\mathcal{L}_V$ được gọi là đại số Boole tự do trên $V$.

::: check chk:bool-atoms
1. Một đại số Boole hữu hạn có thể có bao nhiêu phần tử trong các số sau: 6, 8, 16, 24?
2. Viết $\{a, c\}$ thành hợp của các nguyên tử của $\mathcal{P}(\{a, b, c\})$.
3. Ánh xạ $\mathcal{P}(\{a, b\}) \to \mathbf{2}$ với $h(A) = 1$ khi và chỉ khi $a \in A$ có phải là một đồng cấu không?
:::
