---
title: Bài tập
source: content/G4-manifolds/02-tangent-spaces/exercises.md
source_hash: "c4942cf3"
translator: agent
reviewed_by: ""
---

::: exercise exr:tgt-height-south {level=1}
Cho $h(x, y, z) = z$ trên $S^2$. Viết $h$ trong bản đồ chiếu nổi $\varphi_S$, tính ma trận của $dh_p$ trong cơ sở $\partial/\partial u^1|_p, \partial/\partial u^2|_p$, và chứng minh rằng nó chỉ bằng không tại cực bắc. Dọc theo trục $u^1$, tại điểm nào của bản đồ thì $\lvert dh_p(\partial/\partial u^1|_p) \rvert$ lớn nhất?
:::

::: exercise exr:tgt-spherical {level=1}
Tọa độ cầu trên một tập mở của $\mathbb{R}^3$ là $(\rho, \theta, \phi)$ với $x = \rho\cos\phi\cos\theta$, $y = \rho\cos\phi\sin\theta$ và $z = \rho\sin\phi$. Biểu diễn $\partial/\partial\rho$, $\partial/\partial\theta$ và $\partial/\partial\phi$ theo $\partial/\partial x$, $\partial/\partial y$ và $\partial/\partial z$. Chứng minh rằng ba vectơ này trực giao, với độ dài $1$, $\rho\cos\phi$ và $\rho$.
:::

::: exercise exr:tgt-powers {level=1}
Cho $v \in T_pM$ và $f \in C^\infty(M)$. Chứng minh rằng $v(f^k) = k f(p)^{k-1} v(f)$ với mọi $k \ge 1$. Nếu $f(p) \ne 0$, chứng minh rằng $v(1/f) = -v(f)/f(p)^2$, trong đó $1/f$ xác định gần $p$.
:::

::: exercise exr:tgt-equator {level=1}
Cho $\gamma(t) = (\cos t, \sin t, 0)$ là xích đạo của $S^2$. Viết $\gamma$ trong bản đồ $\varphi_N$, và tìm các thành phần của $\gamma'(t)$ trong cơ sở $\partial/\partial u^1, \partial/\partial u^2$. Dùng @prop:tgt-level-set để kiểm tra rằng $d\iota\big( \gamma'(t) \big) = (-\sin t, \cos t, 0)$.
:::

::: exercise exr:tgt-antipodal {level=1}
Cho $a(\mathbf{x}) = -\mathbf{x}$ là ánh xạ xuyên tâm đối của $S^2$. Chứng minh rằng $\varphi_S \circ a \circ \varphi_N^{-1}(\mathbf{u}) = -\mathbf{u}$. Tìm ma trận của $da_p$ trong các bản đồ này, và định thức của nó. Khi xem như một ánh xạ $\mathbf{p}^\perp \to (-\mathbf{p})^\perp$, $da_{\mathbf{p}}$ là gì?
:::

::: exercise exr:tgt-odd-powers {level=2}
Với $k \ge 1$ lẻ, cho $\mathbb{R}_k$ là tập $\mathbb{R}$ với cấu trúc trơn của một bản đồ duy nhất $\psi_k(t) = t^k$. Như vậy $\mathbb{R}_1 = \mathbb{R}$ và $\mathbb{R}_3 = \mathbb{R}_\psi$ của @sec:tgt-smooth-maps. Chứng minh rằng $\mathbb{R}_k$ và $\mathbb{R}_l$ vi phôi với nhau với mọi $k$ và $l$ lẻ, và tìm một vi phôi. Ánh xạ đồng nhất $\mathbb{R}_k \to \mathbb{R}_l$ có trơn không khi $k$ chia hết $l$? Khi $l$ chia hết $k$?
:::

::: exercise exr:tgt-rp1 {level=2}
Cho $\pi \colon S^1 \to \mathbb{R}P^1$ là ánh xạ thương. Dùng bản đồ góc $\theta$ của $S^1$ trên $(-\pi/2, \pi/2)$ và bản đồ afin $[x : y] \mapsto y/x$ của $\mathbb{R}P^1$. Chứng minh rằng biểu diễn địa phương của $\pi$ là $\tan$, và suy ra $\pi$ là một vi phôi địa phương. Qua vi phôi $\mathbb{R}P^1 \cong S^1$ của Chương 1, $\pi$ trở thành ánh xạ $S^1 \to S^1$ nào?
:::

::: exercise exr:tgt-circle-bundle {level=2}
Cho $E = \{ (\mathbf{p}, \mathbf{v}) \in \mathbb{R}^2 \times \mathbb{R}^2 : \lVert \mathbf{p} \rVert = 1, \ \mathbf{p} \cdot \mathbf{v} = 0 \}$. Với một bản đồ góc $\theta$ trên một tập mở $W$ của $S^1$, đặt $\chi(\mathbf{p}, \mathbf{v}) = \big( \theta(\mathbf{p}), \, -p^2 v^1 + p^1 v^2 \big)$ trên các điểm của $E$ có $\mathbf{p} \in W$.

1. Chứng minh rằng các bản đồ này làm $E$ thành một đa tạp trơn $2$ chiều, và chúng thỏa mãn các điều kiện của @lem:smf-ambient-charts.
2. Chứng minh rằng các ánh xạ $TS^1 \to E$, $(p, v) \mapsto \big( p, d\iota_p(v) \big)$, và $S^1 \times \mathbb{R} \to E$, $(\mathbf{p}, t) \mapsto \big( \mathbf{p}, t(-p^2, p^1) \big)$, là các vi phôi.
:::

::: exercise exr:tgt-column-e1 {level=2}
Cho $G \colon SO(3) \to S^2$, $G(A) = A\mathbf{e}_1$. Dùng bản đồ Cayley $c$ tại $I$ và bản đồ đồ thị $(x, y, z) \mapsto (y, z)$ của $S^2$ trên $x > 0$. Tìm ma trận của $dG_I$, hạng và hạt nhân của nó. Những phép quay nào có vận tốc nằm trong hạt nhân?
:::

::: exercise exr:tgt-integral {level=2}
Cho $L(f) = \int_0^1 f'(t) \, dt$ trên $C^\infty(\mathbb{R})$. Chứng minh rằng $L$ tuyến tính, và $L$ không phải là đạo hàm tại bất kỳ điểm $p$ nào. Sau đó chứng minh rằng mọi ánh xạ tuyến tính $C^\infty(\mathbb{R}) \to \mathbb{R}$ vừa là đạo hàm tại hai điểm $p \ne q$ đều bằng $0$.
:::

::: exercise exr:tgt-dtheta {level=2}
Cho $\omega = -y \, dx + x \, dy$ trên $\mathbb{R}^2$. Chứng minh rằng $\omega$ thu hẹp thành một đối vectơ $\omega_p = \omega|_{T_pS^1}$ tại mỗi điểm của $S^1$, và $\omega_p(\partial_\theta|_p) = 1$, với $\partial_\theta$ của @ex:tgt-circle-bundle. Suy ra $T^*S^1$ vi phôi với $S^1 \times \mathbb{R}$. Có phải $\omega_p = d\theta_p$ với một bản đồ góc $\theta$ không?
:::

::: exercise exr:tgt-hadamard-star {level=3}
1. Chứng minh @prop:tgt-hadamard cho một tập mở $U$ hình sao đối với $\mathbf{a}$: mỗi đoạn thẳng từ $\mathbf{a}$ đến một điểm của $U$ nằm trong $U$.
2. Với $n = 1$, chứng minh rằng hàm $g$ là duy nhất. Với $n = 2$, $\mathbf{a} = \mathbf{0}$ và $f(x, y) = xy$, tìm hai cặp $(g_1, g_2)$ khác nhau.
3. Chứng minh rằng bổ đề Hadamard không đúng cho $f(x) = x \lvert x \rvert$ tại $a = 0$: không có hàm liên tục $g$ nào với $f(x) = x g(x)$ và $g$ khả vi tại $0$.
:::

::: exercise exr:tgt-curve-classes {level=3}
Cho $p \in M$. Gọi hai đường cong trơn $\gamma, \sigma$ qua $p$, với $\gamma(0) = \sigma(0) = p$, là tương đương khi $(\varphi \circ \gamma)'(0) = (\varphi \circ \sigma)'(0)$ với một bản đồ $\varphi$ tại $p$.

1. Chứng minh rằng quan hệ này không phụ thuộc vào bản đồ.
2. Chứng minh rằng $[\gamma] \mapsto \gamma'(0)$ là một song ánh được xác định tốt từ tập các lớp lên $T_pM$.
3. Qua song ánh này, các lớp tạo thành một không gian vectơ. Mô tả tổng $[\gamma] + [\sigma]$ bằng một đường cong trong một bản đồ.
:::

::: exercise exr:tgt-product {level=3}
Cho $M$ và $N$ là các đa tạp trơn, với các phép chiếu $\pi_1 \colon M \times N \to M$ và $\pi_2 \colon M \times N \to N$. Chứng minh rằng ánh xạ
$$ T_{(p, q)}(M \times N) \to T_pM \oplus T_qN , \qquad v \mapsto \big( d(\pi_1)_{(p, q)}(v), \, d(\pi_2)_{(p, q)}(v) \big) $$
là một đẳng cấu. Mô tả các không gian tiếp xúc của mặt xuyến $S^1 \times S^1$ theo cách này, và chứng minh rằng $T(S^1 \times S^1)$ vi phôi với $S^1 \times S^1 \times \mathbb{R}^2$.
:::

::: exercise exr:tgt-boundary-diffeo {level=3}
Cho $F \colon M \to N$ là một vi phôi giữa các đa tạp trơn có biên: một song ánh sao cho $F$ và $F^{-1}$ trơn trong bản đồ, theo nghĩa của @sec:smf-boundary. Dùng @thm:tgt-invariance để chứng minh rằng $F(\partial M) = \partial N$ và $F(\operatorname{Int} M) = \operatorname{Int} N$. Suy ra mỗi vi phôi của hình cầu đóng $\bar B^n$ của @ex:smf-closed-ball biến mặt cầu $S^{n-1}$ lên chính nó.
:::

::: exercise exr:tgt-sphere-bundle {level=3}
Cho $E = \{ (\mathbf{p}, \mathbf{v}) \in \mathbb{R}^3 \times \mathbb{R}^3 : \lVert \mathbf{p} \rVert = 1, \ \mathbf{p} \cdot \mathbf{v} = 0 \}$, và đặt $\Phi(p, v) = \big( p, d\iota_p(v) \big)$ với $(p, v) \in TS^2$.

1. Chứng minh rằng $\Phi$ là một song ánh từ $TS^2$ lên $E$.
2. Chứng minh rằng các bản đồ tự nhiên của $\varphi_N$ và $\varphi_S$, khi chuyển sang $E$ qua $\Phi$, thỏa mãn các điều kiện của @lem:smf-ambient-charts.
3. Tính ánh xạ chuyển @eq:tgt-bundle-transition của hai bản đồ tự nhiên, dùng ma trận Jacobi của $\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2$.
:::

::: exercise exr:tgt-milnor {level=4 source=milnor1956}
Đọc bài báo năm 1956 của Milnor về các đa tạp đồng phôi với mặt cầu $7$ chiều [@milnor1956]. Ông dựng những đa tạp $7$ chiều nào, và từ những phân thớ nào trên $S^4$? Ông định nghĩa bất biến $\lambda$ nào, và tại sao nó cho thấy một số đa tạp này không vi phôi với $S^7$? Ông chứng minh chúng đồng phôi với $S^7$ như thế nào?
:::

::: exercise exr:tgt-kervaire {level=4 source=kervaire1960}
Đọc bài báo năm 1960 của Kervaire [@kervaire1960]. Đa tạp của ông có số chiều bao nhiêu, và nó được dựng như thế nào? Phát biểu định lý của bài báo bằng lời của bạn: nó nói gì về các cấu trúc trơn? Ông dùng bất biến nào, và bước nào của chứng minh cần đến cấu trúc trơn?
:::

::: exercise exr:tgt-compute {level=2 compute=true}
Gói `examples/G4/tangent` có biểu diễn địa phương `QuotientLocal` của ánh xạ thương $S^2 \to \mathbb{R}P^2$, từ bản đồ $\varphi_N$ sang bản đồ afin $\varphi_3$.

1. Chứng minh rằng ma trận Jacobi của $\hat{\pi}(\mathbf{u}) = 2\mathbf{u}/(s - 1)$ là $\frac{2}{s - 1} \big( I - \frac{2\mathbf{u}\mathbf{u}^{\mathsf T}}{s - 1} \big)$, với $s = \lVert \mathbf{u} \rVert^2$.
2. So sánh ma trận này và định thức @eq:tgt-double-cover-det với `Jacobian` tại $1000$ điểm ngẫu nhiên của $[-3, 3]^2$ có $\lvert s - 1 \rvert \ge 0.2$. Định thức tại $\mathbf{u} = (2, 0)$ và $(0.5, 0)$ bằng bao nhiêu?
3. Dùng `Pushforward` để tìm $d\pi$ của vectơ tọa độ $\partial/\partial u^1$ tại $\mathbf{u} = (2, 0)$. Tại sao kết quả chỉ có thành phần thứ nhất?
:::

::: exercise exr:tgt-lean {level=2 lean=true}
Trong Mathlib, vi phân của một ánh xạ giữa các đa tạp tại một điểm là `mfderiv`, một ánh xạ tuyến tính liên tục giữa các không gian tiếp xúc. Chứng minh rằng vi phân của ánh xạ đồng nhất của $\mathbb{R}$ tại $0$ là ánh xạ đồng nhất.

```lean
open Manifold in
example : mfderiv 𝓘(ℝ, ℝ) 𝓘(ℝ, ℝ) (id : ℝ → ℝ) 0 = ContinuousLinearMap.id ℝ ℝ := by
  sorry
```
:::

::: lean exr:tgt-lean
:::
