---
title: Tồn tại duy nhất
source: content/F1-proofs/02-quantifiers/05-unique-existence.md
source_hash: "fb94a362"
translator: agent
reviewed_by: ""
---

Phương trình $2x + 1 = 7$ có một nghiệm trong $\mathbb{R}$, đó là $x = 3$. Nó còn có nhiều hơn thế: nó có đúng một nghiệm. Phương trình $x^2 = 4$ cũng có một nghiệm trong $\mathbb{R}$, nhưng nó có hai nghiệm. Toán học thường cần nói “đúng một”, chẳng hạn khi nói về nghiệm “duy nhất” của một phương trình hay về phần tử lớn nhất “duy nhất”. Hai lượng từ của @sec:for-all-there-exists nói được điều đó.

::: definition def:unique-existence (Tồn tại duy nhất)
Cho $P(x)$ là một vị từ trên một miền $D$. Mệnh đề $\exists! \, x \, P(x)$, đọc là “tồn tại đúng một $x$ sao cho $P(x)$”, có nghĩa là
$$ \exists x \, \bigl( P(x) \wedge \forall y \, (P(y) \Rightarrow y = x) \bigr) . $$
Nó đúng khi tập chân lý của $P$ có đúng một đối tượng. Ta gọi mệnh đề này là sự **tồn tại duy nhất** của một $x$ sao cho $P(x)$.
:::

::: lean def:unique-existence
:::

Định nghĩa có hai phần. Nhân chứng $x$ có tính chất $P$, và mỗi $y$ có tính chất $P$ đều bằng $x$. Vậy có một đối tượng có tính chất đó, và không có đối tượng thứ hai. @fig:quant-unique-point cho thấy ba trường hợp có thể xảy ra với một tập chân lý: không có đối tượng nào, có đúng một đối tượng, và có nhiều hơn một.

::: figure fig:quant-unique-point {fig=f1-unique-point width=1}
Ba vị từ trên trục số, với tập chân lý của chúng được đánh dấu. (a) $x^2 = -1$: không có điểm nào, nên $\exists$ và $\exists!$ đều sai. (b) $2x + 1 = 7$: đúng một điểm, nên $\exists!$ đúng. (c) $x^2 = 4$: hai điểm, nên $\exists$ đúng còn $\exists!$ sai.
:::

## Sự tồn tại và tính duy nhất

Một chứng minh của $\exists! \, x \, P(x)$ có hai bước, và tốt nhất là viết chúng tách riêng.

1. Sự tồn tại: tìm một $a$ sao cho $P(a)$.
2. Tính duy nhất: giả sử $P(b)$ và $P(c)$ đều đúng, và chứng minh $b = c$.

Bước thứ hai dùng một dạng thứ hai của định nghĩa: $\exists! \, x \, P(x)$ có cùng giá trị chân lý với
$$ \exists x \, P(x) \; \wedge \; \forall b \, \forall c \, \bigl( P(b) \wedge P(c) \Rightarrow b = c \bigr) . $$
Phần đầu nói rằng có ít nhất một đối tượng có tính chất đó. Phần sau nói rằng hai đối tượng có tính chất đó luôn là cùng một đối tượng, nên có nhiều nhất một. Bạn chứng minh hai dạng này khớp nhau ở @exr:quant-unique-forms.

::: example ex:quant-unique-linear (Đúng một nghiệm)
Ta chứng minh $\exists! \, x \in \mathbb{R}, \; 2x + 1 = 7$.

1. Sự tồn tại: $x = 3$ cho $2 \cdot 3 + 1 = 7$.
2. Tính duy nhất: giả sử $2b + 1 = 7$ và $2c + 1 = 7$. Khi đó $2b + 1 = 2c + 1$, nên $2b = 2c$, và do đó $b = c$.

Vậy phương trình có đúng một nghiệm thực.
:::

::: example ex:quant-unique-domain (Lại một lần nữa miền quyết định)
Mệnh đề $\exists! \, x \in \mathbb{R}, \; x^2 = 4$ sai, vì 2 và $-2$ là hai nghiệm khác nhau. Mệnh đề $\exists! \, x \in \mathbb{N}, \; x^2 = 4$ đúng. Sự tồn tại: $2^2 = 4$. Tính duy nhất: nếu $b^2 = 4$ và $c^2 = 4$ với $b, c \ge 0$, thì $(b - c)(b + c) = b^2 - c^2 = 0$. Vậy $b = c$, hoặc $b + c = 0$, và trong trường hợp thứ hai $b = c = 0$, vì không số nào âm.
:::

## Không phải đúng một

Phủ định của $\exists! \, x \, P(x)$ suy ra từ dạng thứ hai và các quy tắc của chương này. Nó nói: không có $x$ nào sao cho $P(x)$, hoặc có hai đối tượng khác nhau $b \ne c$ sao cho $P(b)$ và $P(c)$. Đó là các hình (a) và (c) của @fig:quant-unique-point. Vậy để chỉ ra rằng một phương trình không có đúng một nghiệm, bạn chỉ ra rằng nó vô nghiệm, hoặc bạn tìm được hai nghiệm.

Tính duy nhất mà không có sự tồn tại cũng là một loại mệnh đề thường gặp. “Có nhiều nhất một $x$ sao cho $P(x)$” là phần sau của dạng thứ hai, không có phần đầu: $\forall b \, \forall c, \; P(b) \wedge P(c) \Rightarrow b = c$. Nó đúng khi tập chân lý rỗng, như ở hình (a).

::: pitfall pit:quant-uniqueness-one-solution (Tính duy nhất không phải là một ví dụ thứ hai)
Để chứng minh tính duy nhất, kiểm tra rằng một lần đoán thứ hai không thỏa mãn là chưa đủ. Việc $x = 4$ không là nghiệm của $2x + 1 = 7$ không nói gì về $x = 3.5$ hay $x = \pi$. Bạn phải lấy hai nghiệm tùy ý $b$ và $c$, không giả sử giá trị nào cho chúng, và chứng minh $b = c$.
:::

::: check chk:quant-unique
1. Hãy chứng minh $\exists! \, x \in \mathbb{R}, \; 5x - 2 = 13$.
2. $\exists! \, x \in \mathbb{Z}, \; x^2 < 1$ có đúng không? Còn $\exists! \, x \in \mathbb{Z}, \; x^2 < 2$ thì sao?
3. Hãy viết bằng lời: $\exists! \, n \in \mathbb{N}, \; P(n)$ sai có nghĩa là gì.
:::
