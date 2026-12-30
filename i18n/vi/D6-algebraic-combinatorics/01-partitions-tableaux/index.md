---
title: "Phân hoạch, bảng Young và công thức độ dài móc"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/index.md
source_hash: "9ab6949f"
translator: agent
reviewed_by: ""
---

Một bảng Young là một bảng số nhỏ có thứ tự trong các hàng và trong các cột của nó. Các bảng Young đếm các thứ tự của phiếu bầu, các đường đi, các đặc trưng, và trong các chương sau là các tích của đa thức. Chương này nghiên cứu chúng chỉ bằng phép đếm. Chương kết thúc bằng một chứng minh mới của công thức độ dài móc: một song ánh tháo rời một bảng số dọc theo các đường đi, và độ dài của các đường đi là các độ dài móc.

::: figure fig:ptab-ballots {fig=d6-ptab-ballots width=0.8}
Các phiếu A, B, A, C, A, B được đếm lần lượt từng phiếu. Ba đường cho biết A, B và C có bao nhiêu phiếu sau mỗi bước. Đường của A không bao giờ xuống dưới đường của B, và đường của B không bao giờ xuống dưới đường của C.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- chuyển qua lại giữa các dãy lá phiếu, các đường đi trong dàn Young và các bảng Young chuẩn, và cho biết độ dài của mọi xích bão hòa;
- làm việc với các bảng Young lệch và trọng số của chúng, và chứng minh bằng phép đối hợp của Bender và Knuth rằng số bảng Young ứng với một trọng số không phụ thuộc vào thứ tự của trọng số đó;
- suy ra $\sum (f^\lambda)^2 = n!$ và số phép đối hợp trong $S_n$ từ hệ thức $DU - UD = 1$;
- thực hiện song ánh của Hillman và Grassl theo cả hai chiều, và dùng nó để chứng minh công thức độ dài móc;
- giải thích vì sao các hình dạng lệch không có công thức dạng tích, và dùng công thức của Naruse thay vào chỗ đó.

## Kiến thức cần có

Bạn cần các [[integer-partition|phân hoạch số nguyên]] và các phân hoạch liên hợp của chúng từ D1 (@def:integer-partition, @def:conjugate-partition). Từ D2, bạn cần các [[lattice-order|dàn]] (@def:mob-lattice), các [[involution|phép đối hợp]] và các [[ordinary-generating-function|hàm sinh]]. Từ A8, bạn cần các [[young-diagram|biểu đồ Young]] và các [[standard-young-tableau|bảng Young chuẩn]] (@def:symr-young-diagram, @def:ytab-standard). Công thức độ dài móc có một chứng minh trong A8 bằng một bước ngẫu nhiên (@thm:ytab-hook-length). Bạn không cần chứng minh đó, và không có đặc trưng nào của một nhóm xuất hiện trong các chứng minh của chương này.
