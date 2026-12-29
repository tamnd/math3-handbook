---
title: "Ghi chú"
source: content/C17-convex-analysis/03-subdifferentials/notes.md
source_hash: "171a64bb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1965, Brøndsted và Rockafellar công bố một bài báo với nhan đề "On the subdifferentiability of convex functions" [@brondstedrockafellar1965]. Năm 1966, Rockafellar cho biết các dưới gradient xấp xỉ $\partial_\varepsilon f(x)$ bắt nguồn từ bài báo đó [@rockafellar1966]. Ông phát biểu lại bổ đề của bài báo trên một không gian Banach: từ $x^* \in \partial_\varepsilon f(x)$ và $\lambda > 0$, bổ đề cho một cặp $(\bar x, \bar x^*)$ với $\bar x^* \in \partial f(\bar x)$, $\|x - \bar x\| \le \lambda$ và $\|x^* - \bar x^*\| \le \varepsilon/\lambda$. Với $\lambda = \sqrt{\varepsilon}$, đây là @thm:cvsd-brondsted-rockafellar.

Cũng trong bài báo năm 1966 đó, Rockafellar đặc trưng các dưới vi phân [@rockafellar1966]. Một quan hệ nằm trong dưới vi phân của một hàm lồi chính thường khi và chỉ khi nó đơn điệu tuần hoàn. Trên một không gian Banach, dưới vi phân của các hàm lồi chính thường nửa liên tục dưới chính là các quan hệ đơn điệu tuần hoàn cực đại. Dưới vi phân xác định hàm sai khác một hằng số cộng. Với hai phát biểu sau này, chứng minh năm 1966 có một lỗ hổng, và Rockafellar đưa ra một chứng minh đầy đủ vào năm 1970 [@rockafellar1970b]. Ông nhận xét rằng trong một chiều, mỗi quan hệ đơn điệu đều đơn điệu tuần hoàn, và điều này không còn đúng trong $\mathbb{R}^n$ với $n > 1$.

Asplund mở đầu bài báo năm 1968 của mình bằng sự kiện rằng một hàm lồi liên tục của một biến thực khả vi ngoài một tập đếm được [@asplund1968]. Ông gọi một không gian Banach là không gian khả vi mạnh (strong differentiability space) khi mỗi hàm lồi liên tục có đạo hàm Fréchet trên một tập con $G_\delta$ trù mật của miền liên tục của nó. Khi thay đạo hàm Fréchet bằng đạo hàm Gâteaux, ông gọi nó là không gian khả vi yếu (weak differentiability space). Lớp thứ nhất nay mang tên ông, như trong @def:cvsd-asplund-space. Định lý 1 của ông nói rằng mỗi không gian Banach có không gian đối ngẫu khả li là một không gian khả vi mạnh. Asplund gọi định lý của Mazur về tính trơn là kết quả đầu tiên thuộc loại này [@mazur1933], và ông hiểu nó là phát biểu rằng mỗi không gian Banach khả li là một không gian khả vi yếu. Theo lời kể của ông, Phelps đã chứng tỏ rằng $\ell^1$ không phải là một không gian khả vi mạnh. @ex:cvsd-ell-one cho thấy điều này bằng chuẩn.

Năm 1974, Ekeland công bố một bài báo dài 30 trang với nhan đề "On the variational principle" [@ekeland1974]. Năm 1993, Hiriart-Urruty và Phelps công bố một bài báo với nhan đề "Subdifferential calculus using $\epsilon$-subdifferentials" [@hiriarturrutyphelps1993].

## Đi tiếp từ đây

Chương 4 tìm các nghiệm đối ngẫu dưới dạng dưới gradient của một hàm giá trị, và viết các cặp tối ưu của đối ngẫu Fenchel-Rockafellar bằng dưới vi phân. Chương 5 chứng minh trên một không gian Hilbert rằng $\partial f$ đơn điệu cực đại. Ở đó, toán tử gần kề là giải thức của $\partial f$. Chương 6 định nghĩa dưới vi phân cho các hàm không lồi, cùng với một quy tắc tổng và một nguyên lý cực trị. Trong $\mathbb{R}^n$, C4 định nghĩa dưới gradient trong @def:cvxf-subgradient, và Chương 10 của cuốn đó xây dựng các phương pháp gần kề dựa trên chúng.

## Sách khác

Bài báo 19 trang của Yost là một bài nhập môn về các không gian Asplund, và Định lý 6 của nó liệt kê bảy điều kiện tương đương [@yost1993]. Tập bài giảng của Phelps trình bày các hàm lồi, các toán tử đơn điệu và tính khả vi trên các không gian Banach [@phelps1993]. Zălinescu trình bày giải tích lồi trong các không gian vectơ tổng quát [@zalinescu2002]. Borwein và Vanderwerff tập hợp các cách dựng, các đặc trưng và các phản ví dụ cho các hàm lồi, với nhiều ví dụ trong các không gian Banach [@borweinvanderwerff2010].
