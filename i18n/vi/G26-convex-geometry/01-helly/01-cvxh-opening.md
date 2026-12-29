---
title: "Ba hình tròn và một lỗ hổng"
source: content/G26-convex-geometry/01-helly/01-cvxh-opening.md
source_hash: "ae4e247e"
translator: agent
reviewed_by: ""
---

Lấy bốn khoảng $[0, 4]$, $[1, 6]$, $[3, 5]$ và $[2, 7]$ trên đường thẳng. Hai khoảng bất kỳ trong số chúng cắt nhau. Chẳng hạn, $[0, 4]$ và $[3, 5]$ có phần chung $[3, 4]$. Đầu mút trái lớn nhất là $3$, và đầu mút phải nhỏ nhất là $4$. Vậy cả bốn khoảng đều chứa $[3, 4]$. Trên đường thẳng điều này luôn xảy ra.

::: proposition prop:cvxh-intervals (Các khoảng cắt nhau từng đôi một) {lean="none: một sự kiện ngắn về các khoảng"}
Cho $[a_1, b_1], \dots, [a_m, b_m]$ là hữu hạn khoảng đóng trong $\mathbb{R}$, và giả sử rằng hai khoảng bất kỳ trong số chúng có một điểm chung. Khi đó đầu mút trái lớn nhất $a_k = \max_i a_i$ nằm trong tất cả các khoảng.
:::

::: proof
Cố định $i$. Các khoảng $[a_i, b_i]$ và $[a_k, b_k]$ có một điểm chung $x$. Khi đó $a_k \le x \le b_i$. Ngoài ra $a_i \le a_k$, vì $a_k$ là đầu mút trái lớn nhất. Vậy $a_i \le a_k \le b_i$, và $a_k \in [a_i, b_i]$.
:::

Chứng minh cần các khoảng đóng. Các khoảng mở $(0, 2)$ và $(1, 3)$ cắt nhau, nhưng đầu mút trái lớn nhất $1$ không nằm trong $(1, 3)$. Dù vậy, ở đây vẫn có một điểm chung. @exr:cvxh-intervals hỏi điều gì còn đúng cho các khoảng thuộc mọi loại.

## Các hình tròn trong mặt phẳng

Trong mặt phẳng, cùng câu hỏi đó có một câu trả lời mới. Đặt ba hình tròn đóng bán kính $1$ có tâm tại các đỉnh $c_1, c_2, c_3$ của một tam giác đều cạnh $1.8$ (@fig:cvxh-discs, trái). Hai hình tròn bất kỳ cắt nhau, vì khoảng cách giữa hai tâm là $1.8 < 2$. Nhưng ba hình tròn không có điểm chung. Gọi $g$ là tâm của tam giác. Khi đó $|c_i - g|^2 = 1.8^2/3 = 1.08$, và $\sum_i (c_i - g) = 0$. Với mỗi điểm $p$, ta khai triển các bình phương:
$$\sum_{i=1}^{3} |p - c_i|^2 = 3|p - g|^2 + 2\Big\langle p - g, \sum_{i=1}^{3} (g - c_i)\Big\rangle + \sum_{i=1}^{3} |c_i - g|^2 \ge 3.24.$$
Vậy $|p - c_i|^2 > 1$ với một $i$ nào đó, và $p$ không nằm trong hình tròn đó. Ba hình tròn bao quanh một lỗ hổng ở quanh $g$.

Bây giờ lấy bốn hình tròn đơn vị có tâm tại các điểm $(\pm 0.65, \pm 0.65)$ (@fig:cvxh-discs, phải). Khoảng cách từ gốc tọa độ đến mỗi tâm là $0.65\sqrt{2} \approx 0.9192 < 1$, nên gốc tọa độ nằm trong cả bốn hình tròn. Hình vẽ gợi ý một quy tắc: trong mặt phẳng, nếu ba tập bất kỳ trong hữu hạn tập lồi có điểm chung, thì tất cả các tập đó có điểm chung. Quy tắc này là định lý Helly với $n = 2$ (@thm:cvxh-helly).

## Phải kiểm tra bao nhiêu tập?

Trên đường thẳng ta kiểm tra từng cặp, và trong mặt phẳng ta kiểm tra từng bộ ba. Trong $\mathbb{R}^n$ ta phải kiểm tra $n + 1$ tập một lúc, và $n$ tập là không đủ. Lấy $n + 1$ nửa không gian
$$A_0 = \{x : x_1 + \dots + x_n \le -1\}, \qquad A_i = \{x : x_i \ge 0\} \quad (i = 1, \dots, n).$$
Nếu ta bỏ $A_0$, gốc tọa độ nằm trong $n$ tập còn lại. Nếu ta bỏ $A_j$ với $j \ge 1$, điểm $-e_j$ nằm trong $n$ tập còn lại, vì tổng các tọa độ của nó là $-1$. Nhưng không có điểm nào nằm trong cả $n + 1$ tập: nếu $x_i \ge 0$ với mọi $i$, thì $x_1 + \dots + x_n \ge 0 > -1$.

::: check chk:cvxh-opening

1. Tìm đầu mút trái lớn nhất của các khoảng $[1, 5]$, $[2, 8]$, $[4, 6]$, $[0, 4.5]$ và $[3, 9]$, và phần chung của cả năm khoảng.
2. Hai khoảng mở $(a, b)$ và $(c, d)$ cắt nhau. Chứng minh rằng phần chung của chúng lại là một khoảng mở, và chỉ ra chỗ mà chứng minh của @prop:cvxh-intervals không còn đúng cho chúng.
3. Tìm ba nửa mặt phẳng trong $\mathbb{R}^2$ mà hai nửa mặt phẳng bất kỳ trong số chúng cắt nhau, nhưng cả ba không có điểm chung.
:::
