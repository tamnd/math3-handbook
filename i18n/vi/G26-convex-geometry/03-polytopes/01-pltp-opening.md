---
title: "Bóng của một hình lập phương"
source: content/G26-convex-geometry/03-polytopes/01-pltp-opening.md
source_hash: "8ff6f470"
translator: agent
reviewed_by: ""
---

## Một lục giác, hai danh sách

Cho $C = [-1, 1]^3$. Hình lập phương $C$ là tập nghiệm của sáu bất đẳng thức $-1 \le x_i \le 1$, và nó là bao lồi của tám đỉnh $(\pm 1, \pm 1, \pm 1)$ của nó. Ta nhìn hình lập phương dọc theo đường chéo $\mathbb{1} = (1, 1, 1)$. Bóng của nó là hình chiếu trực giao lên mặt phẳng $x_1 + x_2 + x_3 = 0$. Phần (a) của @fig:pltp-shadow cho thấy bóng này là một lục giác đều.

Để tính toán, ta dùng ánh xạ tuyến tính $\pi(x) = (x_1 - x_3, x_2 - x_3)$ từ $\mathbb{R}^3$ vào $\mathbb{R}^2$. Hạt nhân của nó là đường thẳng $\mathbb{R}\mathbb{1}$, nên $\pi$ biến mặt phẳng $x_1 + x_2 + x_3 = 0$ một đối một lên $\mathbb{R}^2$, và $\pi(C)$ là một ảnh tuyến tính của bóng.

Các đỉnh cho ngay các điểm. Một ánh xạ tuyến tính giữ nguyên các tổ hợp lồi, nên theo @prop:cvxh-combinations, ảnh của một bao lồi là bao lồi của các ảnh. Hai đỉnh $\pm \mathbb{1}$ có ảnh là $0$, và sáu đỉnh còn lại có ảnh là
$$ (2, 2), \ (2, 0), \ (0, -2), \ (-2, -2), \ (-2, 0), \ (0, 2) . $$
Vậy $\pi(C)$ là bao lồi của sáu điểm này. Điểm $0$ là trung điểm của $(2, 0)$ và $(-2, 0)$, nên nó không thêm gì.

Các bất đẳng thức cần nhiều công sức hơn. Một điểm $y$ nằm trong $\pi(C)$ khi và chỉ khi có một số $t = x_3$ sao cho $|y_1 + t| \le 1$, $|y_2 + t| \le 1$ và $|t| \le 1$. Mỗi điều kiện cho một cận dưới và một cận trên của $t$:
$$ -1 - y_1 \le t \le 1 - y_1 , \quad -1 - y_2 \le t \le 1 - y_2 , \quad -1 \le t \le 1 . $$
Một số $t$ như vậy tồn tại khi và chỉ khi mỗi cận dưới không lớn hơn mỗi cận trên. Có $3 \cdot 3 = 9$ cặp, và chúng cho $9$ bất đẳng thức. Ba bất đẳng thức trong số đó nói rằng $0 \le 2$, và sáu bất đẳng thức còn lại là
$$ |y_1| \le 2 , \quad |y_2| \le 2 , \quad |y_1 - y_2| \le 2 . $$
Đây là sáu cạnh của lục giác trong phần (b) của @fig:pltp-shadow. Phương pháp này được gọi là phép khử Fourier-Motzkin đối với $t$. Mục 3.2 biến nó thành một định lý, và chương trình của chúng tôi xác nhận các số đếm $9$, $3$ và $6$.

## Điểm hay bất đẳng thức

Hình lập phương $[-1, 1]^n$ có $2n$ bất đẳng thức và $2^n$ đỉnh. Đa diện chữ thập (cross-polytope) trong $\mathbb{R}^n$ là bao lồi $\operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$ của $2n$ điểm $\pm e_i$. Nó là tập
$$ \{ x : |x_1| + \dots + |x_n| \le 1 \} = \{ x : \varepsilon_1 x_1 + \dots + \varepsilon_n x_n \le 1 \text{ với mọi } \varepsilon \in \{-1, 1\}^n \} , $$
với $2^n$ bất đẳng thức. Để chứng minh, ta thấy đẳng thức thứ hai đúng vì $\sum_i |x_i|$ là giá trị lớn nhất của $\sum_i \varepsilon_i x_i$. Tập ở vế trái là tập lồi và chứa mỗi điểm $\pm e_i$, nên nó chứa bao lồi. Ngược lại, nếu $s = \sum_i |x_i| \le 1$, thì
$$ x = \sum_i |x_i| \, (\operatorname{sign} x_i) e_i + \tfrac{1 - s}{2} \, e_1 + \tfrac{1 - s}{2} \, (-e_1) $$
là một tổ hợp lồi của các điểm $\pm e_i$, trong đó $\operatorname{sign} 0 = 1$.

Vậy một trong hai danh sách có thể dài hơn danh sách kia theo cấp mũ. Nhưng còn hai câu hỏi. Bao lồi của mỗi tập hữu hạn có một danh sách hữu hạn các bất đẳng thức không? Mỗi tập nghiệm bị chặn của hữu hạn bất đẳng thức tuyến tính có phải là bao lồi của hữu hạn điểm không? Mục 3.3 chứng minh rằng cả hai câu trả lời đều là có.

::: check chk:pltp-opening

1. Những đỉnh nào của hình lập phương có ảnh là đỉnh $(2, 0)$ của lục giác?
2. Viết $(\frac12, \frac14, 0)$ thành một tổ hợp lồi của các đỉnh $\pm e_i$ của đa diện chữ thập trong $\mathbb{R}^3$.
3. Hình lập phương $[-1, 1]^4$ có $8$ bất đẳng thức. Đa diện chữ thập trong $\mathbb{R}^4$ có bao nhiêu bất đẳng thức và bao nhiêu đỉnh?
:::
