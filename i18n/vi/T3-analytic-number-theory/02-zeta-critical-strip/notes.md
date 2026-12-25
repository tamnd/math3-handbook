---
title: "Ghi chú"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/notes.md
source_hash: "1cf17368"
translator: agent
reviewed_by: ""
---

## Lịch sử

Công trình năm 1859 của Riemann đưa ra hàm $\zeta(s)$ với $s$ phức [@riemann1859]. Trong đó có phương trình hàm, hàm $\xi$, tích của hàm này theo các không điểm và giả thuyết về các không điểm. Với công thức tích, công trình này chỉ nêu rất ít lập luận chứng minh. Hadamard chứng minh công thức này vào năm 1893 bằng lý thuyết của ông về các hàm nguyên [@hadamard1893]. Von Mangoldt đưa ra một chứng minh cho công thức của Riemann về số các số nguyên tố, một công thức chứa các không điểm, vào năm 1895 [@vonmangoldt1895].

Phragmén và Lindelöf công bố mở rộng của họ cho nguyên lý cực đại vào năm 1908 [@phragmenlindelof1908]. Cùng năm đó Lindelöf dùng nó để chặn $\zeta$ trong dải tới hạn [@lindelof1908]. Gram tính mười lăm không điểm vào năm 1903 bằng công thức Euler-Maclaurin [@gram1903]. Năm 1932 Siegel công bố những gì ông tìm thấy trong các bản thảo của Riemann ở Göttingen, cùng với công thức @eq:anzf-riemann-siegel [@siegel1932]. Bài báo của Apéry về $\zeta(3)$ ra đời năm 1979 [@apery1979].

## Đi tiếp từ đây

Chương 3 chỉ cần một phần nhỏ của chương này: $\zeta$ không có không điểm trên $\sigma = 1$, và độ lớn của nó ở gần đường thẳng này. Chương 6 kết hợp @cor:anzf-log-derivative và @cor:anzf-gamma-size, và tìm được một miền không có không điểm ở bên trái $\sigma = 1$. Chương 7 đếm các không điểm và viết $\psi(x)$ thành một tổng theo chúng. Chương 4 lặp lại Mục 2.2 và 2.4 cho các hàm L của các đặc trưng. Mục 10.6 có trung bình bình phương trên đường tới hạn. Chương 12 nói về giả thuyết Riemann và giả thuyết Lindelöf.

## Sách khác

Cuốn sách của Titchmarsh là tác phẩm chuẩn về nội dung của chương này [@titchmarsh1986]: Chương 2 về phương trình hàm, Chương 4 và 5 về phép xấp xỉ và độ tăng, và Chương 7 về các giá trị trung bình. Cuốn sách của Davenport ngắn hơn và đi thẳng tới các số nguyên tố [@davenport2000, Chương 8 đến 12]. Edwards đi theo công trình của Riemann [@edwards1974], và nói nhiều nhất về việc tính toán.

Mathlib có một phần của chương này [@mathlib2026]. Công thức Poisson với một giả thiết về độ giảm là `Real.tsum_eq_tsum_fourier_of_rpow_decay`, và @thm:anzf-phragmen-lindelof là `PhragmenLindelof.vertical_strip`. Các không điểm tầm thường có trong `riemannZeta_eq_zero_iff_of_re_nonpos`. Tập mọi không điểm là `riemannZetaZeros`, và `isDiscrete_riemannZetaZeros` nói rằng tập này rời rạc. Hàm $Z(t)$ là `hardyZ`. Công thức Stirling với $z$ phức, cận theo tính lồi và tích theo các không điểm vẫn cần các chứng minh hình thức. Một mô-đun Lean cho chương này sẽ là `Math3/T3/Ch02ZetaStrip.lean`.
