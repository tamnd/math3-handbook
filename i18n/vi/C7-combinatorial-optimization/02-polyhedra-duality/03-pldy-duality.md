---
title: "Tính đối ngẫu ở dạng ta dùng"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/03-pldy-duality.md
source_hash: "162f57be"
translator: agent
reviewed_by: ""
---

C4 phát biểu định lý đối ngẫu cho một bài toán ở dạng chuẩn, với các phương trình và các ẩn không âm. Các bài toán của ta có bất đẳng thức, phương trình và ẩn tự do trong cùng một hệ. Mục này viết bài toán đối ngẫu cho tất cả các bài toán đó.

## Dạng chính

Đây là một bài toán có hai ẩn và ba ràng buộc: cực đại hóa $x_1 + 2x_2$ với ràng buộc $x_1 \le 3$, $x_2 \le 2$ và $x_1 + x_2 \le 4$. Các ẩn có thể mang dấu bất kỳ. Ta muốn một cận trên. Nhân các ràng buộc với các số $y_1, y_2, y_3 \ge 0$ rồi cộng lại:
$$ (y_1 + y_3)\, x_1 + (y_2 + y_3)\, x_2 \le 3y_1 + 2y_2 + 4y_3 . $$
Vế trái là hàm của ta nếu $y_1 + y_3 = 1$ và $y_2 + y_3 = 2$. Nó phải *bằng* hàm của ta, vì $x_1$ và $x_2$ có thể âm. Cách chọn tốt nhất là $y = (0, 1, 1)$, với cận 6, và điểm $(2, 2)$ có giá trị này.

Tổng quát, cho $A$ là một ma trận có $m$ hàng và $n$ cột. Ta viết $a_i$ cho hàng $i$ và $A_j$ cho cột $j$. Dạng chính của tính đối ngẫu là
$$ \max \{ cx : Ax \le b \} = \min \{ yb : y \ge 0, \ yA = c \} , $$ {#eq:pldy-main-form}
trong đó $x$ là một cột và $y$ là một hàng. Đẳng thức này đúng khi một trong hai vế hữu hạn. Đây chính là định lý của C4: bài toán ở vế phải có các phương trình $A^{\mathsf{T}} y^{\mathsf{T}} = c^{\mathsf{T}}$ và các ẩn không âm, nên nó ở dạng chuẩn, và bài toán đối ngẫu của nó (@def:lpsx-dual) là bài toán ở vế trái. Theo @prop:lpsx-four-cases, ta biết vế nào hữu hạn cũng được.

## Mọi dạng

::: proposition prop:pldy-duality (Tính đối ngẫu cho mọi dạng) {lean="none: C4 có định lý đối ngẫu cho dạng chuẩn"}
Cho bài toán *gốc* là cực đại hóa $cx$, trong đó mỗi hàng $i$ có một trong các dạng $a_i x \le b_i$, $a_i x = b_i$, $a_i x \ge b_i$, và mỗi ẩn $x_j$ là không âm, tự do hoặc không dương. Cho bài toán *đối ngẫu* là cực tiểu hóa $yb$ với các quy tắc sau:

1. ẩn $y_i$ không âm nếu hàng $i$ có dấu $\le$, tự do nếu hàng đó có dấu $=$, và không dương nếu hàng đó có dấu $\ge$;
2. bài toán đối ngẫu có ràng buộc $yA_j \ge c_j$ nếu $x_j \ge 0$, ràng buộc $yA_j = c_j$ nếu $x_j$ tự do, và $yA_j \le c_j$ nếu $x_j \le 0$.

Khi đó $cx \le yb$ với mọi $x$ và $y$ chấp nhận được. Nếu một trong hai bài toán có giá trị tối ưu hữu hạn, thì bài toán kia cũng vậy, cả hai giá trị tối ưu đều đạt được, và chúng bằng nhau. Nếu một trong hai bài toán không bị chặn, thì bài toán kia không có nghiệm chấp nhận được.
:::

::: proof
Viết mọi điều kiện của bài toán gốc thành các bất đẳng thức $A'x \le b'$ với dấu $\le$. Một hàng $a_i x \le b_i$ được giữ nguyên. Một hàng $a_i x \ge b_i$ trở thành $-a_i x \le -b_i$, và một phương trình cho cả hai hàng. Điều kiện $x_j \ge 0$ trở thành $-x_j \le 0$, còn $x_j \le 0$ được giữ nguyên thành một hàng.

Dạng chính cho bài toán đối ngẫu: cực tiểu hóa $y'b'$ với ràng buộc $y' \ge 0$ và $y'A' = c$. Đặt $y_i$ là hệ số nhân của hàng $i$ nếu hàng này có dấu $\le$. Đặt $y_i$ là số đối của hệ số nhân nếu hàng có dấu $\ge$, và là hiệu của hai hệ số nhân nếu hàng là một phương trình. Từ đó có các dấu của quy tắc 1, và mỗi $y_i$ có dấu như thế đều đến từ các hệ số nhân $y' \ge 0$. Các hàng cho dấu của $x$ có vế phải bằng 0. Vậy $y'b' = yb$. Gọi $v_j \ge 0$ là hệ số nhân của hàng cho dấu của $x_j$. Cột $j$ của $y'A' = c$ là
$$ yA_j - v_j = c_j \ \text{ nếu } x_j \ge 0, \qquad yA_j = c_j \ \text{ nếu } x_j \text{ tự do}, \qquad yA_j + v_j = c_j \ \text{ nếu } x_j \le 0 . $$
Có một số $v_j \ge 0$ với tính chất này khi và chỉ khi quy tắc 2 được thỏa mãn. Vậy hai bài toán đối ngẫu có cùng các giá trị chấp nhận được. Bây giờ các khẳng định suy ra từ @prop:lpsx-weak-duality, @thm:lpsx-duality và @prop:lpsx-four-cases cho dạng chính. Nếu một bài toán không bị chặn, thì một điểm chấp nhận được của bài toán kia sẽ cho một cận, điều này vô lý.
:::

Cả hai bài toán có thể cùng không có nghiệm chấp nhận được. Chẳng hạn, hãy cực đại hóa $x$ với ràng buộc $0 \cdot x \le -1$. Ràng buộc đối ngẫu $0 \cdot y = 1$ cũng không thể thỏa mãn.

@fig:pldy-table đặt các quy tắc cạnh nhau. Với một bài toán cực tiểu hóa, hãy đọc các bảng từ phải sang trái. Để kiểm tra một dấu, hãy nhớ các hệ số nhân dùng để làm gì: chúng phải cho một cận *trên* hợp lệ của một giá trị lớn nhất. Một hàng có dấu $\ge$ phải được đảo chiều thì mới dùng được, nên hệ số nhân của nó không dương.

::: figure fig:pldy-table {fig=c7-pldy-table width=0.95}
Các quy tắc cho một bài toán gốc cực đại hóa. Hãy đọc một hàng của bảng bên trái từ trái sang phải: một ràng buộc của bài toán gốc quyết định dấu của một ẩn đối ngẫu. Bảng bên phải làm như vậy với các ẩn của bài toán gốc. Hàng giữa của mỗi bảng là trường hợp “phương trình, tự do”.
:::

::: example ex:pldy-mixed (Một bài toán có đủ các loại hàng)
Cực đại hóa $3x_1 + x_2 + x_3$ với ràng buộc
$$ x_1 + x_2 + x_3 \le 4, \qquad x_1 - x_3 = 1, \qquad x_2 \ge 1, \qquad x_1 \ge 0, \ x_2 \ge 0, \ x_3 \text{ tự do} . $$
Bài toán đối ngẫu có $y_1 \ge 0$, $y_2$ tự do và $y_3 \le 0$. Nó là cực tiểu hóa $4y_1 + y_2 + y_3$ với ràng buộc
$$ y_1 + y_2 \ge 3, \qquad y_1 + y_3 \ge 1, \qquad y_1 - y_2 = 1 . $$
Điểm $x = (2, 1, 1)$ chấp nhận được, với giá trị 8. Điểm $y = (2, 1, -1)$ chấp nhận được cho bài toán đối ngẫu, với giá trị $8 + 1 - 1 = 8$. Vậy cả hai đều tối ưu, và không cần chứng minh gì thêm.
:::

::: example ex:pldy-triangle-dual (Bài toán đối ngẫu của tam giác)
Bài toán nới lỏng của Mục 2.1 có các hàng với dấu $\le$ và các ẩn $x \ge 0$. Vậy bài toán đối ngẫu của nó có $y \ge 0$ và các ràng buộc với dấu $\ge$, mỗi đỉnh một ràng buộc: các hệ số nhân của hai cạnh tại một đỉnh có tổng ít nhất bằng 1. Nghiệm $(1/2, 1/2, 1/2)$ chứng minh cận $3/2$. Sau khi sửa, có một hàng mới $x_1 + x_2 + x_3 \le 1$, nên bài toán đối ngẫu có một ẩn mới $z$, có mặt trong cả ba ràng buộc. Bây giờ $z = 1$ và $y = 0$ chấp nhận được, với giá trị 1. *Một ràng buộc mới của bài toán gốc là một ẩn mới của bài toán đối ngẫu.* Một nghiệm đối ngẫu nguyên có thể xuất hiện theo cách này.
:::

## Bổ đề Farkas ở ba dạng

Khi nào một hệ không có nghiệm? Một tổng của các hàng của nó có thể cho một mâu thuẫn như $0 \le -1$. Bổ đề Farkas nói rằng đó là lý do duy nhất. Mỗi dạng của hệ có một dạng riêng của bổ đề.

::: theorem thm:pldy-farkas (Bổ đề Farkas, ba dạng) {lean="none: Mathlib có dạng cho nón, ProperCone.hyperplane_separation"}
Cho $A$ là một ma trận thực và $b$ là một cột thực.

1. $Ax = b$ có một nghiệm $x \ge 0$ khi và chỉ khi $yb \ge 0$ với mỗi $y$ mà $yA \ge 0$.
2. $Ax \le b$ có một nghiệm $x$ khi và chỉ khi $yb \ge 0$ với mỗi $y \ge 0$ mà $yA = 0$.
3. $Ax \le b$ có một nghiệm $x \ge 0$ khi và chỉ khi $yb \ge 0$ với mỗi $y \ge 0$ mà $yA \ge 0$.

Nếu $A$ và $b$ hữu tỉ và hệ có nghiệm, thì nó có một nghiệm hữu tỉ. Nếu hệ không có nghiệm, thì có một vectơ nguyên $y$ thỏa mãn các điều kiện của dạng tương ứng và có $yb < 0$.
:::

::: proof
Phần 1 là @thm:cvxs-farkas, và phần 2 là @cor:cvxs-farkas-inequalities. Với phần 3, hãy viết hệ thành $Ax \le b$, $-x \le 0$ và dùng phần 2. Các hệ số nhân là $y \ge 0$ cho các hàng đầu và $z \ge 0$ cho các hàng còn lại. Điều kiện là $yA - z = 0$, và con số là $yb + z \cdot 0 = yb$. Có một vectơ $z \ge 0$ với $z = yA$ khi và chỉ khi $yA \ge 0$. Đây là phần 3.

Bây giờ cho $A$ và $b$ hữu tỉ. Cho một hệ $Ax = b$, $x \ge 0$ có nghiệm. Xóa các phương trình là tổ hợp của các phương trình khác. Việc này không làm thay đổi các nghiệm, và các hàng còn lại độc lập. Vậy có một nghiệm cơ sở chấp nhận được theo @thm:lpsx-fundamental. Các tọa độ khác 0 của nó là nghiệm duy nhất của các phương trình hữu tỉ, nên chúng hữu tỉ. Hai dạng kia là dạng thứ nhất viết bằng các chữ khác: viết $x = u - v$ với $u, v \ge 0$ ở chỗ $x$ tự do, và thêm các biến bù. Vậy cả ba phần đều có nghiệm hữu tỉ khi chúng có nghiệm thực. Bây giờ cho hệ không có nghiệm, và cho $y$ là một vectơ như trong phần tương ứng, với $yb < 0$. Nhân $y$ với một số dương để có $yb \le -1$. Các điều kiện đối với $y$ và $yb \le -1$ là các bất đẳng thức tuyến tính với hệ số hữu tỉ, và chúng có một nghiệm. Vậy chúng có một nghiệm hữu tỉ. Hãy nhân nghiệm đó với một mẫu số chung.
:::

Vậy với dữ liệu hữu tỉ, ta có thể viết ra bằng các số nguyên một chứng minh rằng hệ không có nghiệm. Theo @prop:gopt-lp-certificate, có một chứng minh có kích thước đa thức theo kích thước của dữ liệu.

::: example ex:pldy-farkas (Một hệ không có nghiệm)
Lấy $x_1 + x_2 \le 1$, $-x_1 \le -1$, $-x_2 \le -1$. Cộng ba hàng: $0 \le -1$. Vậy $y = (1, 1, 1)$ chứng minh rằng hệ không có nghiệm, theo nghĩa của phần 2.
:::

## Điều kiện bù

::: proposition prop:pldy-slackness (Điều kiện bù, mọi dạng) {lean="none: C4 có mệnh đề này cho dạng chuẩn"}
Cho $x$ và $y$ là các điểm chấp nhận được của bài toán gốc và bài toán đối ngẫu trong @prop:pldy-duality. Cả hai tối ưu khi và chỉ khi

1. với mỗi hàng $i$, $y_i = 0$ hoặc $a_i x = b_i$;
2. với mỗi ẩn $j$, $x_j = 0$ hoặc $yA_j = c_j$.
:::

::: proof
Chèn $yAx$ vào rồi sắp xếp theo hàng và theo cột:
$$ yb - cx = (yb - yAx) + (yAx - cx) = \sum_{i} y_i (b_i - a_i x) + \sum_{j} (yA_j - c_j)\, x_j . $$
Theo các quy tắc, hai thừa số của mỗi số hạng cùng dấu, hoặc một trong hai bằng 0. Vậy không số hạng nào âm. Tổng bằng 0 khi và chỉ khi mỗi số hạng bằng 0, và đó chính là hai điều kiện trên. Theo @prop:pldy-duality, hai điểm chấp nhận được cùng tối ưu khi và chỉ khi $yb = cx$.
:::

Với một phương trình và với một ẩn tự do, điều kiện tự nó đã đúng. Vậy ta chỉ phải kiểm tra các bất đẳng thức. Trong ví dụ có đủ các loại hàng, $y_1 = 2$ và $y_3 = -1$ khác 0, và các hàng 1 và 3 trở thành đẳng thức tại $x = (2, 1, 1)$. Ngoài ra $x_1 = 2$ và $x_2 = 1$ khác 0, và các ràng buộc đối ngẫu của chúng trở thành đẳng thức tại $y$.

Mệnh đề này cho một kế hoạch để làm các thuật toán tổ hợp. Có ba tính chất: $x$ chấp nhận được, $y$ chấp nhận được, và cả hai điều kiện đều đúng. Hãy giữ hai trong ba tính chất đó, và làm việc cho đến khi tính chất thứ ba cũng đúng. Nhiều thuật toán của các Chương 3, 4, 5 và 8 có dạng này.

::: check chk:pldy-duality
1. Viết bài toán đối ngẫu của bài toán: cực đại hóa $x_1 - x_2$ với ràng buộc $x_1 + 2x_2 \ge 3$, $x_1 = 4$, $x_1 \ge 0$, $x_2 \le 0$. Bài toán gốc có nghiệm chấp nhận được không?
2. Dùng một vectơ $y$ để cho thấy $x_1 + 3x_2 = 2$, $2x_1 + 5x_2 = 5$ không có nghiệm $x \ge 0$.
3. Trong tam giác, cho $x = (1/2, 1/2, 1/2)$. Vì sao điều kiện bù chỉ để lại một nghiệm đối ngẫu tối ưu duy nhất?
:::
