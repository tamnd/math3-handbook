---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/notes.md
source_hash: "164965cd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Việc nghiên cứu cả một độ đo qua các đa thức trực giao của độ đo đó bắt nguồn từ các liên phân số. Thomas Joannes Stieltjes đã viết một luận văn dài về chúng vào năm 1894 [@stieltjes1894]. Ông đặt vấn đề tìm một phân bố khối lượng dương trên nửa đường thẳng $(0, \infty)$ có các mômen mọi bậc cho trước, và ông gọi câu hỏi này là bài toán mômen. Ông thấy rằng có hai trường hợp. Trong trường hợp xác định, có một nghiệm, và trong trường hợp không xác định, có vô hạn nghiệm. Các số trong liên phân số của ông quyết định trường hợp nào xảy ra. Trong các mục số 55 và số 56 của luận văn, ông đưa ra các mật độ tường minh có một tham số tự do và có các mômen không phụ thuộc tham số đó. Các hàm trọng của @prop:opol-stieltjes có nguồn gốc ở đó. Để viết một tổng các khối lượng điểm và một mật độ theo cùng một cách, ông đã đưa vào tích phân mà ngày nay mang tên ông.

Tên của các đa thức cổ điển có trước lý thuyết chung của chúng. Pafnuty Chebyshev đã tìm ra các đa thức $T_n$ vào năm 1854 từ một câu hỏi về máy hơi nước [@chebyshev1854]. Chuỗi song tuyến tính của @thm:opol-mehler có trong một bài báo của Mehler năm 1866 [@mehler1866]. Đối với @thm:opol-mehler-heine, nguồn thường được dẫn là bài báo năm 1868 của ông về điện tích của một vật thể nằm giữa hai chỏm cầu [@mehler1868]. Ta không tìm được nguồn đã kiểm chứng nào cho các bài báo đầu tiên của Legendre, Christoffel và Favard về các chủ đề của chương này, nên ta không nêu năm của chúng.

Thuật toán dựa trên @prop:opol-golub-welsch được Gene Golub và John Welsch công bố vào năm 1969 [@golubwelsch1969].

Hai kết quả của thế kỷ này dùng các công cụ trên. Năm 2009, Doron Lubinsky đã so sánh các nhân $K_n$ của các độ đo khác nhau trên $[-1, 1]$ [@lubinsky2009]. Ở gần một điểm mà tại đó mật độ dương và liên tục, nhân của một lớp lớn các độ đo, khi đổi thang theo khoảng cách giữa các không điểm, có cùng giới hạn như đối với hàm trọng Legendre. Năm 2011, Percy Deift, Alexander Its và Igor Krasovsky đã tìm ra dáng điệu tiệm cận của các định thức của mômen đối với các hàm trọng có điểm kỳ dị [@deiftitskrasovsky2011]. Họ làm việc với các đa thức trực giao trên đường tròn đơn vị.

## Đi tiếp từ đây

Chương 9 khai triển một sóng phẳng theo các đa thức Legendre, và các hệ số là các hàm Bessel. Chương 10 dùng @lem:opol-selection cho các hàm đơn điệu trên $[0, \infty)$. Chương 12 dùng các không điểm của các đa thức Chebyshev $U_n$ làm nút, và Chương 13 chặn đạo hàm của một đa thức trên một khoảng bằng giá trị $T_n'(1)$.

Ma trận Jacobi là một dạng rời rạc của một toán tử vi phân cấp hai. Nếu ta xem ma trận vô hạn gồm mọi hàng là một toán tử thì độ đo là độ đo phổ của toán tử này. Khi đó bài toán mômen xác định khi và chỉ khi toán tử này chỉ có một mở rộng tự liên hợp. Bài báo của Barry Simon trình bày toàn bộ bài toán theo cách này [@simon1998].

Các ma trận ngẫu nhiên là nơi thứ hai mà nhân $K_n$ xuất hiện. Lấy một ma trận Hermite cỡ $n \times n$ có các phần tử thuộc đường chéo và phía trên đường chéo là các số ngẫu nhiên Gauss độc lập với phương sai thích hợp, thực nếu thuộc đường chéo và phức nếu ở phía trên đường chéo. Mật độ của các trị riêng của ma trận này chứa bình phương của một định thức Vandermonde. Vì vậy nhân $K_n$ của hàm trọng Hermite cho mọi tương quan của các trị riêng, và công thức Christoffel-Darboux cho giới hạn của các tương quan khi $n$ lớn.

Hai chương khác của bộ sách này đã gặp các đa thức này với những công cụ khác. N8 dùng các hàm Hermite làm hàm riêng của biến đổi Fourier, và N4 tìm ra các đa thức Legendre từ một phương trình vi phân.

## Sách khác

Cuốn [@szego1939] là cuốn sách kinh điển, và các Chương 3 đến 8 của cuốn này có nội dung của chương này với nhiều chi tiết hơn về các không điểm và về bậc lớn. Cuốn [@andrewsaskeyroy1999] trình bày các đa thức trực giao trong Chương 5 và các họ cổ điển trong Chương 6, với hàm siêu bội là công cụ chính. Cuốn [@gautschi2004] nói về tính toán: làm thế nào để tìm hệ thức truy hồi từ một độ đo, và mất bao nhiêu độ chính xác trong quá trình đó. Cuốn [@golubmeurant2010] dùng các quy tắc Gauss để chặn các phần tử của các hàm của ma trận. Về xấp xỉ và cầu phương trong thực hành, [@trefethen2019] là một cuốn sách tốt để đọc tiếp. Các công thức của mọi họ có trong Chương 18 của [@olver2026].

Trong Mathlib [@mathlib2026], `Polynomial.hermite` là họ đa thức đối với hàm trọng $e^{-x^2/2}$ với hệ số đầu bằng 1, và `Polynomial.hermite_eq_deriv_gaussian` là công thức Rodrigues của họ này. Các đa thức Legendre trên $[0, 1]$ là `Polynomial.shiftedLegendre`. Các đa thức Chebyshev có một định lý về tính trực giao đối với hàm trọng của chúng, `Polynomial.Chebyshev.integral_eval_T_real_mul_eval_T_real_measureT_of_ne`. Mathlib không có đa thức trực giao của một độ đo tổng quát, không có quy tắc Gauss và không có định lý Favard. Lời giải của @exr:opol-lean chứng minh rằng một hệ thức truy hồi ba số hạng cho các đa thức có bậc đúng như mong đợi.
