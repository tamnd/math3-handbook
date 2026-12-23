---
title: "Bài tập"
source: content/P8-high-dimensional-probability/03-concentration/exercises.md
source_hash: "284909b3"
translator: agent
reviewed_by: ""
---

::: exercise exr:cms-cap-bound {level=1}
Cho $n = 10000$ và $\varepsilon = \frac1{20}$.

1. Hãy tính cận của @prop:cms-cap cho chỏm cầu $\langle \xi, u \rangle \ge \varepsilon$. Hàm `Cap` cho độ đo $2.83 \cdot 10^{-7}$. Cận lớn hơn độ đo này bao nhiêu lần?
2. Hãy so sánh cận cho hai chỏm cầu $\lvert \langle \xi, u \rangle \rvert \ge \varepsilon$ với cận từ @eq:rvd-sphere-tail.
3. Với $\varepsilon$ nào thì cận cho một chỏm cầu bằng $10^{-6}$?
:::

::: exercise exr:cms-which-lipschitz {level=1}
Trong các hàm $\lvert x \rvert$, $\lvert x \rvert^2$, $\max_i x_i$ và $\lVert x \rVert_1 = \sum_i \lvert x_i \rvert$ trên $\mathbb{R}^n$, những hàm nào là $1$-Lipschitz? Hãy tìm hằng số Lipschitz nhỏ nhất của mỗi hàm có tính chất Lipschitz.
:::

::: exercise exr:cms-archimedes {level=1}
Cho $n = 3$.

1. Hãy dùng @prop:rvd-coordinates để chứng tỏ đới cầu $a \le \xi_1 \le b$ của $S^2$ có độ đo $\frac{b-a}2$ với $-1 \le a \le b \le 1$. Vậy độ đo của đới cầu $\lvert \xi_1 \rvert \le \varepsilon$ là $\varepsilon$.
2. Phần bề mặt Trái Đất nằm ở phía bắc vĩ độ $30^\circ$ chiếm tỉ lệ bao nhiêu? Hãy coi Trái Đất là một hình cầu.
3. Cho $n \ge 5$ lẻ và $0 < \varepsilon < 1$. Hãy dùng @alg:cms-cap để chứng tỏ đới cầu $\lvert \xi_1 \rvert \le \varepsilon$ của $S^{n-1}$ có độ đo lớn hơn $\varepsilon$.
:::

::: exercise exr:cms-uniform-map {level=1}
1. Hãy chứng tỏ $\Phi : \mathbb{R} \to [0, 1]$ đưa $\gamma^1$ thành phân phối đều và hằng số Lipschitz nhỏ nhất của nó là $\frac1{\sqrt{2\pi}}$.
2. Cho $F : \mathbb{R} \to [0, 1]$ là một ánh xạ $L$-Lipschitz bất kỳ đưa $\gamma^1$ thành phân phối đều. Hãy chứng tỏ $L \ge \frac1{\sqrt{2\pi}}$. Gợi ý: so sánh các hàm tập trung khi $t$ nhỏ nhờ phần 1 của @prop:cms-lipschitz-image.
:::

::: exercise exr:cms-median-mean {level=2}
Hãy chứng minh @lem:cms-median-mean.

1. Với phần 1, lấy tích phân của đuôi để chặn $\lvert \mathbb{E}Y - m \rvert$. Sau đó dùng @thm:sgv-equivalence cho chuẩn của $Y - m$ và @prop:sgv-norm cho việc đổi tâm.
2. Với phần 2, trước hết hãy chứng tỏ $\mathbb{P}(Y - \mathbb{E}Y \ge s) \ge \frac12$ nếu có một trung vị ít nhất là $\mathbb{E}Y + s$.
:::

::: exercise exr:cms-sets-functions {level=2}
1. Hãy viết đầy đủ chứng minh của cận thứ hai và cận thứ ba trong @eq:cms-median-tail.
2. Cho $f$ là $L$-Lipschitz với $L > 0$. Hãy chặn $\mu(\lvert f - Mf \rvert \ge t)$ bằng hàm tập trung.
3. Cho $\alpha(t) < \frac12$. Hãy chứng tỏ hai trung vị của một hàm $L$-Lipschitz sai khác nhau một lượng nhỏ hơn $Lt$.
:::

::: exercise exr:cms-great-subspheres {level=2}
Cho $1 \le k < n$, và cho $V$ là một không gian con của $\mathbb{R}^n$ có số chiều $n - k$. Tập $S_V = V \cap S^{n-1}$ là một mặt cầu con lớn có đối chiều $k$.

1. Hãy chứng tỏ $d(\xi, S_V) \le \sqrt2 \, d(\xi, V)$ với mọi $\xi \in S^{n-1}$.
2. Hãy chứng minh $\sigma_{n-1}\big( d(\xi, S_V) \ge \sqrt2 (\sqrt{k/n} + t) \big) \le e^{-nt^2/(9\pi^2)}$ với mọi $t \ge 0$.
3. Cho $n = 10^6$ và $k = 1000$. Hãy tìm một khoảng cách $\delta < 0.08$ sao cho ít nhất $98$ phần trăm mặt cầu cách $S_V$ không quá $\delta$.
:::

::: exercise exr:cms-psi2-lipschitz {level=2}
1. Cho $f : \mathbb{R}^n \to \mathbb{R}$ là $L$-Lipschitz. Từ @eq:cms-gauss-mgf, hãy suy ra $\lVert f(g) - \mathbb{E} f(g) \rVert_{\psi_2} \le CL$ với $C = \pi \sqrt{2/3}$.
2. Hãy chứng tỏ không có hằng số $C < \sqrt{8/3}$ nào dùng được trong phần 1.
3. Cho $f$ là $1$-Lipschitz trên $S^{n-1}$. Hãy chứng tỏ $\lVert f(\theta) - \mathbb{E} f(\theta) \rVert_{\psi_2} \le \frac{3\sqrt3 \, \pi}{\sqrt n}$.
:::

::: exercise exr:cms-l1-norm {level=2}
Đặt $Y = \lVert g \rVert_1 = \sum_{i=1}^n \lvert g_i \rvert$.

1. Hãy tính $\mathbb{E}Y$ và $\operatorname{Var}Y$. Tỉ số của độ lệch chuẩn và kỳ vọng là bao nhiêu?
2. Hãy tìm hằng số Lipschitz nhỏ nhất của $\lVert \cdot \rVert_1$ và chứng minh @eq:cms-lp với $p = 1$.
3. Các biến $\lvert g_i \rvert$ độc lập. @thm:sgv-hoeffding cho cận nào đối với xác suất của biến cố trong @eq:cms-lp? Hãy so sánh các số mũ.
:::

::: exercise exr:cms-signs {level=3}
Cho $R$ là một ma trận cỡ $m \times n$ gồm các dấu ngẫu nhiên độc lập, và đặt $A = \frac1{\sqrt m} R$.

1. Cho $x$ là một vectơ đơn vị, và gọi $r_1, \ldots, r_m$ là các hàng của $R$. Hãy chứng tỏ các biến $\langle r_i, x \rangle^2$ độc lập, có kỳ vọng $1$, và $\lVert \langle r_i, x \rangle^2 - 1 \rVert_{\psi_1} \le \frac{16}3$.
2. Hãy chứng tỏ $\mathbb{P}\big( \big\lvert \lvert Ax \rvert^2 - 1 \big\rvert \ge \varepsilon \big) \le 2 \exp(-\frac{9 \varepsilon^2 m}{1024})$ với $0 < \varepsilon < 1$.
3. Hãy kết luận rằng @eq:cms-distances đúng cho $A$ với xác suất ít nhất là $1 - \frac1N$ nếu $m \ge C \varepsilon^{-2} \log N$. Hãy tìm một giá trị của $C$. Điều kiện $m \le n$ có cần thiết ở đây không?
:::

::: exercise exr:cms-exponent {level=3}
Giả sử số $a > 0$ có tính chất sau với một $n$ cố định: với mỗi hàm $1$-Lipschitz $f$ trên $S^{n-1}$ và mọi $t \ge 0$, $\mathbb{P}(\lvert f(\theta) - \mathbb{E} f(\theta) \rvert \ge t) \le 2e^{-at^2}$.

1. Hãy dùng $f(\xi) = \xi_1$ để chứng tỏ $a \le 2n$. Vậy số mũ trong @thm:cms-sphere có cỡ đúng theo $n$.
2. Với mỗi $n$, cho $a_n$ là một số có tính chất này. Hãy dùng @thm:rvd-maxwell để chứng minh $\limsup_{n \to \infty} \frac{a_n}n \le \frac12$.
:::

::: exercise exr:cms-two-sets {level=3}
Gọi $c$ là hằng số của @thm:cms-sphere, cho $\delta > 0$, và cho $A, B \subseteq S^{n-1}$ là các tập Borel.

1. Cho $\sigma_{n-1}(A) > 2e^{-cn\delta^2}$ và $\sigma_{n-1}(B) > 2e^{-cn\delta^2}$. Hãy chứng minh có hai điểm $a \in A$ và $b \in B$ với $\lvert a - b \rvert < 2\delta$.
2. Cho $\sigma_{n-1}(A) > 2e^{-cn\delta^2}$. Hãy chứng minh $\sigma_{n-1}(A_{2\delta}) \ge 1 - 2e^{-cn\delta^2}$.
:::

::: exercise exr:cms-average-lipschitz {level=3}
Cho $p \ge 1$, và cho $f : \mathbb{R}^n \to \mathbb{R}$ có các đạo hàm riêng liên tục với $\mathbb{E} \lvert \nabla f(g) \rvert^p < \infty$. Gradient có thể không bị chặn. Cho $Z$ có phân phối $N(0, 1)$.

1. Hãy chứng minh $\mathbb{E} \lvert f(g) - f(h) \rvert^p \le \big( \frac\pi2 \big)^p \, \mathbb{E} \lvert Z \rvert^p \, \mathbb{E} \lvert \nabla f(g) \rvert^p$ với một bản sao độc lập $h$ của $g$.
2. Hãy chứng tỏ $f(g)$ khả tích, và với mọi $t > 0$
$$ \mathbb{P}\big( \lvert f(g) - \mathbb{E} f(g) \rvert \ge t \big) \le \Big( \frac\pi2 \Big)^p \, \mathbb{E} \lvert Z \rvert^p \; \frac{\mathbb{E} \lvert \nabla f(g) \rvert^p}{t^p} . $$
3. Hãy áp dụng kết quả này cho $f(x) = \lvert x \rvert^2$ với $p = 4$ và $t = \delta n$. Cận phụ thuộc vào $n$ như thế nào?
:::

::: exercise exr:cms-second-moment {level=3}
1. Cho $f : \mathbb{R}^n \to \mathbb{R}$ có các đạo hàm riêng liên tục với $\mathbb{E} \lvert \nabla f(g) \rvert^2 < \infty$. Hãy chứng minh $\operatorname{Var} f(g) \le \frac{\pi^2}8 \, \mathbb{E} \lvert \nabla f(g) \rvert^2$. Gợi ý: $\mathbb{E}(f(g) - f(h))^2 = 2 \operatorname{Var} f(g)$ với một bản sao độc lập $h$.
2. Hãy chứng tỏ $\operatorname{Var} f(g) \le \frac{\pi^2}8 L^2$ với mọi hàm $L$-Lipschitz $f$, kể cả khi $f$ không có đạo hàm.
3. Hãy so sánh hai vế của phần 1 với $f(x) = x_1$ và với $f(x) = \lvert x \rvert^2$. Bất đẳng thức có thể đúng với những hằng số nào?
:::

::: exercise exr:cms-extension-constant {level=3}
1. Cho $\lvert x \rvert \ge \lvert y \rvert > 0$. Hãy chứng minh $\lvert y \rvert \, \big\lvert \frac x{\lvert x \rvert} - \frac y{\lvert y \rvert} \big\rvert \le \lvert x - y \rvert$. Khi nào dấu bằng xảy ra?
2. Cho $f$ là $1$-Lipschitz trên $S^{n-1}$ với $\mathbb{E} f(\theta) = 0$. Hãy chứng minh $\lvert f \rvert \le \sqrt2$. Từ đó hãy suy ra hàm mở rộng @eq:cms-extension là $(1 + \sqrt2)$-Lipschitz.
3. Khi đó chứng minh của @thm:cms-sphere cho hằng số $c$ nào?
4. Bây giờ xét một ánh xạ theo tia không giữ nguyên độ dài nào. Gọi $F$ là ánh xạ trong phần 3 của @prop:cms-lipschitz-image. Đặt $a = \omega_n (2\pi)^{-n/2}$ với $\omega_n$ là thể tích của hình cầu đơn vị. Hãy chứng tỏ $a r^n e^{-r^2/2} \le w(r)^n \le ar^n$ và $w'(r) \le a^{1/n}$ với $r > 0$. Từ đó hãy suy ra $F$ là $\sqrt{e/n}$-Lipschitz.
:::

::: exercise exr:cms-two-point {level=4 source=benyamini1984}
Bài tập này chứng minh @thm:cms-sphere-isoperimetry. Ta viết $\sigma$ cho $\sigma_{n-1}$ và $A_{\le t} = \{ \xi \in S^{n-1} : d(\xi, A) \le t \}$. Với một vectơ đơn vị $u$, gọi $\rho x = x - 2 \langle x, u \rangle u$ là phép phản xạ đưa $u$ thành $-u$, và đặt $S_+ = \{ \xi \in S^{n-1} : \langle \xi, u \rangle \ge 0 \}$. Phép đối xứng hóa hai điểm của một tập đóng $A \subseteq S^{n-1}$ là
$$ A^u = (A \cap \rho A) \cup \big( S_+ \cap (A \cup \rho A) \big) . $$

1. Hãy chứng minh $A^u$ đóng và $\sigma(A^u) = \sigma(A)$.
2. Hãy chứng minh $\lvert x - y \rvert \le \lvert x - \rho y \rvert$ với $x, y \in S_+$. Sau đó hãy chứng minh $(A^u)_{\le t} \subseteq (A_{\le t})^u$, nên $\sigma((A^u)_{\le t}) \le \sigma(A_{\le t})$ với mọi $t \ge 0$.
3. Cho $A$ đóng với $0 < \sigma(A) < 1$, và cho $B = \{ \xi : \langle \xi, e \rangle \ge s \}$ với một vectơ đơn vị $e$, sao cho hai tập này có cùng độ đo. Gọi $\mathcal{C}$ là lớp các tập đóng khác rỗng $C$ với $\sigma(C) = \sigma(A)$ và $\sigma(C_{\le t}) \le \sigma(A_{\le t})$ với mọi $t \ge 0$. Hãy chứng minh có một $C \in \mathcal{C}$ cho giá trị lớn nhất của $\sigma(C \cap B)$. Gợi ý: dùng @thm:asc-arzela-ascoli cho các hàm $d(\cdot, C)$.
4. Hãy chứng minh tập $C$ này chứa $B$. Gợi ý: nếu không, lấy một điểm mật độ $x$ của $C \setminus B$ và một điểm mật độ $y$ của $B \setminus C$, và dùng $u = (y - x)/\lvert y - x \rvert$.
5. Hãy kết luận rằng $\sigma(A_t) \ge \sigma(B_t)$ với mọi tập Borel $A$ có $0 < \sigma(A) < 1$ và mọi $t > 0$.
:::

::: exercise exr:cms-least-dimension {level=2 compute=true}
Lấy $N = 100$ điểm Gauss chuẩn tắc độc lập trong $\mathbb{R}^{1000}$ và $\varepsilon = \frac15$. Hàm `Keeps` chiếu các điểm này lên các không gian con ngẫu nhiên. Với mỗi số chiều $m$ của một danh sách, hàm trả về tỉ lệ các phép chiếu thỏa mãn @eq:cms-distances.

1. Hãy tìm, với bước $20$, số $m$ nhỏ nhất sao cho ít nhất một nửa số phép chiếu giữ được mọi khoảng cách. Hãy tìm cả số $m$ nhỏ nhất sao cho gần như mọi phép chiếu đều làm được điều đó.
2. Hãy so sánh kết quả với cận $24 \varepsilon^{-2} \log N$ của @ex:cms-million.
3. Một phép chiếu có sai số tương đối với độ lệch chuẩn gần $\sqrt{(1 - m/n)/(2m)}$. Hãy dùng điều này và @prop:sgv-maximum để dự đoán số $m$ của phần 1.
:::

::: exercise exr:cms-lean-direction {level=2 lean=true}
Hãy chứng minh trong Lean rằng ánh xạ $x \mapsto x/\lvert x \rvert$ là $1$-Lipschitz ở ngoài hình cầu đơn vị mở. Các tên hữu ích là `norm_sub_sq_real`, `real_inner_smul_left`, `real_inner_smul_right`, `real_inner_le_norm` và `norm_smul`.

```lean
open scoped RealInnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {x y : E}
    (hx : 1 ≤ ‖x‖) (hy : 1 ≤ ‖y‖) :
    ‖‖x‖⁻¹ • x - ‖y‖⁻¹ • y‖ ≤ ‖x - y‖ := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Hãy giải thích vì sao gần như mọi điểm của một mặt cầu trong số chiều $1000$ đều ở gần xích đạo, mặc dù mỗi điểm đều ở xa một xích đạo nào đó.
- **Thảo luận.** Một công cụ tìm kiếm mô tả mỗi bức ảnh bằng $1000$ số. Đó không phải là các vectơ Gauss. Những phương pháp nào của chương này vẫn có thể áp dụng, và bạn sẽ kiểm tra điều gì trước tiên?
- **Dự án.** Lấy một bảng dữ liệu thực có ít nhất $500$ cột. Chiếu các hàng của bảng xuống $m = 20$, $50$ và $200$ chiều, và so sánh các tỉ số của khoảng cách với @fig:cms-projection.
