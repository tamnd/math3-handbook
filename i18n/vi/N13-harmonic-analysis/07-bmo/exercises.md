---
title: "Bài tập"
source: content/N13-harmonic-analysis/07-bmo/exercises.md
source_hash: "fa7c5604"
translator: agent
reviewed_by: ""
---

::: exercise exr:hbm-half-space {level=1}
Cho $f$ là hàm chỉ thị của nửa không gian $\{x_1 > 0\}$ trong $\mathbb{R}^n$. Chứng minh rằng dao độ trung bình trên $Q$ là $2 \theta (1 - \theta)$, ở đó $\theta$ là tỉ phần của $Q$ trong nửa không gian. Tìm $\lVert f \rVert_{\mathrm{BMO}}$.
:::

::: exercise exr:hbm-dilation {level=1}
Cho $f \in \mathrm{BMO}(\mathbb{R}^n)$, $r > 0$ và $g(x) = f(rx)$. Chứng minh rằng $\lVert g \rVert_{\mathrm{BMO}} = \lVert f \rVert_{\mathrm{BMO}}$. Khẳng định tương ứng trong $L^p$ là gì?
:::

::: exercise exr:hbm-linear {level=1}
Tính dao độ trung bình của $f(x) = x$ trên mỗi khoảng. Có phải $f \in \mathrm{BMO}(\mathbb{R})$ không?
:::

::: exercise exr:hbm-bounded {level=1}
Cho $f$ thực với $a \le f \le b$. Chứng minh rằng $\lVert f \rVert_{\mathrm{BMO}} \le \frac{b - a}{2}$. Vậy $\lVert f \rVert_{\mathrm{BMO}} \le \lVert f \rVert_\infty$. Chứng minh rằng đẳng thức xảy ra với $f = \operatorname{sgn}$ trên đường thẳng.
:::

::: exercise exr:hbm-absolute {level=2}
Chứng minh rằng $\lVert \, |f| \, \rVert_{\mathrm{BMO}} \le 2 \lVert f \rVert_{\mathrm{BMO}}$. Tìm một hàm thực $f$ trên đường thẳng với $|f| \in \mathrm{BMO}$ và $f \notin \mathrm{BMO}$.
:::

::: exercise exr:hbm-max {level=2}
Cho $f$ và $g$ là các hàm thực trong BMO. Chứng minh rằng $\lVert \max(f, g) \rVert_{\mathrm{BMO}} \le \frac32 \big( \lVert f \rVert_{\mathrm{BMO}} + \lVert g \rVert_{\mathrm{BMO}} \big)$.
:::

::: exercise exr:hbm-drift {level=2}
Cho $Q \subseteq R$ là hai hình lập phương bất kỳ và $f \in \mathrm{BMO}(\mathbb{R}^n)$. Chứng minh rằng
$$ |f_Q - f_R| \le 2^n \Big( 1 + \log_2 \frac{\ell(R)}{\ell(Q)} \Big) \lVert f \rVert_{\mathrm{BMO}} . $$
Dùng $\log |x|$ để chứng minh rằng sự tăng theo $\ell(R) / \ell(Q)$ không thể chậm hơn.
:::

::: exercise exr:hbm-complete {level=2}
Chứng minh @prop:hbm-complete.
:::

::: exercise exr:hbm-growth {level=2}
Cho $f \in \mathrm{BMO}(\mathbb{R}^n)$ và $s > 2$. Chứng minh rằng
$$ \int_{\mathbb{R}^n} \frac{|f(x)|}{(1 + |x|)^n \, (\log (2 + |x|))^s} \, dx < \infty . $$
Chứng minh rằng $s = 2$ là không đủ. Suy ra rằng $|x|^a$ không thuộc BMO với $a > 0$.
:::

::: exercise exr:hbm-polynomial {level=3}
Cho $P$ là một đa thức một biến với hệ số phức và có bậc $d \ge 1$. Chứng minh rằng $\log |P|$ thuộc $\mathrm{BMO}(\mathbb{R})$ với
$$ \lVert \log |P| \, \rVert_{\mathrm{BMO}} \le d \, \Big( 2 \lVert \log |x| \, \rVert_{\mathrm{BMO}} + \tfrac14 \log 2 \Big) . $$
Vậy cận chỉ phụ thuộc vào bậc, và không phụ thuộc vào các hệ số.
:::

::: exercise exr:hbm-distance {level=3}
1. Cho $f \in \mathrm{BMO}(\mathbb{R}^n)$, và giả sử $e^{c|f|}$ không khả tích trên một hình lập phương nào đó, ở đó $c > 0$. Chứng minh rằng $\lVert f - g \rVert_{\mathrm{BMO}} \ge \frac{1}{2^n e \, c}$ với mỗi $g \in L^\infty(\mathbb{R}^n)$.
2. Với những $c > 0$ nào thì $e^{c|f|}$ khả tích trên mỗi hình lập phương, nếu $f = \log |x|$? Phần 1 nói gì về hàm này?
:::

::: exercise exr:hbm-dyadic {level=3}
1. Chứng minh rằng $f = 1_{\{x > 0\}} \log x$ có $\lVert f \rVert_{\mathrm{BMO}_d} \le \lVert \log |x| \, \rVert_{\mathrm{BMO}}$. Vậy không gian với nửa chuẩn nhị phân lớn hơn BMO.
2. Cho $\lVert f \rVert_\tau$ là nửa chuẩn trên các hình lập phương của lưới dịch chuyển $\mathcal{D}^\tau$ trong @lem:hmx-shifted-grids. Chứng minh rằng $\lVert f \rVert_{\mathrm{BMO}} \le 2 \cdot 6^n \max_\tau \lVert f \rVert_\tau$, ở đó $\tau$ chạy qua $\{0, \frac13\}^n$.
:::

::: exercise exr:hbm-commutator-converse {level=3}
Chứng minh @prop:hbm-commutator-converse. Cho $I$ là một khoảng có tâm $0$ và độ dài $\ell$, và đặt $Sf = b \, Hf - H(bf)$. Trước hết dùng @eq:hbm-commutator-x để chứng minh rằng với hầu hết mọi $x \in I$
$$ \frac{\ell}{\pi} \, (b(x) - b_I) = x \cdot S(1_I)(x) - S(y 1_I)(x) . $$ {#eq:hbm-converse}
:::

::: exercise exr:hbm-maximal {level=3}
Cho $f \in \mathrm{BMO}(\mathbb{R}^n)$, và cho $Mf(x_0) < \infty$ tại một điểm $x_0$, ở đó $M$ là hàm cực đại trên các hình cầu có tâm $x$. Chứng minh rằng $Mf \in \mathrm{BMO}$ và $\lVert Mf \rVert_{\mathrm{BMO}} \le C \lVert f \rVert_{\mathrm{BMO}}$ với $C$ chỉ phụ thuộc vào $n$. Với $x$ trong một hình lập phương $Q$ hãy xét riêng các hình cầu có bán kính không quá $\ell(Q)$ và các hình cầu lớn hơn.
:::

::: exercise exr:hbm-compact-converse {level=4 source=uchiyama1978}
Cho $b \in \mathrm{BMO}(\mathbb{R})$, và cho $[b, H]$ là một toán tử compact trên $L^2(\mathbb{R})$. Cho $I_k$ là các khoảng với $|I_k| \to 0$, hoặc với $|I_k| \to \infty$, hoặc với các độ dài trong một khoảng cố định $[a, a'] \subset (0, \infty)$ và các tâm dần tới $\infty$ hay tới $-\infty$. Chứng minh rằng dao độ trung bình của $b$ trên $I_k$ dần tới $0$.
:::

::: exercise exr:hbm-small-cubes {level=4 source=sarason1975}
Cho $f \in \mathrm{BMO}(\mathbb{R}^n)$, và cho $\eta(a)$ là cận trên đúng của dao độ trung bình của $f$ trên mọi hình lập phương $Q$ với $\ell(Q) \le a$. Chứng minh rằng $\eta(a) \to 0$ khi $a \to 0$ khi và chỉ khi $f$ là giới hạn trong BMO của các hàm liên tục đều trong BMO. Hãy lấy tích chập của $f$ với một hàm làm trơn.
:::

::: exercise exr:hbm-compute-levels {level=2 compute=true}
Cho mỗi khoảng trong $64$ khoảng bằng nhau của $[0, 1)$ một giá trị ngẫu nhiên $1$ hoặc $-1$, và gọi $f$ là hàm này với chu kỳ $1$. Tính biến đổi Hilbert $Hf$ trên $2^{16}$ điểm. Tìm nửa chuẩn nhị phân của nó, và tỉ phần của $[0, 1)$ mà trên đó $|Hf| > \alpha$ với $\alpha = 1, 2, 3, 4$. So sánh các tỉ phần này với @eq:hbm-john-nirenberg. Chúng giảm nhanh đến mức nào, và vì sao?
:::

::: exercise exr:hbm-lean {level=2 lean=true}
Cho $\mu$ là một độ đo hữu hạn, $f$ là một hàm thực khả tích với trung bình $m$, và $c$ là một số thực. Chứng minh trong Lean rằng $\int |f - m| \, d\mu \le 2 \int |f - c| \, d\mu$. Có cần $\mu \ne 0$ không?
:::

::: lean exr:hbm-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao lôgarit của một hàm có các giá trị từ $1$ đến $10^{100}$ có thể có nửa chuẩn nhỏ trong BMO. Điều này nói gì về các tập mức?
- Thảo luận: những chứng minh nào của chương này chia một hàm thành một phần ở gần một hình lập phương và một phần ở xa nó? Trong mỗi chứng minh đó, điều gì làm hằng số triệt tiêu?
- Dự án: lấy một ảnh xám làm một bảng số, và đánh dấu các hình vuông của $\mathcal{D}(Q)$ có dao độ trung bình lớn nhất. Bạn thấy gì trong các hình vuông này?
