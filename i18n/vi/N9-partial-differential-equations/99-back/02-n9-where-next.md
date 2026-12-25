---
title: Đi tiếp từ đây
source: content/N9-partial-differential-equations/99-back/02-n9-where-next.md
source_hash: "6c21b49c"
translator: agent
reviewed_by: ""
---

Giờ đây bạn giải được phương trình Laplace, phương trình truyền nhiệt và phương trình sóng trên toàn không gian và trên các miền có biên. Bạn chứng minh được tính duy nhất bằng nguyên lý cực đại và bằng năng lượng, và bạn biết những ví dụ mà ở đó sự tồn tại hay tính duy nhất không còn đúng. Bạn đi theo được các đường đặc trưng cho đến khi nghiệm bị vỡ, rồi kéo dài nó với các điểm gãy hoặc các sóng xung kích. Bạn đã gặp các trị riêng của một mặt trống, và một nghiệm cơ bản cho mọi phương trình tuyến tính hệ số hằng. Những kỹ năng này mở ra nhiều con đường.

## N11 Phương trình eliptic

Mục 7.5 đã dùng không gian năng lượng của một tập mở bị chặn, và Mục 8.3 đã tìm cực tiểu của một năng lượng trong không gian đó. N11 gọi không gian này là một không gian Sobolev và xây dựng lý thuyết của những không gian như vậy. Sau đó sách giải các phương trình có hệ số thay đổi từ điểm này sang điểm khác: trước hết tìm một nghiệm yếu, rồi chứng minh rằng nghiệm yếu đó trơn. Bổ đề Weyl ở Mục 3.7 là ví dụ đầu tiên của bước thứ hai này. Cột mốc của N11 là định lý De Giorgi, Nash và Moser: một nghiệm như vậy liên tục Hölder ngay cả khi các hệ số chỉ bị chặn và đo được.

## N22 Phương trình tiến hóa

Mục 7.6 đã viết nghiệm của phương trình truyền nhiệt dưới dạng $e^{t\Delta}g$. N22 cho $e^{tA}$ một ý nghĩa với nhiều toán tử $A$, nhờ định lý Hille-Yosida, và xem các phương trình phi tuyến như một nhiễu động của các phương trình tuyến tính. Sách cũng nghiên cứu các hệ phương trình, nơi các sóng xung kích của Chương 10 khó hơn nhiều. Cột mốc của N22 là định lý Leray nói rằng hệ phương trình Navier-Stokes trong $\mathbb{R}^3$ có một nghiệm yếu toàn cục với mỗi vận tốc ban đầu có năng lượng hữu hạn. Sách cần N11 và N13 Giải tích điều hòa.

## N17 Phép tính biến phân

Nguyên lý Dirichlet ở Mục 8.2 đã tìm một hàm điều hòa như cực tiểu của một tích phân. Công thức Hopf-Lax ở Mục 9.7 cũng là một cực tiểu. N17 nghiên cứu những cực tiểu như vậy một cách tổng quát và chứng minh rằng các hàm cực tiểu hóa của các tích phân lồi chính quy là trơn. Sách cũng trở lại phương trình Hamilton-Jacobi. Ở đó sách định nghĩa nghiệm nhớt, loại nghiệm chọn ra nghiệm đúng cả khi hàm Hamilton không lồi. Sách cần N11 và C8 Cơ học cổ điển.

## N13 Giải tích điều hòa

Mục 4.1 đã giải $-\Delta u = f$ bằng thế vị Newton. Nếu $f$ thuộc $L^p$, các đạo hàm cấp hai của $u$ có thuộc $L^p$ không? Với $1 < p < \infty$ câu trả lời là có, và cột mốc của N13, định lý Calderón-Zygmund, chứng minh điều đó. N13 chỉ cần N8, nên bạn có thể đọc nó ngay bây giờ.

## C15 Thuyết tương đối rộng

Các phương trình Einstein là một hệ phương trình sóng phi tuyến. Hình nón ở Mục 8.5, mà bên ngoài nó không cảm nhận được tín hiệu nào, trở thành nón ánh sáng của một không-thời gian cong. Cột mốc của C15 là định lý Choquet-Bruhat nói rằng bài toán giá trị ban đầu cho các phương trình này là đặt chỉnh. Sách còn cần G8 Hình học Riemann.

## C23 Toán sinh học

Mục 2.6 đã theo dõi một quần thể có cấu trúc tuổi, và Chương 5 theo dõi sự khuếch tán của nhiệt. C23 cho một quần thể vừa tăng trưởng vừa lan rộng cùng lúc. Cột mốc của C23 là tốc độ nhỏ nhất $2\sqrt{rD}$ của một sóng lan truyền, trong đó $r$ là tốc độ tăng trưởng và $D$ là hệ số khuếch tán. Sách còn cần N10 Hệ động lực và P4 Quá trình ngẫu nhiên.

## C18 Cơ học môi trường liên tục và trường

Chương 1 đã rút ra các phương trình mẫu từ các định luật cân bằng. C18 làm điều đó cho chất rắn, chất lưu và trường điện từ, và chứng minh các định lý đầu tiên cho từng loại. Sách gặp các sóng xung kích của Chương 10 trong chất khí và trong vật đàn hồi. Sách cũng nghiên cứu các biên tự do, chẳng hạn mép của khối băng đang tan. Sách cần N11 và C8.

## Song song với cuốn sách này

Bốn cuốn sách mà cuốn sách này không dựa vào gặp nó trong các mục Liên kết. C8 Cơ học cổ điển dùng phương trình liên tục của Mục 2.5 cho thể tích trong không gian pha, và dùng phương trình Hamilton-Jacobi cho chuyển động của các hạt. P4 Quá trình ngẫu nhiên giải bài toán Dirichlet bằng một đường đi ngẫu nhiên. Nghiệm tại $x$ là trung bình của giá trị biên tại điểm mà một chuyển động Brown xuất phát từ $x$ rời khỏi miền. Nhân nhiệt là mật độ của cùng chuyển động đó. C1 Giải tích số giải các hệ tuyến tính lớn của Mục 3.9. Cuốn cuối cùng là N11.

## Các sách khác

Bốn cuốn sách bao quát phần lớn nội dung của cuốn sách này, mỗi cuốn có thứ tự và phong cách riêng.

- L. C. Evans, *Partial Differential Equations*, là giáo trình chuẩn cho bậc sau đại học. Bốn chương đầu của sách nói về các chủ đề của cuốn sách này, và phần còn lại đi tiếp tới không gian Sobolev và các phương trình phi tuyến.
- F. John, *Partial Differential Equations*, ngắn hơn và gần với các công thức cổ điển, với các chương viết cẩn thận về phương trình sóng.
- W. A. Strauss, *Partial Differential Equations: An Introduction*, đòi hỏi ít kiến thức chuẩn bị hơn và có nhiều bài toán từ vật lý.
- G. B. Folland, *Introduction to Partial Differential Equations*, dùng biến đổi Fourier ngay từ đầu, và hợp với người đọc đã học N8.

Hãy đọc lại các ghi chép của bạn với một câu hỏi trong đầu. Với mỗi định lý, nó nói về loại phương trình nào, và nó có sai với các loại khác không? Nguyên lý cực đại sai với phương trình sóng, và tốc độ hữu hạn sai với phương trình truyền nhiệt. Người đọc giải thích được hai thất bại này là đã hiểu cuốn sách.
