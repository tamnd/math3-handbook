---
title: "Các chữ số qua hai con số"
source: content/C5-data-analysis/03-pca/01-eym-opening.md
source_hash: "f57ab2e6"
translator: agent
reviewed_by: ""
---

Dữ liệu của chương này lấy từ bộ chữ số quang học của E. Alpaydin và C. Kaynak [@alpaydin1998]. Mỗi hàng trong 1797 hàng là một ảnh 8 nhân 8 điểm ảnh của một chữ số viết tay, với một mức xám từ 0 đến 16 ở mỗi điểm ảnh. Mỗi chữ số trong mười chữ số có từ 174 đến 183 ảnh. Vậy ma trận dữ liệu là $X \in \mathbb{R}^{1797 \times 64}$, và mỗi hàng đi kèm một nhãn từ 0 đến 9. Ba điểm ảnh ở mép bằng 0 trong mọi ảnh.

Câu hỏi là thế này. Ta có thể vẽ 1797 ảnh thành các điểm trong mặt phẳng sao cho mười chữ số tách rời nhau không? Một điểm trong mặt phẳng có hai tọa độ, nên ta phải thay 64 con số bằng 2. Hai con số đó cần giữ lại càng nhiều độ phân tán của các ảnh càng tốt.

## Nhắc lại các thành phần chính

A1 Chương 14 đã trả lời câu hỏi này cho dữ liệu nói chung. Ta nhắc lại các kết quả của nó theo ký hiệu của tập này. Ma trận dữ liệu $X$ có cỡ $n \times p$, với các hàng $x_1^{\mathsf T}, \dots, x_n^{\mathsf T}$ và trung bình $\bar x$. Dữ liệu đã quy tâm $X_c$ có các hàng $(x_i - \bar x)^{\mathsf T}$, và ma trận hiệp phương sai mẫu là $S = X_c^{\mathsf T} X_c / (n - 1)$. A1 viết $N \times d$ cho cỡ và $\mathbf{w}_j$ cho các hướng; ở đây chúng là $n \times p$ và $v_j$.

Giả sử $S$ có các trị riêng $\lambda_1 \ge \dots \ge \lambda_p \ge 0$ và các vectơ riêng trực chuẩn $v_1, \dots, v_p$. Phương sai của dữ liệu theo một vectơ đơn vị $v$ là $v^{\mathsf T} S v$. Theo @thm:pca-variance nó lớn nhất tại $v = v_1$, với giá trị $\lambda_1$. Trong các vectơ đơn vị vuông góc với $v_1, \dots, v_{k-1}$, nó lớn nhất tại $v_k$, với giá trị $\lambda_k$. Vectơ $v_k$ là [[principal-direction|hướng chính]] thứ $k$, và điểm của hàng $i$ trên hướng đó là $z_{ik} = (x_i - \bar x)^{\mathsf T} v_k$ (@def:principal-score).

Hai kết quả nữa của A1 hoàn tất bức tranh. Theo @thm:pca-svd các hướng là các vectơ kỳ dị phải của $X_c$, và $\lambda_k = \sigma_k^2 / (n - 1)$ với các giá trị kỳ dị $\sigma_k$ của $X_c$. Theo @thm:best-subspace bao tuyến tính của $v_1, \dots, v_k$ là không gian con số chiều $k$ gần các hàng đã quy tâm nhất theo tổng bình phương khoảng cách. Khi đó tổng bình phương khoảng cách là $(n - 1)(\lambda_{k+1} + \dots + \lambda_p)$.

## Các chữ số trong mặt phẳng

Với các chữ số, phương sai toàn phần là $\operatorname{tr} S = 1202.15$, nên phương sai trung bình của một điểm ảnh là $18.78$. Sáu trị riêng lớn nhất là 179.01, 163.72, 141.79, 101.10, 69.51 và 59.11. Thành phần thứ nhất giữ tỉ lệ $179.01 / 1202.15 = 14.89$ phần trăm phương sai, và thành phần thứ hai giữ 13.62 phần trăm. Ba điểm ảnh luôn bằng 0 cho ba cột không của $X_c$. Thật ra $X_c$ có hạng 61, nên $\lambda_{62} = \lambda_{63} = \lambda_{64} = 0$.

@fig:eym-opening vẽ mỗi ảnh tại các điểm $(z_{i1}, z_{i2})$ của nó. Hai điểm này giữ 28.51 phần trăm phương sai, vậy mà phần lớn các chữ số vẫn tạo thành đám riêng của mình. Các chữ số không nằm ở phía dưới, với điểm trung bình $(2.0, -21.1)$, và các chữ số bốn nằm bên phải, với $(22.3, 0.6)$. Các chữ số một và bảy chia nhau phía trên, và các chữ số ba nằm bên trái. Các chữ số năm và tám rơi vào giữa và chồng lên các láng giềng của chúng.

Một phép thử đơn giản đo mức tách rời của các đám. Với mỗi chữ số, lấy trung bình các điểm của các ảnh của nó. Rồi gọi một ảnh là đúng khi nó nằm gần trung bình của chữ số của chính nó nhất. Trên hai điểm của @fig:eym-opening, 61.77 phần trăm số ảnh là đúng. Trên 13 điểm đầu tiên tỉ lệ này là 89.26 phần trăm, và trên cả 64 tọa độ là 90.48 phần trăm.

Vậy hai con số không tách được mọi chữ số, nhưng 13 con số làm gần tốt bằng 64. Các chữ số nằm gần một không gian con có số chiều thấp, và phần còn lại của chương làm cho điều này chính xác. @sec:eym-choose giải thích con số 13 đến từ đâu. @sec:eym-milestone chứng minh rằng không có không gian con số chiều 13 nào làm tốt hơn theo bất kỳ nghĩa hợp lý nào.

::: check chk:eym-opening
1. Ba điểm ảnh bằng 0 trong mọi ảnh. Vì sao $S$ có ít nhất ba trị riêng bằng 0, và các vectơ riêng tương ứng là gì?
2. Mọi mức xám được nhân với 2. Điều gì xảy ra với các trị riêng của $S$, với các hướng chính và với các tỉ lệ phương sai?
3. Hai hướng trực chuẩn có thể giữ nhiều hơn 28.51 phần trăm phương sai của các chữ số không? Kết quả nào của A1 trả lời câu hỏi này?
:::
