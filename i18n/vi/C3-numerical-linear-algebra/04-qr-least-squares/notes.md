---
title: Ghi chú
source: content/C3-numerical-linear-algebra/04-qr-least-squares/notes.md
source_hash: "4193ba41"
translator: agent
reviewed_by: ""
---

## Lịch sử

E. Schmidt đã đưa ra quá trình trực giao hóa của mình năm 1907, cho các hàm trong một nghiên cứu về phương trình tích phân [@schmidt1907]. Năm 1958, A. Householder đã tam giác hóa một ma trận bằng các phép phản xạ [@householder1958], và W. Givens đã làm điều tương tự bằng các phép quay phẳng [@givens1958]. G. Golub đã dùng các phép phản xạ Householder để giải các bài toán bình phương tối thiểu năm 1965, không qua hệ phương trình chuẩn [@golub1965b]. Cùng năm đó, P. Businger và G. Golub đã công bố chương trình với chọn trụ theo cột của @sec:qrl-pivoting [@businger1965].

Năm 1967, Å. Björck đã chỉ ra rằng Gram-Schmidt cải biên giải các bài toán bình phương tối thiểu một cách chính xác, mặc dù $Q$ của nó mất tính trực giao tỉ lệ với $\kappa$ [@bjorck1967]. Năm 1992, Å. Björck và C. Paige đã giải thích điều này bằng ma trận được độn của @thm:qrl-mgs-householder [@bjorckpaige1992]. L. Giraud, J. Langou, M. Rozložník và J. van den Eshof đã chứng minh cận $u \kappa^{2}$ cho Gram-Schmidt cổ điển, và đã chỉ ra rằng hai lượt cho tính trực giao gần $u$ [@giraud2005; @giraud2005b]. P.-Å. Wedin đã đưa ra lý thuyết nhiễu của giả nghịch đảo và của bình phương tối thiểu làm nền cho @thm:qrl-ls-perturbation [@wedin1973].

Năm 1987, C. Bischof và C. Van Loan đã đưa vào dạng WY của một tích các phép phản xạ [@bischofvanloan1987]. R. Schreiber và C. Van Loan đã đưa ra dạng gọn @eq:qrl-wy, chỉ lưu ma trận tam giác $T$ bên cạnh $Y$ [@schreibervanloan1989]. Năm 1961, P. Läuchli đã dùng ma trận của @exr:qrl-lauchli để cho thấy sự thất bại của hệ phương trình chuẩn [@lauchli1961]. Năm 1966, W. Kahan đã đưa ra ma trận của @def:qrl-kahan-matrix [@kahan1966]. Năm 1987, T. Chan đã đặt tên cho phân tích QR làm lộ hạng [@chan1987], và năm 1996, M. Gu và S. Eisenstat đã đưa ra dạng mạnh với một cận cho $R_{11}^{-1} R_{12}$ [@gu1996].

## Đi tiếp từ đây

Chương 5 đưa $A$ về dạng hai đường chéo bằng các phép phản xạ từ cả hai phía, sau một phân tích QR khi $m \gg n$. Chương 7 đưa một ma trận về dạng Hessenberg bằng các phép phản xạ và chạy thuật toán QR với các phép quay của @sec:qrl-givens: tích $R Q$ của @exr:qrl-hessenberg-rq là một bước không dịch chuyển. Chương 10 dựng các cơ sở trực chuẩn của các không gian con Krylov bằng Gram-Schmidt cải biên hoặc bằng Gram-Schmidt cổ điển chạy hai lần, và sự mất tính trực giao của @sec:qrl-gram-schmidt quay lại ở đó. Chương 11 giải bài toán bình phương tối thiểu Hessenberg nhỏ của GMRES bằng một phép quay mới ở mỗi bước.

## Sách khác

N. Higham [@higham2002, Chapters 19 and 20] chứng minh tính ổn định của QR Householder, QR Givens và Gram-Schmidt cải biên, và trình bày lý thuyết nhiễu cùng các phương pháp cho bình phương tối thiểu. G. Golub và C. Van Loan [@golubvanloan2013, Chapter 5] trình bày các phép phản xạ, các phép quay, các dạng WY, chọn trụ theo cột và chi phí của các phương pháp. L. Trefethen và D. Bau [@trefethenbau1997, Lectures 7 to 11 and 16 to 19] trình bày ngắn gọn. Å. Björck [@bjorck1996, Chapters 1 and 2] trình bày đầy đủ bài toán bình phương tối thiểu, với hệ mở rộng và phân tích Gram-Schmidt cải biên.
