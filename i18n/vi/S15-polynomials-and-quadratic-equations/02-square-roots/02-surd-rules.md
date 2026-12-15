---
title: "Tích và thương của các căn"
source: content/S15-polynomials-and-quadratic-equations/02-square-roots/02-surd-rules.md
source_hash: "590b59f6"
translator: agent
reviewed_by: ""
---

Hãy tính $\sqrt{4} \cdot \sqrt{9}$ và $\sqrt{4 \cdot 9}$. Số thứ nhất là $2 \cdot 3 = 6$, và số thứ hai là $\sqrt{36} = 6$. Chúng bằng nhau. Hãy thử $\sqrt{2} \cdot \sqrt{8}$ trên máy tính: nó cho $1.41421\ldots \times 2.82842\ldots = 4.0000\ldots$, và $\sqrt{16} = 4$. Chúng lại bằng nhau. Mục này chứng minh rằng điều đó luôn xảy ra, và nó đưa ra quy tắc tương tự cho thương.

Mọi chứng minh đều dựa trên một sự kiện. Hai số không âm có cùng bình phương thì bằng nhau.

::: lemma lem:surd-unique (Các bình phương bằng nhau)
Cho $x \ge 0$ và $y \ge 0$ với $x^2 = y^2$. Khi đó $x = y$.
:::

::: proof
Giả sử $x < y$. Khi đó $y > 0$, vì $y > x \ge 0$. Từ $x < y$ ta được $x \cdot x \le x \cdot y < y \cdot y$, nên $x^2 < y^2$. Điều này sai. Tương tự, $y < x$ cho $y^2 < x^2$, điều này cũng sai. Vậy $x = y$.
:::

Bổ đề này cho ta một cách kiểm tra căn bậc hai. Để chứng tỏ một số $x$ bằng $\sqrt{c}$, ta chứng tỏ hai điều: $x \ge 0$, và $x^2 = c$. Khi đó $x$ và $\sqrt{c}$ đều không âm và có cùng bình phương $c$, nên chúng bằng nhau.

## Quy tắc tích

::: proposition prop:surd-product (Căn của một tích)
Cho $a \ge 0$ và $b \ge 0$. Khi đó $\sqrt{a} \cdot \sqrt{b} = \sqrt{ab}$.
:::

::: proof
Ta dùng cách kiểm tra trên với $x = \sqrt{a} \cdot \sqrt{b}$ và $c = ab$.

| Bước | Lí do |
| --- | --- |
| $\sqrt{a} \ge 0$ và $\sqrt{b} \ge 0$ | ý nghĩa của căn, @rem:surd-sqrt |
| $x = \sqrt{a}\sqrt{b} \ge 0$ | tích của hai số không âm |
| $x^2 = \left(\sqrt{a}\right)^2 \left(\sqrt{b}\right)^2$ | lũy thừa của một tích, Chương 1 |
| $x^2 = ab$ | $\left(\sqrt{a}\right)^2 = a$ và $\left(\sqrt{b}\right)^2 = b$ |
| $x = \sqrt{ab}$ | @lem:surd-unique, vì $\sqrt{ab} \ge 0$ và $\left(\sqrt{ab}\right)^2 = ab$ |
:::

@fig:surd-product cho thấy ví dụ $\sqrt{2} \cdot \sqrt{8} = 4$ dưới dạng một diện tích. Một hình chữ nhật có các cạnh $\sqrt{2}$ và $\sqrt{8}$ được vẽ trên một lưới ô vuông. Các cạnh của nó là các đường chéo, và diện tích của nó có thể đếm được từ lưới.

::: figure fig:surd-product {fig=s15-surd-product width=0.85}
(a) Một hình chữ nhật nằm nghiêng trên một lưới các ô vuông đơn vị. Một cạnh đi sang phải 1 và lên trên 1, nên độ dài của nó là $\sqrt{2}$. Cạnh kia đi sang phải 2 và xuống dưới 2, nên độ dài của nó là $\sqrt{8}$. (b) Diện tích của nó: hình vuông 3 nhân 3 bao quanh nó, có diện tích 9, trừ đi bốn tam giác vuông có diện tích $\frac{1}{2}, \frac{1}{2}, 2, 2$. Vậy diện tích là $9 - 5 = 4$, và $\sqrt{2} \cdot \sqrt{8} = 4 = \sqrt{16}$.
:::

::: example ex:surd-product
(a) $\sqrt{3} \cdot \sqrt{12} = \sqrt{36} = 6$.

(b) $\sqrt{5} \cdot \sqrt{7} = \sqrt{35}$.

(c) $\sqrt{2} \cdot \sqrt{3} \cdot \sqrt{6} = \sqrt{6} \cdot \sqrt{6} = 6$.

(d) $\left(2\sqrt{3}\right)\left(5\sqrt{6}\right) = 10\sqrt{18}$. Trong mục sau ta rút gọn $\sqrt{18}$ thành $3\sqrt{2}$, nên tích bằng $30\sqrt{2}$.

(e) $\left(\sqrt{7}\right)^3 = \sqrt{7} \cdot \sqrt{7} \cdot \sqrt{7} = 7\sqrt{7}$.
:::

Quy tắc này cũng đúng khi đọc từ phải sang trái: $\sqrt{ab} = \sqrt{a}\sqrt{b}$. Chiều này tách một căn thành một tích, và đó là bước chính khi rút gọn một căn thức.

::: pitfall pit:surd-negative ($\sqrt{-4} \cdot \sqrt{-9} = \sqrt{36}$ có đúng không?)
Không. Quy tắc chỉ đúng với $a \ge 0$ và $b \ge 0$. Các căn $\sqrt{-4}$ và $\sqrt{-9}$ không có nghĩa trong các số của ta, nên tích của chúng cũng không có nghĩa. Trong S23, căn của các số âm được gán ý nghĩa là các số phức, và ở đó quy tắc này sai: tích bằng $-6$, không phải 6.
:::

## Quy tắc thương

::: proposition prop:surd-quotient (Căn của một thương)
Cho $a \ge 0$ và $b > 0$. Khi đó $\dfrac{\sqrt{a}}{\sqrt{b}} = \sqrt{\dfrac{a}{b}}$.
:::

::: proof
Cho $x = \frac{\sqrt{a}}{\sqrt{b}}$. Vì $b > 0$, ta có $\sqrt{b} > 0$, nên thương tồn tại. Nó không âm, vì là thương của một số không âm cho một số dương. Theo quy tắc lũy thừa của một thương (Chương 1), $x^2 = \frac{\left(\sqrt{a}\right)^2}{\left(\sqrt{b}\right)^2} = \frac{a}{b}$. Theo @lem:surd-unique, $x = \sqrt{\frac{a}{b}}$.
:::

::: example ex:surd-quotient
(a) $\dfrac{\sqrt{75}}{\sqrt{3}} = \sqrt{25} = 5$.

(b) $\sqrt{\dfrac{9}{16}} = \dfrac{\sqrt{9}}{\sqrt{16}} = \dfrac{3}{4}$.

(c) $\sqrt{\dfrac{5}{36}} = \dfrac{\sqrt{5}}{6}$.

(d) $\sqrt{0.0002} = \sqrt{\dfrac{2}{10\,000}} = \dfrac{\sqrt{2}}{100} \approx 0.0141$.
:::

Phần (d) cho thấy một cách dùng quy tắc này: một lũy thừa của mười với số mũ chẵn đi ra khỏi căn thành một lũy thừa của mười với số mũ bằng một nửa. Tương tự, $\sqrt{2\,000\,000} = \sqrt{2 \cdot 10^6} = 10^3\sqrt{2} \approx 1414$.

## Căn của các lũy thừa

Quy tắc tích và các quy tắc tính lũy thừa kết hợp được với nhau. Với $a \ge 0$ và một số tự nhiên $n \ge 1$, số $a^n$ không âm và $\left(a^n\right)^2 = a^{2n}$. Vậy $\sqrt{a^{2n}} = a^n$ theo @lem:surd-unique. Chẳng hạn, $\sqrt{3^4} = 3^2 = 9$ và $\sqrt{x^6} = |x|^3$.

Ví dụ cuối cần đến giá trị tuyệt đối. Nếu $x < 0$ thì $x^3 < 0$, mà một căn thì không bao giờ âm. Với $|x|$ thay cho $x$ thì mọi thứ đều an toàn: $|x|^6 = x^6$ và $|x|^3 \ge 0$. Khi ta biết các chữ biểu thị các số dương, ta có thể bỏ các dấu giá trị tuyệt đối.

::: example ex:surd-letters
Cho $x > 0$ và $y > 0$. Khi đó

(a) $\sqrt{x^3} = \sqrt{x^2 \cdot x} = \sqrt{x^2}\sqrt{x} = x\sqrt{x}$;

(b) $\sqrt{18x^2y^5} = \sqrt{9x^2y^4} \cdot \sqrt{2y} = 3xy^2\sqrt{2y}$;

(c) $\dfrac{\sqrt{12x^5}}{\sqrt{3x}} = \sqrt{\dfrac{12x^5}{3x}} = \sqrt{4x^4} = 2x^2$.
:::

::: pitfall pit:surd-cancel (Có thể giản ước bên trong và bên ngoài căn không?)
Không. Trong $\frac{\sqrt{12}}{3}$ ta không thể giản ước 3 với 12, vì 12 nằm dưới dấu căn còn 3 thì không. Trước hết hãy đưa cả hai số về cùng một phía của dấu căn: $\frac{\sqrt{12}}{3} = \frac{2\sqrt{3}}{3}$, hay $\frac{\sqrt{12}}{3} = \frac{\sqrt{12}}{\sqrt{9}} = \sqrt{\frac{4}{3}}$. Cả hai đều đúng, và không cái nào bằng $\sqrt{4} = 2$.
:::

::: check chk:surd-rules
1. Tính $\sqrt{2} \cdot \sqrt{32}$, $\sqrt{6} \cdot \sqrt{15} \cdot \sqrt{10}$ và $\dfrac{\sqrt{98}}{\sqrt{2}}$.
2. Viết $\sqrt{\dfrac{7}{25}}$ và $\sqrt{0.03}$ với một số tự nhiên dưới dấu căn.
3. Cho $x > 0$. Rút gọn $\sqrt{25x^8}$ và $\sqrt{x^5}$.
4. Vì sao $\sqrt{-2} \cdot \sqrt{-8} = 4$ không phải là một cách dùng đúng của quy tắc tích?
:::
