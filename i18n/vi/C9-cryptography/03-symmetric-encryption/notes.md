---
title: "Ghi chú"
source: content/C9-cryptography/03-symmetric-encryption/notes.md
source_hash: "38ab6493"
translator: agent
reviewed_by: ""
---

## Lịch sử

Feistel và các đồng nghiệp của ông ở IBM đã thiết kế hệ mã mà năm 1977 trở thành chuẩn DES. Cũng trong năm đó, Diffie và Hellman phê phán độ dài khóa của DES và mô tả phép tìm từ cả hai đầu đối với mã hóa kép [@diffiehellman1977]. Biham và Shamir công bố thám mã vi sai vào khoảng năm 1990 [@bihamshamir1991]. Về sau, những người thiết kế DES nói rằng họ đã biết ý tưởng này từ những năm 1970 và đã chọn các hộp S để chống lại nó [@coppersmith1994]. AES ra đời từ một cuộc thi công khai trong các năm 1997 đến 2000, còn Daemen và Rijmen giải thích từng phần trong thiết kế của họ trong một cuốn sách [@daemen2002]. Các cận chính xác cho chế độ CBC và chế độ bộ đếm bắt nguồn từ Bellare, Desai, Jokipii và Rogaway [@bellare1997]. Vaudenay tìm ra tấn công dùng máy kiểm tra phần đệm năm 2002 [@vaudenay2002], và về sau tấn công này đã thành công với một số hệ thống được dùng hằng ngày.

## Đi tiếp từ đây

Mọi hệ mã của chương này che giấu một văn bản nhưng không ngăn được việc sửa đổi văn bản đó. Chương 4 thêm một thẻ xác thực vào mỗi bản mã, để bên nhận có thể loại bỏ những bản mã bị sửa. Trong chương này, Alice và Bob đã gặp nhau một lần và thỏa thuận một khóa. Chương 5 cho thấy hai người chưa bao giờ gặp nhau có được một khóa chung qua một đường truyền công khai như thế nào. Trong thực tế, một phương pháp khóa công khai cho một khóa như vậy, rồi một hệ mã của chương này mã hóa văn bản dài.

## Sách khác

[@katzlindell2020, Chương 3, 5, 6 và 7] chứng minh từng bước các kết quả về các chế độ và các hàm giả ngẫu nhiên, và trình bày DES, AES và thám mã vi sai. [@bonehshoup2023, Chương 3, 4 và 5] cho các cận chính xác với mọi cách dựng, kể cả với nhiều người dùng có nhiều khóa. [@daemen2002] là nguồn cho thiết kế của AES và cho phép đếm các hộp S hoạt động.
