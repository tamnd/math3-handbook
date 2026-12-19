---
title: "Tóm tắt"
source: content/C4-optimization/02-convex-functions/summary.md
source_hash: "b9ac73dc"
translator: agent
reviewed_by: ""
---

- Một hàm lồi có thể nhận giá trị $+\infty$, và một ràng buộc $x \in C$ trở thành hàm chỉ $\iota_C$. Một hàm là lồi khi và chỉ khi tập trên đồ thị của nó là lồi, và khi đó các tập mức dưới của nó lồi (@def:cvxf-extended, @def:cvxf-indicator, @def:cvxf-epigraph, @def:cvxf-sublevel-set, @prop:cvxf-epigraph-convex). Các chuẩn, $\lVert Ax - b \rVert^2$, cực đại của các hàm afin, log-sum-exp và $-\log \det X$ là lồi (@def:cvxf-log-sum-exp, @prop:cvxf-log-sum-exp).
- Tổng không âm, phép thế afin, cận trên đúng, cực tiểu hóa riêng phần, phối cảnh và các phép hợp thích hợp giữ tính lồi (@prop:cvxf-operations, @prop:cvxf-supremum, @prop:cvxf-partial-min, @prop:cvxf-perspective, @prop:cvxf-composition).
- Một hàm khả vi $f$ lồi khi và chỉ khi các mặt phẳng tiếp xúc của nó nằm dưới đồ thị, hoặc khi gradient của nó đơn điệu, và một hàm lớp $C^2$ lồi khi và chỉ khi ma trận Hesse của nó nửa xác định dương. Mỗi cực tiểu địa phương của một hàm lồi là toàn cục (@thm:cvxf-first-order, @prop:cvxf-monotone-gradient, @prop:cvxf-hessian-test, @prop:cvxf-minimizers).
- Một hàm $\mu$-lồi mạnh và $L$-trơn nằm giữa hai hàm bậc hai tại mỗi điểm, và với một hàm lớp $C^2$ điều này nghĩa là $\mu I \preceq \nabla^2 f \preceq L I$. Tỉ số $\kappa = L / \mu$ quyết định hình dạng của các tập mức (@def:cvxf-strongly-convex, @def:cvxf-l-smooth, @thm:cvxf-descent-lemma, @prop:cvxf-strong-quadratic-bound, @prop:cvxf-hessian-bounds, @prop:cvxf-cocoercive).
- Một hàm lồi liên tục trên phần trong của miền xác định của nó. Nó có dưới gradient tại mỗi điểm trong của miền xác định, và $x$ là điểm cực tiểu khi và chỉ khi $0 \in \partial f(x)$ (@thm:cvxf-continuity, @def:cvxf-subgradient, @thm:cvxf-subgradient-exists, @prop:cvxf-subgradient-gradient, @prop:cvxf-optimality-subgradient, @prop:cvxf-subdifferential-rules).
- Liên hợp $f^*$ lồi và đóng, bất đẳng thức Fenchel-Young $f(x) + f^*(y) \ge \langle y, x \rangle$ đúng, và $f^{**} = f$ với một hàm lồi chính thường đóng $f$ (@def:cvxf-conjugate, @prop:cvxf-fenchel-young-equality, @thm:cvxf-biconjugate).
- Một hàm tựa lồi có các tập mức dưới lồi, và một hàm lõm loga có logarit lõm (@def:cvxf-quasiconvex, @prop:cvxf-quasiconvex-max, @def:cvxf-log-concave).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{dom} f$ | miền xác định của một hàm lồi $f$, các điểm tại đó $f < +\infty$ | @sec:cvxf-definition |
| $\iota_C$ | hàm chỉ của một tập $C$, bằng $0$ trên $C$ và $+\infty$ ngoài $C$ | @sec:cvxf-definition |
| $\operatorname{epi} f$ | tập trên đồ thị của một hàm $f$, tập các điểm $(x, s)$ với $f(x) \le s$ | @sec:cvxf-definition |
| $\operatorname{lse}$ | hàm log-sum-exp, $\operatorname{lse}(x) = \log (e^{x_1} + \dots + e^{x_n})$ | @sec:cvxf-definition |
| $A \preceq B$ | $B - A$ nửa xác định dương | @sec:cvxf-strong-smooth |
| $\partial f(x)$ | dưới vi phân của một hàm lồi $f$ tại một điểm $x$, tập các dưới gradient của nó | @sec:cvxf-subgradients |
| $N_C(x)$ | nón pháp tuyến của một tập lồi $C$ tại một điểm $x$ | @sec:cvxf-subgradients |
| $f^*$ | liên hợp lồi của một hàm $f$, $f^*(y) = \sup_x (\langle y, x \rangle - f(x))$ | @sec:cvxf-conjugate |
| $f^{**}$ | song liên hợp của một hàm $f$, liên hợp của $f^*$ | @sec:cvxf-conjugate |
