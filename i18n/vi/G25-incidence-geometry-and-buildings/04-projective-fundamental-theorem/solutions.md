---
title: "Lời giải"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/solutions.md
source_hash: "df0880aa"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fprj-opening
1. Một điểm của đường thẳng có $x + \omega y + z = 0$. Phép bình phương cộng tính trong đặc số $2$, nên $x^2 + \omega^2y^2 + z^2 = 0$. Ảnh là đường thẳng $x + \omega^2y + z = 0$.
2. Không. Ánh xạ này được xác định tốt, vì $(\lambda x)^2 = \lambda^2x^2$. Nhưng cả $[1 : 1 : 0]$ và $[1 : 2 : 0]$ đều được biến thành $[1 : 1 : 0]$.
3. Chúng là $[1 : 0 : 0]$, $[0 : 1 : 0]$ và $[1 : 1 : 0]$, các điểm của đường thẳng có tọa độ thuộc $\mathbb{F}_2$.
:::

::: answer chk:fprj-semilinear
1. Có. Ánh xạ này cộng tính, và $\overline{x\alpha} = \bar x\,\bar\alpha$, nên nó nửa tuyến tính cho phép liên hợp phức. Nó cho phép cộng tuyến $[z : 1] \mapsto [\bar z : 1]$, $[1 : 0] \mapsto [1 : 0]$ của đường thẳng $\mathbf{P}^1(\mathbb{C})$.
2. Nếu $x + a = x\lambda$, thì $\lambda \ne 1$ vì $a \ne 0$, và $a = x(\lambda - 1)$ cho $x \in aD$. Nếu $x + a = a\lambda$, thì $x = a(\lambda - 1) \in aD$. Cả hai đều sai, vì $x \notin aD$.
3. Từ $xj = xic$, ta được $c = i^{-1}j = -ij = -k$. Ở đây $\sigma(\alpha) = i^{-1}\alpha i$ và $\sigma'(\alpha) = j^{-1}\alpha j$. Vậy $\sigma'(i) = -jij = -i$, và $c^{-1}\sigma(i)c = k\,i\,(-k) = -kik = -i$.
:::

::: answer chk:fprj-groups
1. Với $x \ne 0$, ta có $(xj)i = -xk$ nhưng $(xi)j = xk$, nên $x \mapsto xi$ không tuyến tính. Ánh xạ $x \mapsto ix$ là ma trận $iI$, và $i(x\alpha) = (ix)\alpha$.
2. Theo @thm:fprj-fundamental, mỗi phép cộng tuyến là $\mathbf{P}(f)$ với một ánh xạ nửa tuyến tính $f$, và tự đẳng cấu duy nhất của $\mathbb{F}_2$ là ánh xạ đồng nhất. Vậy $f$ tuyến tính.
3. @lem:vebl-join nói về một điểm $P$ ở ngoài một không gian con $U$. Nếu $P \in \langle S_0 \rangle$, thì $\langle S \rangle = \langle S_0 \rangle$, và giả thiết quy nạp cho ngay khẳng định.
:::

::: answer chk:fprj-frames
1. Không. Các điểm $[1 : 0 : 0]$, $[0 : 1 : 0]$ và $[1 : 1 : 0]$ nằm trên đường thẳng $x_3 = 0$, nên ba trong bốn điểm đến từ các vectơ phụ thuộc.
2. Theo phần 2 của @thm:fprj-frames, đúng với các $a$ thuộc tâm $Z(\mathbb{H})$ của $\mathbb{H}$, tức là với $a \in \mathbb{R}^{\times}$.
3. Hai, theo phần 3 của @thm:fprj-frames, vì $\operatorname{Aut}(\mathbb{F}_9)$ có hai phần tử $\alpha \mapsto \alpha$ và $\alpha \mapsto \alpha^3$.
:::

::: answer chk:fprj-elations
1. Lấy $u = e_1$ và $\varphi = (0, 0, 1)$. Khi đó $\varphi u = 0$, trục là $x_3 = 0$, và $(I + E_{13})e_3 = e_1 + e_3$. Ma trận là $I + E_{13}$.
2. $(u\varphi)(u\varphi) = u(\varphi u)\varphi$, và $\varphi u = 0$.
3. Có $q^2 + q + 1$ tâm, và $q + 1$ đường thẳng qua mỗi tâm. Với một tâm $[u]$ và một trục $\varphi x = 0$, các phép elation là $\mathbf{P}(I + tu\varphi)$ với $t \ne 0$. Chúng khác nhau: nếu $I + tu\varphi = \lambda(I + t'u\varphi)$, thì một vectơ của trục cho $\lambda = 1$, và do đó $t = t'$. Điều này cho $(q^2 + q + 1)(q + 1)(q - 1)$ phép elation, tức là $21$ với $q = 2$ và $104$ với $q = 3$.
:::

::: answer chk:fprj-von-staudt
1. Có. Trong $\mathbb{F}_5$, ta có $(1 + 3)/2 = 2$, nên $2$ là trung điểm của $1$ và $3$.
2. Chúng là ảnh của bốn điểm khác nhau $x$, $-x$, $1$, $x^2$, và $\varphi$ là đơn ánh.
3. Phương trình $(1 - 2)(d - 3) = -(1 - 3)(d - 2)$ cho $3 - d = 2d - 4$, nên $3d = 7 = 2$ và $d = 4$.
:::

::: answer chk:fprj-polarities
1. Đường đối cực là $y_1 + y_2 + y_3 = 0$, với các điểm $[1 : 1 : 0]$, $[1 : 0 : 1]$ và $[0 : 1 : 1]$. Điểm này không tuyệt đối, vì $1 + 1 + 1 = 1$.
2. Theo @thm:fprj-correlation, một phép đối cực đến từ một dạng phản xạ không suy biến trên $D^3$. Theo @thm:fprj-birkhoff-von-neumann, một dạng thay phiên sẽ cần một số chiều chẵn.
3. Có, vì $B(y, x) = \sum_i \bar y_ix_i$ là liên hợp của $B(x, y)$. Không có điểm tuyệt đối nào, vì $B(x, x) = \sum_i |x_i|^2 > 0$ với $x \ne 0$.
:::

::: answer chk:fprj-affine
1. Chúng là $(0, 0)$, $(1, 2)$ và $(2, 1) = 2 \cdot (1, 2)$.
2. Nó biến các đường thẳng song song thành các đường thẳng song song. Vậy $\varphi(yD)$ song song với $\varphi(x + yD)$, và hai đường thẳng này có cùng điểm ở vô cực.
3. Đó là ánh xạ đồng nhất. Theo @thm:fprj-affine, $\varphi = f + b$, và $b = 0$ vì $\varphi(0) = 0$. Tự đẳng cấu duy nhất của $\mathbb{R}$ là ánh xạ đồng nhất (@lem:afg-real-automorphism), nên $f$ tuyến tính, và $f(e_1) = e_1$, $f(e_2) = e_2$.
:::

## Bài tập

::: solution exr:fprj-frame-five
1. Ma trận có các cột $(1, 1, 0)$, $(0, 1, 1)$, $(1, 0, 1)$ có định thức $2 \ne 0$. Từ $(1, 2, 2) = \alpha(1, 1, 0) + \beta(0, 1, 1) + \gamma(1, 0, 1)$, ta được $\alpha + \gamma = 1$, $\alpha + \beta = 2$, $\beta + \gamma = 2$. Cộng lại, ta được $2(\alpha + \beta + \gamma) = 5 = 0$, nên $\alpha + \beta + \gamma = 0$, và khi đó $\beta = 4$, $\alpha = 3$, $\gamma = 3$. Cả ba số đều khác $0$. Vậy $A_4$ và hai điểm bất kỳ trong số $A_1, A_2, A_3$ đến từ các vectơ độc lập, và các điểm này tạo thành một mục tiêu.
2. Như trong chứng minh của @thm:fprj-frames, lấy các cột $3(1, 1, 0)$, $4(0, 1, 1)$ và $3(1, 0, 1)$:
$$ A = \begin{pmatrix} 3 & 0 & 3 \\ 3 & 4 & 0 \\ 0 & 4 & 3 \end{pmatrix}, \qquad A \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 6 \\ 7 \\ 7 \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \\ 2 \end{pmatrix} . $$
3. Bốn. Nếu $A'$ là một ma trận khác như vậy, thì $A^{-1}A'$ cố định mục tiêu chuẩn, nên theo phần 2 của @thm:fprj-frames, nó là $\lambda I$. Vậy các ma trận này là $\lambda A$ với $\lambda \in \mathbb{F}_5^{\times}$. Chương trình kiểm tra điều này.
:::

::: solution exr:fprj-cubes-nine
1. Có. Ánh xạ $\sigma(\alpha) = \alpha^3$ là tự đẳng cấu Frobenius của $\mathbb{F}_9$, và $\varphi = \mathbf{P}(\sigma)$ với ánh xạ $\sigma$-nửa tuyến tính song ánh $x \mapsto \sigma(x)$. Giả sử $\varphi[x] = [x]$, và nhân $x$ với một vô hướng sao cho tọa độ đầu tiên khác $0$ của nó là $1$. Khi đó $\sigma(x) = x\lambda$, và tọa độ đầu tiên đó cho $\lambda = 1$. Vậy $x_i^3 = x_i$, tức là $x_i \in \mathbb{F}_3$. Ngược lại, các điểm này là bất động. Vậy $\varphi$ cố định $13$ điểm của $\mathbf{P}^2(\mathbb{F}_3)$.
2. Ánh xạ này được xác định tốt, vì $(\lambda x_i)^2 = \lambda^2x_i^2$. Nhưng cả $[1 : 1 : 0]$ và $[1 : -1 : 0]$ đều được biến thành $[1 : 1 : 0]$. Vậy nó không phải là một song ánh và không phải là một phép cộng tuyến. Các điểm bất động của nó được tìm như trong phần 1: với tọa độ đầu tiên khác $0$ bằng $1$, ta được $x_i^2 = x_i$, nên mỗi $x_i$ là $0$ hoặc $1$. Vậy ánh xạ này cố định $7$ điểm. Chương trình xác nhận cả hai câu trả lời.
:::

::: solution exr:fprj-frames-three
Mặt phẳng này có $13$ điểm, và mỗi đường thẳng có $4$ điểm. Điểm thứ nhất có $13$ cách chọn và điểm thứ hai có $12$ cách chọn. Điểm thứ ba không nằm trên đường thẳng của hai điểm đầu, nên nó có $13 - 4 = 9$ cách chọn. Điểm thứ tư không nằm trên ba cạnh của tam giác, và ba cạnh này phủ $3 \cdot 4 - 3 = 9$ điểm, nên nó có $4$ cách chọn. Điều này cho $13 \cdot 12 \cdot 9 \cdot 4 = 5616$ mục tiêu có thứ tự. Đây là $|\mathrm{PGL}_3(\mathbb{F}_3)|$, và phải như vậy, vì với hai mục tiêu có thứ tự bất kỳ, có đúng một phần tử của nhóm biến mục tiêu thứ nhất thành mục tiêu thứ hai (@thm:fprj-frames).
:::

::: solution exr:fprj-orders
1. Theo @cor:fprj-order, $|\mathrm{PGL}_3(\mathbb{F}_8)| = 8^3 \cdot 63 \cdot 511 = 16482816$, và $8 = 2^3$, nên $|\mathrm{P}\Gamma\mathrm{L}_3(\mathbb{F}_8)| = 49448448$. Ngoài ra, $|\mathrm{PGL}_3(\mathbb{F}_9)| = 9^3 \cdot 80 \cdot 728 = 42456960$, và $9 = 3^2$, nên $|\mathrm{P}\Gamma\mathrm{L}_3(\mathbb{F}_9)| = 84913920$.
2. Với $q = 2, 3, 5, 7$, khi đó $e = 1$. Với $q = 4, 8, 9$, ánh xạ Frobenius cho một phép cộng tuyến không phải là một phép biến đổi xạ ảnh.
:::

::: solution exr:fprj-complex
1. Giả sử $f$ là $\sigma$-nửa tuyến tính. Khi đó $f(e_1x_1 + e_2x_2) = e_1\sigma(x_1) + e_2\sigma(x_2) = \sigma(x)$. Nếu $\sigma = 1$, thì $f$ là ánh xạ đồng nhất, và ánh xạ này tuyến tính. Vậy $\sigma \ne 1$.
2. Một tự đẳng cấu $\sigma$ cố định $1$, nên nó cố định mỗi số nguyên và mỗi số hữu tỉ. Nếu $\sigma$ liên tục, thì nó cố định mỗi số thực, vì $\mathbb{Q}$ trù mật trong $\mathbb{R}$. Ngoài ra, $\sigma(i)^2 = \sigma(-1) = -1$, nên $\sigma(i) = \pm i$. Vậy $\sigma(a + bi) = a \pm bi$. Cả hai ánh xạ đều là tự đẳng cấu.
:::

::: solution exr:fprj-rationals
Theo @thm:fprj-fundamental, một phép cộng tuyến là $\mathbf{P}(f)$ với một ánh xạ $\sigma$-nửa tuyến tính $f$, trong đó $\sigma \in \operatorname{Aut}(\mathbb{Q})$. Một tự đẳng cấu cố định $1$, nên nó cố định $n$ và $m/n$, và $\sigma = 1$. Vậy $f$ tuyến tính, và $f(x) = Ax$ với $A \in \mathrm{GL}_3(\mathbb{Q})$. Nếu $A$ và $A'$ cho cùng một phép cộng tuyến, thì theo phần 2 của định lý, $A'x = Axc$ với mọi $x$, nên $A' = cA$. Ngược lại, $cA$ cho cùng ánh xạ như $A$.
:::

::: solution exr:fprj-central-linear
Theo @thm:fprj-fundamental, $\varphi = \mathbf{P}(f)$ với một song ánh $\sigma$-nửa tuyến tính $f$. Thu hẹp của $f$ lên $H$ và ánh xạ đồng nhất của $H$ cho cùng một ánh xạ trên các điểm của $H$, và $\dim H \ge 2$. Theo phần 2 của định lý, có $c$ với $f(x) = xc$ với mọi $x \in H$, và $\sigma(\alpha) = c^{-1}\alpha c$. Đặt $g(x) = f(x)c^{-1}$. Khi đó $\mathbf{P}(g) = \varphi$, và $g$ là nửa tuyến tính cho $\alpha \mapsto c\sigma(\alpha)c^{-1} = \alpha$ (@ex:fprj-scalar). Vậy $g$ tuyến tính, và $g$ là ánh xạ đồng nhất trên $H$.
:::

::: solution exr:fprj-affine-two
1. Mặt phẳng $\mathbb{F}_2^2$ có $4$ điểm, nên nó có $4! = 24$ song ánh. Các ánh xạ afin $x \mapsto Ax + b$ với $A \in \mathrm{GL}_2(\mathbb{F}_2)$ là $6 \cdot 4 = 24$ song ánh khác nhau. Vậy mỗi song ánh là afin.
2. Một đường thẳng của $\mathbb{F}_2^3$ là một tập gồm hai điểm, và mỗi tập gồm hai điểm là một đường thẳng. Vậy mỗi song ánh biến các đường thẳng lên các đường thẳng. Cho $\tau$ đổi chỗ hai điểm và cố định sáu điểm còn lại. Một mặt phẳng của $\mathbb{F}_2^3$ có $4$ điểm, nên sáu điểm bất động không nằm trong mặt phẳng nào, và không gian con afin nhỏ nhất chứa chúng là $\mathbb{F}_2^3$. Một ánh xạ afin cố định các điểm này là ánh xạ đồng nhất. Vậy $\tau$ không phải là một ánh xạ afin. Trong số $8! = 40320$ song ánh, có $8 \cdot |\mathrm{GL}_3(\mathbb{F}_2)| = 8 \cdot 168 = 1344$ song ánh afin.
:::

::: solution exr:fprj-harmonic-small
Với $q = 3$, đường thẳng có bốn điểm $\infty, 0, 1, 2$. Tỉ số kép của bốn điểm khác nhau không bằng $0$, vì không thừa số nào bằng $0$, và nó không bằng $1$, theo đoạn văn về đặc số $2$ trong @sec:fprj-von-staudt. Vậy nó bằng $2 = -1$, và mỗi thứ tự của bốn điểm là một hàng điểm điều hòa. Vậy cả $4! = 24$ song ánh đều bảo toàn các hàng điểm điều hòa. Với $q = 5$, ta có $2 \ne 0$. Theo @thm:fprj-von-staudt, một song ánh như vậy là $\mathbf{P}(f)$, và $f$ tuyến tính vì $\operatorname{Aut}(\mathbb{F}_5) = 1$. Ngược lại, mỗi phần tử của $\mathrm{PGL}_2(\mathbb{F}_5)$ bảo toàn tỉ số kép. Vậy trong số $6! = 720$ song ánh, có $|\mathrm{PGL}_2(\mathbb{F}_5)| = 5 \cdot 24 = 120$ song ánh như vậy. Chương trình tìm được cùng các số này.
:::

::: solution exr:fprj-symplectic
1. Ma trận Gram có các khối $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, nên $B$ không suy biến, và $B$ là thay phiên, nên nó phản xạ. Ngoài ra, $B(x, x) = x_1x_2 - x_2x_1 + x_3x_4 - x_4x_3 = 0$, nên $[x] \subseteq [x]^{\perp}$.
2. Đặt $P = [x]$, và cho $L$ được sinh bởi $x$ và một vectơ $y$ của $[x]^{\perp}$. Khi đó $B(x, x) = B(y, y) = B(x, y) = 0$, và $B(y, x) = -B(x, y) = 0$. Vậy $L \subseteq L^{\perp}$. Cả hai đều có số chiều $2$, nên $L^{\perp} = L$. Mặt phẳng $\pi(P)$ là một bản sao của $\mathbf{P}^2(\mathbb{F}_q)$, nên có $q + 1$ đường thẳng như vậy đi qua $P$.
3. Theo @thm:fprj-correlation, $\pi'$ đến từ một dạng phản xạ không suy biến $B$. Mỗi điểm là điểm tuyệt đối, nên $B(x, x) = 0$ với mọi $x$. Theo phần 1 của @thm:fprj-birkhoff-von-neumann, $D$ là một trường và $B$ là thay phiên.
:::

::: solution exr:fprj-seven
1. Dạng này song tuyến tính, và $\det G = 1 \ne 0$. Vậy nó không suy biến, và phần 1 của @thm:fprj-correlation áp dụng được.
2. Không. Ta có $B(e_1, e_2) = G_{12} = 1$ nhưng $B(e_2, e_1) = G_{21} = 0$. Vậy $B$ không phản xạ, và phần 4 của @thm:fprj-correlation áp dụng được.
3. Tám. Ta cần $x_1^2 + x_1x_2 + x_2^2 + x_3^2 = 0$. Trên $\mathbb{F}_7$, ta có $x_1^2 + x_1x_2 + x_2^2 = (x_1 - 2x_2)(x_1 - 4x_2)$, vì $-6 = 1$ và $8 = 1$. Đặt $u = x_1 - 2x_2$ và $v = x_1 - 4x_2$. Đây là các tọa độ mới, và phương trình là $uv = -x_3^2$. Với $x_3 = 0$, ta được hai điểm với $u = 0$ hoặc $v = 0$. Với $x_3 = 1$, ta được $v = -u^{-1}$ với $u \ne 0$, tức là sáu điểm. Chương trình cũng tìm được $8$.
:::

::: solution exr:fprj-polarities-two
1. Chương trình tìm được $28$ phép đối cực.
2. Chương trình tìm được $28$ ma trận. Theo @thm:fprj-correlation, mỗi phép đối cực đến từ một dạng phản xạ không suy biến, và thừa số $\lambda \in \mathbb{F}_2^{\times}$ là $1$. Vậy dạng này là duy nhất. Phản tự đẳng cấu duy nhất của $\mathbb{F}_2$ là ánh xạ đồng nhất. Số chiều $3$ là lẻ, nên phần 2 của @thm:fprj-birkhoff-von-neumann áp dụng được với $\delta = 1$, và $B$ đối xứng. Ngược lại, mỗi ma trận đối xứng khả nghịch cho một dạng phản xạ không suy biến và do đó cho một phép đối cực. Vậy các phép đối cực và các ma trận tương ứng một-một với nhau.
3. Mỗi phép đối cực có ba điểm tuyệt đối nằm trên một đường thẳng. Thật vậy, $x_i^2 = x_i$ trên $\mathbb{F}_2$, và các số hạng chéo của $B(x, x)$ đi thành từng cặp bằng nhau, vì $G$ đối xứng. Vậy $B(x, x) = \sum_i G_{ii}x_i$. Đường chéo $(G_{11}, G_{22}, G_{33})$ khác $0$, vì $B$ không thay phiên. Vậy các điểm tuyệt đối tạo thành một đường thẳng.
:::

::: solution exr:fprj-lean-map
```lean
import Mathlib

open Projectivization

theorem map_injective_of_equiv {K V W : Type*} [DivisionRing K]
    [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    (f : V ≃ₗ[K] W) :
    Function.Injective (map (f : V →ₗ[K] W) f.injective) := by
  intro p q h
  induction p using ind with
  | h v hv =>
  induction q using ind with
  | h w hw =>
  rw [map_mk, map_mk, mk_eq_mk_iff] at h
  obtain ⟨a, ha⟩ := h
  rw [mk_eq_mk_iff]
  refine ⟨a, f.injective ?_⟩
  simpa [Units.smul_def] using ha
```

Giả thiết nói rằng $f(v) = a \cdot f(w)$ với một phần tử khả nghịch $a$. Vì $f$ tuyến tính và đơn ánh, $v = a \cdot w$. Chứng minh ngắn hơn là `map_injective _ f.injective`.
:::

::: hint exr:fprj-translations
Một phần tử liên hợp $h t_a h^{-1}$ chỉ cố định $h(\infty)$, nên $h$ cố định $\infty$ và có một ma trận tam giác trên với đường chéo $\alpha$, $\delta$. Tính $h t_a h^{-1} = t_{\alpha a/\delta}$. Một ánh xạ $\mathbf{P}(M)$ thuộc ảnh của $\mathrm{SL}_2(F)$ khi và chỉ khi $\det M$ là một bình phương trong $F$, vì $\det(\lambda M) = \lambda^2\det M$. Các bình phương khác $0$ trong $\mathbb{F}_5$ là $1$ và $4$.
:::

::: hint exr:fprj-quaternion-automorphisms
Tâm của $\mathbb{H}$ là $\mathbb{R}$, nên $\tau$ biến $\mathbb{R}$ lên chính nó, và @lem:afg-real-automorphism áp dụng được. Một quaternion $q$ có $q^2 \in \mathbb{R}$ và $q^2 \le 0$ khi và chỉ khi phần thực của nó bằng $0$. Với hai quaternion $u$, $v$ như vậy mà $u^2 = v^2 = -1$ và $u + v \ne 0$, phần tử $c = u + v$ có $cu = vc$. Trước hết, đưa $\tau(i)$ trở về $i$ bằng một $c$ như vậy, hoặc bằng $c = j$ nếu $\tau(i) = -i$. Khi đó $\tau(j)$ trở thành $j\cos\theta + k\sin\theta$, và $x \mapsto cxc^{-1}$ với $c = \cos(\theta/2) + i\sin(\theta/2)$ biến $j$ thành phần tử này. Với phần 3, dùng phần 3 của @thm:fprj-frames và $[cxc^{-1}] = [cx]$.
:::

::: hint exr:fprj-staudt-two
Trong đặc số $2$, không có hàng điểm điều hòa nào, nên giả thiết đúng với mỗi song ánh. So sánh $9!$ với $|\mathrm{P}\Gamma\mathrm{L}_2(\mathbb{F}_8)| = 3 \cdot 8 \cdot 63$. Với phần 2, dùng @prop:fprj-line.
:::

::: hint exr:fprj-polarity-plane
Với phần 1, dùng @thm:fprj-correlation và @thm:fprj-birkhoff-von-neumann, và để ý rằng $3$ là số lẻ. Với phần 2, thử $\sum_i \bar x_iy_i$. Với phần 3, thử $\alpha \mapsto i\bar\alpha i^{-1}$, và tính các giá trị của nó tại $i$ và $j$.
:::
