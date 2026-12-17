---
title: Các quy tắc của căn bậc hai
source: content/S12-geometry-and-transformations/07-squares-and-roots/04-sqr-rules.md
source_hash: "a3ba8810"
translator: agent
reviewed_by: ""
---

Làm thế nào để tìm $\sqrt{36 \cdot 49}$? Bạn có thể tính $36 \cdot 49 = 1764$ rồi tìm căn của nó. Nhưng có một cách ngắn hơn: $\sqrt{36} \cdot \sqrt{49} = 6 \cdot 7 = 42$, và $42^2 = 1764$. Đây là một trường hợp của một quy tắc chung.

## Căn của một tích

::: theorem thm:sqr-product (Căn của một tích)
Cho $a \ge 0$ và $b \ge 0$. Khi đó $\sqrt{ab} = \sqrt{a} \cdot \sqrt{b}$.
:::

::: proof
Ta dùng @thm:sqr-one-root: ta chỉ ra rằng $\sqrt{a} \cdot \sqrt{b}$ bằng 0 hoặc dương và bình phương của nó bằng $ab$. Cả hai căn đều bằng 0 hoặc dương, nên tích của chúng bằng 0 hoặc dương. Bình phương của tích là
$$
\left(\sqrt{a} \cdot \sqrt{b}\right)^2 = \sqrt{a} \cdot \sqrt{b} \cdot \sqrt{a} \cdot \sqrt{b} = \left(\sqrt{a}\right)^2 \cdot \left(\sqrt{b}\right)^2 = a \cdot b.
$$
Chỉ có một số bằng 0 hoặc dương có bình phương bằng $ab$, và số đó là $\sqrt{ab}$. Vậy $\sqrt{ab} = \sqrt{a} \cdot \sqrt{b}$.
:::

@fig:sqr-product minh họa quy tắc này bằng các viên gạch. Một hình vuông cạnh 6 gồm 3 hàng, mỗi hàng 3 viên gạch, và mỗi viên gạch là một hình vuông cạnh 2. Diện tích là $4 \cdot 9 = 36$, và cạnh là $2 \cdot 3 = 6$. Vậy $\sqrt{4 \cdot 9} = \sqrt{4} \cdot \sqrt{9}$.

::: figure fig:sqr-product {fig=s12-sqr-product width=0.5}
Chín viên gạch có diện tích 4 ghép thành một hình vuông có diện tích $4 \cdot 9 = 36$. Cạnh của nó là $2 \cdot 3 = 6$.
:::

Quy tắc dùng được theo cả hai chiều. Đọc từ trái sang phải, nó tách một căn lớn thành các căn nhỏ. Đọc từ phải sang trái, nó gộp hai căn thành một.

::: example ex:sqr-product (Dùng quy tắc cho một tích)
1. $\sqrt{1600} = \sqrt{16 \cdot 100} = \sqrt{16} \cdot \sqrt{100} = 4 \cdot 10 = 40$.
2. $\sqrt{2} \cdot \sqrt{8} = \sqrt{16} = 4$, dù cả $\sqrt{2}$ lẫn $\sqrt{8}$ đều không phải là số tự nhiên.
3. $\sqrt{50} = \sqrt{25 \cdot 2} = 5\sqrt{2}$. Với $\sqrt{2} \approx 1.414$, ta được $\sqrt{50} \approx 7.07$.
4. $\sqrt{3^4 \cdot 7^2} = \sqrt{3^4} \cdot \sqrt{7^2} = 3^2 \cdot 7 = 63$, vì $\left(3^2\right)^2 = 3^4$.
:::

Trường hợp cuối cho thấy một cách kiểm tra số chính phương. Hãy viết một số tự nhiên thành tích các thừa số nguyên tố. Nếu mỗi thừa số nguyên tố xuất hiện một số chẵn lần thì số đó là số chính phương, và bạn có thể chia đôi mỗi số mũ để tìm căn của nó. Chẳng hạn, $576 = 2^6 \cdot 3^2$, nên $\sqrt{576} = 2^3 \cdot 3 = 24$.

## Căn của một thương

::: proposition prop:sqr-quotient (Căn của một thương)
Cho $a \ge 0$ và $b > 0$. Khi đó $\sqrt{\dfrac{a}{b}} = \dfrac{\sqrt{a}}{\sqrt{b}}$.
:::

::: proof
Số $\frac{\sqrt{a}}{\sqrt{b}}$ bằng 0 hoặc dương, vì $\sqrt{a} \ge 0$ và $\sqrt{b} > 0$. Bình phương của nó là $\frac{\left(\sqrt{a}\right)^2}{\left(\sqrt{b}\right)^2} = \frac{a}{b}$. Theo @thm:sqr-one-root, nó bằng $\sqrt{\frac{a}{b}}$.
:::

Vậy $\sqrt{\frac{9}{25}} = \frac{3}{5}$, và $\sqrt{0.49} = \sqrt{\frac{49}{100}} = \frac{7}{10} = 0.7$.

## Căn của một tổng

Không có quy tắc như vậy cho một tổng. @fig:sqr-sum-not so sánh $\sqrt{9} + \sqrt{16}$ với $\sqrt{9 + 16}$. Các hình vuông có diện tích 9 và 16 đặt cạnh nhau có tổng các cạnh là $3 + 4 = 7$. Một hình vuông có diện tích $9 + 16 = 25$ có cạnh bằng 5. Vậy $\sqrt{9 + 16} = 5$, nhưng $\sqrt{9} + \sqrt{16} = 7$.

::: figure fig:sqr-sum-not {fig=s12-sqr-sum-not width=0.75}
(a) Các hình vuông có diện tích 9 và 16 có cạnh 3 và 4, cộng lại là 7. (b) Hình vuông có diện tích 25 có cạnh 5, nhỏ hơn 7.
:::

::: pitfall pit:sqr-sum (Căn của một tổng)
Căn của một tổng không bằng tổng các căn: $\sqrt{a + b}$ không bằng $\sqrt{a} + \sqrt{b}$. Chỉ một ví dụ là đủ để chỉ ra một quy tắc sai, và $\sqrt{9 + 16} = 5 \ne 7$ là một ví dụ như vậy. Bạn sẽ gặp lại lỗi này ở Chương 9, với các cạnh của một tam giác vuông (@pit:pyth-sum).
:::

## Phương trình x bình phương bằng c

Những số $x$ nào thỏa mãn $x^2 = 4$? Đó là các số 2 và $-2$. @fig:sqr-equation vẽ đồ thị của $y = x^2$ và một đường thẳng ở độ cao $c$. Các nghiệm của $x^2 = c$ là những chỗ đường thẳng gặp đường cong.

::: figure fig:sqr-equation {fig=s12-sqr-equation width=0.9}
(a) Đường thẳng $y = 4$ gặp đường cong hai lần, tại $x = -2$ và $x = 2$. (b) Đường thẳng $y = 0$ chạm vào nó một lần, tại $x = 0$. (c) Đường thẳng $y = -1$ không gặp nó.
:::

::: theorem thm:sqr-equation (Phương trình x bình phương bằng c)
1. Nếu $c > 0$, phương trình $x^2 = c$ có đúng hai nghiệm, $x = \sqrt{c}$ và $x = -\sqrt{c}$.
2. Nếu $c = 0$, nó có đúng một nghiệm, $x = 0$.
3. Nếu $c < 0$, nó vô nghiệm.
:::

::: proof
Cho $c \ge 0$. Nếu $x^2 = c$ thì theo @prop:sqr-root-abs, $|x| = \sqrt{x^2} = \sqrt{c}$. Vậy $x = \sqrt{c}$ hoặc $x = -\sqrt{c}$. Cả hai số đều là nghiệm, vì $\left(\sqrt{c}\right)^2 = c$ và $\left(-\sqrt{c}\right)^2 = c$. Với $c > 0$ chúng khác nhau, vì $\sqrt{c} > 0$. Với $c = 0$ cả hai đều bằng 0. Nếu $c < 0$ thì không có số nào có bình phương bằng $c$, theo @prop:sqr-square-nonneg.
:::

::: example ex:sqr-equation (Giải phương trình có bình phương)
1. $x^2 = 81$ cho $x = 9$ hoặc $x = -9$.
2. $2x^2 = 50$ cho $x^2 = 25$, nên $x = 5$ hoặc $x = -5$.
3. $x^2 + 7 = 3$ cho $x^2 = -4$. Phương trình vô nghiệm.
4. Một viên gạch hình vuông có diện tích $0.09\ \text{m}^2$. Cạnh $s$ của nó thỏa mãn $s^2 = 0.09$, nên $s = 0.3$ hoặc $s = -0.3$. Một cạnh không thể âm, nên cạnh dài $0.3$ m, tức 30 cm.
:::

::: check chk:sqr-rules
1. Tính $\sqrt{25 \cdot 64}$ và $\sqrt{3} \cdot \sqrt{12}$.
2. Tính $\sqrt{\frac{16}{81}}$ và $\sqrt{0.0025}$.
3. $\sqrt{36 + 64} = 6 + 8$ có đúng không? Hãy tính cả hai vế.
4. Giải $x^2 = 121$, $x^2 = 0$ và $3x^2 = -12$.
:::
