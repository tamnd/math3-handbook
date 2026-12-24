---
title: "Các công thức bị chặn"
source: content/F9-forcing/01-models-absoluteness/04-absm-delta-zero.md
source_hash: "fc1da6ee"
translator: agent
reviewed_by: ""
---

Các phép thử của mục trước cần điều sau: “$x \subseteq y$” hay “$f$ là một hàm chọn cho $A$” có cùng nghĩa trong $M$ và trong $\mathbf{V}$. Bây giờ ta chứng minh điều đó một lần cho mọi công thức có một dạng nhất định.

::: definition def:absm-absolute (Công thức tuyệt đối)
Cho $M \subseteq N$ là các lớp. Một công thức $\varphi(x_1, \dots, x_n)$ là một **công thức tuyệt đối** cho $M, N$ nếu, với mọi $a_1, \dots, a_n \in M$,
$$ \varphi^M(a_1, \dots, a_n) \iff \varphi^N(a_1, \dots, a_n) . $$
Nếu chỉ phép kéo theo từ $M$ đến $N$ đúng thì $\varphi$ là *tuyệt đối đi lên*. Nếu chỉ phép kéo theo từ $N$ đến $M$ đúng thì công thức là *tuyệt đối đi xuống*. Với $N = \mathbf{V}$, ta nói “tuyệt đối cho $M$”.

Cho $F$ là một hàm lớp được cho bởi một công thức $\psi(\bar{x}, y)$. Hàm $F$ là *tuyệt đối cho* $M$ nếu $F(\bar{a}) \in M$ với mọi $\bar{a} \in M$ trong tập xác định của $F$, và $\psi$ tuyệt đối cho $M$.
:::

Cụm từ “tuyệt đối cho $M$” có cùng nghĩa với “$M$ phản chiếu $\varphi$” trong F3 (@def:cum-reflects).

## Các lượng từ có cận

::: definition def:absm-delta-zero (Công thức $\Delta_0$)
Các **công thức $\Delta_0$ của lý thuyết tập hợp**, hay các công thức *bị chặn*, được dựng theo các quy tắc sau.

1. Các công thức nguyên tử $x \in y$ và $x = y$ là $\Delta_0$.
2. Nếu $\varphi$ và $\psi$ là $\Delta_0$ thì $\neg \varphi$, $\varphi \wedge \psi$, $\varphi \vee \psi$, $\varphi \to \psi$ và $\varphi \leftrightarrow \psi$ cũng vậy.
3. Nếu $\varphi$ là $\Delta_0$ và $x$, $y$ là hai biến khác nhau thì $\exists x\, (x \in y \wedge \varphi)$ và $\forall x\, (x \in y \to \varphi)$ là $\Delta_0$. Ta viết chúng là $\exists x \in y\ \varphi$ và $\forall x \in y\ \varphi$.
:::

F2 có cùng khái niệm này cho số học, với $x < y$ làm cận (@def:pa-delta-zero).

::: theorem thm:absm-delta-zero (Các công thức $\Delta_0$ là tuyệt đối)
Cho $M$ là một lớp bắc cầu và $\varphi$ là một công thức $\Delta_0$. Khi đó $\varphi$ tuyệt đối cho $M$.
:::

Đây là một sơ đồ, một định lý cho mỗi $\varphi$. Chứng minh của nó không dùng tiên đề nào về các tập.

::: proof
Ta dùng quy nạp theo $\varphi$. Một công thức nguyên tử bằng sự tương đối hóa của nó. Nếu $\varphi$ và $\psi$ tuyệt đối cho $M$ thì $\neg \varphi$, $\varphi \wedge \psi$ và các cách kết hợp khác cũng vậy, vì sự tương đối hóa không làm thay đổi các phép nối.

Cho $\varphi(y, \bar{z})$ là $\exists x \in y\ \psi(x, y, \bar{z})$, và cho $b, \bar{c} \in M$. Khi đó $\varphi^M(b, \bar{c})$ nói rằng: có $a \in M$ với $a \in b$ và $\psi^M(a, b, \bar{c})$. Vì $M$ bắc cầu và $b \in M$, mỗi $a \in b$ thuộc $M$. Vậy ta có thể bỏ “$a \in M$”. Theo giả thiết quy nạp cho $\psi$, ta có thể thay $\psi^M(a, b, \bar{c})$ bằng $\psi(a, b, \bar{c})$. Ta được: có $a \in b$ với $\psi(a, b, \bar{c})$, và đây là $\varphi(b, \bar{c})$. Công thức $\forall x \in y\ \psi$ là $\neg \exists x \in y\ \neg \psi$.
:::

@fig:absm-bounded cho thấy lý do.

::: figure fig:absm-bounded {fig=f9-absm-bounded width=0.8}
Những gì một công thức $\Delta_0$ với tham số $b = \{\{1\}, 2\}$ có thể thấy. Lượng từ bị chặn đầu tiên của nó chạy trên các phần tử của $b$, lượng từ tiếp theo chạy trên các phần tử của những phần tử này, và cứ thế. Tất cả các tập này thuộc $\operatorname{TC}(b)$, khung nét đứt. Một lớp bắc cầu chứa $b$ thì chứa tất cả chúng. Các điểm rỗng là những tập khác, mà công thức không bao giờ hỏi đến.
:::

Giá trị chân lý của $\varphi(b)$ chỉ phụ thuộc vào $b$ và vào các tập trong $\operatorname{TC}(b)$.

## Một danh sách các khái niệm tuyệt đối

::: proposition prop:absm-basic-notions (Các khái niệm tuyệt đối cơ bản)
Các khái niệm sau có thể được định nghĩa bằng các công thức $\Delta_0$ trong ZF. Vậy chúng tuyệt đối cho mỗi lớp bắc cầu $M$.

1. $x \subseteq y$; $x = \emptyset$; $z = \{x, y\}$; $z = x \cup y$; $z = x \cap y$; $z = x \setminus y$; $z = \bigcup x$; $z = x \cup \{x\}$.
2. $z = (x, y)$; “$z$ là một cặp có thứ tự”; $z = x \times y$.
3. “$r$ là một quan hệ”; “$f$ là một hàm”; $x \in \operatorname{dom} f$; $y \in \operatorname{ran} f$; $f(x) = y$; “$f$ là một song ánh từ $x$ lên $y$”; $g = f \restriction x$.
4. “$x$ bắc cầu”; “$x$ là một số thứ tự”; “$x$ là một số thứ tự giới hạn”; “$x$ là một số tự nhiên”; $x = \omega$.
:::

::: proof
Ta làm một công thức cho mỗi loại. Các công thức khác theo cùng khuôn mẫu.

*Các đẳng thức.* Đẳng thức $z = \bigcup x$ nói hai phép bao hàm: $\forall y \in x\ \forall u \in y\ (u \in z)$ và $\forall u \in z\ \exists y \in x\ (u \in y)$. Hơn nữa $z = \{x, y\}$ là $x \in z \wedge y \in z \wedge \forall u \in z\ (u = x \vee u = y)$.

*Các cặp có thứ tự.* Theo định nghĩa, $(x, y) = \{\{x\}, \{x, y\}\}$. Vậy $z = (x, y)$ là
$$ \exists u \in z\ \exists v \in z\ \bigl( u = \{x\} \wedge v = \{x, y\} \wedge \forall w \in z\ (w = u \vee w = v) \bigr) , $$
trong đó $u = \{x\}$ và $v = \{x, y\}$ thay cho các công thức $\Delta_0$ ở trên. Với “$z$ là một cặp có thứ tự”, ta không được viết $\exists x\, \exists y$, vì các lượng từ này không có cận. Nhưng các tọa độ là phần tử của các phần tử của $z$. Vậy ta viết $\exists u \in z\ \exists x \in u\ \exists v \in z\ \exists y \in v\ (z = (x, y))$.

*Các quan hệ và các hàm.* Câu “$r$ là một quan hệ” là $\forall p \in r\ (p \text{ là một cặp có thứ tự})$. Câu “có $y$ với $(x, y) \in f$” là $\exists p \in f\ \exists v \in p\ \exists y \in v\ (p = (x, y))$, và đây là $x \in \operatorname{dom} f$. Theo cách này, mỗi lượng từ trên các tọa độ của các cặp trong $f$ được ba cận. Câu “$f$ là một hàm” nói rằng $f$ là một quan hệ và rằng hai cặp trong $f$ có cùng tọa độ thứ nhất thì bằng nhau.

*Các số thứ tự.* Câu “$x$ bắc cầu” là $\forall y \in x\ \forall z \in y\ (z \in x)$. Theo tiên đề chính quy, $x$ là một số thứ tự khi và chỉ khi $x$ bắc cầu và $\forall y \in x\ \forall z \in x\ (y \in z \vee y = z \vee z \in y)$. Thật vậy, quan hệ $\in$ bị chặn dưới tốt trên $x$, nên một thứ tự tuyến tính theo $\in$ là một thứ tự tốt. Một số thứ tự $x$ là giới hạn nếu nó khác rỗng và $\forall y \in x\ \exists z \in x\ (y \in z)$. Một số tự nhiên là một số thứ tự $x$ sao cho cả $x$ lẫn các phần tử của $x$ đều không phải là giới hạn. Cuối cùng, $\omega$ là số thứ tự giới hạn duy nhất không có số thứ tự giới hạn nào làm phần tử.
:::

::: example ex:absm-ordered-pair (“Là một cặp có thứ tự” trong một tập nhỏ)
Cho $M = \{0, 1, 2, \{1\}, z\}$ với $z = (0, 1) = \{\{0\}, \{0, 1\}\} = \{1, 2\}$. Tập $M$ bắc cầu. Công thức “$z$ là một cặp có thứ tự” bắt đầu bằng $\exists u \in z$. Ta lấy $u = 1$ và $x = 0 \in u$. Sau đó $v = 2$ và $y = 1 \in v$, và $z = (0, 1)$ đúng: $u = \{0\}$, $v = \{0, 1\}$, và $z$ không có phần tử nào khác. Câu trả lời là như nhau trong mỗi tập bắc cầu chứa $z$. Tập $M' = \{0, z\}$ không bắc cầu. Trong $M'$ không có $u \in z$ nào, nên $M'$ nói rằng $z$ rỗng.
:::

Mệnh đề này không nói rằng $M$ chứa các tập ta muốn: $\{1, 2\} \notin \omega$. Nếu các tiên đề cặp, hợp và tách đúng trong $M$ thì $M$ đóng với $\{x, y\}$, $(x, y)$, $x \cup y$, $\bigcup x$, $x \setminus y$, $\operatorname{dom} f$ và $\operatorname{ran} f$. Nếu có thêm tiên đề thay thế trong $M$ thì nó cũng đóng với $x \times y$. Trước hết ta lập $\{a\} \times y$ với một $a \in x$, rồi lập tập của tất cả các tập này, rồi lấy hợp của tập đó.

## Một lượng từ không có cận

::: definition def:absm-sigma-one ($\Sigma_1$ và $\Pi_1$)
Cho $\varphi$ là một công thức $\Delta_0$. Một công thức $\exists y_1 \dots \exists y_k\, \varphi$ được gọi là $\Sigma_1$, và một công thức $\forall y_1 \dots \forall y_k\, \varphi$ được gọi là $\Pi_1$. Cho $T$ là một lý thuyết. Một công thức là $\Delta_1$ *trong* $T$ nếu $T$ chứng minh rằng nó tương đương với một công thức $\Sigma_1$, và cũng chứng minh rằng nó tương đương với một công thức $\Pi_1$.
:::

::: corollary cor:absm-sigma-one ($\Sigma_1$ đi lên, $\Pi_1$ đi xuống)
Cho $M$ là một lớp bắc cầu.

1. Mỗi công thức $\Sigma_1$ tuyệt đối đi lên cho $M$, và mỗi công thức $\Pi_1$ tuyệt đối đi xuống cho $M$.
2. Nếu $\varphi$ là $\Delta_1$ trong $T$, và các tiên đề của $T$ đúng trong $M$ và trong $\mathbf{V}$, thì $\varphi$ tuyệt đối cho $M$.
:::

::: proof
*Phần 1.* Cho $\varphi(\bar{y}, \bar{x})$ là $\Delta_0$. Nếu $\bar{a} \in M$ và có $\bar{b} \in M$ thỏa $\varphi^M(\bar{b}, \bar{a})$ thì $\varphi(\bar{b}, \bar{a})$ theo @thm:absm-delta-zero. Vậy $\exists \bar{y}\, \varphi(\bar{y}, \bar{a})$ đúng trong $\mathbf{V}$. Phủ định của một công thức $\Pi_1$ tương đương với một công thức $\Sigma_1$, và điều này cho khẳng định còn lại.

*Phần 2.* Giả sử $T$ chứng minh $\varphi \leftrightarrow \sigma$ và $\varphi \leftrightarrow \pi$ với $\sigma$ là một công thức $\Sigma_1$ và $\pi$ là một công thức $\Pi_1$. Các tương đương này đúng trong $M$ và trong $\mathbf{V}$. Nếu $\varphi^M(\bar{a})$ thì $\sigma^M(\bar{a})$, nên $\sigma(\bar{a})$ theo phần 1, và do đó $\varphi(\bar{a})$. Nếu $\varphi(\bar{a})$ thì $\pi(\bar{a})$, nên $\pi^M(\bar{a})$, và do đó $\varphi^M(\bar{a})$.
:::

Phần 2 chỉ cần hữu hạn tiên đề của $T$ xuất hiện trong hai chứng minh đó. Xem @fig:absm-hierarchy.

::: figure fig:absm-hierarchy {fig=f9-absm-hierarchy width=0.85}
Bốn lớp công thức và chiều mà tính đúng truyền đi giữa một lớp bắc cầu $M$ và $\mathbf{V}$. Các công thức $\Delta_0$ là tuyệt đối. Các công thức $\Sigma_1$ đi lên, vì một nhân chứng trong $M$ là một nhân chứng trong $\mathbf{V}$. Các công thức $\Pi_1$ đi xuống. Các công thức $\Delta_1$ đi theo cả hai chiều, với các mô hình của lý thuyết $T$.
:::

Ví dụ, “$x$ đếm được” là công thức $\Sigma_1$ sau: $\exists f\ (f \text{ là một đơn ánh từ } x \text{ vào } \omega)$. Ở đây $\omega$ cần một lượng từ thứ hai $\exists w$ với $w = \omega$. Nếu một mô hình $M$ nói rằng $x$ đếm được thì $x$ đếm được. Chiều ngược lại không đúng, như Mục 1.7 cho thấy. Câu “$R$ bị chặn dưới tốt trên $A$” là một công thức $\Pi_1$: mỗi $X$ là một tập con khác rỗng của $A$ có một phần tử $R$-tối tiểu. Mục 1.5 chỉ ra rằng nó cũng là $\Sigma_1$ trong ZF.

## Các khái niệm thay đổi

::: example ex:absm-not-absolute (Ba khái niệm không tuyệt đối)
Cho $M$ là số thứ tự $\omega + 2 = \{0, 1, 2, \dots, \omega, \omega + 1\}$. Đây là một tập bắc cầu, và các phần tử của nó là các số thứ tự.

1. *“$x$ là một bản số”.* Câu này nói rằng $x$ là một số thứ tự, và không hàm nào đi từ một phần tử của $x$ lên $x$. Không phần tử nào của $M$ là một cặp có thứ tự. Thật vậy, mỗi phần tử khác rỗng của $M$ chứa $0$, còn cả hai phần tử $\{a\}$ và $\{a, b\}$ của một cặp đều khác rỗng. Vậy $M$ không có hàm nào ngoài $\emptyset$. Nó nói rằng $\omega + 1$ là một bản số, và điều này sai trong $\mathbf{V}$.
2. *“$x$ không đếm được”.* Vì cùng lý do đó, $M$ nói rằng $\omega + 1$ không đếm được. Trong $\mathbf{V}$, tập này đếm được.
3. *“$y$ là tập lũy thừa của $x$”.* Các tập con của $2$ là $0$, $1$, $\{1\}$ và $2$. Trong $M$ chỉ có $0$, $1$ và $2$. Vậy $M$ nói rằng $3 = \{0, 1, 2\}$ là tập lũy thừa của $2$. Tổng quát, $M$ nói rằng $n + 1$ là tập lũy thừa của $n$.
:::

Cả ba đều là khái niệm $\Pi_1$: chúng bắt đầu bằng “với mỗi hàm” hoặc “với mỗi tập con”. Một mô hình nhỏ thiếu các hàm và các tập con, nên nó có thể tin một phát biểu như vậy vì không có phản ví dụ. Mô hình $\omega + 2$ thỏa ít tiên đề. Nhưng một mô hình bắc cầu đếm được của nhiều tiên đề cũng mắc các lỗi như vậy, như Mục 1.7 cho thấy.

::: pitfall
Câu “$x$ hữu hạn” trông giống “$x$ đếm được”, nhưng nó tuyệt đối cho các mô hình bắc cầu của ZF không có tiên đề tập lũy thừa. Nếu $x \in M$ hữu hạn thì một song ánh từ một $n \in \omega$ lên $x$ là một tập con hữu hạn của $M$. Mô hình $M$ chứa các tập con hữu hạn của nó theo tiên đề cặp và tiên đề hợp. Vậy “hữu hạn” vừa đi xuống vừa đi lên.
:::

::: check chk:absm-delta-zero
1. Viết “$z = x \cap y$” và “$x$ là một tập đơn tử” thành các công thức $\Delta_0$.
2. Câu “$x$ và $y$ cùng lực lượng” là $\Sigma_1$, $\Pi_1$ hay cả hai? Nó tuyệt đối theo chiều nào?
3. Cho $M \subseteq N$ là các lớp bắc cầu, và cho $\alpha \in M$ là một bản số trong $N$. Số thứ tự $\alpha$ có phải là một bản số trong $M$ không?
:::
