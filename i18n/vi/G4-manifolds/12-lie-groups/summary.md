---
title: Tóm tắt
source: content/G4-manifolds/12-lie-groups/summary.md
source_hash: "4a139644"
translator: agent
reviewed_by: ""
---

- Một nhóm Lie là một đa tạp trơn có cấu trúc nhóm với phép nhân và phép lấy nghịch đảo trơn (@def:lgp-lie-group). Các ví dụ là $\mathbb{R}^n$, $S^1$, $T^n$, $\mathrm{GL}_n(\mathbb{R})$, nhóm afin của đường thẳng và các quaternion đơn vị $S^3$. Các phép tịnh tiến trái cho một khung toàn cục, nên mỗi nhóm Lie đều định hướng được (@prop:lgp-orientable).
- Các nhóm con đóng của $\mathrm{GL}_n(\mathbb{R})$ xác định bởi các phương trình là các nhóm Lie ma trận (@def:lgp-matrix-lie-group), với số chiều cho trong @prop:lgp-dimensions. $SU(2)$ chính là $S^3$ theo @eq:lgp-quaternion-matrix, và $O(3)$ có hai thành phần. Ảnh của $\exp$ sinh ra một nhóm liên thông (@lem:lgp-generated).
- Các trường bất biến trái được xác định bởi giá trị của chúng tại $e$, và móc của chúng là bất biến trái (@def:lgp-left-invariant, @thm:lgp-lie-algebra). Vậy $\mathfrak{g} = T_eG$ là một đại số Lie (@def:lgp-lie-algebra). Với một nhóm ma trận, móc là $AB - BA$ (@prop:lgp-commutator), và $\mathfrak{so}(3)$ là $\mathbb{R}^3$ với tích có hướng (@prop:lgp-so3-cross).
- Các đường cong tích phân đi qua $e$ của các trường bất biến trái là các nhóm con một tham số, và các trường này đầy đủ (@thm:lgp-exponential). Ánh xạ mũ $\exp(v) = \gamma_v(1)$ trơn và là một vi phôi địa phương tại $0$, và nó là $e^A$ đối với các nhóm ma trận (@def:lgp-exponential, @prop:lgp-exp-local).
- Trong $SO(3)$, $\exp(\theta\hat{\mathbf{n}})$ là công thức Rodrigues @eq:lgp-rodrigues, và $\exp$ là toàn ánh (@prop:lgp-rodrigues). Trong $SL(2, \mathbb{R})$, mỗi hàm mũ có vết ít nhất là $-2$, nên $\operatorname{diag}(-2, -\frac{1}{2})$ không phải là một hàm mũ (@prop:lgp-sl2-not-onto).
- Một đồng cấu nhóm Lie thỏa mãn $F \circ \exp = \exp \circ dF_e$, đạo hàm của nó bảo toàn móc, và trên một nhóm liên thông nó được xác định bởi đạo hàm của nó (@thm:lgp-homomorphism). Do đó $\det e^A = e^{\operatorname{tr} A}$ (@prop:lgp-det-exp).
- Một nhóm con đóng của $\mathrm{GL}_n(\mathbb{R})$ là một đa tạp con nhúng, với đại số Lie @eq:lgp-closed-algebra (@thm:lgp-closed-subgroup). Chứng minh dùng công thức tích Lie @eq:lgp-lie-product. Đường thẳng trù mật trong $T^2$ là một nhóm con không đóng, và mỗi đại số con cho một nhóm con dìm theo định lý Frobenius (@prop:lgp-subalgebra).
- Một tác động trơn bắc cầu đồng nhất $M$ với $G/G_x$, và ánh xạ quỹ đạo là một phép ngập (@def:lgp-smooth-action, @thm:lgp-homogeneous). Ví dụ: $S^2 = SO(3)/SO(2)$ (@prop:lgp-sphere-quotient), $S^n$, $\mathbb{R}P^n$, các đa tạp Grassmann và $\mathbf{H}^2 = O^+(2, 1)/O(2)$. Các phần tử sinh của một tác động trái đảo ngược móc.
- $q \mapsto (v \mapsto q v \bar{q})$ là một đồng cấu từ $S^3$ lên $SO(3)$ với hạt nhân $\{\pm 1\}$, và $q = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\mathbf{n}$ cho $R(\mathbf{n}, \theta)$ (@thm:lgp-su2-so3). Nhờ phép nâng (@lem:lgp-lifting), vòng lặp gồm các phép quay đến góc $2\pi$ không co về một điểm, còn vòng lặp đó đi hai lần thì co được (@prop:lgp-loop).
- $\mathfrak{so}(3)$ và $\mathfrak{so}(2, 1) \cong \mathfrak{sl}(2, \mathbb{R})$ khác nhau ở dấu của một móc @eq:lgp-so21-brackets, chính là dấu của độ cong của $S^2$ và $\mathbf{H}^2$.
- Trên máy tính, $e^A$ được tính bằng phương pháp co giãn và bình phương (@alg:lgp-exp), còn phép quay của một quaternion được tính bằng hai tích Hamilton cho mỗi cột (@alg:lgp-su2-so3).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L_g$ | phép tịnh tiến trái $h \mapsto gh$ | @sec:lgp-lie-groups |
| $\mathbb{H}$ | các quaternion, với $i^2 = j^2 = k^2 = ijk = -1$ | @sec:lgp-lie-groups |
| $U(n)$ | nhóm unita | @sec:lgp-matrix-groups |
| $SU(n)$ | nhóm unita đặc biệt | @sec:lgp-matrix-groups |
| $v^L$ | trường bất biến trái có giá trị $v$ tại $e$ | @sec:lgp-lie-algebra |
| $\mathfrak{g}$ | đại số Lie của $G$ | @sec:lgp-lie-algebra |
| $\mathfrak{so}(n)$, $\mathfrak{su}(n)$, $\mathfrak{sl}(n, \mathbb{R})$ | các đại số Lie của $SO(n)$, $SU(n)$, $SL(n, \mathbb{R})$ | @sec:lgp-lie-algebra |
| $\exp X$ | ánh xạ mũ $\mathfrak{g} \to G$ tại $X$ | @sec:lgp-exponential |
| $\operatorname{Ad}(g)$ | đạo hàm tại $e$ của phép liên hợp bởi $g$ | @sec:lgp-closed-subgroups |
| $G_x$ | nhóm con ổn định của $x$ dưới một tác động | @sec:lgp-actions |
| $V_v$ | phần tử sinh vô cùng bé của $v$ đối với một tác động | @sec:lgp-actions |
| $\rho(q)$ | phép quay $v \mapsto q v \bar{q}$ của một quaternion đơn vị | @sec:lgp-su2-so3 |
