---
title: "Bài tập"
source: content/C6-signal-processing/07-wavelets/exercises.md
source_hash: "f2dbc8b8"
translator: agent
reviewed_by: ""
---

::: exercise exr:wvlt-haar-four {level=1}
Tính biến đổi Haar của $(2, 6, 5, 1)$ bằng hai bước của @eq:wvlt-haar-step, và kiểm tra năng lượng.
:::

::: exercise exr:wvlt-rebuild {level=1}
Một bản ghi có độ dài $4$ có trung bình cuối là $6$, hiệu cuối là $-2$, và các hiệu của bước đầu là $(\sqrt2, 0)$, tất cả với các thừa số của @eq:wvlt-haar-step. Tìm bản ghi.
:::

::: exercise exr:wvlt-count {level=1}
Cho $f$ là hằng trên đường thẳng trừ tại một bước nhảy, và cho $\psi$ là sóng con của một bộ lọc có $L$ hệ số như trong @thm:wvlt-cohen. Với $L = 2$, $4$ và $8$, có bao nhiêu hệ số $\langle \psi_{j, k}, f \rangle$ với $0 \le j < 10$ có thể khác không?
:::

::: exercise exr:wvlt-haar-step {level=2}
Chứng minh @prop:wvlt-haar-step.
:::

::: exercise exr:wvlt-haar-error {level=2}
Cho $|f(x) - f(y)| \le K|x - y|$ trên $[0, 1]$, và cho $P_j f$ nhận các giá trị trung bình của $f$ trên các khoảng có độ dài $2^{-j}$. Chứng tỏ rằng $\lVert f - P_j f \rVert \le \frac{K}{\sqrt{12}} \, 2^{-j}$ trong $L^2([0, 1])$, với dấu bằng cho $f(x) = Kx$. Với hàm của @ex:wvlt-jump-third, sai số là bao nhiêu?
:::

::: exercise exr:wvlt-spline {level=2}
B-spline bậc hai là $\varphi = \mathbf{1}_{[0, 1)} * \mathbf{1}_{[0, 1)} * \mathbf{1}_{[0, 1)}$. Tìm phương trình tinh chỉnh của nó, bộ lọc $h$ và cấp của không điểm của $m_0$ tại $\pi$. Các bản dời có trực chuẩn không?
:::

::: exercise exr:wvlt-orthogonal-hat {level=2}
Cho $\varphi$ là hàm mái nhà của @ex:wvlt-hat và $\hat\varphi_{\perp} = \hat\varphi/\sqrt F$. Chứng tỏ rằng $\varphi_\perp$ thỏa mãn một phương trình tinh chỉnh, tìm hàm $m_0$ của nó, và kiểm tra @eq:wvlt-cmf.
:::

::: exercise exr:wvlt-check-four {level=2}
Kiểm tra bằng tay rằng bộ lọc @eq:wvlt-four có tổng $\sqrt2$, rằng nó thỏa mãn @eq:wvlt-cmf-taps, và rằng $\sum_n g[n] = \sum_n n \, g[n] = 0$. Vì sao điều này cho các chi tiết $0$ trên một đoạn dốc?
:::

::: exercise exr:wvlt-lifting {level=2}
Chứng minh @prop:wvlt-lifting.
:::

::: exercise exr:wvlt-lifting-filters {level=2}
Viết @eq:wvlt-lifting-five-three dưới dạng $s[k] = \sum_n u[n] \, x[2k + n]$ và $d[k] = \sum_n v[n] \, x[2k + n]$. Chứng tỏ rằng $x[n] = \alpha n + \beta$ cho $d = 0$ và $s[k] = x[2k]$.
:::

::: exercise exr:wvlt-symmetric {level=3}
Chứng minh @prop:wvlt-symmetric theo ba bước.

1. Dùng @eq:wvlt-cmf-taps với hệ số khác không đầu tiên và cuối cùng để chứng tỏ rằng $M$ lẻ.
2. Cho $e[k] = h[2k]$ và $o[k] = h[2k + 1]$. Chứng tỏ rằng $|\hat e| = |\hat o|$ và suy ra $|\hat e|^2 = \frac12$ tại mọi tần số.
3. Chứng tỏ rằng $e$ chỉ có một hệ số khác không.
:::

::: exercise exr:wvlt-six-taps {level=3}
Tìm bộ lọc có $6$ hệ số với $p = 3$ ở dạng đóng. Viết $r(\omega) = \alpha + \beta e^{-i\omega} + \gamma e^{-2i\omega}$ và bắt đầu với một phương trình cho $\alpha + \gamma$.
:::

::: exercise exr:wvlt-partition {level=3}
Cho $h$ là một bộ lọc hữu hạn với $m_0(0) = 1$ và $m_0(\pi) = 0$, và cho $\varphi \in L^2(\mathbb{R})$ có giá bị chặn thỏa mãn @eq:wvlt-refinement và $\int \varphi = 1$. Cho $S(x) = \sum_k \varphi(x - k)$. Chứng tỏ rằng $S(x) = S(2x)$ với hầu hết $x$, và từ các hệ số Fourier của $S$ suy ra $S = 1$ hầu khắp nơi. Đây là @prop:wvlt-strang-fix với $p = 1$ mà không cần tích vô hạn.
:::

::: exercise exr:wvlt-two-dimensions {level=3}
Chứng minh @prop:wvlt-two-dimensions.
:::

::: exercise exr:wvlt-cohen {level=4 source=cohen1990}
Chứng minh điều kiện Cohen, như đã phát biểu sau @ex:wvlt-stretched, cho một bộ lọc gương liên hợp hữu hạn có tổng $\sqrt2$.

1. Giả sử có một tập $K$ như vậy. Thay đổi chứng minh của @thm:wvlt-cohen: cắt các tích hữu hạn tại $2^n K$ thay cho một khoảng, và chứng tỏ rằng các bản dời của $\varphi$ là trực chuẩn.
2. Giả sử các bản dời là trực chuẩn. Dùng $\sum_k |\hat\varphi(\xi + k)|^2 = 1$ và tính liên tục của $\hat\varphi$ để tìm một tập $K$ mà trên đó biến đổi không có không điểm.
3. Chứng tỏ rằng không có tập $K$ nào cho bộ lọc của @ex:wvlt-stretched.
:::

::: exercise exr:wvlt-symmetric-pairs {level=4 source=cohendaubechiesfeauveau1992}
Cho $1 \le q < p$, $y = \sin^2 \frac\omega2$, $m_0 = (1 - y)^q$ và $\tilde m_0 = (1 - y)^{p - q} B_p(y)$ với $B_p$ từ @eq:wvlt-smallest.

1. Chứng tỏ rằng @eq:wvlt-two-filters đúng. Hai bộ lọc đối xứng này có bao nhiêu hệ số? $\psi$ và $\tilde\psi$ có bao nhiêu mômen triệt tiêu, nếu chúng tồn tại?
2. Chứng tỏ rằng tích @eq:wvlt-product của $m_0$ là $(\operatorname{sinc} \xi)^{2q}$.
3. Cho $p = 2$ và $q = 1$. Chứng tỏ rằng $B_2(y) \, B_2(4y(1 - y)) < 6.5$ trên $[0, 1]$. Suy ra rằng tích của $\tilde m_0$ không vượt quá $C |\xi|^{-0.64}$ với $|\xi| \ge 1$, nên $\tilde\varphi \in L^2(\mathbb{R})$.
4. Với cặp này, chứng tỏ rằng $\langle \tilde\varphi, \varphi(\cdot - k) \rangle$ là $1$ khi $k = 0$ và $0$ khi $k \ne 0$.
:::

::: exercise exr:wvlt-compute {level=2 compute=true}
Tính các bộ lọc của @thm:wvlt-daubechies với $p = 2, \dots, 10$ từ các không điểm của $B_p$. In ra sai số lớn nhất trong các phương trình @eq:wvlt-cmf-taps và trong $\sum_n n^m g[n] = 0$ với $m < p$. Vì sao sai số thứ hai tăng theo $p$?
:::

::: exercise exr:wvlt-lean {level=1 lean=true}
Phát biểu và chứng minh trong Lean 4 với Mathlib rằng $\big( \frac{a + b}{\sqrt2} \big)^2 + \big( \frac{a - b}{\sqrt2} \big)^2 = a^2 + b^2$ với $a$, $b$ thực. Các bổ đề `div_pow` và `Real.sq_sqrt` cùng tactic `ring` là đủ.
:::

::: lean exr:wvlt-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn các số $7$, $-2$, $-1$, $3$, $-1$, $-2$, $1$, $1$ mô tả tín hiệu khối như thế nào, và bạn sẽ bỏ số nào trước tiên.
- Thảo luận với nhóm của bạn: một sóng con có nhiều mômen triệt tiêu, hay một sóng con ngắn? Hãy nghĩ đến tiếng nói, đến một bức ảnh chụp và đến đường ghi nhịp tim.
- Dạy chứng minh của @thm:wvlt-daubechies như một câu chuyện về một đa thức theo $y$.
- Dự án: biến đổi một bức ảnh chụp bằng cặp có 5 và 3 hệ số, đặt các chi tiết nhỏ bằng $0$, và tìm những sai lệch đầu tiên mà mắt bạn thấy được.
