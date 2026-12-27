---
title: "Bài tập"
source: content/G16-symplectic-geometry/02-darboux-moser/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: exercise exr:darb-sphere-products {level=1}
Trong các đa tạp đóng $S^2$, $S^4$, $S^1 \times S^1$, $S^1 \times S^3$, $S^2 \times S^2$ và $S^2 \times S^4$, những đa tạp nào mang một dạng symplectic? Dùng việc $H^2(S^2 \times S^4)$ có số chiều $1$.
:::

::: exercise exr:darb-shears {level=1}
Cho $f$ là một hàm trơn trên $\mathbb{R}^n$. Chứng tỏ rằng $(q, p) \mapsto (q, p + \nabla f(q))$ là một vi phôi symplectic của $(\mathbb{R}^{2n}, \omega_0)$. Dùng điều này để tìm một ánh xạ của $\mathbb{R}^2$ giữ nguyên diện tích và biến đường thẳng $p = 0$ thành một parabol.
:::

::: exercise exr:darb-exponential-chart {level=1}
Tìm hai bản đồ Darboux cho $\omega = e^q\,dq \wedge dp$ được xác định trên toàn bộ $\mathbb{R}^2$, một bản đồ với $P = p$ và một bản đồ với $Q = q$. Ảnh của chúng là gì?
:::

::: exercise exr:darb-line-area {level=1}
1. Trong bản đồ afin của $\mathbb{C}P^1$, với $R$ nào thì đĩa $|w| < R$ có một phần ba toàn bộ diện tích đối với $\omega_{\mathrm{FS}}$?
2. $\Psi$ biến đĩa nào của hình cầu thành đĩa đó? So sánh các diện tích.
:::

::: exercise exr:darb-surface-square {level=2}
Cho $\Sigma$ là một mặt đóng liên thông được định hướng với một dạng diện tích $\omega$ có toàn bộ diện tích là $A$.

1. Chứng tỏ rằng đường chéo của $\Sigma \times \Sigma$ là một đa tạp con symplectic đối với $\omega \oplus \omega$, và tìm diện tích của nó. Hạn chế của $\omega \oplus -\omega$ trên đường chéo là gì?
2. Chứng tỏ rằng $b_2(\Sigma \times \Sigma) \ge 2$.
:::

::: exercise exr:darb-cotangent-sphere {level=2}
Cho $N$ là $T^*S^2$ bỏ đi lát cắt không, với dạng $-d\lambda$ và mêtric tròn.

1. Chứng tỏ rằng $N$ không chứa đa tạp con symplectic đóng nào có số chiều dương.
2. Cho $H(x, \xi) = |\xi|$ trên $N$. Chứng tỏ rằng mọi quỹ đạo của $X_H$ là các đường tròn với chu kỳ $2\pi$. Với các đường tròn lớn, dùng phép phản xạ qua mặt phẳng đi qua $0$ chứa $x$ và phương của $\xi$.
3. Vì sao tác động này của đường tròn không mở rộng được lên $T^*S^2$ như dòng của một hàm trơn $H$ với $H = |\xi|$ trên $N$?
:::

::: exercise exr:darb-unitary-primitive {level=2}
Cho $\alpha = \frac12\sum_i (q_i\,dp_i - p_i\,dq_i)$ trên $\mathbb{R}^{2n}$. Chứng tỏ rằng $\alpha_z(v) = \frac12\omega_0(z, v)$ và $d\alpha = \omega_0$. Chứng tỏ rằng mỗi ánh xạ tuyến tính symplectic giữ nguyên $\alpha$, nói riêng là mỗi ánh xạ unita. Phép quay của $\mathbb{R}^2$ một góc vuông có giữ nguyên $-\lambda = -p\,dq$ không?
:::

::: exercise exr:darb-infinite-area {level=2}
Trên $\mathbb{R}^2$ cho $\omega_1 = \frac{1}{\pi}(1 + q^2 + p^2)^{-2}\omega_0$.

1. Chứng tỏ rằng $\omega_0$ và $\omega_1$ được nối bởi một đường các dạng symplectic và mọi dạng này đều khớp. Chứng tỏ rằng không vi phôi nào của $\mathbb{R}^2$ đưa một trong hai dạng đến dạng kia.
2. Phương pháp Moser với một nguyên hàm $g(r)\,d\theta$ cho một trường xuyên tâm $X_t$. Dòng của nó đưa những điểm nào ra vô cực khi $t \to 1$?
:::

::: exercise exr:darb-boundary {level=2}
Cho $M$ là một đa tạp compact có biên, và cho $\omega_t = \omega_0 + d\beta_t$, với $t$ trong một khoảng mở quanh $[0, 1]$, là một đường trơn các dạng symplectic. Giả sử $\beta_0 = 0$ và mọi $\beta_t$ bằng $0$ trên cùng một lân cận của $\partial M$.

1. Tìm một phép đẳng luân $\psi_t$ của $M$ là ánh xạ đồng nhất ở gần $\partial M$ và thỏa mãn $\psi_t^*\omega_t = \omega_0$.
2. Cho hai dạng symplectic trên đĩa đơn vị đóng trùng nhau ở gần biên và sai khác một dạng khớp nhưng không liên hệ với nhau bởi vi phôi nào.
:::

::: exercise exr:darb-six-sphere {level=2}
Có một họ trơn $J$ các cấu trúc phức trên các không gian tiếp xúc của $S^6$ (được phát biểu trong [@cannasdasilva2001, Lecture 13]). Dùng $J$ và một mêtric để tìm một $2$-dạng không suy biến trên $S^6$. Chứng tỏ rằng không $2$-dạng không suy biến nào trên $S^6$ là đóng.
:::

::: exercise exr:darb-volume-cpn {level=2}
Chứng tỏ rằng thể tích của $\mathbb{C}P^n$ đối với dạng thể tích $\omega_{\mathrm{FS}}^n/n!$ là $\pi^n/n!$. Với tích phân trên hình cầu, dùng các hàm $s_j = |z_j|^2$.
:::

::: exercise exr:darb-s2xs2-areas {level=2}
Với ký hiệu của @ex:darb-s2xs2, cho $\omega_{a,b} = \frac{1}{4\pi}(a\sigma \oplus b\sigma)$ với $a, b > 0$, và cho $\psi$ là một vi phôi của $S^2 \times S^2$.

1. Chứng tỏ rằng $\psi^*A$ là một trong bốn lớp $\pm A$, $\pm B$. Với hệ số, dùng một bậc.
2. Chứng tỏ rằng $\psi^*\omega_{a',b'} = \omega_{a,b}$ chỉ có thể xảy ra với $\{ a', b' \} = \{ a, b \}$.
3. Cho $a \ne b$. Chứng tỏ rằng không vi phôi nào đưa $\omega_{a,b}$ đến một bội của $\omega_{1,1}$.
:::

::: exercise exr:darb-square {level=3}
Cho $f > 0$ là một hàm trơn trên hình vuông $K = [0, 1]^2$, bằng $1$ ở gần biên và thỏa mãn $\int_K f = 1$. Chứng tỏ rằng có một vi phôi $\psi$ của $K$ là ánh xạ đồng nhất ở gần biên và có $\det d\psi = f$. Với nguyên hàm, chọn một hàm trơn $\rho(x)$ có giá compact trong $(0, 1)$ và $\int \rho = 1$, rồi dùng nó để hiệu chỉnh $\int_0^x (1 - f)$.
:::

::: exercise exr:darb-torus-by-hand {level=3}
Cho $\omega = f\,dx \wedge dy$ và $\omega'$ là hai dạng symplectic trên $T^2$ có cùng lớp. Tìm một phép đẳng luân $\psi_t$ với $\psi_1^*\omega' = \omega$ mà không dùng phương trình vi phân. Trước hết cho $f > 0$ có tích phân $1$ và $\omega' = dx \wedge dy$. Đưa $x$ đến diện tích $F(x)$ của phần giữa $0$ và $x$, và tìm tọa độ thứ hai của ánh xạ theo cùng cách đó.
:::

::: exercise exr:darb-trivial-normal {level=3}
Cho $Q$ là một đa tạp con symplectic compact của $(M, \omega)$ có đối chiều $2$. Giả sử $N^\omega Q$ có hai lát cắt trơn độc lập tại mỗi điểm.

1. Chứng tỏ rằng $Q$ có một lân cận vi phôi symplectic với $Q \times B^2(r)$ mang dạng $\omega|_Q \oplus \omega_0$, với một $r > 0$ nào đó, sao cho $Q$ biến thành $Q \times \{ 0 \}$.
2. Chứng tỏ rằng một đường thẳng phức $Q$ trong $\mathbb{C}P^2$ không có lân cận như thế. Vậy $N^\omega Q$ không có các lát cắt như thế.
:::

::: exercise exr:darb-mapping-torus {level=3}
Cho $f$ là một vi phôi symplectic của một đa tạp symplectic đóng liên thông $(M, \omega)$. Cho $X$ là thương của $M \times \mathbb{R}^2$ theo nhóm được sinh bởi $(m, s, t) \mapsto (f(m), s + 1, t)$ và $(m, s, t) \mapsto (m, s, t + 1)$. Nó là tích của xuyến ánh xạ của $f$ và một đường tròn.

1. Chứng tỏ rằng $X$ là một đa tạp đóng và $\omega + dt \wedge ds$ cho một dạng symplectic trên $X$.
2. Chứng tỏ rằng $b_1(X) = 2 + \dim \ker(f^* - 1)$, trong đó $f^*$ tác động lên $H^1(M)$.
3. $M$ và $f$ nào cho đa tạp Kodaira-Thurston?
:::

::: exercise exr:darb-square-flow {level=2 compute=true}
Trên hình vuông đơn vị cho $f(x, y) = 1 + \frac12\sin 2\pi x\,\sin 2\pi y$. Cho $a(x, y) = -\frac{1}{8\pi}(1 - \cos 2\pi x)\sin 2\pi y$ và $b(x, y) = a(y, x)$.

1. Chứng tỏ rằng $a\,dy - b\,dx$ là một nguyên hàm của $(1 - f)\,dx \wedge dy$ và $a = b = 0$ trên biên.
2. Tính ảnh của $(\frac14, \frac14)$ qua dòng của Moser tại thời điểm $1$ đến năm chữ số. Kiểm tra bằng các tỉ sai phân rằng định thức ở đó là $\frac32$.
:::

::: exercise exr:darb-lean-primitive {level=2 lean=true}
Cho $\omega$ là một $2$-dạng thay phiên trên $\mathbb{R}^{2n}$ với các hệ số hằng. Chứng minh rằng $1$-dạng $z \mapsto \frac12\omega(z, \cdot)$ có đạo hàm ngoài là $\omega$.

```lean
example (n : ℕ) (ω : (Fin (2 * n) → ℝ) [⋀^Fin 2]→L[ℝ] ℝ) (x : Fin (2 * n) → ℝ) :
    extDeriv (fun z => (1 / 2 : ℝ) • ω.curryLeft z) x = ω := by
  sorry
```
:::
