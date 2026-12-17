---
title: Bình phương
source: content/S12-geometry-and-transformations/07-squares-and-roots/01-sqr-squares.md
source_hash: "d40648b5"
translator: agent
reviewed_by: ""
---

Bình phương của một số $x$ là $x^2 = x \cdot x$, lũy thừa của $x$ với số mũ 2. Tên gọi này đến từ hình học. Một hình vuông có cạnh $s$ có diện tích $s \cdot s = s^2$. @fig:sqr-area vẽ các hình vuông có cạnh từ 1 đến 5, được chia thành các ô vuông đơn vị. Một hình vuông cạnh 4 gồm 4 hàng, mỗi hàng 4 ô vuông đơn vị, nên diện tích của nó là $4^2 = 16$.

::: figure fig:sqr-area {fig=s12-sqr-area width=0.85}
Các hình vuông có cạnh 1, 2, 3, 4 và 5. Một hình vuông cạnh $n$ gồm $n$ hàng, mỗi hàng $n$ ô vuông đơn vị, nên diện tích của nó là $n^2$.
:::

Bình phương của các số tự nhiên là các số chính phương $0, 1, 4, 9, 16, 25, 36$ và cứ thế tiếp tục. Bạn dùng chúng trong mọi mục của chương này, nên thuộc chúng sẽ có ích. Bảng dưới đây cho các bình phương từ $11^2$ đến $20^2$.

| $n$ | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $n^2$ | 121 | 144 | 169 | 196 | 225 | 256 | 289 | 324 | 361 | 400 |

Hai sự kiện giúp kéo dài bảng mà không tốn công. Thứ nhất, $(10n)^2 = 100\, n^2$, nên $30^2 = 900$ và $120^2 = 14\,400$. Thứ hai, $\left(\frac{n}{10}\right)^2 = \frac{n^2}{100}$, nên $1.3^2 = 1.69$ và $0.7^2 = 0.49$. Khi một số có thêm một chữ số 0, bình phương của nó có thêm hai chữ số 0.

## Bình phương của số âm

Một số âm cũng có bình phương. Theo quy tắc dấu, tích của hai số âm là một số dương, nên $(-3)^2 = (-3) \cdot (-3) = 9$. Hãy cẩn thận với dấu ngoặc: $-3^2$ nghĩa là $-(3^2) = -9$, vì lũy thừa được thực hiện trước dấu trừ.

::: proposition prop:sqr-square-nonneg (Không có bình phương nào âm)
Với mọi số $x$, $x^2 \ge 0$. Hơn nữa $x^2 = 0$ chỉ khi $x = 0$.
:::

::: proof
Nếu $x > 0$ thì $x \cdot x$ là tích của hai số dương, nên nó dương. Nếu $x < 0$ thì $x \cdot x$ là tích của hai số âm, nên nó cũng dương. Nếu $x = 0$ thì $x^2 = 0 \cdot 0 = 0$.
:::

Một số và số đối của nó có cùng bình phương, vì $(-x)^2 = (-x) \cdot (-x) = x \cdot x = x^2$. @fig:sqr-negative vẽ phép bình phương thành các mũi tên từ trục số này sang trục số kia. Các mũi tên từ $-3$ và từ $3$ kết thúc tại cùng một điểm, 9.

::: figure fig:sqr-negative {fig=s12-sqr-negative width=0.85}
Mỗi số $x$ trên trục trên đi đến bình phương $x^2$ của nó trên trục dưới. Các mũi tên từ $-3$ và $3$ kết thúc tại 9, và các mũi tên từ $-2$ và $2$ kết thúc tại 4. Không có mũi tên nào kết thúc bên trái 0.
:::

## Bình phương của phân số và số thập phân

Để bình phương một phân số, ta bình phương tử và mẫu: $\left(\frac{p}{q}\right)^2 = \frac{p}{q} \cdot \frac{p}{q} = \frac{p^2}{q^2}$. @fig:sqr-fraction minh họa điều này bằng diện tích. Trong (a), một hình vuông đơn vị được chia thành 3 hàng, mỗi hàng 3 phần bằng nhau. Hình vuông có cạnh $\frac{2}{3}$ phủ 2 hàng, mỗi hàng 2 phần, tức 4 trong 9 phần. Vậy $\left(\frac{2}{3}\right)^2 = \frac{4}{9}$.

::: figure fig:sqr-fraction {fig=s12-sqr-fraction width=0.7}
(a) Hình vuông cạnh $\frac{2}{3}$ phủ 4 trong 9 phần của hình vuông đơn vị. (b) Hình vuông cạnh $0.3$ phủ 9 trong 100 phần của hình vuông đơn vị.
:::

Một số thập phân là một phân số có mẫu 10, 100 hoặc 1000. Trong @fig:sqr-fraction (b), cạnh là $0.3 = \frac{3}{10}$, nên diện tích là $\frac{9}{100} = 0.09$. Bình phương có số chữ số thập phân gấp đôi số đã cho.

::: example ex:sqr-squares (Bình phương của phân số và số thập phân)
$$
\left(\frac{3}{4}\right)^2 = \frac{9}{16}, \qquad \left(-\frac{5}{2}\right)^2 = \frac{25}{4}, \qquad 0.4^2 = 0.16, \qquad 1.2^2 = 1.44, \qquad 0.05^2 = 0.0025.
$$
:::

::: pitfall pit:sqr-decimal (Bình phương của 0.3 không phải là 0.9)
Người học hay viết $0.3^2 = 0.9$. Nhưng $0.9$ là $3 \cdot 0.3$, không phải $0.3 \cdot 0.3$. @fig:sqr-fraction (b) cho thấy hình vuông cạnh $0.3$ chỉ phủ 9 phần nhỏ trong 100 phần. Với một số nằm giữa 0 và 1, bình phương nhỏ hơn chính số đó.
:::

Câu cuối của lưu ý trên đúng với mọi số $x$ thỏa mãn $0 < x < 1$. Nhân cả hai vế của $x < 1$ với số dương $x$. Ta được $x \cdot x < x \cdot 1$, tức là $x^2 < x$. Với $x > 1$, cùng bước đó cho $x^2 > x$.

## Số lớn hơn có bình phương lớn hơn

Với các số bằng 0 hoặc dương, thứ tự của các bình phương giống thứ tự của các số. Sự kiện này là nền tảng của cả chương.

::: proposition prop:sqr-order (Bình phương giữ nguyên thứ tự)
Cho $0 \le x < y$. Khi đó $x^2 < y^2$.
:::

@fig:sqr-bigger cho thấy lý do. Hình vuông cạnh $y$ chứa hình vuông cạnh $x$, và còn thừa ra một dải. Dải đó có diện tích lớn hơn 0. Chứng minh nói lại điều này bằng các con số.

::: figure fig:sqr-bigger {fig=s12-sqr-bigger width=0.4}
Hình vuông cạnh $y$ gồm hình vuông cạnh $x$ và một dải, nên $y^2$ lớn hơn $x^2$.
:::

::: proof
Nhân cả hai vế của $x < y$ với số $x \ge 0$. Ta được $x \cdot x \le x \cdot y$. Dấu ở đây là $\le$ chứ không phải $<$, vì $x$ có thể bằng 0. Tiếp theo, $y > 0$, vì $y > x \ge 0$. Nhân cả hai vế của $x < y$ với $y$. Ta được $x \cdot y < y \cdot y$. Ghép hai kết quả lại:
$$
x^2 = x \cdot x \le x \cdot y < y \cdot y = y^2.
$$
Vậy $x^2 < y^2$.
:::

Điều kiện $0 \le x$ là cần thiết. Với $x = -5$ và $y = 2$, ta có $x < y$, nhưng $x^2 = 25$ lại lớn hơn $y^2 = 4$.

::: check chk:sqr-squares
1. Tính $(-6)^2$, $-6^2$, $\left(\frac{2}{5}\right)^2$ và $0.6^2$.
2. Hai số nào có bình phương bằng 64?
3. $0.1^2$ lớn hơn hay nhỏ hơn $0.1$? Hãy giải thích mà không dùng máy tính.
4. Không cần tính, hãy cho biết số nào lớn hơn: $3.9^2$ hay $4.1^2$. Bạn đã dùng kết quả nào của mục này?
:::
