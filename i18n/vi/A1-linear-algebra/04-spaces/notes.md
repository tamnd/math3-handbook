---
title: Ghi chú
source: content/A1-linear-algebra/04-spaces/notes.md
source_hash: "34cde006"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hermann Grassmann đã làm việc với tổng và bội của các đại lượng trừu tượng từ những năm 1840, nhưng sách của ông khó đọc và có ít người đọc. Giuseppe Peano đọc chúng, và năm 1888 ông đưa ra danh sách tiên đề đầu tiên cho cái mà ông gọi là một hệ tuyến tính [@peano2000]. Hệ tuyến tính là một tập hợp có phép cộng và phép nhân với số thực tuân theo các quy tắc của @def:vector-space. Ông nêu các hàm số trên một tập hợp và các đa thức làm ví dụ, như @sec:examples. Trong nhiều thập kỷ, ít nhà toán học dùng các tiên đề của Peano. Salvatore Pincherle dùng chúng vào khoảng năm 1900 cho các không gian hàm, rồi Hermann Weyl năm 1918 và Stefan Banach năm 1922 đưa chúng vào ngôn ngữ chuẩn. Gregory Moore lần theo con đường chậm chạp này, từ Peano đến định nghĩa trong các giáo trình [@moore1995].

Các trường khác trường số thực ra đời từ đại số và lý thuyết số ở thế kỷ mười chín, còn trường hữu hạn $\mathbb{F}_2$ đi vào kỹ thuật cùng với máy tính. Năm 1950, Richard Hamming ở Bell Laboratories mệt mỏi với một chiếc máy tính rơ-le cứ dừng công việc mỗi khi gặp lỗi vào cuối tuần. Ông thiết kế mã ở @sec:other-fields, với các bit kiểm tra ở các vị trí 1, 2 và 4 để hội chứng ghi ra vị trí của lỗi trong hệ cơ số hai [@hamming1950]. Ngày nay các mã loại này vẫn bảo vệ bộ nhớ của máy tính.

## Đi tiếp từ đây

Chương 5 hỏi một không gian con cần bao nhiêu vectơ để có một hệ sinh. Câu trả lời, số chiều, cho biết kích thước của các không gian con trong chương này: một đường thẳng có số chiều 1, không gian null của $A$ có số chiều $n - \operatorname{rank} A$, và $\dim(U + W) = \dim U + \dim W - \dim(U \cap W)$. Chương 6 biến không gian cột và không gian null của một ma trận thành ảnh và hạt nhân của một ánh xạ tuyến tính giữa hai không gian vectơ bất kỳ. Chương 10 bổ sung độ dài và góc cho không gian vectơ, những thứ mà các tiên đề của chương này cố ý bỏ qua. Các không gian vectơ trên $\mathbb{C}$ sẽ trở lại cùng với các trị riêng ở Chương 8. Tập A2 xét không gian vectơ trên một trường bất kỳ, với không gian thương, không gian đối ngẫu và cơ sở vô hạn.

## Sách khác

[@axler2024, Chapter 1] định nghĩa không gian vectơ trên $\mathbb{R}$ và trên $\mathbb{C}$ cùng một lúc, và trình bày cẩn thận tổng và tổng trực tiếp của nhiều không gian con. [@hefferon2020, Chapter Two] đưa ra nhiều ví dụ về không gian và không gian con, và quay lại các dãy của @exr:fibonacci-space trong một chủ đề về hệ thức truy hồi tuyến tính. [@strang2023, Chapter 3] chỉ làm việc với $\mathbb{R}^n$ và đặt không gian cột và không gian null lên hàng đầu, làm trung tâm của môn học. [@roman2008, Chapter 1] làm việc trên một trường bất kỳ ngay từ đầu, dành cho người đọc muốn lý thuyết tổng quát.
