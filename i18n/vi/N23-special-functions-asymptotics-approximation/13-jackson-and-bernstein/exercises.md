---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/exercises.md
source_hash: "f8648bba"
translator: agent
reviewed_by: ""
---

::: exercise exr:jkbn-cubic {level=1}
1. Tính $B_n f$ với $f(x) = x^3$. Viết kết quả thành $x^3$ cộng với các số hạng chứa $\frac1n$ và $\frac{1}{n^2}$.
2. So sánh kết quả với định lý Voronovskaya.
:::

::: exercise exr:jkbn-second-moduli {level=1}
Tính $\omega_2(f, \delta)$ trên $[0, 1]$ với $0 < \delta \le \frac12$, cho $f(x) = x^2$ và cho $f(x) = \sqrt x$.
:::

::: exercise exr:jkbn-sine-bounds {level=1}
Đặt $f(t) = |\sin t|$.

1. Chỉ ra rằng $\omega(f, \delta) = \sin \delta$ với $0 < \delta \le \frac\pi2$.
2. Định lý Jackson và bất đẳng thức Favard cho những cận nào đối với $E_4^*(f)$? Cận nào tốt hơn với mọi $n$? So sánh với giá trị đúng $0.0676209$.
:::

::: exercise exr:jkbn-general-interval {level=1}
Cho $p$ là một đa thức bậc nhiều nhất là $n$ với $|p| \le M$ trên $[a, b]$.

1. Chỉ ra rằng $|p'(x)| \le \frac{2n^2 M}{b - a}$ trên $[a, b]$ và $|p'(x)| \le \frac{nM}{\sqrt{(x - a)(b - x)}}$ với $a < x < b$.
2. Một đa thức bậc 3 thỏa mãn $|p| \le 2$ trên $[0, 4]$. Hãy đưa ra các cận cho $|p'(0)|$ và $|p'(2)|$.
:::

::: exercise exr:jkbn-convex {level=2}
1. Cho $f$ là một hàm lồi trên $[0, 1]$ và $n \ge 2$. Chỉ ra rằng $B_n f$ là hàm lồi. Tính $(B_n f)''$ theo các sai phân bậc hai của $f$ tại các điểm $\frac kn$.
2. Đặt $f(x) = |x - \frac12|$, và cho $n$ là một số chẵn. Chỉ ra rằng $B_n f - f$ lớn nhất tại $\frac12$, và giá trị tại đó là $2^{-n-1} \binom{n}{n/2}$.
:::

::: exercise exr:jkbn-second-zero {level=2}
Cho $f$ là một hàm liên tục sao cho $\omega_2(f, \delta) = 0$ với mọi $\delta > 0$. Chỉ ra rằng $f$ là hàm bậc nhất nếu miền xác định là $[a, b]$, và $f$ là hằng số nếu miền xác định là đường tròn.
:::

::: exercise exr:jkbn-x-log {level=2}
Cho $f$ là một hàm có chu kỳ $2\pi$ với $f(x) = x \ln |x|$ khi $0 < |x| \le 1$ và $f(0) = 0$, và giả sử $f$ có hai đạo hàm liên tục trên $\mathbb{R}$ bỏ đi các điểm $2\pi k$, $k \in \mathbb{Z}$. Chỉ ra rằng $f$ thuộc lớp Zygmund và không phải là một hàm Lipschitz. Gợi ý: với $|x| \le 2h$, hãy dùng $x = hu$.
:::

::: exercise exr:jkbn-quarter {level=2}
Đặt $f(x) = (1 - x)^{1/4}$ trên $[-1, 1]$. Chỉ ra rằng $E_n(f) = O(n^{-1/2})$, và $E_n(f) = O(n^{-\alpha})$ sai với mỗi $\alpha > \frac12$. Số mũ Hölder của $f$ trên $[-1, 1]$ cho tốc độ nào?
:::

::: exercise exr:jkbn-jackson-kernel {level=2}
Với $n \ge 1$, đặt
$$ J_n(t) = c_n \Big( \frac{\sin (nt/2)}{\sin (t/2)} \Big)^4 , \qquad c_n = \frac{3}{n (2n^2 + 1)} . $$
Đây là nhân Jackson. Ta viết $J_n * f(x) = \frac{1}{2\pi} \int_{-\pi}^{\pi} f(x - t) J_n(t) \, dt$.

1. Chỉ ra rằng $J_n$ là một đa thức lượng giác bậc $2n - 2$ với trung bình 1.
2. Chỉ ra rằng $\frac{1}{2\pi} \int_{-\pi}^{\pi} |t| J_n(t) \, dt \le \frac{3\pi}{2n}$. Hãy dùng một cận trong @ex:jkbn-lacunary.
3. Chỉ ra rằng $\lVert f - J_n * f \rVert \le (1 + \frac{3\pi}{2}) \, \omega(f, \frac1n)$ với mỗi hàm liên tục $f$ có chu kỳ $2\pi$.
4. Chỉ ra rằng sai số đối với $f(t) = \cos t$ nhiều nhất là $\frac{6}{2n^2 + 1}$. Kết quả này nói gì khi so sánh với các trung bình Fejér?
:::

::: exercise exr:jkbn-square-mean {level=2}
Đặt $\lVert T \rVert_2 = \big( \frac{1}{2\pi} \int_0^{2\pi} |T|^2 \big)^{1/2}$. Chỉ ra rằng $\lVert T' \rVert_2 \le n \lVert T \rVert_2$ với mỗi đa thức lượng giác bậc nhiều nhất là $n$. Khi nào dấu bằng xảy ra?
:::

::: exercise exr:jkbn-net {level=3}
Cho $p$ là một đa thức thực hoặc phức bậc nhiều nhất là $n \ge 1$, và gọi $\lVert p \rVert$ là giá trị lớn nhất của $|p|$ trên $[-1, 1]$.

1. Cho $S \subset [-1, 1]$ là một tập hữu hạn sao cho mỗi điểm của $[-1, 1]$ cách $S$ nhiều nhất là $\frac{1}{2n^2}$. Chỉ ra rằng $\max_S |p| \ge \frac12 \lVert p \rVert$.
2. Chỉ ra điều tương tự cho các điểm $\cos \frac{j\pi}{N}$ với $0 \le j \le N$, nếu $N \ge \pi n$. Mỗi phần cần bao nhiêu điểm khi $n = 100$?
:::

::: exercise exr:jkbn-entire {level=2}
Cho $f$ là một hàm chỉnh hình trên $\mathbb{C}$, và giả sử $|f(z)| \le A e^{\sigma |z|}$ với mọi $z$, trong đó $A, \sigma > 0$ là các số.

1. Chỉ ra rằng $E_n(f) \le 2A e^{\sigma/4} \big( \frac{e\sigma}{2n} \big)^n$ với $n \ge \sigma$. Gợi ý: lấy $\rho = \frac{2n}{\sigma}$.
2. Chỉ ra rằng một hàm liên tục $f$ trên $[-1, 1]$ là hạn chế của một hàm chỉnh hình trên $\mathbb{C}$ khi và chỉ khi $E_n(f)^{1/n} \to 0$.
:::

::: exercise exr:jkbn-equality {level=2}
Cho $n \ge 1$, cho $T \in \mathcal{T}_n$ là đa thức thực với $\lVert T \rVert = 1$, và giả sử $|T'(t_0)| = n$ với một $t_0$ nào đó. Chỉ ra rằng $T(t) = \pm \sin n(t - t_0)$. Gợi ý: đếm các không điểm kể cả bội.
:::

::: exercise exr:jkbn-dini-lipschitz {level=3}
Cho $f$ là một hàm liên tục có chu kỳ $2\pi$, gọi $S_n f$ là các tổng riêng của chuỗi Fourier của $f$, và gọi $L_n$ là các hằng số Lebesgue (@ex:fejr-lebesgue-bounds).

1. Chỉ ra rằng $\lVert S_n f - f \rVert \le (1 + L_n) \, E_n^*(f)$.
2. Chỉ ra rằng $S_n f \to f$ đều nếu $\omega(f, \delta) \ln \frac1\delta \to 0$ khi $\delta \to 0$.
:::

::: exercise exr:jkbn-absolute-convergence {level=3}
Cho $f$ là một hàm liên tục có chu kỳ $2\pi$.

1. Chỉ ra rằng $\sum_{2^j < |k| \le 2^{j+1}} |\hat f(k)| \le 2^{(j+1)/2} E_{2^j}^*(f)$ với $j \ge 0$.
2. Giả sử $\sum_{n \ge 1} n^{-1/2} E_n^*(f) < \infty$. Chỉ ra rằng chuỗi Fourier của $f$ hội tụ tuyệt đối.
3. Chỉ ra rằng từ điều kiện về $\omega$ trong @exr:ltwo-bernstein-modulus suy ra điều kiện trong phần 2.
:::

::: exercise exr:jkbn-bernstein-saturation {level=4 source=devorelorentz1993}
Cho $f \in C[0, 1]$, và giả sử $n(B_n f - f) \to 0$ đều trên $[0, 1]$. Chỉ ra rằng $f$ là hàm bậc nhất. Gợi ý: nếu $f$ không phải là hàm bậc nhất, hãy trừ đi một đường thẳng và tìm một parabol $m + \varepsilon x(1 - x)$ chạm đồ thị từ phía trên tại một điểm của $(0, 1)$.
:::

::: exercise exr:jkbn-sine-compute {level=2 compute=true}
1. Tính $E_n^*(|\sin t|)$ với $n \le 20$ bằng phương pháp thay điểm trên đường tròn, hoặc bằng một cách khác.
2. So sánh các số này với $E_n(|x|)$ và giải thích điều bạn thấy.
:::

::: exercise exr:jkbn-lean {level=1 lean=true}
Chứng minh trong Lean rằng $B_n f(x) \ge 0$ với $x \in [0, 1]$ nếu $f \ge 0$ trên $[0, 1]$.
:::

## Cùng trao đổi

- Một chương trình cần một hàm với sai số $10^{-6}$. Đối với $|x|$, đối với $\sqrt{1 - x}$ và đối với $\frac{1}{1 + 25 x^2}$, một đa thức sẽ cần bậc nào? Bạn có dùng một đa thức trong mỗi trường hợp không?
- Các định lý ngược nói rằng các sai số $E_n^*(f)$ biết $f$ trơn đến đâu. Có thể dùng điều đó để tìm một góc ẩn trong các dữ liệu đo được không? Nhiễu có tác động gì?
- Hằng số Bernstein được biết với 50 chữ số, và ta không tìm thấy công thức nào cho hằng số này. Khi nào bạn sẽ nói rằng một số là đã biết?
