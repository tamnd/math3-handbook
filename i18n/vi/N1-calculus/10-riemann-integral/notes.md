---
title: Ghi chú
source: content/N1-calculus/10-riemann-integral/notes.md
source_hash: "d3ed4ade"
translator: agent
reviewed_by: ""
---

## Lịch sử

Archimedes tìm diện tích của một hình viên phân parabol vào thế kỷ thứ ba trước Công nguyên. Ông lấp đầy hình viên phân bằng các tam giác, và bằng một lập luận phản chứng kép, ông chỉ ra rằng diện tích không lớn hơn và cũng không nhỏ hơn bốn phần ba diện tích của tam giác lớn nhất [@heath1921]. Phương pháp vét kiệt này chính là ý tưởng của @sec:ri-area: kẹp diện tích giữa hai họ hình mà ta đã biết diện tích. Gottfried Wilhelm Leibniz viết dấu $\int$ trong một bản thảo năm 1675, như một chữ S kéo dài cho “summa”, tổng của các dải mỏng. Với Leibniz và Newton, tích phân là phép ngược của đạo hàm, và họ không hỏi những hàm nào có tích phân.

Trong các bài giảng năm 1823 tại École polytechnique, Augustin-Louis Cauchy định nghĩa tích phân của một hàm liên tục là giới hạn của các tổng $\sum f(x_{k-1}) \, \Delta x_k$, với các đầu mút trái làm điểm đánh dấu. Ông là người đầu tiên định nghĩa tích phân trước nguyên hàm, và là người đầu tiên chứng minh rằng giới hạn đó tồn tại. Chứng minh của ông dùng tính liên tục đều mà không gọi tên nó, và chỉ trở nên đầy đủ sau công trình năm 1872 của Heine. Cuốn *Cours d'analyse* năm 1821 của ông đã chuẩn bị nền móng với định nghĩa giới hạn [@cauchy1821].

Bernhard Riemann viết luận án Habilitation năm 1854 về chuỗi lượng giác, và luận án chỉ được in năm 1868, sau khi ông mất [@oconnor1998r]. Để hỏi những hàm nào là tổng của các chuỗi như vậy, ông cần tích phân của các hàm gián đoạn. Ông cho phép chọn điểm đánh dấu tùy ý, định nghĩa tích phân là giới hạn của các tổng khi đường kính dần tới 0, và phát biểu một tiêu chuẩn dùng dao động trên các đoạn con, gần với @thm:riemann-criterion. Ông cũng đưa ra một hàm khả tích gián đoạn tại mỗi điểm hữu tỉ có mẫu số chẵn. Năm 1875, Gaston Darboux đưa vào tổng dưới và tổng trên, tích phân dưới và tích phân trên, và chứng minh định lý của @exr:ri-darboux-mesh [@darboux1875]. Định nghĩa của chúng ta là định nghĩa của Darboux, và @thm:riemann-sums-converge chỉ ra rằng nó trùng với định nghĩa của Riemann.

Trong luận án năm 1902, Henri Lebesgue đo các tập thay vì đo các khoảng, và xây dựng một tích phân rộng hơn [@lebesgue1902]. Trong cùng công trình đó, ông chứng minh tiêu chuẩn của @rem:ri-lebesgue. [@bressoud2008] kể lại lịch sử này cùng với những bài toán đã khiến mỗi bước trở nên cần thiết.

## Đi tiếp từ đây

Chương 11 chứng minh định lý cơ bản của giải tích: tích phân của $f$ từ $a$ đến $x$ là một nguyên hàm của $f$ khi $f$ liên tục, và một tích phân là độ thay đổi của một nguyên hàm bất kỳ. Định lý này nối tích phân của chương này với đạo hàm của Chương 7, và nó tính được hầu hết các tích phân mà chương này chỉ ước lượng bằng các tổng. Chương 12 mở rộng tích phân cho hàm không bị chặn và cho khoảng vô hạn bằng giới hạn. Chương 13 dùng định lý giá trị trung bình có trọng (@prop:ri-weighted-mean-value) cho dạng tích phân của phần dư trong định lý Taylor, và Chương 14 dùng @exr:ri-change-one-point và bổ đề về dao động cho tích phân của giới hạn của các hàm. Chương 16 định nghĩa lôgarit là một tích phân, $\log x = \int_1^x dt/t$. Tập sách về độ đo và tích phân xây dựng tích phân Lebesgue, chứng minh tiêu chuẩn Lebesgue, và chỉ ra rằng tích phân Riemann là một trường hợp riêng.

## Sách khác

[@abbott2015, Chương 7] định nghĩa tích phân bằng tổng dưới và tổng trên như chúng ta, và kết thúc với tiêu chuẩn Lebesgue trong một dự án. [@spivak2008, Chương 13] đưa ra cùng định nghĩa đó với nhiều bài tập và một thảo luận dài về bài toán diện tích. [@rudin1976, Chương 6] định nghĩa tích phân Riemann-Stieltjes, với một hàm trọng trong các tổng, và chứng minh các định lý của chương này trong khung đó. [@bressoud2008] bắt đầu từ những câu hỏi về chuỗi Fourier đã dẫn Riemann tới định nghĩa của ông.
