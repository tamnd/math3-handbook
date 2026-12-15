---
title: Vị từ và miền của chúng
source: content/F1-proofs/02-quantifiers/01-predicates.md
source_hash: "b342d6bf"
translator: agent
reviewed_by: ""
---

Hãy xem câu “$x > 3$”. Nó không phải là một mệnh đề, vì nó chưa đúng cũng chưa sai cho đến khi bạn biết $x$. Đặt $x = 5$, bạn được “$5 > 3$”, một mệnh đề đúng. Đặt $x = 2$, bạn được “$2 > 3$”, một mệnh đề sai. Vậy câu này là một cỗ máy: đưa cho nó một số, và nó trả cho bạn một mệnh đề. Chương 1 gọi một câu như vậy là một câu chứa biến. Bây giờ ta đặt cho nó một cái tên và một nghĩa chính xác.

::: definition def:predicate (Vị từ)
Cho $D$ là một bộ sưu tập các đối tượng. Một **vị từ** trên $D$ là một câu $P(x)$ có một chữ $x$ sao cho $P(a)$ là một mệnh đề với mỗi đối tượng $a$ của $D$. Bộ sưu tập $D$ là miền của vị từ. Bộ sưu tập các đối tượng $a$ của $D$ mà $P(a)$ đúng là **tập chân lý** của $P$.
:::

::: lean def:predicate
:::

Ta viết $P(a)$ cho mệnh đề nhận được khi đặt $a$ vào chỗ của $x$. Chữ trong một vị từ chỉ là một chỗ trống để điền. Vị từ “$x > 3$” và vị từ “$t > 3$” là cùng một vị từ, chỉ có chỗ trống mang tên khác.

::: example ex:quant-small-domain (Một vị từ trên một miền nhỏ)
Cho miền $D$ là các số tự nhiên từ 1 đến 24, và cho $P(x)$ là “$x$ là số nguyên tố”. Khi đó $P(2)$, $P(3)$ và $P(23)$ đúng, còn $P(1)$, $P(9)$ và $P(24)$ sai. Tập chân lý của $P$ là
$$ 2, 3, 5, 7, 11, 13, 17, 19, 23 , $$
chín số nguyên tố không vượt quá 24. @fig:quant-truth-set tô đậm các số này.
:::

::: figure fig:quant-truth-set {fig=f1-truth-set width=0.8}
Miền gồm các số tự nhiên từ 1 đến 24, mỗi số là một chấm. Các chấm được tô đậm tạo thành tập chân lý của vị từ “$x$ là số nguyên tố”: chín số mà vị từ cho một mệnh đề đúng.
:::

Chương 4 gọi một bộ sưu tập loại này là một tập hợp, và viết tập chân lý của $P$ trên $D$ là $\{x \in D \mid P(x)\}$. Trong chương này ta chỉ cần ý tưởng về một bộ sưu tập và cụm từ “thuộc $D$”.

## Miền là quan trọng

Miền là một phần của vị từ. Cùng một câu có thể có các tập chân lý khác nhau trên các miền khác nhau.

::: example ex:quant-domain-matters (Một câu, ba miền)
Cho $P(x)$ là “$2x = 1$”.

1. Trên miền $\mathbb{N}$, tập chân lý là rỗng: $2x$ là số chẵn với mỗi số tự nhiên $x$, còn 1 là số lẻ.
2. Trên miền $\mathbb{Z}$, tập chân lý là rỗng vì cùng lý do đó.
3. Trên miền $\mathbb{Q}$, tập chân lý chứa một số, $\tfrac12$.

Bây giờ cho $Q(x)$ là “$x^2 = 4$”. Trên $\mathbb{N}$, tập chân lý của nó chứa số 2 và không chứa gì khác. Trên $\mathbb{Z}$, nó gồm hai số $2$ và $-2$.
:::

Vậy khi gặp một câu có một chữ, trước hết hãy hỏi chữ đó nhận giá trị ở đâu. Trong đại số ở trường phổ thông, miền thường không được nói ra: đó là các số của trục số. Trong sách này, ta nói rõ miền.

Phương trình và bất phương trình là các vị từ. Giải một phương trình là tìm tập chân lý của một vị từ. Khi giải $x^2 - 5x + 6 = 0$ trên $\mathbb{R}$, bạn thấy tập chân lý gồm hai số 2 và 3. Khi giải $x^2 + 1 = 0$ trên $\mathbb{R}$, bạn thấy tập chân lý là rỗng.

## Vị từ có hai chữ

Một câu có thể có nhiều hơn một chữ. Câu “$x < y$” trở thành một mệnh đề khi bạn cho cả $x$ lẫn $y$ nhận giá trị. Ta gọi nó là một vị từ $P(x, y)$ có hai chữ. Miền của nó là bộ sưu tập các cặp $(a, b)$ với $a$ và $b$ thuộc miền của các chữ. Chẳng hạn, “$x < y$” trên các cặp số tự nhiên cho mệnh đề đúng “$2 < 7$” với cặp $(2, 7)$, và mệnh đề sai “$7 < 2$” với cặp $(7, 2)$. Thứ tự trong cặp là quan trọng.

Khi bạn chỉ cho một chữ nhận giá trị, bạn được một vị từ của chữ còn lại. Từ “$x < y$” với $x = 2$, bạn được vị từ “$2 < y$” của chữ $y$. Tập chân lý của nó trên $\mathbb{N}$ là $3, 4, 5, \dots$. Bước này là nguồn gốc của các lượng từ lồng nhau ở @sec:nested-quantifiers.

Các vị từ kết hợp được với các phép nối. Nếu $P(x)$ và $Q(x)$ là các vị từ trên $D$, thì $P(x) \wedge Q(x)$, $P(x) \vee Q(x)$, $\neg P(x)$ và $P(x) \Rightarrow Q(x)$ cũng là các vị từ trên $D$. Tập chân lý của $P(x) \wedge Q(x)$ gồm các đối tượng thuộc cả hai tập chân lý. Tập chân lý của $\neg P(x)$ gồm các đối tượng của $D$ không thuộc tập chân lý của $P$. Đó là các hình vẽ ở @fig:stmt-venn-connectives, với các hình tròn bây giờ là các tập chân lý của $P$ và $Q$.

::: check chk:quant-predicates
1. Cho $P(x)$ là “$x^2 < 10$”. Hãy cho biết tập chân lý của nó trên $\mathbb{N}$ và trên $\mathbb{Z}$.
2. Cho $P(x)$ là “$x$ là số chẵn” và $Q(x)$ là “$x > 4$”, trên các số tự nhiên từ 1 đến 10. Hãy cho biết tập chân lý của $P(x) \wedge Q(x)$ và của $P(x) \Rightarrow Q(x)$.
3. “$x + y = y + x$” có phải là một vị từ trên các cặp số thực không? Tập chân lý của nó là gì?
:::
