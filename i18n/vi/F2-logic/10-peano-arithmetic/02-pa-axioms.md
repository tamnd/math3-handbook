---
title: Số học Robinson và số học Peano
source: content/F2-logic/10-peano-arithmetic/02-pa-axioms.md
source_hash: "f77c13b5"
translator: agent
reviewed_by: ""
---

Mục này cố định ngôn ngữ và viết ra hai tập tiên đề. Tập thứ nhất là một danh sách hữu hạn các sự kiện về hàm kế tiếp, phép cộng và phép nhân. Tập thứ hai thêm tiên đề quy nạp của @sec:pa-two-kinds cho mỗi công thức.

## Ngôn ngữ và mô hình chuẩn

::: definition def:pa-language (Ngôn ngữ của số học)
*Ngôn ngữ của số học* $\mathcal{L}_A$ có một ký hiệu hằng $0$, một ký hiệu hàm một ngôi $S$, hai ký hiệu hàm hai ngôi $+$ và $\cdot$, và một ký hiệu quan hệ hai ngôi $<$.
:::

::: lean def:pa-language
:::

Đây là ngôn ngữ $\mathcal{L}_{\mathrm{ar}}$ của Chương 5 và $\mathcal{L}_A$ của Chương 8. Ta viết $x + y$, $x \cdot y$ và $x < y$ với ký hiệu đặt giữa các đối số, viết $x \leq y$ cho $x < y \vee x = y$, và $x \neq y$ cho $\neg (x = y)$.

::: definition def:pa-standard-model (Mô hình chuẩn)
**Mô hình chuẩn của số học** là $\mathcal{L}_A$-cấu trúc $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$ với tập nền $\mathbb{N}$, trong đó $0$ là số $0$, $S(n) = n + 1$, và $+$, $\cdot$ và $<$ có nghĩa thông thường. Lý thuyết $\operatorname{Th}(\mathfrak{N})$ của nó được gọi là *số học đúng*.
:::

::: lean def:pa-standard-model
:::

::: definition def:pa-numeral (Số hạng số)
Với mỗi $n \in \mathbb{N}$, **số hạng số** $\bar{n}$ là hạng thức đóng được định nghĩa bằng đệ quy: $\bar{0} = 0$ và $\overline{n + 1} = S(\bar{n})$.
:::

::: lean def:pa-numeral
:::

Vậy $\bar{3}$ là $S(S(S(0)))$. Trong $\mathfrak{N}$, giá trị của $\bar{n}$ là $n$, bằng quy nạp theo $n$. Trong một cấu trúc $\mathfrak{M}$ khác, giá trị $\bar{n}^{\mathfrak{M}}$ là phần tử đạt được từ $0^{\mathfrak{M}}$ sau $n$ bước của $S^{\mathfrak{M}}$.

## Số học Robinson

::: definition def:pa-robinson (Số học Robinson)
**Số học Robinson** $\mathsf{Q}$ là tập các bao đóng phổ dụng của tám công thức sau.

| Tên | Tiên đề |
|---|---|
| Q1 | $S(x) \neq 0$ |
| Q2 | $S(x) = S(y) \to x = y$ |
| Q3 | $x \neq 0 \to \exists y \, (x = S(y))$ |
| Q4 | $x + 0 = x$ |
| Q5 | $x + S(y) = S(x + y)$ |
| Q6 | $x \cdot 0 = 0$ |
| Q7 | $x \cdot S(y) = x \cdot y + x$ |
| Q8 | $x < y \leftrightarrow \exists z \, (x + S(z) = y)$ |
:::

::: lean def:pa-robinson
:::

Các tiên đề Q1 đến Q7 là các tiên đề của R. M. Robinson. Q8 định nghĩa thứ tự từ phép cộng, vì ngôn ngữ của ta có ký hiệu $<$. Mỗi tiên đề đều đúng trong $\mathfrak{N}$. Q4 đến Q7 là các định nghĩa đệ quy của phép cộng và phép nhân trong F1, Chương 7.

Để chứng minh $\mathsf{Q} \vdash \sigma$, ta sẽ chỉ ra rằng mỗi mô hình của $\mathsf{Q}$ đều thỏa $\sigma$. Khi đó $\mathsf{Q} \models \sigma$, và $\mathsf{Q} \vdash \sigma$ theo @cor:henk-strong-completeness. Trong các chứng minh, ta gọi tên các phần tử của một mô hình bằng các hạng thức của ngôn ngữ, và viết $0$, $S$, $+$, $\cdot$ và $<$ cho các giá trị của chúng trong mô hình. Ta dùng phương pháp này trong suốt chương.

::: proposition prop:pa-numerals (Q tính toán với các số hạng số)
Với mọi $n, m \in \mathbb{N}$:

1. $\mathsf{Q} \vdash \bar{n} + \bar{m} = \overline{n + m}$ và $\mathsf{Q} \vdash \bar{n} \cdot \bar{m} = \overline{n m}$;
2. nếu $n \neq m$, thì $\mathsf{Q} \vdash \bar{n} \neq \bar{m}$;
3. $\mathsf{Q} \vdash \neg (x < 0)$ và $\mathsf{Q} \vdash x < S(y) \leftrightarrow (x < y \vee x = y)$; vậy với $n \geq 1$, $\mathsf{Q} \vdash x < \bar{n} \leftrightarrow (x = \bar{0} \vee x = \bar{1} \vee \dots \vee x = \overline{n - 1})$;
4. nếu $n < m$, thì $\mathsf{Q} \vdash \bar{n} < \bar{m}$, và nếu $n \geq m$, thì $\mathsf{Q} \vdash \neg (\bar{n} < \bar{m})$.
:::

::: proof
Cho $\mathfrak{M}$ là một mô hình của $\mathsf{Q}$. Mỗi phép quy nạp dưới đây là theo một số $m$ hay $n$ của $\mathbb{N}$, bên ngoài lý thuyết. Lý thuyết $\mathsf{Q}$ không có tiên đề quy nạp nào.

1. Với $m = 0$, $\bar{n} + \bar{0} = \bar{n}$ theo Q4. Ở bước quy nạp, $\bar{n} + \overline{m + 1} = \bar{n} + S(\bar{m}) = S(\bar{n} + \bar{m}) = S(\overline{n + m}) = \overline{n + m + 1}$ theo Q5 và giả thiết quy nạp. Với phép nhân, $\bar{n} \cdot \bar{0} = 0$ theo Q6, và $\bar{n} \cdot S(\bar{m}) = \bar{n} \cdot \bar{m} + \bar{n} = \overline{n m} + \bar{n} = \overline{n m + n}$ theo Q7, giả thiết quy nạp và phần về phép cộng.
2. Cho $n < m$, và quy nạp theo $n$. Nếu $n = 0$, thì $\bar{m} = S(\overline{m - 1}) \neq 0$ theo Q1. Nếu $n \geq 1$ và $\bar{n} = \bar{m}$, thì $S(\overline{n - 1}) = S(\overline{m - 1})$, nên $\overline{n - 1} = \overline{m - 1}$ theo Q2, trái với giả thiết quy nạp.
3. Theo Q8, $x < 0$ nghĩa là $x + S(z) = 0$ với một $z$ nào đó. Nhưng $x + S(z) = S(x + z) \neq 0$ theo Q5 và Q1. Tiếp theo, $x < S(y)$ nghĩa là $x + S(z) = S(y)$ với một $z$ nào đó, tức là $S(x + z) = S(y)$, tức là $x + z = y$ theo Q2. Theo Q3, $z = 0$ hoặc $z = S(w)$. Nếu $z = 0$, thì $x = y$ theo Q4. Nếu $z = S(w)$, thì $x + S(w) = y$, nên $x < y$. Chiều ngược lại đi qua cùng các bước theo thứ tự ngược. Khẳng định cuối cùng suy ra bằng quy nạp theo $n$.
4. Nếu $n < m$, thì $\bar{n}$ là một trong các hạng thức trong danh sách của phần 3 cho $\bar{m}$. Nếu $n \geq m$ và $\bar{n} < \bar{m}$, thì $\bar{n} = \bar{k}$ với một $k < m \leq n$ nào đó theo phần 3, trái với phần 2.
:::

Vậy $\mathsf{Q}$ quyết định được mọi câu không có biến. Một câu như vậy so sánh các hạng thức đóng. Theo phần 1, mỗi hạng thức đóng bằng một số hạng số trong $\mathsf{Q}$, và phần 2 và 4 quyết định phép so sánh. @sec:pa-proves mở rộng điều này cho các câu có lượng từ bị chặn.

## Những gì Q không chứng minh được

$\mathsf{Q}$ chứng minh các sự kiện về những số cụ thể. Nó không chứng minh các luật tổng quát như $x + y = y + x$. Để thấy điều này, ta dựng một mô hình trong đó luật này không đúng.

::: proposition prop:pa-q-not-commutative (Một mô hình của Q trong đó phép cộng không giao hoán)
$\mathsf{Q} \nvdash \forall x \, \forall y \, (x + y = y + x)$.
:::

::: proof
Cho $M = \mathbb{N} \cup \{a, b\}$ với hai phần tử mới $a$ và $b$. Gọi $a$ và $b$ là các phần tử *mới*. Định nghĩa các phép toán của $\mathfrak{M}$ như sau. Trên $\mathbb{N}$ chúng là các phép toán thông thường. Đặt $S(a) = a$ và $S(b) = b$. Với phép cộng, $x + y = y$ khi $y$ mới, và $x + n = x$ khi $x$ mới và $n \in \mathbb{N}$. Với phép nhân, $x \cdot 0 = 0$, $x \cdot n = x$ khi $x$ mới và $n \geq 1$, $0 \cdot y = 0$ và $n \cdot y = y$ khi $y$ mới và $n \geq 1$, và $x \cdot y = x$ khi $x$ và $y$ đều mới. Định nghĩa $<$ bằng Q8.

Q1, Q2 và Q3 đúng: $S$ là đơn ánh, $0$ không là một giá trị của $S$, và $a = S(a)$, $b = S(b)$. Q4 đúng với mỗi $x$. Với Q5, nếu $y$ mới thì cả hai vế đều bằng $y$, vì $S(y) = y$. Nếu $y \in \mathbb{N}$ và $x$ mới, cả hai vế đều bằng $x$. Trên $\mathbb{N}$, Q5 là luật thông thường. Việc kiểm tra Q6 và Q7 tương tự. Chẳng hạn, với $x$ và $y$ mới, $x \cdot S(y) = x \cdot y = x$ và $x \cdot y + x = x + x = x$. Vậy $\mathfrak{M} \models \mathsf{Q}$. Nhưng $a + b = b$ và $b + a = a$. Vậy $\mathfrak{M}$ không thỏa $\forall x \, \forall y \, (x + y = y + x)$, và theo tính đúng đắn (@thm:fnd-soundness), $\mathsf{Q}$ không chứng minh được câu đó.
:::

@fig:pa-q-countermodel cho thấy cấu trúc này. Cùng mô hình đó chỉ ra rằng $\mathsf{Q}$ không chứng minh được $S(x) \neq x$, cũng không chứng minh được $\neg (x < x)$, vì $a + S(a) = a$.

::: figure fig:pa-q-countermodel {fig=f2-pa-q-countermodel width=0.95}
Mô hình của $\mathsf{Q}$ trong @prop:pa-q-not-commutative. Các số $0, 1, 2, \dots$ với các mũi tên kế tiếp, và hai điểm mới $a$ và $b$, mỗi điểm là phần tử kế tiếp của chính nó. Bảng cho $x + y$ với các điểm mới: một phần tử mới ở bên phải thắng, và cộng một số vào một phần tử mới thì phần tử đó không đổi. Vậy $a + b = b$ trong khi $b + a = a$.
:::

## Số học Peano

::: definition def:pa-induction-schema (Lược đồ quy nạp)
Cho $\varphi(x, y_1, \dots, y_m)$ là một công thức của $\mathcal{L}_A$. *Tiên đề quy nạp* $\mathrm{I}_\varphi$ của nó là câu
$$ \forall y_1 \cdots \forall y_m \, \Bigl( \bigl( \varphi(0, \bar{y}) \wedge \forall x \, (\varphi(x, \bar{y}) \to \varphi(S(x), \bar{y})) \bigr) \to \forall x \, \varphi(x, \bar{y}) \Bigr) , $$
trong đó $\bar{y}$ thay cho $y_1, \dots, y_m$. **Lược đồ quy nạp** là tập các câu $\mathrm{I}_\varphi$ với mọi công thức $\varphi$.
:::

::: lean def:pa-induction-schema
:::

Một tập tiên đề cùng một dạng, với một tiên đề cho mỗi công thức, là một **lược đồ tiên đề**. Lược đồ quy nạp là vô hạn, nhưng một chương trình có thể liệt kê các phần tử của nó, và có thể quyết định một câu cho trước có phải là một trong số chúng hay không. @fig:pa-induction-schema liệt kê các phần tử đầu tiên. Các biến $y_j$ là các tham số. Trong một mô hình $\mathfrak{M}$, tiên đề $\mathrm{I}_\varphi$ nói rằng mỗi tập được định nghĩa bởi $\varphi$ với các tham số từ $M$ là toàn bộ $M$, nếu nó chứa $0$ và đóng với $S$.

::: figure fig:pa-induction-schema {fig=f2-pa-induction-schema width=0.95}
Lược đồ quy nạp như một cột các tiên đề, một tiên đề cho mỗi công thức $\varphi$. Mỗi tiên đề phủ tập mà công thức của nó định nghĩa. Cột này kéo dài mãi, nhưng nó chỉ chạm tới các tập định nghĩa được, vẽ thành các chấm giữa các tập con của mô hình.
:::

::: definition def:pa-peano-arithmetic (Số học Peano)
**Số học Peano** $\mathsf{PA}$ là tập các câu gồm các tiên đề của $\mathsf{Q}$ và lược đồ quy nạp.
:::

::: lean def:pa-peano-arithmetic
:::

Mỗi tiên đề của $\mathsf{PA}$ đều đúng trong $\mathfrak{N}$: mỗi $\mathrm{I}_\varphi$ đúng vì $\mathbb{N}$ thỏa quy nạp cho mọi tập con. Vậy $\mathfrak{N} \models \mathsf{PA}$, và $\mathsf{PA}$ phi mâu thuẫn (@cor:fnd-consistent-if-model). Như trong Chương 9, $\operatorname{Cn}(\mathsf{PA})$ là tập các câu mà $\mathsf{PA}$ suy ra được. Nó nằm trong $\operatorname{Th}(\mathfrak{N})$. Chương 11 chỉ ra rằng hai tập này khác nhau.

::: check chk:pa-axioms
1. Dùng các tiên đề của $\mathsf{Q}$ để suy ra $\bar{1} + \bar{1} = \bar{2}$, nêu tên tiên đề ở mỗi bước.
2. Tiên đề nào của $\mathsf{Q}$ không đúng trong $(\mathbb{Z}, 0, x \mapsto x + 1, +, \cdot, <)$? Thứ tự có còn được cho bởi Q8 không?
3. Viết tiên đề quy nạp $\mathrm{I}_\varphi$ cho $\varphi(x, y)$ là $y + x = x + y$. Trong một mô hình, nó nói về tập nào?
:::
