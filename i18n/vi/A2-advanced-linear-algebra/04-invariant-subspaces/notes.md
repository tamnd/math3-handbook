---
title: Ghi chú
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/notes.md
source_hash: "ade216d8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hermann Grassmann xây dựng các đại lượng nhiều chiều từ những mảnh độc lập vào năm 1844 [@grassmann1844]. Ngôn ngữ của ông khó đọc, và tổng trực tiếp chỉ trở thành một công cụ chuẩn cùng với các không gian vectơ trừu tượng của thế kỷ hai mươi.

Issai Schur chứng minh vào năm 1909 rằng mọi ma trận vuông phức đều đồng dạng với một ma trận tam giác qua một ma trận unita [@schur1909]. Chứng minh của ông chính là phép hạ bậc của @sec:inv-triangularization: một vectơ riêng trước, rồi cùng bước đó trên phần còn lại. Schur dùng dạng tam giác để so sánh tổng các bình phương $|\lambda_j|^2$ của các trị riêng với tổng các bình phương của các phần tử. Paul Halmos viết lý thuyết của chương này bằng ngôn ngữ toán tử, không dùng ma trận, với các phép chiếu và các không gian con bất biến [@halmos1958].

Trên một không gian vô hạn chiều, một toán tử không nhất thiết có không gian con bất biến nào khác ngoài $\{0\}$ và toàn bộ không gian, ngay cả khi ta chỉ đòi hỏi các không gian con đóng. Per Enflo đã xây dựng một toán tử như vậy trên một không gian Banach; công trình được hoàn thành trong thập niên 1970 và được in năm 1987 [@enflo1987]. Câu hỏi liệu mỗi toán tử bị chặn trên một không gian Hilbert phức tách được, vô hạn chiều có một không gian con bất biến đóng khác hai không gian này hay không là bài toán không gian con bất biến. Bài toán này còn mở cho đến năm 2026. Một bản thảo của năm đó xây dựng một toán tử bị chặn trên không gian $\ell^2$ các dãy số phức có tổng bình phương môđun hữu hạn mà các không gian con bất biến đóng duy nhất là $\{0\}$ và $\ell^2$, nên câu trả lời là không. Bản thảo có kèm một chứng minh hình thức trong Lean [@claude2026isp]. Terence Tao giải thích làm thế nào có thể đi đến cách xây dựng này [@tao2026isp]. Cả hai văn bản đều chưa được bình duyệt khi chương này được viết.

## Đi tiếp từ đây

Chương 5 đưa vào đa thức tối tiểu và tách một không gian thành các không gian con bất biến theo các nhân tử của một đa thức, với các phép chiếu là đa thức của $T$. Chương 6 làm mịn dạng tam giác của @thm:inv-triangularization thành dạng Jordan, và Chương 7 xây dựng dạng chính tắc hữu tỉ từ các không gian con cyclic của @prop:inv-smallest-invariant. Chương 9 thêm một tích trong: cơ sở tam giác có thể chọn trực chuẩn, và các toán tử chuẩn tắc giao hoán có một cơ sở trực chuẩn chung gồm các vectơ riêng. Trong phương trình vi phân, một không gian con bất biến của ma trận $A$ trong $x' = Ax$ là một tập các điểm xuất phát mà nghiệm của chúng ở lại trong đó, và các không gian con ổn định và không ổn định thuộc loại này. Các chương trình tính trị riêng dùng phép hạ bậc: khi đã tìm được một trị riêng, chúng tiếp tục với một ma trận nhỏ hơn.

## Sách khác

[@axler2024, Chapters 1 and 5] trình bày tổng trực tiếp, không gian con bất biến, ma trận tam giác trên và các toán tử giao hoán mà không dùng định thức. [@roman2008, Chapter 1] cho tổng trực tiếp trong và tổng trực tiếp ngoài với một họ không gian con bất kỳ. [@hoffmankunze1971, Chapter 6] chứng minh định lý tam giác hóa và tam giác hóa đồng thời qua đa thức tối tiểu và các phép chiếu. [@hornjohnson2013, Chapter 2] xuất phát từ phép tam giác hóa unita của Schur và rút ra nhiều hệ quả cho ma trận. [@treil2026, Chapter 6] có miễn phí trên mạng và chứng minh dạng tam giác với một cơ sở trực chuẩn.
