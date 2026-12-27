---
title: "Bài tập"
source: content/G16-symplectic-geometry/07-convexity-toric/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: exercise exr:delz-two-spheres {level=1}
Cho $T^2$ tác động lên $S^2 \times S^2$ bởi các phép quay của hai nhân tử, có diện tích $1$ và $2$. Vẽ ảnh của ánh xạ mômen, và tìm các trọng tại bốn điểm bất động.
:::

::: exercise exr:delz-four-triangles {level=1}
Những tam giác nào là đa giác Delzant?

1. $(0, 0)$, $(1, 0)$, $(1, 1)$
2. $(0, 0)$, $(3, 0)$, $(0, 2)$
3. $(0, 0)$, $(2, 1)$, $(1, 2)$
4. $(0, 0)$, $(1, 2)$, $(0, 1)$
:::

::: exercise exr:delz-real-two {level=1}
Tìm mọi ma trận đối xứng thực $2 \times 2$ có các trị riêng $1$ và $0$, và tập các đường chéo của chúng. Có bao nhiêu ma trận trong số đó có một đường chéo cho trước?
:::

::: exercise exr:delz-cut-volume {level=1}
Nổ $\mathbb{C}P^2$ có đường thẳng với diện tích $3$ tại hai điểm bất động của $T^2$, với các cỡ $1$ và $\frac32$. Tìm thể tích và diện tích của năm mặt cầu phía trên các cạnh.
:::

::: exercise exr:delz-cp3 {level=2}
Tìm đa diện của $\mathbb{C}P^3$ có đường thẳng với diện tích $1$ và các pháp tuyến trong của nó. Kiểm tra điều kiện về dàn. Đọc ra thể tích, $\chi$ và diện tích của các mặt cầu phía trên các cạnh.
:::

::: exercise exr:delz-schur {level=2}
Cho $P$ là một ma trận ngẫu nhiên kép và $x = P\lambda$. Chứng tỏ rằng $x$ nằm trong bao lồi của các vectơ $\lambda_\sigma$. Theo @eq:delz-doubly-stochastic, đây là nửa của Schur trong @thm:delz-schur-horn. (Tách một điểm nằm ngoài bao lồi bởi một vectơ $\xi$, và sắp thứ tự các phần tử của $\xi$ và $\lambda$.)
:::

::: exercise exr:delz-largest-eigenvalue {level=2}
Suy ra từ @thm:delz-schur-horn rằng mỗi phần tử trên đường chéo của một ma trận Hermite không lớn hơn trị riêng lớn nhất $\lambda_1$ của nó. Dùng các ánh xạ mômen để chứng tỏ rằng $a_{11} = \lambda_1$ kéo theo $a_{1j} = 0$ với $j \ne 1$.
:::

::: exercise exr:delz-subcircle {level=2}
Cho $T^2$ tác động lên $\mathbb{C}P^2$ với ảnh là tam giác $(0, 0)$, $(c, 0)$, $(0, c)$. Các số nguyên $m_1, m_2$ xác định một tác động của một đường tròn bởi $t \mapsto (m_1t, m_2t) \in T^2$. Tìm ảnh của ánh xạ mômen của nó. Khi nào đường tròn có đúng ba điểm bất động?
:::

::: exercise exr:delz-three-fixed-points {level=2}
Cho $T^2$ tác động trung thành với một ánh xạ mômen trên một đa tạp symplectic compact liên thông có số chiều $4$. Chứng tỏ rằng có ít nhất ba điểm bất động. Nếu có đúng ba điểm bất động thì đa tạp là gì? (Dùng @exr:delz-triangles.)
:::

::: exercise exr:delz-second-betti {level=2}
Cho $M$ là một đa tạp toric có số chiều $4$ mà đa giác của nó có $d$ cạnh. Chứng tỏ rằng $b_2(M) = d - 2$.
:::

::: exercise exr:delz-triangles {level=2}
Chứng tỏ rằng mỗi tam giác Delzant là ảnh của một tam giác $(0, 0)$, $(c, 0)$, $(0, c)$ qua một ma trận trong $GL_2(\mathbb{Z})$ và một phép tịnh tiến.
:::

::: exercise exr:delz-circle-valued {level=2}
Cho $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ với $\omega = dq \wedge dp$, và cho đường tròn tác động bởi $t \cdot (q, p) = (q + 2t, p)$. Tìm một ánh xạ $f \colon T^2 \to \mathbb{R}/\mathbb{Z}$ với $df = \omega(\xi_M, \cdot)$ với phần tử sinh $\xi$. Chứng tỏ rằng các thớ của nó không liên thông. Giả thiết nào của @thm:delz-convexity không đúng?
:::

::: exercise exr:delz-first-step {level=3}
Cho một đa giác Delzant có $d \ge 5$ cạnh.

1. Cho $\nu_p$ và $\nu_q$ là các pháp tuyến với $\det(\nu_p, \nu_q) = 1$ và có ít nhất một pháp tuyến ở giữa chúng, hoặc với $\nu_q = -\nu_p$ và có ít nhất hai pháp tuyến ở giữa chúng. Chứng tỏ rằng một $\nu_j$ nào đó ở giữa chúng có $e_j = -1$. (Lấy một hàm tuyến tính và dương ở giữa chúng.)
2. Chứng tỏ rằng một cạnh nào đó có $e_j = -1$. (Bắt đầu với pháp tuyến dài nhất.)
3. Chứng tỏ rằng đa giác nhận được từ một đa giác Delzant có $d - 1$ cạnh bằng cách cắt một góc.
:::

::: exercise exr:delz-twelve {level=3}
Chứng tỏ rằng $\sum_i e_i = 12 - 3d$ với mỗi đa giác Delzant có $d$ cạnh.
:::

::: exercise exr:delz-real-schur-horn {level=3}
Chứng tỏ rằng mỗi điểm của bao lồi của các vectơ $\lambda_\sigma$ là đường chéo của một ma trận đối xứng thực có các trị riêng $\lambda_1, \dots, \lambda_n$. (Một phép quay trong một mặt phẳng tọa độ thay đổi hai phần tử trên đường chéo.)
:::

::: exercise exr:delz-corner-balls {level=4 source=pelayo2006}
Một *hình cầu tại đỉnh* cỡ $c$ trong một đa tạp toric có số chiều $4$ là ảnh của hình cầu mở $\pi\lvert z\rvert^2 < c$ qua một bản đồ tại đỉnh.

1. Tìm hình cầu tại đỉnh lớn nhất ở mỗi đỉnh của $\Delta_{a, b, k}$.
2. Cho $a = b = k = 1$. Chứng tỏ rằng các hình cầu tại đỉnh rời nhau lấp đầy nhiều nhất $\frac23$ thể tích, và rằng giá trị này đạt được.
:::

::: exercise exr:delz-level-set {level=2 compute=true}
Với hình thang $\Delta_{1, 1, 2}$, viết các phương trình của mức $Z \subset \mathbb{C}^4$. Thử chúng trên các điểm ngẫu nhiên với $\pi\lvert z_i\rvert^2 = s_i(a)$. Sau đó ước lượng thể tích của $M_\Delta$ bằng các điểm ngẫu nhiên trong một bản đồ tại đỉnh.
:::

::: exercise exr:delz-lean {level=2 lean=true}
Chứng minh trong Lean rằng các số $\lvert u_{ij}\rvert^2$ của một ma trận unita lập thành một ma trận ngẫu nhiên kép, và rằng đường chéo của $U\operatorname{diag}(l)U^*$ là một trung bình của $l$.

```lean
open Matrix in
example {n : ℕ} (U : Matrix (Fin n) (Fin n) ℂ)
    (hU : U ∈ unitaryGroup (Fin n) ℂ) (l : Fin n → ℝ) :
    (of fun i j => Complex.normSq (U i j)) ∈ doublyStochastic ℝ (Fin n) ∧
    ∀ i, (U * diagonal (fun j => (l j : ℂ)) * Uᴴ) i i =
      ((∑ j, Complex.normSq (U i j) * l j : ℝ) : ℂ) := by
  sorry
```
:::
