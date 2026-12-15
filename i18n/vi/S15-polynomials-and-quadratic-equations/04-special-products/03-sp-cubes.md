---
title: "Lập phương"
source: content/S15-polynomials-and-quadratic-equations/04-special-products/03-sp-cubes.md
source_hash: "66abcc4c"
translator: agent
reviewed_by: ""
---

Một hình lập phương có cạnh $a + b$ có thể tích $(a + b)^3$. Có công thức nào cho nó, như cho bình phương không? Ta nhân bình phương của tổng với một thừa số $a + b$ nữa.

## Lập phương của một tổng

::: proposition prop:sp-cube-sum (Lập phương của một tổng và của một hiệu)
Với mọi số $a$ và $b$,
$$ (a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3, \qquad (a - b)^3 = a^3 - 3a^2b + 3ab^2 - b^3. $$
:::

Công thức thứ nhất là **lập phương của một tổng**. Trong công thức thứ hai, các dấu đổi luân phiên từ hạng tử này sang hạng tử kia.

::: proof
Theo @thm:sp-square-sum, $(a + b)^2 = a^2 + 2ab + b^2$. Vậy
$$ (a + b)^3 = (a + b)^2(a + b) = \left(a^2 + 2ab + b^2\right)(a + b). $$
Sáu tích là $a^3$, $a^2b$, $2a^2b$, $2ab^2$, $ab^2$ và $b^3$. Ta thu gọn các hạng tử đồng dạng: $a^2b + 2a^2b = 3a^2b$ và $2ab^2 + ab^2 = 3ab^2$. Ta được công thức thứ nhất.

Với công thức thứ hai, ta thay $b$ bằng $-b$. Vì $(-b)^2 = b^2$ và $(-b)^3 = -b^3$,
$$ (a - b)^3 = a^3 + 3a^2(-b) + 3a(-b)^2 + (-b)^3 = a^3 - 3a^2b + 3ab^2 - b^3. $$
:::

@fig:sp-cube minh họa công thức thứ nhất với $a$ và $b$ dương. Cắt hình lập phương cạnh $a + b$ bằng ba mặt phẳng, mỗi mặt phẳng song song với một cặp mặt đối diện, cách một đỉnh một khoảng $a$. Hình lập phương được chia thành 8 hình hộp: một hình lập phương $a^3$, một hình lập phương $b^3$, ba hình hộp $a$ nhân $a$ nhân $b$, và ba hình hộp $a$ nhân $b$ nhân $b$.

::: figure fig:sp-cube {fig=s15-sp-cube width=0.9}
(a) Một hình lập phương cạnh $a + b$, được ba mặt phẳng cắt thành 8 hình hộp. (b) 8 hình hộp được tách rời nhau: hình lập phương $a^3$ (tô màu), ba hình hộp $a^2b$, ba hình hộp $ab^2$, và hình lập phương nhỏ $b^3$. Vậy $(a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$.
:::

::: example ex:sp-cube-sum
(a) $(x + 2)^3 = x^3 + 3 \cdot x^2 \cdot 2 + 3 \cdot x \cdot 2^2 + 2^3 = x^3 + 6x^2 + 12x + 8$.

(b) $(2x - 1)^3 = (2x)^3 - 3(2x)^2 \cdot 1 + 3 \cdot 2x \cdot 1^2 - 1^3 = 8x^3 - 12x^2 + 6x - 1$.

(c) $11^3 = (10 + 1)^3 = 1000 + 300 + 30 + 1 = 1331$.

(d) $\left(1 + \sqrt{2}\right)^3 = 1 + 3\sqrt{2} + 3 \cdot 2 + 2\sqrt{2} = 7 + 5\sqrt{2}$.
:::

::: pitfall pit:sp-cube
Cũng như với bình phương, $(a + b)^3$ không bằng $a^3 + b^3$. Phép thử $a = b = 1$ cho $8$ và $2$. Trong @fig:sp-cube, sáu hình hộp ở giữa bị thiếu.
:::

## Các hệ số và tam giác Pascal

Các hệ số của $(a + b)^2$ là $1, 2, 1$, và các hệ số của $(a + b)^3$ là $1, 3, 3, 1$. Nếu ta nhân $(a + b)^3$ với $a + b$ thêm một lần nữa, thì mỗi hệ số của $(a + b)^4$ là tổng của hai số kề nhau ở hàng phía trên:
$$ (a + b)^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4. $$
Thật vậy, hạng tử $a^2b^2$ của $(a + b)^4$ đến từ $3a^2b \cdot b$ và từ $3ab^2 \cdot a$, nên hệ số của nó là $3 + 3 = 6$. @fig:sp-pascal cho thấy các hàng. Bảng này được gọi là tam giác Pascal, theo tên Blaise Pascal, người đã viết về nó năm 1654. Nó đã được biết đến sớm hơn nhiều ở Trung Quốc, Ấn Độ và Ba Tư [@stillwell2010].

::: figure fig:sp-pascal {fig=s15-sp-pascal width=0.6}
Các hệ số của $(a + b)^n$ với $n = 0, 1, \ldots, 5$. Mỗi số bằng tổng của hai số phía trên nó. Hàng của $(a + b)^3$ được tô màu.
:::

## Tổng và hiệu hai lập phương

Hiệu hai bình phương có một tích, $a^2 - b^2 = (a + b)(a - b)$. Các lập phương có một quy tắc tương tự.

::: proposition prop:sp-sum-cubes (Tổng và hiệu hai lập phương)
Với mọi số $a$ và $b$,
$$ a^3 + b^3 = (a + b)\left(a^2 - ab + b^2\right), \qquad a^3 - b^3 = (a - b)\left(a^2 + ab + b^2\right). $$
:::

Vế trái của công thức thứ nhất là **tổng hai lập phương**. Thừa số thứ hai $a^2 - ab + b^2$ trông giống một bình phương, nhưng hạng tử ở giữa của nó là $-ab$, không phải $-2ab$.

::: proof
Ta khai triển các vế phải bằng một bảng.
$$ (a + b)\left(a^2 - ab + b^2\right) = a^3 - a^2b + ab^2 + a^2b - ab^2 + b^3 = a^3 + b^3. $$
Các hạng tử $a^2b$ và $ab^2$ xuất hiện một lần với dấu $+$ và một lần với dấu $-$, nên chúng triệt tiêu nhau. Với công thức thứ hai, ta thay $b$ bằng $-b$: $a^3 + (-b)^3 = a^3 - b^3$, và $\left(a + (-b)\right)\left(a^2 - a(-b) + (-b)^2\right) = (a - b)\left(a^2 + ab + b^2\right)$.
:::

@fig:sp-cube-diff minh họa hiệu hai lập phương với $a > b > 0$. Một hình lập phương nhỏ cạnh $b$ được lấy ra từ góc của một hình lập phương cạnh $a$. Phần còn lại được chia thành ba hình hộp. Cả ba đều có chiều cao $a - b$ theo một hướng, và các cạnh còn lại của chúng cho $a^2 + ab + b^2$.

::: figure fig:sp-cube-diff {fig=s15-sp-cube-diff width=0.5}
Một hình lập phương cạnh $a$, với một hình lập phương cạnh $b$ được lấy ra ở góc trên phía trước. Phần còn lại gồm ba hình hộp: $a \cdot a \cdot (a - b)$ ở dưới cùng, $a \cdot b \cdot (a - b)$ ở phía sau, và $b \cdot b \cdot (a - b)$ ở bên cạnh. Tổng của chúng là $(a - b)(a^2 + ab + b^2)$.
:::

::: example ex:sp-sum-cubes
(a) $x^3 + 8 = x^3 + 2^3 = (x + 2)\left(x^2 - 2x + 4\right)$.

(b) $27y^3 - 1 = (3y)^3 - 1^3 = (3y - 1)\left(9y^2 + 3y + 1\right)$.

(c) $1001 = 10^3 + 1 = (10 + 1)(100 - 10 + 1) = 11 \cdot 91$. Vì $91 = 7 \cdot 13$, ta được $1001 = 7 \cdot 11 \cdot 13$.

(d) $999 = 10^3 - 1 = 9 \cdot 111$, và $x^3 - 1 = (x - 1)\left(x^2 + x + 1\right)$ tại $x = 10$ cho cùng kết quả.
:::

::: pitfall pit:sp-sum-cubes-factor
Đừng viết $a^3 + b^3 = (a + b)^3$, và đừng viết $a^2 - ab + b^2 = (a - b)^2$. Thừa số $a^2 - ab + b^2$ không viết được thành tích của các thừa số thực bậc 1 (ta sẽ thấy vì sao trong Chương 8). Hãy kiểm tra các dấu bằng một số: với $a = 2$, $b = 1$, $a^3 + b^3 = 9$ và $(a + b)\left(a^2 - ab + b^2\right) = 3 \cdot 3 = 9$.
:::

::: check chk:sp-cubes
1. Khai triển $(x + 3)^3$ và $(1 - 2x)^3$.
2. Tính $21^3$ bằng lập phương của một tổng.
3. Viết $x^3 - 64$ và $8 + y^3$ thành tích.
4. Dùng tam giác Pascal để khai triển $(x + 1)^5$.
:::
