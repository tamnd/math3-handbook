---
title: Định lý phần dư Trung Hoa cho vành
source: content/A4-rings/07-chinese-remainder-rings/index.md
source_hash: "f55609e7"
translator: agent
reviewed_by: ""
---

Viết mỗi số trong mười lăm số $0, 1, \dots, 14$ vào một ô của một lưới có ba hàng và năm cột. Hàng của $k$ là số dư của nó modulo $3$, và cột là số dư của nó modulo $5$. Khi đó mỗi ô chứa đúng một số. Đây là định lý phần dư Trung Hoa của F1 (@thm:chinese-remainder): một lớp modulo $15$ cũng chính là một cặp lớp modulo $3$ và modulo $5$. @fig:rcrt-opening cho thấy lưới này.

::: figure fig:rcrt-opening {fig=a4-rcrt-opening width=0.8}
Mười lăm lớp của $\mathbb{Z}/15$, mỗi lớp nằm trong ô của cặp số dư của nó. Các hàng là các số dư modulo $3$, và các cột là các số dư modulo $5$. Hai ô được tô chứa $10$, với các số dư $(1, 0)$, và $6$, với các số dư $(0, 1)$.
:::

Lưới này cũng tôn trọng phép nhân. Các số dư của $k\ell$ là tích các số dư của $k$ và của $\ell$. Vậy $\mathbb{Z}/15$ và $\mathbb{Z}/3 \times \mathbb{Z}/5$ là cùng một vành, không chỉ là cùng một tập. Hai số trong lưới mang toàn bộ cấu trúc. Số $10$ nằm ở $(1, 0)$ và số $6$ nằm ở $(0, 1)$. Chúng thỏa
$$ 10^2 = 10, \qquad 6^2 = 6, \qquad 10 \cdot 6 = 0, \qquad 10 + 6 = 1 $$
trong $\mathbb{Z}/15$. Lớp ở $(a, b)$ là $10a + 6b$.

Chương này chứng minh định lý cho mọi vành giao hoán. Các môđun trở thành các iđêan $I_1, \dots, I_k$. Điều kiện $\gcd(m, n) = 1$ trở thành $I + J = R$, và các số $10$ và $6$ trở thành các phần tử lũy đẳng. Cùng định lý đó cho định lý phần dư Trung Hoa của F1 khi $R = \mathbb{Z}$, và phép nội suy Lagrange khi $R = F[x]$. Nó cho phép máy tính nhân các số nguyên lớn thông qua các số dư của chúng modulo các số nguyên tố nhỏ. Nó cũng tìm ra các phần tử khả nghịch, các phần tử lũy đẳng và các căn bậc hai của $1$ trong $\mathbb{Z}/n$.

Trong chương này mọi vành đều giao hoán.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận biết khi nào hai iđêan nguyên tố cùng nhau, và chỉ ra rằng $IJ = I \cap J$ với các iđêan nguyên tố cùng nhau;
- phát biểu và chứng minh định lý phần dư Trung Hoa cho các iđêan đôi một nguyên tố cùng nhau, và tìm các phần tử $e_i$ trong chứng minh của nó;
- giải một hệ đồng dư bằng các phần tử này, và biết vì sao các môđun phải nguyên tố cùng nhau;
- tính toán với một tích các vành, các phần tử khả nghịch, các iđêan và các phần tử lũy đẳng của nó, và tách một vành bằng một phần tử lũy đẳng $e \neq 0, 1$;
- đọc phép nội suy Lagrange và Hermite như định lý trong $F[x]$;
- nhân các số nguyên và các đa thức thông qua các số dư của chúng modulo nhiều số nguyên tố, và dựng lại kết quả;
- đếm các phần tử khả nghịch, các phần tử lũy đẳng và các căn bậc hai của $1$ trong $\mathbb{Z}/n$.

## Kiến thức cần có

Từ Chương 1 và 2 bạn cần [[commutative-ring|vành giao hoán]], [[ring-unit|phần tử khả nghịch]], [[idempotent-element|phần tử lũy đẳng]], [[ring-homomorphism|đồng cấu vành]], [[ideal|iđêan]] cùng với tổng, giao và tích của chúng, [[quotient-ring|vành thương]], định lý đẳng cấu thứ nhất và [[maximal-ideal|iđêan tối đại]]. Từ Chương 4 và 5 bạn cần [[principal-ideal-domain|miền iđêan chính]], [[polynomial-ring|vành đa thức]] $F[x]$ và định lý về nghiệm và nhân tử. Từ F1 bạn cần các số nguyên [[coprime|nguyên tố cùng nhau]], [[bezout-identity|đẳng thức Bézout]], [[chinese-remainder-theorem|định lý phần dư Trung Hoa]] cho số nguyên và [[euler-phi|hàm phi Euler]]. Từ A2, Chương 3 bạn cần [[lagrange-basis|cơ sở Lagrange]], và từ A3, Chương 7 và 8 bạn cần [[direct-product|tích trực tiếp]] và [[group-of-units|nhóm các phần tử khả nghịch]] modulo $n$. Các tập sách phổ thông cho phép nội suy qua các điểm cho trước (S17).
