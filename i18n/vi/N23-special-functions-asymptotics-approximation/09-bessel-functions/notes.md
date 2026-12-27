---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/notes.md
source_hash: "5bdb6e9f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các hàm Bessel có trước Bessel. Năm 1738, Daniel Bernoulli mô tả các dao động của một dây xích nặng. Điều kiện của ông cho các tần số là một chuỗi, và đó là chuỗi của $J_0$ (@exr:bsfn-chain). Leonhard Euler đi đến phương trình Bessel năm 1764, từ màng tròn. Joseph Fourier dùng hàm cấp 0 cho nhiệt trong một hình trụ đặc, trong một cuốn sách năm 1822. Ông lập luận bằng định lý Rolle rằng phương trình cho các tần số có vô hạn nghiệm thực và không có nghiệm nào khác. Một bài báo của Hurwitz năm 1889 làm cho lập luận này chặt chẽ, và cùng bài báo ấy có kết quả của @exr:bsfn-hurwitz [@watson1922, Mục 15.27]. Friedrich Wilhelm Bessel nghiên cứu tích phân @eq:bsfn-fourier năm 1824, cho chuyển động của các hành tinh. Phần còn lại có trong chương đầu tiên của cuốn sách của Watson [@watson1922].

Hermann Hankel công bố bài báo về “các hàm trụ loại một và loại hai” năm 1869 [@hankel1869]. Trong đó ông xây dựng một nghiệm thứ hai cho cấp nguyên bằng giới hạn $\nu \to n$. Hàm của ông không phải là $Y_n$ của ta: lựa chọn của ta là lựa chọn của Weber và Schläfli. Bài báo cũng có các khai triển cho đối số lớn, với cận nói rằng sai số không vượt quá số hạng tiếp theo. Năm 1857, Stokes đã tìm ra rằng các hằng số trong một khai triển như thế có bước nhảy khi acgumen của $z$ quay [@watson1922, Mục 7.22 và 7.3].

James McMahon tính các số hạng đầu tiên cho các không điểm lớn năm 1894 [@mcmahon1894]. Ông dùng các chuỗi phân kỳ của $P$ và $Q$ và không đưa ra chứng minh nào cho một cận sai số. Bài điểm sách thời đó ghi nhận rằng bài báo không nói gì về sự hội tụ.

George Neville Watson xuất bản cuốn chuyên khảo của ông năm 1922 [@watson1922]. Cuốn sách có khoảng 800 trang, kèm các bảng số, và người ta vẫn còn dùng nó.

Nghiên cứu về các không điểm vẫn tiếp tục. Năm 2025, Dimitrov và Lun chứng minh rằng các không điểm dương của đạo hàm cấp $n$ của $J_\nu$ tăng theo $\nu$ với $\nu > n - 1$ [@dimitrovlun2025]. Giả thuyết Pólya và hai bản thảo cuối năm 2026 có trong @sec:bsfn-computing.

## Đi tiếp từ đây

Chương 10 nghiên cứu biến đổi Laplace. Biến đổi của $J_0$ là $1/\sqrt{1 + s^2}$. Chương 11 trình bày biến đổi Hankel, tức là @thm:bsfn-radial-fourier được xem như một phép biến đổi trên nửa đường thẳng.

Khi cấp $n$ và $x$ cùng lớn, @sec:sdpt-examples tìm các số hạng chính bằng các điểm yên ngựa. Một khai triển đúng đều với mọi $x$ dùng hàm Airy, và @prop:bsfn-airy là gợi ý đầu tiên về điều đó.

Trong lý thuyết số, $K_\nu$ là một phần của khai triển Fourier của các hàm trên nửa mặt phẳng trên bất biến dưới một nhóm rời rạc. Trong xác suất, tích phân @eq:bsfn-k-second cho mật độ của tích của các biến ngẫu nhiên.

## Sách khác

Cuốn [@watson1922] có gần như mọi điều được biết vào năm 1922. Chương 11 ở đó có định lý Graf, và Chương 15 có các không điểm. Chương 18 có sự hội tụ từng điểm của các chuỗi trong @sec:bsfn-fourier-bessel. Tài liệu [@andrewsaskeyroy1999, Chương 4] là một con đường ngắn và hiện đại qua chủ đề này. Cuốn [@olver1974] trình bày các khai triển kèm các cận sai số, cả với $z$ phức. Các công thức có trong [@olver2026, Chương 10].

Trong Mathlib [@mathlib2026], hàm $J_\nu(z)$ là `Complex.besselJ`, với mọi $\nu$ và $z$ phức. Ở đó có công thức $J_{-n} = (-1)^n J_n$ (`Complex.besselJ_neg_int`), kết quả rằng hàm này chỉnh hình ở ngoài vết cắt (`Complex.analyticAt_besselJ`) và hệ thức truy hồi mà @exr:bsfn-lean dùng. Tệp ấy liệt kê hàm loại hai, phương trình vi phân, hàm sinh và tích phân Bessel là những việc cần làm. Không có định lý nào khác của chương này ở đó.
