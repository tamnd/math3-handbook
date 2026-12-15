---
title: Ghi chú
source: content/N2-multivariable-calculus/06-higher-derivatives/notes.md
source_hash: "6fc9bf91"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler và Clairaut đã dùng đẳng thức $f_{xy} = f_{yx}$ vào khoảng năm 1740, trong các công trình của họ về họ đường cong và về dạng vi phân. Các lập luận của họ, và nhiều lập luận về sau, mặc nhiên coi việc đổi thứ tự hai giới hạn là được phép, mà đó lại là phần khó của @thm:schwarz. Hermann Amandus Schwarz năm 1873 đưa ra một chứng minh với một giả thiết tường minh, tính liên tục của một đạo hàm riêng hỗn hợp [@schwarz1873]. Trong giáo trình giải tích của Genocchi năm 1884, do Giuseppe Peano biên tập với nhiều bổ sung, Peano đã chỉ ra bằng một ví dụ kiểu như @ex:hder-peano-counterexample rằng cần phải có một giả thiết nào đó [@genocchi1884].

Laplace đã dùng phương trình $\Delta u = 0$ cho thế hấp dẫn vào những năm 1780. Gauss đặt nền móng cho lý thuyết về các thế như vậy trong một công trình năm 1840 [@gauss1840]. Ông chứng minh rằng thế bằng trung bình các giá trị của nó trên mỗi mặt cầu trong một miền không có khối lượng, và rằng nó không có cực đại và không có cực tiểu ở đó. Đây là tính chất giá trị trung bình của @exr:hder-mean-value-property và nguyên lý cực đại của @exr:hder-maximum-principle. Tên gọi "hàm điều hòa" xuất hiện muộn hơn, trong thế kỷ mười chín.

Ký hiệu đa chỉ số trở nên phổ biến trong thế kỷ hai mươi, cùng với lý thuyết phương trình đạo hàm riêng. Nó biến công thức Taylor $n$ biến thành công thức một biến với $\alpha$ thay cho $k$.

## Đi tiếp từ đây

Chương 7 dùng công thức Taylor cấp hai để phân loại các điểm tới hạn: tại một điểm có $\nabla f = \mathbf{0}$, trong phần lớn các trường hợp ma trận Hesse quyết định đó là cực tiểu, cực đại hay điểm yên ngựa, như trong @fig:hder-hessian-shapes. Chương 8 cần các ánh xạ thuộc lớp $C^1$ và $C^k$ cho định lý hàm ngược và định lý hàm ẩn. Toán tử Laplace trở lại trong Chương 15 với định lý Gauss, cho $\int \Delta u = \int \nabla u \cdot \mathbf{n}$, và trong các tập về phương trình vi phân với phương trình truyền nhiệt, phương trình sóng và phương trình Laplace. Công thức năm điểm là khởi đầu của các phương pháp số cho các phương trình này.

## Sách khác

[@spivak1965, Chapter 2] chứng minh tính đối xứng của các đạo hàm cấp hai bằng sai phân kép, như ở đây. [@rudin1976, Chapter 9] phát biểu định lý Schwarz với các giả thiết yếu hơn và đưa ra công thức Taylor cho các ánh xạ thuộc lớp $C^k$. [@hubbard2015, Chapter 3] trình bày các đa thức Taylor nhiều biến bằng đa chỉ số với nhiều ví dụ. [@axler2001] là một nhập môn ngắn và dễ đọc về hàm điều hòa, với tính chất giá trị trung bình và nguyên lý cực đại ngay từ đầu. [@evans2010, Chapter 2] chứng minh các kết quả tương tự cho phương trình Laplace trong $\mathbb{R}^n$ như một phần của một giáo trình về phương trình đạo hàm riêng.
