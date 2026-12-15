---
title: Bài tập
source: content/N1-calculus/06-intervals/exercises.md
source_hash: "7511e6bb"
translator: agent
reviewed_by: ""
---

::: exercise exr:int-roots-intervals {level=1}
Chứng minh rằng mỗi phương trình sau có một nghiệm trong khoảng đã cho.

1. $x^3 + x - 1 = 0$ trong $[0, 1]$. Định vị nghiệm trong một khoảng có độ dài $\tfrac14$.
2. $x^4 = x + 1$ trong $[1, 2]$.
3. $x^2 = \sqrt{x + 1}$ trong $[1, 2]$.
:::

::: exercise exr:int-bisection-steps {level=1}
1. Theo @eq:int-bisection-steps, cần bao nhiêu bước chia đôi trên $[0, 1]$ với $\tau = 10^{-6}$? Với $\tau = 10^{-12}$?
2. Thực hiện bằng tay bốn bước của @alg:bisection cho $x^2 - 3$ trên $[1, 2]$. Các khoảng tiến dần tới số nào?
:::

::: exercise exr:int-fixed-check {level=1}
Với mỗi ánh xạ sau, xác định xem @prop:fixed-point-interval có áp dụng được không, và tìm tất cả các điểm bất động.

1. $f(x) = x^2/2 + \tfrac14$ trên $[0, 1]$.
2. $f(x) = 1 - x$ trên $[0, 1]$.
3. $f(x) = x^2 + \tfrac12$ trên $[0, 1]$.
4. $f(x) = \sqrt x$ trên $[0, 1]$.
:::

::: exercise exr:int-evt-which {level=1}
Xác định xem mỗi hàm sau có đạt giá trị lớn nhất và giá trị nhỏ nhất trên tập đã cho không, và tìm chúng khi chúng tồn tại. Khi một giá trị không tồn tại, hãy chỉ ra giả thiết nào của @thm:extreme-value không thỏa mãn.

1. $1 - |x|$ trên $[-2, 1]$.
2. $x/(1 + x^2)$ trên $[0, \infty)$. Dùng $1 + x^2 \ge 2x$.
3. $x - \lfloor x \rfloor$ trên $[0, 2]$.
4. $1/x$ trên $[1, \infty)$.
:::

::: exercise exr:int-odd-degree-bound {level=1}
Cho $p(x) = 2x^3 - 7x + 30$. Tính số $M$ trong chứng minh của @prop:odd-degree-root, và kiểm tra dấu của $p(M)$ và $p(-M)$. Sau đó tìm một khoảng giữa hai số nguyên liên tiếp có chứa một nghiệm. Giải thích vì sao chứng minh không dùng được cho $x^2 + 1$.
:::

::: exercise exr:int-onto-coincidence {level=2}
Cho $f, g : [0, 1] \to [0, 1]$ liên tục, và cho $g$ là toàn ánh: mỗi $y \in [0, 1]$ là một giá trị của $g$. Chứng minh rằng $f(c) = g(c)$ với một $c \in [0, 1]$ nào đó. Cho một ví dụ chứng tỏ kết luận có thể sai khi $g$ không phải là toàn ánh.
:::

::: exercise exr:int-sqrt-uniform {level=2}
1. Chứng minh rằng $|\sqrt x - \sqrt y| \le \sqrt{|x - y|}$ với mọi $x, y \ge 0$.
2. Suy ra rằng $\sqrt x$ liên tục đều trên $[0, \infty)$, với $\delta = \varepsilon^2$.
3. Chứng minh rằng không có số $K$ nào thỏa mãn $|\sqrt x - \sqrt y| \le K|x - y|$ với mọi $x, y \in [0, 1]$.
:::

::: exercise exr:int-bisection-cubic {level=2 compute=true}
Chạy phương pháp chia đôi cho $f(x) = x^3 - x - 1$ trên $[1, 2]$ với $\tau = 10^{-10}$, bằng hàm `FindRoot` của @sec:int-ivt hoặc bằng chương trình của riêng bạn.

1. Dự đoán số bước bằng @eq:int-bisection-steps, và so sánh với kết quả của chương trình.
2. Cho biết khoảng cuối cùng và trung điểm của nó, và phát biểu chặn đã được chứng minh cho sai số của trung điểm.
3. Chứng minh rằng $f(x) < 0$ với $x < 1$ và $f$ tăng ngặt trên $[1, \infty)$. Suy ra rằng chương trình đã tìm được nghiệm thực duy nhất.
4. Giải thích vì sao chương trình không thể đạt $\tau = 10^{-17}$. Khoảng cách giữa các số `float64` nằm giữa 1 và 2 là $2^{-52} \approx 2.2 \times 10^{-16}$.
:::

::: exercise exr:int-uniform-sequences {level=2}
Xác định xem mỗi hàm sau có liên tục đều trên tập đã cho không. Cho một $\delta$ ứng với mỗi $\varepsilon$, hoặc hai dãy như trong @prop:int-not-uniform.

1. $x^3$ trên $[-2, 2]$.
2. $1/x^2$ trên $(0, 1]$.
3. $x/(1 + x)$ trên $[0, \infty)$.
4. $1/(1 + x^2)$ trên $\mathbb{R}$.
:::

::: exercise exr:int-images {level=2}
1. Tìm một hàm liên tục trên $(0, 1)$ có ảnh là $[0, 1]$, và một hàm có ảnh là $(0, 1]$.
2. Tìm một hàm liên tục trên $(0, 1)$ có ảnh là $\mathbb{R}$.
3. Giải thích vì sao không có hàm liên tục nào trên $[0, 1]$ có ảnh là $(0, 1)$ hoặc là $\mathbb{R}$.
:::

::: exercise exr:int-uniform-pieces {level=2}
1. Cho $f$ liên tục đều trên $[a, b]$ và trên $[b, c]$. Chứng minh rằng $f$ liên tục đều trên $[a, c]$.
2. Cho $f$ liên tục trên $[0, \infty)$ và liên tục đều trên $[1, \infty)$. Chứng minh rằng $f$ liên tục đều trên $[0, \infty)$.
3. Dùng phần 2 để đưa ra một chứng minh thứ hai cho việc $\sqrt x$ liên tục đều trên $[0, \infty)$.
:::

::: exercise exr:int-injective-path {level=3}
Bài tập này cho một chứng minh thứ hai của @prop:int-injective-monotone. Cho $f$ liên tục và đơn ánh trên một khoảng $I$, và cho $x < x'$ và $y < y'$ là các điểm của $I$. Với $t \in [0, 1]$, đặt
$$ g(t) = f\big((1 - t)x' + t y'\big) - f\big((1 - t)x + t y\big) . $$

1. Chứng minh rằng $g$ liên tục trên $[0, 1]$ và không bao giờ bằng 0.
2. Suy ra rằng $f(x') - f(x)$ và $f(y') - f(y)$ cùng dấu.
3. Kết luận rằng $f$ đơn điệu ngặt.
:::

::: exercise exr:int-exactly-twice {level=3}
Chứng minh rằng không có hàm liên tục $f : \mathbb{R} \to \mathbb{R}$ nào nhận mỗi giá trị thực đúng hai lần. Có hàm liên tục nào nhận mỗi giá trị đúng ba lần không?
:::

::: exercise exr:int-periodic {level=3}
Cho $f : \mathbb{R} \to \mathbb{R}$ liên tục với $f(x + 1) = f(x)$ với mọi $x$. Chứng minh rằng $f$ bị chặn, đạt giá trị lớn nhất và giá trị nhỏ nhất trên $\mathbb{R}$, và liên tục đều trên $\mathbb{R}$.
:::

::: exercise exr:int-monotone-ivp {level=3}
Cho $f$ tăng trên một khoảng $I$, và cho ảnh $f(I)$ của nó là một khoảng. Chứng minh rằng $f$ liên tục trên $I$. Sau đó dùng điều này để đưa ra một chứng minh thứ hai cho tính liên tục của hàm ngược trong @thm:continuous-inverse.
:::

::: exercise exr:int-uc-extension {level=3}
Cho $f$ liên tục đều trên một khoảng mở bị chặn $(a, b)$.

1. Cho $x_n \to a$ với $x_n \in (a, b)$. Chứng minh rằng $(f(x_n))$ là một dãy Cauchy, do đó nó hội tụ theo @thm:cauchy-criterion.
2. Chứng minh rằng giới hạn là như nhau với mọi dãy như vậy, do đó $\lim_{x \to a^+} f(x)$ tồn tại. Suy ra rằng $f$ mở rộng được thành một hàm liên tục trên $[a, b]$.
3. Suy ra rằng một hàm liên tục trên $(a, b)$ liên tục đều khi và chỉ khi nó mở rộng được thành một hàm liên tục trên $[a, b]$. Dùng điều này để chứng tỏ lại rằng $1/x$ không liên tục đều trên $(0, 1)$.
:::

::: exercise exr:int-universal-chord {level=4 source=levy1934}
Cho $f$ liên tục trên $[0, 1]$ với $f(0) = f(1)$.

1. Chứng minh rằng với mỗi $n \ge 1$ có một $x \in [0, 1 - \tfrac1n]$ với $f(x + \tfrac1n) = f(x)$.
2. Cho $0 < h < 1$, trong đó $h$ không có dạng $1/n$. Với hàm $\sin$ của Chương 16, đặt $f(x) = \sin^2(\pi x/h) - x \sin^2(\pi/h)$. Chứng minh rằng $f(0) = f(1) = 0$, nhưng $f(x + h) \ne f(x)$ với mọi $x \in [0, 1 - h]$.
:::

## Cùng trao đổi

- Một người đi bộ leo lên núi theo một con đường mòn, từ 6 giờ sáng đến 6 giờ tối. Hôm sau, cô ấy đi xuống theo đúng con đường đó trong cùng khung giờ, với một tốc độ khác. Hãy thảo luận với bạn học xem có điểm nào trên đường mà cô ấy đi qua vào cùng một thời điểm trong cả hai ngày không, và tìm hàm để áp dụng @thm:intermediate-value.
- Tính liên tục trên $D$ và tính liên tục đều trên $D$ dùng cùng những từ, nhưng theo một thứ tự khác. Hãy viết cả hai định nghĩa bằng lượng từ, và thảo luận xem trong mỗi định nghĩa, cách chọn nào có thể phụ thuộc vào biến nào.
- Hãy giải thích cho một người bạn, với @fig:int-bisection, vì sao phương pháp chia đôi luôn tìm được một nghiệm khi nó bắt đầu từ một lần đổi dấu, và cần bao nhiêu bước để có sáu chữ số thập phân đúng.
- Một dự án nhỏ: viết một chương trình chạy phương pháp chia đôi cho $x^3 - 2x - 5$ trên $[2, 3]$, chính là phương trình trong ví dụ của Newton cho phương pháp của ông ở Chương 13. In ra số bước với $\tau = 10^{-3}, 10^{-6}, 10^{-9}, 10^{-12}$, và so sánh kết quả với @eq:int-bisection-steps. Sau đó thử một hàm như $(x - 1)^2$, tiếp xúc với trục hoành mà không đổi dấu, và mô tả điều gì không ổn.
