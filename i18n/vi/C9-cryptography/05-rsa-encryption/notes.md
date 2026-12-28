---
title: "Ghi chú"
source: content/C9-cryptography/05-rsa-encryption/notes.md
source_hash: "d3b60fac"
translator: agent
reviewed_by: ""
---

## Lịch sử

Diffie và Hellman đề xuất mật mã khóa công khai vào năm 1976 [@diffie1976]. Hai ông đưa ra một phương pháp để thỏa thuận một khóa, nhưng không đưa ra một hệ mã hóa nào. Rivest, Shamir và Adleman đưa ra hệ mã hóa đầu tiên vào năm 1978, cùng với chứng minh tính đúng đắn từ định lý Euler [@rivest1978]. Trong một báo cáo tháng 1 năm 1979, Rabin chỉ ra rằng việc đảo ngược phép bình phương theo môđun $N$ khó ít nhất bằng việc phân tích $N$ [@rabin1979], một chứng minh thuộc loại mà RSA vẫn còn thiếu. Goldwasser và Micali định nghĩa độ an toàn ngữ nghĩa vào năm 1984 và đưa ra hệ mã đầu tiên có chứng minh độ an toàn này, dựa trên các thặng dư bậc hai [@goldwassermicali1984].

Tiếp theo là các cuộc tấn công lên số mũ nhỏ. Håstad xét các thông điệp được gửi ở các dạng có liên hệ với nhau cho nhiều người dùng [@hastad1988], và Wiener tìm ra các số mũ bí mật nhỏ bằng liên phân số [@wiener1990]. Phương pháp của Coppersmith cho các nghiệm nhỏ theo môđun $N$ ra đời năm 1997 [@coppersmith1997]. Bài tổng quan năm 1999 của Boneh tập hợp các cuộc tấn công này, với một chứng minh của định lý Wiener và một phác thảo phương pháp của Coppersmith [@boneh1999].

Bellare và Rogaway đề xuất OAEP vào năm 1994 và chứng minh rằng OAEP có độ an toàn ngữ nghĩa trong mô hình tiên tri ngẫu nhiên [@bellarerogaway1994]. Năm 1998, Bleichenbacher chỉ ra rằng phần đệm cũ hơn của PKCS #1 v1.5 bị phá bởi một kẻ tấn công chỉ biết được một bản mã có đúng khuôn dạng hay không [@bleichenbacher1998]. Năm 2001, Shoup chỉ ra rằng lập luận của hai ông cho tấn công chọn bản mã có một lỗ hổng mà không chứng minh hộp đen nào lấp được với một hoán vị cửa sập tổng quát, và ông đề xuất OAEP+ [@shoup2001]. Cùng năm đó, Fujisaki, Okamoto, Pointcheval và Stern chứng minh rằng RSA-OAEP an toàn trước tấn công chọn bản mã trong mô hình tiên tri ngẫu nhiên dưới giả thiết RSA; bản đăng trên tạp chí ra đời năm 2004 [@fujisaki2004].

Sàng bậc hai là của Pomerance [@shoup2008, Mục 15.5], và bài báo năm 1996 của ông kể lịch sử của sàng bậc hai và sàng trường số [@pomerance1996]. Số RSA-129 được phân tích vào tháng 4 năm 1994 bằng sàng bậc hai, trên máy tính của khoảng 600 tình nguyện viên [@atkins1995]. Sau đó sàng trường số thay thế: số RSA-768 vào năm 2009 [@kleinjung2010], các số RSA-240 và RSA-250 vào năm 2019 và 2020 [@boudot2020]. Cùng nhóm tác giả đó tổng quan tình hình nghiên cứu mới nhất vào năm 2022 [@boudot2022]. Thuật toán của Shor xuất hiện tại một hội nghị vào năm 1994 và trên một tạp chí vào năm 1997 [@shor1997].

## Đi tiếp từ đây

Chương 6 trả lời câu hỏi mở đầu theo một cách khác: với phương pháp của Diffie và Hellman, hai người thỏa thuận một khóa, và bài toán khó là bài toán lôgarit rời rạc. Trên một máy tính lượng tử, thuật toán của Shor cũng sẽ giải được bài toán đó [@shor1997]. Chương 7 đưa lôgarit rời rạc vào nhóm các điểm của một đường cong eliptic. Chương 8 dùng hoán vị cửa sập của chương này theo chiều ngược lại: người giữ $d$ ký, và mọi người kiểm tra bằng $e$.

Chứng minh của @prop:rsac-coppersmith dùng phép rút gọn dàn, một chủ đề mà chương này không trình bày. Bài tổng quan của Boneh cho một phác thảo của chứng minh đó [@boneh1999]. Chương 11 xây dựng các cơ chế đóng gói khóa theo nghĩa của @def:rsac-kem có độ an toàn không dựa trên việc phân tích ra thừa số. Tiêu chuẩn ML-KEM của tháng 8 năm 2024 là một cơ chế như vậy, và độ an toàn của tiêu chuẩn này dựa trên các bài toán về dàn [@fips203]. Máy tính lượng tử của @sec:rsac-factoring được trình bày trong một tập sau của sổ tay này.

## Sách khác

[@katzlindell2020, Chương 9, 10, 12 và 15] trình bày giả thiết RSA, các thuật toán phân tích ra thừa số với sàng bậc hai, các định nghĩa của mã hóa khóa công khai cùng với các hệ mã hóa lai, và các hệ mã của Goldwasser và Micali và của Rabin. [@bonehshoup2023, Chương 10, 11 và 12] trình bày các công cụ của mật mã khóa công khai, mã hóa khóa công khai và độ an toàn trước tấn công chọn bản mã. Mục 12.3 của sách này chứng minh độ an toàn của cơ chế RSA cùng với một hệ mã, và Mục 12.8.4 phát biểu kết quả về OAEP. Chương 16 của sách này trình bày các cuộc tấn công lên các giả thiết số học. [@shoup2008, Chương 15] suy ra chi phí theo lập luận kinh nghiệm của sàng bậc hai.
