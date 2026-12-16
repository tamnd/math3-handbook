---
title: "Ghi chú"
source: content/C1-numerical-analysis/09-eigenvalue-computation/notes.md
source_hash: "b3e83ef7"
translator: agent
reviewed_by: ""
---

## Lịch sử

C. G. J. Jacobi tính các giá trị riêng của một ma trận đối xứng nảy sinh từ lý thuyết các hành tinh vào năm 1846 bằng các phép quay phẳng [@jacobi1846], đây là phương pháp xuất hiện sớm nhất trong chương này. R. von Mises và H. Pollaczek-Geiringer mô tả phương pháp lũy thừa vào năm 1929, trong một bài báo về các phương pháp thực hành giải phương trình [@misespollaczek1929]. Phép lặp nghịch đảo và thương Rayleigh được dùng trong các thập niên 1940 và 1950, và A. M. Ostrowski chứng minh tốc độ bậc ba của phép lặp thương Rayleigh với các ma trận đối xứng trong một loạt bài báo bắt đầu từ năm 1957 [@ostrowski1957]. F. L. Bauer và C. T. Fike đưa ra cận của họ cho các giá trị riêng của một ma trận bị nhiễu vào năm 1960 [@bauerfike1960].

A. S. Householder chỉ ra vào năm 1958 cách các phép phản xạ đưa một ma trận về dạng tam giác [@householder1958], và cũng các phép phản xạ đó đưa một ma trận đối xứng về dạng ba đường chéo, sau đó số đếm Sturm và phép chia đôi tìm các giá trị riêng của nó. J. G. F. Francis ở Anh [@francis1961; @francis1962] và V. N. Kublanovskaya ở Liên Xô [@kublanovskaya1962] tìm ra thuật toán QR một cách độc lập vào khoảng năm 1960. Nó thay thế thuật toán LR của H. Rutishauser, thuật toán này dùng các nhân tử tam giác và có thể thất bại. Francis cũng đưa ra phép dịch kép ẩn. J. H. Wilkinson phân tích mọi phương pháp này trong cuốn sách năm 1965 của ông [@wilkinson1965], và năm 1968 ông chứng minh rằng thuật toán QR với phép dịch của ông luôn hội tụ trên một ma trận ba đường chéo đối xứng [@wilkinson1968].

I. J. Good đưa ra ma trận đồng hành Chebyshev (colleague matrix) vào năm 1961 [@good1961], và G. H. Golub và J. H. Welsch tính các quy tắc Gauss từ các giá trị riêng vào năm 1969 [@golub1969]. A. Edelman và H. Murakami chỉ ra vào năm 1995 rằng các nghiệm tính từ ma trận đồng hành là ổn định ngược theo các hệ số [@edelmanmurakami1995].

## Đi tiếp từ đây

Tập C3, Đại số tuyến tính số, trình bày đầy đủ bài toán giá trị riêng. Nó chứng minh bước QR ẩn, và đưa ra phương pháp chia để trị cùng các phương pháp nhanh khác cho các ma trận ba đường chéo đối xứng, và phân tích giá trị kỳ dị bằng phương pháp của Golub và Kahan. Các phương pháp Lanczos và Arnoldi của nó tìm một vài giá trị riêng của một ma trận thưa lớn từ các không gian Krylov của Chương 8. Chương 12 dùng các giá trị riêng của ma trận Jacobi để quyết định một hệ phương trình vi phân có cứng hay không.

## Sách khác

Parlett [@parlett1998] là sách chuẩn về bài toán đối xứng, với các chứng minh đầy đủ về phép lặp thương Rayleigh, QR và phép chia đôi. Wilkinson [@wilkinson1965] vẫn là nguồn cho phân tích sai số của mọi phương pháp cổ điển. Trefethen và Bau [@trefethenbau1997] cho một trình bày ngắn và rõ ràng trong các Bài giảng 24 đến 31 của họ, và Golub và Van Loan [@golubvanloan2013] đưa ra các thuật toán cùng với chi phí của chúng.
