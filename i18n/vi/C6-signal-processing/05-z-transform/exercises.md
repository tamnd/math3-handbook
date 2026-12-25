---
title: "Bài tập"
source: content/C6-signal-processing/05-z-transform/exercises.md
source_hash: "a556007d"
translator: agent
reviewed_by: ""
---

::: exercise exr:ztrf-taps {level=1}
Tìm biến đổi z của các hệ số $(1, 2, 1)$ và các không điểm của nó. Bộ lọc loại bỏ tần số nào?
:::

::: exercise exr:ztrf-growing {level=1}
Tìm biến đổi z và miền hội tụ của $x[n] = 2^n$ với $n \ge 0$, $x[n] = 0$ với $n < 0$. Tín hiệu $x$ có biến đổi $\hat x$ không?
:::

::: exercise exr:ztrf-is-it-stable {level=1}
Bộ lọc $y[n] = 1.5\, y[n-1] - 0.5\, y[n-2] + x[n]$ có ổn định không? Tìm một đầu vào bị chặn cho đầu ra không bị chặn, nếu có.
:::

::: exercise exr:ztrf-shift {level=2}
Chứng minh @prop:ztrf-rules[(a)].
:::

::: exercise exr:ztrf-polynomial-factor {level=2}
Tìm một bộ lọc đệ quy có đáp ứng xung $h[n] = n^2\, 2^{-n}$ với $n \ge 0$. Dùng @prop:ztrf-rules[(c)] hai lần.
:::

::: exercise exr:ztrf-triangle {level=2}
Dùng @alg:ztrf-schur-cohn để chứng tỏ rằng $y[n] = a_1 y[n-1] + a_2 y[n-2] + x[n]$ với $a_1$, $a_2$ thực là ổn định khi và chỉ khi $|a_2| < 1$ và $|a_1| < 1 - a_2$.
:::

::: exercise exr:ztrf-all-pass {level=2}
Chứng minh @prop:ztrf-all-pass. Với (b), hãy tính $|z^{-1} - \bar p|^2 - |1 - p z^{-1}|^2$. Với (c), hãy viết $H_p(e^{i\omega}) = e^{-i\omega}\, \bar u / u$ với $u = 1 - p e^{-i\omega}$.
:::

::: exercise exr:ztrf-notch-60 {level=2}
Viết bộ lọc đệ quy chặn dải hẹp tại 60 Hz với 8000 mẫu mỗi giây và $r = 0.99$. Độ lợi của nó tại 50 Hz là bao nhiêu? Sau bao nhiêu mẫu thì $r^n$ giảm xuống $1$ phần trăm, với $r = 0.99$ và với $r = 0.995$?
:::

::: exercise exr:ztrf-causal-or-stable {level=2}
Tìm tín hiệu nhân quả và tín hiệu thuộc $\ell^1$ có biến đổi $\frac{1}{(1 - 0.5/z)(1 - 2/z)}$. Có một tín hiệu nào mang cả hai tính chất không?
:::

::: exercise exr:ztrf-three-factors {level=2}
Tìm mọi bộ lọc thực có ba hệ số và có bình phương độ lợi $33 + 40\cos\omega + 8\cos 2\omega$. Bộ lọc nào trong số đó có pha tối thiểu?
:::

::: exercise exr:ztrf-energy {level=3}
Chứng minh @eq:ztrf-energy-step, trường hợp một cặp không điểm trong @prop:ztrf-energy-delay. Hãy viết $h_n$ và $\tilde h_n$ theo các hệ số $f_n$ và $f_{n-1}$ của $F$.
:::

::: exercise exr:ztrf-bilinear {level=3}
Chứng minh @prop:ztrf-bilinear.
:::

::: exercise exr:ztrf-butterworth {level=3}
Chứng minh @prop:ztrf-butterworth. Trước hết hãy chứng tỏ rằng $Q(s)\, Q(-s) = 1 + \big( \frac{s}{i\Omega_c} \big)^{2N}$ với mọi $s \in \mathbb{C}$.
:::

::: exercise exr:ztrf-sensitivity {level=3}
Chứng minh @prop:ztrf-sensitivity. Hãy đếm các nghiệm gần $p$ bằng định lý Rouché. Sau đó viết $P(z) = (z - p)\, S(z)$ và so sánh các giá trị tại $p$ và tại $\tilde p$.
:::

::: exercise exr:ztrf-schur-algorithm {level=4 source=schur1917b}
Cho $f$ chỉnh hình với $|f| \le 1$ trong hình tròn đơn vị mở, và cho $\gamma_0 = f(0)$ có $|\gamma_0| < 1$. Đặt $f_1(z) = \dfrac{f(z) - \gamma_0}{z\, (1 - \bar\gamma_0 f(z))}$.

1. Chứng tỏ rằng $|f_1| \le 1$ trong hình tròn. Vậy ta lặp lại được bước này, và nó cho các số $\gamma_0, \gamma_1, \dots$
2. Lấy $f = P/P^*$ với một đa thức monic $P$ có mọi nghiệm nằm trong hình tròn mở. Chứng tỏ rằng $f_1 = Q/Q^*$ với đa thức $Q$ của @eq:ztrf-schur-step.
3. Đọc trong tài liệu gốc xem với những $f$ nào thì quá trình kết thúc, và viết một báo cáo về những gì các số $\gamma_n$ nói về $f$.
:::

::: exercise exr:ztrf-fejer-bound {level=4 source=fejer1916}
Cho $1 + \lambda_1 \cos t + \dots + \lambda_n \cos nt \ge 0$ với mọi $t$. Fejér chứng minh $|\lambda_1| \le 2\cos\frac{\pi}{n+2}$.

1. Chứng minh trực tiếp trường hợp $n = 1$.
2. Dùng @thm:ztrf-fejer-riesz để viết $\lambda_1$ theo các hệ số của một thừa số. Sau đó chứng minh cận này, và tìm một tổng đạt dấu bằng với $n = 2$.
3. Viết một báo cáo về các cận khác trong bài báo được suy ra theo cách này.
:::

::: exercise exr:ztrf-rounding-run {level=2 compute=true}
Làm tròn các hệ số đệ quy của bộ lọc bậc 8 ở Mục 5.8 đến $3$, $4$, $5$ và $6$ chữ số thập phân, ở dạng trực tiếp và ở dạng các khâu. In ra môđun lớn nhất của một cực điểm trong mỗi trường hợp.
:::

::: exercise exr:ztrf-lean {level=2 lean=true}
Chứng minh trong Lean rằng $5 + 4\cos x = |2 + e^{ix}|^2$ với $x$ thực. Dùng `Complex.sq_norm` và `Complex.normSq_apply`.
:::

::: lean exr:ztrf-lean
:::

## Cùng trao đổi

- Một người bạn nói: "Bộ lọc có một cực điểm tại $2$, nhưng không điểm tại $2$ đã khử nó. Vậy là an toàn." Bạn trả lời thế nào?
- Hãy giảng bằng lời của bạn vì sao một công thức có thể thuộc về hai tín hiệu.
- Dự án: dùng một chương trình để xóa tiếng vọng khỏi bản ghi một tiếng vỗ tay, và trình bày cả hai đồ thị.
