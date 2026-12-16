---
title: "Ghi chú"
source: content/D12-algorithms/03-divide-conquer/notes.md
source_hash: "0bd8211e"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. Karatsuba tìm ra phương pháp của mình năm 1960, và bài báo cùng Yu. Ofman xuất hiện năm 1962 [@karatsuba1962]. Năm 1963, A. L. Toom tách các số thành nhiều phần hơn [@knuth1997, Section 4.3.3]. Năm 1965, J. W. Cooley và J. W. Tukey công bố biến đổi Fourier nhanh [@cooley1965]. Sau đó M. T. Heideman, D. H. Johnson và C. S. Burrus tìm thấy cùng ý tưởng này trong một ghi chép của C. F. Gauss từ khoảng năm 1805 [@heideman1984]. Năm 1969, V. Strassen nhân các ma trận bằng bảy tích khối [@strassen1969]. Năm 1971, A. Schönhage và V. Strassen dùng phép biến đổi để nhân các số nguyên [@schonhage1971], và năm 2021, D. Harvey và J. van der Hoeven đạt tới $O(n \log n)$ [@harvey2021]. Năm 1980, J. L. Bentley, D. Haken và J. B. Saxe đưa ra một phương pháp tổng quát cho các hệ thức truy hồi chia để trị [@bentley1980]. Năm 1998, M. Akra và L. Bazzi giải các hệ thức truy hồi có các phần với kích thước khác nhau [@akra1998].

## Đi tiếp từ đây

Chương 8 chuyển sang quy hoạch động, nơi các phần của một bài toán chồng lên nhau và một bảng thay thế đệ quy. A2 xem phép biến đổi là một ánh xạ unita của $\mathbb{C}^n$, và trình bày số mũ của phép nhân ma trận. T1 chứng minh rằng mỗi số nguyên tố có một căn nguyên thủy, như số 3 với số nguyên tố 998244353 của @sec:dac-fft.

## Sách khác

T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022] trình bày chia để trị, phương pháp Strassen và các hệ thức truy hồi Akra-Bazzi trong Chapter 4, và FFT trong Chapter 30. D. E. Knuth [@knuth1997, Section 4.3.3] trình bày phép nhân nhanh các số nguyên, với phương pháp Toom và phép biến đổi. R. Crandall và C. Pomerance [@crandall2005, Chapter 9] trình bày phép nhân nhanh các số nguyên dài, từ phương pháp Karatsuba đến các phép biến đổi theo môđun các số nguyên tố.
