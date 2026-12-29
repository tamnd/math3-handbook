---
title: "Quy hoạch nón"
source: content/C17-convex-analysis/08-conic-programs/index.md
source_hash: "33242b34"
translator: agent
reviewed_by: ""
---

Một quy hoạch tuyến tính tìm một điểm của góc tọa độ $\mathbb{R}^n_+$ nằm trên một không gian con afin, với một hàm mục tiêu tuyến tính. Thay góc tọa độ bằng một nón lồi đóng khác, ta được một quy hoạch nón. Ba nón làm phần lớn công việc: nón Lorentz $\mathbb{L}^{n+1}$ gồm các cặp $(x, t)$ với $\lVert x \rVert \le t$, nón $\mathbb{S}^n_+$ gồm các ma trận nửa xác định dương, và nón mũ (@fig:cprg-cones). Tổng các khoảng cách, trị riêng lớn nhất, hàm log-sum-exp, lôgarit của một định thức và các quy hoạch tuyến tính có dữ liệu không chắc chắn đều trở thành các quy hoạch trên các nón này. Mỗi quy hoạch nón có một quy hoạch đối ngẫu, và mỗi điểm chấp nhận được của quy hoạch đối ngẫu cho một cận dưới mà ai cũng kiểm tra được.

::: figure fig:cprg-cones {fig=c17-cprg-cones width=0.95}
Ba nón trong $\mathbb{R}^3$, mỗi nón được cắt ở một độ cao hữu hạn. (a) Nón Lorentz $\mathbb{L}^3$ gồm các điểm với $\sqrt{x^2 + y^2} \le z$. (b) Nón mũ, bao đóng của tập các điểm với $y > 0$ và $y e^{x/y} \le z$. (c) Nón lũy thừa với $\alpha = \frac13$, gồm các điểm với $x, y \ge 0$ và $\lvert z \rvert \le x^{1/3} y^{2/3}$.
:::

Chương này định nghĩa các nón và các nón đối ngẫu của chúng, và tìm xem những tập nào viết được bằng chúng. Chương chứng minh rằng một nón đa diện có cỡ vừa phải xấp xỉ được $\mathbb{L}^{n+1}$, và rằng mọi mặt của một phổ diện đều là mặt lộ. Chương cũng chứng minh S-bổ đề, cận cho hạng của các nghiệm nửa xác định, và rằng nón các bình phương của một đại số Jordan Euclid là một nón đối xứng. Lý thuyết đối ngẫu của các quy hoạch nón vượt ra ngoài đối ngẫu yếu, với các điểm Slater và các khe đối ngẫu, là chủ đề của Chương 9.

Các chương trình nằm trong `examples/C17/cones/`.

## Mục tiêu

Sau chương này bạn có thể:

- viết một bài toán lồi thành một quy hoạch nón trên các nón Lorentz, nón nửa xác định, nón mũ hoặc nón lũy thừa, và viết quy hoạch đối ngẫu của nó;
- tính nón đối ngẫu của nón mũ và của nón lũy thừa, cùng với các tia biên của chúng;
- quyết định những hàm và những tập nào có một biểu diễn nón, và dựng biểu diễn của một trung bình nhân, của tổng $k$ trị riêng lớn nhất và của $\det^{1/n}$;
- xấp xỉ nón Lorentz bằng một nón đa diện với $O(n \log(1/\varepsilon))$ bất đẳng thức, và chứng minh rằng trong mặt phẳng cần ít nhất $c/\sqrt{\varepsilon}$ bất đẳng thức;
- chứng minh rằng một tập lồi không phải là phổ diện;
- chứng minh định lý Dines và S-bổ đề, rồi dùng chúng để giải bài toán vùng tin cậy và các quy hoạch tuyến tính bền vững;
- tìm một nghiệm có hạng thấp của một hệ nửa xác định;
- tính các phân tích phổ trong một đại số Jordan Euclid, và chứng minh rằng nón các bình phương của nó tự đối ngẫu và thuần nhất.

## Kiến thức cần có

Từ Chương 1 bạn cần các nón cực (@def:csep-polar). Từ Chương 4 bạn cần các nhân tử Lagrange trong một không gian có thứ tự (@thm:frdl-lagrange).

Từ C4 bạn cần phép tách (@prop:cvxs-disjoint-separation), phối cảnh của một hàm lồi (@prop:cvxf-perspective), phép chiếu lên các tập lồi đóng và lên các nón (@thm:cvxs-projection, @lem:cvxs-cone-projection), các nón đối ngẫu (@prop:cvxs-bidual-cone, @prop:cvxs-self-dual) và các quy hoạch nửa xác định (@def:ipm-sdp, @sec:ipm-conic). Từ A1 và A2 bạn cần định lý phổ (@thm:spectral-real), phân tích Cholesky (@thm:cholesky), căn bậc hai của các ma trận nửa xác định dương (@thm:spec-square-root) và hàm mũ ma trận (@def:matrix-exponential).
