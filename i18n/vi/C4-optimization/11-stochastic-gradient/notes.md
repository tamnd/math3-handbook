---
title: "Ghi chú"
source: content/C4-optimization/11-stochastic-gradient/notes.md
source_hash: "9818f445"
translator: agent
reviewed_by: ""
---

## Lịch sử

H. Robbins và S. Monro khởi đầu chủ đề này năm 1951 [@robbins1951]. Họ gọi phương pháp của mình là xấp xỉ ngẫu nhiên. J. Kiefer và J. Wolfowitz điều chỉnh nó năm 1952 để tìm cực đại của một hàm hồi quy từ các giá trị có nhiễu, với các hiệu số thay cho đạo hàm [@kiefer1952]. J. Blum chứng minh năm 1954 rằng phương pháp hội tụ với xác suất $1$, và H. Robbins cùng D. Siegmund đưa ra năm 1971 định lý về các dãy gần martingale trên, một định lý chứng minh điều này cho nhiều phương pháp cùng loại.

Trong những năm 1970, A. Nemirovski và D. Yudin nghiên cứu độ phức tạp của các bài toán lồi với gradient có nhiễu, và chỉ ra rằng bậc $1/\sqrt{k}$ của @thm:sgd-convex-rate là tốt nhất có thể [@nemirovski1983]. B. Polyak và A. Juditsky chứng minh năm 1992 rằng việc lấy trung bình các điểm lặp cho hiệp phương sai tiệm cận tốt nhất [@polyak1992], và D. Ruppert tìm ra cùng kết quả một cách độc lập. A. Nemirovski, A. Juditsky, G. Lan và A. Shapiro chỉ ra năm 2009 rằng các bước bậc $1/\sqrt{k}$ cùng với lấy trung bình đáng tin cậy hơn các bước $1/(\mu k)$, vốn phụ thuộc vào một ước lượng của $\mu$ [@nemirovski2009].

Học máy đã đưa phương pháp này vào vị trí trung tâm. L. Bottou lập luận rằng, với một tập dữ liệu lớn, một bước rẻ thắng một tốc độ nhanh [@bottou2018]. N. Le Roux, M. Schmidt và F. Bach phát hiện năm 2012 rằng một tổng hữu hạn cho phép một tốc độ tuyến tính với các bước rẻ, bằng SAG; [@schmidt2017] là bản đăng tạp chí. R. Johnson và T. Zhang đưa ra SVRG năm 2013, với một chứng minh ngắn hơn và không cần bảng các gradient [@johnson2013], và A. Defazio, F. Bach và S. Lacoste-Julien đưa ra SAGA năm 2014 [@defazio2014].

J. Duchi, E. Hazan và Y. Singer công bố AdaGrad năm 2011, trong bối cảnh học trực tuyến với dữ liệu thưa [@duchi2011]. D. Kingma và J. Ba đề xuất Adam năm 2014, và nó trở thành phương pháp mặc định cho các mạng nơ-ron [@kingma2015]. Năm 2018, S. Reddi, S. Kale và S. Kumar tìm ra một lỗi trong chứng minh hội tụ của Adam và đưa ra phản ví dụ của @sec:sgd-adaptive [@reddi2018].

## Đi về đâu

Chương 12 xét các hàm không lồi, chẳng hạn các hàm mất mát của mạng nơ-ron. Ở đó SGD tìm một điểm có gradient nhỏ, với $\mathbb{E} \lVert \nabla f \rVert^2 = O(1/\sqrt{k})$ thay cho một cận của $f - f^*$. Một bước gần kề sau mỗi bước ngẫu nhiên xử lý được một hàm phạt như chuẩn 1 của Chương 10. Các tập C5 Phân tích dữ liệu và C12 Toán học của học máy khớp các mô hình của chúng bằng những phương pháp này.

## Các sách khác

Bài tổng quan [@bottou2018] trình bày SGD, các lô nhỏ, giảm phương sai và các ý tưởng bậc hai cho học máy, kèm chứng minh. J. Nocedal và S. Wright [@nocedal2006] trình bày các phương pháp tất định mà SGD thay thế. Y. Nesterov [@nesterov2018] đưa ra các cận dưới và các tốc độ của những phương pháp bậc nhất.
