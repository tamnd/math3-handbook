---
title: "Đại số Lie lũy linh"
source: content/A9-lie-algebras/03-nilpotent-solvable/03-nsol-nilpotent.md
source_hash: "f71d6b2e"
translator: agent
reviewed_by: ""
---

Cách thứ hai để lặp lại móc là lấy móc với cả $L$ ở mỗi bước.

::: definition def:nsol-lower-central (Dãy tâm dưới của đại số Lie)
Cho $L$ là một đại số Lie. Đặt $L^0 = L$ và $L^{i+1} = [L, L^i]$ với $i \ge 0$. Dãy $L = L^0 \supseteq L^1 \supseteq L^2 \supseteq \dots$ là **dãy tâm dưới của đại số Lie** $L$.
:::

::: lean def:nsol-lower-central
:::

Như với dãy dẫn xuất, mỗi $L^i$ là một iđêan và dãy giảm. A3 viết dãy tâm dưới của một nhóm là $\gamma_1(G) = G$, $\gamma_{i+1}(G) = [G, \gamma_i(G)]$ (@def:solv-lower-central). Vậy $L^i$ ứng với $\gamma_{i+1}(G)$; chỉ số của ta bắt đầu từ $0$, như trong [@humphreys1972, Section 3.2] và trong Mathlib. @fig:nsol-lower-central-n4 vẽ dãy của $\mathfrak{n}_4$ từ @ex:nsol-n4-lower.

::: figure fig:nsol-lower-central-n4 {fig=a9-nsol-lower-central-n4 width=0.9}
Dãy tâm dưới của $\mathfrak{n}_4$ dưới dạng một bậc thang gồm các ô phía trên đường chéo của một ma trận $4 \times 4$. Số hạng $L^i$ là không gian sinh bởi các ô có mức ít nhất $i + 1$, nên bốn số hạng $L^0, L^1, L^2, L^3$ có $6$, $3$, $1$ và $0$ ô.
:::

::: definition def:nsol-nilpotent (Đại số Lie lũy linh)
Một đại số Lie $L$ là một **đại số Lie lũy linh** khi $L^n = 0$ với một $n \ge 0$ nào đó.
:::

::: lean def:nsol-nilpotent
:::

Vậy $L$ lũy linh khi mọi móc $[x_1, [x_2, [\dots, [x_n, y] \dots]]]$ triệt tiêu. A3 gọi một nhóm là lũy linh khi nó có một dãy tâm (@def:solv-nilpotent). Tương tự, $L$ lũy linh khi và chỉ khi nó có một dãy iđêan $L = L_0 \supseteq L_1 \supseteq \dots \supseteq L_n = 0$ với $[L, L_i] \subseteq L_{i+1}$. Nếu có một dãy như thế, thì $L^i \subseteq L_i$ bằng quy nạp, và dãy tâm dưới là một dãy như thế.

::: example ex:nsol-nilpotent-examples (Lũy linh và không lũy linh)
1. Một đại số Lie abel có $L^1 = 0$, nên nó lũy linh.
2. Trong $\mathfrak{n}_n$, quy tắc về mức cho $L^i \subseteq N_{i+1}$, và $N_n = 0$. Vậy $\mathfrak{n}_n$ lũy linh với $L^{n-1} = 0$. Với $n = 3$ đây là đại số Heisenberg của Chương 1, với $[E_{12}, E_{23}] = E_{13}$ và $E_{13}$ nằm trong tâm.
3. Lấy $L = \mathfrak{b}_2$, với cơ sở $E_{11}, E_{22}, E_{12}$. Các móc là $[E_{11}, E_{12}] = E_{12}$, $[E_{22}, E_{12}] = -E_{12}$ và $[E_{11}, E_{22}] = 0$. Vậy $L^1 = k E_{12}$ và $L^2 = [L, k E_{12}] = k E_{12}$ một lần nữa. Dãy tâm dưới đứng yên ở $k E_{12}$, và $\mathfrak{b}_2$ không lũy linh. Dãy dẫn xuất của nó là $\mathfrak{b}_2, k E_{12}, 0$, nên nó giải được.
4. Tương tự $[\mathfrak{b}_n, \mathfrak{n}_n] = \mathfrak{n}_n$ với $n \ge 2$, vì $[E_{ii}, E_{ij}] = E_{ij}$ với $i < j$. Vậy $\mathfrak{b}_n$ không lũy linh với $n \ge 2$.
:::

::: algorithm alg:nsol-lower-central (Dãy tâm dưới của một đại số Lie các ma trận)
Đầu vào: các ma trận $x_1, \dots, x_m$ trong $\mathfrak{gl}_n(\mathbb{Q})$ mà không gian sinh $L$ của chúng là một đại số Lie. Đầu ra: các số chiều của $L^0, L^1, \dots$, đến số hạng đầu tiên bằng $0$ hoặc bằng số hạng đứng trước.

1. rút gọn theo hàng các $x_j$ thành một cơ sở $A$ của $L$, và đặt $B = A$.
2. lập các móc $[a, b]$ với mọi $a$ trong $A$ và $b$ trong $B$, và rút gọn theo hàng chúng thành một cơ sở $B'$ của $[L, L^i]$.
3. ghi lại $|B'|$. Nếu $B'$ rỗng hoặc $|B'| = |B|$, dừng lại. Nếu không, thay $B$ bằng $B'$ và trở lại bước 2.
:::

Như trước, các số chiều bằng nhau có nghĩa là dãy không đổi từ đó trở đi, và khi đó $L$ không lũy linh.

```go file=examples/A9/series/series.go region=lower-central
l := Basis(ls)
cur := l
dims := []int{len(cur)}
for len(cur) > 0 {
    next := BracketSpace(l, cur) // L^(i+1) = [L, L^i]
    dims = append(dims, len(next))
    if len(next) == len(cur) {
        break
    }
    cur = next
}
```

Mệnh đề tiếp theo theo sát A3, @prop:solv-nilpotent-solvable.

::: proposition prop:nsol-nilpotent-solvable (Đại số lũy linh thì giải được)
Cho $L$ là một đại số Lie. Khi đó $L^{(i)} \subseteq L^i$ với mọi $i$. Vậy mọi đại số Lie lũy linh đều giải được.
:::

::: proof
Với $i = 0$ cả hai vế đều là $L$. Nếu $L^{(i)} \subseteq L^i$, thì $L^{(i+1)} = [L^{(i)}, L^{(i)}] \subseteq [L, L^i] = L^{i+1}$. Nếu $L^n = 0$, thì $L^{(n)} = 0$.
:::

::: lean prop:nsol-nilpotent-solvable
:::

Chiều ngược lại không đúng: $\mathfrak{b}_2$ giải được và không lũy linh. @fig:nsol-series-table liệt kê cả hai dãy cho $\mathfrak{b}_n$ và $\mathfrak{n}_n$. Dãy dẫn xuất của $\mathfrak{n}_n$ đi qua $N_1, N_2, N_4, N_8, \dots$. Thật vậy $[N_a, N_a] = N_{2a}$, vì mỗi đơn vị ma trận $E_{ij}$ có mức ít nhất $2a$ là $[E_{i,i+a}, E_{i+a,j}]$, móc của hai đơn vị ma trận trong $N_a$. Vậy dãy này giảm nhanh hơn nhiều so với dãy tâm dưới $N_1, N_2, N_3, \dots$.

::: figure fig:nsol-series-table {fig=a9-nsol-series-table width=0.95}
Các số chiều của hai dãy của $\mathfrak{b}_n$ và $\mathfrak{n}_n$ với $n = 3, 4, 5, 6$, tính bằng @alg:nsol-derived-series và @alg:nsol-lower-central. Một ô tô đậm kết thúc bằng $0$, nên nó thuộc về một đại số giải được hoặc lũy linh. Dãy tâm dưới của $\mathfrak{b}_n$ dừng ở $\mathfrak{n}_n$, có số chiều $n(n-1)/2$.
:::

::: proposition prop:nsol-center (Tâm của một đại số lũy linh)
Cho $L$ là một đại số Lie.

1. Nếu $L$ lũy linh và $L \ne 0$, thì $Z(L) \ne 0$.
2. Nếu $L/Z(L)$ lũy linh, thì $L$ lũy linh.
:::

::: proof
1. Cho $L^n = 0$, và gọi $m$ là chỉ số lớn nhất với $L^m \ne 0$. Khi đó $[L, L^m] = L^{m+1} = 0$, nên mọi phần tử của $L^m$ nằm trong tâm, và $0 \ne L^m \subseteq Z(L)$.
2. Cho $\pi \colon L \to L/Z(L)$ là ánh xạ thương. Như trong phần 2 của @prop:nsol-solvable-closed, $\pi(L^i) = (L/Z(L))^i$ với mọi $i$. Nếu $(L/Z(L))^n = 0$, thì $L^n \subseteq Z(L)$, và $L^{n+1} = [L, L^n] \subseteq [L, Z(L)] = 0$.
:::

::: lean prop:nsol-center
:::

Phần 1 không đúng cho các đại số giải được. Trong đại số với $[x, y] = y$, một phần tử $ax + by$ giao hoán với $x$ chỉ khi $b = 0$, và với $y$ chỉ khi $a = 0$. Vậy tâm là $0$.

Trong một $L$ lũy linh, mỗi $\operatorname{ad} x$ là một toán tử lũy linh trên $L$, vì $(\operatorname{ad} x)^n y \in L^n$.

::: definition def:nsol-ad-nilpotent (Phần tử ad-lũy linh)
Một phần tử $x$ của một đại số Lie $L$ là một **phần tử ad-lũy linh** khi $\operatorname{ad} x \colon L \to L$ là một toán tử lũy linh (A2, @def:minp-nilpotent).
:::

::: lean def:nsol-ad-nilpotent
:::

Trong $\mathfrak{b}_2$ phần tử $E_{12}$ là ad-lũy linh, vì $\operatorname{ad} E_{12}$ chuyển $E_{11}$ và $E_{22}$ thành các bội của $E_{12}$ và chuyển $E_{12}$ thành $0$. Phần tử $E_{11}$ thì không, vì $\operatorname{ad} E_{11}$ giữ nguyên $E_{12}$. Với các ma trận, lũy linh kéo theo ad-lũy linh.

::: lemma lem:nsol-ad-of-nilpotent (Ánh xạ ad của một ma trận lũy linh)
Cho $x \in \mathfrak{gl}(V)$ là một toán tử lũy linh với $x^n = 0$. Khi đó $(\operatorname{ad} x)^{2n - 1} = 0$ trên $\mathfrak{gl}(V)$. Vậy $x$ là một phần tử ad-lũy linh của $\mathfrak{gl}(V)$, và của mọi đại số con của $\mathfrak{gl}(V)$ chứa nó.
:::

::: proof
Gọi $\lambda$ và $\rho$ là các ánh xạ $\lambda(y) = xy$ và $\rho(y) = yx$ trên $\mathfrak{gl}(V)$. Chúng giao hoán, vì $x(yx) = (xy)x$, và $\operatorname{ad} x = \lambda - \rho$. Ngoài ra $\lambda^n(y) = x^n y = 0$ và $\rho^n(y) = y x^n = 0$. Vì $\lambda$ và $\rho$ giao hoán, khai triển nhị thức đúng:

$$
(\operatorname{ad} x)^{2n-1} = \sum_{i=0}^{2n-1} \binom{2n-1}{i} (-1)^{2n-1-i} \lambda^i \rho^{2n-1-i}.
$$

Trong mỗi số hạng $i \ge n$ hoặc $2n - 1 - i \ge n$, nên mỗi số hạng là $0$. Một đại số con $K$ chứa $x$ thì ổn định dưới $\operatorname{ad} x$, và $\operatorname{ad}_K x$ là hạn chế của nó.
:::

::: lean lem:nsol-ad-of-nilpotent
:::

::: example ex:nsol-ad-e12 (Cận $2n - 1$ đạt được)
Lấy $x = E_{12}$ trong $\mathfrak{gl}_2$, nên $x^2 = 0$ và $n = 2$. Áp dụng $\operatorname{ad} x$ ba lần cho $E_{21}$:

$$
E_{21} \mapsto [E_{12}, E_{21}] = E_{11} - E_{22} \mapsto [E_{12}, E_{11} - E_{22}] = -2E_{12} \mapsto [E_{12}, -2E_{12}] = 0.
$$

Vậy $(\operatorname{ad} x)^2 \ne 0$ khi đặc số khác $2$, và $(\operatorname{ad} x)^3 = 0$, như bổ đề nói với $2n - 1 = 3$.
:::

Chiều ngược lại của bổ đề không đúng. Ánh xạ đồng nhất $I$ của $\mathfrak{gl}(V)$ có $\operatorname{ad} I = 0$, nhưng $I$ không lũy linh khi $V \ne 0$.

::: check chk:nsol-nilpotent
1. Tìm dãy tâm dưới của đại số với cơ sở $x, y$ và $[x, y] = y$. Nó có lũy linh không?
2. Phần tử $E_{11} - E_{22}$ có phải là một phần tử ad-lũy linh của $\mathfrak{b}_2$ không?
3. Cho một phần tử của $\mathfrak{gl}_2$ là ad-lũy linh nhưng không lũy linh.
:::
