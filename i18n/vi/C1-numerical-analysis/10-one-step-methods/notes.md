---
title: "Ghi chú"
source: content/C1-numerical-analysis/10-one-step-methods/notes.md
source_hash: "cffead7a"
translator: agent
reviewed_by: ""
---

## Lịch sử

L. Euler mô tả phương pháp các bước nhỏ cho phương trình vi phân trong giáo trình phép tính tích phân của ông năm 1768 [@euler1768]. Về sau A. L. Cauchy dùng các đường gấp khúc Euler để chứng minh rằng nghiệm tồn tại. É. Picard chứng minh sự tồn tại bằng phép xấp xỉ liên tiếp năm 1890 [@picard1890], và E. Lindelöf đưa ra dạng có điều kiện Lipschitz năm 1894 [@lindelof1894]. Điều kiện này mang tên R. Lipschitz, người dùng nó năm 1864 trong một nghiên cứu về chuỗi Fourier [@lipschitz1864], và bất đẳng thức của T. H. Grönwall có từ năm 1919 [@gronwall1919].

Năm 1895, C. Runge chuyển các công thức trung điểm và hình thang của phép cầu phương sang phương trình vi phân, với các hệ số góc tại những điểm bên trong bước [@runge1895]. K. Heun đưa ra các phương pháp bậc 3 năm 1900, và W. Kutta suy ra các điều kiện đến bậc 4 cùng phương pháp cổ điển năm 1901 [@kutta1901; @hairer1993, Section II.1]. Trong sáu mươi năm, các điều kiện bậc cao hơn được tìm ra bằng những phép tính dài. J. C. Butcher sắp xếp chúng thành hệ thống năm 1963 bằng cây có gốc và bảng nay mang tên ông [@butcher1963], và năm 1964 ông chứng minh rằng bậc 5 cần 6 nấc [@butcher1964]. Các cặp có ước lượng sai số xuất hiện trong thập niên 1960; cặp của J. R. Dormand và P. J. Prince năm 1980 [@dormand1980] là mặc định trong nhiều chương trình ngày nay, trong đó có `ode45` của MATLAB và phương pháp mặc định của `solve_ivp` trong SciPy.

Phương pháp Taylor trở nên thực dụng nhờ vi phân tự động, kỹ thuật tính các hệ số Taylor từ chương trình tính $f$ [@griewank2008]. Nhận thức rằng dáng điệu trên thời gian dài phụ thuộc vào cấu trúc, không chỉ vào bậc, đã dẫn tới lĩnh vực tích phân hình học trong thập niên 1990 [@hairer2006].

## Đi tiếp từ đây

Chương 11 xây dựng các phương pháp nhiều bước, dùng một số giá trị trước đó thay cho các nấc, và chứng minh định lý Dahlquist rằng tính nhất quán cùng tính ổn định cho sự hội tụ. Chương 12 nghiên cứu hàm ổn định $R(z)$ đã xuất hiện trong @sec:osm-long-time, giải thích các bài toán cứng như @eq:osm-stiff-example, và chỉ ra những phương pháp Runge-Kutta ẩn và phương pháp nhiều bước nào phù hợp với chúng. Tập N4, Phương trình vi phân thường, nghiên cứu chính các nghiệm: sự tồn tại, tính ổn định và dáng điệu của chúng gần các điểm cân bằng. Các phương pháp số cho phương trình đạo hàm riêng biến một phương trình đạo hàm riêng thành một hệ lớn các phương trình vi phân thường bằng phương pháp đường, rồi dùng các phương pháp của chương này và hai chương tiếp theo.

## Sách khác

Hairer, Nørsett và Wanner [@hairer1993] là tài liệu tham khảo chuẩn về các bài toán không cứng, trình bày đầy đủ các điều kiện bậc, lý thuyết cây và điều khiển cỡ bước. Butcher [@butcher2016] trình bày sâu các phương pháp Runge-Kutta, do chính người sáng lập lý thuyết hiện đại của chúng viết. Iserles [@iserles2009] và Süli và Mayers [@suli2003] cho những phần nhập môn ngắn và rõ ràng ở trình độ của chương này. Hairer, Lubich và Wanner [@hairer2006] là cuốn sách về tích phân hình học và các phương pháp symplectic.
