---
title: "Tóm tắt"
source: content/C4-optimization/03-optimality-kkt/summary.md
source_hash: "c8d1365b"
translator: agent
reviewed_by: ""
---

- Một bài toán cực tiểu hóa một hàm mục tiêu trên tập chấp nhận được xác định bởi $g_i(x) \le 0$ và $h_j(x) = 0$. Một điểm cực tiểu tồn tại trên một tập chấp nhận được compact hoặc khi hàm mục tiêu là bức. Trong một quy hoạch lồi mỗi điểm cực tiểu địa phương là toàn cục (@def:kkt-problem, @prop:kkt-existence, @def:kkt-convex-problem, @prop:kkt-local-global).
- Khi không có ràng buộc, một điểm cực tiểu có $\nabla f = 0$ và ma trận Hesse nửa xác định dương, và $\nabla f = 0$ với ma trận Hesse xác định dương cho một điểm cực tiểu địa phương chặt (@prop:kkt-second-order-unconstrained).
- Tại một điểm cực tiểu địa phương trên một tập, không có hướng tiếp tuyến nào đi xuống. Trên một tập lồi điều này là $-\nabla f(x^*) \in N_C(x^*)$, hay $x^* = P_C(x^* - t \nabla f(x^*))$, và với $f$ lồi nó là đủ (@def:kkt-tangent-cone, @def:kkt-normal-cone, @prop:kkt-normal-cone-examples, @thm:kkt-variational, @prop:kkt-fixed-point).
- Dưới LICQ, hay tổng quát hơn là MFCQ, một điểm cực tiểu địa phương là một điểm KKT: điều kiện dừng của hàm Lagrange, tính chấp nhận được, $\lambda \ge 0$ và điều kiện bù. Khi không có điều kiện chính quy chỉ có các điều kiện Fritz John đúng, và tại một điểm lùi các nhân tử có thể không tồn tại (@def:kkt-active, @prop:kkt-tangent-linearized, @def:kkt-licq, @def:kkt-mfcq, @thm:kkt-licq, @def:kkt-point, @thm:kkt-fritz-john, @prop:kkt-mfcq).
- Ma trận Hesse của hàm Lagrange trên nón tới hạn quyết định loại của một điểm KKT (@def:kkt-critical-cone, @thm:kkt-second-order).
- Với một quy hoạch lồi mọi điểm KKT là một điểm cực tiểu. Dưới điều kiện Slater mọi điểm cực tiểu là một điểm KKT, và các nhân tử dùng được cho mọi điểm cực tiểu (@thm:kkt-sufficient, @def:kkt-slater, @thm:kkt-convex-slater, @prop:kkt-multipliers-independent).
- Các điều kiện giải bài toán danh mục đầu tư của Markowitz và cho phương pháp rót nước. Các bài toán bậc hai nhỏ có thể giải bằng cách thử mọi tập tích cực (@prop:kkt-markowitz, @prop:kkt-water-filling, @alg:kkt-active-set-qp, @alg:kkt-check, @alg:kkt-water-filling).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p^*$ | giá trị tối ưu của một bài toán, cận dưới đúng của hàm mục tiêu trên tập chấp nhận được | @sec:kkt-problems |
| $T_C(x)$ | nón tiếp tuyến của một tập $C$ tại một điểm $x$ | @sec:kkt-convex-set |
| $N_C(x)$ | nón pháp tuyến của một tập lồi $C$ tại một điểm $x$ | @sec:kkt-convex-set |
| $\mathcal{A}(x)$ | tập tích cực của một điểm chấp nhận được $x$, các chỉ số $i$ với $g_i(x) = 0$ | @sec:kkt-theorem |
| $\mathcal{L}(x, \lambda, \nu)$ | hàm Lagrange của một bài toán có ràng buộc, $\mathcal{L}(x, \lambda, \nu) = f(x) + \sum_i \lambda_i g_i(x) + \sum_j \nu_j h_j(x)$ | @sec:kkt-theorem |
| $\mathcal{C}(x^*, \lambda^*)$ | nón tới hạn của một điểm KKT $x^*$ với các nhân tử $\lambda^*$ | @sec:kkt-second-order |
