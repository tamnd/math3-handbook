---
title: Tóm tắt
source: content/C4-optimization/01-convex-sets/summary.md
source_hash: "25b45f5e"
translator: agent
reviewed_by: ""
---

- Một tập là lồi khi nó chứa đoạn thẳng nối hai điểm bất kỳ của nó, và khi đó nó chứa mọi tổ hợp lồi của các điểm của nó (@def:cvxs-convex-combination, @lem:cvxs-combinations). Giao, ảnh và nghịch ảnh afin, tổng và tích giữ tính lồi (@prop:cvxs-operations).
- Bao lồi là tập mọi tổ hợp lồi, và trong $\mathbb{R}^n$ các tổ hợp của $n + 1$ điểm là đủ (@def:cvxs-convex-hull, @prop:cvxs-hull-combinations, @thm:cvxs-caratheodory). Bao của một tập compact là compact (@prop:cvxs-hull-compact). Một tập lồi khác rỗng có phần trong tương đối khác rỗng trong bao afin của nó (@def:cvxs-affine-hull, @def:cvxs-relative-interior).
- Một nón hữu hạn sinh là đóng, và các điểm của nó là tổ hợp của các phần tử sinh độc lập tuyến tính (@lem:cvxs-caratheodory-cone, @prop:cvxs-cone-closed). Nón đối ngẫu $K^*$ gom các vectơ có tích trong không âm với $K$; góc tọa độ không âm, nón bậc hai và nón nửa xác định dương là tự đối ngẫu (@def:cvxs-dual-cone, @prop:cvxs-self-dual).
- Mỗi điểm có đúng một điểm gần nhất $P_C(y)$ trong một tập lồi đóng khác rỗng, được đặc trưng bởi góc tù $\langle y - P_C(y), z - P_C(y) \rangle \le 0$, và $P_C$ không giãn (@thm:cvxs-projection, @prop:cvxs-nonexpansive). Các phép chiếu lên một hộp, một quả cầu, một nửa không gian và một tập afin có công thức, và phép chiếu lên đơn hình là một ngưỡng tìm được bằng sắp xếp (@prop:cvxs-simplex-projection, @alg:cvxs-project-simplex).
- Phép chiếu tách một điểm khỏi một tập lồi đóng một cách ngặt. Vậy một tập lồi đóng là giao của các nửa không gian chứa nó, và một nón lồi đóng là song đối ngẫu của chính nó (@thm:cvxs-separation, @prop:cvxs-intersection-halfspaces, @prop:cvxs-bidual-cone). Một tập lồi có một siêu phẳng tựa tại mỗi điểm biên, và hai tập lồi rời nhau có thể được tách (@thm:cvxs-supporting, @prop:cvxs-disjoint-separation).
- Bổ đề Farkas: $Ax = b$, $x \ge 0$ có nghiệm hoặc có $y$ với $A^{\mathsf T} y \ge 0$ và $b^{\mathsf T} y < 0$, không bao giờ cả hai (@thm:cvxs-farkas). Bình phương tối thiểu không âm tìm ra bằng chứng (@alg:cvxs-nnls-cone). Dạng cho $Ax \le b$ và định lý Gordan suy ra từ đó (@cor:cvxs-farkas-inequalities, @cor:cvxs-gordan).
- Một điểm của một tập đa diện $\{ Ax \le b \}$ là điểm cực biên khi và chỉ khi có $n$ ràng buộc độc lập tuyến tính tích cực tại nó. Vậy có hữu hạn điểm cực biên, và một tập đa diện không chứa đường thẳng có một điểm cực biên (@prop:cvxs-extreme-active, @prop:cvxs-pointed, @alg:cvxs-vertices). Một tập lồi compact là bao của các điểm cực biên của nó, và các tập đa diện bị chặn đúng là các đa diện lồi (@thm:cvxs-minkowski, @prop:cvxs-minkowski-weyl-bounded).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[x, y]$ | đoạn thẳng gồm các điểm $(1 - t) x + t y$ với $0 \le t \le 1$ | @sec:cvxs-sets |
| $\Delta_n$ | đơn hình chuẩn $\{ x \in \mathbb{R}^n : x \ge 0 , \ x_1 + \dots + x_n = 1 \}$ | @sec:cvxs-sets |
| $\mathcal{Q}_n$ | nón bậc hai $\{ (x, t) \in \mathbb{R}^{n} \times \mathbb{R} : \lVert x \rVert \le t \}$ | @sec:cvxs-sets |
| $\mathbb{S}^n$, $\mathbb{S}^n_+$ | các ma trận đối xứng $n \times n$, và nón các ma trận nửa xác định dương trong số đó | @sec:cvxs-sets |
| $\operatorname{conv} X$ | bao lồi của một tập $X$ | @sec:cvxs-hulls |
| $\operatorname{aff} X$, $\operatorname{ri} C$ | bao afin của một tập $X$, và phần trong tương đối của một tập lồi $C$ | @sec:cvxs-hulls |
| $\operatorname{cone} S$ | nón lồi sinh bởi một tập $S$ | @sec:cvxs-cones |
| $K^*$ | nón đối ngẫu của một tập $K$ | @sec:cvxs-cones |
| $P_C(y)$ | hình chiếu của một điểm $y$ lên một tập lồi đóng $C$ | @sec:cvxs-projection |
| $\operatorname{ext} C$ | tập các điểm cực biên của một tập lồi $C$ | @sec:cvxs-polyhedra |
