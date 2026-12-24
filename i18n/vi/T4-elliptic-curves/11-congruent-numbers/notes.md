---
title: "Ghi chú"
source: content/T4-elliptic-curves/11-congruent-numbers/notes.md
source_hash: "0126a0dc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lịch sử của Dickson tập hợp các công trình ban đầu [@dickson1920, Chapter XVI]. Các học giả Ả Rập thế kỷ thứ mười đã hỏi những số nào là diện tích của các tam giác vuông hữu tỉ. Fibonacci tìm ra các số chính phương lập thành cấp số cộng với công sai 5 trong cuốn *Liber quadratorum* năm 1225 của ông. Ghi chú của Fermat về Diophantus VI.26 chứng minh, bằng phép xuống thang vô hạn, rằng không tam giác nào như vậy có diện tích là số chính phương. Con trai ông in ghi chú đó cùng ấn bản Diophantus năm 1670 [@fermat1670].

Bài báo năm 1952 của Heegner dùng các hàm modula để chứng tỏ rằng nhiều số nguyên tố trong các lớp 5 và 7 là số đồng dư [@heegner1952]. Cùng bài báo đó giải bài toán số lớp bằng một của Chương 10, và ban đầu nó không được chấp nhận. Birch và Stephens kiểm tra và mở rộng phương pháp, và Monsky hoàn tất chứng minh cho các số nguyên tố và các số gấp đôi của chúng. Bài báo năm 1983 của Tunnell nối bài toán với các dạng modula có trọng số $3/2$ [@tunnell1983]. Heath-Brown tìm ra phân phối của hạng Selmer [@heathbrown1993; @heathbrown1994], và Tian chứng minh định lý về số có nhiều ước nguyên tố [@tian2014]. Smith chứng minh rằng các số $n$ không có ước chính phương thuộc các lớp 1, 2 và 3 không là số đồng dư, trừ một tập có mật độ 0 [@smith2026; @smith2026b]. Năm 2026, Burungale và Tian chứng minh rằng $L(E_n, 1) \neq 0$ ngoài một tập như vậy [@burungaletian2026].

## Sách khác

Cuốn [@koblitz1993] được xây dựng quanh bài toán này. Chương I của nó bao quát các Mục 11.1 đến 11.3. Chương IV của nó chứng minh phần lớn định lý Tunnell, với lý thuyết các dạng modula có trọng số nửa nguyên. [@silverman2009, Chapter X] xem $y^2 = x^3 - n^2x$ như một ví dụ về phép xuống thang. Koblitz cũng in tam giác có diện tích 157 của Mục 11.3, do Zagier tính ra.

## Liên kết

T1, Chương 9 định nghĩa số đồng dư và chứng minh rằng 1 không là số đồng dư. Chương 5 tìm ra đường cong $E_n$ và chạy phép xuống thang 2 trên nó với $n \leq 50$. Chương 6 đếm các điểm của $y^2 = x^3 - x$, và Chương 10 cho công thức đứng sau @prop:cnum-twist-count. N5, Chương 12 định nghĩa hàm theta mà các tích của nó cho các số đếm của Tunnell, và A1, Chương 12 xem các dạng toàn phương $x^2 + 2y^2 + 8z^2$ cùng các dạng họ hàng của nó như các ma trận đối xứng.

## Đi tiếp từ đây

Chương 12 phát biểu giả thuyết Birch và Swinnerton-Dyer và định lý modula, những kết quả cho hàm L và số gốc dùng ở đây. T16 dựng các điểm Heegner và định lý Gross và Zagier, phương pháp của @prop:cnum-heegner và @prop:cnum-tian. Các dạng modula có trọng số nửa nguyên, công cụ trong chứng minh của Tunnell, nằm ngoài tập sách này, và [@koblitz1993, Chapter IV] là nơi để học chúng.
