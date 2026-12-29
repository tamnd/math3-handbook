---
title: "Ghi chú"
source: content/C17-convex-analysis/04-fenchel-rockafellar/notes.md
source_hash: "6cfd5a30"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1949, Fenchel định nghĩa hàm liên hợp của một hàm lồi và chứng minh rằng lấy liên hợp hai lần thì được lại hàm ban đầu [@fenchel1949]. Đối ngẫu của @sec:frdl-theorem với $A = I$ trên $\mathbb{R}^n$ có trong tập bài giảng của ông ở Princeton năm 1951, cho một hàm lồi và một hàm lõm [@fenchel1953, Chapter III, Section 6]. Mệnh đề 47 ở đó chỉ đòi hỏi rằng cả hai bài toán có điểm chấp nhận được. @ex:frdl-gap cho thấy như vậy là chưa đủ. Cần có một điều kiện như các điều kiện của @prop:frdl-relative-interior. Các bài giảng năm 1974 của Rockafellar trình bày định lý qua các phép nhiễu trên các cặp đối ngẫu, với hàm giá trị của @sec:frdl-perturbation [@rockafellar1974]. Ekeland và Temam dùng cùng khung đó cho các bài toán của phép tính biến phân [@ekelandtemam1999, Chapter III].

Định lý của @sec:frdl-qualification có hai nguồn. Năm 1975, Ursescu chứng minh rằng một ánh xạ đa trị có đồ thị lồi đóng giữa các không gian Banach là ánh xạ mở tại mỗi điểm thuộc phần trong đại số của miền giá trị [@ursescu1975]. Năm 1976, Robinson chứng minh một định lý về tính chính quy của các hàm đa trị lồi, để nghiên cứu tính ổn định của các bất đẳng thức lồi [@robinson1976]. Năm 1986, Attouch và Brezis thay phần trong bằng một không gian con đóng [@attouchbrezis1986].

Năm 1939, Kantorovich dùng các giá đối ngẫu, mà ông gọi là các nhân tử giải (resolving multipliers), cho các bài toán lập kế hoạch [@kantorovich1939]. Năm 1958, Sion chứng minh định lý minimax của @sec:frdl-minimax, cho các hàm tựa lồi và tựa lõm trên các không gian vectơ tôpô [@sion1958]. Năm 1953, Fan chứng minh một định lý cho các hàm kiểu lồi (convexlike) theo một biến và kiểu lõm (concavelike) theo biến kia, trên một không gian Hausdorff compact [@fan1953]. Năm 1988, Komiya đưa ra chứng minh sơ cấp của @sec:frdl-minimax [@komiya1988], và Mathlib hình thức hóa chứng minh này trong tệp Topology/Sion.lean. Năm 1978, Toland chứng minh đối ngẫu của @sec:frdl-toland cho hiệu của các hàm lồi [@toland1978].

## Đi tiếp từ đây

Chương 4 của C4 trình bày đối ngẫu Lagrange trong hữu hạn chiều, và chương này là phiên bản của nó trong các không gian Banach. Mục 4.8 của N7 trình bày các lập luận tách mà các chứng minh ở đây làm cho tinh hơn. Bài toán vận tải của C4 là trường hợp hữu hạn của @thm:frdl-kantorovich. Chương 5 của cuốn này trình bày các toán tử đơn điệu và các ánh xạ gần kề. Chương 9 trình bày đối ngẫu nón và phép rút gọn mặt, cho các bài toán mà các điều kiện của @sec:frdl-qualification không đúng.

## Sách khác

Các bài giảng của Rockafellar trình bày ngắn gọn đối ngẫu qua các phép nhiễu trên các cặp đối ngẫu [@rockafellar1974]. Ekeland và Temam áp dụng nó vào phép tính biến phân và các phiếm hàm tích phân lồi [@ekelandtemam1999]. Zălinescu trình bày các điều kiện chính quy trong các không gian lồi địa phương tổng quát, cùng với định lý của Ursescu [@zalinescu2002].
