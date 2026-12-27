---
title: "Liên kết: từ nhân đến toán tử"
source: content/N24-integral-equations/02-fredholm-determinant/10-fdet-link-n12.md
source_hash: "fcf4473b"
translator: agent
reviewed_by: ""
---

Mục này nối các định thức với các toán tử của N7 và N12. Các phần sau không dựa vào mục này.

## Các lớp toán tử {#sec:fdet-link-schatten link=N12}

N7 có các giá trị kỳ dị $s_n(T)$ của một toán tử compact (@def:cst-singular-values), và N12 phân loại các toán tử compact theo các tổng $\sum_n s_n(T)^p$. Các toán tử có tổng hữu hạn tạo thành lớp $\mathcal{S}_p$ (@def:trid-schatten). Hai trong số các lớp này có mặt trong chương này. Lớp $\mathcal{S}_2$ là lớp các toán tử Hilbert-Schmidt, trên đó $\det_2$ được xác định. Lớp $\mathcal{S}_1$ là lớp vết, trên đó $\det(I + T)$ được xác định. @sec:fdet-trace-class chỉ ra rằng $\mathcal{S}_1$ là tập các tích $AB$ với $A, B \in \mathcal{S}_2$. Đây là một trường hợp của một bất đẳng thức kiểu Hölder cho các toán tử (@thm:trid-holder). Với một toán tử trong $\mathcal{S}_p$ với $p > 2$ nguyên, người ta lấy thêm các số hạng từ lôgarit và dùng các thừa số $(1 - z) \exp \big( z + \frac{z^2}{2} + \dots + \frac{z^{p-1}}{p-1} \big)$. Đây là các thừa số $E_{p-1}(z)$ của N5.

Một nhân liên tục cho một toán tử trong $\mathcal{S}_2$, và nói chung không thuộc lớp nào nhỏ hơn. Vậy định thức Fredholm cũng tồn tại với những toán tử không thuộc $\mathcal{S}_1$. Nhân cho đường chéo mà toán tử không có.

Định lý Lidskii (@thm:fdet-lidskii) nói rằng với $T \in \mathcal{S}_1$, vết tính từ đường chéo là tổng của các trị riêng. N12 phát biểu định lý này trong @thm:trid-lidskii và chứng minh nó cho các toán tử chuẩn tắc, khi có thể dùng định lý phổ. Chứng minh thông thường cho mọi $T \in \mathcal{S}_1$ dùng định thức: $\det(I + zT)$ là một hàm nguyên của $z$, các không điểm của nó là các số $-\frac{1}{\mu_j}$, và nó tăng chậm đến mức tích trong phân tích Hadamard không có thừa số mũ. Đây là phương pháp của @thm:fdet-trace-formula, với một toán tử thay cho một nhân.
