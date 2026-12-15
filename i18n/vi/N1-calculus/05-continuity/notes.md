---
title: Ghi chú
source: content/N1-calculus/05-continuity/notes.md
source_hash: "9d239761"
translator: agent
reviewed_by: ""
---

## Lịch sử

Augustin-Louis Cauchy định nghĩa hàm liên tục trong cuốn Cours d'analyse năm 1821: một số gia vô cùng bé của biến luôn cho một số gia vô cùng bé của hàm [@bradley2009]. Bốn năm trước đó, Bernard Bolzano đã đưa ra một định nghĩa gần như vậy, trong bài báo năm 1817 về định lý giá trị trung gian. Ông không dùng đại lượng vô cùng bé nào: hiệu $f(x + \omega) - f(x)$ có thể làm nhỏ hơn mọi đại lượng cho trước bằng cách lấy $\omega$ đủ nhỏ [@russ1980]. Bài báo là một phần trong nỗ lực của ông nhằm giải phóng giải tích khỏi hình học và khỏi các đại lượng vô cùng bé [@oconnor2005b], nhưng trong một thời gian dài ít người đọc nó.

Dạng với $\varepsilon$ và $\delta$ mà chương này dùng trở thành chuẩn mực qua các bài giảng của Karl Weierstrass ở Berlin. Giáo trình Nhập môn giải tích của ông năm 1859 đến 1860 là lần đầu ông trình bày các cơ sở, và các chuẩn mực chặt chẽ của ông đã định hình ngành giải tích về sau [@oconnor1998w].

Hàm bằng 1 tại các số hữu tỉ và bằng 0 tại các số vô tỉ mang tên Lejeune Dirichlet. Ông đưa ra hàm này trong công trình về chuỗi Fourier, làm ví dụ về một hàm không có tích phân. Năm 1837, Dirichlet cũng đề xuất định nghĩa hiện đại của hàm số, như một quy tắc cho một giá trị $y$ duy nhất với mỗi $x$ [@oconnor2000l]. Ví dụ của ông cho thấy một hàm theo nghĩa này có thể khác xa một công thức đến mức nào.

Hàm $T$ của @sec:cont-gallery mang tên Carl Johannes Thomae (1840 đến 1921) [@oconnor2006t], người mô tả nó năm 1875. Vito Volterra, khi còn là sinh viên ở Pisa, công bố năm 1881 một bài báo về các hàm gián đoạn từng điểm [@oconnor2013v]. Bài báo chứa kết quả của @exr:cont-thomae-volterra: không có hàm nào liên tục đúng tại các số hữu tỉ. Một cách trình bày bằng ngôn ngữ hiện đại có trong [@abbott2015, Section 4.6].

## Đi tiếp từ đây

Chương 6 chứng minh tính liên tục trên một khoảng đóng cho ta điều gì: định lý giá trị trung gian, định lý giá trị lớn nhất nhỏ nhất và tính liên tục đều. Chương 7 định nghĩa đạo hàm là giới hạn của tỉ sai phân $(f(x) - f(a))/(x - a)$ khi $x \to a$, một giới hạn đúng loại của @def:function-limit, tại một điểm mà thương không xác định. Ở đó @ex:cont-x-sin trở lại: $x \sin(1/x)$ không có đạo hàm tại 0, còn $x^2 \sin(1/x)$ thì có. Chương 10 chỉ ra rằng hàm Thomae có tích phân Riemann, còn hàm Dirichlet thì không. Chương 14 hỏi khi nào giới hạn của các hàm liên tục là hàm liên tục, và Chương 16 chứng minh $\exp$, $\ln$, $\sin$ và $\cos$ liên tục.

## Sách khác

Abbott [@abbott2015, Chapter 4] trình bày giới hạn của hàm số và tính liên tục với cùng tiêu chuẩn dãy, và kết thúc chương bằng một đề tài về các tập điểm gián đoạn của hàm số. Rudin [@rudin1976, Chapter 4] làm việc trong không gian metric ngay từ đầu, nên các định nghĩa của chương này xuất hiện ở đó dưới dạng tổng quát hơn; đó là một bước tiếp theo tốt sau cuốn sách này.
