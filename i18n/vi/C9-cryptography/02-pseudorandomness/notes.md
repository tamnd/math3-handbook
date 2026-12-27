---
title: "Ghi chú"
source: content/C9-cryptography/02-pseudorandomness/notes.md
source_hash: "0038d77a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Yao định nghĩa tính giả ngẫu nhiên bằng các phép thử hiệu quả vào năm 1982, và ông chỉ ra rằng phép thử bit kế tiếp là đủ [@yao1982]. Blum và Micali dựng bộ sinh không dự đoán được đầu tiên, từ lôgarit rời rạc và bit của @exr:owfn-discrete-log [@blummicali1984]. Blum, Blum và Shub thay phép lũy thừa bằng một phép bình phương [@blumblumshub1986]. Goldreich, Goldwasser và Micali định nghĩa hàm giả ngẫu nhiên và dựng chúng bằng cây của @sec:owfn-functions [@goldreichgoldwassermicali1986]. Feistel thiết kế các vòng của ông tại IBM vào đầu những năm 1970 cho hệ mã Lucifer, hệ mã dẫn tới DES. Luby và Rackoff chứng minh rằng ba vòng cho một hoán vị giả ngẫu nhiên [@lubyrackoff1988]. Goldreich và Levin tìm ra một bit lõi cứng cho mọi hàm một chiều [@goldreichlevin1989]. Håstad, Impagliazzo, Levin và Luby khép kín vòng tròn bằng một bộ sinh từ một hàm một chiều bất kỳ [@hill1999].

## Đi tiếp từ đây

Chương 3 mã hóa nhiều thông điệp bằng một hàm giả ngẫu nhiên và cho kẻ tấn công quyền xin các bản mã. Chương 4 dựng các mã xác thực từ cùng các hàm đó. Chương 8 bắt đầu với chữ ký của Lamport, loại chữ ký chỉ cần một hàm một chiều. Các bộ sinh của P1, Chương 13 phục vụ việc mô phỏng, nơi không ai tấn công chúng. Một tập sau về tính giả ngẫu nhiên trong tính toán, D16, có thể dùng các bộ sinh của chương này.

## Sách khác

[@katzlindell2020, Chương 8] chứng minh cùng chuỗi các cách dựng này với đầy đủ chi tiết. [@bonehshoup2023, Chương 3 và 4] trình bày bộ sinh, hàm giả ngẫu nhiên và mã khối với các cận chính xác và các phép tấn công. [@goldreich2001, Chương 2 và 3] là tài liệu tham khảo chuẩn về hàm một chiều, vị từ lõi cứng và bộ sinh giả ngẫu nhiên, có chứng minh của @prop:owfn-weak-strong.
