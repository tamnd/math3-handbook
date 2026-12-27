---
title: Với mọi và tồn tại
source: content/F1-proofs/02-quantifiers/02-for-all-there-exists.md
source_hash: "a2449add"
translator: agent
reviewed_by: ""
---

Một vị từ trở thành một mệnh đề khi bạn đặt một giá trị vào chỗ của chữ trong nó. Còn hai cách nữa để làm ra một mệnh đề từ vị từ mà không phải chọn giá trị nào. Hãy lấy vị từ “$x$ là số nguyên tố” trên các số tự nhiên từ 1 đến 24 ở @fig:quant-truth-set. Câu “mỗi số trong các số này đều là số nguyên tố” là một mệnh đề, và nó sai: 1 không phải là số nguyên tố. Câu “ít nhất một số trong các số này là số nguyên tố” cũng là một mệnh đề, và nó đúng: 2 là số nguyên tố. Hai câu này nói về toàn bộ miền cùng một lúc.

::: definition def:universal-quantifier (Lượng từ phổ dụng)
Cho $P(x)$ là một vị từ trên một miền $D$. Mệnh đề $\forall x \, P(x)$, đọc là “với mọi $x$, $P(x)$”, đúng khi $P(a)$ đúng với mỗi đối tượng $a$ của $D$, và sai trong trường hợp ngược lại. Ký hiệu $\forall$ là **lượng từ phổ dụng**.
:::

::: lean def:universal-quantifier
:::

::: definition def:existential-quantifier (Lượng từ tồn tại)
Cho $P(x)$ là một vị từ trên một miền $D$. Mệnh đề $\exists x \, P(x)$, đọc là “tồn tại $x$ sao cho $P(x)$”, đúng khi $P(a)$ đúng với ít nhất một đối tượng $a$ của $D$, và sai trong trường hợp ngược lại. Ký hiệu $\exists$ là **lượng từ tồn tại**.
:::

::: lean def:existential-quantifier
:::

Ký hiệu $\forall$ là chữ A lộn ngược, chữ đầu của từ tiếng Anh “all” (tất cả). Ký hiệu $\exists$ là chữ E quay ngược, chữ đầu của từ “exists” (tồn tại). Nói theo tập chân lý: $\forall x \, P(x)$ nói rằng tập chân lý là toàn bộ miền, còn $\exists x \, P(x)$ nói rằng tập chân lý không rỗng.

Khi miền chưa rõ từ ngữ cảnh, ta viết nó sau chữ: $\forall x \in \mathbb{R}, \; x^2 \ge 0$ và $\exists n \in \mathbb{N}, \; n^2 = 49$. Hãy đọc $x \in \mathbb{R}$ là “$x$ thuộc $\mathbb{R}$”. Lời nói thường ngày có nhiều cách diễn đạt mỗi lượng từ, và bảng dưới đây liệt kê một số cách.

| Ký hiệu | Bằng lời |
| --- | --- |
| $\forall x \, P(x)$ | với mọi $x$, $P(x)$; với mỗi $x$; với tất cả $x$; với $x$ bất kỳ; $P(x)$ với mọi $x$; mỗi $x$ đều có tính chất $P$ |
| $\exists x \, P(x)$ | tồn tại $x$ sao cho $P(x)$; có một $x$ sao cho $P(x)$; với một $x$ nào đó; có ít nhất một $x$ có tính chất $P$ |

::: example ex:quant-number-statements (Các mệnh đề có lượng từ về số)
1. $\forall x \in \mathbb{R}, \; x^2 \ge 0$. Đúng: bình phương của một số thực không bao giờ âm.
2. $\exists x \in \mathbb{R}, \; 2x = 1$. Đúng: lấy $x = \tfrac12$.
3. $\exists x \in \mathbb{Z}, \; 2x = 1$. Sai: $2x$ là số chẵn với mỗi số nguyên $x$.
4. $\forall n \in \mathbb{N}, \; n^2 \ge n$. Đúng: với $n = 0$ cả hai vế bằng 0, và với $n \ge 1$ ta có $n^2 = n \cdot n \ge n \cdot 1 = n$.
5. $\forall x \in \mathbb{R}, \; x^2 \ge x$. Sai: với $x = \tfrac12$ ta có $x^2 = \tfrac14$, và $\tfrac14 < \tfrac12$.
:::

Các mục 4 và 5 có cùng một câu trên hai miền, và chúng có giá trị chân lý khác nhau. Miền là một phần của mệnh đề.

## Một chữ “và” dài và một chữ “hoặc” dài

Trên một miền nhỏ, các lượng từ là các phép nối của Chương 1. Cho miền gồm các số 1, 2, 3. Khi đó
$$ \forall x \, P(x) \equiv P(1) \wedge P(2) \wedge P(3), \qquad \exists x \, P(x) \equiv P(1) \vee P(2) \vee P(3) . $$
Với mọi $x$ có nghĩa là: với 1 và với 2 và với 3. Có một $x$ có nghĩa là: 1 thỏa mãn hoặc 2 thỏa mãn hoặc 3 thỏa mãn. Trên một miền vô hạn như $\mathbb{N}$, ta không thể viết hết chữ “và” ra, vì nó không bao giờ kết thúc. Các lượng từ là công cụ cho phép ta vẫn nói được điều đó.

## Chữ bị ràng buộc

Trong mệnh đề $\forall x \in \mathbb{R}, \; x^2 \ge 0$, chữ $x$ không đại diện cho một số cụ thể. Bạn không thể hỏi “$x$ bằng bao nhiêu?”, cũng như bạn không thể hỏi chữ $i$ là số nào trong $\sum_{i=1}^{3} i = 6$. Ta nói rằng lượng từ ràng buộc chữ đó, và ta gọi $x$ là một **biến ràng buộc**. Bạn có thể đổi tên nó: $\forall t \in \mathbb{R}, \; t^2 \ge 0$ là cùng một mệnh đề.

Một chữ không bị lượng từ nào ràng buộc thì giữ cho câu còn là câu chứa biến. Trong “$\exists y \in \mathbb{Z}, \; x = 2y$”, chữ $y$ bị ràng buộc còn chữ $x$ thì không. Vậy câu này là một vị từ của $x$, và nó nói “$x$ là số chẵn”. Tập chân lý của nó trên $\mathbb{Z}$ là các số nguyên chẵn.

## Lượng từ có điều kiện

Thường thì một mệnh đề chỉ nói về một phần của miền. “Mỗi số nguyên tố lớn hơn 2 đều là số lẻ” nói về các số nguyên, nhưng chỉ về các số nguyên tố lớn hơn 2. Bằng ký hiệu, ta đặt điều kiện vào một phép kéo theo:
$$ \forall n \in \mathbb{Z}, \; \bigl( n \text{ là số nguyên tố} \wedge n > 2 \bigr) \Rightarrow n \text{ là số lẻ} . $$
Với các số $n$ không thỏa mãn điều kiện, giả thiết sai, nên phép kéo theo đúng, và các số $n$ này không gây hại gì. “Có một” đi với “và” thay cho “kéo theo”. “Có một số nguyên tố là số chẵn” là
$$ \exists n \in \mathbb{Z}, \; n \text{ là số nguyên tố} \wedge n \text{ là số chẵn} . $$
Ta thường viết tắt các mệnh đề như vậy. Ta viết $\forall x > 0, \; P(x)$ thay cho $\forall x, \; x > 0 \Rightarrow P(x)$, và $\exists x > 0, \; P(x)$ thay cho $\exists x, \; x > 0 \wedge P(x)$.

::: pitfall pit:quant-wrong-connective (Dùng sai phép nối với điều kiện)
“Có một số nguyên tố là số chẵn” không phải là $\exists n, \; n \text{ là số nguyên tố} \Rightarrow n \text{ là số chẵn}$. Mệnh đề đó đúng vì một lý do ngớ ngẩn: lấy $n = 9$. Khi đó “9 là số nguyên tố” sai, nên phép kéo theo đúng. Tương tự, “mỗi số nguyên tố đều là số lẻ” không phải là $\forall n, \; n \text{ là số nguyên tố} \wedge n \text{ là số lẻ}$, mệnh đề nói rằng mỗi số nguyên đều là số nguyên tố và là số lẻ. Hãy dùng “kéo theo” với $\forall$ và “và” với $\exists$.
:::

## Cách chứng minh một mệnh đề có lượng từ

Các định nghĩa cho bạn biết một chứng minh của mỗi loại mệnh đề phải làm gì.

1. Để chứng minh $\exists x \, P(x)$, hãy tìm một đối tượng $a$ của miền và chỉ ra rằng $P(a)$ đúng. Ta gọi $a$ là một nhân chứng. Với $\exists n \in \mathbb{N}, \; n^2 = 49$, nhân chứng là 7.
2. Để chứng minh $\forall x \, P(x)$ trên một miền vô hạn, bạn không thể kiểm tra từng đối tượng một. Bạn lấy một đối tượng $a$ tùy ý của miền, nghĩa là một đối tượng mà về nó bạn không giả sử gì ngoài việc nó thuộc miền. Sau đó bạn chứng minh $P(a)$ bằng những lý lẽ đúng với mọi $a$ như vậy. Mục 4 của @ex:quant-number-statements là một chứng minh loại này.
3. Để chỉ ra rằng $\forall x \, P(x)$ sai, hãy đưa ra một đối tượng $a$ mà $P(a)$ sai. Một $a$ như vậy là một phản ví dụ, như trong đại số ở trường phổ thông. Mục 5 của @ex:quant-number-statements đã dùng phản ví dụ $\tfrac12$.
4. Để chỉ ra rằng $\exists x \, P(x)$ sai, bạn phải chỉ ra rằng $P(a)$ sai với mỗi $a$. Đây là một mệnh đề có “với mọi”, và @sec:negating-quantifiers giải thích vì sao.

Các ví dụ, dù nhiều đến đâu, không bao giờ chứng minh được một mệnh đề có “với mọi” trên một miền vô hạn. Đa thức $n^2 + n + 41$ cho một số nguyên tố với $n = 0, 1, 2, \dots, 39$, nhưng không cho số nguyên tố với $n = 40$, và Chương 3 kể câu chuyện này.

::: check chk:quant-for-all-exists
1. Hãy cho biết giá trị chân lý của mỗi mệnh đề. (a) $\forall n \in \mathbb{N}, \; n + 1 > n$. (b) $\exists x \in \mathbb{Z}, \; x^2 = 2$. (c) $\forall x \in \mathbb{R}, \; x^3 \ge x$. (d) $\exists x \in \mathbb{Q}, \; 3x = 2$.
2. Trên miền 1, 2, 3, 4, hãy viết $\exists x, \; x^2 = x + 2$ thành một phép “hoặc” của bốn mệnh đề, và xác định xem nó có đúng không.
3. Hãy viết “bình phương của mỗi số nguyên lẻ đều là số lẻ” bằng ký hiệu, với điều kiện đặt trong phép nối đúng.
4. Trong $\forall y \in \mathbb{R}, \; x + y > y$, chữ nào bị ràng buộc và chữ nào không? Câu này đúng với những $x$ nào?
:::
