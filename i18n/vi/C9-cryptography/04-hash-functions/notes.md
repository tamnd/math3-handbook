---
title: "Ghi chú"
source: content/C9-cryptography/04-hash-functions/notes.md
source_hash: "10aac5c7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Carter và Wegman đưa ra các họ hàm băm phổ quát năm 1979 [@carter1979], và năm 1981 hai ông dựng từ các họ đó những mã xác thực an toàn trước các kẻ tấn công có thời gian không bị giới hạn [@wegman1981]. Năm 1989, Merkle và Damgård, mỗi người một cách riêng, đã chỉ ra rằng một hàm nén kháng va chạm cho một hàm băm kháng va chạm đối với các văn bản có độ dài bất kỳ [@merkle1989; @damgard1989]. Cùng năm đó, Merkle công bố các cây băm của ông, như một cách để ký nhiều thông điệp bằng một giá trị công khai [@merkle1989b].

Bellare, Canetti và Krawczyk đề xuất HMAC cùng với một chứng minh về độ an toàn năm 1996 [@bellarecanettikrawczyk1996], và RFC 2104 tháng 2 năm 1997 cố định các chi tiết [@rfc2104]. Bản đầy đủ của bài báo, đề ngày tháng 6 năm 1996, gọi khối gồm các byte $\texttt{36}$ là opad và khối gồm các byte $\texttt{5c}$ là ipad [@bellarecanettikrawczyk1996]. RFC 2104 và chương này dùng các tên ngược lại, và chính RFC này cố định tiêu chuẩn [@rfc2104, Mục 2]. Bellare và Rogaway phát biểu mô hình tiên tri ngẫu nhiên năm 1993 [@bellarerogaway1993]. Năm 2004, Canetti, Goldreich và Halevi chỉ ra rằng có những lược đồ an toàn trong mô hình này nhưng không an toàn với mọi cách cài đặt [@canettigoldreichhalevi2004].

Joux tìm ra các đa va chạm của chuỗi Merkle-Damgård năm 2004 [@joux2004b]. Wang và các đồng tác giả công bố các va chạm của MD5 năm 2005 [@wang2005], và Stevens cùng các đồng tác giả công bố va chạm đầu tiên của SHA-1 năm 2017 [@stevens2017]. NIST tổ chức một cuộc thi công khai cho một hàm băm mới từ tháng 11 năm 2007 đến tháng 10 năm 2012 và chọn Keccak, rồi FIPS 202 tháng 8 năm 2015 đưa Keccak thành SHA-3 [@fips202, Mục 1]. NIST chuẩn hóa GCM vào tháng 11 năm 2007 [@dworkin2007]. RFC 8439 tháng 6 năm 2018 mô tả ChaCha20-Poly1305 [@rfc8439], và RFC 6962 tháng 6 năm 2013 mô tả các nhật ký công khai của chứng chỉ dùng cây Merkle [@rfc6962].

Boneh và Shoup viết hai độ dài trong khối độ dài của GCM theo đơn vị byte [@bonehshoup2023, Mục 9.7]. Tiêu chuẩn viết hai độ dài này theo đơn vị bit [@dworkin2007, Mục 7.1], và @alg:hmsg-gcm cùng với gói của chương này cũng làm như vậy; các phép thử của gói này khớp với gói `crypto/cipher` của Go.

## Đi tiếp từ đây

Chương 8 ký giá trị băm của một thông điệp thay cho chính thông điệp, nên một va chạm của hàm băm sẽ cho một chữ ký giả mạo. Một số chứng minh của Chương 8 dùng mô hình tiên tri ngẫu nhiên của Mục 4.7. Các giao thức trên mạng gửi dữ liệu bằng mã hóa có xác thực như trong Mục 4.8. Chẳng hạn, TLS 1.3 mã hóa mỗi bản ghi bằng một hệ mã thuộc loại này và lấy số dùng một lần từ một số thứ tự 64 bit [@bonehshoup2023, Mục 9.8]. Trong chương này, hai bên có chung một khóa bí mật. Chương 5 chỉ ra cách hai bên chưa từng gặp nhau thỏa thuận một khóa như vậy.

## Sách khác

[@katzlindell2020, Chương 4, 5 và 6] trình bày các mã xác thực, mã hóa có xác thực và hàm băm với các chứng minh đầy đủ, trong đó có độ an toàn của CBC-MAC cho các thông điệp có một độ dài cố định. [@bonehshoup2023, Chương 6 đến 9] cho các cận chính xác đối với các mã xác thực của chương này, đối với cấu trúc Carter-Wegman và đối với GCM. [@flajolet2009] phân tích bài toán ngày sinh và hình dạng của các ánh xạ ngẫu nhiên, gồm đuôi và chu trình của phương pháp rho. Các tiêu chuẩn [@fips180] và [@fips202] định nghĩa SHA-256 và SHA-3, kèm theo các giá trị thử.
