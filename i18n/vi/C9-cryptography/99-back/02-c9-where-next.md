---
title: "Đi tiếp từ đây"
source: content/C9-cryptography/99-back/02-c9-where-next.md
source_hash: "af1fb194"
translator: agent
reviewed_by: ""
---

Giờ bạn nói được một hệ mã an toàn nghĩa là gì, và chứng minh được điều đó từ một giả thiết. Bạn dựng được một dãy đệm, một hệ mã và một mã xác thực từ một khóa ngắn. Bạn giúp được hai người lạ thống nhất một khóa, ký được một văn bản, và chứng minh được một khẳng định mà không để lộ thêm điều gì khác. Bạn biết những cuộc tấn công nào làm sụp đổ những sơ đồ nào, và vì sao môn học này chuyển sang các dàn. Bạn đã chứng minh rằng sơ đồ Regev an toàn khi bài toán học với lỗi là khó, và đã thấy bài toán này dựa trên trường hợp xấu nhất của các bài toán về dàn như thế nào. Các kỹ năng này mở ra nhiều con đường.

## D12 Thuật toán

Chương 1 đã định nghĩa một kẻ tấn công hiệu quả, và mục liên kết của nó đã nêu tên các lớp P và NP. D12 Thuật toán trình bày lý thuyết này trong hai chương cuối: một mô hình tính toán, các phép quy dẫn giữa các bài toán, và định lý Cook-Levin về các bài toán NP-đầy đủ. P có bằng NP hay không vẫn là câu hỏi mở. Nếu hai lớp bằng nhau thì không hàm một chiều nào của Chương 2 tồn tại. Nếu chúng khác nhau thì theo những gì người ta biết đến nay, hàm một chiều vẫn có thể không tồn tại. D12 chỉ cần P1 và bao đóng của nó, nên bạn có thể bắt đầu ngay bây giờ.

## D5 Lý thuyết mã

Một mã thêm các ký hiệu vào một văn bản để có thể tìm ra và sửa các lỗi. Mục 3.8 đã xem một bước của AES như một mã, và Mục 11.9 đã dựng phép mã hóa trên giả thiết rằng một mã tuyến tính ngẫu nhiên khó giải mã. D5 Lý thuyết mã nghiên cứu khoảng cách của một mã, các cận mà không mã nào vượt qua được, và các mã có thuật toán giải mã nhanh. Học với lỗi là bài toán giải mã một mã tuyến tính ngẫu nhiên với các lỗi nhỏ modulo $q$.

## N8 Giải tích Fourier

Mục 10.7 đã phát biểu công thức tổng Poisson cho một dàn mà không chứng minh. N8 Giải tích Fourier chứng minh nó, trước hết trên đường thẳng rồi cho một dàn trong $\mathbb{R}^n$. Có chứng minh đó thì phần của Chương 10 về các tổng Gauss mới trọn vẹn.

## T2 và hình học của các số

Chương 10 đã phát biểu định lý Minkowski mà không chứng minh, và dùng nó để chặn độ dài vectơ ngắn nhất của một dàn. Lý thuyết số dùng cùng định lý đó cho các dàn đến từ các trường số. T2 Lý thuyết số đại số là cuốn sách của bộ sách về các trường số, và Chương 5 của nó chứng minh định lý này. Vành $\mathbb{Z}[X]/(X^n + 1)$ của Chương 11 là một ví dụ về các vành mà nó nghiên cứu.

## Chứng minh, tính ngẫu nhiên và máy tính lượng tử

Ba chủ đề của cuốn sách này dẫn đến các cuốn khác. Chương 9 đã gặp chứng minh tương tác, và chúng thuộc về D14 Độ phức tạp tính toán, cuốn sách về các lớp bài toán. @sec:rsac-factoring cùng các Mục 6.8 và 10.8 đã dùng một máy tính lượng tử như một cỗ máy tìm chu kỳ và chuẩn bị các trạng thái. Chương 8 của D14 định nghĩa mạch lượng tử và lớp các bài toán mà chúng giải được trong thời gian đa thức. D14 cần D12, F5 Tính toán được và D4 Phương pháp xác suất, nên hãy đọc các cuốn này trước. Chương 2 đã gặp tính giả ngẫu nhiên. Kế hoạch của bộ sách có cuốn D16 cho chủ đề này, và C38 cho tính toán lượng tử, nhưng hai cuốn này chưa được viết.

## Chọn một con đường

Nếu bạn thích các phép quy dẫn của các Chương 1 và 2, hãy đọc D12. Nếu bạn thích các cuộc tấn công vào đường cong trong Chương 7, hãy trở lại T4 và đọc các chương cuối của nó. Nếu bạn thích các dàn của Chương 10, hãy đọc N8 để có công thức tổng, rồi đọc T2. Nếu bạn thích các mã của Chương 11, hãy đọc D5.

## Sách

Katz và Lindell [@katzlindell2020] viết một giáo trình nhập môn với đầy đủ định nghĩa và chứng minh, gần với tinh thần của các Phần I đến III của cuốn sách này. Boneh và Shoup [@bonehshoup2023] đi xa hơn, với các cận cụ thể, nhiều cuộc tấn công, các cặp ghép và các hệ chứng minh, trong một cuốn sách miễn phí trên web. Goldreich [@goldreich2001] trình bày phần nền tảng: hàm một chiều, tính giả ngẫu nhiên và chứng minh không tiết lộ tri thức, với mọi chứng minh đều chi tiết. Peikert [@peikert2016] viết một bài tổng quan về mười năm của mật mã học dựa trên dàn, từ bài toán học với lỗi đến các ứng dụng của nó. Micciancio và Goldwasser [@miccianciogoldwasser2002] nghiên cứu các bài toán về dàn khó đến mức nào.
