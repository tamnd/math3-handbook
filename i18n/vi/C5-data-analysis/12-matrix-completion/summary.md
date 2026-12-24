---
title: "Tóm tắt"
source: content/C5-data-analysis/12-matrix-completion/summary.md
source_hash: "108e5f12"
translator: agent
reviewed_by: ""
---

- Hoàn thiện ma trận tìm các phần tử bị ẩn của một ma trận gần một ma trận hạng thấp. Trên các chữ số với một nửa số điểm ảnh bị ẩn, nó hạ sai số trên các phần tử bị ẩn từ 0.555 của các trung bình cột xuống 0.406 (@sec:mcp-opening).
- Chuẩn hạt nhân là tổng các giá trị kỳ dị. Nó là chuẩn đối ngẫu của chuẩn phổ (@eq:mcp-dual) và là bao lồi của hạng trên quả cầu đơn vị của chuẩn phổ (@prop:mcp-fazel). Các dưới gradient của nó tại $U_r \Sigma_r V_r^{\mathsf T}$ là $U_r V_r^{\mathsf T} + W$ với $W$ trực giao với cả hai không gian và $\lVert W \rVert_2 \le 1$ (@thm:mcp-subdifferential). Nó là giá trị nhỏ nhất của $\frac12 (\lVert U \rVert_F^2 + \lVert V \rVert_F^2)$ trên các phân tích $Z = U V^{\mathsf T}$ (@thm:mcp-variational).
- Ngưỡng hóa giá trị kỳ dị $\mathcal{D}_\lambda$ là toán tử gần kề của $\lambda \lVert \cdot \rVert_*$ (@thm:mcp-svt). Ngưỡng cứng giải bài toán với hạng (@sec:mcp-svt).
- Một ma trận có khối lượng tập trung ở ít phần tử, hoặc một mặt nạ có một hàng rỗng, thì không thể hoàn thiện được (@prop:mcp-unrecoverable). Với các ma trận phi kết hợp, cỡ $r (n_1 + n_2) \log^2 n_2$ mẫu ngẫu nhiên đều là đủ cho phép cực tiểu hóa chuẩn hạt nhân (@thm:mcp-recovery).
- Soft-impute điền các phần tử bị ẩn rồi ngưỡng hóa. Nó làm giảm hàm mục tiêu có phạt ở mỗi bước và mỗi điểm giới hạn của dãy lặp là một điểm cực tiểu của hàm đó (@thm:mcp-soft-impute, @alg:mcp-soft-impute).
- Bình phương tối thiểu luân phiên trên $U V^{\mathsf T}$ giải một hồi quy ridge cho mỗi hàng (@prop:mcp-als-ridge). Nó làm giảm hàm mục tiêu của mình, hàm này không bao giờ nhỏ hơn hàm mục tiêu lồi và có cùng giá trị nhỏ nhất khi $k$ đủ lớn (@thm:mcp-als-descent).
- Truy đuổi thành phần chính tách một ma trận thành một phần hạng thấp và một phần thưa (@prop:mcp-rpca).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert A \rVert_*$ | chuẩn hạt nhân của $A$ | @sec:mcp-nuclear |
| $\langle A, B \rangle$ | tích trong $\operatorname{tr}(A^{\mathsf T} B)$ của các ma trận | @sec:mcp-nuclear |
| $\mathcal{D}_\lambda(A)$ | ngưỡng hóa giá trị kỳ dị của $A$ tại $\lambda$ | @sec:mcp-svt |
| $H_\tau(A)$ | ngưỡng cứng của $A$ tại $\tau$ | @sec:mcp-svt |
| $\Omega$ | tập các vị trí quan sát được | @sec:mcp-problem |
| $P_\Omega$ | toán tử lấy mẫu | @sec:mcp-problem |
| $\mu(\mathcal{U})$ | độ kết hợp của một không gian con | @sec:mcp-problem |
| $f(Z)$ | hàm mục tiêu có phạt của soft-impute | @sec:mcp-soft-impute |
| $F(U, V)$ | hàm mục tiêu của bình phương tối thiểu luân phiên | @sec:mcp-als |
