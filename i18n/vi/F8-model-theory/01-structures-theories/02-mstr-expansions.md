---
title: "Những ngôn ngữ lớn dần"
source: content/F8-model-theory/01-structures-theories/02-mstr-expansions.md
source_hash: "b88941da"
translator: agent
reviewed_by: ""
---

Một công thức chỉ nói được về một phần tử qua một biến hoặc qua một tên. Trong mục này, ta thêm các tên vào ngôn ngữ khi cần đến chúng. Quy tắc ở cuối mục cho biết khi nào có thể bỏ các tên ấy đi.

## Thêm ký hiệu trên cùng một miền

::: definition def:mstr-expansion (Mở rộng ngôn ngữ, thu hẹp và tên)
Cho $\mathcal{L} \subseteq \mathcal{L}'$ là các ngôn ngữ. Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc và $\mathfrak{M}'$ là một $\mathcal{L}'$-cấu trúc có cùng miền, sao cho mỗi ký hiệu của $\mathcal{L}$ có cùng nghĩa trong cả hai cấu trúc. Khi đó $\mathfrak{M}'$ là một **mở rộng ngôn ngữ** (expansion) của $\mathfrak{M}$ lên $\mathcal{L}'$, và $\mathfrak{M}$ là **thu hẹp** (reduct) của $\mathfrak{M}'$ về $\mathcal{L}$.

Cho $A \subseteq M$. Ngôn ngữ $\mathcal{L}(A)$ là $\mathcal{L}$ thêm một ký hiệu hằng mới $c_a$ cho mỗi $a \in A$, và các phần tử khác nhau có các ký hiệu khác nhau. Cấu trúc $\mathfrak{M}_A$ là mở rộng ngôn ngữ của $\mathfrak{M}$ lên $\mathcal{L}(A)$ trong đó $c_a$ có giá trị $a$.
:::

::: lean def:mstr-expansion
:::

Một *mở rộng* có thêm phần tử, còn một *mở rộng ngôn ngữ* có thêm ký hiệu trên cùng các phần tử. Trường sắp thứ tự $(\mathbb{R}, +, \cdot, <)$ là một mở rộng ngôn ngữ của $(\mathbb{R}, <)$, và là một mở rộng của $(\mathbb{Q}, +, \cdot, <)$. Định nghĩa của chân lý (@def:fol-satisfaction) chỉ dùng miền và các ký hiệu xuất hiện trong công thức. Vậy một $\mathcal{L}$-công thức nói cùng một điều trong $\mathfrak{M}'$ và trong $\mathfrak{M}$.

Thêm ký hiệu có thể cho thêm tập định nghĩa được, và làm cho số tự đẳng cấu ít đi hoặc giữ nguyên. @fig:mstr-names cho thấy điều này khi thêm tên.

::: figure fig:mstr-names {fig=f8-mstr-names width=0.95}
Trên: thứ tự $(\mathbb{Z}, <)$. Phép tịnh tiến thêm 1 dời mỗi điểm và là một tự đẳng cấu. Dưới: cùng thứ tự đó với các tên $c_0$ và $c_3$ cho hai điểm. Bây giờ phép tịnh tiến không còn là tự đẳng cấu, vì nó dời các điểm có tên. Hình vẽ tám trong số vô hạn điểm.
:::

::: example ex:mstr-named-zero (Một tên trong thứ tự của các số nguyên)
Trong $(\mathbb{Z}, <)$ không phần tử nào định nghĩa được không cần tham số. Thật vậy, phép tịnh tiến $x \mapsto x + 1$ là một tự đẳng cấu, và theo @thm:dfn-automorphism nó ánh xạ mỗi tập định nghĩa được không cần tham số lên chính tập ấy. Nhưng nó không ánh xạ tập một phần tử nào lên chính tập ấy. Bây giờ ta đặt một tên cho $0$. Trong $(\mathbb{Z}, <, 0)$, công thức $\nu(c_0, x)$ lấy từ @ex:mstr-even-integers định nghĩa $\{1\}$. Cũng như vậy, mỗi số nguyên định nghĩa được không cần tham số, vì ta đi từ $0$ tới số ấy bằng hữu hạn bước, mỗi bước sang điểm kề sau hoặc điểm kề trước.
:::

Một tên làm cùng công việc như một tham số. Cho $\varphi(x, y)$ là một $\mathcal{L}$-công thức và $a$ là một bộ trong $A$. Ta viết $\varphi(x, c_a)$ cho công thức có các hằng của $a$ thay vào chỗ của $y$. Khi đó một bộ $b$ trong $M$ thỏa mãn $\varphi(x, c_a)$ trong $\mathfrak{M}_A$ khi và chỉ khi $\mathfrak{M} \models \varphi(b, a)$ (@thm:fol-substitution). Vậy các tập định nghĩa được trong $\mathfrak{M}$ với tham số lấy từ $A$ (@def:dfn-definable) chính là các tập định nghĩa được trong $\mathfrak{M}_A$ không cần tham số. Từ nay ta viết $a$ thay cho $c_a$ ở những chỗ không thể nhầm lẫn, và ta gọi $\varphi(x, a)$ là một công thức *trên* $A$. Tập mà nó định nghĩa là *định nghĩa được trên* $A$. “Định nghĩa được” mà không nói gì thêm nghĩa là định nghĩa được trên $M$.

Số $\mathcal{L}(A)$-công thức là $\lvert \mathcal{L} \rvert + \lvert A \rvert$, vì $\mathcal{L}(A)$ có thêm $\lvert A \rvert$ ký hiệu.

Nhờ các tên, ta có một cách mô tả ngắn gọn cho cấu trúc con sơ cấp: với $\mathfrak{M} \subseteq \mathfrak{N}$, ta có $\mathfrak{M} \preccurlyeq \mathfrak{N}$ khi và chỉ khi $\mathfrak{M}_M \equiv \mathfrak{N}_M$. Cả hai vế đều nói rằng hai cấu trúc thỏa mãn cùng các công thức $\varphi(a)$ với $a$ trong $M$.

## Các hằng mới

Một chứng minh bằng tính compact thường thêm vào các hằng mà lý thuyết không nhắc tới. Một mô hình của lý thuyết có thể cho các hằng này giá trị bất kỳ. Vì thế, điều mà lý thuyết nói về các hằng ấy cũng là điều nó nói về mọi phần tử.

::: lemma lem:mstr-new-constants (Các hằng mới)
Cho $T$ là một tập các $\mathcal{L}$-câu, cho $\varphi(x)$ là một $\mathcal{L}$-công thức với $x = (x_1, \dots, x_n)$, và cho $c = (c_1, \dots, c_n)$ là các ký hiệu hằng khác nhau không thuộc $\mathcal{L}$.

1. Ta có $T \models \varphi(c)$ khi và chỉ khi $T \models \forall x \, \varphi(x)$.
2. Tập $T \cup \{\varphi(c)\}$ có mô hình khi và chỉ khi $T \cup \{\exists x \, \varphi(x)\}$ có mô hình.

Ở vế trái, ngôn ngữ là $\mathcal{L}$ thêm các hằng $c_1, \dots, c_n$.
:::

::: proof
1. Giả sử $T \models \varphi(c)$. Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc và là một mô hình của $T$, và cho $a = (a_1, \dots, a_n)$ là một bộ trong $M$. Mở rộng ngôn ngữ của $\mathfrak{M}$ để được $\mathfrak{M}'$, trong đó $c_i$ nhận giá trị $a_i$. Các hằng này không xuất hiện trong $T$, nên $\mathfrak{M}'$ là một mô hình của $T$. Do đó $\mathfrak{M}' \models \varphi(c)$, nghĩa là $\mathfrak{M} \models \varphi(a)$. Bộ $a$ là tùy ý, nên $\mathfrak{M} \models \forall x \, \varphi(x)$. Ngược lại, một cấu trúc trong đó $\forall x \, \varphi(x)$ đúng thì thỏa mãn $\varphi(c)$ với mỗi giá trị của $c$.

2. Tập $T \cup \{\varphi(c)\}$ không có mô hình khi và chỉ khi $T \models \neg \varphi(c)$. Theo phần 1, điều này đúng khi và chỉ khi $T \models \forall x \, \neg \varphi(x)$, nghĩa là $T \cup \{\exists x \, \varphi(x)\}$ không có mô hình.
:::

::: lean lem:mstr-new-constants
:::

Phần 1 nói về các mô hình điều mà @lem:henk-new-constant nói về các phép suy dẫn: một hằng không xuất hiện trong các tiên đề có thể được thay bằng một biến. Định lý đầy đủ chuyển phát biểu này thành phát biểu kia. Mấy chữ “không thuộc $\mathcal{L}$” là cần thiết. Với $T = \{\varphi(c)\}$ trong đó $c$ thuộc $\mathcal{L}$, ta có $T \models \varphi(c)$, nhưng nói chung $T \models \forall x \, \varphi(x)$ sai.

::: check chk:mstr-expansions
1. Cấu trúc $(\mathbb{Q}, <)$ có phải là một thu hẹp của $(\mathbb{R}, +, \cdot, <)$ không?
2. Những tập con nào của $M$ có dạng $\{a\}$ với một phần tử $a$ định nghĩa được trong $\mathfrak{M}_M$ không cần tham số?
3. Cho $T$ là lý thuyết của các nhóm và $c$ là một hằng mới. Có $T \models c \cdot c = 1$ hay không? Câu nào không chứa $c$ quyết định điều này?
:::
