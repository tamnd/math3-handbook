---
title: "Các quy tắc cho hàm số ngược"
source: content/S17-functions-and-graphs/06-inverse/05-finv-rules.md
source_hash: "81544ed9"
translator: agent
reviewed_by: ""
---

Hàm số ngược tuân theo một vài quy tắc, giống như các quy tắc cho số nghịch đảo của các số. Trong mục này ta chứng minh chúng bằng cách kiểm tra của @prop:finv-check, và ta gặp những hàm số là hàm số ngược của chính nó.

## Hàm số ngược của hàm số ngược

::: theorem thm:finv-double (Hàm số ngược của hàm số ngược)
Cho $f$ là đơn ánh có tập xác định $A$ và tập giá trị $B$, và $B$ cũng là tập đích của $f$. Khi đó $f^{-1}$ là đơn ánh có tập giá trị $A$, và $(f^{-1})^{-1} = f$.
:::

::: proof
Áp dụng @prop:finv-check cho hàm số $f^{-1}$, có tập xác định $B$ và tập giá trị $A$, và cho ứng viên $g = f$, có tập xác định $A$. Theo @prop:finv-cancel, $f(f^{-1}(y)) = y$ với mọi $y$ thuộc $B$, và $f^{-1}(f(x)) = x$ với mọi $x$ thuộc $A$. Đó là hai điều kiện của @prop:finv-check. Vậy $f^{-1}$ là đơn ánh, và hàm số ngược của nó là $f$.
:::

Theo ngôn ngữ của các cỗ máy: nếu ta chạy ngược cỗ máy chạy ngược, ta được cỗ máy ban đầu. Theo ngôn ngữ của đồ thị: hai lần lấy đối xứng qua cùng một đường thẳng trả lại đồ thị ban đầu.

## Hàm số ngược của một hàm hợp

Hãy đi tất, rồi đi giày. Để làm ngược lại, hãy cởi giày trước, rồi mới cởi tất. Bước cuối cùng được làm ngược lại trước tiên. Điều tương tự đúng với các cỗ máy nối tiếp nhau.

::: theorem thm:finv-composite (Hàm số ngược của một hàm hợp)
Cho $f$ là đơn ánh có tập xác định $A$ và tập giá trị $B$, và cho $g$ là đơn ánh có tập xác định $B$ và tập giá trị $C$. Khi đó $g \circ f$ là đơn ánh có tập xác định $A$ và tập giá trị $C$, và
$$ (g \circ f)^{-1} = f^{-1} \circ g^{-1}. $$
:::

::: proof
Tập xác định của $g \circ f$ là $A$, vì mọi $f(x)$ đều thuộc $B$, tập xác định của $g$. Mọi $z$ thuộc $C$ đều bằng $g(y)$ với một $y$ nào đó thuộc $B$, và $y$ này bằng $f(x)$ với một $x$ nào đó thuộc $A$. Vậy tập giá trị của $g \circ f$ là $C$. Hàm số $h = f^{-1} \circ g^{-1}$ có tập xác định $C$. Theo @thm:fcomp-assoc và @prop:finv-cancel, với mọi $x$ thuộc $A$,
$$ h\big((g \circ f)(x)\big) = f^{-1}\Big(g^{-1}\big(g(f(x))\big)\Big) = f^{-1}\big(f(x)\big) = x, $$
và với mọi $z$ thuộc $C$,
$$ (g \circ f)\big(h(z)\big) = g\Big(f\big(f^{-1}(g^{-1}(z))\big)\Big) = g\big(g^{-1}(z)\big) = z. $$
Theo @prop:finv-check, $g \circ f$ là đơn ánh và hàm số ngược của nó là $h$.
:::

@fig:finv-socks cho thấy hai dãy cỗ máy. Dãy xuôi chạy $f$ rồi đến $g$. Dãy ngược chạy $g^{-1}$ rồi đến $f^{-1}$.

::: figure fig:finv-socks {fig=s17-finv-socks width=1}
Ở trên, dãy $f$ rồi $g$ đưa $x$ tới $z = g(f(x))$. Ở dưới, dãy ngược $g^{-1}$ rồi $f^{-1}$ đưa $z$ trở lại $x$. Cỗ máy chạy sau cùng trong dãy xuôi chạy đầu tiên trong dãy ngược.
:::

::: example ex:finv-linear-rows (Một hàm số bậc nhất là một dãy cỗ máy)
Hàm số $f(x) = 3x - 5$ là dãy “nhân với 3, rồi trừ đi 5”. Theo @thm:finv-composite, hàm số ngược là dãy “cộng thêm 5, rồi chia cho 3”. Vậy $f^{-1}(x) = \frac{x + 5}{3}$. Tổng quát, $ax + b$ với $a \ne 0$ là dãy $m_a$ rồi $s_b$, theo ký hiệu của Chương 5, và hàm số ngược của nó là dãy $s_{-b}$ rồi $m_{1/a}$:
$$ (s_b \circ m_a)^{-1} = m_{1/a} \circ s_{-b}, \qquad \text{tức là,} \qquad (ax + b) \text{ có hàm số ngược } \frac{x - b}{a}. $$
:::

::: example ex:finv-moved (Hàm số ngược của một hàm số đã dịch chuyển)
Cho $f$ là đơn ánh, và cho $g(x) = f(x - h) + k$. Tìm $g^{-1}$.

Theo @prop:fcomp-moves, $g = s_k \circ f \circ s_{-h}$. Hàm số ngược của $s_c$ là $s_{-c}$. Theo @thm:finv-composite, áp dụng hai lần, $g^{-1} = s_h \circ f^{-1} \circ s_{-k}$, tức là
$$ g^{-1}(x) = f^{-1}(x - k) + h. $$
Đồ thị của $g$ là đồ thị của $f$ dịch sang phải $h$ đơn vị và lên trên $k$ đơn vị. Đồ thị của $g^{-1}$ là đồ thị của $f^{-1}$ dịch sang phải $k$ đơn vị và lên trên $h$ đơn vị. Phép đối xứng qua $y = x$ đổi chỗ hai hướng dịch chuyển.
:::

## Những hàm số là hàm số ngược của chính nó

Có những cỗ máy tự làm ngược lại việc của chính mình. Cỗ máy “đổi dấu” đưa 5 tới $-5$ và đưa $-5$ trở lại 5.

::: proposition prop:finv-self (Hàm số tự ngược)
Cho $f$ là một hàm số có tập xác định $A$ sao cho $f(x)$ thuộc $A$ với mọi $x$ thuộc $A$, và $f(f(x)) = x$ với mọi $x$ thuộc $A$. Khi đó $f$ là đơn ánh, tập giá trị của nó là $A$, và $f^{-1} = f$. Đồ thị của nó là ảnh đối xứng của chính nó qua đường thẳng $y = x$.
:::

::: proof
Mọi $x$ thuộc $A$ đều bằng $f(f(x))$, nên nó là một giá trị của $f$. Vì mọi giá trị đều thuộc $A$, tập giá trị của $f$ là $A$. Bây giờ áp dụng @prop:finv-check với $B = A$ và $g = f$: cả hai điều kiện đều nói $f(f(x)) = x$. Vậy $f$ là đơn ánh và $f^{-1} = f$. Câu cuối suy ra từ @thm:finv-mirror.
:::

Các hàm số $x \mapsto -x$, $x \mapsto c - x$ và $x \mapsto \frac1x$ với $x \ne 0$ là hàm số ngược của chính chúng. Hàm số $f(x) = \frac{x + 1}{x - 1}$ với $x \ne 1$, mà bạn đã gặp ở Chương 5, cũng vậy. @fig:finv-self cho thấy hai đồ thị như thế. Mỗi đồ thị đối xứng qua đường thẳng $y = x$.

::: figure fig:finv-self {fig=s17-finv-self width=1}
(a) Đồ thị của $y = \frac1x$ và (b) đồ thị của $y = \frac{x + 1}{x - 1}$. Mỗi đồ thị là ảnh đối xứng của chính nó qua đường thẳng $y = x$ (nét chấm), nên mỗi hàm số là hàm số ngược của chính nó.
:::

::: example ex:finv-self-check (Một hàm số tự làm ngược lại chính nó)
Chứng minh rằng $f(x) = \frac{2x + 5}{x - 2}$ với $x \ne 2$ là hàm số ngược của chính nó.

Trước hết, $f(x) \ne 2$: phương trình $\frac{2x + 5}{x - 2} = 2$ cho $2x + 5 = 2x - 4$, là sai. Vậy $f(x)$ thuộc tập xác định. Khi đó
$$ f(f(x)) = \frac{2 \cdot \frac{2x + 5}{x - 2} + 5}{\frac{2x + 5}{x - 2} - 2} = \frac{2(2x + 5) + 5(x - 2)}{(2x + 5) - 2(x - 2)} = \frac{9x}{9} = x. $$
Ở bước giữa, ta đã nhân cả tử số và mẫu số với $x - 2$. Theo @prop:finv-self, $f^{-1} = f$.
:::

::: pitfall pit:finv-composite-order (Thứ tự của các hàm số ngược)
Hàm số ngược của $g \circ f$ là $f^{-1} \circ g^{-1}$, không phải $g^{-1} \circ f^{-1}$. Với $f(x) = x + 1$ và $g(x) = 2x$, ta được $(g \circ f)(x) = 2x + 2$ có hàm số ngược $\frac x2 - 1$. Dãy đúng $f^{-1} \circ g^{-1}$ cho $\frac x2 - 1$. Dãy sai $g^{-1} \circ f^{-1}$ cho $\frac{x - 1}{2}$, khác nhau tại mọi $x$.
:::

::: check chk:finv-rules
1. Viết $f(x) = \frac{x}{4} + 7$ thành một dãy hai cỗ máy, và tìm $f^{-1}$ từ dãy đảo ngược.
2. Cho $f(x) = x^3$ và $g(x) = 2x - 1$. Tìm $(g \circ f)^{-1}$ và $(f \circ g)^{-1}$.
3. Chứng minh rằng $f(x) = 6 - x$ là hàm số ngược của chính nó. Đồ thị của nó cắt đường thẳng $y = x$ ở đâu?
:::
