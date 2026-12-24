---
title: Tóm tắt
source: content/D11-olympiad-combinatorics/08-colouring-tiling/summary.md
source_hash: "aa47c4a4"
translator: agent
reviewed_by: ""
---

- Một lập luận tô màu tô các ô, tìm một đại lượng mà mỗi mảnh lát cộng thêm theo một cách cố định, và so sánh tổng với giá trị trên bảng. Mỗi quân domino phủ một ô tối và một ô sáng, nên bàn cờ bị cắt góc không lát được (@ex:tile-mutilated).
- Một cách tô màu chứng minh rằng không có cách lát nào. Chiều ngược lại cần một phép xây dựng. Bàn cờ vua bớt một ô tối và một ô sáng luôn lát được, bằng cách cắt một đường đi khép kín qua mọi ô (@thm:tile-gomory).
- Cách tô màu $(x + y) \bmod k$ cho thấy các thanh $1 \times k$ lát được bảng $a \times b$ khi và chỉ khi $k$ chia hết $a$ hoặc $b$ (@thm:tile-bars). Một cách tô màu thứ hai dọc theo các đường chéo kia xác định vị trí của một ô bị thiếu (@ex:tile-monomino).
- Các tromino chữ L lát được bảng cạnh $2^n$ bớt một ô bất kỳ, bằng quy nạp trên bốn phần tư (@thm:tile-tromino). Mỗi tetromino chữ T làm lệch sự cân bằng của bàn cờ vua đi 2, nên một cách lát có một số chẵn mảnh như vậy và $8$ chia hết $mn$ (@prop:tile-t-tetromino).
- Một trọng số bằng 0 trên mọi mảnh lát thì bằng 0 trên mọi bảng đã được lát (@prop:tile-weights). Trọng số phức $\omega^{x + y}$ biến việc đếm màu thành hai tổng cấp số nhân. Một bàn cờ nửa đơn vị chứng minh rằng một hình chữ nhật được cắt thành các hình chữ nhật có một cạnh nguyên thì có một cạnh nguyên (@thm:tile-integer-side).
- Một cách tô màu mà mỗi nước đi thay đổi theo một cách đã biết là một bất biến của các nước đi. Cách tô màu $(x + y) \bmod 3$ giải quyết trò chơi một người của IMO 1993 (@prop:tile-solitaire), và hai cách tô màu cùng nhau loại trừ một hành trình khép kín của quân mã trên bốn hàng (@prop:tile-knight).
- Các cách lát bằng domino của bảng hai hàng được đếm bằng các số Fibonacci. Các cách lát của bảng ba hàng thỏa $T(3, n) = 4 T(3, n - 2) - T(3, n - 4)$, nhờ một phép đếm thứ hai cho bảng bớt một góc (@prop:tile-three-by-n). Một chương trình lấp từng cột một đếm được các cách lát của mọi bảng (@alg:tile-count), và công thức của Kasteleyn, Temperley và Fisher cho chúng dưới dạng một tích các cosin.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T(m, n)$ | số cách lát bằng domino của bảng $m$ hàng và $n$ cột | @sec:tile-counting |
