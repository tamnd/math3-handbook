---
title: Ghi chú
source: content/P1-probability/07-joint-distributions/notes.md
source_hash: "7aed6d36"
translator: agent
reviewed_by: ""
---

## Lịch sử

Joseph Bertrand đặt bài toán dây cung của ông gần phần đầu cuốn sách về xác suất của ông năm 1889 [@bertrand1889]. Với ông, ba câu trả lời cho thấy “một dây cung ngẫu nhiên” không có nghĩa chừng nào cách chọn nó chưa được cho. Bài toán trở thành lời cảnh báo kinh điển về cụm từ “ngẫu nhiên” đối với các tập vô hạn. Năm 1973, Edwin Jaynes lập luận rằng một bài toán vật lý, chẳng hạn những cọng rơm ném lên một đường tròn, xác định câu trả lời $\frac12$ nhờ tính bất biến của nó đối với các phép quay, các phép đổi tỉ lệ và các dịch chuyển nhỏ [@jaynes1973].

Năm 1853, Irénée-Jules Bienaymé chứng minh rằng phương sai của tổng các sai số độc lập bằng tổng các phương sai của chúng [@bienayme1853]. Ông dùng kết quả này để chặn sai số của một giá trị trung bình, như trong @ex:jd-sample-mean.

Năm 1886, Francis Galton nghiên cứu chiều cao của cha mẹ và con cái [@galton1886]. Ông thấy các đường mức hình elip trong bảng đồng thời và hiện tượng hồi quy về trung bình của con cái.

Augustin-Louis Cauchy chứng minh bất đẳng thức của ông cho các tổng năm 1821, và Hermann Amandus Schwarz chứng minh một dạng cho tích phân năm 1888 [@steele2004, Chapter 1]. Chứng minh của @thm:cauchy-schwarz-expectation bằng một tam thức bậc hai theo $t$ đi theo cách của Schwarz.

George Box và Mervin Muller công bố phương pháp tạo số ngẫu nhiên có phân phối chuẩn của họ năm 1958 [@boxmuller1958]. Phương pháp này biến dạng cực của cặp chuẩn (@sec:jd-change-of-variables) thành một thuật toán.

## Đi tiếp từ đây

Chương 8 lấy điều kiện một biến theo biến kia. Mật độ có điều kiện của $Y$ khi biết $X = x$ là $f_{X,Y}(x, y) / f_X(x)$, và với phân phối chuẩn hai chiều nó là phân phối chuẩn với trung bình $\rho x$. Đây là đường hồi quy của Galton. Chương 9 cho một chứng minh thứ hai cho các tổng của @sec:jd-sums: hàm sinh của tổng các biến độc lập là tích các hàm sinh của chúng. Chương 10 dùng @thm:variance-of-sum cho luật yếu số lớn, và Chương 11 chứng tỏ rằng tổng của nhiều biến độc lập gần như có phân phối chuẩn. N2, Chương 11 chứng minh phép đổi biến trong mặt phẳng mà @sec:jd-change-of-variables sử dụng.

## Đọc thêm

William Feller (1968) trình bày phân phối đồng thời của các biến rời rạc, các tổng và hiệp phương sai với nhiều ví dụ [@feller1968]. Geoffrey Grimmett và David Stirzaker (2020) trình bày mật độ đồng thời, phép đổi biến và phân phối chuẩn hai chiều [@grimmett2020]. Joseph Blitzstein và Jessica Hwang (2019) giải thích các phân phối đồng thời và phân phối chuẩn nhiều chiều bằng những câu chuyện [@blitzstein2019]. Patrick Billingsley (1995) xây dựng độ đo tích và tính độc lập từ lý thuyết độ đo [@billingsley1995].

## Lean

Mathlib viết tính độc lập của hai biến ngẫu nhiên là `ProbabilityTheory.IndepFun X Y μ`, với ký hiệu `X ⟂ᵢ[μ] Y`. Tích các kỳ vọng là `ProbabilityTheory.IndepFun.integral_mul_eq_mul_integral`. Hiệp phương sai là `ProbabilityTheory.covariance X Y μ`, với ký hiệu `cov[X, Y; μ]`. Khi đó `ProbabilityTheory.IndepFun.covariance_eq_zero` là phần 4 của @prop:jd-covariance-rules, và `ProbabilityTheory.IndepFun.variance_add` là @thm:variance-of-sum cho hai biến. Phân phối của tổng các biến độc lập là tích chập của các độ đo `MeasureTheory.Measure.conv`, và `ProbabilityTheory.gaussianReal_conv_gaussianReal` là @ex:jd-normal-sum.
