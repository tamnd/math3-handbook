---
title: Vành đa thức và bổ đề Gauss
source: content/A4-rings/05-polynomial-rings/index.md
source_hash: "422cc4ed"
translator: agent
reviewed_by: ""
---

Lấy hai đa thức $f = 6x^2 + 10x + 15$ và $g = 10x + 3$ với hệ số nguyên. Không số nguyên tố nào chia hết mọi hệ số của $f$: số nguyên tố $2$ không chia hết $15$, số nguyên tố $3$ không chia hết $10$, và số nguyên tố $5$ không chia hết $6$. Không số nguyên tố nào chia hết cả hai hệ số của $g$. Tích của chúng là
$$ fg = 60x^3 + 118x^2 + 180x + 45 , $$
và một lần nữa không số nguyên tố nào chia hết cả bốn hệ số. Đây không phải ngẫu nhiên. Rút gọn modulo một số nguyên tố $p$. Các rút gọn $\bar f$ và $\bar g$ khác không, và $\mathbb{F}_p[x]$ là một miền nguyên, nên $\bar f \bar g \neq 0$. @fig:pring-opening biểu diễn ba phép rút gọn với $p = 2$, $3$ và $5$.

::: figure fig:pring-opening {fig=a4-pring-opening width=0.9}
Các đa thức $f = 6x^2 + 10x + 15$, $g = 10x + 3$ và $fg$, đọc modulo $2$, $3$ và $5$, mỗi số nguyên tố một hàng. Mỗi ô chứa một hệ số modulo số nguyên tố đó, và các ô tô bóng là khác không. Mỗi số nguyên tố để lại một ô tô bóng trong $f$ và trong $g$, nên nó để lại một ô tô bóng trong $fg$.
:::

Đây là bổ đề Gauss: tích của hai đa thức nguyên bản là nguyên bản. Nó là công cụ chính của chương này. Với nó ta so sánh các phân tích của một đa thức trên $\mathbb{Z}$ và trên $\mathbb{Q}$, và chứng minh rằng $R[x]$ có phân tích duy nhất khi $R$ có. Vậy $\mathbb{Z}[x]$ và $F[x, y]$ là các miền phân tích duy nhất, dù chúng không phải miền iđêan chính.

Chương bắt đầu với vành đa thức $R[x]$ trên một vành giao hoán $R$. Nó nghiên cứu bậc, các phần tử khả nghịch và các ánh xạ đi ra từ $R[x]$. Phép chia có dư dùng được cho một số chia monic trên mọi vành giao hoán, và trên một miền nguyên một đa thức không có nhiều nghiệm hơn bậc của nó. Tiếp theo là các đa thức nhiều biến. Nửa sau định nghĩa nội dung của một đa thức trên một UFD, và chứng minh bổ đề Gauss và định lý rằng $R[x]$ là một UFD. Chương kết thúc với định lý về nghiệm hữu tỉ của các tập sách phổ thông ở dạng tổng quát của nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính toán trong $R[x]$ trên một vành giao hoán $R$, và dùng quy tắc về bậc cùng với sự thất bại của nó trên các vành có ước của không;
- tìm các phần tử khả nghịch của $R[x]$ với một miền nguyên $R$, và định nghĩa một đồng cấu đi ra từ $R[x]$ bằng giá trị tại $x$;
- chia cho một đa thức monic trên một vành giao hoán bất kỳ, và dùng định lý Bézout và định lý về nghiệm và nhân tử ở đó;
- đếm các nghiệm của một đa thức trên một miền nguyên, và tìm nhiều nghiệm hơn bậc trên $\mathbb{Z}/8$;
- làm việc với các đa thức nhiều biến, và chỉ ra rằng iđêan $(x, y)$ của $F[x, y]$ không phải iđêan chính;
- tính nội dung và phần nguyên bản của một đa thức trên một UFD;
- chứng minh bổ đề Gauss, và đưa một phân tích từ $(\operatorname{Frac} R)[x]$ trở về $R[x]$;
- chứng minh rằng $R[x]$ là một UFD khi $R$ là một UFD, và tìm các nghiệm hữu tỉ của một đa thức hệ số nguyên.

## Kiến thức cần có

Từ Chương 1 đến Chương 3 bạn cần [[commutative-ring|vành giao hoán]], [[ring-unit|phần tử khả nghịch]], [[nilpotent-element|phần tử lũy linh]], [[ring-homomorphism|đồng cấu vành]], [[ideal|iđêan]], [[principal-ideal|iđêan chính]], [[quotient-ring|vành thương]], [[integral-domain|miền nguyên]] và [[field-of-fractions|trường các thương]]. Từ Chương 4 bạn cần [[irreducible-element|phần tử bất khả quy]] và [[prime-element|phần tử nguyên tố]], [[associate-elements|phần tử liên kết]], [[ring-gcd|ước chung lớn nhất]] và [[unique-factorization-domain|miền phân tích duy nhất]]. Từ các tập sách phổ thông bạn cần bậc và hệ số cao nhất của một đa thức, phép chia dài, định lý về nghiệm và nhân tử và định lý về nghiệm hữu tỉ (S17). Từ A2, Chương 5 bạn cần [[irreducible-polynomial|đa thức bất khả quy]] trên một trường.
