---
title: "Bài tập"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/exercises.md
source_hash: "08a0465e"
translator: agent
reviewed_by: ""
---

::: exercise exr:phj-square-hamiltonian {level=1}
Hãy tìm các đường đặc trưng của $u_t + (u_x)^2 = 0$ với $u(x, 0) = g(x)$, và giá trị của $u$ dọc theo chúng. Hãy giải bài toán với $g(x) = x^2$ và kiểm tra nghiệm.
:::

::: exercise exr:phj-quartic {level=1}
Cho $n = 1$ và $H(p) = \frac{p^4}{4}$. Hãy tìm $L$, và kiểm tra bằng một phép lấy cực đại thứ hai rằng ta thu lại được $H$.
:::

::: exercise exr:phj-outside-disc {level=1}
Hãy giải $|\nabla u| = 1$ với $|x| > 1$ trong mặt phẳng, với $u = 0$ trên đường tròn đơn vị, bằng các đường đặc trưng. Có bao nhiêu nghiệm lớp $C^2$ trên tập đóng $|x| \ge 1$?
:::

::: exercise exr:phj-parabola-data {level=1}
Cho $H(p) = \frac12 p^2$ và $g(x) = x^2$. Hãy chứng minh rằng công thức Hopf-Lax cho $u = \frac{x^2}{1 + 2t}$, mặc dù $g$ không Lipschitz. Hãy kiểm tra phương trình.
:::

::: exercise exr:phj-exponential {level=2}
Hãy giải $u_x^2 + u_y^2 = u^2$ gần trục $x$ với $u(x, 0) = 1$. Có bao nhiêu nghiệm? Hãy giải thích kết quả bằng $v = \log u$.
:::

::: exercise exr:phj-clairaut-plane {level=2}
Cho $f \in C^2(\mathbb{R}^2)$ và xét $u = xu_x + yu_y + f(u_x, u_y)$.

1. Hãy chứng minh rằng các mặt phẳng $u = ax + by + f(a, b)$ là các nghiệm.
2. Hãy tìm bao hình của chúng với $f(a, b) = -\frac12 (a^2 + b^2)$ và với $f(a, b) = \sqrt{1 + a^2 + b^2}$.
:::

::: exercise exr:phj-smooth-duality {level=2}
Hãy chứng minh @prop:phj-duality theo một cách thứ hai cho $H \in C^2(\mathbb{R}^n)$ siêu tuyến tính với $w \cdot D^2H(p)w > 0$ với mọi $p$ và mọi $w \ne 0$. Hãy chứng minh rằng $DH$ là một song ánh của $\mathbb{R}^n$ với ánh xạ ngược $P$ lớp $C^1$, rằng $DL = P$, và rằng phần 3 được suy ra. Hai ma trận $D^2L$ và $D^2H$ liên hệ với nhau như thế nào?
:::

::: exercise exr:phj-ellipse {level=2}
Hãy tìm đường tiêu của elip $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ với $a > b > 0$, cho các pháp tuyến hướng vào trong. Tiêu điểm đầu tiên nằm ở đâu và ở khoảng cách nào? Hãy so sánh với @fig:phj-opening.
:::

::: exercise exr:phj-lipschitz-slope {level=2}
Cho $u$ và $u_1$ là các nghiệm Hopf-Lax với cùng $H$ và các dữ kiện Lipschitz $g$ và $g_1$.

1. Hãy chứng minh rằng $g \le g_1$ kéo theo $u \le u_1$.
2. Cho $H(p) = \frac12 |p|^2$, và cho $g$ có hằng số Lipschitz $K$. Hãy chứng minh rằng mỗi điểm cực tiểu $y$ thỏa mãn $|x - y| \le Kt$. Hãy so sánh $y$ với $y + \lambda(x - y)$ với $\lambda > 0$ nhỏ.
:::

::: exercise exr:phj-steps {level=3}
1. Hãy dùng @eq:phj-steps để chứng minh rằng $u(x, t)$ là cực tiểu của $\sum_{k=1}^m \frac tm L\big( \frac{m}{t} (y_k - y_{k-1}) \big) + g(y_0)$ trên mọi $y_0, \dots, y_{m-1}$, với $y_m = x$.
2. Bây giờ cho $n = 1$, $L(q) = (q^2 - 1)^2$, một hàm không lồi, và $g(x) = 2|x|$. Định nghĩa $u$ bởi @eq:phj-hopf-lax với $L$ này. Hãy chứng minh rằng $u(0, 1) = 1$, nhưng hai bước có độ dài $\frac12$ cho giá trị $0$. Hãy giải thích đường đi của hai bước đó.
:::

::: exercise exr:phj-stability {level=3}
Cho $u$ và $v$ là các nghiệm Hopf-Lax với các dữ kiện Lipschitz $g$ và $g_1$, với cùng một $H$ lồi và siêu tuyến tính. Hãy chứng minh rằng $\sup |u - v| \le \sup |g - g_1|$. Sau đó hãy nêu ra dữ kiện, một lớp nghiệm và hai khoảng cách mà với chúng @thm:phj-unique làm cho @eq:phj-cauchy trở thành một bài toán đặt chỉnh.
:::

::: exercise exr:phj-semiconcave-data {level=3}
Cho $H$ lồi và siêu tuyến tính, và cho $g$ Lipschitz và nửa lõm với hằng số $C$. Hãy chứng minh rằng $u(\cdot, t)$ nửa lõm với cùng hằng số $C$ với mọi $t > 0$.
:::

::: exercise exr:phj-oscillator {level=3}
Cho $n = 1$ và $H(p, x) = \frac12 (p^2 + x^2)$. Hãy giải @eq:phj-hamilton, và tìm nghiệm của $u_t + H(u_x, x) = 0$ với $u(x, 0) = 0$ khi $0 \le t < \frac\pi2$. Điều gì xảy ra tại $t = \frac\pi2$?
:::

::: exercise exr:phj-many-solutions {level=3}
Xét $u_t + (u_x)^2 = 0$ với $u(x, 0) = 0$.

1. Với mỗi $m > 0$, hãy tìm một nghiệm Lipschitz hầu khắp nơi với các độ dốc $0$, $m$ và $-m$.
2. Hãy chứng minh rằng mọi nghiệm Lipschitz hầu khắp nơi đều thỏa mãn $u \le 0$.
:::

::: exercise exr:phj-hamilton1828 {level=4 source=hamilton1828}
Công trình năm 1828 của Hamilton bắt đầu từ các tia rời khỏi một gương. Cho $\nu$ là một trường vectơ đơn vị lớp $C^1$ trên một hình cầu mở $U \subseteq \mathbb{R}^3$, là các hướng của một họ tia.

1. Hãy chứng minh rằng $\nu = \nabla V$ với một $V \in C^2(U)$ nào đó khi và chỉ khi ma trận $D\nu$ đối xứng. Hãy chứng minh rằng khi đó $|\nabla V| = 1$, và các đường thẳng đi qua $x$ theo hướng $\nu(x)$ là các đường đặc trưng.
2. Cho mọi tia rời khỏi một điểm $O$, và cho một gương trơn $S$ phản xạ chúng. Gọi $V(x)$ là độ dài của đường đi từ $O$ tới $S$ rồi tới $x$. Hãy chứng minh rằng $\nabla V$ là hướng của tia phản xạ tại $x$, ở những nơi $V$ thuộc lớp $C^1$. Định luật phản xạ nói rằng $e - e'$ vuông góc với $S$, với $e$ và $e'$ là các hướng trước và sau khi phản xạ.
3. Hãy đọc phần đầu của công trình. Hamilton phát biểu kết quả này như thế nào?
:::

::: exercise exr:phj-hopf1965 {level=4 source=hopf1965}
Hopf xây dựng các nghiệm từ các mặt phẳng. Cho $H$ lồi và siêu tuyến tính, cho $g$ lồi, Lipschitz và thuộc lớp $C^1$, và cho $G(p) = \sup_y (p \cdot y - g(y))$, có thể bằng $\infty$.

1. Hãy kiểm tra rằng $p \cdot x - G(p) - tH(p)$ giải phương trình với mỗi $p$ có $G(p) < \infty$.
2. Hãy chứng minh rằng nghiệm Hopf-Lax là $u(x, t) = \max_p \big( p \cdot x - G(p) - tH(p) \big)$.
3. Vế phải có nghĩa với mọi $H$ liên tục nếu $g$ lồi và Lipschitz. Hãy tìm trong bài báo của Hopf xem ông chứng minh được gì về nó.
:::

::: exercise exr:phj-points {level=2 compute=true}
Hãy tính khoảng cách tới ba điểm $(0.2, 0.3)$, $(0.8, 0.4)$, $(0.4, 0.9)$ trên hình vuông đơn vị bằng @alg:phj-sweeping, với $h = \frac{1}{20}, \frac{1}{40}, \frac{1}{80}, \frac{1}{160}$. Hãy so sánh với khoảng cách chính xác. Sai số và số vòng thay đổi như thế nào? Sai số lớn nhất ở đâu?
:::

::: exercise exr:phj-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh bất đẳng thức Young $p \cdot q \le \frac12 |p|^2 + \frac12 |q|^2$ cho các vectơ trong một không gian tích trong thực.
:::

## Cùng trao đổi

- Ngọn lửa ở phần mở đầu đi theo đường ngắn nhất. Người ta nói rằng ánh sáng đi theo đường nhanh nhất. Hãy tìm định luật Snell từ một cực tiểu theo điểm mà tia sáng cắt đường thẳng.
- Một người bạn nói rằng hai nghiệm thỏa mãn phương trình tại hầu hết mọi điểm thì phải bằng nhau. Hãy dùng @fig:phj-two-solutions để thảo luận xem điều gì không ổn.
- Hãy giải thích công thức Hopf-Lax cho một người lập kế hoạch giao hàng: nhiều kho $y$ với thời gian chờ $g(y)$, và một chi phí cho tốc độ.
- Dự án: hãy chụp ảnh đường cong sáng mà một ngọn đèn tạo ra trong một chiếc cốc hoặc trong một chiếc nhẫn. Hãy tính đường tiêu của một đường tròn với các tia song song, và so sánh.
