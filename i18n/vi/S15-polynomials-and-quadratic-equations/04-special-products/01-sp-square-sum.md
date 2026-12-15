---
title: "Bình phương của một tổng"
source: content/S15-polynomials-and-quadratic-equations/04-special-products/01-sp-square-sum.md
source_hash: "036fc3d8"
translator: agent
reviewed_by: ""
---

Trong Chương 3, ta đã nhân các [[polynomial|đa thức]] bằng một bảng. Một số tích xuất hiện thường xuyên đến mức ta muốn có ngay kết quả của chúng, không cần bảng. Tích đầu tiên trong số đó là bình phương của một tổng, $(a + b)^2 = (a + b)(a + b)$.

::: definition def:sp-special-product (Hằng đẳng thức đáng nhớ)
Một **hằng đẳng thức đáng nhớ** là một hằng đẳng thức cho phép khai triển của một tích có dạng cố định, với mọi giá trị của các chữ trong đó. Ta học thuộc nó, và ta dùng nó với các số hoặc biểu thức bất kì ở vị trí của các chữ.
:::

Một hằng đẳng thức là một đẳng thức đúng với mọi giá trị của các chữ trong đó, chẳng hạn $2(a + b) = 2a + 2b$. Đẳng thức $a + 1 = 5$ không phải là hằng đẳng thức: nó chỉ đúng với $a = 4$.

## Bình phương của một tổng và của một hiệu

::: theorem thm:sp-square-sum (Bình phương của một tổng và của một hiệu)
Với mọi số $a$ và $b$,
$$ (a + b)^2 = a^2 + 2ab + b^2, \qquad (a - b)^2 = a^2 - 2ab + b^2. $$
:::

Công thức thứ nhất là **bình phương của một tổng**: bình phương số thứ nhất, cộng hai lần tích, cộng bình phương số thứ hai. Công thức thứ hai là bình phương của một hiệu. Nó chỉ khác ở dấu của hạng tử ở giữa.

::: proof
Ta khai triển bằng tính chất phân phối, như trong Chương 3.

| Bước | Lí do |
| --- | --- |
| $(a + b)^2 = (a + b)(a + b)$ | định nghĩa của bình phương |
| $= a \cdot a + a \cdot b + b \cdot a + b \cdot b$ | mỗi hạng tử nhân với mỗi hạng tử |
| $= a^2 + ab + ab + b^2$ | $b \cdot a = a \cdot b$ |
| $= a^2 + 2ab + b^2$ | thu gọn các hạng tử đồng dạng |

Với hiệu, ta thay $b$ bằng $-b$ trong công thức thứ nhất. Vì $(-b)^2 = b^2$ và $2a(-b) = -2ab$,
$$ (a - b)^2 = \left(a + (-b)\right)^2 = a^2 + 2a(-b) + (-b)^2 = a^2 - 2ab + b^2. $$
:::

Chứng minh của công thức thứ hai cho thấy một phương pháp mà ta dùng lặp đi lặp lại. Một công thức với các chữ đúng với mọi số, nên ta có thể đặt một số bất kì, hoặc một biểu thức bất kì, vào vị trí của một chữ.

@fig:sp-square-sum minh họa công thức thứ nhất với $a$ và $b$ dương. Một hình vuông cạnh $a + b$ được chia thành một hình vuông $a^2$, một hình vuông $b^2$ và hai hình chữ nhật $ab$.

::: figure fig:sp-square-sum {fig=s15-sp-square-sum width=0.5}
Một hình vuông cạnh $a + b$. Nó được chia thành một hình vuông có diện tích $a^2$, một hình vuông có diện tích $b^2$, và hai hình chữ nhật có diện tích $ab$ (tô màu). Vậy $(a + b)^2 = a^2 + 2ab + b^2$.
:::

@fig:sp-square-diff minh họa công thức thứ hai với $a > b > 0$. Từ hình vuông $a^2$, ta cắt đi hai dải $a$ nhân $b$. Hai dải chồng lên nhau ở một hình vuông nhỏ $b^2$, nên ta đã cắt nó hai lần, và ta phải trả lại nó một lần.

::: figure fig:sp-square-diff {fig=s15-sp-square-diff width=0.5}
Hình vuông cạnh $a - b$ (tô màu) ở góc của một hình vuông cạnh $a$. Bỏ đi một dải $a$ nhân $b$ ở bên phải và một dải $a$ nhân $b$ ở phía trên. Hai dải chồng lên nhau ở hình vuông nhỏ $b^2$ ở góc, nên $(a - b)^2 = a^2 - 2ab + b^2$.
:::

## Dùng các công thức

Để dùng một công thức, trước hết hãy xác định cái gì đóng vai trò của $a$ và cái gì đóng vai trò của $b$. Sau đó viết mỗi phần của công thức với dấu ngoặc.

::: example ex:sp-square-sum
(a) $(x + 5)^2 = x^2 + 2 \cdot x \cdot 5 + 5^2 = x^2 + 10x + 25$.

(b) $(2x + 3)^2 = (2x)^2 + 2 \cdot 2x \cdot 3 + 3^2 = 4x^2 + 12x + 9$.

(c) $(3x - 2y)^2 = (3x)^2 - 2 \cdot 3x \cdot 2y + (2y)^2 = 9x^2 - 12xy + 4y^2$.

(d) $\left(x - \frac{1}{2}\right)^2 = x^2 - x + \frac{1}{4}$.

(e) $\left(x^2 + 1\right)^2 = x^4 + 2x^2 + 1$.

(f) $\left(1 + \sqrt{2}\right)^2 = 1 + 2\sqrt{2} + 2 = 3 + 2\sqrt{2}$.
:::

::: example ex:sp-square-numbers
Các công thức giúp bình phương các số gần một số tròn.

(a) $102^2 = (100 + 2)^2 = 10000 + 400 + 4 = 10404$.

(b) $99^2 = (100 - 1)^2 = 10000 - 200 + 1 = 9801$.

(c) $4.1^2 = (4 + 0.1)^2 = 16 + 0.8 + 0.01 = 16.81$.

(d) Với một số có chữ số tận cùng là 5, ta viết nó dưới dạng $10n + 5$. Khi đó $(10n + 5)^2 = 100n^2 + 100n + 25 = 100n(n + 1) + 25$. Vậy $35^2$ là $3 \cdot 4 = 12$ trăm và 25, tức là 1225, và $85^2 = 7225$.
:::

::: pitfall pit:sp-square-sum
Lỗi thường gặp nhất trong cuốn sách này là $(a + b)^2 = a^2 + b^2$. Nó quên hạng tử ở giữa $2ab$. Một phép thử bằng số cho thấy ngay lỗi này: $(1 + 1)^2 = 4$, nhưng $1^2 + 1^2 = 2$. Trong @fig:sp-square-sum, hai hình chữ nhật tô màu bị thiếu. Lỗi tương tự xuất hiện dưới các dạng $(x + 3)^2 = x^2 + 9$ và $(x - 3)^2 = x^2 - 9$. Các dạng đúng là $x^2 + 6x + 9$ và $x^2 - 6x + 9$.
:::

Bình phương của một hiệu không phụ thuộc vào thứ tự: $(b - a)^2 = (a - b)^2$, vì $b - a = -(a - b)$, và một số và số đối của nó có cùng bình phương. Ngoài ra $(-a - b)^2 = (a + b)^2$. Vậy $(5 - x)^2 = (x - 5)^2 = x^2 - 10x + 25$.

## Đọc công thức theo chiều ngược lại

Một đa thức có dạng $a^2 + 2ab + b^2$ là một bình phương. Khi đó ta có thể viết nó dưới dạng $(a + b)^2$. Một đa thức như vậy là một đa thức chính phương.

::: example ex:sp-perfect-square
(a) $x^2 + 6x + 9 = x^2 + 2 \cdot x \cdot 3 + 3^2 = (x + 3)^2$.

(b) $4x^2 - 20x + 25 = (2x)^2 - 2 \cdot 2x \cdot 5 + 5^2 = (2x - 5)^2$.

(c) $x^2 + 6x + 10$ không phải là một đa thức chính phương, nhưng nó bằng một bình phương cộng 1: $x^2 + 6x + 10 = (x + 3)^2 + 1$. Vậy giá trị của nó không bao giờ nhỏ hơn 1.
:::

Phần (c) là cái nhìn đầu tiên về phương pháp hoàn thành bình phương, phương pháp của Chương 7. Để thử xem $x^2 + px + q$ có phải là một đa thức chính phương không, hãy so sánh $q$ với $\left(\frac{p}{2}\right)^2$. Với $x^2 + 6x + 9$, một nửa của 6 là 3, và $3^2 = 9$.

## Các bình phương liên tiếp

Công thức giải thích một quy luật của các bình phương. Hiệu của các bình phương liên tiếp là các số lẻ:
$$ 1 - 0 = 1, \quad 4 - 1 = 3, \quad 9 - 4 = 5, \quad 16 - 9 = 7, \quad \ldots $$
Thật vậy, $(n + 1)^2 - n^2 = n^2 + 2n + 1 - n^2 = 2n + 1$. @fig:sp-odd-numbers cho thấy điều tương tự bằng một hình vẽ: để đi từ một hình vuông cạnh $n$ đến một hình vuông cạnh $n + 1$, ta thêm một hàng hình chữ L gồm $n + n + 1 = 2n + 1$ hình vuông nhỏ. Vậy tổng của $n$ số lẻ đầu tiên là một bình phương: $1 + 3 + 5 + \cdots + (2n - 1) = n^2$.

::: figure fig:sp-odd-numbers {fig=s15-sp-odd-numbers width=0.45}
Một hình vuông gồm 5 nhân 5 chấm, được chia thành các lớp hình chữ L gồm 1, 3, 5, 7 và 9 chấm. Mỗi lớp biến một hình vuông cạnh $n$ thành một hình vuông cạnh $n + 1$, và nó có $2n + 1$ chấm. Vậy $1 + 3 + 5 + 7 + 9 = 25 = 5^2$.
:::

::: check chk:sp-square-sum
1. Khai triển $(x + 4)^2$, $(3x - 1)^2$ và $\left(2a + \frac{1}{2}b\right)^2$.
2. Tính nhẩm $201^2$ và $98^2$.
3. $x^2 - 8x + 16$ có phải là một đa thức chính phương không? $x^2 - 8x - 16$ thì sao?
4. Một học sinh viết $(x - 7)^2 = x^2 - 49$. Hãy tìm lỗi bằng $x = 0$.
:::
