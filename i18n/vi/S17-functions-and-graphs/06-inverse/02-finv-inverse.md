---
title: "Hàm số ngược"
source: content/S17-functions-and-graphs/06-inverse/02-finv-inverse.md
source_hash: "6b1bcb0c"
translator: agent
reviewed_by: ""
---

Cho $f$ là đơn ánh. Mỗi đầu ra $y$ của $f$ đến từ đúng một đầu vào $x$. Cỗ máy chạy ngược đưa $y$ tới $x$ này. Trong mục này ta định nghĩa nó, chứng minh hai quy tắc mô tả nó, và học cách tìm công thức của nó.

## Định nghĩa

::: definition def:finv-inverse (Hàm số ngược)
Cho $f$ là một hàm số đơn ánh có tập xác định $A$ và tập giá trị $B$. Hàm số ngược của $f$ là hàm số $f^{-1}$ có tập xác định $B$ sao cho, với mỗi $y$ thuộc $B$, $f^{-1}(y)$ là số $x$ thuộc $A$ mà $f(x) = y$.
:::

Số $x$ trong định nghĩa tồn tại, vì $y$ thuộc tập giá trị của $f$. Nó là duy nhất, vì $f$ là đơn ánh. Vậy $f^{-1}$ là một hàm số. Ta đọc $f^{-1}$ là “$f$ ngược”. **Hàm số ngược** của $f$ đổi vai trò của đầu vào và đầu ra cho nhau:
$$ f^{-1}(y) = x \quad \text{khi và chỉ khi} \quad f(x) = y, $$
với $x$ thuộc $A$ và $y$ thuộc $B$. Vậy tập xác định của $f^{-1}$ là tập giá trị của $f$, và tập giá trị của $f^{-1}$ là tập xác định của $f$. Khi nói về hàm số ngược, ta lấy tập giá trị của mỗi hàm số làm tập đích của nó. Vậy $f$ có tập đích $B$, và $f^{-1}$ có tập đích $A$. Một hàm số không là đơn ánh thì không có hàm số ngược: một đầu ra $y = f(x_1) = f(x_2)$ với $x_1 \ne x_2$ sẽ cần hai giá trị $f^{-1}(y)$.

Với một hàm số trên một tập hữu hạn, ta đảo chiều các mũi tên. @fig:finv-arrows cho thấy một hàm số đơn ánh $f$ trên $\{1, 2, 3, 4\}$ với $f(1) = 3$, $f(2) = 1$, $f(3) = 4$ và $f(4) = 2$. Các mũi tên đảo chiều cho $f^{-1}(3) = 1$, $f^{-1}(1) = 2$, $f^{-1}(4) = 3$ và $f^{-1}(2) = 4$.

::: figure fig:finv-arrows {fig=s17-finv-arrows width=0.8}
(a) Các mũi tên của một hàm số đơn ánh $f$. (b) Chính các mũi tên đó đảo chiều cho $f^{-1}$. (c) Hàm số $g$ đưa 1 và 3 tới cùng một giá trị 2, nên khi đảo chiều các mũi tên thì 2 có hai mũi tên: $g$ không có hàm số ngược.
:::

## Các quy tắc triệt tiêu

Cỗ máy $f^{-1}$ làm ngược lại việc của $f$, và $f$ làm ngược lại việc của $f^{-1}$. Theo ngôn ngữ của Chương 5, cả hai hàm hợp đều là hàm số đồng nhất.

::: proposition prop:finv-cancel (Các quy tắc triệt tiêu)
Cho $f$ là đơn ánh có tập xác định $A$ và tập giá trị $B$. Khi đó

1. $f^{-1}\big(f(x)\big) = x$ với mọi $x$ thuộc $A$;
2. $f\big(f^{-1}(y)\big) = y$ với mọi $y$ thuộc $B$.
:::

::: proof
1. Cho $x$ thuộc $A$, và đặt $y = f(x)$. Khi đó $y$ thuộc $B$, và $x$ là số thuộc $A$ mà $f(x) = y$. Theo @def:finv-inverse, $f^{-1}(y) = x$.
2. Cho $y$ thuộc $B$, và đặt $x = f^{-1}(y)$. Theo @def:finv-inverse, $x$ thuộc $A$ và $f(x) = y$.
:::

Các quy tắc triệt tiêu cũng cho ta biết khi nào một dự đoán về $f^{-1}$ là đúng.

::: proposition prop:finv-check (Một cách kiểm tra hàm số ngược)
Cho $f$ có tập xác định $A$ và tập giá trị $B$, và cho $g$ là một hàm số có tập xác định $B$. Giả sử $g(f(x)) = x$ với mọi $x$ thuộc $A$, và $f(g(y)) = y$ với mọi $y$ thuộc $B$. Khi đó $f$ là đơn ánh và $g = f^{-1}$.
:::

::: proof
Giả sử $f(x_1) = f(x_2)$. Áp dụng $g$ cho cả hai vế: $x_1 = g(f(x_1)) = g(f(x_2)) = x_2$. Vậy $f$ là đơn ánh, và $f^{-1}$ tồn tại với tập xác định $B$. Cho $y$ thuộc $B$, và đặt $x = g(y)$. Vì $y$ thuộc tập giá trị của $f$, ta có $y = f(a)$ với một $a$ nào đó thuộc $A$. Khi đó $x = g(f(a)) = a$, nên $x$ thuộc $A$. Ngoài ra $f(x) = f(g(y)) = y$. Theo @def:finv-inverse, $f^{-1}(y) = x = g(y)$.
:::

## Tìm một công thức

Để tìm một công thức cho $f^{-1}$, ta giải phương trình $y = f(x)$ để tìm $x$. Mỗi bước phải làm ngược lại được, để ta tìm được đúng một $x$ cho mỗi $y$ thuộc tập giá trị. Kết quả là $x = f^{-1}(y)$. Nhiều cuốn sách sau đó đổi tên biến và viết $f^{-1}(x)$, để đầu vào lại được gọi là $x$. Tên của đầu vào không quan trọng, như Chương 5 đã giải thích.

::: example ex:finv-linear (Một hàm số bậc nhất)
Cho $f(x) = 2x + 3$. Giải $y = 2x + 3$: $x = \frac{y - 3}{2}$. Vậy $f^{-1}(y) = \frac{y - 3}{2}$, hay $f^{-1}(x) = \frac{x - 3}{2}$. Kiểm tra bằng @prop:finv-check: $f^{-1}(f(x)) = \frac{(2x + 3) - 3}{2} = x$ và $f(f^{-1}(x)) = 2 \cdot \frac{x - 3}{2} + 3 = x$.
:::

Bể nước ở đầu chương cũng làm việc theo cách như vậy. Từ $V = 200 + 15t$ ta được $t = \frac{V - 200}{15}$. Trong tình huống này, tập xác định của $f$ là khoảng thời gian máy bơm chạy, và tập xác định của $f^{-1}$ là tập các thể tích mà bể đạt tới.

::: example ex:finv-fraction (Một phân thức)
Cho $f(x) = \frac{x + 1}{x - 2}$ với $x \ne 2$. Tìm $f^{-1}$ cùng tập xác định của nó.

Giải $y = \frac{x + 1}{x - 2}$ để tìm $x$. Nhân với $x - 2$: $y(x - 2) = x + 1$, nên $yx - 2y = x + 1$, và $x(y - 1) = 2y + 1$. Với $y \ne 1$ ta được $x = \frac{2y + 1}{y - 1}$. Với $y = 1$ phương trình trở thành $0 = 3$, không có nghiệm. Vậy tập giá trị của $f$ gồm mọi $y \ne 1$, mỗi $y$ trong đó đến từ đúng một $x$, và
$$ f^{-1}(x) = \frac{2x + 1}{x - 1}, \qquad x \ne 1. $$
Kiểm tra: $f^{-1}(f(0)) = f^{-1}\left(-\frac12\right) = \frac{-1 + 1}{-\frac32} = 0$.
:::

Ví dụ này cho thấy một kết quả phụ có ích. Giải $y = f(x)$ để tìm $x$ cũng là tìm tập giá trị của $f$: tập giá trị là tập các $y$ mà với chúng phương trình có nghiệm.

::: example ex:finv-cube-root (Một hàm bậc ba)
Cho $f(x) = x^3 + 1$. Giải $y = x^3 + 1$: $x^3 = y - 1$. Theo @prop:finv-cube, hàm lập phương nhận mỗi giá trị một lần, và số có lập phương bằng $y - 1$ là căn bậc ba $\sqrt[3]{y - 1}$. Vậy $f^{-1}(x) = \sqrt[3]{x - 1}$, với tập xác định $\mathbb{R}$.
:::

::: pitfall pit:finv-reciprocal (Hàm số ngược không phải là số nghịch đảo)
Số $-1$ trong $f^{-1}$ không phải là số mũ của giá trị. Với $f(x) = 2x$, hàm số ngược là $f^{-1}(x) = \frac x2$, nhưng số nghịch đảo là $\frac{1}{f(x)} = \frac{1}{2x}$. Tại $x = 4$, cái thứ nhất bằng 2 và cái thứ hai bằng $\frac18$. Thay vào đó, ký hiệu này hợp với các phép lặp của Chương 5: $f^2 = f \circ f$, và $f^{-1}$ là hàm số làm ngược lại một lần $f$. Ta viết số nghịch đảo là $\frac{1}{f(x)}$ hay $\big(f(x)\big)^{-1}$, có dấu ngoặc.
:::

::: check chk:finv-inverse
1. Tìm hàm số ngược của $f(x) = \frac{x - 4}{3}$, và kiểm tra nó bằng cả hai quy tắc triệt tiêu.
2. Tìm hàm số ngược của $f(x) = \frac{3x}{x + 2}$ với $x \ne -2$, và tập giá trị của $f$.
3. Cho $f$ là đơn ánh với $f(2) = 7$ và $f(5) = -1$. Tìm $f^{-1}(7)$, $f^{-1}(-1)$ và $f\big(f^{-1}(7)\big)$.
:::
