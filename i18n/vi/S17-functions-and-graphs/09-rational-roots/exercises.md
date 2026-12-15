---
title: "Bài tập"
source: content/S17-functions-and-graphs/09-rational-roots/exercises.md
source_hash: "274dcc4d"
translator: agent
reviewed_by: ""
---

::: exercise exr:rrt-integer-candidates {level=1}
Liệt kê các số nguyên có thể là nghiệm, rồi tìm tất cả các nghiệm.

(a) $x^3 - 2x^2 - 5x + 6$ (b) $x^3 - x^2 - 4x + 4$
:::

::: exercise exr:rrt-list {level=1}
Liệt kê các nghiệm khả dĩ của mỗi đa thức. Sau đó tìm các nghiệm hữu tỉ, nếu có.

(a) $2x^3 - x + 3$ (b) $3x^2 + 5x - 2$ (c) $4x^3 - 1$
:::

::: exercise exr:rrt-check-root {level=1}
(a) Chứng minh rằng $\frac{2}{3}$ là một nghiệm của $3x^3 - 2x^2 + 3x - 2$, và phân tích đa thức này thành nhân tử.

(b) Giải thích mà không tính toán vì sao $\frac{3}{2}$ không phải là một nghiệm.
:::

::: exercise exr:rrt-factor {level=1}
Phân tích $2x^3 - 3x^2 - 3x + 2$ thành các nhân tử bậc 1 với hệ số nguyên.
:::

::: exercise exr:rrt-no-rational {level=1}
(a) Chứng minh rằng $x^3 + x + 1$ không có nghiệm hữu tỉ.

(b) Chứng minh rằng nó có một nghiệm nằm giữa $-1$ và 0.
:::

::: exercise exr:rrt-sqrt-irrational {level=1}
Chứng minh rằng $\sqrt{5}$ và $\sqrt[3]{3}$ là vô tỉ. Hãy dùng các nghiệm khả dĩ của $x^2 - 5$ và của $x^3 - 3$.
:::

::: exercise exr:rrt-solve-cubic {level=2}
Giải phương trình $2x^3 - 5x^2 - 4x + 3 = 0$.
:::

::: exercise exr:rrt-quartic {level=2}
Tìm tất cả các nghiệm của $x^4 + x^3 - 7x^2 - x + 6$, và phân tích đa thức thành nhân tử.
:::

::: exercise exr:rrt-mixed {level=2}
Tìm tất cả các nghiệm thực của $x^4 - 4x^2 + 3$. Những nghiệm nào là hữu tỉ?
:::

::: exercise exr:rrt-fractions-coeff {level=2}
Tìm các nghiệm của $x^3 + \frac{1}{2}x^2 - \frac{5}{2}x + 1$. Gợi ý: trước hết hãy đổi nó thành một đa thức với hệ số nguyên.
:::

::: exercise exr:rrt-parameter {level=2}
Với những số nguyên $k$ nào thì đa thức $x^3 + kx + 2$ có một nghiệm hữu tỉ? Với mỗi $k$ như vậy, hãy cho biết nghiệm.
:::

::: exercise exr:rrt-depress {level=2}
(a) Thay $x = t - 1$ vào $x^3 + 3x^2 - 2$, và chứng minh rằng bạn được $t^3 - 3t$.

(b) Giải phương trình $x^3 + 3x^2 - 2 = 0$.
:::

::: exercise exr:rrt-irrational-sum {level=2}
(a) Chứng minh rằng $1 + \sqrt{2}$ là một nghiệm của $x^2 - 2x - 1$.

(b) Chứng minh theo hai cách rằng $1 + \sqrt{2}$ là vô tỉ: bằng các nghiệm khả dĩ của đa thức này, và bằng @prop:rrt-sum-rational.
:::

::: exercise exr:rrt-cardano-clean {level=2}
Dùng công thức Cardano cho $t^3 + 9t - 26$. Chứng minh rằng nó cho một số nguyên, và số nguyên này là nghiệm thực duy nhất.
:::

::: exercise exr:rrt-parity {level=3}
Cho $f$ là một đa thức với hệ số nguyên.

(a) Chứng minh rằng $a - b$ là ước của $f(a) - f(b)$ với mọi số nguyên $a$ và $b$. Gợi ý: $a^k - b^k = (a - b)\left(a^{k-1} + a^{k-2}b + \cdots + b^{k-1}\right)$.

(b) Chứng minh: nếu $f(0)$ và $f(1)$ đều lẻ, thì $f$ không có nghiệm nguyên.

(c) Chứng minh rằng $x^5 + 3x + 7$ không có nghiệm nguyên, mà không cần một danh sách các nghiệm khả dĩ.
:::

::: exercise exr:rrt-cardano-sum {level=3}
Chứng minh rằng
$$ \sqrt[3]{2 + \sqrt{5}} + \sqrt[3]{2 - \sqrt{5}} = 1. $$
Gợi ý: hãy tìm một phương trình bậc ba thu gọn nhận số này làm nghiệm.
:::

::: exercise exr:rrt-monic-trick {level=3}
Cho $f(x) = 2x^3 + x^2 + x - 1$.

(a) Đặt $y = 2x$, và chứng minh rằng $4f(x) = y^3 + y^2 + 2y - 4$.

(b) Tìm các nghiệm hữu tỉ của $y^3 + y^2 + 2y - 4$, và từ đó tìm các nghiệm hữu tỉ của $f$.

(c) Giải thích mẹo này biến mọi đa thức với hệ số nguyên thành một đa thức monic như thế nào.
:::

::: exercise exr:rrt-negative-d {level=3}
Cho $f(x) = x^3 - 15x - 4$, như trong @ex:rrt-negative-d.

(a) Tìm cả ba nghiệm của $f$.

(b) Giả sử có một số $i$ với $i^2 = -1$, và ta tính toán với nó theo các quy tắc thông thường. Chứng minh rằng $(2 + i)^3 = 2 + 11i$ và $(2 - i)^3 = 2 - 11i$.

(c) Viết $\sqrt{-121} = 11i$ trong công thức Cardano. Nó cho nghiệm nào của $f$?
:::

::: exercise exr:rrt-sum-sqrt {level=3}
Tìm một đa thức bậc 4 với hệ số nguyên có nghiệm $\sqrt{2} + \sqrt{5}$. Chứng minh rằng $\sqrt{2} + \sqrt{5}$ là vô tỉ.
:::

::: exercise exr:rrt-theodorus {level=4 source=oconnor1999th}
Trong cuộc đối thoại Theaetetus, Plato kể rằng Theodorus xứ Cyrene đã chứng minh căn bậc hai của 3, 5 và cứ thế cho tới 17 là vô tỉ. Theo cách nói thời đó, các độ dài này không thông ước với đơn vị.

(a) Với những số tự nhiên $n$ nào từ 2 đến 17 thì $\sqrt{n}$ là vô tỉ?

(b) Chứng minh câu trả lời của bạn ở (a) bằng @thm:rrt-roots.

(c) Chứng minh rằng $\sqrt{3}$ là vô tỉ mà không dùng định lí về nghiệm hữu tỉ. Hãy dùng một phân số tối giản $\frac{p}{q}$ và @prop:prm-euclid, như trong chứng minh cho $\sqrt{2}$ ở F1.

(d) Vì sao chứng minh ở (c) không dùng được cho $\sqrt{4}$?
:::

## Cùng trao đổi

1. Bạn của bạn nói: “Định lí về nghiệm hữu tỉ cho ta các nghiệm của một đa thức.” Định lí cho ta điều gì, và không cho ta điều gì?
2. Những đa thức nào có danh sách nghiệm khả dĩ ngắn, và những đa thức nào có danh sách dài? Hãy so sánh $x^3 + 5x - 1$ với $12x^3 + 5x - 30$.
3. Hãy so sánh chứng minh rằng $\sqrt{2}$ là vô tỉ trong F1 với chứng minh trong Mục 4. Chứng minh nào dễ thay đổi hơn để dùng cho $\sqrt[3]{7}$?
4. Với một đa thức bậc ba, khi nào việc tìm nghiệm hữu tỉ tốt hơn công thức Cardano, và khi nào công thức tốt hơn?
