---
title: Bài tập
source: content/N1-calculus/05-continuity/exercises.md
source_hash: "4121214c"
translator: agent
reviewed_by: ""
---

::: exercise exr:cont-linear-limits {level=1}
Chứng minh từ @def:function-limit rằng $\lim_{x \to 2} (3x - 1) = 5$ và $\lim_{x \to -1} (4 - 2x) = 6$. Với mỗi giới hạn, hãy cho một $\delta$ thỏa mãn với $\varepsilon = 0.01$.
:::

::: exercise exr:cont-quadratic-limit {level=1}
Chứng minh từ @def:function-limit rằng $\lim_{x \to 3} x^2 = 9$. Trước hết hãy giới hạn ở $|x - 3| < 1$ và chặn $|x + 3|$. Hãy cho một $\delta$ thỏa mãn với $\varepsilon = 0.1$, và kiểm tra nó tại hai điểm $x = 3 \pm \delta$.
:::

::: exercise exr:cont-rational-limit {level=1}
Chứng minh từ @def:function-limit rằng $\lim_{x \to 1} \dfrac{1}{x + 1} = \dfrac12$ và $\lim_{x \to 2} \dfrac{x^2 - 4}{x - 2} = 4$.
:::

::: exercise exr:cont-one-sided-compute {level=1}
Tìm cả hai giới hạn một phía tại điểm đã cho, và xác định xem giới hạn có tồn tại không.

1. $f(x) = \dfrac{|x|}{x}$ tại $0$.
2. $f(x) = \lfloor x \rfloor$ tại $2$, và tại $2.5$.
3. $f(x) = \dfrac{x^2 + x}{|x|}$ tại $0$.
4. $f(x) = \sqrt{x - 1}$ tại $1$, với miền xác định $[1, \infty)$.
:::

::: exercise exr:cont-infinity-compute {level=1}
Chứng minh từ @def:limit-at-infinity rằng $\lim_{x \to \infty} \dfrac{3x + 2}{x - 1} = 3$, và cho một $M$ thỏa mãn với $\varepsilon = 0.01$. Sau đó tìm $\lim_{x \to \infty} \dfrac{x^2}{x^2 + 1}$ và $\lim_{x \to -\infty} \dfrac{x^3 + 1}{2x^3 - x}$ bằng các quy tắc của @sec:cont-limit-algebra.
:::

::: exercise exr:cont-classify-ex {level=1}
Với mỗi hàm sau, tìm các điểm mà hàm gián đoạn và phân loại mỗi điểm gián đoạn là bước nhảy, bỏ được hay cốt yếu.

1. $f(x) = x - \lfloor x \rfloor$.
2. $f(x) = \dfrac{x^2 - 9}{x - 3}$ với $x \ne 3$, và $f(3) = 0$.
3. $f(x) = \dfrac{1}{x - 1}$ với $x \ne 1$, và $f(1) = 0$.
4. $f(x) = x^2$ với $x \le 1$ và $f(x) = 2x - 1$ với $x > 1$.
:::

::: exercise exr:cont-one-point {level=2}
Cho $f(x) = x$ với $x$ hữu tỉ và $f(x) = 0$ với $x$ vô tỉ. Chứng minh rằng $f$ liên tục tại 0 và gián đoạn tại mọi $a \ne 0$. Sau đó hãy cho một hàm liên tục tại đúng hai điểm 1 và 2.
:::

::: exercise exr:cont-sequential-infinity {level=2}
Phát biểu một tiêu chuẩn dãy cho giới hạn tại vô cùng: $\lim_{x \to \infty} f(x) = L$ khi và chỉ khi $f(x_n) \to L$ với mọi dãy $(x_n)$ trong miền xác định mà $x_n \to \infty$. Chứng minh cả hai chiều, theo cách chứng minh @thm:sequential-criterion. Chiều thứ hai chọn các điểm $x_n$ ở đâu?
:::

::: exercise exr:cont-max-min {level=2}
Cho $f$ và $g$ liên tục tại $a$. Chứng minh rằng $\max(f, g)$ và $\min(f, g)$ liên tục tại $a$. Hãy dùng đẳng thức $\max(u, v) = \tfrac12\big(u + v + |u - v|\big)$ và tìm đẳng thức tương tự cho $\min$.
:::

::: exercise exr:cont-cancellation {level=2 compute=true}
Viết một chương trình ngắn in ra $(\sqrt{1 + x} - 1)/x$ và $1/(\sqrt{1 + x} + 1)$ trong `float64` với $x = 10^{-k}$, $k = 1, \dots, 17$.

1. Với những $k$ nào, công thức thứ nhất trùng với $\tfrac12$ đến 6 chữ số? Với những $k$ nào, nó cho 0?
2. Giải thích sự thất bại của công thức thứ nhất bằng độ lớn của khoảng cách giữa các số `float64` gần 1, vào khoảng $2.2 \times 10^{-16}$.
3. Chứng minh rằng cả hai công thức có giới hạn $\tfrac12$ khi $x \to 0$, và giải thích vì sao công thức thứ hai là chương trình tốt hơn.
:::

::: exercise exr:cont-lipschitz {level=2}
Một hàm $f$ trên $D$ là Lipschitz với hằng số $K$ nếu $|f(x) - f(y)| \le K|x - y|$ với mọi $x, y \in D$. Chứng minh rằng một hàm như vậy liên tục tại mọi điểm của $D$, với một $\delta$ chỉ phụ thuộc vào $\varepsilon$. Chứng minh rằng $|x|$, $\sqrt{x^2 + 1}$ và $1/x$ trên $[1, \infty)$ là Lipschitz, và tìm một hằng số cho mỗi hàm.
:::

::: exercise exr:cont-limit-composition {level=2}
Cho $\lim_{x \to a} g(x) = b$, và cho $f$ liên tục tại $b$. Chứng minh rằng $\lim_{x \to a} f(g(x)) = f(b)$. Dùng kết quả này để tìm $\lim_{x \to 0} \sqrt{4 + x^2}$ và $\lim_{x \to \infty} \sqrt{\dfrac{9x + 1}{x + 2}}$. Giải thích vì sao @pit:cont-limit-of-composition không mâu thuẫn với kết quả này.
:::

::: exercise exr:cont-monotone-jumps {level=3}
Cho $f$ tăng trên $[a, b]$.

1. Cho $a < c_1 < c_2 < \dots < c_k < b$ là các điểm mà tại đó $f$ có các bước nhảy $j_1, \dots, j_k$. Chứng minh rằng $j_1 + \dots + j_k \le f(b) - f(a)$.
2. Suy ra rằng với mỗi $n \ge 1$, có nhiều nhất $n\big(f(b) - f(a)\big)$ bước nhảy trong $(a, b)$ lớn hơn $1/n$.
3. Dùng phần 2 để đưa ra một chứng minh thứ hai cho @prop:monotone-discontinuities-countable, chứng minh này liệt kê các điểm gián đoạn thay vì ánh xạ chúng vào $\mathbb{Q}$.
:::

::: exercise exr:cont-additive {level=3}
Cho $f : \mathbb{R} \to \mathbb{R}$ liên tục với $f(x + y) = f(x) + f(y)$ với mọi $x$ và $y$, và đặt $c = f(1)$.

1. Chứng minh rằng $f(0) = 0$, $f(-x) = -f(x)$, và $f(nx) = n f(x)$ với mọi số nguyên $n$.
2. Chứng minh rằng $f(p/q) = c\,p/q$ với mọi số hữu tỉ $p/q$.
3. Dùng tính liên tục và @thm:reals-rationals-dense để chứng minh rằng $f(x) = cx$ với mọi $x$.
:::

::: exercise exr:cont-jumps-at-rationals {level=3}
Liệt kê các số hữu tỉ thành $r_1, r_2, r_3, \dots$ (chúng đếm được theo Chương 10 của F1), và đặt
$$ f(x) = \sum_{n \,:\, r_n < x} \frac{1}{2^n} , $$
tổng của $2^{-n}$ trên các $n$ mà $r_n < x$. Dùng Chương 4 để chỉ ra rằng chuỗi hội tụ với mọi $x$. Chứng minh rằng $f$ tăng, có một bước nhảy bằng $2^{-n}$ tại $r_n$, và liên tục tại mọi số vô tỉ.
:::

::: exercise exr:cont-doubling {level=3}
Cho $f : \mathbb{R} \to \mathbb{R}$ liên tục với $f(2x) = f(x)$ với mọi $x$. Chứng minh rằng $f$ là hàm hằng. Kết quả có còn đúng khi không có tính liên tục không?
:::

::: exercise exr:cont-thomae-volterra {level=4 source=abbott2015}
Chứng minh rằng không có hàm $f : \mathbb{R} \to \mathbb{R}$ nào liên tục tại mọi số hữu tỉ và gián đoạn tại mọi số vô tỉ. Hàm Thomae (@prop:cont-thomae) cho thấy trường hợp ngược lại là có thể. Hãy làm theo các bước sau.

1. Với $n \ge 1$, gọi một điểm $x$ là tốt với $n$ nếu có một khoảng mở quanh $x$ mà trên đó hai giá trị bất kỳ của $f$ khác nhau ít hơn $1/n$. Chứng minh rằng $f$ liên tục tại $x$ khi và chỉ khi $x$ tốt với mọi $n$.
2. Chứng minh rằng các điểm tốt với $n$ lập thành một tập $G_n$ có tính chất sau: mỗi điểm của $G_n$ nằm trong một khoảng mở chứa trong $G_n$.
3. Giả sử $f$ liên tục đúng tại các số hữu tỉ. Liệt kê các số hữu tỉ thành $r_1, r_2, \dots$ và dựng các khoảng đóng $I_1 \supseteq I_2 \supseteq \dots$ với $I_n \subseteq G_n$ và $r_n \notin I_n$. Dùng @prop:reals-nested-intervals để tìm một điểm thuộc tất cả các khoảng đó, và đi đến một mâu thuẫn.
:::

## Cùng trao đổi

- Ở phổ thông, ta tìm giới hạn bằng cách thay $x = a$. Hãy thảo luận với bạn học khi nào cách này cho đáp số đúng, và cho một ví dụ mà nó cho đáp số sai, và một ví dụ mà nó không cho đáp số nào.
- Định nghĩa giới hạn có dạng “với mỗi $\varepsilon$ có một $\delta$”. Hãy thảo luận điều gì thay đổi nếu đảo thứ tự thành “có một $\delta$ sao cho với mỗi $\varepsilon$”. Những hàm nào thỏa mãn khẳng định đã đảo thứ tự?
- Đồ thị của một hàm liên tục có luôn vẽ được mà không nhấc bút không? Hãy thảo luận với @fig:cont-thomae và với $1/x$.
- Hãy giải thích cho một người bạn, bằng @fig:cont-epsilon-delta, các số $\varepsilon$ và $\delta$ có nghĩa là gì, và vì sao một $\varepsilon$ nhỏ hơn cần một $\delta$ nhỏ hơn.
- Một đề tài nhỏ: với $f(x) = x^2$ tại $a = 1$, $\delta$ lớn nhất thỏa mãn với $\varepsilon < 1$ là khoảng cách từ 1 đến nghiệm gần hơn trong hai nghiệm của $x^2 = 1 \pm \varepsilon$. Hãy viết một chương trình in ra $\delta$ này và $\delta = \min(1, \varepsilon/3)$ của @ex:cont-limit-proofs với $\varepsilon = 0.5, 0.1, 0.01, 0.001$. Tìm giới hạn của tỉ số giữa chúng khi $\varepsilon \to 0$, và giải thích nó bằng hệ số góc của đồ thị tại 1.
