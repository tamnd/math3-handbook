---
title: Bài tập
source: content/G6-riemann-surfaces/01-riemann-surfaces/exercises.md
source_hash: "05f4bc08"
translator: agent
reviewed_by: ""
---

::: exercise exr:rsurf-sphere-transition {level=1}
Trên $\mathbb{P}^1$, lấy các bản đồ $\varphi_0(z) = z$ trên $\mathbb{C}$ và $\varphi_1(z) = 1/z$ trên $\mathbb{P}^1 \setminus \{ 0 \}$, với $\varphi_1(\infty) = 0$.

1. Tìm ảnh của $\mathbb{C} \setminus \{ 0 \}$ qua cả hai bản đồ, và tìm ánh xạ chuyển $\varphi_1 \circ \varphi_0^{-1}$.
2. Chứng tỏ rằng nó chỉnh hình và có ánh xạ ngược chỉnh hình.
3. Chứng tỏ rằng bản đồ $\bar{z}$ trên $\mathbb{C}$ và bản đồ $1/z$ không tương thích.
:::

::: exercise exr:rsurf-liouville {level=1}
Cho $f$ là một hàm chỉnh hình trên $\mathbb{P}^1$.

1. Dùng tính compact của $\mathbb{P}^1$, chứng tỏ rằng $f$ bị chặn trên $\mathbb{C}$.
2. Từ định lý Liouville (@thm:cif-liouville), suy ra rằng $f$ là hằng, mà không dùng @thm:rsurf-compact-constant.
:::

::: exercise exr:rsurf-order-rational {level=1}
Cho $f(z) = (z^2 - 1)/z^3$ trên $\mathbb{P}^1$.

1. Tìm $\operatorname{ord}_p f$ tại mỗi điểm $p \in \mathbb{C}$ mà tại đó nó khác $0$.
2. Tìm $\operatorname{ord}_\infty f$ trong bản đồ $w = 1/z$.
3. Kiểm tra rằng tổng các cấp bằng $0$, như @eq:rsurf-sphere-orders khẳng định.
:::

::: exercise exr:rsurf-torus-orders {level=1}
Cho $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$, và cho $\wp$ là hàm Weierstrass (@def:ell-wp), một hàm phân hình trên $\mathbb{C}/\Lambda$.

1. Tìm $\operatorname{ord}_{[0]} \wp$ và $\operatorname{ord}_{[0]} \wp'$.
2. Chứng tỏ rằng $\wp'$ là hàm lẻ, và suy ra rằng nó triệt tiêu tại ba nửa chu kỳ. Tìm cấp của nó tại các điểm đó (@prop:ell-distinct-roots).
3. Kiểm tra rằng tổng các cấp của $\wp'$ trên $\mathbb{C}/\Lambda$ bằng $0$.
:::

::: exercise exr:rsurf-circle {level=2}
Cho $C = \{ x^2 + y^2 = 1 \} \subset \mathbb{C}^2$.

1. Chứng tỏ rằng $C$ là một đường cong phẳng afin trơn.
2. Chứng tỏ rằng $(x, y) \mapsto x + i y$ biến $C$ song ánh lên $\mathbb{C} \setminus \{ 0 \}$, với ánh xạ ngược $t \mapsto ((t + t^{-1})/2, (t - t^{-1})/(2 i))$.
3. Suy ra rằng $C$ song chỉnh hình với $\mathbb{C} \setminus \{ 0 \}$.
:::

::: exercise exr:rsurf-fermat {level=2}
Cho $C$ là đường cong Fermat $x^d + y^d = z^d$ với $d \ge 2$, và $\zeta = e^{2 \pi i/d}$.

1. Tìm trực tiếp các điểm kỳ dị của nó, và $d$ điểm tại vô cùng của nó.
2. Chứng tỏ rằng phía trên mỗi $x$ với $x^d \neq 1$, đường cong afin có $d$ điểm $(x, \zeta^k y)$.
3. Thác triển $y$ dọc một đường đóng nhỏ quanh $x = 1$, và chứng tỏ rằng nó trở về thành $\zeta y$. Suy ra rằng $C$ liên thông.
:::

::: exercise exr:rsurf-infinity {level=2}
Cho $h$ là một đa thức bậc $n \ge 1$ có các nghiệm phân biệt, và cho $C$ là đường cong afin $y^2 = h(x)$.

1. Với $n = 2m - 1$ và $n = 2m$, đặt $u = 1/x$ và $v = y/x^m$. Tìm đường cong theo $(u, v)$ mở rộng $C$ lên phía trên $x = \infty$.
2. Chứng tỏ rằng nó thêm một điểm khi $n$ lẻ và hai điểm khi $n$ chẵn.
3. Chứng tỏ rằng không gian dán được là Hausdorff. Tách các điểm thêm vào với nhau và với các điểm của $C$.
:::

::: exercise exr:rsurf-compact-onto {level=2}
Cho $F \colon X \to Y$ là một ánh xạ chỉnh hình, với $X$ compact.

1. Dùng @thm:rsurf-local-normal-form, không dùng @thm:rsurf-open-mapping, chứng tỏ rằng $F(X)$ mở trong $Y$ khi $F$ không là hằng.
2. Suy ra rằng $F$ hoặc là toàn ánh hoặc là hằng, và khi đó $Y$ compact.
3. Chứng tỏ rằng một hàm phân hình khác hằng trên một mặt Riemann compact có một không điểm và một cực điểm.
:::

::: exercise exr:rsurf-klein-points {level=2}
Cho $C$ là đường bậc bốn Klein $x^3 y + y^3 z + z^3 x = 0$.

1. Tìm các điểm của nó trên đường thẳng tại vô cùng $z = 0$ và trên các đường thẳng $x = 0$ và $y = 0$.
2. Đếm bằng tay các điểm của nó trên $\mathbb{F}_2$ và $\mathbb{F}_3$, và so sánh với @alg:rsurf-singular.
3. Chứng tỏ rằng $(x : y : z) \mapsto (y : z : x)$ biến $C$ lên chính nó.
:::

::: exercise exr:rsurf-pole-orders {level=2}
Cho $X$ là mặt compact $y^2 = x^5 - 1$ của Mục 1.7, với điểm $\infty$ phía trên $x = \infty$.

1. Tại điểm $(1, 0)$, dùng @eq:rsurf-branch-chart để tìm $\operatorname{ord}_{(1, 0)} (x - 1)$ và $\operatorname{ord}_{(1, 0)} y$.
2. Tại $\infty$, dùng bản đồ $v$ của @eq:rsurf-second-chart để chứng tỏ rằng $\operatorname{ord}_\infty x = -2$ và $\operatorname{ord}_\infty y = -5$.
3. Những cấp cực điểm nào tại $\infty$ xuất hiện ở các hàm $x^i y^j$ với $j \le 1$?
:::

::: exercise exr:rsurf-irreducible {level=3}
Bài tập này hoàn tất @thm:rsurf-projective-curve. Cho $C$ là một đường cong phẳng xạ ảnh trơn cho bởi $F$.

1. Chứng tỏ rằng ánh xạ chuyển từ bản đồ $x/z$ của $C \cap U_z$ sang bản đồ $z/x$ của $C \cap U_x$ là $t \mapsto 1/t$, tại những nơi cả hai đều là bản đồ.
2. Cho $F = G H$ với $G$ và $H$ thuần nhất có bậc dương. Chứng tỏ rằng $F$ và các đạo hàm riêng của nó triệt tiêu tại mỗi không điểm chung của $G$ và $H$.
3. Chứng tỏ rằng hai đa thức thuần nhất bậc dương theo $x, y, z$ có một không điểm chung trong $\mathbb{P}^2$, bằng kết thức theo $z$ sau một phép đổi tọa độ tuyến tính. Suy ra rằng $F$ bất khả quy.
:::

::: exercise exr:rsurf-klein-mod-p {level=3}
Cho $F = x^3 y + y^3 z + z^3 x$, và cho $p$ là một số nguyên tố.

1. Lặp lại chứng minh của @prop:rsurf-fermat-klein-smooth trên một trường đóng đại số đặc số $p$, và chứng tỏ rằng $F_x$, $F_y$ và $F_z$ không có không điểm chung nào khác $0$ khi $p \neq 2, 7$.
2. Kiểm tra rằng $(1 : 2 : 4)$ là một không điểm chung của $F$ và các đạo hàm riêng của nó modulo $7$.
3. Chứng tỏ rằng $(x : y : z) \mapsto (y : z : x)$ giữ cố định $(1 : 2 : 4)$ modulo $7$.
:::

::: exercise exr:rsurf-aut-c {level=3}
Bài tập này tìm $\operatorname{Aut}(\mathbb{C})$ theo một cách thứ hai. Cho $F$ là một tự đẳng cấu của $\mathbb{C}$.

1. Chứng tỏ rằng $|F(z)| \to \infty$ khi $|z| \to \infty$. Dùng tính compact của nghịch ảnh $F^{-1}$ của một đĩa đóng.
2. Dùng @thm:laur-riemann-removable, áp dụng cho $1/F(1/w)$, suy ra rằng $F$ mở rộng thành một ánh xạ chỉnh hình $\mathbb{P}^1 \to \mathbb{P}^1$ với $F(\infty) = \infty$.
3. Chứng tỏ rằng $F$ là một đa thức, theo @prop:rsurf-meromorphic-maps và @prop:rsurf-sphere-functions. Kết luận bằng @thm:rsurf-local-normal-form rằng $F(z) = a z + b$ với $a \neq 0$.
:::

::: exercise exr:rsurf-triangulable {level=3}
Cho $X$ là một mặt Riemann compact.

1. Chứng tỏ rằng tập bản đồ của $X$ là một tập bản đồ trơn, và ánh xạ ngược của một bản đồ chỉnh hình là một tham số hóa trơn.
2. Dùng @thm:pou-triangulation để cho $X$ một phép tam giác phân với hữu hạn tam giác.
3. Chứng tỏ rằng mỗi tam giác có thể được định hướng bởi định hướng của @prop:rsurf-orientable, nhất quán với các tam giác kề nó. Suy ra rằng từ của $X$ trong @lem:cw-one-polygon là định hướng được.
:::

::: exercise exr:rsurf-rado {level=4 source=rado1925}
Bài tập này phác thảo định lý Radó: mỗi mặt Riemann $X$ có một cơ sở đếm được.

1. Cho $Y$ là một không gian Hausdorff liên thông, đồng phôi địa phương với $\mathbb{R}^2$, và $f \colon Y \to \mathbb{C}$ là một ánh xạ liên tục có các thớ rời rạc. Chứng tỏ rằng $Y$ có một cơ sở đếm được. Hãy lấy họ các thành phần có cơ sở đếm được của nghịch ảnh của các đĩa hữu tỉ, và chứng tỏ rằng họ này đếm được.
2. Cho $D \subset X$ là một đĩa tọa độ đóng. Thừa nhận một hàm điều hòa khác hằng $u$ trên $X \setminus D$, có từ phương pháp Perron của Chương 9.
3. Dạng $\partial u$ là một vi phân chỉnh hình. Tích phân nó trên phủ phổ dụng của $X \setminus D$ để được một hàm chỉnh hình, và áp dụng phần 1. Suy ra rằng $X$ có một cơ sở đếm được.
:::

::: exercise exr:rsurf-polynomial-inverse {level=4 source=forster1981}
Cho $P$ là một đa thức bậc $n \ge 2$, và cho $X$ là đường cong $P(w) = z$ trong $\mathbb{C}^2$.

1. Chứng tỏ rằng $X$ trơn và $(z, w) \mapsto w$ là một ánh xạ song chỉnh hình $X \to \mathbb{C}$. Trên $X$, ánh xạ ngược của $P$ là hàm $w$.
2. Chứng tỏ rằng ánh xạ $(z, w) \mapsto z$ có $n$ nghịch ảnh phía trên mỗi $z$ không phải là một giá trị tới hạn $P(w_0)$ với $P'(w_0) = 0$.
3. Cho $P'$ có một không điểm cấp $k - 1$ tại $w_0$. Chứng tỏ rằng gần $(P(w_0), w_0)$, hiệu $w - w_0$ là một chuỗi lũy thừa theo $(z - P(w_0))^{1/k}$.
4. Với $P(w) = w^3 - 3 w$, tìm các giá trị tới hạn, và chứng tỏ rằng một đường đóng quanh một trong các giá trị đó đổi chỗ hai trong ba giá trị của $w$.
:::

::: exercise exr:rsurf-compute {level=2 compute=true}
Dùng gói Go `continuation`, hoặc một chương trình của riêng bạn theo @alg:rsurf-continue, cho $F = y^2 - x^5 + 1$.

1. Bắt đầu tại $x = 1/2$ với $y_0 = i \sqrt{31/32}$. Đi theo $y$ một vòng quanh đường tròn $|x - 1| = 1/2$, và cho biết nó trở về $y_0$ hay về $- y_0$.
2. Bắt đầu tại $x = 2$ với $y_0 = \sqrt{31}$, và đi theo $y$ một vòng quanh đường tròn $|x| = 2$, đường tròn này bao quanh cả năm nghiệm.
3. Giải thích cả hai câu trả lời bằng các điểm rẽ nhánh của Mục 1.6 và điểm tại vô cùng của Mục 1.7.
:::

::: exercise exr:rsurf-lean {level=2 lean=true}
Một hàm chỉnh hình trên một đa tạp phức liên thông compact chiều $1$ là hằng, như @thm:rsurf-compact-constant khẳng định. Hãy chứng minh điều đó trong Lean bằng `MDifferentiable.exists_eq_const_of_compactSpace`.

```lean
import Mathlib.Geometry.Manifold.Complex

open scoped Manifold

example {M : Type*} [TopologicalSpace M] [ChartedSpace ℂ M] [IsManifold 𝓘(ℂ) 1 M]
    [CompactSpace M] [ConnectedSpace M] (f : M → ℂ) (hf : MDifferentiable 𝓘(ℂ) 𝓘(ℂ) f) :
    ∃ c : ℂ, ∀ x, f x = c := by
  sorry
```
:::
