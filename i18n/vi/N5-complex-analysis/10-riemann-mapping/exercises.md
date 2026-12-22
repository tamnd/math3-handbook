---
title: Bài tập
source: content/N5-complex-analysis/10-riemann-mapping/exercises.md
source_hash: "c8e19462"
translator: agent
reviewed_by: ""
---

::: exercise exr:rmt-locally-bounded {level=1}
Họ nào trong các họ sau bị chặn địa phương trên $\mathbb{D}$? (a) $\{ z^n : n \ge 1 \}$; (b) $\{ n z^n : n \ge 1 \}$; (c) $\{ n z : n \ge 1 \}$; (d) các ánh xạ $\frac{c}{1 - z}$ với $|c| \le 1$.
:::

::: exercise exr:rmt-normal-which {level=1}
Chứng tỏ rằng họ $\{ z^n : n \ge 1 \}$ là chuẩn tắc trên $\mathbb{D}$ và không chuẩn tắc trên $\{ |z| > 1 \}$. Nó có chuẩn tắc trên đĩa $D(1, \frac12)$ không?
:::

::: exercise exr:rmt-half-planes {level=1}
Tìm ánh xạ Riemann của nửa mặt phẳng phải $\{ \operatorname{Re} z > 0 \}$ với điểm gốc $1$. So sánh bán kính bảo giác của nó tại $1$ với các cận của @eq:rmt-conformal-radius.
:::

::: exercise exr:rmt-bounded-compact {level=2}
Cho $U$ là một miền. Chứng tỏ rằng $\{ f \in H(U) : |f(z)| \le 1 \text{ với mọi } z \in U \}$ là một tập con compact của $H(U)$ với mêtric @eq:rmt-metric.
:::

::: exercise exr:rmt-slit-plane {level=2}
Chứng tỏ rằng $f(z) = \frac{\sqrt{z} - 1}{\sqrt{z} + 1}$, với căn bậc hai chính, là ánh xạ Riemann của $\mathbb{C} \setminus (-\infty, 0]$ với điểm gốc $1$, và rằng $f'(1) = \frac14$.
:::

::: exercise exr:rmt-plane-not-disc {level=2}
1. Dùng định lý Liouville để chứng tỏ rằng $\mathbb{C}$ không tương đương bảo giác với $\mathbb{D}$.
2. Chứng tỏ rằng $\mathbb{D} \setminus \{ 0 \}$ không tương đương bảo giác với $\mathbb{D}$. Gợi ý: thác triển một ánh xạ bảo giác $g \colon \mathbb{D} \setminus \{ 0 \} \to \mathbb{D}$ tới $0$.
:::

::: exercise exr:rmt-positive-real {level=2}
Cho $\mathcal{P}$ là họ các hàm chỉnh hình $f$ trên $\mathbb{D}$ với $\operatorname{Re} f > 0$ và $f(0) = 1$. Chứng tỏ rằng $|f(z)| \le \frac{1 + |z|}{1 - |z|}$ với $f \in \mathcal{P}$, và rằng $\mathcal{P}$ là một họ chuẩn tắc.
:::

::: exercise exr:rmt-annulus {level=2}
Cho $A = \{ 1 < |z| < 2 \}$. Không dùng @thm:rmt-simply-connected, chứng tỏ rằng không có hàm chỉnh hình $g$ trên $A$ với $g(z)^2 = z$. Gợi ý: lấy tích phân $g'/g$ dọc theo đường tròn $|z| = \frac32$.
:::

::: exercise exr:rmt-conformal-radius {level=2}
Tìm ánh xạ Riemann và bán kính bảo giác của (a) dải $\{ 0 < \operatorname{Im} z < \pi \}$ tại $\frac{i\pi}{2}$, và (b) góc phần tư $\{ \operatorname{Re} z > 0, \operatorname{Im} z > 0 \}$ tại $1 + i$. Kiểm tra các cận của @eq:rmt-conformal-radius.
:::

::: exercise exr:rmt-real-symmetric {level=2}
Cho $U \ne \mathbb{C}$ đơn liên với $\bar z \in U$ với mọi $z \in U$, và cho $a \in U$ là số thực. Chứng tỏ rằng ánh xạ Riemann với điểm gốc $a$ thỏa $f(\bar z) = \overline{f(z)}$, và rằng $f$ nhận giá trị thực trên $U \cap \mathbb{R}$.
:::

::: exercise exr:rmt-montel-converse {level=2}
Chứng tỏ rằng một họ chuẩn tắc trong $H(U)$ là bị chặn địa phương.
:::

::: exercise exr:rmt-vitali {level=3}
Cho $(f_n)$ là một dãy bị chặn địa phương trong $H(U)$, với $U$ là một miền, và giả sử rằng $\lim f_n(z)$ tồn tại với mỗi $z$ thuộc một tập $E \subseteq U$ có một điểm giới hạn trong $U$. Chứng tỏ rằng $(f_n)$ hội tụ đều địa phương trên $U$. Đây là định lý Vitali.
:::

::: exercise exr:rmt-automorphisms {level=3}
Cho $U \ne \mathbb{C}$ đơn liên, $a \in U$, và $f$ là ánh xạ Riemann với điểm gốc $a$.

1. Chứng tỏ rằng các tự đẳng cấu của $U$ là các ánh xạ $f^{-1} \circ T \circ f$ với $T$ là một tự đẳng cấu của $\mathbb{D}$.
2. Chứng tỏ rằng một tự đẳng cấu $S$ của $U$ với $S(a) = a$ có dạng $f^{-1}(e^{i\theta} f)$ với một số thực $\theta$ nào đó, và rằng $S$ là ánh xạ đồng nhất nếu thêm $S'(a) > 0$.
3. Chứng tỏ rằng các tự đẳng cấu của $U$ tác động bắc cầu trên $U$.
:::

::: exercise exr:rmt-quarter {level=4 source=bieberbach1916}
Bài tập này chứng minh định lý một phần tư Koebe.

1. Cho $g(z) = z + b_0 + \sum_{n \ge 1} b_n z^{-n}$ đơn ánh và chỉnh hình trên $\{ |z| > 1 \}$. Ảnh của đường tròn $|z| = r > 1$ bao một miền có diện tích $\frac{1}{2i} \oint \bar g \, dg$. Chứng tỏ rằng diện tích này bằng $\pi \big( r^2 - \sum_n n |b_n|^2 r^{-2n} \big)$, và suy ra $\sum_n n |b_n|^2 \le 1$.
2. Cho $f(z) = z + a_2 z^2 + \dots$ đơn diệp trên $\mathbb{D}$. Chứng tỏ rằng $h(z) = z \sqrt{f(z^2)/z^2}$ là một hàm đơn diệp lẻ, và áp dụng phần 1 cho $g(z) = 1/h(1/z)$ để được $|a_2| \le 2$.
3. Cho $w \notin f(\mathbb{D})$. Áp dụng phần 2 cho $\frac{w f}{w - f}$ và suy ra $|w| \ge \frac14$.
:::

::: exercise exr:rmt-caratheodory {level=4 source=caratheodory1913}
Cho $U$ là phần trong của một đường cong Jordan $J$, và $g \colon \mathbb{D} \to U$ bảo giác. Cho $|z_0| = 1$, $0 < \delta < 1$, và cho $L(\rho)$ là độ dài của ảnh qua $g$ của cung $C_\rho = \{ |z - z_0| = \rho \} \cap \mathbb{D}$.

1. Chứng tỏ rằng $\int_\delta^{\sqrt\delta} L(\rho)^2 \frac{d\rho}{\rho} \le \pi \operatorname{area}(U)$, và suy ra rằng có một $\rho \in (\delta, \sqrt\delta)$ với $L(\rho)^2 \le \frac{2\pi \operatorname{area}(U)}{\log(1/\delta)}$.
2. Dùng phần 1 để chứng tỏ rằng $g$ liên tục đều trên $\mathbb{D}$, do đó nó thác triển liên tục tới $\bar{\mathbb{D}}$. Bạn có thể dùng sự kiện: với mỗi $\varepsilon > 0$ có $\eta > 0$ sao cho hai điểm của $J$ cách nhau ít hơn $\eta$ cắt $J$ thành hai cung, trong đó một cung có đường kính nhỏ hơn $\varepsilon$.
:::

::: exercise exr:rmt-square-compute {level=2 compute=true}
1. Tính $K = \int_0^1 (1 - t^4)^{-1/2} \, dt$ và $\int_0^1 (1 + t^4)^{-1/2} \, dt$ tới sáu chữ số, và kiểm tra rằng tích phân thứ hai bằng $K/\sqrt{2}$. Giải thích điều này bằng @eq:rmt-square.
2. Chạy gói Go `riemannmap` trên hình vuông $Q$ với $200$ và $400$ bước, và kiểm tra rằng khoảng kẹp chứa $\sqrt{2} K$.
3. Giả sử $1 - r_n \approx C/n$. Ước lượng $C$ từ bảng trong @sec:rmt-computing, và số bước cần cho một khoảng kẹp có độ rộng $10^{-3}$.
:::

::: exercise exr:rmt-lean {level=2 lean=true}
Chứng minh trong Lean với Mathlib dạng của định lý Arzelà-Ascoli được dùng trong định lý Montel. Trên một không gian compact, cho một tập các hàm liên tục bị chặn nhận giá trị trong $\mathbb{C}$, bị chặn bởi $R$ tại mỗi điểm và đồng liên tục. Chứng tỏ rằng bao đóng của nó là compact. Dùng `BoundedContinuousFunction.arzela_ascoli`. Sau đó chứng tỏ rằng một giới hạn đều địa phương của các hàm chỉnh hình trên một tập mở là chỉnh hình, bằng `TendstoLocallyUniformlyOn.differentiableOn`.
:::

::: lean exr:rmt-lean
:::
