---
title: "Bài tập"
source: content/G16-symplectic-geometry/06-reduction/exercises.md
source_hash: "0d324390"
translator: agent
reviewed_by: ""
---

::: exercise exr:redu-translation {level=1}
Cho $\mathbb{R}$ tác động lên $\mathbb{R}^{2n}$ bởi $q_1 \mapsto q_1 + t$. Tìm ánh xạ mômen $\mu$ với $\mu(0) = 0$, và mô tả $\mu^{-1}(c)/\mathbb{R}$ cùng với dạng của nó trong các tọa độ.
:::

::: exercise exr:redu-sphere-levels {level=1}
Đường tròn quay mặt cầu đơn vị với $\mu = 2\pi h$. Với những $c$ nào thì mức là rỗng, và với những giá trị nào thì tác động lên nó là tự do? Khi đó không gian rút gọn là gì?
:::

::: exercise exr:redu-poles {level=1}
Đường tròn quay $S^2$ và tác động lên $T^*S^2$. Chứng tỏ rằng đúng hai điểm của $\mu^{-1}(0)$ có nhóm con ổn định không tầm thường.
:::

::: exercise exr:redu-stiefel-dimension {level=1}
Tính số chiều của không gian rút gọn của @ex:redu-grassmannian từ $\dim M - 2\dim G$. Khi nào nó bằng $0$?
:::

::: exercise exr:redu-two-spheres {level=2}
Đường tròn quay cả hai nhân tử của $S^2 \times S^2$, với dạng $\sigma \oplus \sigma$ và $\mu = 2\pi(h_1 + h_2)$. Tại những mức nào thì tác động là tự do? Chứng tỏ rằng không gian rút gọn tại một mức $c$ như vậy là một mặt cầu có diện tích $4\pi - \lvert c\rvert$.
:::

::: exercise exr:redu-scaled-fs {level=2}
Cho $r > 0$. Chứng tỏ rằng không gian rút gọn của $\mathbb{C}^{n+1}$ tại mức $\pi r^2$ của $\pi\lvert z\rvert^2$ là $(\mathbb{C}P^n, r^2\omega_{\mathrm{FS}})$, và rằng một đường thẳng có diện tích $\pi r^2$ trong đó.
:::

::: exercise exr:redu-central-force {level=2}
Cho $H = \frac{\lvert p\rvert^2}{2m} + V(\lvert q\rvert)$ trên $\{ q \ne 0 \} \subset T^*\mathbb{R}^3$, và $\eta \in \mathbb{R}^3$ với $\lvert\eta\rvert = \ell > 0$. Chứng tỏ rằng $M//_\eta SO(3)$ có các tọa độ $r = \lvert q\rvert > 0$ và $p_r = p \cdot q/r$, dạng $dr \wedge dp_r$ và năng lượng $\frac{p_r^2}{2m} + V(r) + \frac{\ell^2}{2mr^2}$.
:::

::: exercise exr:redu-triangles {level=2}
Cho mỗi số trong $r_1, r_2, r_3 > 0$ nhỏ hơn tổng của hai số kia. Chứng tỏ rằng không gian các tam giác với các cạnh này là một điểm.
:::

::: exercise exr:redu-lagrangian {level=2}
Trong @thm:redu-mwm, cho $L \subset \mu^{-1}(0)$ là một đa tạp con Lagrange nhúng đóng của $M$ với $gL = L$ với mọi $g$. Chứng tỏ rằng $L/G$ là một đa tạp con Lagrange của $M//G$.
:::

::: exercise exr:redu-torus {level=2}
Cho $T^n$ tác động lên $T^*T^n$ bởi các phép tịnh tiến được nâng. Tìm mọi không gian rút gọn.
:::

::: exercise exr:redu-ellipsoid {level=2}
Cho $C = \{ \pi\lvert z_1\rvert^2/a + \pi\lvert z_2\rvert^2/b = 1 \} \subset \mathbb{C}^2$ với $a, b > 0$ và $a/b$ vô tỉ. Tìm bao đóng của mỗi lá của $C$. Chứng tỏ rằng không gian các lá không phải là Hausdorff.
:::

::: exercise exr:redu-hopf-class {level=2}
Cho $t \cdot z = e^{-2\pi it}z$ trên $S^3$. Chứng tỏ rằng $\alpha_z(v) = \frac{1}{2\pi}\langle -iz, v\rangle$ là một dạng liên thông và rằng $\beta = -\frac1\pi\omega_{\mathrm{FS}}$. Tích phân của $\beta$ trên $\mathbb{C}P^1$ là gì?
:::

::: exercise exr:redu-finite {level=2}
Cho một nhóm hữu hạn $\Gamma$ tác động tự do lên $(M, \omega)$ bởi các vi phôi symplectic. Chứng tỏ rằng $M/\Gamma$ có một dạng symplectic được kéo lùi về $\omega$. Vì sao điều này không đúng với ánh xạ xuyên tâm đối của $(S^2, \sigma)$?
:::

::: exercise exr:redu-equal-sides {level=3}
Xét các đa giác có bốn cạnh độ dài $1$. Chứng tỏ rằng $SO(3)$ tác động tự do lên $\mu^{-1}(0)$ trừ trên các đa giác nằm trên một đường thẳng, và rằng các đa giác này là ba điểm của thương. Chúng có những đường chéo $d$ nào?
:::

::: exercise exr:redu-monopole {level=3}
Đường tròn tác động lên $T^*S^3$ bởi phép nâng của tác động của @exr:redu-hopf-class. Chứng tỏ rằng không gian rút gọn tại mức $c$ là $T^*\mathbb{C}P^1$ với dạng $\omega_{\mathrm{can}} + \frac c\pi\tau^*\omega_{\mathrm{FS}}$. Hàm $\frac12\lvert p\rvert^2$ trở thành hàm nào? Với $c$ nào thì dạng là khớp?
:::

::: exercise exr:redu-two-cuts {level=3}
Cho $\mu([z]) = \pi\sum_{j \le n}\lvert z_j\rvert^2/\lvert z\rvert^2$ trên $\mathbb{C}P^n$, và cho $0 < c < \pi$.

1. Tìm tác động của đường tròn, và chứng tỏ rằng nó là tự do ở nơi $0 < \mu < \pi$.
2. Chứng tỏ rằng phép cắt $\{\mu \le c\}$ là $(\mathbb{C}P^n, \frac c\pi\omega_{\mathrm{FS}})$ và rằng phép cắt kia là một phép nổ.
3. Tính cả hai thể tích và tổng của chúng.
4. Chứng tỏ rằng $M//_cS^1$ nằm trong hai phép cắt với các phân thớ pháp là liên hợp phức của nhau.
:::

::: exercise exr:redu-sampling {level=2 compute=true}
Cho $A$ là diện tích của không gian các tứ giác với các cạnh $r_j$, và cho $V_\varepsilon$ là thể tích của $\{\lvert\sum r_ju_j\rvert < \varepsilon\}$ trong tích của bốn mặt cầu. Với $\varepsilon$ nhỏ ta có $V_\varepsilon \approx 8\pi^2 \cdot \frac{4\pi}{3}\varepsilon^3 \cdot A$, trong đó $8\pi^2$ là thể tích của $SO(3)$. Ước lượng $A$ bằng cách lấy mẫu với các cạnh $1, 2, 2, 2.5$, và so sánh với @eq:redu-diagonal-range.
:::

::: exercise exr:redu-lean-quotient {level=2 lean=true}
Cho $\omega$ là một dạng thay phiên trên $V$, và cho $K = W^\omega = \{ v : \omega(v, w) = 0 \text{ với mọi } w \in W \}$. Chứng minh rằng $\omega$ cho một dạng không có hạt nhân trên $W/(W \cap K)$. Với một $W$ đối đẳng hướng, đây là $W/W^\omega$.

```lean
example (V : Type*) [AddCommGroup V] [Module ℝ V]
    (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (alt : ∀ v, B v v = 0)
    (W K : Submodule ℝ V) (hK : ∀ v, v ∈ K ↔ ∀ w ∈ W, B v w = 0) :
    ∃ C : (W ⧸ K.comap W.subtype) →ₗ[ℝ]
          (W ⧸ K.comap W.subtype) →ₗ[ℝ] ℝ,
      (∀ v w : W, C (Submodule.Quotient.mk v)
          (Submodule.Quotient.mk w) = B v w) ∧
      ∀ x, (∀ y, C x y = 0) → x = 0 := by
  sorry
```
:::
