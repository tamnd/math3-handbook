---
title: Ghi chú
source: content/A2-advanced-linear-algebra/03-duality/notes.md
source_hash: "58fe4b5c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần cổ nhất của chương này là mục cuối của nó. Edward Waring công bố công thức nội suy @eq:dual-lagrange năm 1779 [@waring1779], dưới dạng một tổng các tích theo các giá trị tại các nút. Euler dùng nó năm 1783, và Lagrange đưa ra lại nó trong các bài giảng năm 1795 của ông, nên nó mang tên ông. Newton và Cotes đã tìm ra các trọng số của những công thức như công thức Simpson vào khoảng năm 1700, bằng cách lấy tích phân đa thức nội suy. Năm 1814 Gauss chỉ ra rằng các nút tự do làm bậc chính xác tăng gấp đôi, là hiệu ứng trong @exr:dual-gauss-two-point.

Phiếm hàm tuyến tính đến muộn hơn, từ giải tích. Vào khoảng năm 1900, Volterra, Hadamard và Fréchet nghiên cứu những hàm mà đối số của chúng lại là các hàm, và Hadamard gọi chúng là phiếm hàm. Năm 1909 Frigyes Riesz chỉ ra rằng các phiếm hàm liên tục trên không gian các hàm liên tục trên một khoảng là các tích phân. Banach và trường phái của ông biến đối ngẫu của một không gian định chuẩn thành một công cụ trung tâm trong những năm 1920 và 1930. Với các không gian hữu hạn chiều, không gian đối ngẫu, cơ sở đối ngẫu và linh hóa tử có dạng hiện nay trong các sách giáo khoa của những năm 1940 và 1950. Halmos xây dựng cuốn sách của ông về các không gian hữu hạn chiều xoay quanh chúng [@halmos1958], với mục đích chuẩn bị cho người đọc đến với không gian Hilbert. Việc không gian song đối ngẫu là “tự nhiên” còn không gian đối ngẫu thì không là một trong những ví dụ mà Eilenberg và Mac Lane dùng để giới thiệu phép biến đổi tự nhiên năm 1945.

## Đi tiếp từ đây

Chương 8 so sánh $V^{*}$ với $V$ thông qua một tích trong. Ở đó mỗi phiếm hàm là $v \mapsto \langle v, u \rangle$ với một vectơ $u$, và ánh xạ đối ngẫu trở thành ánh xạ liên hợp $T^{*}$. Chương 10 nghiên cứu các dạng song tuyến tính, là các ánh xạ $V \to V^{*}$, và Chương 11 xây dựng tích tensor, mà các phần tử của nó ghép cặp với các phiếm hàm. Trong giải tích, đối ngẫu của một không gian hàm chứa các độ đo và các phân bố, và định lý Hahn-Banach thay thế cho việc mở rộng một cơ sở mà chương này đã dùng. Giải tích số dùng cơ sở đối ngẫu gồm các phép lấy giá trị cho nội suy, cầu phương và các phương pháp phần tử hữu hạn.

## Sách khác

[@roman2008, Chapter 3] trình bày không gian đối ngẫu và linh hóa tử với số chiều bất kỳ, cùng với kết quả của @exr:dual-erdos-kaplansky. [@halmos1958, Chapter 1] là một trình bày kinh điển về không gian đối ngẫu và linh hóa tử trong trường hợp hữu hạn chiều, và Chương 2 của nó bổ sung ánh xạ đối ngẫu. [@axler2024, Chapter 3] trình bày đối ngẫu trong Mục 3F, với ánh xạ đối ngẫu và hạng của ma trận chuyển vị. [@hoffmankunze1971, Chapter 3] đưa ra cùng lý thuyết đó với nhiều tính toán ma trận và áp dụng nó vào nội suy Lagrange. [@lang2002, Chapter 6] dùng dạng vết của @exr:dual-trace-form-field để nghiên cứu các mở rộng trường.
