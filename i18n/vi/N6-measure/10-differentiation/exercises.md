---
title: "Bài tập"
source: content/N6-measure/10-differentiation/exercises.md
source_hash: "a38efe11"
translator: agent
reviewed_by: ""
---

::: exercise exr:ldiff-indicator-maximal {level=1}
Cho $f = \mathbf{1}_{[0, 1]}$ trên $\mathbb{R}$. Tìm $Mf(x)$ với mọi $x$. Kiểm tra rằng $Mf$ nửa liên tục dưới, và $Mf$ không khả tích.
:::

::: exercise exr:ldiff-step-points {level=1}
Cho $f = \sum_{i=1}^{k} c_i \mathbf{1}_{[t_{i-1}, t_i)}$ là một hàm bậc thang với $t_0 < t_1 < \dots < t_k$. Tìm mọi điểm Lebesgue của $f$.
:::

::: exercise exr:ldiff-square-corner {level=1}
Cho $E = [0, 1]^2$ trong $\mathbb{R}^2$. Tìm giới hạn của $m(E \cap B(x, r)) / m(B(x, r))$ khi $r \to 0$ tại góc $x = (0, 0)$ và tại điểm $x = (\frac12, 0)$ trên một cạnh.
:::

::: exercise exr:ldiff-sqrt {level=1}
Chứng tỏ rằng $F(x) = \sqrt{x}$ liên tục tuyệt đối trên $[0, 1]$, nhưng không phải là hàm Lipschitz ở đó.
:::

::: exercise exr:ldiff-maximal-log {level=2}
Cho $f(x) = \frac{1}{x \log^2 x}$ với $0 < x < \frac12$ và $f = 0$ ở những chỗ khác. Chứng tỏ rằng $f \in L^1(\mathbb{R})$, và $Mf(x) \ge \frac{1}{2x \lvert \log x \rvert}$ với $0 < x < \frac14$. Suy ra rằng $Mf$ không khả tích địa phương.
:::

::: exercise exr:ldiff-two-indicators {level=2}
Cho $f = \mathbf{1}_{[0, 1]} + \mathbf{1}_{[2, 3]}$. Tìm $Mf(\frac32)$ và $Mf(x)$ với $x \ge 3$. Với $0 < \alpha \le \frac14$, tìm $m\{Mf > \alpha\}$ và so sánh nó với cận của @thm:ldiff-maximal-inequality.
:::

::: exercise exr:ldiff-window-average {level=2}
Cho $\varphi = \frac12 \mathbf{1}_{[-1, 1]}$ trên $\mathbb{R}$ và $\varphi_\varepsilon(x) = \varepsilon^{-1} \varphi(x / \varepsilon)$. Chứng tỏ rằng $f * \varphi_\varepsilon(x) = A_\varepsilon f(x)$. Với $f = \mathbf{1}_{[0, 1]}$, tìm giới hạn của $f * \varphi_\varepsilon(0)$ khi $\varepsilon \to 0$.
:::

::: exercise exr:ldiff-ac-bv {level=2}
Chứng tỏ rằng một hàm liên tục tuyệt đối trên $[a, b]$ có biến phân bị chặn. Sau đó tìm một hàm có biến phân bị chặn trên $[0, 1]$ mà không liên tục tuyệt đối.
:::

::: exercise exr:ldiff-half-density {level=2}
Cho $E \subseteq \mathbb{R}$ đo được, và giả sử rằng $\frac{m(E \cap I)}{m(I)} \le \frac12$ với mọi khoảng mở bị chặn $I$. Chứng tỏ rằng $m(E) = 0$.
:::

::: exercise exr:ldiff-jump-derivative {level=2}
Cho $J(x) = \sum_{k} d_k \mathbf{1}_{[x_k, \infty)}(x)$ với $d_k > 0$, $\sum_k d_k < \infty$ và các điểm $x_k$ khác nhau. Dùng @prop:ldiff-measure-derivative để chứng tỏ rằng $J' = 0$ hầu khắp nơi.
:::

::: exercise exr:ldiff-vitali-proof {level=3}
Chứng minh phần 2 của @thm:ldiff-vitali-lemma. Cho $R < \infty$ là cận trên đúng của các bán kính. Xếp các hình cầu vào các lớp có bán kính trong $(2^{-j-1} R, 2^{-j} R]$. Lần lượt chọn một họ con rời nhau tối đại trong mỗi lớp, và chứng tỏ rằng mỗi hình cầu $B$ giao một hình cầu được chọn $B'$ với $B \subseteq 5B'$.
:::

::: exercise exr:ldiff-dyadic-maximal {level=3}
Với $f \in L^1(\mathbb{R})$, cho $M_d f(x)$ là cận trên đúng của các trung bình của $\lvert f \rvert$ trên các khoảng nhị phân $[j 2^{-k}, (j + 1) 2^{-k})$ chứa $x$, với $k \in \mathbb{Z}$. Chứng tỏ rằng $m\{M_d f > \alpha\} \le \frac{1}{\alpha} \lVert f \rVert_1$. Dùng các khoảng nhị phân tối đại có trung bình lớn hơn $\alpha$.
:::

::: exercise exr:ldiff-lp-points {level=3}
Cho $1 \le p < \infty$, và cho $f$ đo được với $\lvert f \rvert^p \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Chứng tỏ rằng với hầu hết mọi $x$, $A_r(\lvert f - f(x) \rvert^p)(x) \to 0$ khi $r \to 0$. Áp dụng @thm:ldiff-lebesgue-differentiation cho $\lvert f - q \rvert^p$ với mỗi số hữu tỉ $q$.
:::

::: exercise exr:ldiff-ftc-proof {level=3}
Cho $F$ liên tục tuyệt đối trên $[a, b]$. Chứng tỏ rằng $V_a^b(F) = \int_a^b \lvert F' \rvert$, điều này mở rộng @eq:bv-variation-integral. Dùng hàm biến phân $v$ trong chứng minh của @thm:ldiff-ftc.
:::

::: exercise exr:ldiff-hardylittlewood1930 {level=4 source=hardylittlewood1930}
Hardy và Littlewood [@hardylittlewood1930] lấy trung bình trên các khoảng có một đầu mút tại $x$. Cho $M^+ f(x) = \sup_{h > 0} \frac1h \int_x^{x + h} \lvert f \rvert$. Với $f \in L^1(\mathbb{R})$ và $\alpha > 0$, chứng tỏ rằng $m\{M^+ f > \alpha\} \le \frac{1}{\alpha} \lVert f \rVert_1$, với hằng số $1$. Áp dụng bổ đề mặt trời mọc của F. Riesz cho $G(x) = \int_0^x \lvert f \rvert - \alpha x$.
:::

::: exercise exr:ldiff-vitali1908 {level=4 source=vitali1908}
Vitali [@vitali1908] chứng minh một định lý phủ cho một phủ Vitali: một họ $\mathcal{V}$ các khoảng đóng có độ dài dương sao cho mỗi $x \in E$ nằm trong các khoảng của $\mathcal{V}$ có độ dài nhỏ tùy ý. Cho $E \subseteq \mathbb{R}$ bị chặn. Chứng tỏ rằng có các khoảng rời nhau $I_1, I_2, \dots$ trong $\mathcal{V}$ với $m(E \setminus \bigcup_k I_k) = 0$. Chọn $I_{k+1}$ có độ dài lớn hơn một nửa độ dài lớn nhất vẫn còn có thể chọn, và dùng $5 I_k$.
:::

::: exercise exr:ldiff-compute {level=2 compute=true}
Với gói Go `maximal`, gói này cài đặt @alg:ldiff-maximal, lấy dãy `Sparse(1000, 0.01, 1)` gồm các số không và số một. Đếm các điểm có $Ma > \alpha$ với $\alpha = 0.05$, $0.1$, $0.25$ và $0.5$. So sánh các kết quả đếm với cận rời rạc $\frac{3}{\alpha} \sum_j \lvert a_j \rvert$.
:::

::: exercise exr:ldiff-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng trung bình của một hằng số trên một hình cầu $B(x, r)$ trong $\mathbb{R}$ với $r > 0$ là chính hằng số đó. Sau đó tìm phát biểu của @thm:ldiff-lebesgue-differentiation cho một họ Vitali.
:::
