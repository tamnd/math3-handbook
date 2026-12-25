---
title: "Bài tập"
source: content/N13-harmonic-analysis/09-weights/exercises.md
source_hash: "82082b8f"
translator: agent
reviewed_by: ""
---

::: exercise exr:hwt-two-values {level=1}
Cho $w = a$ trên $[0, \frac12)$ và $w = b$ trên $[\frac12, 1]$ với $a, b > 0$. Tính tích của các trung bình trong @eq:hwt-ap với khoảng $[0, 1]$, trước hết với $p = 2$ rồi với mọi $p > 1$.
:::

::: exercise exr:hwt-dual {level=1}
Từ định nghĩa, chứng minh rằng $w \in A_p$ kéo theo $w^{1 - p'} \in A_{p'}$. Đặc trưng của $w^{1-p'}$ là gì? Kiểm tra câu trả lời của bạn với $w = |x|$, $p = 3$ và khoảng $[0, 1]$.
:::

::: exercise exr:hwt-constant {level=1}
Chứng minh rằng $[w]_{A_2} \ge 1$ với mỗi hàm trọng. Chứng minh rằng $[w]_{A_2} = 1$ chỉ khi $w$ bằng một hằng số hầu khắp nơi.
:::

::: exercise exr:hwt-dilation {level=1}
Cho $w \in A_p$, $r > 0$ và $W(x) = w(rx)$. Tìm $[W]_{A_p}$.
:::

::: exercise exr:hwt-power {level=2}
Chứng minh @prop:hwt-power. Trước hết chứng minh rằng $|x|^{-b} \in A_1$ với $0 \le b < n$.
:::

::: exercise exr:hwt-nested {level=2}
Cho $1 < p < q < \infty$. Chứng minh rằng $[w]_{A_q} \le [w]_{A_p}$ với mỗi hàm trọng $w$. Vậy $A_p \subseteq A_q$. Với những $q$ nào thì $|x|^{1/2}$ trên đường thẳng thuộc $A_q$?
:::

::: exercise exr:hwt-doubling {level=2}
Cho $w \in A_p$ với $1 \le p < \infty$. Chứng minh rằng $w(rQ) \le r^{np} \, [w]_{A_p} \, w(Q)$ với mỗi hình lập phương $Q$ và $r \ge 1$. Chứng minh thêm rằng $w(\mathbb{R}^n) = \infty$.
:::

::: exercise exr:hwt-jump-general {level=2}
Cho $w$ là hàm trọng của @ex:hwt-jump với $t > 1$. Tìm $[w]_{A_1}$. Chứng minh rằng $2^{-p} \, t \le [w]_{A_p} \le t$ với $1 < p < \infty$.
:::

::: exercise exr:hwt-small-power {level=2}
Cho $w \in A_p$ với $1 < p < \infty$ và cho $0 < s < 1$. Chứng minh rằng $w^s \in A_p$ với $[w^s]_{A_p} \le [w]_{A_p}^s$.
:::

::: exercise exr:hwt-log {level=3}
Chứng minh @prop:hwt-log.
:::

::: exercise exr:hwt-necessary {level=3}
Chứng minh @prop:hwt-necessary. Dùng các khoảng kề nhau $I$ và $J$ có cùng độ dài.
:::

::: exercise exr:hwt-riesz {level=3}
Cho $w = |x|^a$ trên $\mathbb{R}^n$ với $a = n(p - 1)$ và $1 < p < \infty$. Chứng minh rằng không phép biến đổi Riesz nào thỏa mãn $\lVert R_j f \rVert_{L^p(w)} \le C \lVert f \rVert_{L^p(w)}$ với mọi hàm bị chặn $f$ có giá compact.
:::

::: exercise exr:hwt-fefferman-stein {level=3}
Suy ra @thm:hlp-fefferman-stein từ @cor:hwt-vector.
:::

::: exercise exr:hwt-sharp-exponent {level=3}
Giả sử $\lVert Mf \rVert_{L^p(w)} \le C \, [w]_{A_p}^s \, \lVert f \rVert_{L^p(w)}$ trên đường thẳng với mọi $w \in A_p$ và mọi $f$. Chứng minh rằng $s \ge \frac{1}{p-1}$. Với $\delta > 0$ nhỏ hãy lấy $w = |x|^{(1 - \delta)(p-1)}$ và $f = |x|^{-1 + \delta} \, 1_{[0, 1]}$.
:::

::: exercise exr:hwt-rubio-de-francia {level=4 source=rubiodefrancia1984}
Cho $2 < p < \infty$ và $s = (\frac p2)'$. Cho $\mathcal{T}$ là một tập các toán tử trên $L^p(\mathbb{R}^n)$ với $|T(cf)| = |c| \, |Tf|$, và cho $B > 0$.

1. Chứng minh rằng các khẳng định sau tương đương.
   - Với mọi cách chọn hữu hạn $T_1, \dots, T_N \in \mathcal{T}$ và $f_1, \dots, f_N \in L^p$: $\ \big\lVert (\sum_j |T_j f_j|^2)^{1/2} \big\rVert_p \le B \, \big\lVert (\sum_j |f_j|^2)^{1/2} \big\rVert_p$.
   - Với mỗi $u \ge 0$ trong $L^s$ có $U \ge 0$ với $\lVert U \rVert_s \le \lVert u \rVert_s$ và $\int |Tf|^2 \, u \, dx \le B^2 \int |f|^2 \, U \, dx$ với mọi $T \in \mathcal{T}$ và $f \in L^p$.
2. Giả sử các khẳng định này đúng. Chứng minh rằng mỗi $u \ge 0$ trong $L^s$ có một hàm trội $W \ge u$ với $\lVert W \rVert_s \le 2 \lVert u \rVert_s$ và $\int |Tf|^2 \, W \, dx \le 2B^2 \int |f|^2 \, W \, dx$ với mọi $T \in \mathcal{T}$ và $f \in L^p$. Điều này nói gì với $\mathcal{T} = \{H\}$ trên đường thẳng?
:::

::: exercise exr:hwt-a2-theorem {level=4 source=lerner2013}
1. Cho $f \ge 0$ bị chặn và có giá compact. Tìm một họ thưa $\mathcal{S}$ các hình lập phương nhị phân với hằng số $\frac12$ và $M_d f \le 2^{n+1} \mathcal{A}_{\mathcal{S}} f$.
2. Suy ra @eq:hwt-a2-theorem từ @eq:hwt-domination.
3. Chứng minh rằng cận $\lVert Hf \rVert_{L^2(w)} \le C \, [w]_{A_2}^s \, \lVert f \rVert_{L^2(w)}$ với mọi $w \in A_2$ đòi hỏi $s \ge 1$.
:::

::: exercise exr:hwt-compute-hilbert {level=2 compute=true}
Biến đổi Hilbert rời rạc của một dãy $x$ là $\frac1\pi \sum_{j \ne i} \frac{x_j}{i - j}$, $i \in \mathbb{Z}$. Cho $w_i = |i|^a$ với $i \ne 0$ và $w_0 = 1$. Với các dãy trên $-N, \dots, N$ hãy tính các cận dưới của chuẩn của nó trên $\ell^2$ với hàm trọng $w$, với $a = 0, \pm 0.5, 0.8, 0.9$ và $N = 100, 200, 400$. So sánh chúng với $\frac{1}{1 - a^2}$. Vì sao các số với $a = 0.9$ vẫn tăng theo $N$?
:::

::: exercise exr:hwt-lean {level=2 lean=true}
Cho $w_1, \dots, w_n > 0$ với $n \ge 1$. Chứng minh trong Lean rằng tích của trung bình của các $w_i$ và trung bình của các $\frac{1}{w_i}$ ít nhất là $1$, và nó bằng $1$ khi và chỉ khi mọi $w_i$ bằng nhau.
:::

::: lean exr:hwt-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao điều kiện $A_2$ so sánh trung bình của $w$ với trung bình của $\frac1w$.
- Thảo luận: những chứng minh nào của chương này dùng bất đẳng thức Hölder ngược, và những chứng minh nào chỉ dùng điều kiện $A_p$ trong mỗi hình lập phương?
- Dự án: lấy lượng mưa hằng ngày trong một năm, cộng thêm một hằng số nhỏ. Tính đặc trưng với $p = 2$. Nó đạt được trong khối ngày nào?
