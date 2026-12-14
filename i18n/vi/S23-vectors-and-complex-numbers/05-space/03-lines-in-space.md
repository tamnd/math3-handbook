---
title: Đường thẳng trong không gian
source: content/S23-vectors-and-complex-numbers/05-space/03-lines-in-space.md
source_hash: "9961f38b"
translator: agent
reviewed_by: ""
---

Một chiếc máy bay cất cánh và bay lên theo một đường thẳng. Một kiểm soát viên dưới mặt đất biết vị trí hiện tại và vận tốc của nó, và muốn biết năm phút nữa nó sẽ ở đâu. Đây là bài toán con tàu của Chương 4, thêm độ cao. Phương trình vectơ của đường thẳng cũng giải được bài toán này trong không gian. Nhưng trong không gian, hai đường thẳng có nhiều vị trí tương đối hơn, và một đường bay có thể đi qua phía trên một con đường mà không cắt nó.

## Phương trình vectơ trong không gian

Phương trình vectơ của Chương 4 không nhắc gì đến mặt phẳng. Vì vậy, nó dùng được trong không gian mà không cần thay đổi: đường thẳng đi qua $A$ theo vectơ $\mathbf{d}$ khác vectơ không là tập hợp các điểm có
$$ \mathbf{r} = \mathbf{a} + t\mathbf{d}, \qquad t \text{ là một số thực}, $$
bây giờ với các vectơ có ba thành phần. Viết theo thành phần, nó cho ba phương trình tham số:
$$ x = a_1 + t d_1, \qquad y = a_2 + t d_2, \qquad z = a_3 + t d_3. $$ {#eq:space-line}
Các kết quả của Mục 1 trong Chương 4 vẫn đúng với cùng các chứng minh. Đường thẳng đi qua $A$ và $B$ là $\mathbf{r} = \mathbf{a} + t(\mathbf{b} - \mathbf{a})$, và hai phương trình mô tả cùng một đường thẳng đúng như trong @prop:line-same-line. Điểm gần nhất của một đường thẳng, @prop:line-foot, cũng đúng trong không gian; chứng minh của nó chỉ dùng tích vô hướng và định lý Pythagoras.

::: example ex:space-line-two-points
Đường thẳng đi qua $A = (3, 0, 1)$ và $B = (1, 4, 3)$ có vectơ chỉ phương $\mathbf{d} = \mathbf{b} - \mathbf{a} = (-2, 4, 2)$, nên
$$ \mathbf{r} = (3, 0, 1) + t(-2, 4, 2). $$
Giá trị $t = \tfrac{1}{2}$ cho trung điểm $M = (2, 2, 2)$. Điểm $(5, -4, 0)$ có nằm trên đường thẳng không? Từ $x = 5$ ta được $t = -1$, và khi đó $y = -4$ và $z = -1$. Số thứ ba khác $0$, nên điểm đó không nằm trên đường thẳng. Trong không gian, một phương trình xác định $t$, và cả hai phương trình còn lại đều phải thỏa mãn.
:::

@fig:space-line vẽ đường thẳng cùng với bóng của nó trên sàn. Bóng giúp mắt dễ nhìn: mỗi điểm của đường thẳng nằm ngay phía trên bóng của nó, ở độ cao $z$.

::: figure fig:space-line {fig=s23-space-line width=0.55}
Đường thẳng đi qua $A = (3, 0, 1)$ và $B = (1, 4, 3)$, với trung điểm $M = (2, 2, 2)$. Bóng của nó trên sàn và các đoạn thẳng đứng nét đứt cho thấy độ cao của mỗi điểm.
:::

Một đường thẳng trong không gian không có phương trình dạng $n_1 x + n_2 y + n_3 z = c$. Một phương trình như vậy mô tả một mặt phẳng, như @sec:planes cho thấy, và một đường thẳng cần hai phương trình như thế.

## Hai đường thẳng trong không gian

Trong một lớp học, cạnh nơi bức tường phía trước gặp trần nhà và một cạnh ở góc phía sau, đi từ sàn lên trần, không cắt nhau. Chúng cũng không song song: một cạnh nằm ngang, còn cạnh kia thẳng đứng. Trong mặt phẳng không có những đường thẳng như vậy.

::: definition def:skew-lines (Đường thẳng chéo nhau)
Hai đường thẳng trong không gian là hai **đường thẳng chéo nhau** khi chúng không song song và không có điểm chung.
:::

::: lean def:skew-lines
:::

::: theorem thm:space-two-lines (Hai đường thẳng trong không gian)
Cho $\ell$ là đường thẳng $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ và $m$ là đường thẳng $\mathbf{r} = \mathbf{b} + s\mathbf{e}$ trong không gian. Có đúng một trong các trường hợp sau.

(a) Hai đường thẳng cắt nhau tại đúng một điểm; khi đó $\mathbf{d}$ và $\mathbf{e}$ không cùng phương.

(b) Hai đường thẳng song song: $\mathbf{d}$ và $\mathbf{e}$ cùng phương, và hai đường thẳng trùng nhau hoặc không có điểm chung.

(c) Hai đường thẳng chéo nhau.
:::

::: proof
Nếu $\mathbf{d}$ và $\mathbf{e}$ cùng phương, chứng minh của phần (b) trong @thm:lines-meet-plane vẫn đúng nguyên văn, vì nó không dùng thành phần. Ta được trường hợp (b).

Bây giờ giả sử $\mathbf{d}$ và $\mathbf{e}$ không cùng phương. Giả sử hai đường thẳng có hai điểm chung khác nhau $P$ và $Q$. Khi đó $\overrightarrow{PQ}$ là một bội của $\mathbf{d}$, vì $P$ và $Q$ nằm trên $\ell$, và là một bội của $\mathbf{e}$, vì chúng nằm trên $m$. Hai bội khác vectơ không của $\mathbf{d}$ và $\mathbf{e}$ mà bằng nhau thì $\mathbf{d}$ và $\mathbf{e}$ cùng phương, mâu thuẫn. Vậy hai đường thẳng có nhiều nhất một điểm chung. Nếu chúng có một điểm chung, ta ở trường hợp (a); nếu không có điểm chung nào, hai đường thẳng chéo nhau, trường hợp (c). Theo định nghĩa, ba trường hợp loại trừ lẫn nhau.
:::

::: lean thm:space-two-lines
:::

Khung ở trên trình bày định lý đúng như trợ lý chứng minh Lean phát biểu nó.

@fig:space-skew minh họa ba trường hợp bằng các cạnh của một hình lập phương. Trong không gian, hai đường thẳng chéo nhau là trường hợp thông thường. Nếu bạn chọn ngẫu nhiên hai đường thẳng, gần như chắc chắn chúng chéo nhau.

::: figure fig:space-skew {fig=s23-space-skew width=0.95}
Đường thẳng $\ell$ dọc theo một cạnh của hình lập phương, và đường thẳng thứ hai $m$ dọc theo một cạnh khác. (a) $m$ cắt $\ell$ tại một đỉnh. (b) $m$ song song với $\ell$. (c) $m$ không song song với $\ell$ và không cắt nó: hai đường thẳng chéo nhau.
:::

Để biết trường hợp nào xảy ra, trước hết hãy so sánh hai vectơ chỉ phương. Nếu chúng không cùng phương, hãy giải $\mathbf{a} + t\mathbf{d} = \mathbf{b} + s\mathbf{e}$. Đây là ba phương trình với hai ẩn $t$ và $s$. Giải hai phương trình, rồi kiểm tra phương trình thứ ba.

::: example ex:space-meet-or-skew
Cho $\ell$ là $\mathbf{r} = (1, 2, 0) + t(1, -1, 2)$ và $m$ là $\mathbf{r} = (2, 0, 1) + s(0, 1, 1)$. Hai vectơ chỉ phương không cùng phương. Các phương trình là
$$ 1 + t = 2, \qquad 2 - t = s, \qquad 2t = 1 + s. $$
Hai phương trình đầu cho $t = 1$ và $s = 1$. Phương trình thứ ba thỏa mãn: $2 = 2$. Vậy hai đường thẳng cắt nhau tại $(2, 1, 2)$.

Bây giờ dời $m$ xuống dưới một đơn vị, thành $\mathbf{r} = (2, 0, 0) + s(0, 1, 1)$. Hai phương trình đầu lại cho $t = 1$ và $s = 1$, nhưng phương trình thứ ba thành $2 = 1$. Vậy hai đường thẳng không có điểm chung, và chúng chéo nhau.
:::

::: pitfall pit:space-not-parallel (Hai đường thẳng không cắt nhau thì không nhất thiết song song)
Trong mặt phẳng, hai đường thẳng không có điểm chung thì song song. Trong không gian, điều đó sai, như @fig:space-skew (c) cho thấy. Để chứng minh hai đường thẳng trong không gian song song, hãy chứng minh hai vectơ chỉ phương của chúng cùng phương. Để chứng minh chúng cắt nhau, hãy tìm điểm chung và kiểm tra nó trong cả ba phương trình.
:::

::: check chk:lines-in-space
1. Viết một phương trình vectơ của đường thẳng đi qua $(1, 0, 2)$ và $(3, 1, -1)$. Điểm $(7, 3, -7)$ có nằm trên nó không?
2. Hai đường thẳng $\mathbf{r} = t(1, 2, 3)$ và $\mathbf{r} = (1, 0, 0) + s(-2, -4, -6)$ trùng nhau, song song, cắt nhau hay chéo nhau?
3. Kể tên hai cạnh của hình lập phương đơn vị, theo hai đầu mút của chúng, nằm trên hai đường thẳng chéo nhau.
:::
