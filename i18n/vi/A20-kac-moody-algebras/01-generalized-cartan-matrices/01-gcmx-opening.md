---
title: "Bốn ma trận cỡ hai"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/01-gcmx-opening.md
source_hash: "4a2eaf2f"
translator: agent
reviewed_by: ""
---

Đây là bốn ma trận cỡ hai. Mỗi ma trận có $2$ trên đường chéo và các số nguyên âm ngoài đường chéo.

$$ P_1 = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}, \quad P_2 = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}, \quad P_3 = \begin{pmatrix} 2 & -4 \\ -1 & 2 \end{pmatrix}, \quad P_4 = \begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix} . $$ {#eq:gcmx-four}

Ma trận thứ nhất là ma trận Cartan kiểu $A_2$ của A9, ma trận của đại số Lie $\mathfrak{sl}_3$. Các định thức là $3$, $0$, $0$ và $-5$. Vậy các ma trận trông giống nhau, nhưng chúng không giống nhau.

Để thấy sự khác nhau, hãy xét các vectơ $v = (x, y)$ với $Pv \ge 0$, nghĩa là cả hai tọa độ của $Pv$ ít nhất bằng $0$. Mỗi bất đẳng thức cho một nửa mặt phẳng có bờ đi qua gốc, nên các vectơ này tạo thành một nón. @fig:gcmx-opening vẽ bốn nón ấy.

Với $P_1$, các điều kiện là $2x - y \ge 0$ và $-x + 2y \ge 0$, tức là $x/2 \le y \le 2x$. Vậy nón là một hình nêm trong góc phần tư dương, và mỗi vectơ $v \ne 0$ trong nó có $x > 0$ và $y > 0$. Vectơ $v = (1, 1)$ cho $P_1 v = (1, 1)$, với cả hai tọa độ dương.

Với $P_2$, các điều kiện $2x - 2y \ge 0$ và $-2x + 2y \ge 0$ buộc $y = x$, và khi đó $P_2 v = 0$. Nón là đường thẳng của vectơ $\delta = (1, 1)$. Vậy mỗi $v$ với $P_2 v \ge 0$ có $P_2 v = 0$.

Với $P_3$, các điều kiện $2x - 4y \ge 0$ và $-x + 2y \ge 0$ buộc $x = 2y$. Nón là đường thẳng của $\delta = (2, 1)$, và một lần nữa $P_3 v \ge 0$ buộc $P_3 v = 0$. Lưu ý rằng $\delta$ không phải là $(1, 1)$, dù định thức lại bằng $0$.

Với $P_4$, các điều kiện là $2x \ge 3y$ và $2y \ge 3x$. Giả sử $x \ge 0$. Khi đó $2y \ge 3x \ge 0$, nên $y \ge 0$, và $2x \ge 3y \ge \frac{9}{2} x$ cho $x \le 0$. Vậy $x = 0$, và khi đó $y = 0$. Tương tự, $y \ge 0$ buộc $v = 0$. Vậy mỗi vectơ $v \ne 0$ của nón có $x < 0$ và $y < 0$. Vectơ $v = (1, 1)$ cho $P_4 v = (-1, -1)$, với cả hai tọa độ âm.

Vậy chúng ta có ba bức tranh khác nhau. Trong bức thứ nhất, nón nằm trong góc phần tư dương. Trong bức thứ hai và thứ ba, nón là đường thẳng của một vectơ dương thuộc hạt nhân. Trong bức thứ tư, nón không gặp góc phần tư dương. @thm:gcmx-trichotomy chứng minh rằng mọi ma trận loại này cho đúng một trong ba bức tranh ấy, ở mọi cỡ. Chúng ta gọi chúng là kiểu *hữu hạn*, kiểu *afin* và kiểu *bất định*.

Vì sao chúng ta quan tâm? Chương 2 dựng một đại số Lie $\mathfrak{g}(P)$ từ mỗi ma trận như vậy, với các phần tử sinh $e_i$, $f_i$ và một không gian $\mathfrak{h}$, và với các hệ thức chỉ dùng các phần tử của ma trận. Với $P_1$ nó cho $\mathfrak{sl}_3$, có số chiều $8$. Với $P_2$ và $P_3$ đại số có số chiều vô hạn. Chương về đại số vòng ở phía sau thể hiện nó bằng các vòng trong $\mathfrak{sl}_2$ với $P_2$, và bằng các vòng xoắn trong $\mathfrak{sl}_3$ với $P_3$. Với $P_4$ đại số cũng có số chiều vô hạn, và nó thuộc một loại mới. Đây là câu hỏi của cuốn sách: đại số Lie nào ứng với mỗi ma trận, và các biểu diễn của nó là gì?

Chương này bàn về chính các ma trận. @sec:gcmx-matrices cho định nghĩa và các sơ đồ. @sec:gcmx-symmetrizable hỏi khi nào ma trận đến từ một ma trận đối xứng. @sec:gcmx-trichotomy chứng minh ba kiểu, và @sec:gcmx-forms nối chúng với một dạng toàn phương. @sec:gcmx-classification liệt kê mọi ma trận kiểu hữu hạn và kiểu afin, và @sec:gcmx-marks tính các nhãn của chúng. @sec:gcmx-hyperbolic nghiên cứu các ma trận bất định gần với các ma trận afin nhất.

::: check chk:gcmx-opening

1. Tính $P_3 v$ với $v = (2, 1)$ và với $v = (1, 1)$.
2. Tính $P_4 v$ với $v = (-1, -1)$. $v$ có thuộc nón của $P_4$ không?
3. Tìm nón của ma trận $\begin{pmatrix} 2 & -1 \\ -2 & 2 \end{pmatrix}$. Nó có nằm trong góc phần tư dương không?
:::
