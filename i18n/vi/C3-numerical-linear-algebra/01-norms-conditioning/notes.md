---
title: Ghi chú
source: content/C3-numerical-linear-algebra/01-norms-conditioning/notes.md
source_hash: "32ee8865"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. von Neumann và H. Goldstine đã nghiên cứu sai số làm tròn của phép nghịch đảo ma trận cho những máy tính điện tử đầu tiên [@vonneumanngoldstine1947]. Các cận của họ chứa tỉ số giữa giá trị kỳ dị lớn nhất và nhỏ nhất, $\kappa_2(A)$, nhưng họ không đặt tên cho nó. Một năm sau, A. Turing đặt tên “condition number” (số điều kiện), trong một bài báo về sai số làm tròn của phép khử [@turing1948]. Ông định nghĩa hai số như vậy, một với chuẩn Frobenius và một với phần tử lớn nhất (@exr:cond-turing).

Lý thuyết chuẩn cho tính toán số phát triển ở Đức quanh F. Bauer. F. Bauer, J. Stoer và C. Witzgall đã nghiên cứu các chuẩn tuyệt đối và đơn điệu và chứng minh @prop:cond-absolute-monotone [@bauerstoerwitzgall1961]. Bài báo của Bauer về các ma trận được co giãn tối ưu [@bauer1963] chứa @thm:cond-bauer-scaling. N. Gastinel tìm ra khoảng cách tới tập ma trận suy biến trong luận án của ông, và W. Kahan đưa ra định lý cho mọi chuẩn toán tử với một chứng minh ngắn [@kahan1966]. R. Skeel đưa vào các số điều kiện theo thành phần để giải thích vì sao phép co giãn và phép tinh chỉnh lặp có hiệu quả [@skeel1979].

Các chuẩn chỉ phụ thuộc vào các giá trị kỳ dị bắt nguồn từ von Neumann, người đã mô tả chúng bằng các hàm cỡ đối xứng năm 1937. Ky Fan đã chứng minh các nguyên lý cực đại đứng sau các chuẩn mang tên ông [@fan1951], và R. Schatten nghiên cứu các chuẩn mang tên ông từ năm 1950. Sự tăng trưởng của số điều kiện của các ma trận Vandermonde được W. Gautschi tìm ra [@gautschi1974], và B. Beckermann đã chứng minh cận dưới hàm mũ cho các nút thực [@beckermann2000]. Cuốn sách của N. Higham [@higham2002] tập hợp lý thuyết này cùng với lịch sử của nó.

## Đi tiếp từ đây

Chương 2 nối các số điều kiện của chương này với sai số ngược: sai số ngược theo chuẩn của Rigal và Gaches và sai số ngược theo thành phần của Oettli và Prager là các bạn đồng hành của $\kappa(A)$ và $\operatorname{cond}(A, x)$. Chương 3 ước lượng $\kappa_1(A)$ với $O(n^2)$ phép toán từ một phân tích LU. Chương 4 chỉ ra rằng bài toán bình phương tối thiểu có thể có số điều kiện $\kappa_2(A)^2$, và Chương 5 biến @thm:cond-gastinel-kahan thành hạng số.

Chương 6 đo tính điều kiện của các trị riêng bằng $\kappa(V)$ với một ma trận $V$ gồm các vectơ riêng. Chương 12 chặn sai số của phương pháp gradient liên hợp bằng $\sqrt{\kappa_2(A)}$, và Chương 13 giảm $\kappa$ bằng tiền điều kiện, nơi phép co giãn đường chéo tiếp nối @sec:cond-componentwise. Trong N6, bất đẳng thức Hölder cho tích phân cho các không gian $L^p$ và các đối ngẫu của chúng.

## Sách khác

N. Higham [@higham2002, Chapters 6 and 7] trình bày các chuẩn và nhiễu của các hệ tuyến tính, với đầy đủ lý thuyết theo thành phần. G. Golub và C. Van Loan [@golubvanloan2013, Chapter 2] trình bày ngắn gọn các chuẩn ma trận và độ nhạy của các hệ vuông. R. Horn và C. Johnson [@hornjohnson2013, Chapter 5] chứng minh các sự kiện về chuẩn vectơ và chuẩn ma trận, với các chuẩn đối ngẫu và các chuẩn bất biến unita. L. Trefethen và D. Bau [@trefethenbau1997, Lectures 3 and 12] trình bày chuẩn và số điều kiện bằng ngôn ngữ của tập sách này.
