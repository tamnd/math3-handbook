---
title: Ghi chú
source: content/A17-matrix-analysis/04-schur-horn/notes.md
source_hash: "b63f5002"
translator: agent
reviewed_by: ""
---

## Lịch sử

Issai Schur [@schur1923] chứng minh năm 1923 rằng đường chéo của một dạng Hermite là một trung bình của các trị riêng của nó với các trọng số ngẫu nhiên kép. Ông áp dụng điều này cho các định thức, như trong @exr:shor-hadamard. Alfred Horn [@horn1954] chứng minh định lý đảo năm 1954, với các ma trận trực giao thực, và ông liên hệ nó với đường chéo của các ma trận quay. Hai kết quả này cùng nhau được gọi là định lý Schur-Horn.

V. B. Lidskii phát biểu định lý của @sec:shor-lidskii năm 1950, trong một ghi chú ngắn trên tạp chí Doklady của Viện Hàn lâm Khoa học Liên Xô. Một bản dịch tiếng Anh xuất hiện năm 1953 dưới dạng một báo cáo của National Bureau of Standards [@lidskii1953]. Helmut Wielandt [@wielandt1955] chứng minh nguyên lý minimax của ông năm 1955, và nguyên lý này cho chứng minh thứ hai của @sec:shor-lidskii. Chi-Kwong Li và Roy Mathias [@limathias1999] trình bày định lý của Lidskii, Mirsky và Wielandt ở dạng cộng và dạng nhân. Chứng minh thứ nhất của @sec:shor-lidskii mang tên của họ.

## Đi tiếp từ đây

Chương 5 dùng @thm:shor-lidskii cho ma trận $\begin{pmatrix} 0 & A \\ A^* & 0 \end{pmatrix}$ cỡ $2n$, và nhờ đó thu được các bất đẳng thức của Mirsky cho các giá trị kỳ dị. Chương 10 trở lại với @prop:shor-two và với ví dụ có $n = 4$ của @sec:shor-missing, và chương đó chứng minh các bất đẳng thức của Horn mà ví dụ này cần. Ngoài tập sách này, G16 giải thích định lý Schur-Horn bằng ánh xạ moment của một tác động nhóm, và P8 dùng entropy của một ma trận.

## Sách khác

Bhatia [@bhatia1997, Chapters II and III] chứng minh các định lý của Schur, Lidskii và Wielandt bằng tính trội. Marshall, Olkin và Arnold [@marshallolkinarnold2011, Chapter 9] tập hợp nhiều bất đẳng thức cho đường chéo và các trị riêng. Horn và Johnson [@hornjohnson2013] trình bày định lý của Schur và Horn và các ứng dụng của nó cho các bất đẳng thức ma trận.
