---
title: Chứng minh bằng phản chứng
source: content/F1-proofs/03-proofs/04-proof-by-contradiction.md
source_hash: "b7bfdeb2"
translator: agent
reviewed_by: ""
---

Một thám tử có hai nghi phạm. Cô giả sử rằng người thứ nhất là thủ phạm, rồi phát hiện ra rằng lúc đó anh ta đang ở một thị trấn khác. Giả sử ấy dẫn tới một điều không thể xảy ra, nên cô bỏ nó đi. Toán học dùng cùng nước đi đó, với một quy tắc chặt chẽ: điều không thể xảy ra phải là một mệnh đề sai, như $0 = 1$, hoặc một mệnh đề cùng với phủ định của nó.

Một **chứng minh bằng phản chứng** của một mệnh đề $P$ giả sử $\neg P$ và suy ra từ đó một mệnh đề sai. Khi đó $\neg P$ không thể đúng, nên $P$ đúng. Theo ngôn ngữ của Chương 1: nếu $\neg P \Rightarrow F$ đúng và $F$ sai, thì $\neg P$ sai, theo modus tollens.

Để chứng minh “nếu $P$ thì $Q$” bằng phản chứng, bạn giả sử $P$ và $\neg Q$ cùng lúc, như ở @fig:pf-proof-shapes (c). Phủ định của một phép kéo theo là “$P$ và không $Q$”, nên đây vẫn là cùng một quy tắc.

::: example ex:pf-no-largest (Không có số nguyên lớn nhất)
Khẳng định: không có số nguyên lớn nhất.

Chứng minh. Giả sử có một số nguyên lớn nhất $N$. Khi đó $N \ge n$ với mỗi số nguyên $n$. Mà $N + 1$ là một số nguyên, nên $N \ge N + 1$, và do đó $0 \ge 1$. Điều này sai. Vậy không có số nguyên lớn nhất.
:::

## Số hữu tỉ và số vô tỉ

Bạn đã biết phân số từ trường phổ thông. Sau đây là định nghĩa mà ta dùng trong các chứng minh.

::: definition def:pf-rational (Số hữu tỉ và số vô tỉ)
Một số thực $x$ là một **số hữu tỉ** nếu có các số nguyên $p$ và $q$ với $q \ne 0$ sao cho $x = \frac{p}{q}$. Một số thực không hữu tỉ là một **số vô tỉ**. Ta viết $\mathbb{Q}$ cho tập các số hữu tỉ.
:::

::: lean def:pf-rational
:::

Vậy $\frac34$, $-5 = \frac{-5}{1}$ và $0.125 = \frac18$ là các số hữu tỉ. Một số hữu tỉ có nhiều dạng viết: $\frac34 = \frac68 = \frac{-9}{-12}$. Nếu $p$ và $q$ đều chẵn, ta có thể giản ước một thừa số 2 ở cả hai số. Mẫu số mới bằng một nửa mẫu số cũ, nên sau một số bước việc giản ước dừng lại. Khi đó $p$ và $q$ không cùng chẵn. Vậy mỗi số hữu tỉ viết được dưới dạng $\frac{p}{q}$ với các số nguyên $p$ và $q$ không cùng chẵn.

Có số thực nào không hữu tỉ không? Hãy vẽ một hình vuông có cạnh bằng 1, như ở @fig:pf-square-diagonal. Theo định lý Pythagore, đường chéo $d$ của nó thỏa $d^2 = 1^2 + 1^2 = 2$. Vậy $d = \sqrt2$. Hình thứ hai cho thấy cùng sự thật đó mà không cần Pythagore: hình vuông dựng trên đường chéo gồm bốn nửa của hình vuông đơn vị.

::: figure fig:pf-square-diagonal {fig=f1-square-diagonal width=0.8}
(a) Hình vuông đơn vị và đường chéo $d$ của nó. (b) Hình vuông dựng trên đường chéo gồm bốn tam giác, mỗi tam giác là một nửa hình vuông đơn vị, nên diện tích của nó là $d^2 = 2$.
:::

::: theorem thm:no-rational-square-two (Không có căn bậc hai hữu tỉ của 2)
Không có số hữu tỉ $x$ nào sao cho $x^2 = 2$. Vậy $\sqrt2$ là số vô tỉ.
:::

::: proof
Giả sử, để đi tới mâu thuẫn, rằng $x$ hữu tỉ và $x^2 = 2$. Viết $x = \frac{p}{q}$ với các số nguyên $p$ và $q$, $q \ne 0$, không cùng chẵn. Khi đó $\frac{p^2}{q^2} = 2$, nên
$$ p^2 = 2q^2 . $$
Vậy $p^2$ là số chẵn. Theo @prop:square-even-iff, $p$ là số chẵn, chẳng hạn $p = 2k$ với một số nguyên $k$. Khi đó $4k^2 = 2q^2$, nên $q^2 = 2k^2$. Vậy $q^2$ là số chẵn, và lại theo @prop:square-even-iff, $q$ là số chẵn. Bây giờ $p$ và $q$ đều chẵn. Điều này mâu thuẫn với cách chọn $p$ và $q$. Vậy không có số hữu tỉ $x$ nào thỏa $x^2 = 2$.
:::

::: lean thm:no-rational-square-two
:::

Hãy nhìn vào dạng của chứng minh. Nó cần một sự thật về mọi phân số: không phân số nào bằng $\sqrt2$. Một chứng minh trực tiếp sẽ phải kiểm tra từng phân số, và điều đó không thể làm được. Chứng minh bằng phản chứng lấy một phân số, một phân số tổng quát, và chỉ ra rằng nó không thể tồn tại.

## Một chứng minh thứ hai, bằng phép lùi vô hạn

Người Hy Lạp có một chứng minh bằng hình vẽ. Giả sử $\sqrt2 = \frac{c}{a}$ với các số nguyên dương $a$ và $c$. Khi đó có một tam giác vuông cân với các cạnh góc vuông bằng $a$ và cạnh huyền bằng $c$, đều là các số tự nhiên. Trong tất cả các tam giác như vậy, hãy lấy một tam giác có cạnh góc vuông $a$ nhỏ nhất.

Bây giờ hãy gấp tam giác như ở @fig:pf-descent. Đánh dấu điểm $D$ trên cạnh huyền sao cho $BD = a$, và vẽ đường thẳng qua $D$ vuông góc với cạnh huyền. Đường thẳng này cắt ra một tam giác vuông cân nhỏ hơn $ADE$, với các cạnh góc vuông bằng $c - a$ và cạnh huyền bằng $2a - c$.

::: figure fig:pf-descent {fig=f1-sqrt2-descent width=0.6}
Phép lùi vô hạn. Nếu tam giác lớn có các cạnh nguyên $a$ và $c$, thì tam giác tô đậm có các cạnh nguyên $c - a$ và $2a - c$, và nó nhỏ hơn. Quá trình này không thể kéo dài mãi.
:::

Ta kiểm tra khẳng định này bằng đại số, từ $c^2 = 2a^2$. Tam giác mới là tam giác vuông cân nếu $(2a - c)^2 = 2(c - a)^2$. Vế trái bằng $4a^2 - 4ac + c^2 = 6a^2 - 4ac$. Vế phải bằng $2c^2 - 4ac + 2a^2 = 6a^2 - 4ac$. Hai vế bằng nhau. Vì $1 < \sqrt2 < 2$, ta có $a < c < 2a$, nên cạnh góc vuông mới $c - a$ là một số nguyên dương nhỏ hơn $a$. Điều này mâu thuẫn với cách chọn $a$ là cạnh góc vuông nhỏ nhất.

Vậy không có tam giác như thế, và $\sqrt2$ không bằng $\frac{c}{a}$. Một chứng minh loại này là một chứng minh bằng phép lùi vô hạn: từ một ví dụ, nó tạo ra một ví dụ nhỏ hơn, mà các số nguyên dương thì không thể nhỏ đi mãi.

::: pitfall pit:pf-hidden-direct (Một chứng minh trực tiếp trá hình)
Có những chứng minh nói “giả sử không $Q$”, rồi chứng minh $Q$ một cách trực tiếp mà không dùng đến giả sử đó, rồi nói “mâu thuẫn”. Giả sử ấy không làm gì cả. Hãy xóa nó đi, và bạn có một chứng minh trực tiếp ngắn hơn. Hãy dùng phản chứng khi giả sử $\neg Q$ cho bạn một điều gì đó để làm việc.
:::

::: check chk:pf-contradiction
1. Chứng minh bằng phản chứng rằng không có số hữu tỉ dương nhỏ nhất.
2. Trong chứng minh của @thm:no-rational-square-two, chứng minh dùng việc $p$ và $q$ không cùng chẵn ở đâu?
3. Nếu bạn thử chứng minh theo cùng cách đó rằng $\sqrt4$ là số vô tỉ, thì bước nào của chứng minh thất bại?
:::
