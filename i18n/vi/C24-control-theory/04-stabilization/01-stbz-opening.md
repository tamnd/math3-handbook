---
title: Bốn con số giữ một cây chổi
source: content/C24-control-theory/04-stabilization/01-stbz-opening.md
source_hash: "fed63b42"
translator: agent
reviewed_by: ""
---

Ở Chương 1 một bàn tay giữ một cây chổi thẳng đứng, và chỉ góc là quan trọng. Bây giờ hãy đặt cây chổi lên một chiếc xe, như trong @fig:stbz-cart. Chiếc xe chuyển động trên một đường ray thẳng, và ta muốn cả cây chổi thẳng đứng lẫn chiếc xe trở về vị trí của nó trên đường ray. Điều khiển $u$ là gia tốc của chiếc xe, như gia tốc của bàn tay ở Chương 1.

## Mô hình

Gọi $z$ là vị trí của chiếc xe và $\theta$ là góc của cây chổi, với $\ell = 1$ m và $g = 9.81 \text{ m/s}^2$ như trong @eq:fbck-broom, nên $\lambda^2 = g / \ell = 9.81$ trên giây bình phương. Chiếc xe tuân theo $z'' = u$. Ở Chương 1, cây chổi trên một bàn tay có gia tốc $a$ tuân theo $\theta'' = \lambda^2 \theta - a / \ell$ với các góc nhỏ, và ở đây $a = u$. Với trạng thái $x = (z, z', \theta, \theta')$, mô hình tuyến tính là $x' = Ax + bu$ với
$$ A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & \lambda^2 & 0 \end{bmatrix} , \qquad b = \begin{bmatrix} 0 \\ 1 \\ 0 \\ -1 \end{bmatrix} . $$ {#eq:stbz-cart}
Ở đây ta đã dùng $\ell = 1$. Các trị riêng của $A$ là $0$, $0$, $\lambda$ và $-\lambda$, với $\lambda = 3.132$ trên giây.

## Luật điều khiển của Chương 1 quên mất chiếc xe

Luật điều khiển $u = (\lambda^2 + 4) \theta + 4 \theta'$ của Chương 1 giữ được cây chổi: nó cho $\theta'' = -4 \theta - 4 \theta'$, nên với $\theta'(0) = 0$ góc là $\theta(t) = \theta_0 (1 + 2t) e^{-2t}$. Nhưng $z'' = u = \lambda^2 \theta - \theta''$, và $\int_0^\infty (1 + 2t) e^{-2t} \, dt = 1$. Vậy tốc độ của chiếc xe tiến tới $z'(0) + \lambda^2 \theta_0$. Với $z'(0) = 0$ và $\theta_0 = 0.1$ rad, chiếc xe chạy đi với tốc độ $0.981$ m/s và không quay lại. Một luật điều khiển cũng nhìn vào $z$ và $z'$ phải làm tốt hơn.

## Bốn độ lợi

Lấy luật điều khiển
$$ u = k_1 z + k_2 z' + k_3 \theta + k_4 \theta' = Kx , \qquad K = \begin{bmatrix} k_1 & k_2 & k_3 & k_4 \end{bmatrix} . $$
Vòng kín là $x' = (A + bK) x$, và ta đòi hỏi $A + bK$ là một [[hurwitz-matrix|ma trận Hurwitz]]. Khai triển $\det(sI - A - bK)$ theo cột thứ nhất. Một phép tính ngắn, mà chương trình của chương này lặp lại với các số chính xác, cho
$$ \det(sI - A - bK) = s^4 + (k_4 - k_2) s^3 + (k_3 - k_1 - \lambda^2) s^2 + \lambda^2 k_2 \, s + \lambda^2 k_1 . $$ {#eq:stbz-cart-poly}
Mỗi hệ số đều tự do: hệ số cuối cùng xác định $k_1$, hệ số trước nó xác định $k_2$, rồi hai hệ số đầu xác định $k_4$ và $k_3$. Vậy ta có thể làm cho vòng kín có bốn nghiệm bất kỳ mà ta muốn, và các độ lợi là duy nhất.

::: example ex:stbz-cart-gains (Các độ lợi cho hai cách chọn nghiệm)
Với các nghiệm $-1, -1, -2, -2$ ta cần $(s + 1)^2 (s + 2)^2 = s^4 + 6 s^3 + 13 s^2 + 12 s + 4$. Với nghiệm bội bốn $-3$ ta cần $(s + 3)^4 = s^4 + 12 s^3 + 54 s^2 + 108 s + 81$. Đồng nhất các hệ số của @eq:stbz-cart-poly với $\lambda^2 = 9.81$ cho các độ lợi sau, làm tròn tới bốn chữ số thập phân:

| Nghiệm | $k_1$ | $k_2$ | $k_3$ | $k_4$ |
|---|---|---|---|---|
| $-1, -1, -2, -2$ | $0.4077$ | $1.2232$ | $23.2177$ | $7.2232$ |
| $-3, -3, -3, -3$ | $8.2569$ | $11.0092$ | $72.0669$ | $23.0092$ |

Chẳng hạn, ở hàng thứ nhất $k_1 = 4 / 9.81$ và $k_3 = 13 + k_1 + 9.81$. Các độ lợi $k_1$ và $k_2$ dương. Để đưa chiếc xe về $z = 0$ từ $z > 0$, luật điều khiển trước hết đẩy chiếc xe ra xa thêm. Điều này làm cây chổi nghiêng về phía đích, và sau đó luật điều khiển đi theo cây chổi.
:::

Các nghiệm nhanh hơn đòi hỏi các độ lợi lớn hơn. Dời mọi nghiệm từ $-1, -1, -2, -2$ tới $-3$ làm $k_1$ lớn gấp hai mươi lần, và @sec:stbz-pole-placement sẽ quay lại cái giá này.

## Chương này hỏi gì

Ví dụ này đặt ra các câu hỏi của chương. Với những cặp $(A, B)$ nào thì một luật điều khiển $u = Kx$ có thể cho mọi đa thức đặc trưng, và làm sao tìm $K$ mà không cần một phép tính riêng như @eq:stbz-cart-poly? Nếu không phải đa thức nào cũng đạt được, thì khi nào ít nhất ta có thể làm $A + BK$ thành Hurwitz? Và ta làm được gì khi ta chỉ đo được $y = Cx$, như một máy quay nhìn thấy góc nhưng không thấy tốc độ thay đổi của góc?

Trong tập sách này luật điều khiển là $u = Kx$, nên vòng kín là $A + BK$. Nhiều sách viết $u = -Kx$ và $A - BK$, và các công thức tính $K$ trong các sách đó đổi dấu.

::: check chk:stbz-opening
1. Tìm các độ lợi của @eq:stbz-cart-poly cho các nghiệm $-2$, $-2$, $-2$, $-2$.
2. Chỉ ra rằng không luật điều khiển $u = k_3 \theta + k_4 \theta'$ nào, tức là luật điều khiển bỏ qua chiếc xe, làm $A + bK$ thành Hurwitz.
:::
