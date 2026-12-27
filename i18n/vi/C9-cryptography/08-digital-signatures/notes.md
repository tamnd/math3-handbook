---
title: "Ghi chú"
source: content/C9-cryptography/08-digital-signatures/notes.md
source_hash: "2eaf6a99"
translator: agent
reviewed_by: ""
---

## Lịch sử

Diffie và Hellman đề xuất các chữ ký có một khóa công khai dùng để kiểm tra trong bài báo đã mở đầu mật mã khóa công khai [@diffie1976]. Lamport ký một thông điệp bằng một hàm một chiều trong một báo cáo năm 1979 [@lamport1979]. Goldwasser, Micali và Rivest đưa ra định nghĩa của @def:dsig-unforgeable, với một kẻ tấn công lần lượt chọn từng truy vấn ký của mình, và dựng từ các cặp hoán vị một lược đồ thỏa mãn định nghĩa này [@goldwassermicalirivest1988]. Merkle xác thực nhiều khóa dùng một lần bằng một cây các giá trị băm, để một khóa công khai ngắn bao trùm được tất cả các khóa đó [@merkle1989b].

Fiat và Shamir biến một lược đồ định danh thành một lược đồ chữ ký bằng một giá trị băm của thông điệp và thông điệp đầu tiên của giao thức [@fiatshamir1987]. Schnorr đưa ra lược đồ của @alg:dsig-schnorr trong một nhóm cấp nguyên tố, với các chữ ký ngắn [@schnorr1991]. Pointcheval và Stern chứng minh bổ đề rẽ nhánh, rồi dùng bổ đề này để chứng minh độ an toàn của các chữ ký như vậy trong mô hình tiên tri ngẫu nhiên [@pointchevalstern2000]. Bellare và Neven phát biểu bổ đề cho mọi thuật toán nhận một danh sách các giá trị ngẫu nhiên, theo dạng của @lem:dsig-forking [@bellareneven2006].

Bellare và Rogaway tính phần mất mát chính xác của chứng minh cho băm toàn miền và đề xuất PSS, một lược đồ có các lựa chọn ngẫu nhiên và một chứng minh chặt [@bellarerogaway1996]. Coron giảm phần mất mát từ số truy vấn băm xuống khoảng số truy vấn ký [@coron2000]. Boneh, Lynn và Shacham tìm ra các chữ ký chỉ gồm một phần tử nhóm trong một nhóm có cặp ghép [@bls2004].

Các số dùng một lần tất định cho DSA và ECDSA được đặc tả trong RFC 6979 năm 2013 [@rfc6979], và EdDSA được đặc tả trong RFC 8032 năm 2017 [@rfc8032]. Tiêu chuẩn FIPS 186-5 tháng 2 năm 2023 chấp thuận các chữ ký RSA, ECDSA với các số dùng một lần ngẫu nhiên hoặc tất định, và EdDSA. Tiêu chuẩn này không còn đặc tả DSA, và DSA chỉ còn được dùng để kiểm tra các chữ ký đã được tạo ra trước đó [@fips1865, Mục 1].

## Đi tiếp từ đây

Chương 9 nghiên cứu các chứng minh không cho thấy gì ngoài khẳng định của chúng, và dùng lược đồ định danh của Schnorr. Chương 11 hỏi lược đồ nào trong các lược đồ của chương này còn đứng vững trước một kẻ tấn công có máy tính lượng tử. Các lược đồ của @sec:dsig-one-time chỉ dùng một hàm băm, và Chương 11 trở lại với các lược đồ này.

## Sách khác

[@katzlindell2020, Chương 13] trình bày băm rồi ký, các chữ ký RSA và lược đồ của Schnorr, và [@katzlindell2020, Mục 14.4] trình bày các chữ ký Lamport, các dây và các cây. [@bonehshoup2023, Chương 13 và 14] bàn về chữ ký nói chung và các chữ ký từ hàm băm, với các lợi thế chính xác. [@bonehshoup2023, Chương 15] bàn về cặp ghép và các chữ ký BLS cùng với phép gộp, [@bonehshoup2023, Chương 19] bàn về định danh và các chữ ký từ các giao thức ba lượt, và [@bonehshoup2023, Chương 21] bàn về trao đổi khóa có xác thực.
