---
title: "Các đa tạp $n$-giao hoán"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/04-mlc-n-permutable.md
source_hash: "12f6c920"
translator: agent
reviewed_by: ""
---

Cho $\theta$ và $\varphi$ là các quan hệ trên một tập, và cho $n \geq 1$. Cho $\theta \circ_n \varphi$ là tích của $n$ nhân tử luân phiên giữa $\theta$ và $\varphi$, bắt đầu bằng $\theta$. Vậy $\theta \circ_1 \varphi = \theta$, $\theta \circ_2 \varphi = \theta \circ \varphi$ và $\theta \circ_3 \varphi = \theta \circ \varphi \circ \theta$. Nói cách khác, $(a, c) \in \theta \circ_n \varphi$ khi có các phần tử $a = a_0, a_1, \dots, a_n = c$ thỏa mãn
$$ a_j \mathrel{\theta} a_{j+1} \text{ với chỉ số chẵn } j , \qquad a_j \mathrel{\varphi} a_{j+1} \text{ với chỉ số lẻ } j , \qquad 0 \leq j < n . $$ {#eq:mlc-n-path}

::: definition def:mlc-n-permutable ($n$-giao hoán) {lean="none: Mathlib has Relation.Comp at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $n \geq 2$. Một đại số $A$ là *$n$-giao hoán* khi $\theta \circ_n \varphi = \varphi \circ_n \theta$ với mọi $\theta, \varphi \in \operatorname{Con} A$. Một đa tạp là một **đa tạp n-giao hoán** khi mỗi thành viên của nó là $n$-giao hoán.
:::

Vậy các đại số $2$-giao hoán chính là các đại số có tương đẳng giao hoán. Với các quan hệ tương đương $\theta$ và $\varphi$, hội $\theta \vee \varphi$ là hợp của các quan hệ $\theta \circ_k \varphi$ với $k \geq 1$. Thật vậy, một đường đi trong @eq:alc-join dùng các bước của $\theta$ và của $\varphi$. Gộp hai bước liền nhau của cùng một quan hệ thành một bước, và đặt thêm một bước $a \mathrel{\theta} a$ ở đầu nếu bước đầu tiên là một bước $\varphi$. Kết quả là một đường đi có dạng @eq:mlc-n-path. @exr:mlc-n-plus-one chứng tỏ rằng một đại số $n$-giao hoán là $(n+1)$-giao hoán, và trong đại số đó $\theta \vee \varphi = \theta \circ_n \varphi$. Vậy điều kiện yếu dần khi $n$ tăng.

::: theorem thm:mlc-hagemann-mitschke (Hagemann và Mitschke) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $\mathcal{V}$ là một đa tạp và $n \geq 2$. Khi đó $\mathcal{V}$ là $n$-giao hoán khi và chỉ khi có các hạng thức $p_0, p_1, \dots, p_n \in T(\{x, y, z\})$ thỏa mãn $p_0 = x$, $p_n = z$ và
$$ \mathcal{V} \models p_i(x, x, y) \approx p_{i+1}(x, y, y) \qquad \text{với } 0 \leq i \leq n - 1 . $$ {#eq:mlc-hm}
:::

Với $i = 0$ và với $i = n - 1$, @eq:mlc-hm nói rằng $x \approx p_1(x, y, y)$ và $p_{n-1}(x, x, y) \approx y$. Với $n = 2$, nó nói rằng $p_1$ là một hạng thức Mal'cev, và định lý trở thành @thm:mlc-malcev.

::: proof
($\Leftarrow$) Cho $A \in \mathcal{V}$, cho $\theta, \varphi \in \operatorname{Con} A$, và cho $(a, c) \in \theta \circ_n \varphi$, với một đường đi $a_0, \dots, a_n$ như trong @eq:mlc-n-path. Đặt $a_{-1} = a_0$ và $a_{n+1} = a_n$. Với $0 \leq i \leq n$, cho
$$ b_i = p_i(a_{i-1}, a_i, a_{i+1}) , $$
tính trong $A$. Khi đó $b_0 = a_{-1} = a_0$ và $b_n = a_{n+1} = a_n$. Cho $\rho_i = \varphi$ với $i$ chẵn và $\rho_i = \theta$ với $i$ lẻ. Cố định $i$ với $0 \leq i \leq n - 1$. Bước từ $a_{i-1}$ đến $a_i$ nằm trong $\rho_i$, hoặc $a_{i-1} = a_i$ khi $i = 0$. Bước từ $a_{i+1}$ đến $a_{i+2}$ cũng nằm trong $\rho_i$, hoặc $a_{i+1} = a_{i+2}$ khi $i = n - 1$. Theo @prop:hsp-term-preserved (2) và @eq:mlc-hm,
$$ b_i \mathrel{\rho_i} p_i(a_i, a_i, a_{i+1}) = p_{i+1}(a_i, a_{i+1}, a_{i+1}) \mathrel{\rho_i} p_{i+1}(a_i, a_{i+1}, a_{i+2}) = b_{i+1} . $$
Vậy $b_i \mathrel{\rho_i} b_{i+1}$ với mỗi $i$, và $b_0, \dots, b_n$ là một đường đi từ $a$ đến $c$ có dạng @eq:mlc-n-path cho $\varphi \circ_n \theta$. Do đó $\theta \circ_n \varphi \subseteq \varphi \circ_n \theta$. Đổi chỗ $\theta$ và $\varphi$ để được bao hàm thức kia.

($\Rightarrow$) Cho $w_0, \dots, w_n$ là các biến khác nhau trong $X_\omega$, $W = \{w_0, \dots, w_n\}$ và $F = F_{\mathcal{V}}(W)$. Cho $\theta = \operatorname{Cg}^F(\{ (\bar{w}_j, \bar{w}_{j+1}) : 0 \leq j < n, \ j \text{ chẵn} \})$. Cho $\varphi$ là tương đẳng sinh bởi các cặp với $j$ lẻ theo cùng cách đó. Đường đi $\bar{w}_0, \dots, \bar{w}_n$ cho $(\bar{w}_0, \bar{w}_n) \in \theta \circ_n \varphi = \varphi \circ_n \theta$. Vậy có các hạng thức $q_0 = w_0, q_1, \dots, q_{n-1}, q_n = w_n$ trong $T(W)$ thỏa mãn
$$ \bar{q}_i \mathrel{\varphi} \bar{q}_{i+1} \text{ với chỉ số chẵn } i , \qquad \bar{q}_i \mathrel{\theta} \bar{q}_{i+1} \text{ với chỉ số lẻ } i . $$
Với $0 \leq i \leq n - 1$, cho $\tau_i \colon T(W) \to T(X_\omega)$ là đồng cấu biến $w_j$ thành $x$ với $j \leq i$ và thành $y$ với $j > i$. Nó đồng nhất $w_j$ và $w_{j+1}$ với mỗi $j \neq i$. Với $i$ chẵn, mọi cặp sinh của $\varphi$ có $j$ lẻ, nên $\tau_i$ đồng nhất chúng. Với $i$ lẻ, điều tương tự đúng cho $\theta$. Theo @lem:mlc-substitution, $\mathcal{V} \models \tau_i(q_i) \approx \tau_i(q_{i+1})$.

Với $1 \leq i \leq n - 1$, cho $\sigma_i \colon T(W) \to T(\{x, y, z\})$ là đồng cấu (@lem:hsp-term-universal) biến $w_j$ thành $x$ với $j < i$, biến $w_i$ thành $y$, và biến $w_j$ thành $z$ với $j > i$. Đặt $p_i = \sigma_i(q_i)$, với $p_0 = x$ và $p_n = z$. Sau $\sigma_i$, áp dụng đồng cấu biến $x, y, z$ thành $x, x, y$. Hợp của hai đồng cấu biến $w_j$ thành $x$ với $j \leq i$ và thành $y$ với $j > i$. Theo tính duy nhất trong @lem:hsp-term-universal, hợp đó là $\tau_i$, nên $p_i(x, x, y) = \tau_i(q_i)$. Tương tự, $\sigma_{i+1}$ rồi đến ánh xạ biến $x, y, z$ thành $x, y, y$ là $\tau_i$. Vậy $p_{i+1}(x, y, y) = \tau_i(q_{i+1})$. Hai đẳng thức này cũng đúng với $i = 0$ và $i = n - 1$, vì $\tau_0(q_0) = x$ và $\tau_{n-1}(q_n) = y$. Vậy các hạng thức $p_i$ thỏa mãn @eq:mlc-hm.
:::

Chứng minh của ($\Rightarrow$) cần một đại số tự do trên $n + 1$ phần tử sinh, mỗi phần tử sinh ứng với một điểm của đường đi. @fig:mlc-n-permutable cho thấy cả hai đường đi trong chứng minh của ($\Leftarrow$). Hagemann và Mitschke chứng minh định lý này vào năm 1973 [@hagemannmitschke1973]. Sách này trích dẫn định lý qua Lipparini, người cho các đồng nhất thức @eq:mlc-hm [@lipparini2024, p. 37]. Kearnes và Kiss đặt tên điều kiện này theo Hagemann và Mitschke [@kearneskiss2013, p. 166].

::: figure fig:mlc-n-permutable {fig=a14-mlc-n-permutable width=0.9}
Chứng minh của ($\Leftarrow$) trong @thm:mlc-hagemann-mitschke với $n = 4$. Đường đi phía trên $a_0, \dots, a_4$ luân phiên $\theta$ và $\varphi$, bắt đầu bằng $\theta$. Mỗi $b_i = p_i(a_{i-1}, a_i, a_{i+1})$ nằm bên dưới $a_i$. Đường đi phía dưới luân phiên $\varphi$ và $\theta$, bắt đầu bằng $\varphi$.
:::

::: example ex:mlc-implication (Đại số kéo theo)
Trên $\{0, 1\}$, cho $a \to b = a' \vee b$, và cho $\mathbf{2}_\to = (\{0, 1\}, \to)$. Trong chương này, *các đại số kéo theo* là các thành viên của $\mathsf{V}(\mathbf{2}_\to)$. Lipparini nghiên cứu đa tạp sinh bởi các rút gọn hạng thức của các đại số Boole với một phép toán duy nhất $x \wedge y'$. Ông cho biết rằng Mitschke đã chứng minh đa tạp đó là $3$-giao hoán, và không có tương đẳng giao hoán, vào năm 1971 [@lipparini2022, p. 17; @mitschke1971]. Phép lấy phần bù biến phép toán này thành phép toán kia, với các đối số đổi chỗ cho nhau: $(a \to b)' = b' \wedge (a')'$. Ta kiểm tra cả hai sự kiện cho $\mathsf{V}(\mathbf{2}_\to)$.

Đây là một cách chọn các hạng thức cho $n = 3$: $p_1 = (z \to y) \to x$ và $p_2 = (x \to y) \to z$. Trên $\{0, 1\}$, ta có $1 \to a = a$, $a \to a = 1$ và $(a \to b) \to b = a \vee b$. Vậy
$$ p_1(x, y, y) = x , \qquad p_1(x, x, y) = x \vee y = p_2(x, y, y) , \qquad p_2(x, x, y) = y . $$
Các đồng nhất thức này đúng trong $\mathbf{2}_\to$, nên chúng đúng trong $\mathsf{V}(\mathbf{2}_\to)$ theo @lem:hsp-identities-preserved. @exr:mlc-implication tìm hai tương đẳng của một thành viên không giao hoán với nhau.
:::

::: check chk:mlc-n-permutable

1. Hãy viết $(a, c) \in \theta \circ_3 \varphi$ và $(a, c) \in \varphi \circ_3 \theta$ thành các đường đi.
2. Hãy chứng tỏ rằng $p_1 = xy^{-1}z$ và $p_2 = z$ thỏa mãn @eq:mlc-hm cho các nhóm và $n = 3$.
:::
