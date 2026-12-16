---
title: "Tóm tắt"
source: content/D12-algorithms/04-data-structures/summary.md
source_hash: "900526c4"
translator: agent
reviewed_by: ""
---

- Một kiểu dữ liệu trừu tượng cố định các thao tác và tác động của chúng, và một cấu trúc dữ liệu cho chúng các chi phí. Từ điển có Search, Insert và Delete (@def:dst-dictionary), và hàng đợi ưu tiên có Insert, Min, ExtractMin và DecreaseKey (@def:dst-priority-queue).
- Một đống min nhị phân với một mảng vị trí làm DecreaseKey và Insert với nhiều nhất $\lfloor \log_2 n \rfloor$ phép so sánh, và ExtractMin với nhiều nhất $2 \lfloor \log_2 n \rfloor$ (@alg:dst-decrease-key, @prop:dst-heap-ops). Khi đó thuật toán Dijkstra chạy trong $O((n + m) \log n)$ bước, và trong $O(m + n \log n)$ với một đống Fibonacci. Đống nhị thức trộn trong $O(\log n)$ bước (@prop:dst-binomial-union).
- Một cây tìm kiếm nhị phân làm mỗi thao tác trong $O(h)$ bước với chiều cao $h$ (@def:dst-bst, @alg:dst-bst-delete), và phép duyệt trung thứ tự của nó liệt kê các khóa theo thứ tự (@prop:dst-inorder). Một thứ tự chèn ngẫu nhiên cho độ sâu trung bình $2(1 + 1/n)H_n - 4 = 2 \ln n + O(1)$ (@prop:dst-random-bst-depth), và các khóa đã sắp xếp cho một đường đi.
- Phép quay giữ nguyên dãy trung thứ tự (@prop:dst-rotation). Một cây AVL có chiều cao $h$ có ít nhất $F_{h+3} - 1$ nút, nên $h < 1.45 \log_2(n + 2)$ (@def:dst-avl, @thm:dst-avl-height), và một lần chèn làm nhiều nhất hai phép quay (@alg:dst-avl-insert).
- Một cây đỏ đen có chiều cao nhiều nhất $2 \log_2(n + 1)$ (@def:dst-red-black, @thm:dst-red-black-height). Nó mã hóa một cây 2-3-4, và cây B tổng quát hóa các cây này cho các khối bộ nhớ.
- Một bảng băm với nối chuỗi và một hàm từ một họ phổ quát có độ dài chuỗi trung bình nhiều nhất $\alpha$ với các khóa không có và $1 + \alpha$ với các khóa có trong bảng (@def:dst-universal-family, @thm:dst-chaining, @alg:dst-chain-table). Họ $((ax + b) \bmod p) \bmod m$ là phổ quát (@thm:dst-universal).
- Địa chỉ mở giữ các khóa trong các ô và xóa bằng các dấu (@alg:dst-linear-probing). Với băm đều, một phép tìm kiếm không thành công làm nhiều nhất $1/(1 - \alpha)$ lần dò theo kỳ vọng (@thm:dst-open-addressing), và dò tuyến tính làm khoảng $\frac12 (1 + 1/(1 - \alpha)^2)$.
- Trong Lean, `Std.HashMap` và `Std.TreeMap` là các từ điển với các bổ đề như `Std.HashMap.getElem?_insert`. Batteries có đống nhị phân và đống nhị thức, và cận Fibonacci $N(h) + 1 = F_{h+3}$ của cây AVL được chứng minh bằng `Nat.fib_add_two`.
