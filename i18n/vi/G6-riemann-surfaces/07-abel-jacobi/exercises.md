---
title: "Bài tập"
source: content/G6-riemann-surfaces/07-abel-jacobi/exercises.md
source_hash: "78b57683"
translator: agent
reviewed_by: ""
---

::: exercise exr:ajac-torus-matrix {level=1}
1. Cho $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$ với $\operatorname{Im}(\omega_2/\omega_1) > 0$. Tìm một cơ sở đồng điều chính tắc, vi phân chuẩn hóa và ma trận chu kỳ của $\mathbb{C}/\Lambda$.
2. Cho $a, b$ là cơ sở chính tắc của xuyến vuông $\mathbb{C}/(\mathbb{Z} + i\mathbb{Z})$. Tìm ma trận chu kỳ ứng với cơ sở $a' = a + b$, $b' = b$.
:::

::: exercise exr:ajac-torus-intersection {level=1}
Cho $a, b$ là cơ sở chính tắc của xuyến vuông.

1. Chứng minh rằng $(pa + qb) \cdot (ra + sb) = ps - qr$.
2. Tìm một lớp $d$ với $(3a + 5b) \cdot d = 1$.
3. Chứng minh rằng $pa + qb$ là một phần tử của một cơ sở của $H_1(X, \mathbb{Z})$ khi và chỉ khi $\gcd(p, q) = 1$.
:::

::: exercise exr:ajac-sphere {level=1}
1. Tìm $\operatorname{Jac} \mathbb{P}^1$ và ánh xạ Abel-Jacobi của $\mathbb{P}^1$.
2. Với $D = 2 \cdot [0] + [1] - 3 \cdot [i]$, viết ra hàm của @thm:ajac-abel.
3. Bước nào của chứng minh @thm:ajac-embedding không còn đúng với $\mathbb{P}^1$?
:::

::: exercise exr:ajac-bilinear-check {level=1}
Trên $\mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$, cho $\theta = p \, dz + q \, d\bar z$ và $\eta = r \, dz + s \, d\bar z$ với các hằng số $p, q, r, s$. Tính cả hai vế của @eq:ajac-bilinear.
:::

::: exercise exr:ajac-symmetric {level=2}
Cho $\mathcal{A}$ và $\mathcal{B}$ là các ma trận chu kỳ của một cơ sở bất kỳ của $\Omega(X)$.

1. Chứng minh rằng $\mathcal{A}^{\mathsf T} \mathcal{B}$ đối xứng. Suy ra rằng $\mathcal{B} \mathcal{A}^{-1}$ đối xứng.
2. Chứng minh rằng $a'_k = b_k$, $b'_k = -a_k$ là một cơ sở đồng điều chính tắc, và ma trận chu kỳ của nó là $-Z^{-1}$.
:::

::: exercise exr:ajac-torus-inverse {level=2}
Cho $X$ có giống $1$, cho $\psi \colon \mathbb{C}/\Lambda \to X$ là song chỉnh hình với $\psi(0) = p_0$, và cho $\omega$ là vi phân với $\psi^* \omega = dz$.

1. Chứng minh rằng $\Lambda$ là lưới chu kỳ của $\omega$ và ánh xạ Abel-Jacobi là $\psi^{-1}$.
2. Trên $y^2 = 4x^3 - ax - b$ với các nghiệm phân biệt và $p_0 = \infty$, cho $p, q, r$ là các điểm của một đường thẳng $y = mx + c$, lặp lại theo bội của chúng. Chứng minh rằng $A(p) + A(q) + A(r) = 0$.
:::

::: exercise exr:ajac-sym-sphere {level=2}
1. Chứng minh rằng $\{ (a : b), (c : d) \} \mapsto (ac : ad + bc : bd)$ là một ánh xạ song chỉnh hình $\operatorname{Sym}^2 \mathbb{P}^1 \to \mathbb{P}^2$.
2. Đường cong nào trong $\mathbb{P}^2$ là ảnh của đường chéo? Tập nào là ảnh của các cặp chứa một điểm cho trước?
:::

::: exercise exr:ajac-theta-heat {level=2}
1. Chứng minh rằng $\theta(z, \tau)$ chỉnh hình theo $\tau$ trên nửa mặt phẳng trên với mỗi $z \in \mathbb{C}$.
2. Chứng minh rằng $4 \pi i \, \partial \theta/\partial \tau = \partial^2 \theta/\partial z^2$.
:::

::: exercise exr:ajac-involution {level=2}
Cho $h$ có bậc $2g + 2$ và các nghiệm phân biệt, $g \geq 1$. Cho $X$ là mặt compact $y^2 = h(x)$ với hai điểm $\infty_1, \infty_2$ nằm trên $\infty$ và phép đối hợp $\sigma(x, y) = (x, -y)$.

1. Chứng minh rằng $A(p) + A(\sigma(p))$ như nhau với mọi $p \in X$.
2. Lấy một điểm phân nhánh làm điểm gốc. Chứng minh rằng $A$ ánh xạ $2g + 2$ điểm phân nhánh tới các điểm $x$ khác nhau với $2x = 0$, và tổng của các điểm này bằng $0$.
:::

::: exercise exr:ajac-fibres {level=2}
Cho $X$ là mặt compact $y^2 = h(x)$, trong đó $h$ có bậc $5$ và các nghiệm phân biệt, với $p_0 = \infty$.

1. Chứng minh rằng $A_2(p + q) = 0$ khi và chỉ khi $q = \sigma(p)$.
2. Chứng minh rằng mỗi $x \neq 0$ trong $\operatorname{Jac} X$ bằng $A_2(D)$ với đúng một $D \in \operatorname{Sym}^2 X$. Nếu $x$ có ước $p + q$, tìm ước của $-x$.
:::

::: exercise exr:ajac-cut-open {level=3}
Giả sử một cơ sở đồng điều chính tắc của $X$ gồm các đường cong kín $a_1, \dots, b_g$. Giả sử thêm rằng có một đa giác lồi $P$ có $4g$ cạnh và một ánh xạ trơn $\kappa$ từ một lân cận của $P$ vào $X$ với các tính chất sau. Phần trong của $P$ được ánh xạ vi phôi và bảo toàn định hướng lên phần bù của các đường cong. Các cạnh, đọc ngược chiều kim đồng hồ, được ánh xạ tới các đường cong $a_1, b_1, a_1^{-1}, b_1^{-1}, \dots, b_g^{-1}$. Cho $\theta$ và $\eta$ là các dạng đóng trên $X$.

1. Chứng minh rằng $\kappa^* \theta = dF$ trên $P$ và $\int_X \theta \wedge \eta = \int_{\partial P} F \, \kappa^* \eta$.
2. Tính tích phân trên bốn cạnh $a_i, b_i, a_i^{-1}, b_i^{-1}$, và suy ra @eq:ajac-bilinear.
:::

::: exercise exr:ajac-reciprocity {level=3}
Xét tình huống của @exr:ajac-cut-open và cơ sở chuẩn hóa $\omega_1, \dots, \omega_g$ của $\Omega(X)$. Mọi điểm và đường đi dưới đây nằm trong ảnh của phần trong của $P$.

1. Cho $p \neq q$. Chứng minh rằng có đúng một vi phân loại ba $\theta_{pq}$ với ba tính chất sau. Nó có các cực điểm đơn tại $p$ và $q$ với các thặng dư $1$ và $-1$. Nó không có cực điểm nào khác. Tích phân của nó dọc theo mỗi đường cong $a_i$ bằng $0$.
2. Chứng minh công thức thuận nghịch $\int_{b_i} \theta_{pq} = 2 \pi i \int_q^p \omega_i$.
3. Cho $D = \sum_k (p_k - q_k)$ với $p_k \neq q_k$ và $A(D) = 0$. Hiệu chỉnh $\sum_k \theta_{p_k q_k}$ bằng một vi phân chỉnh hình sao cho mọi chu kỳ của nó thuộc $2 \pi i \mathbb{Z}$. Suy ra điều kiện đủ trong @thm:ajac-abel.
:::

::: exercise exr:ajac-necessity {level=3}
Đây là một chứng minh thứ hai cho điều kiện cần trong @thm:ajac-abel. Cho $f$ là một hàm phân hình khác hằng với $\operatorname{div} f = \sum_k (p_k - q_k)$, và cho $\gamma_k$ là các đường đi từ $q_k$ tới $p_k$. Cho $\psi$ là tích của các hàm của @lem:ajac-weak-solution ứng với các đường đi này.

1. Chứng minh rằng $u = f/\psi$ mở rộng được thành một hàm trơn không có không điểm, và $du/u$ là một dạng đóng có mọi chu kỳ thuộc $2 \pi i \mathbb{Z}$.
2. Chứng minh rằng $\int_X \frac{du}{u} \wedge \omega = - 2 \pi i \sum_k \int_{\gamma_k} \omega$ với $\omega \in \Omega(X)$.
3. Chứng minh rằng có một lớp $c \in H_1(X, \mathbb{Z})$ với $\int_X \frac{du}{u} \wedge \omega = 2 \pi i \int_c \omega$ với mọi $\omega \in \Omega(X)$. Kết luận.
:::

::: exercise exr:ajac-inversion-two {level=3}
Cho $X$ là mặt của @exr:ajac-fibres và $H = A_2(\operatorname{Sym}^2 X)$. Chứng minh $H = \operatorname{Jac} X$ mà không dùng định lý Riemann-Roch.

1. Chứng minh rằng $H$ chứa một tập mở khác rỗng và $-H = H$.
2. Cho $p_1, \dots, p_4$ là các điểm có các giá trị hữu hạn khác nhau của $x$. Dùng một hàm $y - u(x)$ với một đa thức $u$ để chứng minh rằng $A(p_1) + \dots + A(p_4) \in H$.
3. Chứng minh rằng $H$ là một nhóm con, và kết luận.
:::

::: exercise exr:ajac-jacobi {level=4 source=jacobi1835}
Cho $X$ là mặt compact $y^2 = h(x)$, trong đó $h$ có bậc $5$ và các nghiệm phân biệt, với $\omega_1 = dx/y$ và $\omega_2 = x \, dx/y$.

1. Cho $v_1, v_2, v_3 \in \mathbb{C}$ độc lập tuyến tính trên $\mathbb{Q}$. Chứng minh rằng một hàm phân hình trên $\mathbb{C}$ có các chu kỳ $v_1, v_2, v_3$ là hằng.
2. Chứng minh rằng các chu kỳ của $dx/y$ trên $y^2 = x^5 - 1$ trù mật trong $\mathbb{C}$.
3. Cho $U \subset \mathbb{C}^2$ là tập các điểm có lớp trong $\operatorname{Jac} X$ không thuộc $A(X)$, với $p_0 = \infty$. Với $(u, v) \in U$, cho $p_1 + p_2$ là ước với $A(p_1) + A(p_2) = (u, v) \bmod \Lambda$. Chứng minh rằng $x(p_1) + x(p_2)$ và $x(p_1) \, x(p_2)$ là các hàm chỉnh hình trên $U$, bất biến dưới $\Lambda$.
:::

::: exercise exr:ajac-riemann-zeros {level=4 source=mumford1983}
Xét tình huống của @exr:ajac-cut-open với $g \geq 1$ và cơ sở chuẩn hóa. Đặt $\kappa^* \omega_j = dF_j$ trên $P$ và $F = (F_1, \dots, F_g)$. Với $e \in \mathbb{C}^g$, đặt $\Theta(w) = \theta(F(w) - e, Z)$ trên $P$, và giả sử $\Theta$ không có không điểm nào trên $\partial P$.

1. So sánh các giá trị của $\Theta$ và của $d\Theta/\Theta$ tại hai điểm của $\partial P$ mà $\kappa$ ánh xạ tới cùng một điểm.
2. Chứng minh rằng $\Theta$ có đúng $g$ không điểm trong $P$, tính cả bội.
3. Cho $w_1, \dots, w_g$ là các không điểm. Chứng minh rằng $\sum_k F(w_k) = e + \kappa_0 \bmod \Lambda$, trong đó $\kappa_0 \in \mathbb{C}^g$ không phụ thuộc vào $e$.
:::

::: exercise exr:ajac-compute {level=2 compute=true}
Cho $X$ là mặt $y^2 = x^5 - x$, với các nghiệm theo thứ tự $-1, -i, 0, i, 1$.

1. Tính $Z$ bằng gói `periodmatrix`, kiểm tra rằng nó đối xứng và $\operatorname{Im} Z$ xác định dương, và đoán các phần tử chính xác.
2. Sai số phụ thuộc thế nào vào số nút $n$ khi $n = 8, 16, 24, 32$?
3. Tính $\theta(z, Z)$ tại $16$ điểm $z = \frac{1}{2}(p + Zq)$ với $p, q \in \{0, 1\}^2$. Bao nhiêu giá trị trong số đó bằng $0$?
:::

::: exercise exr:ajac-lean {level=2 lean=true}
Trong @ex:ajac-cubic, các tọa độ $x = \wp(z)$ và $y = \wp'(z)$ thỏa phương trình của đường bậc ba. Hãy chứng minh điều này trong Lean với `PeriodPair.deriv_weierstrassP` và `PeriodPair.derivWeierstrassP_sq`.

```lean
import Mathlib.Analysis.SpecialFunctions.Elliptic.Weierstrass

example (L : PeriodPair) (z : ℂ) (hz : z ∉ L.lattice) :
    deriv L.weierstrassP z ^ 2 =
      4 * L.weierstrassP z ^ 3 - L.g₂ * L.weierstrassP z - L.g₃ := by
  sorry
```
:::
