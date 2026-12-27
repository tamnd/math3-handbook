---
title: "Liên kết: các bài toán quy hoạch nửa xác định"
source: content/D14-computational-complexity/12-hardness-of-approximation/10-inap-link-semidefinite.md
source_hash: "96a15433"
translator: agent
reviewed_by: ""
---

Mục này dành cho độc giả của C4 Tối ưu. Không mục nào khác của cuốn sách này phụ thuộc vào mục này.

## Bài toán đối ngẫu cho một cận của lát cắt {#sec:inap-link-dual-bound link=C4}

Trong @ex:inap-five-cycle, ta đã chứng minh rằng không cách chọn vectơ nào tốt hơn $4.5225$. Một chứng minh như vậy tồn tại với mọi đồ thị, và nó xuất phát từ bài toán đối ngẫu (@def:ipm-sdp). Gọi $L$ là ma trận đối xứng với
$$
x^{\mathsf{T}} L x = \sum_{ij \in E} w_{ij} (x_i - x_j)^2 \qquad \text{với mọi } x \in \mathbb{R}^n .
$$
Với các vectơ đơn vị $v_1, \dots, v_n$ và ma trận $X_{ij} = \langle v_i, v_j \rangle$, giá trị của @eq:inap-vector-program là $\frac14 \langle L, X \rangle$. Vậy bài toán quy hoạch này và bài toán đối ngẫu của nó là
$$
\text{cực đại hóa } \tfrac14 \langle L, X \rangle, \ X_{ii} = 1, \ X \succeq 0, \qquad \text{cực tiểu hóa } \sum_{i=1}^n y_i, \ \operatorname{diag}(y) - \tfrac14 L \succeq 0 .
$$
Từ một $y$ chấp nhận được, ta có ngay một cận của mọi lát cắt. Với các dấu $x_i$, lát cắt có trọng số $\frac14 x^{\mathsf{T}} L x \leq \sum_i y_i x_i^2 = \sum_i y_i$. Đây là phần thứ nhất của @thm:ipm-sdp-duality. Với phần thứ hai, ta cần các điểm chấp nhận được ngặt: lấy $X = I$ và một $y$ có các phần tử lớn bằng nhau. Vậy cả hai bài toán đều có nghiệm, và giá trị của chúng bằng nhau.

Nếu $\lambda$ là trị riêng lớn nhất của $L$, thì $y_i = \lambda/4$ chấp nhận được. Vậy
$$
\mathrm{maxcut}(G) \leq \mathrm{sdp}(G) \leq \frac{n \lambda}{4} .
$$ {#eq:inap-eigenvalue-bound}
Với chu trình có năm đỉnh, cận này đạt được. Với các đồ thị khác, các phần tử của $y$ tốt nhất có thể khác nhau.

Đối với mục tiêu của chương này, bài toán đối ngẫu còn có một công dụng thứ hai. Một thuật toán đưa ra một lát cắt cùng với một $y$ chấp nhận được sẽ cho một *chứng minh* rằng câu trả lời của thuật toán là tốt. Không ai phải tin vào các bit ngẫu nhiên: hãy tính trọng số của lát cắt, kiểm tra rằng $\operatorname{diag}(y) - \frac14 L$ nửa xác định dương, rồi chia. Nếu $w(E) > 0$, thì theo @thm:inap-goemans-williamson và đối ngẫu mạnh, có một lát cắt và một $y$ với thương ít nhất là $0.878$.

C4 giải các bài toán quy hoạch như vậy bằng các phương pháp điểm trong, và Mục 9.7 của tập đó có hàm chắn $-\log \det X$ cho nón các ma trận nửa xác định dương. Phương pháp ellipsoid, cơ sở của @eq:inap-accuracy, là con đường cũ hơn dẫn tới một cận thời gian theo độ dài của đầu vào.

::: check chk:inap-link-semidefinite
1. Tính $L$ và trị riêng lớn nhất của ma trận này đối với một tam giác có các trọng số $1$. Khi đó @eq:inap-eigenvalue-bound cho cận nào?
2. Với một đồ thị có một cạnh và một đỉnh thứ ba không có cạnh, tìm một $y$ chấp nhận được có tổng $1$. So sánh với $n\lambda/4$.
:::
