---
title: "Tóm tắt"
source: content/N16-ergodic-theory/04-mixing/summary.md
source_hash: "85c3acb6"
translator: agent
reviewed_by: ""
---

- Một hệ là ergodic khi và chỉ khi các trung bình của $\mu(A \cap T^{-n}B)$ dần tới $\mu(A)\mu(B)$. Nó là trộn nếu chính các số hạng cũng dần tới đó. Ta chỉ cần thử một họ có bao tuyến tính trù mật.
- Một phép dịch Markov là ergodic khi và chỉ khi phần $P_S$ của ma trận của nó trên các trạng thái có độ đo dương là bất khả quy. Nó là trộn khi và chỉ khi $P_S$ nguyên thủy.
- Một ánh xạ của xuyến với $\det M \ne 0$ là ergodic khi và chỉ khi không có trị riêng nào là một căn của đơn vị. Khi đó nó là trộn.
- Với một dãy bị chặn, các trung bình của $\lvert a_n \rvert$ dần tới $0$ khi và chỉ khi $a_n \to 0$ bên ngoài một tập có mật độ $0$.
- Các mệnh đề sau tương đương: $T$ trộn yếu; $T \times T$ ergodic; $T \times T$ trộn yếu; $T \times S$ ergodic với mỗi $S$ ergodic; mỗi hàm riêng là hằng số.
- Trong một hệ trộn yếu, các trung bình của $\prod_j f_j \circ T^{jn}$ hội tụ trong $L^2$ tới $\prod_j \int f_j \, d\mu$.
- Phép biến đổi Chacon trộn yếu mà không trộn. Các phần của mỗi tầng quay lại sau $h_n$ và sau $h_n + 1$ bước.
- Trong tôpô yếu, các ánh xạ trộn yếu tạo thành một tập $G_\delta$ trù mật, và các ánh xạ trộn tạo thành một tập thuộc phạm trù thứ nhất.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M$ | ma trận nguyên của một ánh xạ của xuyến | @sec:wmx-opening |
| $P_S$ | phần của $P$ trên các trạng thái $i$ có $\pi_i > 0$ | @sec:wmx-averages |
| $\mathbb{W}$ | độ đo Wiener | @sec:wmx-mixing |
| $\gamma_h$ | giới hạn trên của tương quan trung bình ở khoảng cách $h$ | @sec:wmx-orders |
| $h_n$, $w_n$ | chiều cao và độ dài tầng của tháp $n$ của phép biến đổi Chacon | @sec:wmx-chacon |
| $B_n$ | từ của tháp $n$ của phép biến đổi Chacon | @sec:wmx-chacon |
| $G$ | các ánh xạ khả nghịch của $[0, 1)$ bảo toàn $m$ | @sec:wmx-generic |
