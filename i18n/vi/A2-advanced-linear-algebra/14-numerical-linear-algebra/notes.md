---
title: Ghi chú
source: content/A2-advanced-linear-algebra/14-numerical-linear-algebra/notes.md
source_hash: "1386cd6c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thuật toán QR được tìm ra hai lần vào khoảng năm 1960. J. Francis công bố nó trong hai bài báo [@francis1961; @francis1962], bài thứ hai có phép dịch kép cho ma trận thực, và V. Kublanovskaya tìm ra cùng phép lặp đó ở Leningrad [@kublanovskaya1962]. Nó phát triển từ thuật toán LR của H. Rutishauser, thuật toán dùng các nhân tử tam giác thay cho các nhân tử trực giao và kém ổn định hơn. C. Lanczos mô tả phương pháp của mình năm 1950 [@lanczos1950] và W. Arnoldi mô tả phương pháp của mình năm 1951 [@arnoldi1951]. M. Hestenes và E. Stiefel công bố phương pháp gradient liên hợp năm 1952 [@hestenes1952]. Cả ba phương pháp lúc đầu đều được xem là các phương pháp trực tiếp kết thúc sau $n$ bước, và sai số làm tròn dường như làm hỏng chúng. Phải tới khoảng năm 1970, C. Paige mới chứng tỏ rằng phương pháp Lanczos hoạt động tốt như một phép lặp, và J. Reid chứng tỏ điều tương tự cho phương pháp gradient liên hợp với các hệ thưa cỡ lớn.

J. Wilkinson đã tạo ra ngành phân tích sai số làm tròn. Bài báo năm 1961 của ông [@wilkinson1961] đưa ra phân tích sai số ngược của phép khử và vai trò của hệ số tăng trưởng, và các cuốn sách của ông [@wilkinson1963; @wilkinson1965] biến phương pháp này thành chuẩn mực. Các phương pháp ngẫu nhiên cho xấp xỉ hạng thấp đến muộn hơn nhiều; bài tổng quan của N. Halko, P.-G. Martinsson và J. Tropp [@halko2011] đã tập hợp lý thuyết và thực hành.

## Đi tiếp từ đây

Các phương pháp của chương này là cốt lõi của các thư viện như LAPACK và ARPACK, và của phần đại số tuyến tính trong mọi hệ thống tính toán khoa học. Trong giải tích số, phép tiền điều kiện biến $Ax = b$ thành một hệ có số điều kiện nhỏ hơn, để @eq:nla-cg-bound cho sự hội tụ nhanh. GMRES là phiên bản Arnoldi của phương pháp gradient liên hợp cho các ma trận không đối xứng. Việc phân tích phương pháp Lanczos trong số học dấu phẩy động, nơi tính trực giao bị mất và các giá trị Ritz lặp lại, là một lĩnh vực riêng. Các phác họa ngẫu nhiên của ma trận nay là công cụ tiêu chuẩn của khoa học dữ liệu và học máy. @sec:nla-next nêu tên các tập sách của bộ sổ tay này tiếp nối câu chuyện.

## Sách khác

L. Trefethen và D. Bau [@trefethenbau1997] bao quát toàn bộ chương này trong bốn mươi bài giảng ngắn, và thứ tự của chương này theo thứ tự của họ. G. Golub và C. Van Loan [@golubvanloan2013] là tài liệu tham khảo tiêu chuẩn cho các thuật toán. N. Higham [@higham2002] là tài liệu tham khảo cho sai số làm tròn và tính ổn định.
