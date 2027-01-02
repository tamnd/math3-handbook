---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/summary.md
source_hash: "c0bbcd9c"
translator: agent
reviewed_by: ""
---

- Một xâu ngẫu nhiên đều gồm $N$ bit có một mã độ dài nhỏ hơn $N - c$ với xác suất nhỏ hơn $2^{-c}$, với mọi cách mã hóa đơn ánh (@lem:alll-incompressible).
- Thủ tục Fix của Moser sửa một mệnh đề tuyển sai rồi sửa các mệnh đề tuyển ở gần nó. Một lần gọi có trả về giữ đúng mọi mệnh đề tuyển đang đúng (@alg:alll-fix, @prop:alll-fix-invariant).
- Nếu mỗi mệnh đề tuyển của một công thức $k$-CNF có chung biến với nhiều nhất $2^{k-3} - 1$ mệnh đề tuyển khác, thì Fix thực hiện $T$ lần gọi với $\mathbb{P}(T \ge t) < 2^{m - t}$, nên $\mathbb{E}\,T < m + 1$ (@thm:alll-entropy-compression). Bản ghi của một lần chạy dài cùng các giá trị cuối cùng tạo thành một mã ngắn của các bit ngẫu nhiên.
- Các số $q_I$ của Shearer cho cận $\mathbb{P}(\text{không biến cố nào}) \ge q_\emptyset$ khi mọi $q_I \ge 0$ (@thm:alll-shearer). Dưới cùng điều kiện đó và $q_\emptyset > 0$, tính trung bình, thuật toán lấy mẫu lại thực hiện không quá $\sum_i q_i/q_\emptyset$ lần lấy mẫu lại (@thm:alll-kolipaka-szegedy).
- Một thể hiện là cực biên khi hai biến cố có chung một biến không bao giờ cùng xảy ra (@def:alll-extremal). Khi đó tập các biến cố xảy ra là một tập độc lập, và nó bằng $I$ với xác suất $q_I$.
- Trên một thể hiện cực biên, lấy mẫu loại bỏ từng phần rút lại các biến của mọi biến cố đang xảy ra. Đây là một thuật toán Las Vegas, và đầu ra của nó có phân phối $\mu(\,\cdot \mid \text{không biến cố nào xảy ra})$ (@alg:alll-prs, @thm:alll-prs-extremal).
- Số biến cố được lấy mẫu lại trung bình đúng bằng $\sum_i q_i/q_\emptyset$ (@thm:alll-prs-time).
- Các đỉnh hút của một định hướng ngẫu nhiên tạo thành một thể hiện cực biên (@prop:alll-sink-free-extremal). Bóc đỉnh hút trả về một định hướng không có đỉnh hút phân phối đều, và tính trung bình nó lấy mẫu lại $Z_1/Z_0$ đỉnh hút (@alg:alll-sink-popping, @cor:alll-sink-free).
- Phép bóc chu trình của Wilson là lấy mẫu loại bỏ từng phần trên các biến cố “các mũi tên khép lại chu trình $C$”. Điều này cho một chứng minh thứ hai rằng cây của nó phân phối đều (@prop:alll-wilson-prs).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma[C]$ | danh sách, hoặc tập, gồm một biến cố hay một tập biến cố cùng với các láng giềng của nó trong một đồ thị phụ thuộc, như $\Gamma[i]$ hay $\Gamma[I]$ | @sec:alll-entropy |
| $\operatorname{code}(r)$ | từ mã của một xâu các bit ngẫu nhiên theo một cách mã hóa | @sec:alll-entropy |
| $q_I$ | tổng đan dấu của Shearer cho một tập $I$ các biến cố, với $q_\emptyset$ cho tập rỗng | @sec:alll-beyond |
| $p_c$ | ngưỡng $(d-1)^{d-1}/d^d$ ứng với bậc lớn nhất $d$ | @sec:alll-beyond |
| $\operatorname{occ}(\sigma)$ | tập các biến cố xảy ra tại một phép gán $\sigma$ | @sec:alll-prs |
| $Z_0$, $Z_1$ | số định hướng không có đỉnh hút và số định hướng có đúng một đỉnh hút | @sec:alll-sink-free |
