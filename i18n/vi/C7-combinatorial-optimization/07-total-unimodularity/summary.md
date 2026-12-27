---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/07-total-unimodularity/summary.md
source_hash: "cfa7133f"
translator: agent
reviewed_by: ""
---

- Một bài toán quy hoạch nguyên yêu cầu tìm một điểm nguyên tốt nhất của một tập đa diện (@def:tuni-integer-program). Trên một tập đa diện bị chặn, nó là một bài toán quy hoạch tuyến tính trên bao nguyên (@prop:tuni-integer-hull). Ngay các bài toán quy hoạch 0/1 đã là NP-đầy đủ (@prop:tuni-binary-np-complete).
- Một ma trận là unimodular hoàn toàn nếu mọi ma trận con vuông của nó có định thức $0$, $1$ hoặc $-1$ (@def:tuni-tu). Với một ma trận nguyên, điều này xảy ra khi và chỉ khi $\{x \ge 0 : Ax \le b\}$ là nguyên với mọi $b$ nguyên (@thm:tuni-hoffman-kruskal).
- Điều này cũng xảy ra khi và chỉ khi mỗi tập các hàng có một cách tô màu tốt với hai màu (@thm:tuni-ghouila-houri).
- Các ma trận mạng unimodular hoàn toàn (@thm:tuni-network). Chúng bao gồm các ma trận liên thuộc của đồ thị có hướng và các ma trận khoảng. Từ đó có định lý luồng cực đại và lát cắt cực tiểu cùng các định lý Kőnig và Dilworth (@cor:tuni-minmax).
- Một tổng có trọng số của các hàng, sau khi làm tròn xuống, là một nhát cắt hợp lệ (@def:tuni-chvatal-gomory). Một vòng cho đa diện cặp ghép (@prop:tuni-blossom-cut). Bảng đơn hình cho thấy một nhát cắt bị vi phạm (@prop:tuni-gomory).
- Một tập đồ vật quá nặng cho một bất đẳng thức phủ (@prop:tuni-cover-inequality), và phép nâng biến nó thành một mặt tối đa (@prop:tuni-lifting).
- Khi đặt giá cho các điều kiện khó, ta được một cận trên. Cận tốt nhất là giá trị lớn nhất trên bao lồi của tập dễ, nên nó không bao giờ tệ hơn bài toán nới lỏng tuyến tính (@thm:tuni-geoffrion).
- Phương pháp nhánh và cắt kết hợp các nhát cắt với một cây tìm kiếm (@alg:tuni-branch-and-cut).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{lp}$ | giá trị của bài toán nới lỏng tuyến tính của một bài toán quy hoạch nguyên | @sec:tuni-integer-program |
| $P_I$ | bao nguyên của một tập đa diện $P$ | @sec:tuni-integer-program |
| $N_B$ | ma trận có một hàng cho mỗi đỉnh và một cột cho mỗi cung trong $B$ | @sec:tuni-network |
| $P'$ | bao đóng thứ nhất của một tập đa diện $P$, cho bởi các nhát cắt Chvátal-Gomory của nó | @sec:tuni-chvatal-gomory |
| $K_J$ | các điểm 0/1 của một bài toán cái túi, với mọi tọa độ ngoài $J$ bằng 0 | @sec:tuni-valid |
| $L(\lambda)$ | giá trị của nới lỏng Lagrange với các giá $\lambda$ | @sec:tuni-lagrangian |
