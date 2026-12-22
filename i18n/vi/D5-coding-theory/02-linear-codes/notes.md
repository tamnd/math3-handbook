---
title: "Ghi chú"
source: content/D5-coding-theory/02-linear-codes/notes.md
source_hash: "8445b72f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1950 của Hamming đã mô tả một mã bằng các phép kiểm tra chẵn lẻ của nó, và đọc vị trí của lỗi từ các phép kiểm tra thất bại [@hamming1950]. D. Slepian nghiên cứu các mã tuyến tính nhị phân dưới dạng các nhóm con của $\mathbb{F}_2^n$ năm 1956 và gọi chúng là các bảng chữ cái nhóm [@slepian1956]. Ông dùng bảng chuẩn và chứng minh rằng nó cho bộ giải mã tốt nhất cho kênh nhị phân đối xứng.

E. R. Berlekamp, R. J. McEliece và H. C. A. van Tilborg chứng minh năm 1978 rằng việc giải mã các mã tuyến tính là NP-khó [@berlekamp1978]. Họ bắt đầu từ bài toán ghép bộ ba, một bài toán trong danh sách của R. M. Karp [@karp1972]. Hệ mật của McEliece trong cùng năm dùng một mã Goppa được giấu có độ dài 1024 với 50 lỗi được cố ý thêm vào [@mceliece1978].

## Đi tiếp từ đây

Chương 3 nghiên cứu các mã có ma trận kiểm tra gồm mọi cột khác không, sai khác một bội, và mã Golay tự đối ngẫu độ dài 24. Chương 4 dùng hai mô hình ngẫu nhiên của @sec:lcod-counting để chứng minh rằng có các mã tuyến tính tốt.

## Sách khác

[@vanlint1999, Chapter 3] và [@roth2006, Chapter 2] trình bày các mã tuyến tính theo cùng các bước. [@macwilliams1977, Chapter 1] có thêm về bảng chuẩn. [@huffmanpless2003, Chapter 1] nói nhiều hơn về sự tương đương và các mã tự đối ngẫu.
