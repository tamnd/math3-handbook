---
title: Ghi chú
source: content/F3-set-theory/01-paradoxes-axioms/notes.md
source_hash: "5dbba6ae"
translator: agent
reviewed_by: ""
---

## Lịch sử

Russell gửi nghịch lý của mình cho Frege trong một bức thư tháng Sáu năm 1902. Thư trả lời của Frege thừa nhận rằng nghịch lý làm lung lay nền móng số học của ông. Cả hai bức thư được dịch trong tuyển tập nguồn của van Heijenoort [@vanheijenoort1967]. Tuyển tập này cũng có bức thư năm 1899 của Cantor gửi Dedekind. Ở đó Cantor tách các đa tập “nhất quán”, là các tập, khỏi các đa tập “không nhất quán”, mà các phần tử của chúng không thể gộp lại thành một đối tượng mà không gây mâu thuẫn. Câu trả lời của chính Russell là lý thuyết kiểu năm 1908 [@russell1908], tổ tiên của lý thuyết kiểu của Lean.

Zermelo đưa ra câu trả lời kia. Năm 1904 ông chứng minh rằng mỗi tập đều có thể được sắp thứ tự tốt, với một lời viện dẫn rõ ràng tới tiên đề chọn [@zermelo1904]. Chứng minh bị phê phán, và năm 1908 ông đáp lại bằng một danh sách các tiên đề [@zermelo1908; @kanamori2012]: ngoại diên, các tập sơ cấp, tách, tập lũy thừa, hợp, chọn và vô hạn. Tiên đề tách của ông dùng các tính chất “xác định”, một khái niệm mà ông không làm cho chính xác. Năm 1922 Skolem đề xuất đọc chúng như các công thức của logic bậc nhất, đó là dạng của @def:zfc-separation [@kanamori2012].

Năm 1921 Fraenkel nhận thấy rằng các tiên đề của Zermelo không cho tập $\{Z_0, \mathcal{P}(Z_0), \mathcal{P}(\mathcal{P}(Z_0)), \dots\}$, trong đó $Z_0$ là tập vô hạn của tiên đề vô hạn. Trong bài báo năm 1922 ông đề xuất tiên đề thay thế [@fraenkel1922]. Skolem chỉ ra cùng lỗ hổng đó năm 1922. Kanamori lần lại lịch sử này, và các bức thư giữa Fraenkel và Zermelo, trong bài tổng quan của ông về tiên đề thay thế [@kanamori2012]. @exr:zfc-fraenkel dựng một mô hình của các tiên đề của Zermelo trong đó thiếu tập này.

Năm 1917 Mirimanoff gọi một tập là thông thường khi mỗi lần đi xuống theo $\in$ đều hữu hạn. Ông chứng minh rằng một tập gồm các tập thông thường là thông thường, và kết luận rằng các tập thông thường không tạo thành một tập [@mirimanoff1917] (@exr:zfc-mirimanoff). Ông cũng mô tả cái mà ngày nay ta gọi là phân cấp tích lũy của Chương 10 [@kanamori2012]. Các tiên đề năm 1930 của Zermelo là các tiên đề đầu tiên bao gồm cả tiên đề thay thế lẫn tiên đề chính quy, nên ở đó đã nhận ra được danh sách của ZFC trong @def:zfc-zfc [@zermelo1930; @kanamori2012].

Cách mã hóa các tập hữu hạn di truyền bằng số tự nhiên của Ackermann có từ bài báo năm 1937 của ông về tính phi mâu thuẫn của lý thuyết tập hợp [@ackermann1937].

## Đi tiếp từ đây

Chương 2 dựng cặp có thứ tự, quan hệ, hàm và các số tự nhiên từ các tiên đề của chương này, và chứng minh rằng $\omega$ thỏa nguyên lý quy nạp. Chương 3 đến 5 dùng tiên đề thay thế để dựng các số thứ tự, và Chương 4 biến tiên đề chính quy thành nguyên lý quy nạp theo $\in$. Chương 7 so sánh tiên đề chọn với các dạng tương đương của nó. Chương 10 dựng phân cấp tích lũy $V_\alpha$, mà $\mathrm{HF}$ là tầng $V_\omega$ của nó, và chỉ ra rằng mỗi tập có một hạng. Chương 11 trở lại với `ZFSet` và với lý thuyết kiểu của Lean.

## Sách khác

Cuốn *Naive Set Theory* của P. Halmos [@halmos1960] giới thiệu từng tiên đề một trong các chương đầu, theo một văn phong không hình thức. Cuốn *Elements of Set Theory* của H. Enderton [@enderton1977] trình bày cùng các tiên đề ở mức của chương này. Cuốn *Set Theory* của K. Kunen [@kunen2011] đưa ra các tiên đề như các công thức của logic bậc nhất và đi tiếp tới các mô hình của chúng.
