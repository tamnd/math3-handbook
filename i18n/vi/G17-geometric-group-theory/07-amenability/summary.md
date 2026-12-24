---
title: "Tóm tắt"
source: content/G17-geometric-group-theory/07-amenability/summary.md
source_hash: "3c616743"
translator: agent
reviewed_by: ""
---

- Hằng số $h(G, S)$ là cận dưới đúng của $|\partial F| / |F|$ trên các tập hữu hạn khác rỗng (@def:amen-constant). Một nhóm hữu hạn sinh là amenable nếu $h(G, S) = 0$ (@def:amen-group). Điều này không phụ thuộc vào $S$, và một phép tựa đẳng cự bảo toàn nó (@thm:amen-invariant).
- Với $F_2$ ta có $|\partial F| = 2|F| + 2c$ cho một tập có $c$ thành phần liên thông (@prop:amen-tree-boundary), nên $h = 2$. Các nhóm có tăng trưởng dưới hàm mũ là amenable (@prop:amen-growth).
- Nhóm $G$ là amenable khi và chỉ khi nó có một độ đo cộng tính hữu hạn bất biến (@thm:amen-measure). Đây là định nghĩa cho các nhóm không hữu hạn sinh.
- Nhóm $G$ không amenable khi và chỉ khi có một ánh xạ $G \to G$ di chuyển mỗi điểm một khoảng cách bị chặn và nhận mỗi giá trị ít nhất hai lần (@thm:amen-two-to-one). Điều này cũng xảy ra khi và chỉ khi $G$ là nhóm nghịch lý (@thm:amen-tarski).
- Các nhóm con, nhóm thương, mở rộng và hợp có hướng của các nhóm amenable là amenable (@thm:amen-closure). Các nhóm giải được là amenable, còn các nhóm có một nhóm con tự do hạng $2$ thì không.
- Với $\kappa = h/|S|$ ta có $\frac12\kappa^2 \leq 1 - \sqrt{1 - \kappa^2} \leq 1 - \|A\| \leq \kappa$ (@thm:amen-cheeger). Vậy $G$ là amenable khi và chỉ khi $\|A\| = 1$ (@thm:amen-kesten). Với $F_2$, chuẩn này là $\frac{\sqrt3}{2}$ (@prop:amen-free-norm).
- Các căn $p_{2n}(1)^{1/2n}$ của các xác suất quay lại tăng đến $\|A\|$ (@thm:amen-return).
- Một nhóm tuyến tính trong đặc số $0$ là amenable khi và chỉ khi nó có một nhóm con giải được có chỉ số hữu hạn (@thm:amen-tits, phát biểu mà không chứng minh). Nói chung, một nhóm không amenable không nhất thiết có một nhóm con tự do (@thm:amen-monod, phát biểu mà không chứng minh). Nhưng nó luôn có một tác động tự do của $F_2$ bằng các phép di chuyển bị chặn (@thm:amen-whyte, phát biểu mà không chứng minh).
- Các mảnh hữu hạn cho các cận dưới của $\|A\|$ (@prop:amen-finite-bounds).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\partial F$ | các cạnh có một đầu mút trong $F$ và một đầu mút ở ngoài | @sec:amen-opening |
| $h(G, S)$ | hằng số đẳng chu | @sec:amen-isoperimetric |
| $N_m(F)$ | các điểm ở khoảng cách không quá $m$ từ $F$ | @sec:amen-isoperimetric |
| $b(m)$ | số phần tử của hình cầu $B(m)$ | @sec:amen-isoperimetric |
| $\mu(A)$ | một độ đo cộng tính hữu hạn bất biến của $A$ | @sec:amen-measures |
| $\int f \, d\mu$ | tích phân của một hàm bị chặn $f$ | @sec:amen-measures |
| $A f$ | trung bình cộng của $f$ trên các đỉnh kề | @sec:amen-kesten |
| $\kappa$ | thương $h(G, S)/\lvert S \rvert$ | @sec:amen-kesten |
| $p_n(x)$ | xác suất để bước ngẫu nhiên ở $x$ sau $n$ bước | @sec:amen-walks |
| $\delta_x$ | hàm bằng $1$ tại $x$ và bằng $0$ tại các điểm khác | @sec:amen-walks |
| $\lambda_R$ | cận dưới của $\lVert A \rVert$ từ hình cầu $B(R)$ | @sec:amen-computing |
