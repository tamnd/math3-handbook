---
title: Ghi chú
source: content/G3-curves-and-surfaces/08-geodesics/notes.md
source_hash: "4d4a9a28"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các đường ngắn nhất trên mặt ra đời từ việc đo đạc Trái Đất. Johann Bernoulli và Euler đã nghiên cứu chúng trên các mặt tổng quát, và Euler đã tìm ra phương trình vi phân của chúng. Năm 1733 Clairaut đọc trước Viện Hàn lâm Paris một công trình về đường mà Cassini đã vạch vuông góc với kinh tuyến Paris [@clairaut1733]. Ông chứng minh rằng phương pháp của các nhà trắc địa vạch ra một đường cong trong đó mỗi cạnh mới và phần kéo dài của cạnh trước nằm trong một mặt phẳng vuông góc với mặt đất. Một đường như vậy là ngắn nhất giữa các điểm của nó, và trên một mặt tròn xoay nó thỏa mãn hệ thức của @thm:geo-clairaut (@exr:geo-clairaut1733).

Công trình Disquisitiones năm 1827 của Gauss biến các đường ngắn nhất thành một công cụ cho hình học nội tại của mặt [@gauss1827]. Trong Mục 15 ông chứng minh rằng đường đi qua các đầu mút của những đường ngắn nhất có cùng độ dài xuất phát từ một điểm cắt mỗi đường đó theo một góc vuông, đó là bổ đề của @thm:geo-gauss-lemma. Trong Mục 19 ông lấy các đường này và góc của chúng làm tọa độ, viết mêtric dưới dạng $dp^2 + m^2\,dq^2$, và tìm được $k = -m_{pp}/m$ (@exr:geo-gauss1827). Trong Mục 20 ông lấy tích phân biểu thức này trên một tam giác tạo bởi các đường ngắn nhất, và Chương 9 tiếp tục từ đó.

Năm 1847 Liouville công bố một chứng minh Theorema Egregium trên tạp chí của ông. Bertrand thấy chứng minh đó quá dài cho việc giảng dạy, và năm 1848 ông đưa ra chứng minh bằng chu vi của một đường tròn trắc địa nhỏ [@bertrand1848] (@exr:geo-bertrand1848). Trong cùng tập đó Diguet tính độ dài và diện tích của đường tròn [@diguet1848], và Puiseux đưa ra chứng minh thứ ba trong một bức thư gửi Liouville [@puiseux1848]. Công thức @eq:geo-liouville cho độ cong trắc địa trong một bản đồ trực giao là của Liouville. Ông công bố nó trong các ghi chú của ông cho lần xuất bản thứ năm của cuốn Application de l'analyse à la géométrie của Monge [@liouville1850]. Ở cuối ghi chú trước đó Liouville viết rằng ông đã đề xuất cái tên độ cong trắc địa. Bonnet dùng cái tên này trong công trình năm 1848 của ông trên Journal de l'École Polytechnique [@nabonnand1995, p. 165]. Định lý Minding về các mặt có độ cong không đổi [@minding1839] dùng tọa độ cực của @sec:geo-polar-curvature.

Đạo hàm hiệp biến và phép vận chuyển song song ra đời muộn hơn nhiều. Các ký hiệu Christoffel năm 1869 và phép tính vi phân tuyệt đối của Ricci và Levi-Civita năm 1900 cho các công thức. Năm 1917 Levi-Civita nhận ra rằng chúng mô tả việc mang một vectơ dọc theo một đường cong mà không quay nó, cho không-thời gian cong của thuyết tương đối rộng. Định lý Hopf và Rinow, từ năm 1931, trả lời câu hỏi khi nào các đường cong ngắn nhất tồn tại trên một mặt đầy đủ.

## Đi tiếp từ đây

Chương 9 lấy tích phân độ cong trắc địa dọc theo một đường cong đóng và tích phân $K$ trên miền bên trong nó. Định lý Gauss-Bonnet địa phương nhận được giải thích góc mà phép vận chuyển song song quay một vectơ, như trong @exr:geo-holonomy. Chương 10 làm cho định lý trở thành toàn cục, và Chương 12 chứng minh định lý Minding bằng @thm:geo-jacobi-polar. Trong G8 đạo hàm hiệp biến trở thành liên thông Levi-Civita của một đa tạp Riemann, và ánh xạ mũ, bổ đề Gauss và phương trình Jacobi đúng trong mọi số chiều. Ở đó định lý Hopf và Rinow cho các đường trắc địa ngắn nhất trên các đa tạp đầy đủ. Biến phân bậc nhất của năng lượng là điểm khởi đầu của phép tính biến phân, và các đường trắc địa của một mặt là quỹ đạo của một hạt tự do trên mặt đó.

## Sách khác

[@docarmo2016, Sections 4-4, 4-6 and 4-7] trình bày nội dung của chương này, cùng với định lý Minding. Mục 5-3 của sách đó chứng minh định lý Hopf và Rinow. [@pressley2010, Chapter 9] có cùng các chủ đề với nhiều ví dụ. Mathlib có đạo hàm của một tích vô hướng, mà @exr:geo-lean dùng, và định lý Picard và Lindelöf dưới tên `IsPicardLindelof` [@mathlib2026]. Nó không định nghĩa các đường trắc địa của một mặt.
