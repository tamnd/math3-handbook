---
title: "Bài tập"
source: content/G16-symplectic-geometry/05-moment-maps/exercises.md
source_hash: "cf8bb398"
translator: agent
reviewed_by: ""
---

::: exercise exr:momt-space-translations {level=1}
Nhóm $\mathbb{R}^3$ tác động lên $T^*\mathbb{R}^3$ bởi $a \cdot (q, p) = (q + a, p)$. Tìm mọi ánh xạ mômen của nó. Những ánh xạ nào trong số đó là đẳng biến?
:::

::: exercise exr:momt-diagonal-circle {level=1}
Cho $T^1$ tác động lên $\mathbb{C}^2$ bởi $t \cdot z = e^{-2\pi it}z$. Tìm ánh xạ mômen $\mu$ với $\mu(0) = 0$, ảnh của nó và các tập mức của nó. Tại những điểm nào thì $d\mu = 0$?
:::

::: exercise exr:momt-weights {level=1}
Cho $T^1$ tác động lên $\mathbb{C}^2$ bởi $t \cdot (z_1, z_2) = (e^{-2\pi it}z_1, e^{-4\pi it}z_2)$. Tìm ánh xạ mômen $\mu$ với $\mu(0) = 0$, nhóm con ổn định của mỗi điểm, và ảnh của mặt cầu đơn vị $S^3$ qua $\mu$.
:::

::: exercise exr:momt-constant {level=1}
Cho $\mu$ là một ánh xạ mômen đẳng biến trên $M \ne \emptyset$, và cho $\eta \in \mathfrak{g}^*$. Chứng tỏ rằng $\mu + \eta$ đẳng biến khi và chỉ khi $g \cdot \eta = \eta$ với mọi $g \in G$. Những $\eta$ nào là có thể với $SO(3)$, và những phần tử nào là có thể với một xuyến?
:::

::: exercise exr:momt-subgroup {level=2}
Cho $G$ tác động lên $(M, \omega)$ với một ánh xạ mômen đẳng biến $\mu$, cho $H$ là một nhóm con Lie, và cho $\rho \colon \mathfrak{g}^* \to \mathfrak{h}^*$ là phép hạn chế một hàm tuyến tính lên $\mathfrak{h}$.

1. Chứng tỏ rằng $\rho \circ \mu$ là một ánh xạ mômen đẳng biến của $H$.
2. Đường tròn gồm các phần tử $(s, 2s)$ của $T^2$ tác động lên $\mathbb{C}P^2$ như trong @ex:momt-cpn-simplex. Tìm ánh xạ mômen của nó và ảnh. Nó có những điểm bất động nào?
:::

::: exercise exr:momt-products {level=2}
Cho $G$ tác động lên $(M_1, \omega_1)$ và lên $(M_2, \omega_2)$ với các ánh xạ mômen $\mu_1$ và $\mu_2$.

1. Tìm một ánh xạ mômen của tác động $g \cdot (x_1, x_2) = (g \cdot x_1, g \cdot x_2)$ lên $M_1 \times M_2$ với dạng $\omega_1 \oplus \omega_2$.
2. Cho $SO(3)$ tác động lên $S^2 \times S^2$ theo cách này. Tìm ảnh của ánh xạ mômen và nghịch ảnh của $0$. Chứng tỏ rằng nghịch ảnh này là một đa tạp con Lagrange.
:::

::: exercise exr:momt-sl2-plane {level=2}
Nhóm $SL(2, \mathbb{R}) = \operatorname{Sp}(2)$ tác động lên $\mathbb{R}^2$. Cho $\xi$ là ma trận có các hàng $(a, b)$ và $(c, -a)$.

1. Tính $\mu_\xi(q, p)$. $\xi$ nào cho dao động tử điều hòa $\frac12(q^2 + p^2)$?
2. Chứng tỏ rằng $\xi \mapsto \mu_\xi$ là một song ánh từ đại số Lie đến các dạng toàn phương trên $\mathbb{R}^2$, và rằng nó đưa móc của các ma trận đến móc Poisson.
3. Mô tả ảnh của $\mu$ trong $\mathbb{R}^3$, với các giá trị của $\mu$ trên một cơ sở làm tọa độ.
:::

::: exercise exr:momt-sl2-orbits {level=2}
Với $G = SL(2, \mathbb{R})$, viết $\eta \in \mathfrak{g}^*$ dưới dạng $\eta(\xi) = \operatorname{tr}(A\xi)$ với một ma trận thực $A$ cỡ $2 \times 2$ có vết $0$.

1. Chứng tỏ rằng $g \cdot \eta$ ứng với $gAg^{-1}$.
2. Tìm mọi quỹ đạo, và vẽ chúng trong không gian các ma trận $A$ có các hàng $(x, y + z)$ và $(y - z, -x)$. Có bao nhiêu quỹ đạo có $\det A = 0$?
3. Những quỹ đạo nào không đóng?
:::

::: exercise exr:momt-spectrum-two-ones {level=2}
Cho $\mathcal{O}$ là tập các ma trận Hermite cỡ $3 \times 3$ có các trị riêng $1$, $1$ và $0$. Chứng tỏ rằng $A \mapsto I - A$ là một vi phôi từ $\mathcal{O}$ đến $\mathbb{C}P^2$, và so sánh các dạng $\omega_{\mathcal{O}}$ và $\omega_{\mathrm{FS}}$. Ảnh của ánh xạ đưa $A$ đến đường chéo của nó là gì?
:::

::: exercise exr:momt-one-map {level=2}
Cho $G$ là một nhóm Lie với $[\mathfrak{g}, \mathfrak{g}] = \mathfrak{g}$ tác động symplectic lên một đa tạp liên thông $M$. Chứng tỏ rằng có nhiều nhất một ánh xạ mômen đẳng biến, và có đúng một nếu $G$ compact. Từ "đẳng biến" có cần thiết không?
:::

::: exercise exr:momt-conjugation {level=2}
Cho $g \in U(n)$ tác động lên các ma trận phức cỡ $n \times n$ bởi $g \cdot Z = gZg^{-1}$, với dạng $\omega_0$ của $\mathbb{C}^{n^2}$. Tìm ánh xạ mômen với phép ghép cặp @eq:momt-pairing. Viết $Z = A + iB$ với $A$ và $B$ Hermite, nên nhóm tác động lên các cặp ma trận Hermite, và biểu diễn ánh xạ mômen qua $A$ và $B$. $\mu(Z) = 0$ có nghĩa là gì?
:::

::: exercise exr:momt-line-area {level=2}
Cho $T^1$ tác động lên $(\mathbb{C}P^1, \omega_{\mathrm{FS}})$ bởi $t \cdot [z_0 : z_1] = [z_0 : e^{-2\pi it}z_1]$.

1. Tìm ảnh của ánh xạ mômen $\mu$ của @ex:momt-cpn-simplex.
2. Dùng $\mu$ và $t$ làm tọa độ bên ngoài các điểm bất động, và chứng tỏ rằng diện tích là độ dài của ảnh.
3. Điều gì thay đổi nếu $t$ tác động bởi $[z_0 : e^{-4\pi it}z_1]$?
:::

::: exercise exr:momt-orbit-volume {level=3}
Cho $\lambda_1 > \dots > \lambda_n$, cho $\mathcal{O}_\lambda$ là quỹ đạo của $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ trong $\mathfrak{u}(n)^*$ với dạng $\omega$ của nó, và cho $m = \frac12n(n - 1)$. Thể tích của $\mathcal{O}_\lambda$ là tích phân của $\omega^m/m!$. Chứng tỏ rằng nó bằng $C_n\prod_{j < k}(\lambda_j - \lambda_k)$ với một hằng số $C_n > 0$ chỉ phụ thuộc vào $n$. Tìm $C_2$.
:::

::: exercise exr:momt-cotangent-group {level=3}
Một nhóm Lie $G$ tác động lên chính nó từ bên trái bởi $h \cdot g = hg$ và bởi $h \cdot g = gh^{-1}$. Cho $\mu_L$ và $\mu_R$ là các ánh xạ mômen @eq:momt-lifted của các tác động được nâng lên $T^*G$.

1. Tìm $\mu_L$ và $\mu_R$ tại một đối vectơ $\alpha \in T_g^*G$, và chứng tỏ rằng $\mu_L(\alpha) = -g \cdot \mu_R(\alpha)$.
2. Chứng tỏ rằng $\alpha \mapsto (g, \mu_L(\alpha))$ là một vi phôi $T^*G \to G \times \mathfrak{g}^*$, và viết cả hai tác động trên $G \times \mathfrak{g}^*$.
3. Động năng của một vật rắn là một hàm của $\mu_R$. @thm:momt-noether nói gì về $\mu_L$?
:::

::: exercise exr:momt-genus-two {level=3}
Cho $\Sigma$ là một mặt đóng, liên thông, đã định hướng có giống $2$ với một dạng diện tích, và cho $T^1$ tác động symplectic lên nó với một ánh xạ mômen $\mu$ và trường $X$. Chứng tỏ rằng tác động này tầm thường, theo cách sau.

1. Cho $\beta$ là một $1$-dạng đóng, và cho $\bar\beta$ là trung bình của nó trên $T^1$. Chứng tỏ rằng $\bar\beta - \beta$ khớp và rằng $\bar\beta(X) = 0$.
2. Giả sử tác động không tầm thường. Chứng tỏ rằng $\int_\Sigma\beta \wedge \gamma = 0$ với mọi $1$-dạng đóng $\beta$ và $\gamma$.
3. Tìm các $1$-dạng đóng trên $\Sigma$ mà với chúng tích phân này khác $0$. Chứng minh dùng $\mu$ ở đâu?
:::

::: exercise exr:momt-space-motions {level=4 source=arathoonmontaldi2018}
Cho $G$ là nhóm các phép dời hình $x \mapsto Rx + b$ của $\mathbb{R}^3$, $R \in SO(3)$. Viết $(w, v)$ cho phần tử của $\mathfrak{g}$ có trường $x \mapsto w \times x + v$, và $(L, p)$ cho phần tử $(w, v) \mapsto L \cdot w + p \cdot v$ của $\mathfrak{g}^*$.

1. Chứng tỏ rằng $(R, b) \cdot (L, p) = (RL + b \times Rp, Rp)$. Tìm hai hàm không đổi trên các quỹ đạo, và tìm mọi quỹ đạo.
2. Cho $\rho > 0$ và $s \in \mathbb{R}$. Chứng tỏ rằng quỹ đạo $\mathcal{O}_{\rho, s}$ của $(su, \rho u)$, $\lvert u\rvert = 1$, là phân thớ tiếp xúc của $S^2$ khi xem như đa tạp.
3. Đồng nhất nó với $T^*S^2$ sao cho $\omega = \omega_{T^*S^2} + s\,\pi^*\sigma$. Ở đây $\sigma$ là dạng diện tích của $S^2$, và $\pi$ là phép chiếu.
4. Với những $\rho$ và $s$ nào thì $\omega$ khớp? $\rho$ có làm thay đổi đa tạp symplectic không?
:::

::: exercise exr:momt-hull {level=2 compute=true}
Viết một chương trình nhận một phổ $(\lambda_1, \lambda_2, \lambda_3)$ và vẽ các điểm $(a_{11}, a_{22})$ của nhiều ma trận ngẫu nhiên $U\operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)\,U^*$ cùng với bao lồi của chúng. Tính diện tích của bao lồi với $(3, 1, 0)$ và $(2, 2, 0)$, với $2000$ và với $20000$ ma trận. So sánh nó với diện tích của đa giác có các đỉnh là các hoán vị.
:::

::: exercise exr:momt-lean-linear {level=2 lean=true}
Cho $\omega$ là một dạng song tuyến tính phản đối xứng, và cho $\xi$ thỏa mãn $\omega(\xi u, w) + \omega(u, \xi w) = 0$. Chứng minh rằng $f(z) = \frac12\omega(\xi z, z)$ thỏa mãn $f(z + tv) = f(z) + t\,\omega(\xi z, v) + t^2f(v)$. Vậy đạo hàm của nó tại $z$ theo hướng $v$ là $\omega(\xi z, v)$.

```lean
example (V : Type*) [AddCommGroup V] [Module ℝ V]
    (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (X : V →ₗ[ℝ] V)
    (skew : ∀ u w, B u w = -B w u)
    (sp : ∀ u w, B (X u) w + B u (X w) = 0) (z v : V) :
    HasDerivAt (fun t : ℝ => B (X (z + t • v)) (z + t • v) / 2)
      (B (X z) v) 0 := by
  sorry
```
:::
