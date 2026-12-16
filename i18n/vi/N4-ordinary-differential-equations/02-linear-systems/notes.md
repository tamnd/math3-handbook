---
title: Ghi chú
source: content/N4-ordinary-differential-equations/02-linear-systems/notes.md
source_hash: "b6130f2f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leonhard Euler đã giải các phương trình tuyến tính cấp bất kỳ có hệ số hằng và vế phải bằng không trong một bài báo in năm 1743 [@euler1743]. Ông đưa bài toán về các nghiệm của một phương trình đại số, phương trình đặc trưng của @sec:lsys-order-n.

Michael Deakin lần theo phép biến đổi Laplace từ Euler, người năm 1737 đã tìm nghiệm của các phương trình vi phân dưới dạng tích phân, tới Gustav Doetsch, trong công trình của ông phép biến đổi có được dáng vẻ hiện đại [@deakin1981; @deakin1982]. Pierre-Simon Laplace xây dựng cuốn Théorie analytique des probabilités năm 1812 của mình trên các hàm sinh, và các phép biến đổi loại này xuất hiện ở đó như công cụ của xác suất [@laplace1812]. Trong một bài báo sau, Deakin chỉ ra rằng phép biến đổi của @def:lsys-laplace được Harry Bateman dùng lần đầu dưới dạng hiện đại năm 1910, và Doetsch hệ thống hóa nó trong những năm 1920. Trong những năm đó, các kỹ sư vẫn giải các bài toán giá trị ban đầu của họ bằng phép tính toán tử của Oliver Heaviside, và phép biến đổi chỉ thay thế nó về sau [@deakin1992].

E. J. Putzer công bố phương pháp của mình năm 1966, với tiêu đề “Avoiding the Jordan canonical form in the discussion of linear systems with constant coefficients” [@putzer1966]. Tiêu đề nêu mục đích của @prop:lsys-putzer: một công thức cho $e^{tA}$ chỉ cần các trị riêng và định lý Cayley-Hamilton.

Cleve Moler và Charles Van Loan viết một bài tổng quan về các cách tính hàm mũ của một ma trận năm 1978, và trở lại với nó hai mươi lăm năm sau [@molervanloan2003]. Chuỗi, các phương pháp dùng vectơ riêng và dạng Jordan đều thất bại với một số ma trận, như @exr:lsys-dubious cho thấy với chuỗi. Kết luận của họ nghiêng về phương pháp co giãn và bình phương với xấp xỉ Padé.

## Đi tiếp từ đây

Chương 3 chứng minh sự tồn tại và duy nhất cho các hệ phi tuyến bằng phép lặp Picard, mà @exr:lsys-picard-series là trường hợp tuyến tính. Chương 5 xét các hệ tuyến tính hệ số biến thiên, nơi @pit:lsys-variable-coefficients cho thấy hàm mũ không còn dùng được và ma trận cơ bản cùng định thức Wronski thế chỗ nó. Chương 7 giải các bài toán giá trị biên bằng hàm Green, chúng làm cho các điều kiện biên điều mà đáp ứng xung làm cho các giá trị ban đầu. Chương 9 tuyến tính hóa một hệ phi tuyến tại một điểm cân bằng, và khi đó sự phân loại của @thm:lsys-classification mô tả chân dung gần điểm cân bằng, với các loại không nằm trên biên. Chương 10 nghiên cứu tính ổn định bằng hàm Lyapunov, và các hệ tuyến tính ổn định của @sec:lsys-planar cho các ví dụ đầu tiên của nó. C1 tính $e^{tA}$ trong số dấu phẩy động. N9 xem phương trình nhiệt như một hệ tuyến tính vô hạn chiều, được giải bằng một hàm mũ của toán tử Laplace.

## Sách khác

[@hirsch2013, Chapters 2 to 6] phát triển các hệ tuyến tính phẳng, chân dung pha của chúng và mặt phẳng vết-định thức, rồi đến các chiều cao hơn với dạng Jordan. [@teschl2012, Chapter 3] trình bày hàm mũ ma trận, các hệ ôtônôm tuyến tính và các phương trình cấp $n$, cùng với dạng Jordan. [@molervanloan2003] so sánh các thuật toán tính $e^{tA}$. Trong Mathlib, hàm mũ của một ma trận là `NormedSpace.exp`. Các sự kiện dùng trong chương là `Matrix.exp_diagonal`, `Matrix.exp_blockDiagonal`, `Matrix.exp_add_of_commute` và `hasDerivAt_exp_smul_const`, đạo hàm của $t \mapsto e^{tA}$. Tích của một ma trận và một vectơ là `Matrix.mulVec`. Mathlib không có sự phân loại các hệ phẳng, không có công thức Putzer và không có phép biến đổi Laplace của các hàm trên $[0, \infty)$ [@mathlib2026].
