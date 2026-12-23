---
title: "Bài tập"
source: content/G8-riemannian-geometry/12-bochner-method/exercises.md
source_hash: "180eea93"
translator: agent
reviewed_by: ""
---

::: exercise exr:boch-divergence {level=1}
Cho $\omega$ là một $1$-dạng và $X = \omega^\sharp$. Chứng minh rằng $\delta\omega = -\operatorname{div} X$, và viết $\delta\omega$ trong một bản đồ.
:::

::: exercise exr:boch-circle-sphere {level=1}
Tìm mọi $1$-dạng điều hòa của $S^1 \times S^2$ với mêtric tích. Không dùng định lý Hodge.
:::

::: exercise exr:boch-sphere-radius {level=1}
Tìm $\operatorname{Ric}$, cận của @thm:boch-lichnerowicz và $\lambda_1$ của mặt cầu $S^n(r)$, $n \ge 2$.
:::

::: exercise exr:boch-flat-killing {level=1}
Tìm mọi trường Killing của một xuyến phẳng $\mathbb{R}^n/\Lambda$. Với những $n$ nào thì cận của @prop:boch-killing-number đạt được?
:::

::: exercise exr:boch-star {level=2}
Cho $M$ có định hướng. Dùng @eq:boch-star để chứng minh $\star\Delta_H = \Delta_H\star$. Vậy toán tử sao biến một dạng điều hòa thành một dạng điều hòa. Điều gì suy ra cho số chiều của các không gian $\mathcal{H}^k(M)$?
:::

::: exercise exr:boch-product-tori {level=2}
Cho $S$ và $T$ là các xuyến phẳng. Chứng minh rằng mỗi $k$-dạng điều hòa trên $S \times T$ là một tổng của các dạng $\alpha \wedge \beta$, trong đó $\alpha$ điều hòa trên $S$ và $\beta$ điều hòa trên $T$. Viết $b_k(S \times T)$ theo các số Betti của $S$ và $T$.
:::

::: exercise exr:boch-normal {level=2}
Chứng minh @cor:boch-functions trong các tọa độ với $g_{ij} = \delta_{ij}$ và $\partial_l g_{ij} = 0$ tại $p$, chẳng hạn trong tọa độ chuẩn tắc.
:::

::: exercise exr:boch-bi-invariant {level=2}
Cho $G$ là một nhóm Lie compact với một mêtric song bất biến. Một dạng là song bất biến nếu mọi phép tịnh tiến trái và phải đều bảo toàn nó. Chứng minh rằng mỗi dạng song bất biến là điều hòa. Dùng ánh xạ $\nu(x) = x^{-1}$.
:::

::: exercise exr:boch-parallel {level=2}
Chứng minh rằng một dạng song song trên một đa tạp Riemann bất kỳ là điều hòa. Tìm một $1$-dạng điều hòa không song song, một lần trên $\mathbb{R}^2$ và một lần trên một mặt compact.
:::

::: exercise exr:boch-low-dimension {level=3}
Cho $M$ compact và liên thông với $\operatorname{Ric} \ge 0$.

1. Giả sử $b_1(M) = n - 1$, $n \ge 2$. Chứng minh rằng $M$ phẳng và không định hướng được. Đó là mặt nào khi $n = 2$? Cho một ví dụ với $n = 3$.
2. Những mặt nào xuất hiện khi $n = 2$ và $b_1 = 0$?
3. Giả sử $n = 3$, $b_1 = 1$. Chứng minh rằng $M$ là thương của $\mathbb{R} \times F$ theo một ánh xạ $(t, x) \mapsto (t + c, \varphi(x))$, trong đó $F$ là một mặt compact liên thông với $K \ge 0$ và $\varphi$ là một phép đẳng cự của $F$. Những $F$ nào xuất hiện? Sai khác một vi phôi, những $M$ nào xuất hiện nếu $F$ là $S^2$ hoặc $\mathbb{R}P^2$ với mêtric tròn?
:::

::: exercise exr:boch-torus-group {level=3}
Cho $M$ compact và liên thông với $\operatorname{Ric} \le 0$. Chứng minh rằng thành phần đơn vị của $\operatorname{Iso}(M)$ là một xuyến có số chiều không quá $n$.
:::

::: exercise exr:boch-gradient-sum {level=3}
Cho $f$ là một hàm riêng với $\lambda > 0$ trên một mặt compact liên thông $M$, và đặt $C = |\nabla f|^2 + f^2$.

1. Chứng minh rằng $C$ là hằng với các hàm riêng thứ nhất của mặt cầu đơn vị $S^2$.
2. Giả sử $C$ là hằng. Tính $\operatorname{Hess} f$ ở những nơi $\nabla f \ne 0$, và dùng @eq:boch-functions để chứng minh rằng $\lambda = 2$ và $K = 1$, hoặc $\lambda = 1$ và $K = 0$.
3. Kết luận rằng $C$ không phải là hằng với một ellipsoid tròn xoay có $c \ne 1$.
:::

::: exercise exr:boch-dual-lattice {level=3}
Cho $T = \mathbb{R}^n/\Lambda$, và gọi $\Lambda^*$ là dàn đối ngẫu gồm mọi $\xi$ với $\langle \xi, x \rangle \in \mathbb{Z}$ với mọi $x \in \Lambda$. Chứng minh rằng các trị riêng của $-\Delta$ là các số $4\pi^2|\xi|^2$ với $\xi \in \Lambda^*$. Vậy $\lambda_1 = 4\pi^2 \min_{\xi \ne 0} |\xi|^2$. Chứng minh rằng với $n \ge 2$ không có một cận dưới dương nào của $\lambda_1$ chung cho mọi $M$ có $\operatorname{Ric} \ge 0$ và có thể tích $1$.
:::

::: exercise exr:boch-einstein-three {level=3}
Cho $M$ là một đa tạp compact có số chiều $3$ với $\operatorname{Ric} = 2g$, và cho $\omega$ là một $1$-dạng với $\delta\omega = 0$ và $X = \omega^\sharp$.

1. Chứng minh rằng $\frac12 \int_M |\mathcal{L}_X g|^2 \, dV_g = (\Delta_H\omega, \omega) - 2\int_M \operatorname{Ric}(X, X) \, dV_g$, trong đó chuẩn của một dạng đối xứng là tổng trên mọi cặp chỉ số.
2. Kết luận rằng $\Delta_H\omega = 4\omega$ khi và chỉ khi $X$ là một trường Killing.
3. Không gian các dạng này trên mặt cầu đơn vị $S^3$ lớn đến mức nào?
:::

::: exercise exr:boch-maximum {level=4 source=bochner1946}
Bài báo của Bochner bàn về các trường vectơ và độ cong Ricci. Sau đây là một chứng minh cho trường hợp dấu ngặt, dùng một giá trị lớn nhất thay cho một tích phân. Cho $M$ compact.

1. Giả sử $\operatorname{Ric} > 0$ khắp nơi, và cho $X$ là một trường với $\operatorname{div} X = 0$ sao cho $\nabla X$ đối xứng. Xét $|X|^2$ tại một điểm mà nó đạt giá trị lớn nhất, và chứng minh $X = 0$.
2. Giả sử $\operatorname{Ric} < 0$ khắp nơi, và $\nabla X$ phản đối xứng. Chứng minh $X = 0$.
3. Lập luận này không cho những trường hợp nào của @thm:boch-bochner và @thm:boch-killing? Sau đó hãy đọc bài báo và so sánh các trường và các chứng minh trong đó với những điều ở đây.
:::

::: exercise exr:boch-lowest {level=4 source=petersenwink2021}
Cho $M$ compact và liên thông, cho $1 \le k \le \frac{n}{2}$, và gọi $\rho_1 \le \rho_2 \le \dots$ là các trị riêng của $\hat{R}$ tại một điểm, kể cả bội. Sau đây là một định lý của Petersen và Wink: nếu $\rho_1 + \dots + \rho_{n-k} > 0$ tại mọi điểm, thì $b_k(M) = 0$.

1. Cho $\Xi \in \Lambda^2 T_pM$ với $|\Xi| = 1$. Chứng minh rằng $|\Xi\omega|^2 \le k|\omega|^2$ với mỗi $k$-dạng $\omega$. Dùng một cơ sở trực chuẩn mà trong đó $\Xi = \sum \mu_j \, e_{2j-1} \wedge e_{2j}$.
2. Chứng minh rằng $\langle \mathcal{R}(\omega), \omega \rangle \ge k(\rho_1 + \dots + \rho_{n-k}) |\omega|^2$, và chứng minh định lý.
3. Kiểm tra định lý trên $\mathbb{C}P^2$ với $k = 1$ và $k = 2$.
:::

::: exercise exr:boch-spheroids {level=2 compute=true}
1. Tính $\lambda_1$ và $nk$ cho các ellipsoid tròn xoay với $c = 0.5$, $1$ và $2$, rồi với $c = 0.9$ và $1.1$. Giá trị $\lambda_1$ đạt được với tần số nào?
2. Tính $\lambda_1$ với $c = 0.2$, $0.1$ và $0.05$. Ellipsoid tròn xoay trở thành một đĩa phẳng có hai mặt. So sánh với $3.38996$, trị riêng dương nhỏ nhất của đĩa đơn vị đối với các hàm có đạo hàm theo pháp tuyến bằng $0$ trên biên.
:::

::: exercise exr:boch-lean {level=2 lean=true}
Chứng minh trong Lean bước sau của @prop:boch-shortest: một vectơ $h$ trực giao với $e$ thì không dài hơn $h + e$.

```lean
example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] (h e : V)
    (he : inner ℝ h e = 0) : ‖h‖ ≤ ‖h + e‖ := by
  sorry
```
:::
