---
title: "Lũy thừa của ba nghiệm"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/01-symf-opening.md
source_hash: "991a2a22"
translator: agent
reviewed_by: ""
---

Đa thức $x^3 - x - 1$ có một nghiệm thực $a \approx 1.3247$ và hai nghiệm phức $b, c \approx -0.6624 \pm 0.5623\, i$. Không nghiệm nào là số hữu tỉ. Bây giờ ta cộng các lũy thừa của chúng:

$$ p_k = a^k + b^k + c^k . $$

@fig:symf-roots cho thấy các nghiệm và mười số $p_k$ đầu tiên. Bảng giá trị là

$$ \begin{array}{c|cccccccccc} k & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 \\ \hline p_k & 0 & 2 & 3 & 2 & 5 & 5 & 7 & 10 & 12 & 17 \end{array} $$

Tất cả các số này là số nguyên. Lý do của điều này ngắn. Mỗi nghiệm $r$ thỏa mãn $r^3 = r + 1$, nên $r^k = r^{k-2} + r^{k-3}$ với $k \ge 3$. Ta cộng đẳng thức này trên ba nghiệm và được $p_k = p_{k-2} + p_{k-3}$. Các giá trị ban đầu cũng là số nguyên. Ta so sánh các hệ số trong $x^3 - x - 1 = (x - a)(x - b)(x - c)$:

$$ a + b + c = 0 , \qquad ab + ac + bc = -1 , \qquad abc = 1 . $$

Vậy $p_0 = 3$ và $p_1 = 0$. Ngoài ra $p_2 = (a + b + c)^2 - 2(ab + ac + bc) = 2$.

Bây giờ ta xét các chỉ số $k \ge 2$ chia hết $p_k$. Trong bảng, đó là $k = 2, 3, 5, 7$, và hệ thức truy hồi cho thêm $p_{11} = 22$ và $p_{13} = 39 = 3 \cdot 13$. Các số $4, 6, 8, 9, 10$ không thỏa mãn: $p_8 = 10$ không là bội của $8$, và $p_9 = 12$ không là bội của $9$. Có vẻ như $k$ chia hết $p_k$ khi và chỉ khi $k$ là số nguyên tố.

Một nửa của điều này đúng. Nếu $q$ là một số nguyên tố, thì $q$ chia hết $p_q$. Một chương trình tìm các ngoại lệ đầu tiên của nửa kia. Chương trình tính $p_k$ theo môđun $k$ với mỗi $k$ sao cho $2 \le k < 271441 = 521^2$, và chỉ các số nguyên tố cho số dư $0$. Nhưng $271441$ chia hết $p_{271441}$, và $271441$ không là số nguyên tố. @sec:symf-power-sums chứng minh nửa đúng và kiểm tra ngoại lệ này.

Hai sự kiện đứng sau nửa đúng. Sự kiện thứ nhất: $p_k$ là một đa thức theo $a, b, c$ với hệ số nguyên, và đa thức này không đổi khi ta đổi chỗ $a$, $b$ và $c$. Mỗi đa thức như vậy là một đa thức với hệ số nguyên theo $a + b + c$, $ab + ac + bc$ và $abc$. Sai khác một dấu, ba số này là các hệ số của đa thức bậc ba, nên giá trị của đa thức là một số nguyên. Đây là định lý cơ bản của @sec:symf-elementary. Sự kiện thứ hai: trong khai triển của $(a + b + c)^q$ với một số nguyên tố $q$, mọi số hạng trừ $a^q + b^q + c^q$ có hệ số chia hết cho $q$. Vậy

$$ (a + b + c)^q - p_q = q \cdot g(a, b, c) $$

với một đa thức đối xứng $g$ có hệ số nguyên. Giá trị $g(a, b, c)$ là một số nguyên theo sự kiện thứ nhất, và $a + b + c = 0$. Vậy $q$ chia hết $p_q$.

Lập luận này đúng với mỗi đa thức monic có hệ số nguyên, bậc bất kỳ. Nếu $s$ là tổng các nghiệm của nó và $p_q$ là tổng các lũy thừa bậc $q$ của các nghiệm ấy, thì $q$ chia hết $s^q - p_q$. Vậy ta muốn chứng minh các đẳng thức như vậy một lần, cho mọi số biến. Chương này xây dựng một vành chứa chúng: các phần tử của vành là các “đa thức” đối xứng theo vô hạn biến $x_1, x_2, x_3, \dots$. Một đẳng thức trong vành này đúng trong $n$ biến với mọi $n$, khi ta đặt $x_i = 0$ với $i > n$.

::: check chk:symf-opening
1. Tính $p_{12}$ và $p_{14}$ từ bảng. Số $12$ có chia hết $p_{12}$ không?
2. Gọi $u, v$ là các nghiệm của $x^2 - x - 1$. Tính $u^k + v^k$ với $k = 1, \dots, 7$. Những số $k$ nào trong các số này chia hết số tương ứng?
3. Viết $a^2 b + a^2 c + b^2 a + b^2 c + c^2 a + c^2 b$ theo $a + b + c$, $ab + ac + bc$ và $abc$. Gợi ý: nhân $a + b + c$ với $ab + ac + bc$.
:::
