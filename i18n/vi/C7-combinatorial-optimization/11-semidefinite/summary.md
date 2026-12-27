---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/11-semidefinite/summary.md
source_hash: "e5425885"
translator: agent
reviewed_by: ""
---

- Một ma trận nửa xác định dương là một bảng các tích trong, và hạng của nó là số chiều (@prop:sdpr-gram).
- Hãy thay các dấu của một lát cắt bằng các vectơ đơn vị. Giá trị của bài toán quy hoạch là một cận trên cho mỗi lát cắt, và giá trị của mỗi nghiệm chấp nhận được của bài toán đối ngẫu cũng vậy (@prop:sdpr-cut-duality).
- Một mặt phẳng ngẫu nhiên tách hai vectơ đơn vị với xác suất bằng góc chia cho $\pi$ (@lem:sdpr-angle).
- Với các trọng số $w \ge 0$, tính trung bình, mặt phẳng ngẫu nhiên cho ít nhất $\alpha_{\mathrm{GW}} > 0.878$ lần giá trị của bài toán quy hoạch (@thm:sdpr-goemans-williamson). Với các trọng số âm, điều này không đúng.
- Hằng số này đến từ góc 133.56 độ (@prop:sdpr-constant). Không chứng minh nào với bài toán quy hoạch này có thể làm tốt hơn.
- Trị riêng lớn nhất của ma trận Laplace cho cận $\frac{n\lambda}{4}$, và cận này chính xác nếu các phép đối xứng đưa mỗi đỉnh đến mỗi đỉnh khác (@prop:sdpr-eigenvalue-bound), như trong các chu trình (@prop:sdpr-cycle).
- Một câu trả lời có sai số nhỏ có thể sửa được, và việc sửa chỉ làm mất ít giá trị (@prop:sdpr-accuracy). Có một nghiệm tối ưu với hạng dưới $\sqrt{2n}$ (@thm:sdpr-low-rank).
- Với ma trận nửa xác định dương bất kỳ, tỉ số là $\frac2\pi$ (@thm:sdpr-nesterov). Với một vectơ cho “đúng”, hằng số $\alpha_{\mathrm{GW}}$ cũng dùng được cho các mệnh đề tuyển có nhiều nhất hai literal (@thm:sdpr-max-2sat).
- Nếu một đồ thị có một cách tô ba màu, các mặt phẳng ngẫu nhiên tìm được một cách tô với $O(\Delta^{0.631} \log n)$ màu (@thm:sdpr-coloring).
- Các bước theo hàng cho các vectơ, và một phép kiểm tra chính xác các số đối ngẫu cho một cận mà sai số làm tròn không thể làm hỏng (@alg:sdpr-low-rank).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $w_{ij}$, $W$ | trọng số của cạnh $ij$, và tổng mọi trọng số | @sec:sdpr-opening |
| $\delta(U)$, $\operatorname{opt}$ | tập các cạnh có đúng một đầu mút trong $U$, và giá trị tối ưu, ở đây là trọng số lớn nhất của một lát cắt | @sec:sdpr-opening |
| $v_i$, $v_i \cdot v_j$ | vectơ đơn vị của đỉnh $i$, và một tích trong | @sec:sdpr-opening |
| $\operatorname{sdp}(G, w)$ | giá trị của bài toán quy hoạch vectơ | @sec:sdpr-vectors |
| $L$, $d_i$ | ma trận Laplace có trọng số, và bậc có trọng số | @sec:sdpr-vectors |
| $s_i$ | tổng có trọng số của các vectơ của các đỉnh kề với $i$ | @sec:sdpr-vectors |
| $g$ | một vectơ có các tọa độ độc lập với phân phối chuẩn tắc | @sec:sdpr-rounding |
| $\theta_{ij}$ | góc giữa $v_i$ và $v_j$ | @sec:sdpr-rounding |
| $\alpha_{\mathrm{GW}}$, $\theta^*$ | hằng số $0.87856\ldots$, và góc mà tại đó hằng số này đạt được | @sec:sdpr-bound |
