---
title: "Tổng nhân hiệu"
source: content/S15-polynomials-and-quadratic-equations/04-special-products/02-sp-difference-squares.md
source_hash: "cec9ed6a"
translator: agent
reviewed_by: ""
---

Nhân $x + 3$ với $x - 3$ bằng một bảng: $x^2 - 3x + 3x - 9 = x^2 - 9$. Hai hạng tử ở giữa triệt tiêu nhau, và chỉ còn lại hai bình phương. Điều này xảy ra với mọi tổng nhân với hiệu tương ứng.

::: theorem thm:sp-difference-squares (Hiệu hai bình phương)
Với mọi số $a$ và $b$,
$$ (a + b)(a - b) = a^2 - b^2. $$
:::

Vế phải là **hiệu hai bình phương**. Đọc từ trái sang phải, định lý nói rằng: tổng nhân với hiệu của cùng hai số bằng bình phương số thứ nhất trừ bình phương số thứ hai.

::: proof
| Bước | Lý do |
| --- | --- |
| $(a + b)(a - b) = a \cdot a - a \cdot b + b \cdot a - b \cdot b$ | mỗi hạng tử nhân với mỗi hạng tử |
| $= a^2 - ab + ab - b^2$ | $b \cdot a = a \cdot b$ |
| $= a^2 - b^2$ | $-ab + ab = 0$ |
:::

@fig:sp-diff-squares minh họa định lý với $a > b > 0$. Từ một hình vuông cạnh $a$, ta cắt đi một hình vuông nhỏ cạnh $b$. Phần còn lại là một hình chữ L có diện tích $a^2 - b^2$. Ta cắt hình chữ L thành hai hình chữ nhật và di chuyển một trong hai hình. Ghép lại, chúng tạo thành một hình chữ nhật có các cạnh $a + b$ và $a - b$.

::: figure fig:sp-diff-squares {fig=s15-sp-diff-squares width=1}
(a) Một hình vuông cạnh $a$, với một hình vuông cạnh $b$ được cắt đi ở góc. Phần còn lại có diện tích $a^2 - b^2$ và được chia thành hai hình chữ nhật. (b) Hình chữ nhật phía trên, $b$ nhân $a - b$, được xoay và chuyển sang đầu bên phải của hình chữ nhật phía dưới. Ghép lại, chúng tạo thành một hình chữ nhật $a + b$ nhân $a - b$.
:::

## Dùng công thức

::: example ex:sp-difference-squares
(a) $(x + 7)(x - 7) = x^2 - 49$.

(b) $(2x - 5)(2x + 5) = (2x)^2 - 5^2 = 4x^2 - 25$. Thứ tự của các thừa số không quan trọng.

(c) $\left(3a + b^2\right)\left(3a - b^2\right) = 9a^2 - b^4$.

(d) $\left(\sqrt{5} + \sqrt{3}\right)\left(\sqrt{5} - \sqrt{3}\right) = 5 - 3 = 2$. Đây là tích của một cặp [[conjugate-surd|biểu thức liên hợp]] ở Chương 2.

(e) $(x + 1)(x - 1)\left(x^2 + 1\right) = \left(x^2 - 1\right)\left(x^2 + 1\right) = x^4 - 1$. Ta dùng định lý hai lần.
:::

Đôi khi trước hết ta phải tìm ra tổng và hiệu. Trong $(x + y + 2)(x + y - 2)$, tổng là $(x + y) + 2$ và hiệu là $(x + y) - 2$. Vậy tích là $(x + y)^2 - 4 = x^2 + 2xy + y^2 - 4$.

::: pitfall pit:sp-difference-sign
Bình phương bị trừ đi là bình phương của hạng tử mang hai dấu: hạng tử là $+b$ ở một thừa số và là $-b$ ở thừa số kia. Trong $(5 + x)(5 - x)$, hạng tử đó là $x$, nên tích là $25 - x^2$, không phải $x^2 - 25$. Trong $(x - 3)(-x - 3) = (-3 + x)(-3 - x)$, hạng tử chung là $-3$ và hạng tử mang hai dấu là $x$, nên tích là $9 - x^2$.
:::

## Tính nhẩm

Định lý giúp nhân hai số cách đều một số tròn. Số tròn đó là trung bình cộng của chúng.

::: example ex:sp-mental
(a) $49 \cdot 51 = (50 - 1)(50 + 1) = 2500 - 1 = 2499$.

(b) $103 \cdot 97 = (100 + 3)(100 - 3) = 10000 - 9 = 9991$.

(c) $38 \cdot 42 = (40 - 2)(40 + 2) = 1600 - 4 = 1596$.

(d) $2.1 \cdot 1.9 = (2 + 0.1)(2 - 0.1) = 4 - 0.01 = 3.99$.
:::

@fig:sp-mental minh họa ý tưởng của (a) với các số nhỏ hơn trên một lưới: $9 \cdot 7 = (8 + 1)(8 - 1) = 8^2 - 1 = 63$.

::: figure fig:sp-mental {fig=s15-sp-mental width=0.8}
(a) Một hình vuông 8 nhân 8, với hàng trên cùng gồm 8 ô vuông đơn vị được tô màu. (b) Chuyển 7 ô vuông trong số đó sang bên phải thành một cột mới. Kết quả là một hình chữ nhật 9 nhân 7, và thừa ra một ô vuông đơn vị. Vậy $9 \cdot 7 = 8^2 - 1$.
:::

## Đọc công thức theo chiều ngược lại

Đọc từ phải sang trái, định lý viết một hiệu hai bình phương thành một tích:
$$ a^2 - b^2 = (a + b)(a - b). $$
Đây thường là cách nhanh nhất để tính một hiệu hai bình phương.

::: example ex:sp-difference-backward
(a) $101^2 - 99^2 = (101 + 99)(101 - 99) = 200 \cdot 2 = 400$.

(b) $x^2 - 16 = (x + 4)(x - 4)$, và $9y^2 - 1 = (3y + 1)(3y - 1)$.

(c) $x^4 - 81 = \left(x^2 + 9\right)\left(x^2 - 9\right) = \left(x^2 + 9\right)(x + 3)(x - 3)$.

(d) $x^2 - 5 = \left(x + \sqrt{5}\right)\left(x - \sqrt{5}\right)$. Mọi số $b > 0$ đều là một bình phương, cụ thể là bình phương của $\sqrt{b}$.
:::

Một tổng hai bình phương như $x^2 + 16$ không có tích như vậy với các số thực. Trong Chương 6 ta thấy vì sao: nếu $x^2 + 16 = (x - r)(x - s)$ thì $r$ sẽ là một nghiệm của $x^2 + 16 = 0$, nhưng $x^2 + 16 \ge 16$ với mọi $x$.

::: example ex:sp-difference-proof
Chứng minh rằng tích của hai số lẻ hơn kém nhau 2, cộng thêm 1, là một bình phương. Chẳng hạn $3 \cdot 5 + 1 = 16$ và $7 \cdot 9 + 1 = 64$.

Chứng minh. Viết các số lẻ dưới dạng $2n - 1$ và $2n + 1$, trong đó $n$ là một số tự nhiên. Khi đó
$$ (2n - 1)(2n + 1) + 1 = 4n^2 - 1 + 1 = 4n^2 = (2n)^2. $$
Bình phương đó là bình phương của số chẵn nằm giữa hai số lẻ.
:::

::: check chk:sp-difference-squares
1. Khai triển $(x - 6)(x + 6)$, $(4a + 3b)(4a - 3b)$ và $(1 - x^2)(1 + x^2)$.
2. Tính nhẩm $63 \cdot 57$ và $1.02 \cdot 0.98$.
3. Tính $75^2 - 25^2$ không dùng máy tính.
4. Viết $49x^2 - 1$ và $x^2 - 7$ thành tích.
:::
