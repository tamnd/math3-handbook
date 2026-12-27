---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/03-summability/notes.md
source_hash: "12ee8d81"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong thế kỷ mười tám, Leonhard Euler dùng các chuỗi phân kỳ một cách tự do. Ông gán cho $1 - 1 + 1 - \cdots$ giá trị $\frac12$, ông tìm ra các giá trị của $1 - 2^m + 3^m - \cdots$ và từ đó nhận ra phương trình hàm của hàm zeta, và ông gắn một con số cho $1 - 1! + 2! - 3! + \cdots$ theo nhiều cách. Ý tưởng của ông là một chuỗi sinh ra từ một biểu thức, và giá trị của biểu thức chính là tổng. Hardy kể lại câu chuyện này và giải thích một định nghĩa hiện đại bao quát được những phép tính nào trong số đó [@hardy1949].

Trong thế kỷ mười chín, sau công trình của Abel và Cauchy, người ta hầu như tránh dùng các chuỗi phân kỳ. Các định nghĩa đã đưa chúng trở lại. Năm 1882, Otto Hölder lặp lại phép lấy trung bình của các tổng riêng và so sánh giới hạn của chúng với giới hạn Abel [@holder1882a]. Năm 1890, Ernesto Cesàro đưa vào các trung bình cấp cao hơn cho tích của hai chuỗi [@cesaro1890]. @exr:smby-cauchy-product là trường hợp đầu tiên của định lý của ông. Năm 1899, Émile Borel công bố một công trình dài về các phương pháp của mình [@borel1899].

Lý thuyết tổng quát với các ma trận bắt đầu từ Otto Toeplitz, người đã đặc trưng các ma trận tam giác chính quy năm 1911 [@toeplitz1911]. Louis Silverman viết một cuốn sách về những định nghĩa như vậy năm 1913 [@silverman1913], và ngày nay định lý mang cả hai tên. Hugo Steinhaus chỉ ra năm 1911 rằng không ma trận chính quy nào lấy được tổng của tất cả các dãy gồm các số không và số một [@steinhaus1911]. Các trung bình của @sec:smby-norlund mang tên Niels Erik Nörlund, nhưng Georgy Voronoi đã định nghĩa chúng trước ông [@woronoi1932]. Stanisław Mazur và Władysław Orlicz nghiên cứu xem một ma trận có thể lấy được tổng của những dãy nào. Hai ông nêu các kết quả chính mà không có chứng minh năm 1933, và công bố các chứng minh năm 1954 [@mazurorlicz1954].

## Đi tiếp từ đây

Chương 4 đi theo chiều ngược lại: chương đó tìm những điều kiện để một chuỗi khả tổng hội tụ, và chứng minh định lý số nguyên tố bằng một định lý như vậy. Chương 5 trở lại với $\sum (-1)^n n! \, x^n$ và với phương pháp Borel theo nghĩa rộng hơn, trong đó chuỗi này là khai triển tiệm cận của một hàm. Các hàm cắt trơn của @sec:smby-cutoff trở lại trong Chương 11 cùng với biến đổi Mellin, và trong chương đó mỗi số hạng của khai triển ứng với một cực điểm.

Trong vật lý, người ta gán một phần hữu hạn cho những tổng như $1 + 2 + 3 + \cdots$ bằng một hàm cắt hoặc bằng hàm zeta. @thm:smby-smooth-cutoff cho biết vì sao hai phần hữu hạn này trùng nhau, và cũng cho thấy rằng một số hạng chứa $N^2$ đã bị bỏ đi.

## Sách khác

Cuốn [@hardy1949] là cuốn sách kinh điển về chủ đề này, trình bày mọi phương pháp của chương này và nhiều phương pháp khác. Tài liệu [@knopp1990, Chương 8 và 13] là một phần nhập môn dễ hơn, với nhiều ví dụ về biến đổi Euler. Tài liệu [@korevaar2004, Chương 1] giới thiệu các phương pháp Cesàro, Abel và Lambert cùng với các định lý Tauber đầu tiên.

Mathlib [@mathlib2026] có định lý giới hạn Abel, dưới tên `Real.tendsto_tsum_powerSeries_nhdsWithin_lt` cho chuỗi thực và dưới tên `Complex.tendsto_tsum_powerSeries_nhdsWithin_stolzSet` cho chuỗi phức trong một hình quạt tại 1. Định lý `Filter.Tendsto.cesaro` nói rằng các trung bình của một dãy hội tụ giữ nguyên giới hạn của dãy. Định lý Banach-Steinhaus là `banach_steinhaus`. Mathlib không có phương pháp khả tổng nào cho chuỗi phân kỳ, nên không có định lý Silverman-Toeplitz, không có các cấp Cesàro và không có các phương pháp Borel, Euler và Nörlund.
