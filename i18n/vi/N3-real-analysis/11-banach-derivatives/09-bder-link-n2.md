---
title: 'Liên hệ: đạo hàm trong R^n'
source: content/N3-real-analysis/11-banach-derivatives/09-bder-link-n2.md
source_hash: "b548e1a7"
translator: agent
reviewed_by: ""
---

Mục này phát biểu lại các kết quả của chương cho các ánh xạ giữa các không gian $\mathbb{R}^n$, nơi N2 đã chứng minh chúng trước. Các chương sau không phụ thuộc vào mục này.

## Ma trận Jacobi và định lý hàm ngược trong R^n {#sec:bder-jacobian link=N2}

N2 định nghĩa [[total-derivative|đạo hàm toàn phần]] của một ánh xạ $f \colon U \to \mathbb{R}^m$ với $U \subseteq \mathbb{R}^n$ mở (@def:total-derivative), chứng minh rằng nó duy nhất (@thm:total-derivative-unique), và biểu diễn nó bằng [[jacobian-matrix|ma trận Jacobi]] của các đạo hàm riêng (@def:jacobian-matrix, @thm:jacobian-represents-derivative). Mỗi ánh xạ tuyến tính của $\mathbb{R}^n$ là bị chặn và mọi chuẩn là tương đương, nên đạo hàm toàn phần là đạo hàm Fréchet của @def:bder-frechet với mọi cách chọn chuẩn. [[directional-derivative|Đạo hàm theo hướng]] của N2 (@def:directional-derivative) là đạo hàm theo hướng của @sec:bder-gateaux. Trong $\mathbb{R}^n$ một đạo hàm Gâteaux là một ánh xạ tuyến tính cho bởi các đạo hàm riêng. Hàm của @prop:bder-gateaux-not-frechet có một đạo hàm như vậy, nhưng nó không có đạo hàm toàn phần.

N2 gọi một ánh xạ có các đạo hàm riêng liên tục là một [[class-c1-rn|ánh xạ khả vi liên tục]] (@def:class-c1-rn), và chứng minh rằng nó khả vi (@thm:c1-implies-differentiable). Trong $\mathbb{R}^n$ chuẩn toán tử của một ma trận tương đương với max của các phần tử của nó, nên lớp này là lớp của @def:bder-c1. Quy tắc dây chuyền (@thm:chain-rule-rn) là dạng ma trận của @thm:bder-chain-rule. Bất đẳng thức giá trị trung bình (@thm:mean-value-inequality) và phép thử đạo hàm bằng không (@prop:zero-derivative-constant-rn) là các trường hợp $X = \mathbb{R}^n$ của @thm:bder-mean-value và @prop:bder-zero-derivative.

N2 chứng minh định lý hàm ngược (@thm:inverse-function) bằng nguyên lý ánh xạ co trong $\mathbb{R}^n$ (@thm:contraction-rn), và tìm hằng số co từ một cận của đạo hàm (@prop:inv-derivative-contraction). Chứng minh của @thm:bder-inverse-function là cùng chứng minh đó với $\mathbb{R}^n$ được thay bằng một không gian Banach. Có hai điểm thay đổi. Đạo hàm phải có nghịch đảo bị chặn, điều tự động đúng với một ma trận khả nghịch. Và tính mở của tập các toán tử khả nghịch đến từ chuỗi Neumann, vì không có định thức để dùng. Một ánh xạ $C^1$ có nghịch đảo địa phương $C^1$ là một vi phôi địa phương theo nghĩa của N2 (@def:local-diffeomorphism). Định lý hàm ẩn (@thm:implicit-function) và phương pháp Newton trong $\mathbb{R}^n$ (@thm:newton-rn) là các trường hợp hữu hạn chiều của @thm:bder-implicit-function và @thm:bder-newton.
