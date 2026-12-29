---
title: "Các đường thẳng đi qua một dạng toàn phương"
source: content/G26-convex-geometry/07-alexandrov-fenchel/01-alfe-opening.md
source_hash: "b734817d"
translator: agent
reviewed_by: ""
---

## Bất đẳng thức trong mặt phẳng

Cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^2$. Theo @eq:mixv-binomial, diện tích của $K + tL$ với $t \ge 0$ là
$$ p(t) = \operatorname{vol}(K + tL) = \operatorname{vol}(K) + 2V(K, L) \, t + \operatorname{vol}(L) \, t^2 . $$
Theo @thm:mixv-first với $n = 2$,
$$ V(K, L)^2 \ge \operatorname{vol}(K) \operatorname{vol}(L) . $$ {#eq:alfe-plane}
Vậy biệt thức của $p$ không âm. Nếu $K$ và $L$ có điểm trong, thì $\operatorname{vol}(K) > 0$ và $\operatorname{vol}(L) > 0$, nên $p$ là một đa thức bậc hai có các hệ số dương, và nó có hai nghiệm thực (có thể bằng nhau), cả hai đều âm. Các nghiệm này không cho ta biết gì về diện tích, vì tại đó tham số $t$ âm. Bất đẳng thức là một phát biểu về một dạng toàn phương, và phần còn lại của chương làm rõ điều này.

::: example ex:alfe-rectangles (Hai hình chữ nhật)
Cho $K = [0, 1] \times [0, 2]$ và $L = [0, 2] \times [0, 1]$. Khi đó $K + tL = [0, 1 + 2t] \times [0, 2 + t]$, nên
$$ p(t) = (1 + 2t)(2 + t) = 2 + 5t + 2t^2 . $$
Vậy $V(K, L) = 5/2$, và @eq:alfe-plane trở thành $25/4 \ge 2 \cdot 2 = 4$. Các nghiệm của $p$ là $-1/2$ và $-2$.
:::

## Dạng của các hình chữ nhật

Một hình chữ nhật $[0, a] \times [0, b]$ với $a, b > 0$ được cho bởi vectơ $(a, b)$, và phép tịnh tiến không làm thay đổi thể tích hỗn hợp. Với hai hình chữ nhật $(a, b)$ và $(c, d)$, tổng của chúng có các cạnh $a + c$ và $b + d$. Như trong @ex:alfe-rectangles,
$$ \operatorname{vol}\big( (a, b) + t(c, d) \big) = (a + tc)(b + td) = ab + (ad + bc) t + cd \, t^2 , $$
nên diện tích hỗn hợp là
$$ V\big( (a, b), (c, d) \big) = \frac{ad + bc}{2} . $$ {#eq:alfe-rectangle-form}
Vế phải có nghĩa với mọi vectơ $x = (a, b)$ và $y = (c, d)$ của $\mathbb{R}^2$. Đó là dạng song tuyến tính đối xứng $Q(x, y) = x^{\mathsf T} M y$ với ma trận
$$ M = \begin{bmatrix} 0 & 1/2 \\ 1/2 & 0 \end{bmatrix} , $$
có các trị riêng $1/2$ và $-1/2$. Trong các tọa độ $s = (a + b)/2$ và $r = (a - b)/2$ ta có $Q(x, x) = ab = s^2 - r^2$. Dạng này dương trên đường thẳng chứa $(1, 1)$ và âm trên đường thẳng chứa $(1, -1)$.

Hãy xem lại @fig:alfe-rectangles. Phần (b) của nó vẽ mặt phẳng của các vectơ $(a, b)$. Các hình chữ nhật có diện tích $2$ nằm trên đường hypebol $ab = 2$, và các hình chữ nhật có diện tích dương lấp đầy góc phần tư $a, b > 0$, nằm trong nón $Q(x, x) > 0$. Đoạn thẳng từ $K$ tới $L$ nằm phía trên hypebol: trung điểm $(3/2, 3/2)$ của nó có diện tích $9/4 > 2$.

## Bất đẳng thức Cauchy-Schwarz đảo chiều

Với một tích vô hướng, bất đẳng thức Cauchy-Schwarz nói rằng $\langle x, y \rangle^2 \le \langle x, x \rangle \langle y, y \rangle$ (@thm:cauchy-schwarz). Với dạng $q(x, y) = x_1 y_1 - x_2 y_2$ trên $\mathbb{R}^2$, một phép tính trực tiếp cho
$$ (x_1 y_1 - x_2 y_2)^2 - (x_1^2 - x_2^2)(y_1^2 - y_2^2) = (x_1 y_2 - x_2 y_1)^2 . $$
Vậy $q(x, y)^2 \ge q(x, x) q(y, y)$ với mọi $x, y \in \mathbb{R}^2$: bất đẳng thức bị đảo chiều. Sai khác thừa số $1/2$ và một phép đổi tọa độ, $q$ là dạng của các hình chữ nhật, và bất đẳng thức đảo chiều là @eq:alfe-plane cho các hình chữ nhật.

Với nhiều biến hơn, bất đẳng thức đảo chiều cần một điều kiện. Lấy $q(x, y) = x_1 y_1 - x_2 y_2 - x_3 y_3$ trên $\mathbb{R}^3$, và $x = e_2$, $y = e_3$. Khi đó $q(x, y) = 0$ nhưng $q(x, x) q(y, y) = (-1)(-1) = 1$. Bất đẳng thức đảo chiều không đúng, nhưng trong @sec:alfe-forms ta chứng minh rằng nó đúng mỗi khi $q(y, y) \ge 0$.

Tên của Mục 7.1 mô tả hình học. Cố định $y$ với $q(y, y) > 0$ và một $x$ bất kỳ. Trên đường thẳng đi qua $y$ theo hướng $x$,
$$ q(y + tx, y + tx) = q(y, y) + 2t \, q(x, y) + t^2 q(x, x) . $$
Bất đẳng thức đảo chiều nói rằng đa thức bậc hai theo $t$ này có nghiệm thực, nên mỗi đường thẳng như vậy đi ra khỏi nón $q > 0$. Với dạng $x_1^2 - x_2^2 - x_3^2$, nón này là nón kép của @fig:alfe-cone trong @sec:alfe-forms. Một đường thẳng nằm trong một mặt phẳng mà trên đó $q$ xác định dương sẽ ở lại trong nón, và một dạng có một hướng dương không có mặt phẳng nào như vậy.

## Kế hoạch của chương

Với các vật thể lồi $C_3, \dots, C_n$ trong $\mathbb{R}^n$, hàm $(K, L) \mapsto V(K, L, C_3, \dots, C_n)$ đối xứng và tuyến tính theo mỗi vật thể. Hiệu của các hàm tựa biến nó thành một dạng song tuyến tính đối xứng, như các vectơ cạnh đã làm với các hình chữ nhật. **Bất đẳng thức Alexandrov-Fenchel**
$$ V(K, L, C_3, \dots, C_n)^2 \ge V(K, K, C_3, \dots, C_n) \, V(L, L, C_3, \dots, C_n) $$ {#eq:alfe-af}
nói rằng dạng này có đúng một hướng dương.

Mục 7.2 chứng minh phần đại số: bốn điều kiện cho một hướng dương và một bổ đề về các ma trận có các phần tử ngoài đường chéo $\ge 0$. Mục 7.3 biến thể tích hỗn hợp của các đa diện lồi có chung một quạt pháp tuyến thành một dạng đa tuyến tính trên $\mathbb{R}^m$, trong đó $m$ là số mặt tối đa. Mục 7.4 chứng minh @eq:alfe-af cho các đa diện như vậy bằng quy nạp theo $n$, và Mục 7.5 mở rộng nó cho mọi vật thể lồi và rút ra các hệ quả. Mục 7.6 và Mục 7.7 cho bất đẳng thức đối với biệt thức hỗn hợp và bất đẳng thức Stanley cho các tập sắp thứ tự. Mục 7.8 bàn về dấu bằng.

::: check chk:alfe-opening

1. Tìm $V(K, L)$ và các nghiệm của $\operatorname{vol}(K + tL)$ với $K = [0, 1]^2$ và $L = [0, 3] \times [0, 1]$.
2. Với những hình chữ nhật $L$ nào thì dấu bằng xảy ra trong @eq:alfe-plane khi $K = [0, 1]^2$?
3. Tìm $x, y \in \mathbb{R}^3$ với $q(y, y) < 0$ và $q(x, y)^2 < q(x, x) q(y, y)$, trong đó $q(x, y) = x_1 y_1 - x_2 y_2 - x_3 y_3$.
:::
