---
title: "Ghi chú"
source: content/C6-signal-processing/03-discrete-fourier-transform/notes.md
source_hash: "a6095e0f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1965, Cooley và Tukey công bố phép biến đổi cho một độ dài là tích của các thừa số [@cooley1965]. Ý tưởng này có từ trước đó. Một ghi chép của Gauss vào khoảng năm 1805, không được công bố khi ông còn sống, đã có một phương pháp như vậy, như Heideman, Johnson và Burrus chỉ ra [@heideman1984]. Stockham dùng biến đổi nhanh cho các tích chập dài năm 1966 [@stockham1966]. Rader xét các độ dài nguyên tố năm 1968 [@rader1968], và Bluestein xét mọi độ dài năm 1970 [@bluestein1970]. Duhamel và Hollmann mô tả cơ số tách năm 1984 [@duhamelhollmann1984]. Một bài báo năm 1978 của Harris so sánh nhiều cửa sổ bằng những số đo chung, và nó dùng phép thử với một âm yếu bên cạnh một âm mạnh [@harris1978].

Schuster đưa ra chu kỳ đồ năm 1898, để kiểm định một chu kỳ 26 ngày mà người ta cho là có trong thời tiết [@schuster1898]. Ông đã hỏi sự ngẫu nhiên có thể tạo ra một tung độ lớn đến đâu. Năm 1929, Fisher tìm ra phân phối chính xác của tung độ lớn nhất chia cho tổng của mọi tung độ [@fisher1929]. Welch lấy trung bình trên các đoạn chồng lên nhau năm 1967 [@welch1967].

Strang đề xuất các tiền điều kiện tuần hoàn năm 1986 [@strang1986]. Chan và Strang chứng minh năm 1989 rằng các trị riêng tụ lại quanh 1 [@chanstrang1989].

## Đi tiếp từ đây

Chương 4 thiết kế các bộ lọc, và @alg:fftp-overlap-add chạy chúng trên các tín hiệu dài. Chương đó cũng xét nhiễu không trắng. Chương 10 chỉ đo một vài con số của một tín hiệu thưa, trong đó có những phần tử của biến đổi của nó.

Về biến đổi nhanh với các thời điểm lấy mẫu không đều (@sec:smpl-irregular), hãy xem cuốn sách của Plonka, Potts, Steidl và Tasche [@plonka2023].

## Sách khác

[@oppenheimschafer2010, Chapters 8 to 10] trình bày phép biến đổi, các thuật toán của nó và việc phân tích tín hiệu bằng cửa sổ, với nhiều ví dụ từ kỹ thuật. [@golubvanloan2013, Chapter 4] có các phương pháp trực tiếp cho các hệ Toeplitz và nói thêm về ma trận tuần hoàn. Chứng minh của @thm:fftp-rounding theo dàn ý của [@higham2002, Chapter 24], nơi bạn cũng tìm thấy các hệ tuần hoàn có sai số làm tròn.

Mathlib có phép biến đổi trên $\mathbb{Z}/N\mathbb{Z}$ dưới tên `ZMod.dft`, với tổng trong `ZMod.dft_apply` và biến đổi hai lần trong `ZMod.dft_dft` [@mathlib2026]. Các ma trận tuần hoàn là `Matrix.circulant`, và `Matrix.circulant_mul` nói rằng tích của chúng là tuần hoàn. Phân phối chuẩn tắc trên một không gian Euclid là `ProbabilityTheory.stdGaussian`. Chúng tôi không tìm thấy biến đổi nhanh nào, phát biểu nào giống như @thm:fftp-bluestein và chu kỳ đồ nào trong Mathlib. Một mô-đun Lean cho chương này sẽ là `Math3/C6/Ch03DiscreteFourier.lean`.
