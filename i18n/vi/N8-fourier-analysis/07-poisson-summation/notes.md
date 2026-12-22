---
title: "Ghi chú"
source: content/N8-fourier-analysis/07-poisson-summation/notes.md
source_hash: "943a701e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bản khảo cứu năm 1823 của Poisson có công thức cho hàm Gauss, tức là quy luật của hàm theta. Ông tìm ra nó khi ước lượng phần dư trong công thức tính tổng của Euler và Maclaurin [@poisson1823; @kosmann2022, Section 2.5]. Cuốn sách năm 1829 của Jacobi biểu diễn các hàm eliptic qua các hàm theta [@jacobi1829], và các bài giảng sau này của ông xuất phát từ các chuỗi theta. Riemann lấy quy luật này từ Jacobi cho chứng minh thứ hai của ông về phương trình hàm [@riemann1859], và [@edwards1974] giải thích cả hai chứng minh.

Gauss phỏng đoán dấu của tổng của ông năm 1801 và chứng minh nó năm 1805. Chứng minh, công bố năm 1811, mang tính đại số và dùng các đa thức nay gọi là các hệ số $q$-nhị thức [@gauss1811].

E. T. Whittaker nghiên cứu năm 1915 chuỗi @eq:psum-sampling, mà ông gọi là hàm chính yếu (cardinal function) [@whittaker1915]. Kotelnikov chứng minh các định lý lấy mẫu cho truyền thông trong một bài báo gửi một hội nghị Liên Xô năm 1933 [@kotelnikov1933]. Bài báo năm 1949 của Shannon làm cho định lý được biết đến rộng rãi. Ông gọi sự kiện này là kiến thức chung trong ngành truyền thông, và đặt tên cho khoảng $\frac{1}{2F}$ theo Nyquist [@shannon1949b].

## Đi tiếp từ đây

Chương 8 đọc @eq:psum-poisson-zero như phát biểu rằng lược Dirac là biến đổi của chính nó. Chương 9 bàn về các nhóm abel hữu hạn và biến đổi Fourier nhanh. Chương 11 trở lại với các hàm có băng tần giới hạn và hỏi một hàm và biến đổi của nó có thể cùng tập trung đến mức nào.

## Sách khác

[@steinshakarchi2003a, Chapter 5] chứng minh công thức cho các hàm Schwartz, với các hàm theta và zeta làm ứng dụng. [@katznelson2004, Chapter VI] trình bày nó với các giả thiết yếu hơn.

Mathlib có phần 2 của @prop:psum-periodization-coefficients dưới tên `Real.fourierCoeff_tsum_comp_add`, cho $f$ liên tục mà các bản tịnh tiến của nó có, trên mỗi tập compact, các giá trị lớn nhất với tổng hữu hạn. Nó không bao gồm toàn bộ $L^1$. Mathlib có @thm:psum-poisson dưới các tên `Real.tsum_eq_tsum_fourier_of_rpow_decay` và `SchwartzMap.tsum_eq_tsum_fourier` [@mathlib2026]. Hàm theta là `jacobiTheta`, với quy luật `jacobiTheta_S_smul`. Hàm hai biến là `jacobiTheta₂`, với `jacobiTheta₂_functional_equation`. Chúng tôi không tìm thấy trong Mathlib định lý lấy mẫu, công thức cho một dàn tổng quát hay giá trị của $G(N)$. Một mô-đun Lean cho chương này sẽ là `Math3/N8/Ch07PoissonSummation.lean`.
