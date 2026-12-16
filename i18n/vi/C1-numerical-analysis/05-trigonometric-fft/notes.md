---
title: "Ghi chú"
source: content/C1-numerical-analysis/05-trigonometric-fft/notes.md
source_hash: "d398f5a6"
translator: agent
reviewed_by: ""
---

## Lịch sử

C. F. Gauss dùng phép nội suy lượng giác vào năm 1805 để khớp quỹ đạo của các tiểu hành tinh Pallas và Juno từ các quan sát tại các bước góc bằng nhau. Trong cùng công trình không công bố đó, ông tính các hệ số bằng cách tách một biến đổi độ dài $N = N_1 N_2$ thành các biến đổi ngắn hơn, đó là ý tưởng của FFT. Công trình này chỉ xuất hiện vào năm 1866, trong toàn tập của ông, bằng tiếng Latinh và với một cách ký hiệu che khuất phương pháp. Heideman, Johnson và Burrus [@heideman1984] đã lần theo lịch sử này, và cả các phương pháp sau đó của C. Runge năm 1903, của G. C. Danielson và C. Lanczos năm 1942 và của I. J. Good năm 1958, mỗi phương pháp tìm lại một phần của ý tưởng.

J. W. Cooley và J. W. Tukey công bố thuật toán cho $N$ hợp số tổng quát vào năm 1965 [@cooley1965]. Các máy tính số thời đó làm cho nó hữu ích ngay lập tức, và trong vài năm, nó được dùng trong quang phổ học, tinh thể học, xử lý tín hiệu và giải phương trình đạo hàm riêng. Năm 1971, A. Schönhage và V. Strassen dùng nó để nhân các số nguyên có $n$ chữ số với $O(n \log n \log \log n)$ phép toán bit [@schonhage1971], và D. Harvey và J. van der Hoeven đạt được $O(n \log n)$ vào năm 2021 [@harvey2021]. Các phân tích sai số đầu tiên của FFT xuất hiện vào những năm 1960, và Higham [@higham2002] đưa ra cận của @sec:tgi-rounding cùng chứng minh của nó. Sự hội tụ nhanh của công thức hình thang cho các hàm tuần hoàn đã được biết đến từ thế kỷ mười chín, và Trefethen và Weideman [@trefethen2014] tổng quan lịch sử dài của nó.

## Đi tiếp từ đây

Chương 6 quay lại công thức hình thang tuần hoàn qua công thức Euler-Maclaurin, dẫn ra các công thức sai phân hữu hạn mọi bậc, và xây dựng cầu phương Clenshaw-Curtis trên các hệ số Chebyshev của @sec:tgi-chebyshev. Chương 8 gặp toán tử Laplace rời rạc, có ma trận trên một lưới tuần hoàn là ma trận tuần hoàn và được FFT chéo hóa, như @thm:tgi-convolution cho thấy. Chương 12 dùng các giá trị riêng $ik$ của đạo hàm phổ để chỉ ra vì sao các phép rời rạc hóa như vậy của phương trình đạo hàm riêng là cứng.

## Sách khác

Trefethen [@trefethen2019] tính các hệ số Chebyshev bằng FFT và giải thích mối liên hệ giữa phép nội suy Chebyshev và phép nội suy lượng giác trong các chương ngắn có kèm chương trình; @sec:tgi-chebyshev theo cách trình bày của ông. Higham [@higham2002] có một chương về độ chính xác của FFT, với cận @eq:tgi-fft-error và các thí nghiệm. Trefethen và Weideman [@trefethen2014] trình bày công thức hình thang cho các hàm tuần hoàn và trên đường thẳng thực, với nhiều ví dụ.
