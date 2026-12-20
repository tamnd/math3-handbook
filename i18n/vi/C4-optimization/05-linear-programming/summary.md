---
title: "Tóm tắt"
source: content/C4-optimization/05-linear-programming/summary.md
source_hash: "d57a6c7c"
translator: agent
reviewed_by: ""
---

- Một bài toán quy hoạch tuyến tính cực tiểu hóa một chi phí tuyến tính trên một tập đa diện. Các biến bù, biến thặng dư và biến tách đưa mọi bài toán quy hoạch tuyến tính về dạng chuẩn "cực tiểu hóa $\langle c, x \rangle$ với ràng buộc $Ax = b$, $x \ge 0$" (@def:lpsx-linear-program, @def:lpsx-standard-form, @def:lpsx-transportation).
- Một cơ sở là một danh sách $m$ cột độc lập. Các nghiệm cơ sở chấp nhận được là các điểm cực biên của tập chấp nhận được. Mọi tập đa diện là tổng của một đa diện lồi và một nón hữu hạn sinh, và một giá trị tối ưu hữu hạn đạt được tại một nghiệm cơ sở chấp nhận được (@def:lpsx-basic-solution, @def:lpsx-basic-feasible, @prop:lpsx-bfs-extreme, @lem:lpsx-cone-generated, @thm:lpsx-minkowski-weyl, @thm:lpsx-fundamental).
- Phương pháp đơn hình đi từ một cơ sở tới một cơ sở kề. Các chi phí rút gọn kiểm tra tính tối ưu và chọn biến vào, và phép thử tỉ số chọn biến ra hoặc chứng minh rằng chi phí không bị chặn dưới. Khi không có suy biến, phương pháp dừng (@def:lpsx-reduced-cost, @prop:lpsx-cost-identity, @prop:lpsx-optimality-test, @prop:lpsx-ratio-test, @prop:lpsx-unbounded, @def:lpsx-tableau, @prop:lpsx-pivot, @alg:lpsx-tableau, @thm:lpsx-simplex-finite).
- Tại một đỉnh suy biến, một phép xoay có thể giữ nguyên điểm, và quy tắc Dantzig có thể xoay vòng, như trên ví dụ của Beale. Quy tắc chỉ số nhỏ nhất của Bland không bao giờ xoay vòng (@def:lpsx-degenerate, @prop:lpsx-beale-cycles, @def:lpsx-bland, @thm:lpsx-bland).
- Pha một cực tiểu hóa tổng các biến giả. Nó tìm một nghiệm cơ sở chấp nhận được, xóa các hàng thừa, hoặc cho một chứng chỉ Farkas rằng bài toán không chấp nhận được. Mọi bài toán quy hoạch tuyến tính hoặc không chấp nhận được, hoặc không bị chặn, hoặc có một nghiệm cơ sở chấp nhận được tối ưu (@prop:lpsx-phase-one, @alg:lpsx-two-phase, @cor:lpsx-three-outcomes).
- Bài toán đối ngẫu của một bài toán quy hoạch tuyến tính là một bài toán quy hoạch tuyến tính. Đối ngẫu yếu chỉ cần một dòng, và định lý đối ngẫu không cần điều kiện nào. Điều kiện bù đặc trưng cho các cặp tối ưu, nghiệm đối ngẫu tối ưu được đọc từ bảng cuối cùng, và các thành phần của nó là giá ẩn của các ràng buộc (@def:lpsx-dual, @prop:lpsx-weak-duality, @thm:lpsx-duality, @prop:lpsx-complementary-slackness, @prop:lpsx-four-cases, @prop:lpsx-shadow-prices).
- Định lý minimax cho trò chơi ma trận suy ra từ đối ngẫu, và một bài toán quy hoạch tuyến tính tính được giá trị và các chiến lược tối ưu. Bài toán đối ngẫu của bài toán vận tải có các giá tại các nhà máy và các thị trường. Trên khối lập phương Klee-Minty quy tắc Dantzig đi qua cả $2^n$ đỉnh, nhưng trên các bài toán ngẫu nhiên phương pháp chỉ cần ít phép xoay (@def:lpsx-matrix-game, @thm:lpsx-minimax, @alg:lpsx-game, @prop:lpsx-transport-dual, @prop:lpsx-klee-minty).
- Phương pháp đơn hình hiệu chỉnh giữ một phân tích của ma trận cơ sở thay cho bảng đơn hình, cập nhật nó ở mỗi phép xoay, và giữ cho nó thưa (@alg:lpsx-revised).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_B$ | ma trận $m \times m$ gồm các cột của một cơ sở $B$ | @sec:lpsx-geometry |
| $x_B$ | các biến cơ sở, $x_B = A_B^{-1} b$ | @sec:lpsx-geometry |
| $\bar c_j$ | chi phí rút gọn của biến $x_j$, $\bar c_j = c_j - \langle A_j, y \rangle$ | @sec:lpsx-simplex |
