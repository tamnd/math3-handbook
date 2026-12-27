---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/exercises.md
source_hash: "19153210"
translator: agent
reviewed_by: ""
---

::: exercise exr:taub-cosine {level=1}
Cho $0 < \theta < 2\pi$, đặt $a_0 = 0$, và đặt $a_n = \frac{\cos n\theta}{n}$ với $n \ge 1$.

1. Chỉ ra rằng $\sum_{n \ge 1} a_n x^n = -\frac12 \ln (1 - 2x \cos \theta + x^2)$ với $0 \le x < 1$.
2. Suy ra rằng $\sum_{n \ge 1} \frac{\cos n\theta}{n}$ hội tụ và có tổng $-\ln \big( 2 \sin \frac\theta2 \big)$. Bạn dùng định lý nào của chương này, và vì sao @thm:taub-tauber-first chưa đủ?
3. Điều gì xảy ra với $\theta = 0$?
:::

::: exercise exr:taub-shift {level=1}
Cho $h \colon \mathbb{R} \to \mathbb{R}$ bị chặn và giảm chậm tại $+\infty$.

1. Chỉ ra rằng hàm $x \mapsto h(x + a)$ bị chặn và giảm chậm với mỗi số thực $a$.
2. Chỉ ra rằng tổng của hai hàm thuộc loại này cũng thuộc loại này.
3. Nêu một ví dụ trong đó $-h$ không giảm chậm. Tích của hai hàm bị chặn và giảm chậm có giảm chậm không?
:::

::: exercise exr:taub-trapezoid-kernel {level=1}
1. Tính $\int_{-\lambda}^{\lambda} \big( 1 - \frac{|\xi|}{\lambda} \big) e^{2\pi i x \xi} \, d\xi$ với $x \in \mathbb{R}$ và $\lambda > 0$, và so sánh kết quả với $F_\lambda(x)$.
2. Chỉ ra rằng $V_r(x) = \frac{\cos 2\pi r x - \cos 4\pi r x}{2 \pi^2 r x^2}$ với $x \ne 0$. Tìm $V_r(0)$ và một điểm mà $V_r(x) < 0$.
3. Cho $v \in L^1(\mathbb{R})$ với $\hat v = 1$ trên một đoạn $[-r, r]$ với $r > 0$. Chỉ ra rằng không thể có $v \ge 0$ hầu khắp nơi.
:::

::: exercise exr:taub-alternating {level=1}
Đặt $a_n = (-1)^n$ với $n \ge 0$.

1. Tính $s_N - f(1 - \frac1N)$ với $N \ge 1$, và tìm dáng điệu của hiệu này khi $N \to \infty$.
2. Trong các giả thiết của @thm:taub-tauber-first và @thm:taub-hardy-littlewood, giả thiết nào đúng và giả thiết nào sai?
3. Chỉ ra rằng ta vẫn có $(1 - x) f'(x) \to 0$ khi $x \to 1-$. Bước nào trong chứng minh của @thm:taub-hardy-littlewood không còn đúng?
:::

::: exercise exr:taub-power-weight {level=2}
Cho $\alpha > 0$, cho $d_n \ge 0$ với $n \ge 0$, giả sử $D(x) = \sum d_n x^n$ hội tụ với $0 \le x < 1$, và $(1 - x)^\alpha D(x) \to A$ khi $x \to 1-$. Mục đích là chứng minh
$$ \frac{1}{N^\alpha} \sum_{n=0}^{N} d_n \to \frac{A}{\Gamma(1 + \alpha)} \qquad (N \to \infty) . $$

1. Đặt $w(t) = \frac{1}{\Gamma(\alpha)} \big( \ln \frac1t \big)^{\alpha - 1}$ với $0 < t < 1$. Chỉ ra rằng $\int_0^1 t^m w(t) \, dt = (m + 1)^{-\alpha}$ với mỗi số nguyên $m \ge 0$, và rằng $(1 - x)^\alpha \sum d_n x^n q(x^n) \to A \int_0^1 q(t) w(t) \, dt$ với mỗi đa thức $q$.
2. Hoàn thành chứng minh như đối với @thm:taub-karamata.
3. Kiểm tra kết quả với $D(x) = (1 - x)^{-2}$.
:::

::: exercise exr:taub-cesaro {level=2}
Cho các số $a_n$ thực thỏa mãn $n a_n \ge -C$ với mọi $n \ge 1$, trong đó $C \ge 0$. Giả sử $\sigma_n = \frac{s_0 + \dots + s_n}{n + 1} \to s$. Chứng minh trực tiếp rằng $s_n \to s$, không dùng chuỗi lũy thừa.

1. Cho $\lambda > 1$ và $m = \lfloor \lambda n \rfloor$. Chỉ ra rằng trung bình của các số $s_k$ với $n < k \le m$ tiến tới $s$ khi $n \to \infty$.
2. So sánh $s_n$ với trung bình này, và chỉ ra rằng giới hạn trên của $s_n$ không vượt quá $s + C (\lambda - 1)$.
3. Dùng các số $k$ với $\lfloor n/\lambda \rfloor < k \le n$ cho giới hạn dưới.
:::

::: exercise exr:taub-fourier {level=2}
Cho $f$ là một hàm phức có biến phân bị chặn, với biến phân $V$ trên $[-\pi, \pi]$, được mở rộng với chu kỳ $2\pi$ từ $(-\pi, \pi]$. Gọi $S_N(\theta) = \sum_{|n| \le N} \hat f(n) e^{i n \theta}$ là các tổng riêng của chuỗi Fourier của $f$.

1. Dùng định lý Fejér (@thm:fejr-fejer) và @exr:taub-cesaro, chỉ ra rằng $S_N(\theta) \to \frac12 (f(\theta+) + f(\theta-))$ với mỗi $\theta$.
2. Giả sử thêm rằng hàm $f$ sau khi mở rộng là một hàm liên tục. Chỉ ra rằng $S_N \to f$ đều.
:::

::: exercise exr:taub-closure-l2 {level=2}
Cho $k \in L^2(\mathbb{R})$, và gọi $\hat k$ là biến đổi Fourier của $k$ trong $L^2(\mathbb{R})$ (@thm:plch-plancherel).

1. Chỉ ra rằng các tổ hợp tuyến tính hữu hạn của các tịnh tiến $k(\cdot - y)$, $y \in \mathbb{R}$, trù mật trong $L^2(\mathbb{R})$ khi và chỉ khi $\hat k(\xi) \ne 0$ với hầu hết $\xi$. Hãy dùng một hàm $g$ trực giao với mọi tịnh tiến.
2. Cho $k$ là hàm chỉ thị của $[0, 1]$. Các tổ hợp tuyến tính của các tịnh tiến của $k$ có trù mật trong $L^2(\mathbb{R})$ không? Chúng có trù mật trong $L^1(\mathbb{R})$ không?
:::

::: exercise exr:taub-pi-psi {level=2}
Đặt $\vartheta(x) = \sum_{p \le x} \ln p$, trong đó $p$ chạy qua các số nguyên tố. Không dùng định lý số nguyên tố, chỉ ra rằng các khẳng định
$$ \frac{\psi(x)}{x} \to 1 , \qquad \frac{\vartheta(x)}{x} \to 1 , \qquad \frac{\pi(x) \ln x}{x} \to 1 $$
là tương đương. Trước hết hãy chỉ ra rằng $0 \le \psi(x) - \vartheta(x) \le \sqrt x \, \ln x$ với $x \ge 1$.
:::

::: exercise exr:taub-nth-prime {level=2}
Gọi $p_n$ là số nguyên tố thứ $n$.

1. Từ @thm:taub-prime-number, suy ra rằng $\frac{p_n}{n \ln n} \to 1$ khi $n \to \infty$. Hãy dùng $\pi(p_n) = n$ và lấy lôgarit.
2. Ngược lại, giả sử $\frac{p_n}{n \ln n} \to 1$. Suy ra rằng $\frac{\pi(x) \ln x}{x} \to 1$.
3. Ta có $p_{100} = 541$, $p_{1000} = 7919$ và $p_{10000} = 104729$. Tính các thương ở phần 1. Các thương này có gần 1 không?
:::

::: exercise exr:taub-phi {level=2}
Gọi $\varphi(n)$ là số các số nguyên $1 \le m \le n$ không có ước chung nào với $n$ ngoài 1. Bạn có thể dùng $\sum_{d \mid n} \varphi(d) = n$.

1. Chỉ ra rằng $\sum_{n \ge 1} \frac{\varphi(n)}{n} n^{-s} = \frac{\zeta(s)}{\zeta(s + 1)}$ với $\operatorname{Re} s > 1$.
2. Suy ra rằng $\frac1x \sum_{n \le x} \frac{\varphi(n)}{n} \to \frac{6}{\pi^2}$.
3. Suy ra rằng $\frac{1}{x^2} \sum_{n \le x} \varphi(n) \to \frac{3}{\pi^2}$.
:::

::: exercise exr:taub-zero-constant {level=2}
1. Cho $S \ge 0$ là một hàm không giảm trên $[0, \infty)$, và giả sử $f(s) = \int_0^\infty S(t) e^{-st} \, dt$ hội tụ với $\operatorname{Re} s > 1$. Giả sử $f(1 + \sigma + i\tau)$ hội tụ đều trên $|\tau| \le \lambda$ khi $\sigma \to 0+$, với một số $\lambda > 0$ nào đó. Chỉ ra rằng $e^{-t} S(t) \to 0$, chỉ với một nhân và không dùng định lý Pitt.
2. Cho $a_n \ge 0$ và $\sum_{n \ge 1} \frac{a_n}{n} < \infty$. Từ phần 1, suy ra rằng $\frac1x \sum_{n \le x} a_n \to 0$. Sau đó tìm một chứng minh dài hai dòng mà không dùng biến đổi nào.
:::

::: exercise exr:taub-stieltjes {level=3}
Cho $U \colon [0, \infty) \to \mathbb{R}$ là một hàm không giảm với $U(0) = 0$. Giả sử $\omega(x) = \int_0^\infty e^{-xt} \, dU(t) = \lim_{R \to \infty} \int_0^R e^{-xt} \, dU(t)$ hữu hạn với mỗi $x > 0$, trong đó tích phân là tích phân Riemann-Stieltjes (@def:bv-rs-integral). Cho $\alpha > 0$ và $x^\alpha \omega(x) \to A$ khi $x \to 0+$.

1. Chỉ ra rằng $T^{-\alpha} U(T) \to B = \frac{A}{\Gamma(1 + \alpha)}$ khi $T \to \infty$.
2. Giả sử thêm rằng $U(T) = \int_0^T u(t) \, dt$ với một hàm $u \ge 0$ không giảm. Chỉ ra rằng $T^{1 - \alpha} u(T) \to \frac{A}{\Gamma(\alpha)}$. Hãy so sánh $u(T)$ với các trung bình của $u$ trên $[T, \lambda T]$ và $[T/\lambda, T]$.
3. Tính đơn điệu của $u$ quan trọng đối với bước nào? Đưa ra một hàm $u \ge 0$ mà phần 1 đúng với $\alpha = 1$ còn kết luận của phần 2 sai.
:::

::: exercise exr:taub-lambert {level=3}
Đặt $\ell(w) = \frac{w}{e^w - 1}$ với $w > 0$ và $\ell(0) = 1$. Chuỗi $\sum_{n \ge 1} a_n$ được gọi là khả tổng theo *phương pháp Lambert* với tổng $s$ nếu $L(w) = \sum_{n \ge 1} a_n \, \ell(nw)$ hội tụ với mỗi $w > 0$ và $L(w) \to s$ khi $w \to 0+$. Giả sử điều kiện này đúng, các số $a_n$ là thực, và $n a_n \ge -C$ với mọi $n \ge 1$, trong đó $C > 0$. Ta chỉ ra rằng $\sum a_n$ hội tụ và có tổng $s$. Đặt $s(y) = \sum_{1 \le n \le y} a_n$.

1. Chỉ ra rằng chuỗi của $L(w)$ hội tụ tuyệt đối. Chỉ ra rằng $L(e^{-x}) = (k * h)(x)$ với $h(u) = s(e^u)$ và $k(v) = -e^{-v} \ell'(e^{-v})$, và rằng hàm $k \ge 0$ khả tích.
2. Chỉ ra rằng $\hat k(\xi) = z \, \Gamma(1 + z) \, \zeta(1 + z)$ với $z = 2\pi i \xi \ne 0$, rằng $\hat k(0) = 1$, và rằng $\hat k$ không có không điểm. Hãy bắt đầu với $\operatorname{Re} z > 0$, lấy tích phân từng phần, và dùng một chuỗi hình học.
3. Chỉ ra rằng $L(w) - L(2w) = w \sum_{n \ge 1} \frac{n a_n}{e^{nw} + 1}$. Suy ra rằng $\sum_{n \le t} (n a_n + C) = O(t)$ với $t \ge 1$.
4. Chỉ ra rằng $s(y)$ bị chặn, bằng cách so sánh $s(t)$ với $L(\frac1t)$. Sau đó hoàn thành chứng minh.
:::

::: exercise exr:taub-mobius-sum {level=3}
1. Chỉ ra rằng $\sum_{n \ge 1} \mu(n) \frac{x^n}{1 - x^n} = x$ với $0 \le x < 1$.
2. Từ @exr:taub-lambert, suy ra rằng $\sum_{n \ge 1} \frac{\mu(n)}{n}$ hội tụ và có tổng bằng 0.
3. Suy ra $M(x)/x \to 0$ từ phần 2. Chứng minh này của @prop:taub-mobius dùng sự kiện nào về $\zeta$, và dùng ở đâu?
:::

::: exercise exr:taub-other-shifts {level=3}
Với $\theta > 0$, đặt $K_\theta(v) = 2k(v) - k(v - 1) - k(v - \theta)$, trong đó $k$ là hàm trong @eq:taub-prime-functions. Trong @sec:taub-prime ta đã lấy $\theta = \sqrt2$.

1. Cho $\theta$ vô tỉ. Chỉ ra rằng $K_\theta \in L^1(\mathbb{R})$, rằng $h * K_\theta \to 1 + \theta$, và rằng $\hat K_\theta$ không có không điểm. Vậy chứng minh của định lý số nguyên tố cũng dùng được với $K_\theta$.
2. Cho $\theta = \frac pq$ với các số nguyên $p, q \ge 1$. Tìm một hàm $h_1$ bị chặn và giảm chậm sao cho $K_\theta * h_1 = 0$ và $h_1(x)$ không có giới hạn.
3. Chứng minh định lý số nguyên tố với hai nhân $k(v) - k(v - 1)$ và $k(v) - k(v - \sqrt2)$. Mỗi nhân này có một biến đổi có không điểm. Bạn cần dạng nào của định lý Pitt?
:::

::: exercise exr:taub-littlewood-best {level=4 source=littlewood1911}
Cho $\varphi(n) > 0$ với $n \ge 1$, và giả sử $\varphi(n) \to \infty$ khi $n \to \infty$. Littlewood đã chỉ ra rằng trong @cor:taub-littlewood, điều kiện $n |a_n| \le \varphi(n)$ là không đủ. Dựng một chuỗi $\sum a_n$ thỏa mãn $n |a_n| \le \varphi(n)$ với mọi $n \ge 1$, khả tổng Abel và không hội tụ.

1. Đặt $\Phi(n) = \frac12 \min \big( \inf_{m \ge n} \varphi(m), \, 1 + \ln n \big)$ với $n \ge 1$. Cho $\omega \colon [0, \infty) \to \mathbb{R}$ là hàm có các giá trị $\omega(\ln n) = \Phi(n)$ và tuyến tính giữa các điểm này. Chỉ ra rằng $\omega$ liên tục, dương và không giảm, và rằng $\omega(u) \to \infty$.
2. Đặt $G(u) = \int_0^u \omega(v) \, dv$, đặt $s_0 = 1$ và $s_n = \cos G(\ln n)$ với $n \ge 1$, và đặt $a_0 = s_0$ và $a_n = s_n - s_{n-1}$. Chỉ ra rằng $n |a_n| \le 2 \omega(\ln n) \le \varphi(n)$ với $n \ge 1$, và rằng $s_n$ không hội tụ.
3. Dùng @prop:bv-second-mean-value, chỉ ra rằng $\big| \int_x^y \cos G(u) \, du \big| \le \frac{2}{\omega(x)}$ với $0 \le x \le y$.
4. Chỉ ra rằng $\sum a_n$ khả tổng (C, 1) với tổng 0. Vì sao như vậy là đủ?
:::

::: exercise exr:taub-least-value {level=2 compute=true}
Bài tập này nói về giá trị nhỏ nhất của $|\hat K(\xi)|$ với $|\xi| \le 20$, theo công thức @eq:taub-kernel-transform.

1. Tính $|\hat K|$ trên lưới $0, 0.1, 0.2, \dots, 20$. Giá trị nhỏ nhất trên lưới là bao nhiêu, và giá trị đó cách giá trị nhỏ nhất $5.0 \cdot 10^{-5}$ bao xa? Sau đó xét từng cực tiểu địa phương trên một lưới mịn hơn và tìm ba cực tiểu sâu nhất.
2. Chỉ ra rằng $\big| |\hat K(\xi)| - |\hat K(\xi')| \big| \le 38 \, |\xi - \xi'|$. Hãy dùng $|K| \le 2$ trên $[0, \sqrt2]$ và @eq:taub-kernel-decay.
3. Một chương trình biết giá trị $|\hat K(\xi)|$ tại một điểm. Chương trình có thể đi sang phải bao xa mà vẫn chắc chắn rằng $|\hat K| \ge m$? Viết một chương trình chứng minh $|\hat K| \ge 4.99 \cdot 10^{-5}$ trên $[-20, 20]$ theo cách này, không tính đến các sai số làm tròn.
4. Giá trị nhỏ nhất với $|\xi| \le 30$ là bao nhiêu?
:::

::: exercise exr:taub-lean {level=3 lean=true}
Chứng minh @thm:taub-tauber-first trong Lean với các số thực $a_n$. Phát biểu sự hội tụ của chuỗi lũy thừa bằng `Summable`, tổng của chuỗi bằng `∑'`, và giới hạn từ bên trái bằng `𝓝[<] 1`. Chứng minh cần bất đẳng thức Bernoulli `one_add_mul_le_pow`, chuỗi hình học `hasSum_geometric_of_lt_one`, và định lý `Filter.Tendsto.cesaro` về các trung bình cộng.
:::

## Cùng trao đổi

- Một nhiệt kế cho trung bình của nhiệt độ trong một giờ vừa qua. Bạn phải biết gì về nhiệt độ thì mới nói được điều gì đó về một phút riêng lẻ? Hãy so sánh câu trả lời của bạn với hai trở ngại trong @sec:taub-opening.
- Định lý của Hardy và Littlewood có một chứng minh bằng đa thức và một chứng minh bằng biến đổi Fourier. Hãy giải thích cho một người bạn rằng bạn sẽ dùng chứng minh nào cho một phương pháp khả tổng mới, và vì sao.
- Trong chứng minh định lý số nguyên tố của chúng tôi, ta biết rằng $\zeta$ không có không điểm nào trên đường thẳng $\operatorname{Re} s = 1$, và không dùng cận nào cho độ lớn của $\zeta$. Phần nào của chứng minh làm công việc còn lại?
