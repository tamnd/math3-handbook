---
title: "Đi tiếp từ đây"
source: content/N8-fourier-analysis/99-back/02-n8-where-next.md
source_hash: "da822613"
translator: agent
reviewed_by: ""
---

Giờ đây bạn có thể tính hệ số Fourier và biến đổi Fourier, và quyết định khi nào một chuỗi Fourier hội tụ và hội tụ theo nghĩa nào. Bạn có thể lấy tổng một chuỗi bằng các nhân của Fejér và Poisson, và bạn có thể dùng đẳng thức Parseval và định lý Plancherel. Bạn có thể chứng minh công thức tổng Poisson và tính biến đổi của một phân bố ôn hòa. Bạn đã gặp biến đổi trên các nhóm abel hữu hạn cùng với biến đổi Fourier nhanh, đối ngẫu Pontryagin, các nguyên lý bất định, và những ứng dụng đầu tiên của biến đổi vào phương trình vi phân. Những kỹ năng này mở ra nhiều con đường.

## N9 Phương trình đạo hàm riêng và N11 Phương trình eliptic

Chương 12 đã giải phương trình nhiệt, phương trình sóng và phương trình Laplace trên $\mathbb{R}^n$ và trong một nửa mặt phẳng, nơi biến đổi biến mỗi đạo hàm thành một phép nhân. N9 giải ba phương trình mẫu đó cả trên các miền có biên. Cột mốc của nó giải bài toán Dirichlet trong một hình cầu bằng công thức Poisson, phương trình nhiệt bằng nhân nhiệt và phương trình sóng trong $\mathbb{R}^3$ bằng công thức Kirchhoff. Nó cần N4 Phương trình vi phân thường cùng với sách này. N11 bắt đầu từ N9 và nghiên cứu nghiệm yếu của các phương trình eliptic trong các không gian Sobolev, chẳng hạn các không gian $H^s$ của Mục 8.7. Cột mốc của nó là định lý của De Giorgi, Nash và Moser: một nghiệm như vậy liên tục Hölder ngay cả khi các hệ số chỉ bị chặn và đo được.

## N12 Lý thuyết phổ

Các nhân tử của Chương 12 là các hàm của $-\Delta$, đọc qua biến đổi. Phương trình nhiệt áp dụng $e^{t\Delta}$, và phương trình Schrödinger áp dụng $e^{it\Delta}$. N12 làm chính xác những hàm của một toán tử như vậy cho mọi toán tử tự liên hợp, bị chặn hay không. Cột mốc của nó là định lý phổ cho các toán tử tự liên hợp không bị chặn, cùng định lý Stone về các nhóm unita. Nó quay lại dao động tử điều hòa của Mục 11.3, có các hàm riêng là các hàm Hermite của Mục 6.4.

## N13 Giải tích điều hòa

Mục 6.6 đã gặp biến đổi Hilbert, và Mục 6.7 gặp biến đổi trên $L^p$. Chương 2 đã dùng hàm cực đại của N6 cho các trung bình của một chuỗi Fourier. N13 chứng minh các chặn đứng sau những công cụ này: bất đẳng thức cực đại, các định lý nội suy của Riesz-Thorin và Marcinkiewicz, và bất đẳng thức Hausdorff-Young. Cột mốc của nó là định lý của Calderón và Zygmund, nói rằng biến đổi Hilbert và các biến đổi họ hàng của nó bị chặn trên $L^p(\mathbb{R}^n)$ với $1 < p < \infty$. Nó cũng xét định lý Carleson, mà sách này phát biểu không chứng minh.

## N23 Hàm đặc biệt, tiệm cận và xấp xỉ

Chương 7 đã lấy tổng hàm theta, và Mục 6.4 đã gặp các hàm Hermite. N23 nghiên cứu hàm gamma, các hàm Bessel và các đa thức trực giao, cùng các phương pháp tìm độ lớn của một tổng hay một tích phân khi một tham số tăng. Cột mốc của nó là định lý Tauber của Wiener, dựa trên biến đổi Fourier của $L^1(\mathbb{R})$ và cho định lý số nguyên tố. Nó cũng cần N4.

## N24 Phương trình tích phân

Chương 12 đã giải một phương trình dạng tích chập trên toàn đường thẳng bằng cách chia các biến đổi. Trên một nửa đường thẳng, cùng phương trình đó là một phương trình Wiener-Hopf, và ma trận của nó trên đường tròn là một ma trận Toeplitz. N24 giải các phương trình này. Cột mốc của nó là định lý chỉ số của Gohberg và Krein: một toán tử Toeplitz có ký hiệu liên tục không triệt tiêu trên đường tròn là toán tử Fredholm, và chỉ số của nó bằng trừ số vòng quấn của ký hiệu.

## C6 Xử lý tín hiệu

Mục 7.6 đã chứng minh định lý lấy mẫu, Chương 9 đã xây dựng biến đổi Fourier nhanh, và Mục 11.7 đã đo một tín hiệu đồng thời theo thời gian và theo tần số. C6 dùng các công cụ này cho âm thanh và hình ảnh. Nó thiết kế các bộ lọc, nghiên cứu biến đổi rời rạc trong thực hành, rồi đi tới wavelet và cảm biến nén. Nó cũng cần C3 Đại số tuyến tính số, P1 Xác suất và C4 Tối ưu hóa.

## D8 Tổ hợp cộng tính

Chương 9 đã xây dựng biến đổi Fourier của một nhóm abel hữu hạn, và Mục 11.6 đã chỉ ra rằng một hàm và biến đổi của nó không thể cùng có giá nhỏ. D8 dùng biến đổi trên các nhóm lớn, như $\mathbb{Z}/N\mathbb{Z}$ và $\mathbb{F}_2^n$, để tìm các cấp số cộng trong các tập số nguyên trù mật. Nó chứng minh định lý Roth, và cột mốc của nó là định lý Freiman-Ruzsa đa thức năm 2023. Nó cũng cần D7 Tổ hợp cực trị, N16 Lý thuyết ergodic, A3 Nhóm và P5 Lý thuyết thông tin.

## Song song với cuốn sách này

Năm cuốn sách nằm ngoài bao đóng gặp cuốn này trong các mục Liên kết của nó. N4 Phương trình vi phân thường khai triển nghiệm của các bài toán biên theo các hàm sin, điều mà Mục 2.9 liên kết tới, và tách biến các phương trình của Mục 12.7. N10 Hệ động lực chứng minh lại định lý Weyl của Mục 4.4 bằng lý thuyết ergodic, điều mà Mục 4.8 liên kết tới. P3 Lý thuyết xác suất dùng biến đổi của một mật độ làm hàm đặc trưng của nó, điều mà Mục 5.8 liên kết tới. Nó cũng phát biểu định lý Bochner, điều mà Mục 10.8 liên kết tới. C1 Giải tích số tính đa thức nội suy lượng giác của Mục 7.7 và nghiên cứu hiện tượng chồng phổ của nó. A8 Biểu diễn của nhóm hữu hạn đưa biến đổi của Chương 9 tới các nhóm không abel, điều mà Mục 9.8 liên kết tới.

## Sách

Cuốn Fourier Analysis: An Introduction của Stein và Shakarchi trình bày chuỗi Fourier, biến đổi trên $\mathbb{R}$ và $\mathbb{R}^n$, và các nhóm abel hữu hạn ở trình độ của sách này. Nó kết thúc bằng định lý Dirichlet về số nguyên tố trong cấp số cộng. Cuốn An Introduction to Harmonic Analysis của Katznelson trình bày chuỗi trên đường tròn chi tiết hơn. Nó đi tiếp tới biến đổi trên đường thẳng, đại số Banach và các nhóm abel compact địa phương. Cuốn Fourier Analysis của Körner có nhiều chương ngắn, kèm lịch sử và các ứng dụng vào xác suất, phương trình vi phân và lý thuyết số.
