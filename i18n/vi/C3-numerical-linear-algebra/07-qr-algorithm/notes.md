---
title: Ghi chú
source: content/C3-numerical-linear-algebra/07-qr-algorithm/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thuật toán LR của Rutishauser năm 1958 phân tích $A_{k - 1} = L_k R_k$ và đặt $A_k = R_k L_k$ [@rutishauser1958]. Nó ra đời từ thuật toán thương-hiệu (quotient-difference) của ông, và có thể đổ vỡ nếu không chọn phần tử trụ. Francis thay ma trận tam giác $L_k$ bằng một ma trận trực giao $Q_k$ [@francis1961]. Bài báo thứ hai của ông đưa ra dịch chuyển kép ẩn và thuật toán thực hành [@francis1962]. Kublanovskaya tìm ra thuật toán QR một cách độc lập ở Liên Xô [@kublanovskaya1962].

Wilkinson phân tích sai số làm tròn của toàn bộ quá trình trong cuốn sách của ông [@wilkinson1965], và chứng minh sự hội tụ toàn cục của phép dịch Wilkinson cho ma trận ba đường chéo đối xứng [@wilkinson1968]. Các mã Fortran của Handbook for Automatic Computation và của EISPACK đưa thuật toán vào thực hành. Các dịch chuyển ngoại lệ của @eq:qra-exceptional đến từ các mã đó.

Cuppen đề xuất phương pháp chia để trị năm 1981 [@cuppen1981]. Nó trở nên đáng tin cậy khi Gu và Eisenstat tìm ra cách tính vectơ riêng ổn định [@gu1995]. Braman, Byers và Mathias đưa vào phép hạ bậc sớm tích cực [@bramanbyersmathias2002]. Dhillon và Parlett đưa ra phương pháp nhiều biểu diễn bền vững tương đối (MRRR) [@dhillon2004].

## Đi tiếp từ đây

Chương 10 khởi động lại quá trình Arnoldi bằng các bước QR trên ma trận Hessenberg nhỏ (@thm:arn-implicit-restart). Thuật toán SVD Golub-Reinsch của Chương 5 (@alg:svdc-golub-reinsch) là bước QR đối xứng ẩn áp dụng cho $B^{\mathsf T} B$ mà không cần lập ma trận đó. Bài toán suy rộng $A x = \lambda B x$ được giải bằng thuật toán QZ, một thuật toán QR trên hai ma trận cùng lúc.

## Sách khác

Watkins trình bày thuật toán QR như một họ các phương pháp đuổi chỗ phình, với chứng minh đầy đủ [@watkins2007]. Golub và Van Loan trình bày các thuật toán một cách chi tiết [@golubvanloan2013, Chapters 7 and 8]. Parlett là cuốn sách kinh điển về trường hợp đối xứng [@parlett1998]. Sách của Wilkinson vẫn là tài liệu sâu sắc nhất về sai số làm tròn [@wilkinson1965]. Trefethen và Bau cho một phần nhập môn ngắn [@trefethenbau1997, Lectures 28 to 30].
