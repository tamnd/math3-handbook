---
title: "Ghi chú"
source: content/F5-computability/12-kolmogorov-complexity/notes.md
source_hash: "e53a1a04"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1964, Solomonoff định nghĩa độ phức tạp của một xâu qua các chương trình ngắn nhất của nó, làm nền tảng cho suy diễn quy nạp [@solomonoff1964]. Năm 1965, Kolmogorov đề xuất nó như một độ đo thông tin [@kolmogorov1965], và Chaitin tìm ra nó một cách độc lập [@chaitin1966]. Martin-Löf định nghĩa các dãy ngẫu nhiên bằng các phép kiểm định hiệu quả [@martinlof1966]. Năm 1974, Chaitin chứng minh định lý bất toàn của ông [@chaitin1974]. Levin và Chaitin đưa ra độ phức tạp không tiền tố, và Chaitin đưa ra số $\Omega$ [@levin1974; @chaitin1975]. Hennie chặn các máy một băng bằng các dãy lần qua [@hennie1965].

## Đi tiếp từ đây

Chương 13 biến các tập c.e. thành các phương trình Diophantus, và Chương 14 đo các phép tính theo thời gian. F21 xây dựng lý thuyết các dãy ngẫu nhiên dựa trên $K$ và $\Omega$.

## Sách khác

[@li2019] là tài liệu tham khảo chuẩn, với phương pháp không nén được và nhiều ứng dụng. [@mathlib2026] không có độ phức tạp Kolmogorov. Nó có `Nat.geomSum_eq` và `Nat.geomSum_lt`, các phép đếm đằng sau @thm:kolm-incompressible.
