---
title: "Bài tập"
source: content/T3-analytic-number-theory/07-explicit-formula/exercises.md
source_hash: "4e6f5014"
translator: agent
reviewed_by: ""
---

::: exercise exr:anxf-kernel-one {level=1}
Cho $b > 0$ và $T > 0$. Hãy tính chính xác $\frac{1}{2\pi i} \int_{b - iT}^{b + iT} \frac{ds}{s}$, và chứng tỏ rằng nó tiến tới $\frac12$ khi $T \to \infty$. Hãy kiểm tra giá trị với $b = 1$, $T = 5$ trong bảng của Mục 7.2.
:::

::: exercise exr:anxf-residues {level=1}
Hãy tính các thặng dư của $-\frac{\zeta'}{\zeta}(s) \frac{x^s}{s}$ tại $s = 0$ và tại các không điểm tầm thường. Với $x = 2$, hãy so sánh tổng của ba thặng dư đầu tiên tại các không điểm tầm thường với tổng của tất cả các thặng dư đó.
:::

::: exercise exr:anxf-amplitudes {level=1}
Các không điểm từ số 4 đến số 10 có các độ cao $30.4249$, $32.9351$, $37.5862$, $40.9187$, $43.3271$, $48.0052$ và $49.7738$. Với mỗi sóng, hãy tìm biên độ chia cho $\sqrt x$ và chu kỳ theo $\log x$.
:::

::: exercise exr:anxf-unbounded {level=1}
Hãy chứng tỏ rằng $N(T + 1) - N(T)$ không bị chặn.
:::

::: exercise exr:anxf-perron-mobius {level=2}
Hãy áp dụng @thm:anxf-perron cho $M(x) = \sum_{n \le x} \mu(n)$ với $b = 1 + \frac{1}{\log x}$. Hãy chứng tỏ rằng với $x \ge 2$ và $T \ge 2$, sai số là $O\big( \frac{x \log x}{T} + 1 \big)$.
:::

::: exercise exr:anxf-log-mean {level=2}
Hãy chứng tỏ rằng với $x > 1$, trong đó số hạng cuối được tính một nửa nếu $x$ là một lũy thừa nguyên tố,
$$ \sum_{n \le x} \frac{\Lambda(n)}{n} = \log x - \gamma - \lim_{T \to \infty} \sum_{|\gamma_\rho| \le T} \frac{x^{\rho - 1}}{\rho - 1} + \sum_{k = 1}^\infty \frac{x^{-2k - 1}}{2k + 1} . $$
:::

::: exercise exr:anxf-psi-integral {level=2}
Hãy chứng tỏ rằng với $x > 1$,
$$ \int_1^x \psi(t) \, dt = \frac{x^2}{2} - \sum_\rho \frac{x^{\rho + 1}}{\rho(\rho + 1)} - x \log 2\pi + \frac{\zeta'}{\zeta}(-1) - \sum_{k = 1}^\infty \frac{x^{1 - 2k}}{2k(2k - 1)} , $$
trong đó tổng theo các không điểm hội tụ tuyệt đối.
:::

::: exercise exr:anxf-square-sum {level=2}
Đặt $a = 2 + \gamma - \log 4\pi$, trong đó $\gamma$ là hằng số Euler.

1. Hãy chứng tỏ rằng $2 \sum_\rho \operatorname{Re} \frac1\rho = a$, và rằng $\sum_\rho \frac{1}{|\rho|^2} = a = 0.0461914\ldots$ dưới giả thuyết Riemann. Các tổng chạy trên các không điểm ở cả phía trên và phía dưới trục thực.
2. Chỉ giả sử rằng mọi không điểm với $|\gamma_\rho| \le T$ đều có $\beta_\rho = \frac12$. Hãy chứng tỏ rằng
$$ \sum_{|\gamma_\rho| > T} \frac{1}{\gamma_\rho^2} \le \Big( 1 + \frac{1}{T^2} \Big) \Big( a - \sum_{|\gamma_\rho| \le T} \frac{1}{|\rho|^2} \Big) . $$
3. Nhóm $649$ cặp tới $T = 1000$ cho $0.0442601$. Cận trong phần 2 bằng bao nhiêu?
:::

::: exercise exr:anxf-mobius-error {level=2}
Hãy chứng minh phần của @thm:anxf-prime-number-error cho $M(x)$. Hãy bắt đầu từ @exr:anxf-perron-mobius, và dịch tích phân tới $\sigma = 1 - \frac{c}{2 \log(T + 2)}$.
:::

::: exercise exr:anxf-jump {level=2}
Gọi $f(x)$ là giới hạn của $\sum_{|\gamma_\rho| \le T} \frac{x^\rho}{\rho}$ khi $T \to \infty$. Hãy mô tả $f$ ở gần một lũy thừa nguyên tố $p^k$: tìm các giới hạn từ hai phía và giá trị tại $p^k$. Vì sao sự hội tụ ở đó không đều?
:::

::: exercise exr:anxf-landau-sum {level=2}
Cho $x > 1$ cố định, và đặt $\Lambda(x) = 0$ nếu $x$ không phải là số nguyên. Hãy chứng tỏ rằng
$$ \sum_{0 < \gamma_\rho \le T} x^\rho = - \frac{T}{2\pi} \Lambda(x) + O_x(\log^2 T) \qquad (T \ge 2) . $$
Hãy lấy tích phân của $\frac{\zeta'}{\zeta}(s) \, x^s$ quanh hình chữ nhật với $-1 \le \sigma \le 2$ và $1 \le t \le T_1$.
:::

::: exercise exr:anxf-half-plane {level=3}
Gọi $\Theta$ là cận trên đúng của các số $\beta_\rho$.

1. Cho $\frac12 \le \theta < 1$ và giả sử $\psi(x) = x + O(x^\theta)$. Hãy chứng tỏ rằng $\Theta \le \theta$.
2. Hãy chứng tỏ rằng $\psi(x) = x + O(x^\Theta \log^2 x)$.
3. Những $\theta$ nào có thể dùng trong phần 1, nếu ta không biết gì về $\Theta$?
:::

::: exercise exr:anxf-region-from-error {level=3}
Giả sử $\psi(x) = x + O(x e^{-c \sqrt{\log x}})$ với một $c > 0$ nào đó.

1. Hãy tách chuỗi của $-\frac{\zeta'}{\zeta}(s)$ tại $X$ với $\sqrt{\log X} = \frac2c \log(|t| + 2)$. Hãy chứng tỏ rằng $\frac{\zeta'}{\zeta}(s) = O(\log^2 |t|)$ với $1 < \sigma \le 2$ và $|t| \ge 2$.
2. Bằng @prop:anxf-local-sum, hãy suy ra rằng $\beta_\rho \le 1 - \frac{c'}{\log^2 |\gamma_\rho|}$ với mọi không điểm và một $c' > 0$ nào đó.
3. Hãy so sánh miền này với miền mà từ đó ta có số hạng sai số.
:::

::: exercise exr:anxf-short-gaps {level=3}
Hãy chứng tỏ rằng có một hằng số $C$ sao cho mọi đoạn $[T, T + C]$ với $T \ge 0$ đều chứa độ cao của một không điểm.
:::

::: exercise exr:anxf-mean-square {level=3}
Giả sử giả thuyết Riemann đúng. Gọi $m_\rho$ là cấp của không điểm $\rho$. Hãy chứng tỏ rằng
$$ \lim_{X \to \infty} \frac{1}{\log X} \int_2^X \Big( \frac{\psi(x) - x}{\sqrt x} \Big)^2 \, \frac{dx}{x} = \sum_\rho \frac{m_\rho^2}{|\rho|^2} , $$
trong đó tổng cuối cùng chạy trên các không điểm khác nhau. Hãy đặt $x = e^u$, dùng @eq:anxf-truncated với $T = X^2$, và khai triển bình phương.
:::

::: exercise exr:anxf-von-mangoldt {level=4 source=vonmangoldt1895}
Hãy đọc bài báo năm 1895 của von Mangoldt, trong đó công thức cho $\psi(x)$ được chứng minh lần đầu tiên.

1. Ông lấy những sự kiện nào về các không điểm từ Hadamard, và ông tự chứng minh những sự kiện nào?
2. Ông chứng minh như thế nào rằng tổng theo các không điểm hội tụ? Hãy so sánh với @lem:anxf-good-heights và công thức Perron.
3. Từ công thức này, ông đi tới công thức Riemann cho số các số nguyên tố như thế nào?
:::

::: exercise exr:anxf-compute {level=2 compute=true}
Hãy tính $\psi_0(x)$ từ $300$ cặp không điểm đầu tiên với $x = 2.1, 2.2, \dots, 1000$. Hãy tìm sai số lớn nhất. Sau đó hãy tìm sai số lớn nhất với các $x$ cách mọi lũy thừa nguyên tố ít nhất là $\frac12$. Hãy so sánh với $\frac xT$, trong đó $T = 541.8$.
:::

::: exercise exr:anxf-lean {level=2 lean=true}
Mathlib có một định lý nói rằng một tập compact chỉ chứa hữu hạn không điểm của hàm zeta, `IsCompact.inter_riemannZetaZeros_finite`. Trong Lean, hãy suy ra rằng với mỗi số thực $T$, chỉ có hữu hạn không điểm với $0 \le \sigma \le 1$ và $|t| \le T$, và do đó $N(T)$ là một số hữu hạn.
:::

## Thảo luận

- Hãy giải thích cho một người bạn làm sao một danh sách các số như $14.13$, $21.02$ và $25.01$ có thể biết các số nguyên tố.
- "Giả thuyết Riemann nói rằng các số nguyên tố đều đặn hết mức có thể." Định lý nào của chương này làm cho câu nói đó trở nên chính xác?
- Dự án: tạo một âm thanh từ $50$ sóng đầu tiên, với $\log x$ là thời gian. Bạn nghe thấy gì tại một lũy thừa nguyên tố?
