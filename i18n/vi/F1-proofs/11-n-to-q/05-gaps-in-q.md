---
title: Các lỗ hổng trong ℚ
source: content/F1-proofs/11-n-to-q/05-gaps-in-q.md
source_hash: "a5e025d8"
translator: agent
reviewed_by: ""
---

Các số hữu tỉ tạo thành một trường sắp thứ tự, và chúng nằm trù mật: giữa hai số hữu tỉ bất kỳ luôn có một số thứ ba. Dù vậy, chúng vẫn có những lỗ hổng. @thm:no-rational-square-two nói rằng không có số hữu tỉ nào có bình phương bằng 2. Chương 6 đã dùng điều này để nói, không kèm chứng minh đầy đủ, rằng một tập các số hữu tỉ có thể bị chặn trên mà không có cận trên nhỏ nhất trong $\mathbb{Q}$. Mục này đưa ra chứng minh. Đặt
$$ A = \{ q \in \mathbb{Q} : q^2 < 2 \} . $$

::: proposition prop:rationals-gap (Các số hữu tỉ có bình phương nhỏ hơn 2)
1. Tập $A$ khác rỗng, và nó bị chặn trên trong $\mathbb{Q}$.
2. Tập $A$ không có phần tử lớn nhất.
3. Tập các cận trên của $A$ trong $\mathbb{Q}$ không có phần tử nhỏ nhất.

Vậy $A$ không có cận trên nhỏ nhất trong $\mathbb{Q}$.
:::

::: lean prop:rationals-gap
:::

Chứng minh dùng một ánh xạ. Với một số hữu tỉ $b > 0$, đặt
$$ N(b) = \frac{b^2 + 2}{2b} = \frac12 \left( b + \frac{2}{b} \right) , $$
là trung bình cộng của $b$ và $\frac{2}{b}$. Nếu $b$ quá lớn, theo nghĩa $b^2 > 2$, thì $\frac{2}{b}$ quá nhỏ, và trung bình cộng nằm giữa hai số đó. Hai dòng đại số cho
$$ N(b)^2 - 2 = \left( \frac{b^2 - 2}{2b} \right)^2, \qquad b - N(b) = \frac{b^2 - 2}{2b} . $$ {#eq:nq-newton}
Đẳng thức thứ nhất nói rằng $N(b)^2 > 2$ với mỗi số hữu tỉ $b > 0$, vì $b^2 \neq 2$. Đẳng thức thứ hai nói rằng $N(b) < b$ khi $b^2 > 2$.

::: proof
1. $0 \in A$. Số 2 là một cận trên của $A$: nếu $q \geq 2$ thì $q^2 \geq 4$, nên $q \notin A$.

2. Cho $q \in A$. Nếu $q \leq 0$ thì $1 \in A$ và $q < 1$. Cho $q > 0$, và đặt $p = \frac{2}{N(q)} = \frac{4q}{q^2 + 2}$. Theo @eq:nq-newton, $N(q)^2 > 2$, nên $p^2 = \frac{4}{N(q)^2} < 2$, và $p \in A$. Và
$$ p - q = \frac{4q - q^3 - 2q}{q^2 + 2} = \frac{q(2 - q^2)}{q^2 + 2} > 0 , $$
vì $q > 0$ và $q^2 < 2$. Vậy $p$ là một phần tử của $A$ lớn hơn $q$.

3. Cho $b$ là một cận trên hữu tỉ của $A$. Vì $1 \in A$ nên $b \geq 1 > 0$. Theo @thm:no-rational-square-two, $b^2 \neq 2$. Nếu $b^2 < 2$ thì $b \in A$, và phần 2 cho một phần tử của $A$ lớn hơn $b$, mâu thuẫn với cách chọn $b$. Vậy $b^2 > 2$. Đặt $c = N(b)$. Khi đó $c > 0$, $c^2 > 2$, và $c < b$ theo @eq:nq-newton. Số $c$ là một cận trên của $A$: nếu $q \in A$ và $q > c$ thì $q^2 > c^2 > 2$, vì $c > 0$, và điều này mâu thuẫn với $q \in A$. Vậy $c$ là một cận trên của $A$ nhỏ hơn $b$.

Một cận trên nhỏ nhất của $A$ sẽ là phần tử nhỏ nhất của tập các cận trên (@def:least-upper-bound). Theo phần 3, tập này không có phần tử nhỏ nhất.
:::

Chứng minh cho nhiều hơn khẳng định: nó cho hai cách tiến tới lỗ hổng. Bắt đầu từ $1 \in A$ và áp dụng ánh xạ $q \mapsto \frac{4q}{q^2 + 2}$ của phần 2, và bắt đầu từ cận trên 2 và áp dụng $N$:
$$ 1 < \frac43 < \frac{24}{17} < \frac{816}{577} \qquad \text{và} \qquad 2 > \frac32 > \frac{17}{12} > \frac{577}{408} . $$
Hai chuỗi khép lại từ hai phía. Bình phương các số của chuỗi bên trái nhỏ hơn 2, và bình phương các số của chuỗi bên phải lớn hơn 2. Sau ba bước, hai chuỗi cách nhau $\frac{577}{408} - \frac{816}{577} = \frac{1}{235416}$, và không có số hữu tỉ nào nằm được ở chỗ chúng sẽ gặp nhau. @fig:rationals-gap vẽ các điểm đầu tiên.

::: figure fig:rationals-gap {fig=f1-rationals-gap width=1.0}
Lỗ hổng tại $\sqrt2$. Các điểm có màu $1$, $\frac43$, $\frac{24}{17}$ là các phần tử của $A$, và mỗi điểm đến từ điểm trước nó qua ánh xạ của phần 2. Các điểm đen $2$, $\frac32$, $\frac{17}{12}$ là các cận trên, và mỗi điểm đến từ điểm trước nó qua $N$. Đường bên dưới phóng to đoạn từ 1.39 đến 1.43. Vòng tròn rỗng đánh dấu chỗ hai chuỗi sẽ gặp nhau: không có số hữu tỉ nào nằm ở đó.
:::

Ánh xạ $N$ đã có từ lâu. Đó là phương pháp Babylon để tính căn bậc hai, và trong giải tích, đó là phương pháp Newton cho phương trình $x^2 - 2 = 0$. Mỗi bước gần như nhân đôi số chữ số đúng: $\frac{577}{408} = 1.4142156\ldots$ trùng với $\sqrt2 = 1.4142135\ldots$ đến năm chữ số thập phân.

Lỗ hổng không chỉ có ở 2. Cùng chứng minh đó dùng được cho $\{q \in \mathbb{Q} : q^2 < 3\}$ (@exr:nq-gap-three), và thực ra cho $\{q \in \mathbb{Q} : q^2 < n\}$ với mỗi số tự nhiên $n$ không phải là số chính phương. Một tập như vậy, cùng với tập các cận trên của nó, cắt $\mathbb{Q}$ thành một phần dưới và một phần trên. Khi không có số hữu tỉ nào nằm ở chỗ cắt, ta có một lỗ hổng. Dedekind lấy các lát cắt này làm điểm xuất phát của số thực, như mục sau giải thích.

::: check chk:nq-gap
1. Tính $N(\frac32)$, và kiểm tra rằng bình phương của nó lớn hơn 2.
2. Tập $\{q \in \mathbb{Q} : q^2 < 4\}$ có cận trên nhỏ nhất là 2 trong $\mathbb{Q}$. Bước nào của chứng minh @prop:rationals-gap không còn đúng với tập này?
3. Chứng minh rằng tập $\{q \in \mathbb{Q} : q < 1\}$ có một cận trên nhỏ nhất trong $\mathbb{Q}$, dù nó không có phần tử lớn nhất.
:::
