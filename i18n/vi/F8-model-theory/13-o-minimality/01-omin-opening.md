---
title: "Các tập chỉ gồm hữu hạn mảnh"
source: content/F8-model-theory/13-o-minimality/01-omin-opening.md
source_hash: "8ea3112b"
translator: agent
reviewed_by: ""
---

Một đa thức $p \neq 0$ một biến có hữu hạn nghiệm thực. Giữa hai nghiệm kề nhau, đa thức không đổi dấu, do định lý giá trị trung gian. Vậy tập tất cả các $x$ thỏa mãn $p(x) > 0$ là một hợp hữu hạn của các khoảng mở. Nhờ phép khử lượng từ, ta có nhiều hơn thế (@cor:rcfm-line): mỗi tập số thực được định nghĩa bởi một công thức theo $+$, $\cdot$ và $<$ là một hợp hữu hạn của các điểm và các khoảng mở.

Các không điểm của hàm sin là vô hạn điểm, và giữa các điểm ấy không có khoảng nào thuộc tập này. Vậy hàm sin trên toàn bộ $\mathbb{R}$ không thể được định nghĩa từ $+$, $\cdot$, $<$ và các hằng số thực.

## Đường tròn trong mặt phẳng

Bây giờ ta đi lên số chiều $2$. Đường tròn đơn vị $x^2 + y^2 = 1$ cắt mặt phẳng thành các mảnh. Ta muốn có những mảnh mà một công thức mô tả được bằng các cận của $x$, rồi đến các cận của $y$. Tọa độ thứ nhất có hai giá trị đặc biệt, $x = -1$ và $x = 1$. Chúng cắt đường thẳng thành hai điểm và ba khoảng. Trên mỗi tập trong năm tập này có một cột.

- Trên $(-\infty, -1)$, các đường thẳng đứng không gặp đường tròn. Cột này là một mảnh.
- Trên điểm $-1$, đường thẳng đứng gặp đường tròn tại một điểm. Cột này có ba mảnh: điểm ấy, nửa đường thẳng phía dưới và nửa đường thẳng phía trên.
- Trên $(-1, 1)$, các đường thẳng đứng gặp đường tròn tại hai điểm $y = -\sqrt{1 - x^2}$ và $y = \sqrt{1 - x^2}$. Cột này có năm mảnh: hai cung, phần phía dưới, phần ở giữa và phần phía trên.
- Điểm $1$ giống như điểm $-1$, và $(1, \infty)$ giống như $(-\infty, -1)$.

Tổng cộng có $1 + 3 + 5 + 3 + 1 = 13$ mảnh, như @fig:omin-circle cho thấy. Đường tròn là hợp của bốn mảnh trong số đó, gồm hai điểm và hai cung. Hình tròn đóng là hợp của năm mảnh: bốn mảnh này và miền nằm giữa hai cung.

::: figure fig:omin-circle {fig=f8-omin-circle width=0.7}
Đây là $13$ mảnh của mặt phẳng ứng với đường tròn đơn vị. Các đường thẳng đứng trên $-1$ và $1$ ngăn cách các cột, và các số ở dưới trục đếm số mảnh của mỗi cột. Hình vẽ không cho thấy rằng mọi mảnh đều kéo dài vô tận, trừ hai cung, hai điểm của đường tròn và miền bên trong.
:::

Các mảnh này sẽ được gọi là các ô. Một ô trong mặt phẳng nằm phía trên một điểm hoặc một khoảng. Nó là đồ thị của một hàm liên tục, hoặc là miền nằm giữa hai đồ thị như vậy, trong đó cho phép các cận $-\infty$ và $\infty$.

## Một điều kiện cho mọi số chiều

Những tập nào trong $\mathbb{R}^n$ có thể cắt được thành hữu hạn ô? Chương này chỉ giả sử rằng ở số chiều $1$, mỗi tập định nghĩa được là một hợp hữu hạn của các điểm và các khoảng. Khi đó một tập trong mặt phẳng cũng không thể có dáng điệu xấu, vì một công thức biến dáng điệu xấu trong mặt phẳng thành một tập xấu trên đường thẳng.

::: example ex:omin-oscillation (Một đường cong xấu cho ta một tập xấu trên đường thẳng)
Đặt $f(x) = \sin(1/x)$ với $x > 0$. Đồ thị của hàm này có vô hạn gợn sóng ở gần $x = 0$. Công thức “$x > 0$ và $f(x) = 0$” định nghĩa tập các điểm $1/(k\pi)$ với $k = 1, 2, 3, \dots$. Tập này vô hạn và không chứa khoảng nào. Vậy $f$ không định nghĩa được trong bất kỳ cấu trúc nào trên $\mathbb{R}$ mà trong đó mỗi tập con định nghĩa được của đường thẳng là một hợp hữu hạn của các điểm và các khoảng.
:::

Các chứng minh trong chương này dùng đi dùng lại phương pháp ấy: viết dáng điệu xấu thành một công thức có một biến tự do, rồi xét tập con của đường thẳng mà công thức định nghĩa. Tập con này hữu hạn hoặc chứa một khoảng, và trên một khoảng, ta gặp một mâu thuẫn.

::: check chk:omin-opening

1. Viết tập tất cả các $x$ thỏa mãn $x^4 - 5x^2 + 4 \leq 0$ thành một hợp hữu hạn của các điểm và các khoảng mở.
2. Những mảnh nào trong $13$ mảnh của mặt phẳng tạo thành tập $x^2 + y^2 \geq 1$?
3. Tập tất cả các $x > 0$ thỏa mãn $x \sin(1/x) > 0$ là một hợp của các khoảng. Tập ấy có phải là một hợp hữu hạn của các điểm và các khoảng không?
:::
