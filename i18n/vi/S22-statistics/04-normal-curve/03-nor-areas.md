---
title: "Diện tích dưới đường cong chuẩn tắc"
source: content/S22-statistics/04-normal-curve/03-nor-areas.md
source_hash: "9467fd85"
translator: agent
reviewed_by: ""
---

Một diện tích dưới một đường cong mật độ là một tỉ lệ. Với đường cong chuẩn tắc, không có công thức nào cho các diện tích này bằng các hàm số ở trường phổ thông, nên ta đọc chúng từ một bảng. Chỉ một bảng các diện tích bên trái là đủ, vì tính đối xứng của đường cong cho mọi diện tích khác từ bảng đó.

## Hàm số $\Phi$

::: definition def:nor-cdf (Diện tích bên trái)
Với một số thực $z$, số $\Phi(z)$ là diện tích dưới đường cong chuẩn tắc bên trái $z$. Bảng các giá trị của $\Phi$ là **bảng phân phối chuẩn tắc**. Chữ $\Phi$ là chữ phi viết hoa của Hy Lạp.
:::

@fig:nor-areas (a) cho thấy $\Phi(1)$ dưới dạng một diện tích được tô đậm. Theo @prop:nor-point, việc điểm $z$ có thuộc vùng đó hay không là không quan trọng. Bảng dưới đây cho $\Phi(z)$ với $z$ từ 0 đến 2.9 theo bước 0.1. Các giá trị này được tính bằng máy tính. Máy tính cầm tay và bảng tính cho $\Phi(z)$ với mọi $z$, thường dưới tên “phân phối chuẩn” với trung bình 0 và độ lệch chuẩn 1.

| $z$ | $\Phi(z)$ | $z$ | $\Phi(z)$ | $z$ | $\Phi(z)$ |
| --- | --- | --- | --- | --- | --- |
| 0.0 | 0.5000 | 1.0 | 0.8413 | 2.0 | 0.9772 |
| 0.1 | 0.5398 | 1.1 | 0.8643 | 2.1 | 0.9821 |
| 0.2 | 0.5793 | 1.2 | 0.8849 | 2.2 | 0.9861 |
| 0.3 | 0.6179 | 1.3 | 0.9032 | 2.3 | 0.9893 |
| 0.4 | 0.6554 | 1.4 | 0.9192 | 2.4 | 0.9918 |
| 0.5 | 0.6915 | 1.5 | 0.9332 | 2.5 | 0.9938 |
| 0.6 | 0.7257 | 1.6 | 0.9452 | 2.6 | 0.9953 |
| 0.7 | 0.7580 | 1.7 | 0.9554 | 2.7 | 0.9965 |
| 0.8 | 0.7881 | 1.8 | 0.9641 | 2.8 | 0.9974 |
| 0.9 | 0.8159 | 1.9 | 0.9713 | 2.9 | 0.9981 |

Ba giá trị khác cũng hay được dùng: $\Phi(1.645) = 0.9500$, $\Phi(1.96) = 0.9750$ và $\Phi(3) = 0.9987$.

::: figure fig:nor-areas {fig=s22-nor-areas width=0.95}
(a) Diện tích $\Phi(1) = 0.8413$ bên trái $z = 1$. (b) Diện tích bên trái $-1$ và diện tích bên phải $1$ là ảnh đối xứng của nhau, nên cả hai đều bằng $1 - \Phi(1) = 0.1587$.
:::

## Các quy tắc về diện tích

Bảng không có các giá trị âm của $z$. Ta không cần đến chúng.

::: proposition prop:nor-rules (Các quy tắc về diện tích)
Cho $z$ là một số thực và $a < b$. Khi đó:

1. diện tích bên phải $z$ là $1 - \Phi(z)$;
2. diện tích giữa $a$ và $b$ là $\Phi(b) - \Phi(a)$;
3. $\Phi(-z) = 1 - \Phi(z)$, và $\Phi(0) = \frac12$;
4. với $z > 0$, diện tích giữa $-z$ và $z$ là $2\Phi(z) - 1$.
:::

::: proof
Ta dùng tổng diện tích 1 của @rem:nor-area-one, và sự kiện rằng một đường thẳng có diện tích 0 (@prop:nor-point).

1. Đường thẳng đứng tại $z$ cắt vùng dưới đường cong thành phần bên trái $z$ và phần bên phải. Diện tích của chúng có tổng bằng 1. Vậy diện tích bên phải là $1 - \Phi(z)$.

2. Vùng bên trái $b$ gồm vùng bên trái $a$ và vùng giữa $a$ và $b$. Vậy $\Phi(b) = \Phi(a) + (\text{diện tích giữa } a \text{ và } b)$.

3. Phép đối xứng qua trục $y$ biến điểm $(x, y)$ thành $(-x, y)$. Theo @thm:nor-shape, phần 2, nó biến đường cong thành chính nó. Nó biến vùng dưới đường cong bên trái $-z$ thành vùng dưới đường cong bên phải $z$. Phép đối xứng giữ nguyên diện tích, nên $\Phi(-z)$ là diện tích bên phải $z$, bằng $1 - \Phi(z)$ theo phần 1. Với $z = 0$, điều này nói rằng $\Phi(0) = 1 - \Phi(0)$, nên $\Phi(0) = \frac12$.

4. Theo phần 2 và 3, diện tích là $\Phi(z) - \Phi(-z) = \Phi(z) - \big(1 - \Phi(z)\big) = 2\Phi(z) - 1$.
:::

Giá trị $\Phi(0) = \frac12$ một lần nữa nói rằng 0 là trung vị của đường cong. Khi $z$ tăng, vùng bên trái $z$ lớn lên, nên $\Phi$ đồng biến. Các giá trị của nó nằm giữa 0 và 1.

::: example ex:nor-areas (Bốn diện tích)
(a) Diện tích bên trái $1.3$ là $\Phi(1.3) = 0.9032$.

(b) Diện tích bên phải $0.8$ là $1 - \Phi(0.8) = 1 - 0.7881 = 0.2119$.

(c) Diện tích bên trái $-1.5$ là $\Phi(-1.5) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668$.

(d) Diện tích giữa $-0.5$ và $2$ là $\Phi(2) - \Phi(-0.5) = 0.9772 - (1 - 0.6915) = 0.9772 - 0.3085 = 0.6687$.
:::

Hãy vẽ một hình phác trước khi tính. Tô đậm diện tích bạn cần, và xác định xem nó lớn hơn hay nhỏ hơn $\frac12$. Ở (b), diện tích nằm bên phải một số dương, nên nó phải nhỏ hơn $\frac12$, và 0.2119 qua được phép thử này.

::: example ex:nor-middle (Phần giữa của đường cong)
Theo phần 4, diện tích giữa $-1$ và 1 là $2 \times 0.8413 - 1 = 0.6826$. Diện tích giữa $-2$ và 2 là $2 \times 0.9772 - 1 = 0.9544$, và giữa $-3$ và 3 là $2 \times 0.9987 - 1 = 0.9974$. Với nhiều chữ số hơn của $\Phi$, các diện tích này là $0.6827$, $0.9545$ và $0.9973$. Vậy khoảng hai phần ba diện tích nằm trong phạm vi 1 quanh tâm, và chỉ khoảng 0.3% nằm ngoài $[-3, 3]$. Diện tích giữa $-1.96$ và $1.96$ là $2 \times 0.975 - 1 = 0.95$, một con số sẽ trở lại ở Chương 9.
:::

::: pitfall pit:nor-right-tail (Bên trái hay bên phải)
Bảng cho diện tích bên trái. Một học sinh muốn tìm diện tích bên phải $z = 1.2$ đọc được $0.8849$ rồi dừng lại. Nhưng đây là diện tích bên trái, và đáp số là $1 - 0.8849 = 0.1151$. Hình phác phát hiện được lỗi này: phần đuôi bên phải sau một số dương nhỏ hơn một nửa.
:::

Giữa các giá trị của bảng, $\Phi$ thay đổi chậm, nên giá trị gần nhất trong bảng thường là đủ tốt. Với $z = 1.25$, bảng cho 0.8849 tại 1.2 và 0.9032 tại 1.3. Số ở giữa hai số này là khoảng 0.894, và giá trị chính xác là 0.8944.

::: check chk:nor-areas
1. Tìm diện tích dưới đường cong chuẩn tắc bên trái $-0.4$, bên phải $-0.4$, và giữa $-0.4$ và $1.1$.
2. Tìm diện tích nằm ngoài khoảng $[-2.5, 2.5]$.
3. Không dùng bảng, hãy giải thích vì sao $\Phi(0.3) + \Phi(-0.3) = 1$.
:::
