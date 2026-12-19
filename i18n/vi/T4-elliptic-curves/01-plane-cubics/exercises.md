---
title: Bài tập
source: content/T4-elliptic-curves/01-plane-cubics/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: exercise exr:cubc-third-point {level=1}
Các điểm $(-1, 0)$ và $(0, 1)$ nằm trên $y^2 = x^3 + 1$. Tìm điểm thứ ba mà đường thẳng qua chúng cắt đường cong, và tìm tổng $(-1, 0) + (0, 1)$ theo quy tắc dây cung và tiếp tuyến.
:::

::: exercise exr:cubc-p2-f3 {level=1}
Liệt kê các điểm của $\mathbb{P}^2(\mathbb{F}_3)$, mỗi điểm với tọa độ khác không cuối cùng bằng 1, và đếm chúng. Mỗi đường thẳng có bao nhiêu điểm, và có bao nhiêu đường thẳng?
:::

::: exercise exr:cubc-node-check {level=1}
Đường bậc ba $y^2 = x^3 + 3x^2$ có không kỳ dị không? Tìm các điểm kỳ dị của nó, cho biết mỗi điểm là điểm nút hay điểm lùi, và tìm các tiếp tuyến tại đó. Sau đó tham số hóa đường cong bằng các đường thẳng $y = tx$.
:::

::: exercise exr:cubc-homogenize {level=1}
Viết dạng thuần nhất $F$ của đường cong thứ tư $y^2 + y = x^3 - x$. Tìm các điểm ở vô cực của nó, tính $\nabla F$ tại mỗi điểm đó, và chứng minh rằng $O$ là một điểm uốn với tiếp tuyến $Z = 0$.
:::

::: exercise exr:cubc-lean-point {level=1 lean=true}
Chứng minh trong Lean rằng $(3, 5)$ nằm trên $y^2 = x^3 - 2$. Trong Mathlib, `WeierstrassCurve` có các hệ số $a_1, a_2, a_3, a_4, a_6$, và `WeierstrassCurve.Affine.equation_iff` mở `WeierstrassCurve.Affine.Equation`.

```lean
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Basic

/-- The curve y^2 = x^3 - 2 over ℚ, with a₆ = -2. -/
def E : WeierstrassCurve ℚ := ⟨0, 0, 0, 0, -2⟩

example : E.toAffine.Equation 3 5 := by
  sorry
```
:::

::: exercise exr:cubc-tangent-17 {level=2}
Điểm $(-1, 4)$ nằm trên $y^2 = x^3 + 17$. Tìm tiếp tuyến tại đó, điểm thứ ba mà nó cắt đường cong, và $2 \cdot (-1, 4)$.
:::

::: exercise exr:cubc-flexes-e2 {level=2}
Tìm các điểm uốn của $y^2 = x^3 + 1$ trên $\mathbb{C}$. Những điểm nào trong số đó là hữu tỉ? (Tại $(x_0, y_0)$ với $y_0 \neq 0$, hãy lấy đạo hàm cấp hai của $f(x) - (y_0 + m(x - x_0))^2$ tại $x_0$, trong đó $f = x^3 + 1$ và $m$ là hệ số góc của tiếp tuyến.)
:::

::: exercise exr:cubc-node-param {level=2}
Chứng minh phần 1 của @prop:cubc-node-cusp. Đường cong $y^2 = x^3 + x^2$ trên một trường với $2 \neq 0$ có một điểm nút tại $(0, 0)$ với các tiếp tuyến $y = \pm x$ và không có điểm kỳ dị nào khác. Ánh xạ $t \mapsto (t^2 - 1, t^3 - t)$ là toàn ánh lên các điểm afin của đường cong, và là đơn ánh, ngoại trừ việc $\pm 1$ cùng đi tới $(0, 0)$.
:::

::: exercise exr:cubc-pq-count {level=2}
Cho $q$ là một lũy thừa của một số nguyên tố. Chứng minh rằng $\mathbb{P}^2(\mathbb{F}_q)$ có $q^2 + q + 1$ điểm và $q^2 + q + 1$ đường thẳng, rằng mỗi đường thẳng có $q + 1$ điểm, và rằng mỗi điểm nằm trên $q + 1$ đường thẳng.
:::

::: exercise exr:cubc-e4-multiples {level=2}
Cho $P = (0, 0)$ trên $y^2 + y = x^3 - x$. Tiếp tục @ex:cubc-e4-multiples: tính $4P = P + 3P$ và $5P = P + 4P$. Sau đó tính $2P + 2P$ và so sánh với $4P$.
:::

::: exercise exr:cubc-chord-sequence {level=2 compute=true}
Dùng `Multiples` trong `examples/T4/cubic` để tính $P, 2P, \ldots, 10P$ với $P = (-2, 3)$ trên $y^2 = x^3 + 17$. Số chữ số của mẫu số của $x(nP)$ tăng nhanh đến mức nào? Mỗi mẫu số có phải là một số chính phương không?
:::

::: exercise exr:cubc-singular-test-proof {level=3}
Chứng minh @thm:cubc-singular-test. (Trước hết chứng minh rằng $F_X(x, y, 1) = f_x(x, y)$ và $F_Y(x, y, 1) = f_y(x, y)$, rồi dùng đồng nhất thức Euler của @lem:cubc-taylor để tìm $F_Z(a, b, 1)$.)
:::

::: exercise exr:cubc-rational-third-proof {level=3}
Chứng minh @thm:cubc-rational-third. (Chọn $p$, $q \in K^3$ sinh ra đường thẳng, hoặc tiếp tuyến khi $P = Q$, sao cho $P = [p]$, và xét các nhân tử của $G(s, t) = F(sp + tq)$ trong $K[s, t]$.)
:::

::: exercise exr:cubc-weierstrass-smooth-proof {level=3}
Chứng minh @prop:cubc-weierstrass-smooth. Sau đó chứng minh rằng một nghiệm bội của một đa thức bậc ba $f$ trên $\mathbb{F}_p$, với $p$ lẻ, nằm trong $\mathbb{F}_p$, nên một điểm kỳ dị của $y^2 = f(x)$ trên $\overline{\mathbb{F}_p}$ có tọa độ trong $\mathbb{F}_p$.
:::

::: exercise exr:cubc-bezout-conic-param {level=3}
Chứng minh các khẳng định về ánh xạ $\varphi$ của @sec:cubc-intersection, trên một trường bất kỳ với $2 \neq 0$.

1. Không có đường thẳng nào nằm trong $Q$.
2. $\varphi(s, t)$ nằm trên $Q$, và nó khác 0 với $(s, t) \neq (0, 0)$.
3. $[s : t] \mapsto [\varphi(s, t)]$ là một song ánh từ $\mathbb{P}^1(K)$ lên các điểm của $Q$ trên $K$.
:::

::: exercise exr:cubc-nine-flexes {level=3}
Cho $C : F = 0$ là một đường bậc ba phẳng không kỳ dị trên $\mathbb{C}$, và cho $H = \det(\partial^2F/\partial X_i\partial X_j)$ là định thức Hesse của nó, một đa thức thuần nhất bậc 3 hoặc bằng 0.

1. Cho $R = [0 : 0 : 1]$ là một điểm của $C$ với tiếp tuyến $Y = 0$, sao cho $F(x, y, 1) = y + ax^2 + bxy + cy^2 + (\text{terms of degree } 3)$. Chứng minh rằng $R$ là một điểm uốn khi và chỉ khi $a = 0$, khi và chỉ khi $H(R) = 0$.
2. Một phép đổi tọa độ xạ ảnh $F \mapsto F \circ A$ biến $H$ thành $(\det A)^2 \, H \circ A$. Suy ra rằng một điểm của $C$ là một điểm uốn khi và chỉ khi $H$ bằng không tại đó.
3. Dùng định lý Bézout (@rem:cubc-bezout) để chứng minh rằng $C$ có nhiều nhất chín điểm uốn.
:::

::: exercise exr:cubc-newton {level=4 source=newton1704}
Cuốn *Enumeratio linearum tertii ordinis* năm 1704 của Newton phân loại các đường cong bậc ba thực thành 72 loài [@newton1704]. Một trong các lớp của ông là các parabol phân kỳ $y^2 = ax^3 + bx^2 + cx + d$ với $a \neq 0$, và ông nói rằng chúng có năm hình dạng.

1. Lấy $a = 1$. Phân loại các đa thức bậc ba $f = x^3 + bx^2 + cx + d$ theo các nghiệm thực của chúng: ba nghiệm phân biệt, một nghiệm đơn và hai nghiệm phức, một nghiệm kép nằm dưới hoặc trên một nghiệm đơn, một nghiệm bội ba. Phác họa $y^2 = f(x)$ trong mỗi trường hợp.
2. Trong mỗi trường hợp, cho biết đường cong có không kỳ dị không, và nếu không thì nó có một điểm nút hay một điểm lùi. Hình dạng nào trong năm hình dạng của Newton có một điểm kỳ dị là một điểm thực cô lập, và vì sao nó là một điểm nút theo nghĩa của @def:cubc-node-cusp?
:::

::: exercise exr:cubc-fermat-tangent {level=4 source=weil1984}
Phương pháp tiếp tuyến của Fermat trên $y^2 = x^3 - 2$, như Weil kể lại [@weil1984, Chapter II], tạo ra từ một điểm hữu tỉ một điểm hữu tỉ khác.

1. Chứng minh rằng tiếp tuyến tại một điểm hữu tỉ $(x, y)$ với $y \neq 0$ của $y^2 = x^3 + c$ cắt đường cong thêm một lần nữa tại một điểm có tọa độ thứ nhất $x' = (x^4 - 8cx)/(4y^2)$.
2. Với $c = -2$, bắt đầu từ $(3, 5)$ và áp dụng công thức hai lần. Kiểm tra các giá trị $129/100$ và $2\,340\,922\,881/58\,675\,600$ của @sec:cubc-examples.
3. Cho $v(r)$ là số mũ của 2 trong một số hữu tỉ khác không $r$. Chứng minh rằng nếu $v(x) = -2k$ với $k \geq 1$ thì $v(y) = -3k$ và $v(x') = -2k - 2$. Suy ra rằng phương pháp tiếp tuyến, lặp lại từ $(3, 5)$, cho vô hạn điểm hữu tỉ.
:::
