---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/exercises.md
source_hash: "f95f5f1e"
translator: agent
reviewed_by: ""
---

::: exercise exr:chba-constant {level=1}
1. Tìm hằng số tốt nhất cho $f(x) = x^3 - x$ trên $[-1, 2]$, sai số và các điểm luân phiên.
2. Những điểm và những số $\lambda_i$ nào của @prop:chba-certificate cho thấy đó là hằng số tốt nhất?
:::

::: exercise exr:chba-cubic-line {level=1}
Tìm đường thẳng tốt nhất cho $x^3$ trên $[0, 1]$ và sai số của đường này.
:::

::: exercise exr:chba-next-degree {level=1}
1. Chỉ ra rằng $E_n(T_{n+1}) = 1$, và 0 là đa thức tốt nhất bậc nhiều nhất là $n$.
2. Cho $m \ge 1$. Với mọi $n \ge 0$, số $E_n(T_m)$ là bao nhiêu?
:::

::: exercise exr:chba-even-span {level=1}
Cho $V$ là không gian sinh bởi $1$ và $x^2$, và cho $f(x) = x$.

1. Chỉ ra rằng $V$ là một không gian Haar trên $[0, 1]$. Tìm xấp xỉ tốt nhất của $f$ trên đoạn này.
2. Chỉ ra rằng $V$ không phải là một không gian Haar trên $[-1, 1]$. Tìm khoảng cách từ $f$ đến $V$ trên đoạn này, và mọi xấp xỉ tốt nhất.
:::

::: exercise exr:chba-trigonometric {level=2}
1. Chỉ ra rằng các đa thức lượng giác thực $t(\theta) = a_0 + \sum_{k=1}^m (a_k \cos k\theta + b_k \sin k\theta)$ lập thành một không gian Haar có số chiều $2m + 1$ trên đường tròn.
2. Không gian sinh bởi $\cos \theta$ và $\sin \theta$ có số chiều 2. Đó có phải là một không gian Haar trên đường tròn không? Trên $[0, 3]$ thì sao?
:::

::: exercise exr:chba-exponentials {level=2}
1. Cho $\lambda_1, \dots, \lambda_n$ là các số thực khác nhau. Chỉ ra rằng một tổng $\sum_i a_i e^{\lambda_i x}$ có các hệ số không đồng thời bằng 0 thì có nhiều nhất $n - 1$ không điểm thực. Dùng định lý Rolle.
2. Chỉ ra rằng $x^{\lambda_1}, \dots, x^{\lambda_n}$ sinh ra một không gian Haar có số chiều $n$ trên $[a, b]$ với $0 < a < b$.
:::

::: exercise exr:chba-symmetry {level=2}
Cho $V$ là một không gian Haar trên $K$, và cho $\varphi \colon K \to K$ là một phép đồng phôi sao cho $v \circ \varphi \in V$ với mọi $v \in V$. Cho $f \in C(K)$.

1. Chỉ ra rằng nếu $f \circ \varphi = f$ thì $Pf \circ \varphi = Pf$, và nếu $f \circ \varphi = -f$ thì $Pf \circ \varphi = -Pf$.
2. Cho $f \in C[-1, 1]$ là hàm lẻ và $m \ge 1$. Chỉ ra rằng $E_{2m}(f) = E_{2m-1}(f)$.
3. Cho $f$ là một hàm liên tục trên đường tròn với $f(\theta + \pi) = -f(\theta)$. Những tần số nào có thể xuất hiện trong đa thức lượng giác tốt nhất bậc nhiều nhất là $m$ của $f$?
:::

::: exercise exr:chba-convex-line {level=2}
Cho $f \in C[a, b]$ là một hàm lồi nghiêm ngặt.

1. Chỉ ra rằng đường thẳng tốt nhất cho $f$ có hệ số góc $s = \frac{f(b) - f(a)}{b - a}$ của dây cung. Gọi $t$ là điểm mà tại đó $f(x) - sx$ nhỏ nhất. Tìm đường thẳng tốt nhất và sai số của đường này theo $a$ và $t$.
2. Chỉ ra rằng có đúng ba điểm mà tại đó sai số đạt cực trị.
3. Tìm đường thẳng tốt nhất cho $\frac1x$ trên $[1, 2]$, và so sánh sai số với @prop:chba-pole.
:::

::: exercise exr:chba-cosine-bound {level=2}
1. Dùng năm điểm, chỉ ra rằng $E_3(\cos x) \ge \frac14 \big( \cos 1 - 2 \cos \frac{1}{\sqrt2} + 1 \big) = 0.00495328$ trên $[-1, 1]$.
2. Tìm $E_3(\cos x)$ đến sáu chữ số bằng @exr:chba-convex-line và hàm $\cos \sqrt s$ trên $[0, 1]$.
:::

::: exercise exr:chba-leading {level=2}
1. Cho $p(x) = \alpha x^n + \cdots$ có bậc nhiều nhất là $n \ge 1$ và $|p| \le 1$ trên $[-1, 1]$. Suy ra $|\alpha| \le 2^{n-1}$ từ @thm:chba-growth.
2. Chỉ ra rằng mỗi đa thức $x^n + \cdots$ với hệ số thực và $n \ge 1$ nhận một giá trị có giá trị tuyệt đối ít nhất là 2 trên mỗi đoạn có độ dài 4.
:::

::: exercise exr:chba-gamma-constants {level=2}
1. Cho $V$ là không gian các hằng số trên một tập compact $K$ có ít nhất hai điểm. Tìm $\gamma$ lớn nhất trong @thm:chba-strong với mỗi $f$.
2. Cho $V$ là không gian các bội của $x$ trên $[1, 2]$ và $f = 1$. Tìm xấp xỉ tốt nhất và $\gamma$ lớn nhất.
:::

::: exercise exr:chba-mean-power {level=2}
1. Tìm xấp xỉ trung bình tốt nhất của $x^{n+1}$ bằng các đa thức bậc nhiều nhất là $n$ trên $[-1, 1]$, và chỉ ra rằng sai số là $2^{-n}$.
2. Chỉ ra rằng $\int_{-1}^1 |p| \, dx \ge 2^{1-m}$ với mỗi đa thức $p(x) = x^m + \cdots$ có hệ số thực và $m \ge 1$.
:::

::: exercise exr:chba-root {level=3}
Gọi $u = 1.191488$ là nghiệm thực của $u^3 - u = \frac12$, đặt $d = \frac{u - 1}{2(u + 1)} = 0.0436890$ và
$$ r(x) = \frac{d + (u + 2) x}{1 + 2u x} . $$

1. Đặt $y = \sqrt x$, chỉ ra rằng
$$ \sqrt x - r(x) - d = \frac{2u (y - 1)(y - u + 1)^2}{1 + 2u y^2} , \qquad \sqrt x - r(x) + d = \frac{2u y (y - y_2)^2}{1 + 2u y^2} , \quad y_2 = \frac{1}{\sqrt{2u}} . $$
2. Chỉ ra rằng $r$ là xấp xỉ tốt nhất của $\sqrt x$ trên $[0, 1]$ có kiểu $(1, 1)$.
3. Hàm nào có kiểu $(2, 2)$ là tốt nhất cho $|x|$ trên $[-1, 1]$? So sánh sai số với $E_4(|x|) = 0.0676209$.
:::

::: exercise exr:chba-large-exponents {level=3}
Cho $V$ là một không gian Haar trên $[a, b]$ và $f \in C[a, b]$, với xấp xỉ tốt nhất $p$. Với $s \ge 1$, đặt $\lVert g \rVert_s = \big( \int_a^b |g|^s \, dx \big)^{1/s}$, và lấy $p_s \in V$ sao cho $\lVert f - p_s \rVert_s$ nhỏ nhất có thể. Chỉ ra rằng $p_s \to p$ đều khi $s \to \infty$.
:::

::: exercise exr:chba-disc {level=3}
Cho $V \subseteq C(K)$ là một không gian tuyến tính có số chiều 2 với cơ sở $v_1$, $v_2$. Với $x, y \in K$, đặt $D(x, y) = v_1(x) v_2(y) - v_2(x) v_1(y)$.

1. Chỉ ra rằng $V$ là một không gian Haar khi và chỉ khi $D(x, y) \ne 0$ với mọi $x \ne y$.
2. Chỉ ra rằng không có không gian $V$ nào có số chiều 2 là không gian Haar nếu $K$ là một đĩa hoặc một đường tròn.
3. Cho $K$ gồm ba đoạn thẳng có một đầu mút chung và không có điểm chung nào khác. Chỉ ra điều tương tự cho $K$ này.
:::

::: exercise exr:chba-rational-alternation {level=4 source=trefethen2019}
Cho $r = \frac pq$ ở dạng tối giản, có kiểu $(m, n)$ với số khuyết $\delta$ và không có cực điểm trong $[a, b]$, và cho $f \in C[a, b]$. Giả sử $f - r$ nhận các giá trị $\pm \lVert f - r \rVert$ với dấu xen kẽ tại $N = m + n + 2 - \delta$ điểm. Chỉ ra rằng mỗi hàm $r_1 \ne r$ có kiểu $(m, n)$ và không có cực điểm trong $[a, b]$ thỏa mãn $\lVert f - r_1 \rVert > \lVert f - r \rVert$. Dùng @lem:chba-weights.
:::

::: exercise exr:chba-absolute-compute {level=2 compute=true}
1. Tính $E_{10}(|x|)$ đến mười chữ số bằng phương pháp thay điểm cho $\sqrt t$ trên $[0, 1]$ và bậc 5. Vì sao cách này cho cùng một số?
2. Chạy phương pháp này cho chính $|x|$ trên $[-1, 1]$ với $n = 10$, từ 12 điểm cực trị của $T_{11}$. Vì sao mức đầu tiên bằng 0, và khi đó @alg:chba-exchange làm gì?
:::

::: exercise exr:chba-lean {level=1 lean=true}
Cho $f \colon \mathbb{R} \to \mathbb{R}$, $x < y < z$ và $\delta \in \mathbb{R}$ với $f(x) \ge \delta$, $f(y) \le -\delta$ và $f(z) \ge \delta$. Chứng minh trong Lean rằng không có đường thẳng $\alpha t + \beta$ nào thỏa mãn $|f(t) - (\alpha t + \beta)| < \delta$ tại cả ba điểm $t = x, y, z$. Đây là trường hợp nhỏ nhất của @prop:chba-lower-bound.
:::

## Cùng trao đổi

- Đa thức tốt nhất phụ thuộc $f$ theo một cách không tuyến tính, còn phép nội suy thì tuyến tính. Mỗi tính chất này có ích ở đâu, và gây khó khăn ở đâu?
- Xấp xỉ trung bình tốt nhất bỏ qua những gì xảy ra trên một tập nhỏ, còn xấp xỉ đều tốt nhất chỉ nhìn vào các điểm xấu nhất. Bạn chọn loại nào cho một tín hiệu âm thanh, cho hàm sin của một máy tính bỏ túi, và cho các số liệu đo có một vài giá trị sai?
- Một không gian Haar có số chiều 2 trở lên chỉ tồn tại trên các phần của một đường tròn. Bạn sẽ định nghĩa thế nào là một xấp xỉ tốt cho các hàm trên một hình vuông, nếu xấp xỉ tốt nhất không duy nhất?
