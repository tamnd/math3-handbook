---
title: "Bài tập"
source: content/G8-riemannian-geometry/09-comparison-theorems/exercises.md
source_hash: "4876e23f"
translator: agent
reviewed_by: ""
---

::: exercise exr:rtop-right-angle {level=1}
Tính khoảng cách giữa hai đầu mút của bản lề có các cạnh $1$, $1$ và góc $90°$ với $k = 1, 0, -1$.
:::

::: exercise exr:rtop-conjugate-bounds {level=1}
Cho $M$ đầy đủ, $n \ge 2$ và $1 \le K \le 4$. Khoảng cách đến điểm liên hợp đầu tiên dọc theo một đường trắc địa có tốc độ đơn vị nằm giữa hai cận nào? Dùng hai mặt cầu để chứng minh rằng cả hai cận đều xảy ra.
:::

::: exercise exr:rtop-pinching {level=1}
Tìm hệ số kẹp của các mặt ellipsoid tròn xoay có các bán trục $1, 1, 1.2$ và $1, 1, 0.8$. Có áp dụng được @thm:rtop-sphere không?
:::

::: exercise exr:rtop-hexagonal {level=1}
Tìm các phần tử sinh ngắn của dàn sinh bởi $(1, 0)$ và $(\frac12, \frac{\sqrt3}{2})$. Giữa chúng có thể có những góc nào?
:::

::: exercise exr:rtop-circle {level=2}
Cho $M$ là một mặt đầy đủ, liên thông với $K \ge k$, $p \in M$ và $0 < r < D_k$. Chứng minh rằng các điểm $\exp_p(r\xi)$ với một vectơ đơn vị $\xi$ và $c(\xi) > r$ tạo thành các đường cong có tổng độ dài không quá $2\pi \, \mathrm{sn}_k(r)$. Với $r < \operatorname{inj}(p)$, đây là cả đường tròn.
:::

::: exercise exr:rtop-revolution {level=2}
Cho $g = dr^2 + f(r)^2 d\theta^2$ với $0 < r < b$, trong đó $f > 0$, $f(0) = 0$ và $f'(0) = 1$, và cho $K = -\frac{f''}{f} \ge k$.

1. Chứng minh $\operatorname{Hess} r \le \frac{\mathrm{cs}_k(r)}{\mathrm{sn}_k(r)}(g - dr^2)$ bằng cách lấy đạo hàm của $f' \, \mathrm{sn}_k - f \, \mathrm{cs}_k$.
2. Giả sử đẳng thức xảy ra tại một $r_0$. Chứng minh rằng $K = k$ khi $r \le r_0$.
:::

::: exercise exr:rtop-equivalent {level=2}
Chứng minh @lem:rtop-equivalent.
:::

::: exercise exr:rtop-long-sides {level=2}
Trên mặt cầu bán kính $\frac23$, lấy một bản lề có hai cạnh dài $\pi$ và góc $\frac{\pi}{2}$. Tính khoảng cách giữa hai đầu mút của nó và so sánh với $\operatorname{side}_1(\pi, \pi, \frac{\pi}{2})$. Giả thiết nào của @thm:rtop-toponogov không thỏa mãn?
:::

::: exercise exr:rtop-angle-sum {level=2}
Cho $M$ đầy đủ và liên thông với $K \ge 0$. Chứng minh rằng các góc của một tam giác có ba cạnh là đường trắc địa ngắn nhất có tổng ít nhất là $\pi$. Bây giờ cho $K \ge 1$ và cho mỗi cạnh có độ dài $1$. Tìm một cận tốt hơn.
:::

::: exercise exr:rtop-diameter-pi {level=3}
Cho $M$ đầy đủ và liên thông, $n \ge 2$, $K \ge 1$ và $d(p, q) = \pi$. Chứng minh rằng $d(q, c(t)) = \pi - t$ với mỗi đường trắc địa $c$ có tốc độ đơn vị xuất phát từ $p$ và $0 \le t \le \pi$. Vậy mỗi đường trắc địa như vậy ở tại $q$ vào thời điểm $\pi$.
:::

::: exercise exr:rtop-horoball {level=3}
Cho $M$ đầy đủ và liên thông với $K \ge 0$ và $\gamma$ là một tia. Cho $B$ là hợp của mọi hình cầu mở bán kính $T > 0$ quanh $\gamma(T)$, được gọi là một *hình cầu giới hạn* (horoball). Chứng minh rằng $M \setminus B$ lồi hoàn toàn: một đường trắc địa $c \colon [0, L] \to M$ có hai đầu mút thuộc $M \setminus B$ thì luôn nằm trong $M \setminus B$. Hãy nghiên cứu $h_T(t) = d(\gamma(T), c(t)) - T$ khi $T \to \infty$.
:::

::: exercise exr:rtop-closed-length {level=3}
Cho $M$ là một mặt compact, liên thông, đã định hướng với $0 < K \le 1$. Chứng minh rằng mỗi đường trắc địa đóng khác hằng có độ dài ít nhất là $2\pi$, kể cả khi nó tự cắt. Chứng minh điều tương tự cho các vòng kín trắc địa, chúng có thể có một chỗ gãy tại $c(0)$.
:::

::: exercise exr:rtop-two-balls {level=3}
Cho $h \colon S^{n-1} \to S^{n-1}$ là một phép đồng phôi. Dán hai hình cầu đơn vị đóng của $\mathbb{R}^n$ theo $x \sim h(x)$, trong đó $x$ thuộc biên của hình cầu thứ nhất và $h(x)$ thuộc biên của hình cầu thứ hai. Chứng minh rằng kết quả đồng phôi với $S^n$. Chứng minh của bạn có cho một vi phôi không, nếu $h$ là một vi phôi?
:::

::: exercise exr:rtop-count {level=3}
Cho $m$ vectơ đơn vị của $\mathbb{R}^n$ đôi một tạo với nhau các góc ít nhất là $60°$.

1. Cải tiến phép đếm trong chứng minh của @thm:rtop-gromov-generators thành $m \le 3^n - 1$.
2. Chứng minh rằng $m \le 6$ khi $n = 2$, và giá trị $6$ có thể xảy ra.
:::

::: exercise exr:rtop-perimeter {level=3}
Cho $M$ đầy đủ và liên thông, $n \ge 2$, $K \ge 1$. Ba điểm được nối bởi ba đường trắc địa ngắn nhất có các độ dài $a$, $b$, $d$. Đừng dùng phần 2 của @thm:rtop-toponogov.

1. Chứng minh rằng $a + b + d \le 2\pi$. So sánh $\cos d(p, c(t))$ với $-\cos(t - \pi + a)$, trong đó $c$ là cạnh đối diện với $p$.
2. Chứng minh rằng $\operatorname{diam} M = \pi$ nếu $a + b + d = 2\pi$.
:::

::: exercise exr:rtop-diameter-limit {level=4 source=groveshiohama1977}
1. Chứng minh rằng $\mathbb{R}P^n$ và $\mathbb{C}P^n$, $n \ge 2$, với các mêtric có $K = 1$ và $1 \le K \le 4$, có đường kính $\frac{\pi}{2}$ và không đồng phôi với mặt cầu nào.
2. Cho $\Gamma \ne \{1\}$ là một nhóm hữu hạn các phép đẳng cự của $S^n$, $n \ge 2$, trong đó chỉ $1$ có điểm bất động. Chứng minh rằng $\operatorname{diam}(S^n/\Gamma) \le \frac{\pi}{2}$.
3. Cho $M$ đầy đủ và liên thông, $n \ge 2$, $K \ge 1$ và $\operatorname{diam} M = d(p, q) = \frac{\pi}{2}$. Chứng minh rằng một điểm $x \ne p, q$ tới hạn đối với $p$ thỏa mãn $d(p, x) = \frac{\pi}{2}$ hoặc $d(q, x) = \frac{\pi}{2}$.
4. Những điểm nào của $\mathbb{R}P^n$ và $\mathbb{C}P^n$ tới hạn đối với $p$?
:::

::: exercise exr:rtop-thousand {level=2 compute=true}
Lấy $1000$ bản lề ngẫu nhiên trên mặt ellipsoid của @sec:rtop-computing, với các cạnh nằm giữa $0.25$ và $1.25$. Kiểm tra rằng mỗi khoảng cách giữa hai đầu mút nằm giữa các mô hình ứng với độ cong nhỏ nhất và độ cong lớn nhất. Nó nằm ở chỗ nào giữa hai mô hình đó?
:::

::: exercise exr:rtop-lean {level=2 lean=true}
Chứng minh trong Lean bước cuối của @lem:rtop-sturm, với vai trò của $f$ và $g$ đổi cho nhau.

```lean
example (f g : ℝ → ℝ) (b : ℝ) (hf : Differentiable ℝ f) (hg : Differentiable ℝ g)
    (hpos : ∀ t ∈ Set.Ioo 0 b, 0 < g t)
    (hW : ∀ t ∈ Set.Ioo 0 b, 0 ≤ deriv f t * g t - f t * deriv g t) :
    MonotoneOn (fun t => f t / g t) (Set.Ioo 0 b) := by
  sorry
```
:::
