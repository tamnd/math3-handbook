---
title: Tập phép nối đầy đủ
source: content/F2-logic/02-boolean-algebras-sat/02-bool-complete-sets.md
source_hash: "82213b8f"
translator: agent
reviewed_by: ""
---

Định lý dạng chuẩn còn có một cách đọc thứ hai. Nó bắt đầu từ một bảng, không phải từ một công thức, và nó xây dựng một công thức chỉ với $\neg$, $\wedge$ và $\vee$. Vậy ba phép nối này biểu diễn được mọi bảng. Mục này phát biểu chính xác khẳng định đó và hỏi những tập phép nối nào khác cũng làm được như vậy.

## Hàm Boole

::: definition def:bool-function (Hàm Boole)
Một **hàm Boole** của $n$ đối số là một hàm $f \colon \{0, 1\}^n \to \{0, 1\}$.
:::

::: lean def:bool-function
:::

Chương 1 gọi chúng là hàm chân trị và đã đếm chúng: có $2^{2^n}$ hàm như vậy (@prop:plf-truth-function-count). Một công thức $\varphi$ với $\operatorname{var}(\varphi) \subseteq \{p_1, \dots, p_n\}$ có hàm Boole $f_\varphi$, trong đó $f_\varphi(a_1, \dots, a_n) = \overline{v}(\varphi)$ với phép gán có $v(p_i) = a_i$. Hai công thức như vậy tương đương khi và chỉ khi chúng có cùng hàm.

Một phép nối $k$ ngôi được cho bởi một hàm Boole của $k$ đối số, tức bảng của nó. Năm phép nối của Chương 1 thuộc loại này, và $\bot$ là một phép nối 0 ngôi. Một ví dụ mới là NAND, viết $p \uparrow q$, có giá trị 0 chỉ khi cả hai vế có giá trị 1. Ở F1 nó là $\neg(p \wedge q)$; ở đây nó là một phép nối riêng.

::: definition def:bool-complete-set (Tập đầy đủ hàm)
Một tập $S$ các phép nối là **đầy đủ hàm** nếu với mỗi $n \geq 1$, mỗi hàm Boole của $n$ đối số là hàm của một công thức chỉ dùng các phép nối của $S$ và các biến $p_1, \dots, p_n$.
:::

::: lean def:bool-complete-set
:::

::: theorem thm:bool-functional-completeness (Tính đầy đủ hàm)
Tập $\{\neg, \wedge, \vee\}$ là đầy đủ hàm.
:::

::: proof
Cho $f$ là một hàm Boole của $n \geq 1$ đối số. Nếu $f$ nhận giá trị 1 ở đâu đó, công thức $\delta$ trong chứng minh của @thm:bool-normal-form, xây dựng từ các hàng $a$ có $f(a) = 1$, có hàm $f$, và nó chỉ dùng $\neg$, $\wedge$ và $\vee$. Nếu $f$ là hằng 0, công thức $p_1 \wedge \neg p_1$ có hàm $f$.
:::

::: lean thm:bool-functional-completeness
:::

## Các tập đầy đủ khác

Một tập $S$ là đầy đủ ngay khi $\neg$, $\wedge$ và $\vee$ biểu diễn được bằng $S$, vì khi đó ta có thể thay từng phép nối này trong công thức của @thm:bool-functional-completeness. Ở F1 bạn đã làm điều này cho một số tập (@exr:stmt-complete-sets, @exr:stmt-nand). Với các luật logic:

- $\{\neg, \wedge\}$ là đầy đủ, vì $\psi \vee \chi \equiv \neg(\neg \psi \wedge \neg \chi)$, và theo cùng cách $\{\neg, \vee\}$ là đầy đủ;
- $\{\to, \bot\}$ là đầy đủ, vì $\neg \psi \equiv \psi \to \bot$ và $\psi \vee \chi \equiv \neg \psi \to \chi$, và khi đó ta có $\{\neg, \vee\}$;
- $\{\uparrow\}$ là đầy đủ, vì $\neg \psi \equiv \psi \uparrow \psi$ và $\psi \wedge \chi \equiv (\psi \uparrow \chi) \uparrow (\psi \uparrow \chi)$.

Sự kiện cuối có ý nghĩa với phần cứng. Một con chip chỉ dựng từ một loại cổng NAND tính được mọi hàm Boole, như @fig:bool-nand-gates cho thấy với $\neg$, $\wedge$ và $\vee$.

::: figure fig:bool-nand-gates {fig=f2-bool-nand-gates width=0.95}
Ba mạch làm từ các cổng NAND. Trái: một cổng có cả hai đầu vào bằng $p$ tính $\neg p$. Giữa: một cổng NAND của $p$ và $q$, tiếp theo là một cổng phủ định nó, tính $p \wedge q$. Phải: hai cổng phủ định $p$ và $q$, và cổng thứ ba tính $\neg p \uparrow \neg q$, tức $p \vee q$.
:::

## Các tập không đầy đủ

Để chứng minh một tập không đầy đủ, hãy tìm một tính chất mà mọi công thức trên tập đó có và một hàm Boole nào đó không có. Rồi chứng minh mọi công thức có tính chất đó bằng quy nạp theo công thức.

::: proposition prop:bool-monotone-incomplete (Một tập không đầy đủ)
Cho $\varphi$ là một công thức dựng từ các biến chỉ với $\wedge$, $\vee$ và $\to$. Khi đó $\overline{v}(\varphi) = 1$ với phép gán $v$ cho mọi biến giá trị 1. Vậy $\{\wedge, \vee, \to\}$ không đầy đủ hàm.
:::

::: proof
Quy nạp theo $\varphi$. Một biến $p$ có giá trị $v(p) = 1$. Nếu $\varphi = \psi \circ \chi$ với $\circ \in \{\wedge, \vee, \to\}$, giả thiết quy nạp cho $\psi$ và $\chi$ giá trị 1, và $1 \wedge 1$, $1 \vee 1$ và $1 \to 1$ đều bằng 1. Vậy không công thức nào trên tập này có hàm $f(a) = 1 - a$ của $\neg p$.
:::

::: lean prop:bool-monotone-incomplete
:::

Với tập $\{\wedge, \vee\}$ có thêm một tính chất thứ hai. Sắp thứ tự $\{0, 1\}^n$ theo từng tọa độ, tức $a \leq b$ khi $a_i \leq b_i$ với mọi $i$. Một hàm Boole $f$ là *đơn điệu* khi $a \leq b$ kéo theo $f(a) \leq f(b)$. Các hàm của $\wedge$ và $\vee$ là đơn điệu, và bằng quy nạp mọi công thức theo $\wedge$ và $\vee$ có hàm đơn điệu. Thực ra mọi hàm đơn điệu khác hai hằng đều là hàm của một công thức như vậy: trong chứng minh của @thm:bool-functional-completeness, xóa các literal âm khỏi các phép hội (@exr:bool-complete-sets).

Mỗi tập không đầy đủ đều không đầy đủ vì một lý do loại này. Tiêu chuẩn Post nói rằng một tập $S$ là đầy đủ khi và chỉ khi nó không nằm trong lớp nào trong năm lớp sau. Đó là các hàm có $f(0, \dots, 0) = 0$, các hàm có $f(1, \dots, 1) = 1$, các hàm đơn điệu, các hàm có $f(1 - a_1, \dots, 1 - a_n) = 1 - f(a_1, \dots, a_n)$, và các hàm có dạng $c_0 + c_1 a_1 + \dots + c_n a_n$ theo modulo 2. Ta không chứng minh tiêu chuẩn này. @prop:bool-monotone-incomplete là lớp thứ hai, và @exr:bool-iff-incomplete dùng lớp cuối cùng.

::: check chk:bool-complete-sets
1. Biểu diễn $p \to q$ chỉ bằng $\uparrow$.
2. $\{\vee, \bot\}$ có đầy đủ hàm không? Dùng phép gán cho mọi biến giá trị 0.
3. Hàm của $p \to q$ có đơn điệu không?
:::
