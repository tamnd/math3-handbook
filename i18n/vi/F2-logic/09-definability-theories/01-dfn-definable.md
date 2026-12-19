---
title: Tập định nghĩa được
source: content/F2-logic/09-definability-theories/01-dfn-definable.md
source_hash: "a24a08ad"
translator: agent
reviewed_by: ""
---

Một công thức có biến tự do nói điều gì đó về các phần tử. Trong một cấu trúc cố định, nó chọn ra các bộ mà nó đúng tại đó. Mục này nghiên cứu các tập xuất hiện theo cách này. Trong chương này $\mathcal{L}$ là một ngôn ngữ bậc nhất, và một công thức viết là $\varphi(x_1, \dots, x_n)$ có các biến tự do nằm trong số $x_1, \dots, x_n$.

## Định nghĩa

::: definition def:dfn-definable (Tập định nghĩa được)
Cho $\mathfrak{A}$ là một $\mathcal{L}$-cấu trúc, $n \geq 1$ và $B \subseteq A$. Một tập $X \subseteq A^n$ là một **tập định nghĩa được** trong $\mathfrak{A}$ với tham số lấy từ $B$ khi có một công thức $\varphi(x_1, \dots, x_n, y_1, \dots, y_m)$ và các phần tử $b_1, \dots, b_m \in B$ sao cho
$$
X = \{ (a_1, \dots, a_n) \in A^n : \mathfrak{A} \models \varphi[a_1, \dots, a_n, b_1, \dots, b_m] \} .
$$
Các $b_j$ là các *tham số*. Tập $X$ định nghĩa được *không cần tham số* khi điều này đúng với $m = 0$. Khi đó ta viết $\varphi(\mathfrak{A})$ cho $X$. Một phần tử $a$ là định nghĩa được khi tập $\{a\}$ định nghĩa được.
:::

::: lean def:dfn-definable
:::

Với tham số lấy từ chính $A$, mỗi tập hữu hạn đều định nghĩa được: công thức $x = y_1 \vee \dots \vee x = y_k$ với các tham số $b_1, \dots, b_k$ định nghĩa $\{b_1, \dots, b_k\}$. Vậy câu hỏi thú vị là những tập nào định nghĩa được không cần tham số, hoặc với ít tham số.

Các tập định nghĩa được đóng với các phép toán tập hợp mà các phép nối và lượng từ diễn tả. Nếu $\varphi$ định nghĩa $X$ và $\psi$ định nghĩa $Y$, thì $\neg \varphi$ định nghĩa $A^n \setminus X$, $(\varphi \wedge \psi)$ định nghĩa $X \cap Y$, và $(\varphi \vee \psi)$ định nghĩa $X \cup Y$. Nếu $\varphi(x_1, \dots, x_{n + 1})$ định nghĩa $X \subseteq A^{n + 1}$, thì $\exists x_{n + 1} \, \varphi$ định nghĩa hình chiếu của $X$ lên $n$ tọa độ đầu.

## Ví dụ

::: example ex:dfn-n-order (Các tập định nghĩa được của các số tự nhiên với thứ tự)
Cho $\mathfrak{A} = (\mathbb{N}, <)$. Công thức $\delta_0(x) = \neg \exists y \, (y < x)$ định nghĩa $\{0\}$. Công thức
$$
\operatorname{succ}(x, y) = (x < y \wedge \neg \exists z \, (x < z \wedge z < y))
$$
định nghĩa tập các cặp $(n, n + 1)$. Đặt $\delta_{k + 1}(x) = \exists y \, (\delta_k(y) \wedge \operatorname{succ}(y, x))$. Bằng quy nạp theo $k$, $\delta_k$ định nghĩa $\{k\}$. Vậy mỗi số định nghĩa được không cần tham số, và mỗi tập con hữu hạn của $\mathbb{N}$ cùng mỗi phần bù của một tập như vậy cũng thế.

Nhưng phần lớn các tập con của $\mathbb{N}$ không định nghĩa được. Ngôn ngữ $\{<\}$ đếm được, nên có đếm được công thức, như trong @lem:henk-formulas-countable. Vậy chỉ có đếm được tập con của $\mathbb{N}$ định nghĩa được, kể cả khi có tham số, vì có đếm được cách chọn tham số. Tập $\mathcal{P}(\mathbb{N})$ không đếm được (@cor:card-power-nat-uncountable).
:::

::: example ex:dfn-z-plus (Các số nguyên với phép cộng)
Cho $\mathfrak{A} = (\mathbb{Z}, +)$. Công thức $x + x = x$ định nghĩa $\{0\}$. Công thức $\exists y \, (x = y + y)$ định nghĩa tập các số chẵn. Công thức $\exists y \, (x = y + y + y)$, với tổng được đọc là $(y + y) + y$, định nghĩa các bội của $3$.
:::

::: example ex:dfn-reals (Trường số thực)
Cho $\mathfrak{A} = (\mathbb{R}, +, \cdot, 0, 1)$. Thứ tự định nghĩa được không cần tham số:
$$
x \leq y \quad \text{khi và chỉ khi} \quad \mathfrak{A} \models \exists z \, (y = x + z \cdot z) [x, y] ,
$$
vì các số $y - x \geq 0$ đúng là các số chính phương. Vậy ta có thể dùng $\leq$ và $<$ trong các công thức về trường số thực, như các cách viết tắt. Trong mặt phẳng, hình tròn đơn vị đóng được định nghĩa bởi $\exists z \, (x \cdot x + y \cdot y + z \cdot z = 1)$, parabol bởi $y = x \cdot x$, và nửa mặt phẳng nằm dưới đường chéo bởi $y \leq x$. @fig:dfn-definable-sets cho thấy ba tập này.
:::

::: figure fig:dfn-definable-sets {fig=f2-dfn-definable-sets width=0.95}
Ba tập con của $\mathbb{R}^2$ định nghĩa được trong trường số thực không cần tham số. Trái: hình tròn đơn vị đóng, được định nghĩa bởi $\exists z \, (x \cdot x + y \cdot y + z \cdot z = 1)$. Giữa: parabol $y = x \cdot x$. Phải: nửa mặt phẳng $y \leq x$, được định nghĩa bởi $\exists z \, (x = y + z \cdot z)$. Mỗi công thức chỉ dùng các ký hiệu $+$, $\cdot$, $0$ và $1$.
:::

## Tự đẳng cấu

Làm sao chỉ ra rằng một tập không định nghĩa được? Có vô hạn công thức, và ta không thể thử hết. Một cấu trúc cho ta một công cụ. Một *tự đẳng cấu* của $\mathfrak{A}$ là một đẳng cấu từ $\mathfrak{A}$ lên $\mathfrak{A}$, theo nghĩa của @def:fol-isomorphism.

::: theorem thm:dfn-automorphism (Tự đẳng cấu giữ các tập định nghĩa được)
Cho $\pi$ là một tự đẳng cấu của $\mathfrak{A}$, và cho $X \subseteq A^n$ định nghĩa được với tham số lấy từ $B$, trong đó $\pi(b) = b$ với mỗi $b \in B$. Khi đó với mọi $a_1, \dots, a_n \in A$,
$$
(a_1, \dots, a_n) \in X \quad \text{khi và chỉ khi} \quad (\pi(a_1), \dots, \pi(a_n)) \in X .
$$
Vậy $\pi$ ánh xạ $X$ lên $X$.
:::

::: proof
Cho $\varphi(x_1, \dots, x_n, y_1, \dots, y_m)$ và $b_1, \dots, b_m \in B$ định nghĩa $X$. Cho $s$ là một phép gán với $s(x_i) = a_i$ và $s(y_j) = b_j$. Theo @thm:fol-isomorphism-invariance, $\mathfrak{A} \models \varphi[s]$ khi và chỉ khi $\mathfrak{A} \models \varphi[\pi \circ s]$. Phép gán $\pi \circ s$ gửi $x_i$ tới $\pi(a_i)$ và $y_j$ tới $\pi(b_j) = b_j$. Vậy $(a_1, \dots, a_n) \in X$ đúng khi $(\pi(a_1), \dots, \pi(a_n)) \in X$. Khi đó $\pi(X) \subseteq X$, và mỗi $c \in X$ là $\pi(a)$ với $a = \pi^{-1}(c)$, phần tử này nằm trong $X$ theo cùng phép tương đương đó. Vậy $\pi(X) = X$.
:::

::: lean thm:dfn-automorphism
:::

::: example ex:dfn-n-in-z (Các số tự nhiên trong các số nguyên)
Trong $(\mathbb{Z}, +)$, ánh xạ $\pi(x) = -x$ là một song ánh, và $\pi(x + y) = -x - y = \pi(x) + \pi(y)$. Vậy $\pi$ là một tự đẳng cấu. Nó ánh xạ $1 \in \mathbb{N}$ tới $-1 \notin \mathbb{N}$. Theo @thm:dfn-automorphism, $\mathbb{N}$ không định nghĩa được trong $(\mathbb{Z}, +)$ không cần tham số. @fig:dfn-automorphism cho thấy ánh xạ này. Theo cùng cách đó, không phần tử nào khác $0$ định nghĩa được trong $(\mathbb{Z}, +)$.
:::

::: figure fig:dfn-automorphism {fig=f2-dfn-automorphism width=0.9}
Tự đẳng cấu $x \mapsto -x$ của $(\mathbb{Z}, +)$. Nó giữ cố định $0$ và hoán đổi $n$ với $-n$. Tập $\mathbb{N}$, vẽ bằng các điểm tô đặc, không được ánh xạ lên chính nó, nên không công thức nào không có tham số định nghĩa được nó. Tập các số chẵn được ánh xạ lên chính nó, như phải thế, vì $\exists y \, (x = y + y)$ định nghĩa nó.
:::

::: example ex:dfn-q-order (Các số hữu tỉ với thứ tự)
Trong $(\mathbb{Q}, <)$, với mỗi $a, b \in \mathbb{Q}$, ánh xạ $x \mapsto x + (b - a)$ là một tự đẳng cấu gửi $a$ tới $b$. Một tập $X \subseteq \mathbb{Q}$ định nghĩa được không cần tham số chứa $b$ ngay khi nó chứa $a$. Vậy $X = \emptyset$ hoặc $X = \mathbb{Q}$. Với một tham số $c$, xuất hiện thêm nhiều tập hơn, như $\{c\}$ và khoảng gồm các $x$ với $x < c$. @sec:dfn-quantifier-elimination tìm mọi tập con định nghĩa được của $\mathbb{Q}$.
:::

Phương pháp này có giới hạn. Một cấu trúc có thể không có tự đẳng cấu nào ngoài ánh xạ đồng nhất, như $(\mathbb{N}, <)$, và khi đó định lý không nói gì. Trong $(\mathbb{N}, <)$ ta đã thấy mỗi số định nghĩa được, nhưng điều này không làm cho mỗi tập con định nghĩa được. Với những cấu trúc như vậy ta cần các công cụ khác: trò chơi trong @sec:dfn-ef-games và khử lượng từ trong @sec:dfn-quantifier-elimination.

::: check chk:dfn-definable
1. Hãy cho một công thức định nghĩa $\{1\}$ trong $(\mathbb{N}, <)$, không có tham số.
2. $\{0\}$ có định nghĩa được trong $(\mathbb{Z}, +)$ không cần tham số không? Còn $\{1\}$ thì sao?
3. Cho $\mathfrak{A}$ là một cấu trúc của một ngôn ngữ đếm được với một miền $A$ không đếm được. Chứng minh rằng có một phần tử của $A$ không định nghĩa được không cần tham số.
:::
