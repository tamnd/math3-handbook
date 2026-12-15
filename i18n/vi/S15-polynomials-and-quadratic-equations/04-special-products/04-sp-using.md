---
title: "Dùng các hằng đẳng thức"
source: content/S15-polynomials-and-quadratic-equations/04-special-products/04-sp-using.md
source_hash: "accab3f6"
translator: agent
reviewed_by: ""
---

Các hằng đẳng thức đáng nhớ của chương này là những công cụ. Trong mục này ta dùng chúng theo ba cách: để tính nhẩm, để chứng minh hai biểu thức bằng nhau, và để chứng minh một biểu thức không bao giờ nhỏ hơn một biểu thức khác.

## Chọn hằng đẳng thức

Trước khi khai triển, hãy nhìn dạng của tích. Bình phương của một tổng hoặc một hiệu, một tổng nhân với một hiệu, một lập phương: mỗi dạng có hằng đẳng thức riêng của nó. Nếu không có hằng đẳng thức nào phù hợp, hãy dùng bảng của Chương 3.

::: example ex:sp-choose
(a) $(3x - 4)^2 = 9x^2 - 24x + 16$, theo bình phương của một hiệu.

(b) $(3x - 4)(3x + 4) = 9x^2 - 16$, theo hiệu hai bình phương.

(c) $(3x - 4)(4 + 3x) = 9x^2 - 16$ cũng vậy: thừa số thứ hai là $3x + 4$ với các hạng tử theo thứ tự ngược lại.

(d) $(3x - 4)(4 - 3x) = -(3x - 4)^2 = -9x^2 + 24x - 16$, vì $4 - 3x = -(3x - 4)$.

(e) $(x + 1)^2 - (x - 1)^2 = \left(x^2 + 2x + 1\right) - \left(x^2 - 2x + 1\right) = 4x$. Hiệu hai bình phương cho cùng kết quả nhanh hơn: $\left((x + 1) + (x - 1)\right)\left((x + 1) - (x - 1)\right) = 2x \cdot 2 = 4x$.
:::

## Chứng minh hằng đẳng thức

Để chứng minh một đẳng thức là một hằng đẳng thức, ta chỉ ra rằng hai vế có cùng dạng chuẩn. Thường thì ta khai triển một vế và đi đến vế kia. Một phép thử bằng số không phải là một chứng minh: nó chỉ có thể tìm ra một lỗi (Chương 3, Mục 5).

::: example ex:sp-identity
Chứng minh rằng $(a + b)^2 - (a - b)^2 = 4ab$ với mọi số $a$ và $b$.

Chứng minh. Theo @thm:sp-square-sum, vế trái là $\left(a^2 + 2ab + b^2\right) - \left(a^2 - 2ab + b^2\right) = 4ab$.

Vậy một tích $ab$ là một hiệu hai bình phương: $ab = \left(\frac{a + b}{2}\right)^2 - \left(\frac{a - b}{2}\right)^2$. Chẳng hạn $47 \cdot 53 = 50^2 - 3^2 = 2491$.
:::

::: example ex:sp-brahmagupta
Chứng minh rằng với mọi số $a$, $b$, $c$ và $d$,
$$ \left(a^2 + b^2\right)\left(c^2 + d^2\right) = (ac - bd)^2 + (ad + bc)^2. $$

Chứng minh. Vế trái là $a^2c^2 + a^2d^2 + b^2c^2 + b^2d^2$. Ở vế phải, $(ac - bd)^2 = a^2c^2 - 2abcd + b^2d^2$ và $(ad + bc)^2 = a^2d^2 + 2abcd + b^2c^2$. Tổng của chúng là $a^2c^2 + b^2d^2 + a^2d^2 + b^2c^2$, vì các hạng tử $\pm 2abcd$ triệt tiêu nhau. Hai vế bằng nhau.

Vậy tích của hai tổng hai bình phương lại là một tổng hai bình phương. Chẳng hạn $5 = 1^2 + 2^2$ và $13 = 2^2 + 3^2$, nên $65 = (2 - 6)^2 + (3 + 4)^2 = 16 + 49$. Diophantus ở Alexandria đã dùng hằng đẳng thức này trong cuốn Số học (Arithmetica) của ông, vào khoảng năm 250, và nhà toán học Ấn Độ Brahmagupta đã tìm ra một dạng tổng quát hơn vào những năm 600 [@stillwell2010].
:::

## Một bình phương không bao giờ âm

Bình phương của mọi số đều bằng 0 hoặc dương: $t^2 \ge 0$, và $t^2 = 0$ chỉ khi $t = 0$. Cùng với bình phương của một hiệu, sự kiện đơn giản này cho ta bất đẳng thức đầu tiên.

::: proposition prop:sp-square-nonneg-sum (Tổng hai bình phương và hai lần tích)
Với mọi số $a$ và $b$,
$$ a^2 + b^2 \ge 2ab, $$
dấu bằng xảy ra khi và chỉ khi $a = b$.
:::

::: proof
| Bước | Lí do |
| --- | --- |
| $a^2 + b^2 - 2ab = (a - b)^2$ | @thm:sp-square-sum |
| $(a - b)^2 \ge 0$ | một bình phương không bao giờ âm |
| $a^2 + b^2 - 2ab \ge 0$ | hai dòng đầu |
| $a^2 + b^2 \ge 2ab$ | cộng $2ab$ vào hai vế |

Dấu bằng xảy ra khi và chỉ khi $(a - b)^2 = 0$, tức là khi $a - b = 0$, hay $a = b$.
:::

@fig:sp-four-rect cho một hình vẽ của một dạng của bất đẳng thức này với $a$ và $b$ dương. Bốn hình chữ nhật $a$ nhân $b$ nằm vừa bên trong một hình vuông cạnh $a + b$, quanh một lỗ hình vuông nhỏ cạnh $a - b$. Vậy $4ab \le (a + b)^2$, dấu bằng chỉ xảy ra khi lỗ không có kích thước, tức là khi $a = b$. Vì $(a + b)^2 - 4ab = a^2 - 2ab + b^2$, đây cũng chính là bất đẳng thức trên.

::: figure fig:sp-four-rect {fig=s15-sp-four-rect width=0.45}
Bốn hình chữ nhật $a$ nhân $b$ (tô màu) được đặt bên trong một hình vuông cạnh $a + b$. Ở giữa còn lại một lỗ hình vuông cạnh $a - b$. Vậy $(a + b)^2 = 4ab + (a - b)^2 \ge 4ab$.
:::

::: example ex:sp-mean
Cho $x$ và $y$ là các số dương. Đặt $a = \sqrt{x}$ và $b = \sqrt{y}$ trong @prop:sp-square-nonneg-sum. Khi đó $x + y \ge 2\sqrt{xy}$, tức là
$$ \frac{x + y}{2} \ge \sqrt{xy}, $$
dấu bằng xảy ra khi và chỉ khi $x = y$. Vế trái là trung bình cộng của $x$ và $y$. Vế phải là trung bình nhân của chúng, cạnh của một hình vuông có cùng diện tích với hình chữ nhật $x$ nhân $y$. Với $x = 4$ và $y = 9$: trung bình cộng là 6.5, và trung bình nhân là $\sqrt{36} = 6$.
:::

Bất đẳng thức này trả lời một câu hỏi về các hình chữ nhật. Trong mọi hình chữ nhật có chu vi 20 cm, hình nào có diện tích lớn nhất? Các cạnh $x$ và $y$ có tổng bằng 10, nên $\sqrt{xy} \le 5$ và diện tích $xy \le 25$ cm². Diện tích 25 cm² chỉ đạt được khi $x = y = 5$, tức là hình vuông. Chương 10 quay lại câu hỏi này.

::: example ex:sp-reciprocal
Với mọi số dương $x$, $x + \frac{1}{x} \ge 2$, dấu bằng chỉ xảy ra khi $x = 1$. Chứng minh: theo @ex:sp-mean với $y = \frac{1}{x}$, ta được $\frac{1}{2}\left(x + \frac{1}{x}\right) \ge \sqrt{x \cdot \frac{1}{x}} = 1$. Chẳng hạn $3 + \frac{1}{3} = 3\frac{1}{3} > 2$.
:::

::: pitfall pit:sp-inequality-sign
Bất đẳng thức $a^2 + b^2 \ge 2ab$ đúng với mọi số. Bất đẳng thức $x + y \ge 2\sqrt{xy}$ cần $x \ge 0$ và $y \ge 0$, vì $\sqrt{xy}$ cần $xy \ge 0$ và chứng minh cần $\sqrt{x}$ và $\sqrt{y}$. Với $x = y = -1$, nó sai: $-2 \ge 2$ là sai.
:::

::: check chk:sp-using
1. Khai triển $(2x + 5)^2 - (2x - 5)^2$ theo hai cách.
2. Chứng minh rằng $(x + 2)(x - 2) + 4 = x^2$.
3. Với những số $a$ nào thì $a^2 + 9 = 6a$?
4. Chứng tỏ rằng $a^2 + 4 \ge 4a$ với mọi số $a$.
:::
