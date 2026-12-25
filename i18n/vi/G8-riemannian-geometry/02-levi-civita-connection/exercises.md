---
title: "Bài tập"
source: content/G8-riemannian-geometry/02-levi-civita-connection/exercises.md
source_hash: "716b0852"
translator: agent
reviewed_by: ""
---

::: exercise exr:lcc-half-space {level=1}
Tính các ký hiệu Christoffel của $g = (dx^2 + dy^2 + dz^2)/z^2$ trên $z > 0$ từ @eq:lcc-christoffel.
:::

::: exercise exr:lcc-meridian {level=1}
Trên mặt cầu đơn vị, mang một vectơ từ cực bắc xuống xích đạo dọc theo một kinh tuyến. Sau đó mang nó dọc theo xích đạo qua góc $\alpha$, rồi lên lại cực theo một kinh tuyến khác. Nó đã quay một góc bao nhiêu?
:::

::: exercise exr:lcc-radial-divergence {level=1}
Tính $\operatorname{div}(r \, \partial_r)$ với các mêtric $dr^2 + f(r)^2 d\theta^2$ trong đó $f = r$, $f = \sin r$ và $f = \sinh r$. Tính giá trị của các kết quả tại $r = 0.8$.
:::

::: exercise exr:lcc-three-operators {level=1}
Cho $D$ là liên thông tầm thường trên $T\mathbb{R}^2$. Trong các toán tử $D_X Y + \langle X, Y \rangle \partial_x$, $D_X Y + X$ và $D_X Y + |X| Y$, toán tử nào là liên thông?
:::

::: exercise exr:lcc-prove-metric {level=2}
Chứng minh @prop:lcc-metric.
:::

::: exercise exr:lcc-stereographic-frame {level=2}
Trong các tọa độ chiếu nổi, mêtric tròn là $4(dx^2 + dy^2)/(1 + x^2 + y^2)^2$.

1. Tìm $\omega^2_1$ cho khung với $\theta^1 = 2 \, dx/(1 + x^2 + y^2)$ và $\theta^2 = 2 \, dy/(1 + x^2 + y^2)$, và tính $d\omega^2_1$.
2. Chứng minh rằng $d\omega^2_1 = -\theta^1 \wedge \theta^2$ với mỗi khung trực chuẩn của mặt cầu. Suy ra rằng $S^2$ không có khung trực chuẩn nào trên toàn mặt cầu.
:::

::: exercise exr:lcc-critical-hessian {level=2}
Cho $p$ là một điểm tới hạn của $f$.

1. Chứng minh rằng $\operatorname{Hess} f$ tại $p$ là cùng một dạng song tuyến tính với mọi mêtric Riemann trên $M$.
2. Cho ví dụ một hàm trên $\mathbb{R}$ và hai mêtric mà các dạng Hesse tương ứng tại một điểm không tới hạn có dấu khác nhau.
:::

::: exercise exr:lcc-product {level=2}
Cho $M \times N$ mang mêtric tích. Biểu diễn liên thông Levi-Civita của nó trên các trường được nâng từ $M$ hoặc từ $N$. Chứng minh rằng $R(X, Y) = 0$ nếu $X$ được nâng từ $M$ và $Y$ được nâng từ $N$.
:::

::: exercise exr:lcc-conformal {level=2}
1. Chứng minh @eq:lcc-conformal.
2. Với những hàm $u$ nào thì $g$ và $e^{2u} g$ có cùng liên thông, nếu $M$ là một đa tạp liên thông?
:::

::: exercise exr:lcc-same-curves {level=3}
Cho $\nabla$ và $\nabla'$ là các liên thông trên $TM$ có cùng độ xoắn. Giả sử một đường cong $c$ thỏa mãn $D_t c' = 0$ với $\nabla$ khi và chỉ khi nó thỏa mãn phương trình đó với $\nabla'$. Chứng minh rằng $\nabla = \nabla'$.
:::

::: exercise exr:lcc-parallel-sections {level=3}
Cho $\nabla$ là một liên thông trên một phân thớ $E$ hạng $r$ trên một đa tạp liên thông $M$, và gọi $\mathcal{P}$ là không gian các lát cắt song song trên $M$.

1. Chứng minh rằng $\dim \mathcal{P} \le r$.
2. Cho $M$ là đa tạp đơn liên. Chứng minh rằng $\dim \mathcal{P} = r$ khi và chỉ khi $\nabla$ phẳng.
3. Cho ví dụ một phân thớ phẳng với $r = 1$ và $\mathcal{P} = 0$.
:::

::: exercise exr:lcc-line-bundle {level=3}
Cho $L$ là một phân thớ đường phức có mêtric trên một đa tạp đơn liên $M$.

1. Chứng minh rằng $L$ tầm thường nếu nó có một liên thông mêtric phẳng.
2. Cho $\nabla$ là một liên thông mêtric trên $L$ có độ cong là $d\alpha$ với một $1$-dạng $\alpha$ trên $M$. Chứng minh rằng $L$ tầm thường.
:::

::: exercise exr:lcc-small-square {level=3}
Cho $X = \partial_1$ và $Y = \partial_2$ là các trường tọa độ. Từ $p$, đi theo $X$ trong thời gian $s$, theo $Y$ trong thời gian $t$, rồi trở về theo hai cạnh còn lại của hình vuông. Chứng minh rằng phép vận chuyển quanh hình vuông là $1 - st \, R(X, Y)$, sai khác các số hạng cấp ba. Với chiều ngược lại thì nó là gì?

Gợi ý: lấy một khung song song dọc theo cạnh thứ nhất và dọc theo mọi đường thẳng theo hướng $Y$.
:::

::: exercise exr:lcc-lie-group {level=3}
Cho $G$ là một nhóm Lie với một mêtric song bất biến. Với một hằng số $c$, gọi $\nabla^c$ là liên thông với $\nabla^c_X Y = c[X, Y]$ cho các trường bất biến trái.

1. Chứng minh rằng $\nabla^c$ là liên thông mêtric, và tính độ xoắn của nó.
2. Tính độ cong. Với những $c$ nào thì $\nabla^c$ phẳng với mọi $G$?
3. Tìm một khung song song trên $G$ cho mỗi $c$ đó.
:::

::: exercise exr:lcc-ambrose-singer {level=4 source=kobayashinomizu1963}
Định lý của Ambrose và Singer [@kobayashinomizu1963, Chapter 2, Section 8]. Cho $M$ là đa tạp đơn liên, và gọi $\mathfrak{h}_p$ là không gian sinh bởi mọi ánh xạ $P_c^{-1} R(u, v) P_c$ với các đường cong $c$ xuất phát từ $p$. Với một đường cong đóng trơn $c$ tại $p$, bạn có thể dùng một ánh xạ trơn $F \colon [0, 1]^2 \to M$ bằng $c$ trên cạnh trên và bằng $p$ trên ba cạnh còn lại.

1. Cho $E$ là một phân thớ đường phức. Chứng minh rằng $P_c$ hoặc nghịch đảo của nó là $\exp \int F^* \Omega$.
2. Chứng minh rằng $P_c \mathfrak{h}_p P_c^{-1} = \mathfrak{h}_q$ với mỗi đường cong $c$ từ $p$ đến $q$, và rằng $\mathfrak{h}_p$ đóng đối với $[A, B] = AB - BA$.
3. Gọi $H$ là nhóm Lie liên thông gồm các ánh xạ tuyến tính của $E_p$ với đại số Lie $\mathfrak{h}_p$. Chứng minh rằng $P_c \in H$ với mỗi đường cong đóng trơn $c$ tại $p$.
4. Tài liệu nguồn chứng minh rằng mỗi phần tử của $H$ là một $P_c$. Dùng bước này mà không chứng minh, và tìm $\operatorname{Hol}_p$ cho một liên thông mêtric trên một phân thớ thực có định hướng hạng $2$.
:::

::: exercise exr:lcc-weyl {level=4 source=weyl1918}
Các liên thông của Weyl [@weyl1918]. Cho $\varphi$ là một $1$-dạng trên $(M, g)$.

1. Chứng minh rằng có đúng một liên thông $\nabla^\varphi$ không có độ xoắn và thỏa mãn $\nabla^\varphi_X g = -2\varphi(X) \, g$. Tính $\nabla^\varphi_X Y - \nabla_X Y$.
2. Chứng minh rằng phép vận chuyển của $\nabla^\varphi$ bảo toàn góc. Dọc theo một đường cong $c$, độ dài thay đổi theo hệ số nào? Ngược lại, cho $\nabla'$ là một liên thông không có độ xoắn mà phép vận chuyển của nó dọc theo mỗi đường cong nhân $g$ với một hệ số. Chứng minh rằng $\nabla' = \nabla^\varphi$ với đúng một $\varphi$.
3. Với cùng liên thông đó và mêtric $e^{2u} g$, $1$-dạng tương ứng là gì? Chứng minh rằng $d\varphi$ không đổi.
4. Chứng minh rằng $d\varphi = 0$ khi và chỉ khi, gần mỗi điểm, $\nabla^\varphi$ là liên thông Levi-Civita của một mêtric $e^{2u} g$.
:::

::: exercise exr:lcc-ellipsoid {level=2 compute=true}
Trên ellipsoid của @fig:lcc-transport, lấy các đường cong đóng $(p + 0.4 \cos t, \, 0.5 + 0.4 \sin t)$ với $p = 0.6, 0.8, \dots, 2.4$. Gói chương trình có `Ellipsoid`, `Circle`, `Transport`, `Angle` và `EllipsoidCurvature`.

1. Tính góc mà một vectơ quay sau khi đi quanh mỗi đường cong, và so sánh với tích phân của $K$ trên đĩa.
2. Với đường cong nào trong mười đường cong thì góc lớn nhất? Giải thích vị trí đó.
:::

::: exercise exr:lcc-lean {level=2 lean=true}
Hiệu $A$ của hai liên thông mêtric không có độ xoắn cho dạng đa tuyến tính ba đối số $S(X, Y, Z) = \langle A(X, Y), Z \rangle$. Nó đối xứng theo $X, Y$ và phản đối xứng theo $Y, Z$. Chứng minh trong Lean rằng một dạng như vậy bằng $0$.

```lean
example {V : Type*} [AddCommGroup V] [Module ℝ V] (S : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (h₁ : ∀ x y z, S x y z = S y x z) (h₂ : ∀ x y z, S x y z = -S x z y) : S = 0 := by
  sorry
```
:::
