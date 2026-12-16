---
title: Bài tập
source: content/C1-numerical-analysis/02-nonlinear-equations/exercises.md
source_hash: "645ba328"
translator: agent
reviewed_by: ""
---

::: exercise exr:nle-by-hand {level=1}
Cho $f(x) = x^3 - x - 1$, với nghiệm $p = 1.3247180$. Thực hiện ba bước của mỗi phương pháp, và cho biết các sai số.

1. Phương pháp chia đôi từ $[1, 2]$.
2. Phương pháp dây cung từ $[1, 2]$, và phương pháp cát tuyến từ $x_0 = 1$, $x_1 = 2$. Vì sao lúc đầu chúng trùng nhau?
3. Phương pháp Newton từ $x_0 = 1.5$.
:::

::: exercise exr:nle-half-plus {level=1}
Tìm bậc và hằng số sai số tiệm cận của phép lặp $x_{n + 1} = x_n/2 + 1/x_n$ tại điểm bất động dương của nó. Đó là phương pháp nào?
:::

::: exercise exr:nle-reciprocal {level=1}
1. Suy ra bước $x_{n + 1} = x_n (2 - a x_n)$ của phương pháp Newton cho $1/x - a$, trong đó $a > 0$.
2. Với những $x_0$ nào thì nó hội tụ? Dùng $r_{n + 1} = r_n^2$ với $r_n = 1 - a x_n$.
3. Tính $1/3$ từ $x_0 = 0.3$ trong ba bước.
:::

::: exercise exr:nle-stopping {level=1}
Cho $f(x) = (x - 1)^{10}$. Giải thích điều gì sai với mỗi phép thử dừng của @sec:nle-brackets: phép thử phần dư với $\tau = 10^{-12}$, phép thử bước cho phương pháp Newton, và phép thử khoảng chứa nghiệm.
:::

::: exercise exr:nle-falsi-sqrt2 {level=2}
1. Chạy phương pháp dây cung cho $x^2 - 2$ từ $[1, 2]$ bằng tay, và chỉ ra rằng ba điểm đầu tiên là $4/3$, $7/5$ và $24/17$.
2. Chỉ ra rằng tốc độ @eq:nle-falsi-rate bằng $3 - 2\sqrt{2} \approx 0.1716$, và so sánh với các thương của các sai số bạn tìm được.
:::

::: exercise exr:nle-aitken-secant {level=2}
1. Chỉ ra rằng $\hat{x}_n$ của @eq:nle-aitken là bước cát tuyến cho $f(x) = g(x) - x$ từ $x_n$ và $x_{n + 1}$, trong đó $x_{n + 1} = g(x_n)$ và $x_{n + 2} = g(x_{n + 1})$.
2. Tính $\hat{x}_n$ với $x_n = 1/(n + 1)$, và chỉ ra rằng $\hat{x}_n/x_n \to 1/2$. Vì sao @prop:nle-aitken không áp dụng được?
:::

::: exercise exr:nle-triple {level=2}
1. Chỉ ra rằng phương pháp Newton cho $f(x) = (x - 1)^3$ cho đúng $x_{n + 1} - 1 = \frac{2}{3} (x_n - 1)$, và rằng bước $x - 3 f/f'$ tìm ra nghiệm trong một bước.
2. Một chương trình thấy các thương $e_{n + 1}/e_n$ tiến đến $0.75$. Nó đoán bội bằng bao nhiêu?
:::

::: exercise exr:nle-cos-forms {level=2}
Ba dạng điểm bất động của $x = \cos x$ là $g_1(x) = \cos x$, $g_2(x) = \arccos x$ và $g_3(x) = (x + \cos x)/2$. Tìm $\lvert g_i'(p) \rvert$ cho mỗi dạng. Những phép lặp nào hội tụ gần $p$, và phép lặp nào nhanh nhất?
:::

::: exercise exr:nle-system-circle {level=2}
Giải $x^2 + y^2 = 2$, $x = y$ bằng phương pháp Newton cho hệ từ $(2, 0)$. Thực hiện ba bước, và kiểm tra rằng các sai số diễn biến như @thm:nle-newton-system dự đoán.
:::

::: exercise exr:nle-cost-digits {level=2}
Một điểm xuất phát có một chữ số đúng, và ta muốn có 16 chữ số. Đếm số bước và chi phí của phương pháp Newton và của phương pháp cát tuyến khi $f'$ tốn $\theta = 0.25$ lần và khi nó tốn $\theta = 1$ lần chi phí của $f$. So sánh với @eq:nle-cost.
:::

::: exercise exr:nle-secant-full {level=3}
Dưới các giả thiết của @thm:nle-secant-order với $f''(p) \ne 0$ và $e_n \ne 0$, chứng minh rằng
$$ \frac{\lvert e_{n + 1} \rvert}{\lvert e_n \rvert^\phi} \to \lvert C \rvert^{1/\phi} , \qquad C = \frac{f''(p)}{2 f'(p)} . $$
:::

::: exercise exr:nle-halley {level=3}
Phương pháp Halley là $x_{n + 1} = x_n - \dfrac{2 f(x_n) f'(x_n)}{2 f'(x_n)^2 - f(x_n) f''(x_n)}$. Chứng minh rằng nó có bậc 3 tại một nghiệm đơn khi $f$ khả vi liên tục ba lần.
:::

::: exercise exr:nle-convex-everywhere {level=3}
Cho $f$ khả vi hai lần trên $\mathbb{R}$ với $f' > 0$, $f'' \ge 0$ và một nghiệm $p$. Chứng minh rằng phương pháp Newton hội tụ đến $p$ từ mọi $x_0 \in \mathbb{R}$. Cho một ví dụ trong đó $x_1$ xa $p$ hơn nhiều so với $x_0$.
:::

::: exercise exr:nle-double-condition {level=3}
Cho $p(r) = p'(r) = 0 \ne p''(r)$.

1. Chứng minh rằng $p(x) - \varepsilon$ có hai nghiệm $r \pm \sqrt{2 \varepsilon / p''(r)} + O(\varepsilon)$ với $\varepsilon$ nhỏ thỏa mãn $\varepsilon / p''(r) > 0$.
2. Kết luận rằng một nghiệm kép của một đa thức có các hệ số mang sai số tương đối cỡ $u$ chỉ tìm được với độ chính xác khoảng $\sqrt{u}$, và so sánh với @fig:nle-multiple-root.
:::

::: exercise exr:nle-brent-guarantee {level=4 source=brent1973}
Chứng minh rằng phương pháp Brent hội tụ với mọi $f$ liên tục có đổi dấu trên $[a, b]$. Chứng minh thêm rằng nó cần nhiều nhất khoảng $N^2$ giá trị của $f$, trong đó $N$ là số giá trị mà phương pháp chia đôi cần với cùng dung sai.
:::

::: exercise exr:nle-illinois-order {level=4 source=dowell1971}
Chứng minh rằng phương pháp Illinois có bậc $3^{1/3} \approx 1.442$ tại một nghiệm đơn mà ở đó $f'' \ne 0$.
:::

::: exercise exr:nle-basins-four {level=2 compute=true}
Sửa chương trình Go của @fig:nle-newton-basins cho $z^4 = 1$. Tô màu mỗi điểm xuất phát theo nghiệm của nó và đếm số bước để đến được nghiệm đó trong phạm vi $10^{-8}$. Chỉ ra rằng các điểm xuất phát trên các đường chéo $y = \pm x$ không bao giờ hội tụ, và giải thích vì sao.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một phương pháp nhanh cần một phương pháp chậm để canh giữ, với phương pháp Brent làm ví dụ.
- Phương pháp Newton nhân đôi số chữ số ở mỗi bước, nhưng chỉ khi ở gần nghiệm. Hãy thảo luận cách bạn sẽ tìm một điểm xuất phát tốt cho một bài toán mới.
- Phép thử dừng theo phần dư hay theo bước thì tốt hơn? Hãy thảo luận với các ví dụ của @sec:nle-brackets và @sec:nle-newton.
- Dự án nhỏ: viết một chương trình Go tìm mọi nghiệm của một đa thức có các nghiệm thực bằng phương pháp Newton và phép hạ bậc, theo một thứ tự ổn định, và so sánh với các trị riêng của ma trận đồng hành.
