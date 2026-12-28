---
title: "Liên kết: đại số tuyến tính và dấu phẩy động"
source: content/N24-integral-equations/12-numerical-methods/10-nyst-link-c3.md
source_hash: "d84eb25a"
translator: agent
reviewed_by: ""
---

Mục này nối chương với đại số tuyến tính số, trong các tập C1 và C3. Không có phần nào về sau phụ thuộc vào mục này.

Một phương trình tích phân kết thúc ở một hệ tuyến tính. C1 và C3 xét các hệ như vậy mà không hỏi chúng từ đâu đến. Ở đây ta biết nguồn gốc của hệ, và nguồn gốc ấy trả lời ba câu hỏi khó đối với một ma trận tổng quát. Phép làm tròn làm mất bao nhiêu chữ số? Một phép lặp cần bao nhiêu bước? Một ma trận đặc có giá bao nhiêu?

## Số điều kiện là một tính chất của phương trình {#sec:nyst-link-condition link=C3}

Máy tính lưu mỗi số với sai số tương đối không vượt quá $1.1 \cdot 10^{-16}$. Nếu các phần tử của một hệ có sai số tương đối $\varepsilon$, thì nghiệm có sai số tương đối không vượt quá $\frac{2 \varepsilon \kappa}{1 - \varepsilon \kappa}$ với [[condition-number|số điều kiện]] $\kappa$ của ma trận (@thm:cond-perturbation). Vậy một hệ với $\kappa = 10^k$ có thể mất khoảng $k$ trong số mười sáu chữ số.

Với một ma trận sinh ra từ một phương trình tích phân, độ lớn của $\kappa$ phụ thuộc vào loại của phương trình, và ta đã thấy ba trường hợp. Bảng cho các số điều kiện theo chuẩn cực đại.

| phương trình | ma trận | $\kappa$ | với |
| --- | --- | --- | --- |
| loại hai | $I - A$ của @sec:nyst-opening, các công thức Gauss | 5.05, 6.28, 6.47 | $n = 4$, 8, 10 |
| loại một, lôgarit | @alg:nyst-symm trên elip | 18.2, 50.4, 1001 | $N = 16$, 48, 1000 |
| loại một, nhân trơn | $A$ của @sec:nyst-opening không có $I$ | $2.6 \cdot 10^4$, $1.4 \cdot 10^{12}$, $2.6 \cdot 10^{16}$ | $n = 4$, 8, 10 |

Trong dòng thứ nhất, các số bị chặn với mọi $n$, theo @prop:nyst-system và @thm:nyst-anselone. Trong dòng thứ hai, chúng tăng như $N$, vì toán tử ngược lấy một đạo hàm. Trong dòng thứ ba, mười nút là đủ để mất hết các chữ số. Ở đó nhân là hàm giải tích, nên các giá trị kỳ dị của nó giảm nhanh hơn mọi cấp số nhân (@sec:hske-analytic), và phép nghịch đảo phải chia cho chúng. Lấy nhiều nút hơn cũng không có ích. Phương trình cần được chính quy hóa (@sec:hske-tikhonov).

## Những ma trận nào tốt cho GMRES {#sec:nyst-link-gmres link=C3}

Phương pháp [GMRES]{.idx} (@alg:gmr-gmres) tìm một đa thức nhỏ tại ma trận. Với một ma trận có một cơ sở vectơ riêng có điều kiện tốt, chỉ cần đa thức nhỏ tại mọi trị riêng (@thm:gmr-diagonalizable). Nhưng các trị riêng không nói lên tất cả. Theo một định lý của Greenbaum, Pták và Strakoš, dãy phần dư giảm nào cũng xuất hiện với mọi cách chọn các trị riêng khác 0 (@thm:gmr-any-curve). Với phép dịch vòng, không có gì xảy ra cho đến bước cuối cùng (@prop:gmr-stagnation).

Các ma trận $I - A$ của phương pháp Nyström không thuộc loại xấu này. Theo @thm:nyst-krylov, có một đa thức nhỏ tại tất cả các ma trận đó, và chứng minh không cần đến vectơ riêng. Nói theo ngôn ngữ của C3, một ma trận như vậy gần với $I$ cộng với một ma trận hạng thấp. Mục đích của một bộ tiền điều kiện trong C3 là đưa một hệ về dạng này. Với các phương trình đạo hàm riêng, đó là việc phải bỏ công sức. Một phương trình tích phân loại hai có sẵn dạng này ngay từ đầu, và đây là một lý do để đưa một phương trình vi phân về biên của miền.

## Giá của một ma trận đặc {#sec:nyst-link-dense link=C1}

Phép khử cần $\frac23 N^3$ phép toán, sai khác các số hạng nhỏ hơn (@prop:dls-flops). Với $N = 10^5$, đó là $6.7 \cdot 10^{14}$. Một bộ xử lý với $10^{10}$ phép toán mỗi giây cần hơn 18 giờ, và ma trận chiếm 80 gigabyte. Một phương trình vi phân trong cùng miền có nhiều ẩn hơn hẳn, nhưng ma trận của phương trình đó chỉ có một vài phần tử khác 0 trong mỗi hàng.

Ma trận của một phương trình tích phân đơn giản theo một kiểu khác: các khối ứng với những chỗ xa nhau có hạng thấp về mặt số trị. Lấy 1000 điểm ngẫu nhiên $z_i$ trong hình vuông đơn vị và 1000 điểm ngẫu nhiên $\zeta_j$ trong một hình vuông đơn vị có tâm cách tâm thứ nhất một khoảng bằng 2. Ma trận với các phần tử $\log |z_i - \zeta_j|$ có một triệu phần tử. Nhưng chỉ có 4 giá trị kỳ dị của ma trận này lớn hơn $10^{-3}$ lần giá trị kỳ dị lớn nhất. Với $10^{-6}$, con số đó là 9, và với $10^{-10}$ là 16. Với 250 điểm trong mỗi hình vuông, các con số gần như không đổi. Theo @thm:eckart-young, đó là các hạng mà những xấp xỉ tốt nhất cần. Các khai triển của @sec:nyst-multipole cho các ma trận hạng $p + 1$ trên các số phức, với công thức tường minh.

Có những phương pháp dùng hạng thấp mà không cần công thức nào cho nhân. Chúng tìm một xấp xỉ hạng thấp của mỗi khối xa từ một số hàng và cột của khối đó, và cũng có thể tính một ma trận nghịch đảo gần đúng. Cuốn sách dự kiến *Đại số tuyến tính số ngẫu nhiên hóa* (C26) trình bày các phương pháp này.
