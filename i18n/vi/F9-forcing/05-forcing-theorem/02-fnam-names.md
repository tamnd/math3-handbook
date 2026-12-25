---
title: "Các tên và giá trị của chúng"
source: content/F9-forcing/05-forcing-theorem/02-fnam-names.md
source_hash: "d8821c0d"
translator: agent
reviewed_by: ""
---

Một người trong $M$ muốn mô tả tập $\{0, 1\}$, hoặc chính bộ lọc $G$, bằng một danh sách các cặp. Mục này cho thấy cách làm, và gom giá trị của mọi tên vào một tập $M[G]$.

## Tên

::: definition def:fnam-name (Tên)
Cho $\mathbb{P}$ là một poset forcing. Các $\mathbb{P}$-tên được định nghĩa bằng đệ quy theo hạng. Một tập $\tau$ là một $\mathbb{P}$-*tên*, hay một **tên trong forcing**, nếu mỗi phần tử của $\tau$ là một cặp có thứ tự $(\sigma, p)$, trong đó $\sigma$ là một $\mathbb{P}$-tên và $p \in \mathbb{P}$. *Miền xác định* của một tên là $\operatorname{dom}(\tau) = \{\sigma : (\sigma, p) \in \tau \text{ với ít nhất một } p \in \mathbb{P}\}$.

Nếu $M$ là một mô hình bắc cầu của ZFC với $\mathbb{P} \in M$, thì $M^{\mathbb{P}}$ là tập mọi $\mathbb{P}$-tên là phần tử của $M$.
:::

Phép đệ quy này được phép: nếu $(\sigma, p) \in \tau$, thì $\sigma$ có hạng nhỏ hơn $\tau$. Một tên có thể chứa cặp $(\sigma, p)$ với nhiều điều kiện $p$ cho cùng một $\sigma$. Định nghĩa không dùng thứ tự của $\mathbb{P}$. Nói riêng, ta không đòi hỏi rằng khi $\tau$ chứa $(\sigma, p)$ thì $\tau$ cũng chứa $(\sigma, q)$ với các điều kiện mạnh hơn $q \le p$.

*Ai quyết định thế nào là một tên?* Hàm nhận giá trị $1$ tại các tên và $0$ tại mọi tập khác được định nghĩa bằng đệ quy dọc theo quan hệ “$\sigma$ là phần thứ nhất của một cặp trong $\tau$”. Hạng giảm dọc theo quan hệ này, và mọi khái niệm trong định nghĩa đều tuyệt đối. Vậy theo @thm:absm-recursion, “$\tau$ là một $\mathbb{P}$-tên” tuyệt đối đối với $M$. Người trong $M$ và chúng ta đồng ý với nhau, và $M^{\mathbb{P}} = \{\tau \in M : \tau \text{ là một } \mathbb{P}\text{-tên}\}$. Đối với $M$, đây không phải là một tập mà là một lớp.

*Tầng* của một tên cho biết phép đệ quy cần bao nhiêu bước. Tên rỗng có tầng $0$, và $\operatorname{level}(\tau)$ là số thứ tự nhỏ nhất lớn hơn $\operatorname{level}(\sigma)$ với mỗi $\sigma \in \operatorname{dom}(\tau)$. Tám tên của Mục 5.1 là các tên có tầng không vượt quá $1$ trên $\{\mathbb{1}, a, b\}$. Tầng không vượt quá hạng của tập $\tau$. Tầng thường nhỏ hơn hạng, vì hạng còn đếm cả các cặp và các điều kiện.

@fig:fnam-name-tree cho thấy một tên có tầng $2$.

::: figure fig:fnam-name-tree {fig=f9-fnam-name-tree width=0.8}
Tên $\rho = \{(\sigma, \mathbb{1}), (\emptyset, a), (\nu, b)\}$ với $\sigma = \{(\emptyset, a)\}$ và $\nu = \{(\emptyset, \mathbb{1})\}$, vẽ thành một cây. Mỗi cạnh đi từ một tên đến một tên trong miền xác định của nó, và điều kiện được ghi ở cạnh.
:::

## Giá trị

::: definition def:fnam-value (Giá trị và mở rộng generic)
Cho $M$ là một mô hình bắc cầu của ZFC với $\mathbb{P} \in M$, và cho $G \subseteq \mathbb{P}$. *Giá trị* của một $\mathbb{P}$-tên $\tau$ được định nghĩa bằng đệ quy:
$$ \tau_G = \{\sigma_G : (\sigma, p) \in \tau \text{ với ít nhất một } p \in G\} . $$ {#eq:fnam-value}
Nếu $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$, thì tập $M[G] = \{\tau_G : \tau \in M^{\mathbb{P}}\}$ là **mở rộng generic** của $M$ bởi $G$.
:::

::: example ex:fnam-level-two (Hai tên mà không ai phân biệt được)
Lấy tên $\rho$ của @fig:fnam-name-tree. Với bộ lọc $G_a = \{\mathbb{1}, a\}$, các mục có $\mathbb{1}$ và $a$ được tính, và $\sigma_{G_a} = \{\emptyset\} = 1$. Vậy $\rho_{G_a} = \{1, 0\} = 2$. Với $G_b = \{\mathbb{1}, b\}$, các mục có $\mathbb{1}$ và $b$ được tính. Lúc này $\sigma_{G_b} = \emptyset = 0$ và $\nu_{G_b} = 1$, nên $\rho_{G_b} = \{0, 1\} = 2$. Phần bên trái và phần bên phải của @fig:fnam-evaluation cho thấy hai phép tính này.

Tên $\{(\emptyset, \mathbb{1}), (\nu, \mathbb{1})\}$ cũng có giá trị $\{0, 1\} = 2$ đối với cả hai bộ lọc. Vậy đó là một tên khác có cùng giá trị đối với mỗi bộ lọc generic.
:::

::: figure fig:fnam-evaluation {fig=f9-fnam-evaluation width=0.95}
Tên của @fig:fnam-name-tree đối với hai bộ lọc. Các cạnh có điều kiện không thuộc bộ lọc bị cắt. Giá trị của một đỉnh là tập các giá trị ở đầu cuối của các cạnh còn lại.
:::

## Tên cho các tập của mô hình

Tên nào có giá trị $2$ đối với mỗi bộ lọc? Chỉ lấy các cặp có điều kiện lớn nhất $\mathbb{1}$, vì $\mathbb{1}$ thuộc mọi bộ lọc. Với một tập $x$, đặt
$$ \check{x} = \{(\check{y}, \mathbb{1}) : y \in x\} . $$
Đây lại là một phép đệ quy dọc theo $\in$. Tên $\check{x}$ là **tên chính tắc** của $x$. Ký hiệu này đọc là “$x$ check”. Chẳng hạn, $\check{0} = \emptyset$ và $\check{1} = \{(\emptyset, \mathbb{1})\}$.

Bộ lọc cũng có một tên. Đặt $\dot{G} = \{(\check{p}, p) : p \in \mathbb{P}\}$. Mục ứng với $p$ nói rằng: “$p$ là một phần tử nếu $p$ thuộc bộ lọc”.

::: lemma lem:fnam-check (Tên cho các tập cũ và cho bộ lọc)
Cho $\mathbb{P} \in M$, và cho $G \subseteq \mathbb{P}$ với $\mathbb{1} \in G$.

1. Với mỗi $x \in M$, ta có $\check{x} \in M^{\mathbb{P}}$ và $\check{x}_G = x$.
2. Ta có $\dot{G} \in M^{\mathbb{P}}$ và $\dot{G}_G = G$.
:::

::: proof
*Phần 1.* Hàm $x \mapsto \check{x}$ được định nghĩa bằng đệ quy từ các khái niệm tuyệt đối với tham số $\mathbb{1}$. Vậy theo @thm:absm-recursion hàm này tuyệt đối, và $\check{x} \in M$ với mọi $x \in M$. Ta tìm giá trị bằng quy nạp dọc theo $\in$. Giả sử $\check{y}_G = y$ với mọi $y \in x$. Vì $\mathbb{1} \in G$, mọi mục của $\check{x}$ được tính, và $\check{x}_G = \{\check{y}_G : y \in x\} = x$.

*Phần 2.* Tên $\dot{G}$ thuộc $M$ theo tiên đề thay thế trong $M$ cho hàm $p \mapsto (\check{p}, p)$. Giá trị của tên này là $\{\check{p}_G : p \in G\} = \{p : p \in G\} = G$.
:::

Ở đây điều kiện lớn nhất thể hiện vai trò của mình. Nếu không có một điều kiện thuộc mọi bộ lọc, sẽ không có mục đơn giản nào luôn được tính.

Các cặp tập mới cũng cần có tên. Với các tên $\sigma$ và $\tau$, đặt
$$ \operatorname{up}(\sigma, \tau) = \{(\sigma, \mathbb{1}), (\tau, \mathbb{1})\} , \qquad \operatorname{op}(\sigma, \tau) = \operatorname{up}(\operatorname{up}(\sigma, \sigma), \operatorname{up}(\sigma, \tau)) . $$ {#eq:fnam-pairs}
Nếu $\mathbb{1} \in G$, thì $\operatorname{up}(\sigma, \tau)_G = \{\sigma_G, \tau_G\}$. Vậy $\operatorname{op}(\sigma, \tau)_G = \{\{\sigma_G\}, \{\sigma_G, \tau_G\}\}$, và đây chính là cặp có thứ tự $(\sigma_G, \tau_G)$.

::: example ex:fnam-cohen-name (Một tên cho số thực mới)
Đặt $\mathbb{P} = \operatorname{Fn}(\omega, 2)$. Một bộ lọc generic $G$ cho hàm $g = \bigcup G$ từ $\omega$ đến $2$, và tập $c = \{n \in \omega : g(n) = 1\}$ không thuộc $M$ (@prop:fpos-generic-function). Tên nào có giá trị $c$? Số $n$ thuộc $c$ đúng khi điều kiện $\{(n, 1)\}$ thuộc $G$. Vậy tên đó là
$$ \dot{c} = \{(\check{n}, \{(n, 1)\}) : n \in \omega\} . $$
Hàm này có tên $\dot{g} = \{(\operatorname{op}(\check{n}, \check{i}), \{(n, i)\}) : n \in \omega,\ i < 2\}$.

Cả hai tên đều thuộc $M$, còn giá trị của chúng thì không. Người trong $M$ nhìn thấy mọi mục của $\dot{c}$, mỗi $n$ một mục. Điều người ấy không biết là những mục nào được tính.
:::

Nếu giá trị của một tên được gọi là $c$ trong bài, ta viết tên đó là $\dot{c}$, với một dấu chấm trên chữ cái. Đây là một thói quen chứ không phải một phép toán.

## Mở rộng generic

::: theorem thm:fnam-extension (Mở rộng generic)
Cho $M$ là một mô hình bắc cầu đếm được của ZFC, cho $\mathbb{P} \in M$ là một poset forcing, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$.

1. Ta có $M \subseteq M[G]$ và $G \in M[G]$.
2. Tập $M[G]$ đếm được và bắc cầu.
3. Hai mô hình $M[G]$ và $M$ có cùng các số thứ tự.
4. Nếu $N$ là một mô hình bắc cầu của ZF với $M \subseteq N$ và $G \in N$, thì $M[G] \subseteq N$.
:::

@fig:fnam-extension cho thấy kết quả này. Mô hình $M[G]$ rộng hơn $M$ nhưng không cao hơn $M$.

::: figure fig:fnam-extension {fig=f9-fnam-extension width=0.62}
Mô hình $M$ bên trong mở rộng generic $M[G]$ của nó. Các tập mới nằm trong phần được tô màu. Cả hai mô hình có cùng các số thứ tự, nên chúng có cùng chiều cao. Bộ lọc $G$ là mới nếu mỗi điều kiện có hai mở rộng không tương thích.
:::

::: proof
*Phần 1.* Đây là @lem:fnam-check.

*Phần 2.* Ánh xạ $\tau \mapsto \tau_G$ biến tập đếm được $M^{\mathbb{P}}$ thành toàn bộ $M[G]$, nên $M[G]$ đếm được. Giả sử $y \in x \in M[G]$ và $x = \tau_G$ với $\tau \in M^{\mathbb{P}}$. Theo @eq:fnam-value, ta có $y = \sigma_G$ với một $\sigma \in \operatorname{dom}(\tau)$ nào đó. Vì $M$ bắc cầu và $\tau \in M$, ta cũng có $\sigma \in M$. Vậy $y \in M[G]$.

*Phần 3.* Trước hết, ta có $\operatorname{rank}(\tau_G) \le \operatorname{rank}(\tau)$ với mỗi tên. Ta chứng minh bằng quy nạp: mỗi phần tử của $\tau_G$ có dạng $\sigma_G$ với $\sigma \in \operatorname{dom}(\tau)$, và $\operatorname{rank}(\sigma_G) \le \operatorname{rank}(\sigma) < \operatorname{rank}(\tau)$. Bây giờ cho $\alpha \in M[G]$ là một số thứ tự, $\alpha = \tau_G$ với $\tau \in M^{\mathbb{P}}$. Khi đó $\alpha = \operatorname{rank}(\alpha) \le \operatorname{rank}(\tau)$. Hạng là tuyệt đối theo @prop:absm-recursive-notions, nên $\operatorname{rank}(\tau) \in M$. Vì $M$ bắc cầu, ta có $\alpha \in M$. Chiều ngược lại là phần 1.

*Phần 4.* Hàm $\tau \mapsto \tau_G$ được định nghĩa bằng đệ quy từ các khái niệm tuyệt đối với tham số $G$. Tập $N$ là một mô hình bắc cầu của ZF với $G \in N$. Vậy theo @thm:absm-recursion, $N$ tính đúng giá trị của các tên. Với $\tau \in M^{\mathbb{P}}$, ta có $\tau \in M \subseteq N$, do đó $\tau_G \in N$.
:::

Vậy $M[G]$ là ứng viên nhỏ nhất cho một mô hình chứa $G$ và nhận $M$ làm tập con. Chứng minh không dùng việc $G$ gặp các tập trù mật. Nó chỉ cần $\mathbb{1} \in G$, và định lý chưa nói gì về các tiên đề trong $M[G]$. Tính generic xuất hiện trong Mục 5.5.

::: pitfall
Tên $\tau$ thuộc $M$, còn giá trị $\tau_G$ thuộc $M[G]$. Người trong $M$ biết $\tau$ và không biết $\tau_G$. Vậy “tập $\dot{c}$ là vô hạn” là một câu đúng về tên, vì tên này có vô hạn mục. Câu đó không nói gì về giá trị: tên $\{(\check{n}, a) : n \in \omega\}$ là vô hạn, còn giá trị của nó đối với $G_b$ là rỗng.
:::

::: check chk:fnam-names
1. Dùng $\check{0}$, $\check{1}$ và $\check{2}$ để viết tên $\check{3}$. Tầng của tên này là bao nhiêu?
2. Cho $\mathbb{P} = \{\mathbb{1}, a, b\}$. Liệt kê các mục của $\dot{G}$, và tìm giá trị của $\dot{G}$ đối với $G_a$ từ định nghĩa.
3. Sửa $\dot{c}$ thành một tên cho phần bù $\omega \setminus c$.
4. Chứng minh của @thm:fnam-extension dùng việc $M$ bắc cầu ở đâu?
:::
