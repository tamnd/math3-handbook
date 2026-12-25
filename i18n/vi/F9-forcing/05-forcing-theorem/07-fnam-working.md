---
title: "Cách làm việc với các tên"
source: content/F9-forcing/05-forcing-theorem/07-fnam-working.md
source_hash: "3b01f5e4"
translator: agent
reviewed_by: ""
---

Đặt $\mathbb{P} = \operatorname{Fn}(\omega, 2)$. Ta muốn có một tên có giá trị $5$ nếu $0 \in c$ và có giá trị $7$ nếu $0 \notin c$. Các điều kiện $q_0 = \{(0, 1)\}$ và $q_1 = \{(0, 0)\}$ tạo thành một phản xích tối đại, nên có đúng một trong hai điều kiện này thuộc $G$. Lấy mọi mục của $\check{5}$ với $q_0$ thay cho $\mathbb{1}$, và mọi mục của $\check{7}$ với $q_1$. Ta được một tên duy nhất, và tên này làm đúng điều ta muốn. Từ ý tưởng này, mục này tạo ra hai công cụ: các tên được dán lại với nhau, và các tên ở dạng chuẩn.

## Dán các tên

::: lemma lem:fnam-mixing (Bổ đề dán)
Cho $A \in M$ là một phản xích trong $\mathbb{P}$, và cho $(\nu_q)_{q \in A}$ là một họ trong $M$ gồm các tên thuộc $M^{\mathbb{P}}$. Khi đó có một tên $\pi \in M^{\mathbb{P}}$ sao cho $q \Vdash \pi = \nu_q$ với mỗi $q \in A$.
:::

::: proof
Đặt
$$ \pi = \{(\sigma, r) : \text{có } q \in A \text{ và } s \text{ sao cho } r \le q,\ r \le s \text{ và } (\sigma, s) \in \nu_q\} . $$
Tên này thuộc $M$. Cho $q \in A$, và cho $G$ là một bộ lọc generic với $q \in G$. Ta chỉ ra rằng $\pi_G = (\nu_q)_G$.

Cho $x \in \pi_G$, tức là $x = \sigma_G$ với $(\sigma, r) \in \pi$ và $r \in G$. Lấy $q' \in A$ và $s$ như trong định nghĩa. Vì $r \le q'$, ta cũng có $q' \in G$. Hai phần tử của $A$ trong cùng một bộ lọc thì bằng nhau, nên $q' = q$. Từ $r \le s$ ta có $s \in G$. Vậy $\sigma_G \in (\nu_q)_G$. Ngược lại, cho $(\sigma, s) \in \nu_q$ với $s \in G$. Bộ lọc chứa một mở rộng chung $r$ của $q$ và $s$. Khi đó $(\sigma, r) \in \pi$, và $\sigma_G \in \pi_G$.
:::

@fig:fnam-mixing minh họa điều này. Các phần của poset nằm dưới các phần tử của $A$ không gặp nhau, nên trong mỗi phần ta có thể chọn một tên khác.

::: figure fig:fnam-mixing {fig=f9-fnam-mixing width=0.82}
Dán các tên trên một phản xích $\{q_0, q_1, q_2\}$. Dưới $q_i$, tên $\pi$ hoạt động như $\nu_{q_i}$. Một bộ lọc generic chứa nhiều nhất một $q_i$, và khi đó $\pi$ có cùng giá trị với $\nu_{q_i}$.
:::

## Nguyên lý cực đại

Nếu $p \Vdash \exists x\, \varphi(x)$, thì trong mỗi mở rộng $M[G]$ với $p \in G$ có một nhân chứng. Các bộ lọc khác nhau có thể cần các nhân chứng khác nhau, và quy tắc trong @cor:fnam-rules chỉ bảo đảm rằng mỗi điều kiện trong một tập trù mật có một tên riêng làm nhân chứng. Nhờ bổ đề dán, ta có một tên dùng cho tất cả. Đây là **nguyên lý cực đại của forcing**.

::: lemma lem:fnam-maximum (Nguyên lý cực đại)
Cho $p \in \mathbb{P}$, cho $\varphi(x, \bar{y})$ là một công thức và cho $\bar{\tau}$ là các tên trong $M^{\mathbb{P}}$. Nếu $p \Vdash \exists x\, \varphi(x, \bar{\tau})$, thì có một tên $\pi \in M^{\mathbb{P}}$ với $p \Vdash \varphi(\pi, \bar{\tau})$.
:::

::: proof
Ta làm việc trong $M$. Theo @thm:fnam-definability, tập
$$ E = \{q \le p : q \Vdash \varphi(\nu, \bar{\tau}) \text{ với ít nhất một tên } \nu\} $$
thuộc $M$. Theo @cor:fnam-rules, tập này trù mật dưới $p$. Theo bổ đề Zorn (@thm:cho-zorn) trong $M$, có một phản xích $A \subseteq E$ tối đại trong số các phản xích nằm trong $E$. Với mỗi $q \in A$, chọn một tên $\nu_q$ với $q \Vdash \varphi(\nu_q, \bar{\tau})$. Các tên như vậy có thể tạo thành một lớp thực sự. Vì vậy trước hết, bằng tiên đề thay thế, ta lấy một tập các tên chứa ít nhất một tên như vậy cho mỗi $q \in A$, rồi dùng tiên đề chọn trong $M$. Đặt $\pi$ là tên của @lem:fnam-mixing cho $A$ và $(\nu_q)_{q \in A}$.

Cho $G$ là một bộ lọc generic với $p \in G$. Ta khẳng định rằng $G \cap A \ne \emptyset$. Tập $A$ là tiền trù mật dưới $p$: nếu $q \le p$, thì một $e \le q$ nào đó thuộc $E$. Do tính tối đại, $e$ tương thích với một phần tử của $A$, hoặc $e$ là một phần tử của $A$. Vậy $q$ tương thích với một phần tử của $A$. Do đó không thể có một $q \in G$ không tương thích với bất kỳ phần tử nào của $A$: nếu có, một mở rộng chung của $q$ và $p$ trong $G$ cũng sẽ như vậy. Theo phần 2 của @prop:fpos-dense-below, bộ lọc $G$ gặp $A$. Lấy $q \in G \cap A$. Khi đó $\pi_G = (\nu_q)_G$, và $\varphi((\nu_q)_G, \bar{\tau}_G)$ đúng trong $M[G]$. Vậy $\varphi(\pi_G, \bar{\tau}_G)$ đúng trong $M[G]$.
:::

Chứng minh dùng tiên đề chọn trong $M$ hai lần. Đây không phải là ngẫu nhiên: @exr:fnam-maximum-choice suy ngược lại một dạng của tiên đề chọn từ nguyên lý này.

## Một điều kiện quyết định một giá trị

Cho $\tau$ là một tên và $A \in M$ sao cho $p \Vdash \tau \in \check{A}$. Trong mỗi mở rộng với $p \in G$, giá trị $\tau_G$ là một phần tử của $A$. Vậy đó là một tập cũ, nhưng là tập nào thì phụ thuộc vào $G$.

::: lemma lem:fnam-decide (Quyết định một giá trị)
Cho $A \in M$, cho $\tau \in M^{\mathbb{P}}$ và giả sử $p \Vdash \tau \in \check{A}$.

1. Tập $\{q \le p : q \Vdash \tau = \check{x} \text{ với ít nhất một } x \in A\}$ thuộc $M$ và trù mật dưới $p$.
2. Nếu $q \Vdash \tau = \check{x}$ và $r \Vdash \tau = \check{y}$ với $x \ne y$, thì $q \perp r$.
:::

::: proof
*Phần 1.* Tập này thuộc $M$ theo @thm:fnam-definability. Cho $s \le p$, và cho $G$ là một bộ lọc generic với $s \in G$. Khi đó $\tau_G \in A$. Đặt $x = \tau_G$. Theo @thm:fnam-truth, một $t \in G$ nào đó cưỡng bức $\tau = \check{x}$. Một mở rộng chung $q$ của $s$ và $t$ thuộc tập này.

*Phần 2.* Một mở rộng chung sẽ cưỡng bức $\check{x} = \check{y}$, nhưng đẳng thức này sai trong mọi mở rộng.
:::

Vậy người trong $M$ có thể liệt kê mọi *giá trị có thể có* của $\tau$ dưới $p$: đó là các $x \in A$ mà một $q \le p$ nào đó cưỡng bức $\tau = \check{x}$. Các giá trị có thể có khác nhau ứng với các điều kiện không tương thích. Nếu mọi phản xích của $\mathbb{P}$ đều nhỏ, thì có ít giá trị có thể có. Nhận xét này là điểm xuất phát của Mục 6.3.

::: example ex:fnam-decide (Phần tử nhỏ nhất của tập mới)
Trong $\operatorname{Fn}(\omega, 2)$, cho $\dot{m}$ là một tên với $\mathbb{1} \Vdash$ “$\dot{m}$ là phần tử nhỏ nhất của $\dot{c}$”. Tên này tồn tại theo nguyên lý cực đại, vì $\mathbb{1}$ cưỡng bức $\dot{c} \ne \emptyset$. Điều kiện $p = \{(0, 0), (2, 1)\}$ không quyết định $\dot{m}$. Nó để lại hai giá trị có thể có: điều kiện $p \cup \{(1, 1)\}$ cưỡng bức $\dot{m} = \check{1}$, và điều kiện $p \cup \{(1, 0)\}$ cưỡng bức $\dot{m} = \check{2}$. Khi không có $p$, mỗi $n \in \omega$ là một giá trị có thể có.
:::

## Tên đẹp

Các tên khác nhau có thể có cùng giá trị, và $M^{\mathbb{P}}$ là một lớp thực sự đối với $M$. Vậy ta không thể đếm các tập con của $\omega$ trong $M[G]$ bằng cách đếm mọi tên. Ta cần một tập các tên đủ nhỏ mà vẫn cho mọi tập con.

::: definition def:fnam-nice-name (Tên đẹp)
Cho $A \in M$. Một **tên đẹp** cho một tập con của $A$ là một tên $\nu \in M^{\mathbb{P}}$ có dạng
$$ \nu = \bigcup_{x \in A} \{\check{x}\} \times C_x , $$ {#eq:fnam-nice-name}
trong đó mỗi $C_x$ là một phản xích trong $\mathbb{P}$. Phản xích rỗng cũng được phép.
:::

Một tên đẹp có một phản xích cho mỗi phần tử của $A$, như trong @fig:fnam-nice-name. Phần tử $x$ thuộc $\nu_G$ khi và chỉ khi $G$ gặp $C_x$. Tên $\dot{c}$ của @ex:fnam-cohen-name là tên đẹp, với $C_n = \{\{(n, 1)\}\}$.

::: figure fig:fnam-nice-name {fig=f9-fnam-nice-name width=0.9}
Một tên đẹp cho một tập con của $\omega$: một phản xích $C_n$ cho mỗi số $n$. Đường có màu là một bộ lọc generic trong poset gồm các dãy hữu hạn. Nó gặp $C_0$ và $C_2$, nên $0$ và $2$ thuộc giá trị, còn $1$ thì không.
:::

::: proposition prop:fnam-nice-names (Các tên đẹp là đủ)
Cho $A \in M$ và $\tau \in M^{\mathbb{P}}$. Có một tên đẹp $\nu \in M^{\mathbb{P}}$ cho một tập con của $A$ sao cho $\nu_G = \tau_G \cap A$ với mỗi bộ lọc generic $G$ trên $\mathbb{P}$ đối với $M$. Nói riêng, mỗi tập con của $A$ trong $M[G]$ là giá trị của một tên đẹp.
:::

::: proof
Trong $M$, với mỗi $x \in A$, chọn một phản xích $C_x$ tối đại trong số các phản xích nằm trong $E_x = \{p \in \mathbb{P} : p \Vdash \check{x} \in \tau\}$. Các tập $E_x$ tạo thành một họ trong $M$ theo @thm:fnam-definability, nên tiên đề chọn trong $M$ là đủ. Đặt $\nu$ là tên đẹp với các phản xích này.

Cho $G$ là một bộ lọc generic. Nếu $x \in \nu_G$, thì $G$ gặp $C_x \subseteq E_x$, nên $x \in \tau_G$. Ngoài ra $x \in A$. Bây giờ cho $x \in \tau_G \cap A$. Theo @thm:fnam-truth, có một $p \in G \cap E_x$. Giả sử $G$ không gặp $C_x$. Theo phần 2 của @prop:fpos-dense-below, có một $q \in G$ không tương thích với bất kỳ phần tử nào của $C_x$. Lấy $r \in G$ là một mở rộng chung của $p$ và $q$. Khi đó $r \in E_x$, và $r$ không tương thích với bất kỳ phần tử nào của $C_x$. Vậy $C_x \cup \{r\}$ là một phản xích lớn hơn trong $E_x$. Đây là một mâu thuẫn. Vậy $G$ gặp $C_x$, và $x \in \nu_G$.

Nếu $B \in M[G]$ và $B \subseteq A$, ta lấy một tên $\tau$ với $\tau_G = B$.
:::

Hãy chú ý thứ tự: tên đẹp phụ thuộc vào $\tau$ chứ không phụ thuộc vào $G$.

::: example ex:fnam-count (Một số thực mới thêm bao nhiêu số thực?)
Đặt $\mathbb{P} = \operatorname{Fn}(\omega, 2)$. Poset này đếm được trong $M$. Vậy nó có không quá $(2^{\aleph_0})^M$ phản xích trong $M$, và có không quá
$$ \bigl( (2^{\aleph_0})^{\aleph_0} \bigr)^M = (2^{\aleph_0})^M $$
tên đẹp cho các tập con của $\omega$. Ánh xạ từ các tên đẹp đến giá trị của chúng thuộc $M[G]$, và theo mệnh đề trên, nó là toàn ánh lên $\mathcal{P}(\omega) \cap M[G]$. Vậy số tập con của $\omega$ trong $M[G]$ không vượt quá số phần tử của số thứ tự $(2^{\aleph_0})^M$. Nói riêng, nếu CH đúng trong $M$, thì CH đúng trong $M[G]$: một ánh xạ từ $\omega_1^M$ lên $\mathcal{P}(\omega)$ cho thấy rằng continuum của $M[G]$ không vượt quá $\aleph_1$ trong mô hình này.
:::

Vậy forcing với $\operatorname{Fn}(\omega, 2)$ không phá hủy CH. Chương 6 thêm nhiều số thực.

::: check chk:fnam-working
1. Viết tên mà mục này mô tả ở phần mở đầu, cho $\operatorname{Fn}(\omega, 2)$ và các giá trị $1$ và $2$ thay cho $5$ và $7$.
2. Tên $\pi$ trong chứng minh của @lem:fnam-mixing có giá trị gì nếu $G$ không gặp $A$?
3. Với $\mathbb{P} = \{\mathbb{1}, a, b\}$, hãy liệt kê các phản xích. Có bao nhiêu tên đẹp cho một tập con của $\{0\}$?
4. Tập $\{(\check{0}, \{(0, 1)\}), (\check{0}, \{(1, 1)\})\}$ có phải là một tên đẹp đối với $\operatorname{Fn}(\omega, 2)$ không? Tìm một tên đẹp có cùng giá trị.
:::
