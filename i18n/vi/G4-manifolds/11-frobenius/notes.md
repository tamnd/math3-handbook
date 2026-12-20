---
title: Ghi chú
source: content/G4-manifolds/11-frobenius/notes.md
source_hash: "dd510c4b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài toán Pfaff hỏi cách viết một $1$-dạng, hoặc một hệ các dạng như vậy, với càng ít hàm càng tốt, và khi nào một phương trình $\theta = 0$ có các đa tạp tích phân với số chiều cho trước. Jacobi và Clebsch nghiên cứu bài toán này qua các hệ phương trình đạo hàm riêng tuyến tính cấp một. Clebsch gọi một hệ như vậy là đầy đủ khi các móc của các toán tử của nó là tổ hợp của chính các toán tử đó, và năm 1866 ông chỉ ra cách tích phân các hệ đầy đủ [@clebsch1866]. Deahna đã chứng minh từ năm 1840 rằng một hệ phương trình vi phân toàn phần có các đa tạp tích phân dưới điều kiện đối hợp [@deahna1840] (@exr:frb-deahna1840).

Frobenius đưa ra một cách xử lý trọn vẹn năm 1877 [@frobenius1877], với hiệp biến song tuyến tính của một $1$-dạng, về sau trở thành $d\theta$. Ông chứng minh định lý nay mang tên ông và các dạng chuẩn tắc của $1$-dạng (@exr:frb-frobenius1877). Hawkins lần theo công trình này và ảnh hưởng của nó lên phép tính các dạng ngoài của Cartan [@hawkins2005]. Cartan khởi đầu lý thuyết hệ vi phân ngoài trong các bài báo của ông về hệ Pfaff [@cartan1899; @cartan1901], và xây dựng nó trên phiên bản @eq:frb-differential-ideal. Cuốn sách năm 1945 của ông tập hợp lý thuyết đó [@cartan1945].

Reeb sáng lập ngành nghiên cứu phân lá trong luận án của ông dưới sự hướng dẫn của Ehresmann, bảo vệ năm 1948 và xuất bản năm 1952 [@reeb1952]. Luận án chứa phân lá của $S^3$ ở @sec:frb-foliations và định lý ổn định của @exr:frb-reeb1952. Rashevsky năm 1938 [@rashevsky1938] và Chow năm 1939 [@chow1939] chứng minh độc lập với nhau rằng các móc sinh ra toàn bộ không gian tiếp xúc cho phép các đường cong tiếp xúc với một phân bố nối hai điểm bất kỳ.

## Đi tiếp từ đây

Chương 12 dùng định lý Frobenius để tìm nhóm con liên thông của một nhóm Lie có đại số Lie cho trước. Các trường bất biến trái nhận giá trị trong một đại số con sinh ra một phân bố đối hợp, và lá đi qua phần tử đơn vị là nhóm con đó. G8 đặt các liên thông lên các phân thớ vectơ. Một liên thông xác định một phân bố gồm các mặt phẳng nằm ngang, và độ cong của nó đo mức độ các mặt phẳng này không đối hợp. Các cấu trúc tiếp xúc, mà $\ker(dz - y \, dx)$ là mô hình địa phương, là đối tượng của hình học tiếp xúc trong G16. Chiếc xe của @sec:frb-holonomy là một ví dụ đầu tiên của lý thuyết điều khiển trong N27, nơi định lý Chow là phép kiểm tra cơ bản cho tính điều khiển được.

## Sách khác

[@lee2013, Chapter 19] là nguồn gần nhất. Sách chứng minh định lý Frobenius địa phương bằng các khung giao hoán, và định lý toàn cục bằng các lá. [@arnold1989, Appendix 4] trình bày các cấu trúc tiếp xúc và bài toán Pfaff với hình học của cơ học trong tầm nhìn. Mathlib có móc Lie của các trường vectơ trên một không gian định chuẩn là `VectorField.lieBracket`, cùng đẳng thức Leibniz của nó (@exr:frb-lean), và móc trên đa tạp là `VectorField.mlieBracket` [@mathlib2026]. Mathlib chưa có phân bố, phân lá hay định lý Frobenius.
