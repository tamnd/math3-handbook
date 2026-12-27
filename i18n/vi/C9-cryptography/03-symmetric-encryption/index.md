---
title: "Mã hóa đối xứng"
source: content/C9-cryptography/03-symmetric-encryption/index.md
source_hash: "8288c5ed"
translator: agent
reviewed_by: ""
---

Hai người có chung một khóa 256 bit. Khóa này viết vừa trên một dòng giấy. Họ muốn gửi cho nhau hàng gigabyte, trong nhiều năm. Đệm dùng một lần sẽ cần một bit khóa mới cho mỗi bit văn bản. Vì vậy họ kéo dài khóa ngắn thành một dãy đệm dài. Cách này dùng được, cho đến khi có người dùng cùng một dãy đệm cho hai thông điệp. @fig:symc-two-time cho thấy điều gì xảy ra khi đó.

::: figure fig:symc-two-time {fig=c9-symc-two-time width=1.0}
Hai bức ảnh được mã hóa bằng cùng một dãy đệm. Các bản mã (a) và (b) trông như nhiễu, và mỗi bản mã đều an toàn khi chỉ có một mình nó. Phép xor (c) của hai bản mã không còn chứa dãy đệm. Kết quả là phép xor của hai bức ảnh, và mắt người tách được hai bức ảnh ngay lập tức.
:::

Chương này dựng các hệ mã dùng được một khóa ngắn nhiều lần. Chương bắt đầu bằng một định nghĩa an toàn cho phép kẻ tấn công chọn các thông điệp. Sau đó chương lấy một mã khối, AES, và chỉ ra cách dùng nó cho các văn bản dài, kèm theo một chứng minh. Tiếp theo, kẻ tấn công có thêm sức mạnh. Kẻ tấn công sửa các bản mã, tìm khóa và theo dõi các hiệu qua các vòng. Mỗi cuộc tấn công ở đây giải thích một quy tắc thiết kế.

## Mục tiêu

Sau chương này, bạn có thể:

- mã hóa bằng một mã dòng, và nói vì sao không dãy đệm nào được dùng hai lần;
- định nghĩa độ an toàn trước tấn công chọn bản rõ, và chứng minh độ an toàn này cho phép mã hóa bằng một hàm giả ngẫu nhiên;
- tính bằng tay một vòng của AES, và chứng minh hai tính chất của hộp S và của ma trận của AES giúp chống lại các hiệu;
- chọn giữa các chế độ hoạt động, và tính từ kích thước khối xem một khóa được phép mã hóa bao nhiêu dữ liệu;
- chỉ ra rằng một hệ mã không có xác thực cho phép kẻ tấn công sửa, và thậm chí đọc, một thông điệp;
- giải thích vì sao mã hóa kép chỉ thêm một bit an toàn;
- tìm các bit của khóa vòng cuối của một hệ mã nhỏ từ các hiệu, và chặn xác suất thành công của cùng cuộc tấn công đó trên bốn vòng của AES.

## Kiến thức cần có

Từ Chương 1 bạn cần các hệ mã và đệm dùng một lần (@def:secd-cipher, @thm:secd-one-time-pad), trò chơi một thông điệp (@def:secd-one-message), lợi thế (@prop:secd-two-forms, @def:secd-distinguisher), lập luận lai (@thm:secd-hybrid), các phép quy dẫn (@def:secd-reduction) và bổ đề về hiệu (@lem:secd-difference). Các bộ sinh giả ngẫu nhiên, các hàm giả ngẫu nhiên, các hoán vị giả ngẫu nhiên và các mạng Feistel là chủ đề của Chương 2. Chương này nhắc lại từng khái niệm đó là gì, ở chỗ cần đến nó. Từ A5 bạn cần [[finite-field|trường]] có 256 phần tử (@def:ffld-finite-field) và các phép tính trong trường đó (@alg:ffld-arith). Từ D1 bạn cần bài toán ngày sinh (@prop:birthday). Mục cuối dùng các mã tuyến tính của D5.
