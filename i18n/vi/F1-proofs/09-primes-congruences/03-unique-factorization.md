---
title: Định lý cơ bản của số học
source: content/F1-proofs/09-primes-congruences/03-unique-factorization.md
source_hash: "97025795"
translator: agent
reviewed_by: ""
---

Hãy tách 360 thành các thừa số, rồi lại tách mỗi thừa số, cho đến khi chỉ còn các số nguyên tố. Một người viết $360 = 2 \cdot 180$ và đi tiếp từ đó. Người khác bắt đầu bằng $360 = 12 \cdot 30$. @fig:factor-tree-360 cho thấy cả hai cách. Hai cây trông khác nhau, nhưng ở tầng dưới cùng cả hai đều có cùng các số nguyên tố: ba số 2, hai số 3 và một số 5.

::: figure fig:factor-tree-360 {fig=f1-factor-tree-360 width=0.9}
Hai cây thừa số của 360. Mỗi số tách thành hai thừa số, cho đến khi các lá là số nguyên tố, được tô màu. (a) Mỗi lần tách ra số nguyên tố nhỏ nhất. (b) Bắt đầu bằng $360 = 12 \cdot 30$. Cả hai cây đều kết thúc với các lá $2, 2, 2, 3, 3, 5$, nên $360 = 2^3 \cdot 3^2 \cdot 5$.
:::

## Sự tồn tại và tính duy nhất

Một **phân tích ra thừa số nguyên tố** của $n$ là một cách viết $n = p_1 p_2 \cdots p_k$ với các số nguyên tố $p_1 \leq p_2 \leq \dots \leq p_k$. Ta sắp các số nguyên tố theo thứ tự để thứ tự của các thừa số không được tính là một sự khác biệt.

::: theorem thm:fundamental-theorem-arithmetic (Định lý cơ bản của số học)
Mỗi số tự nhiên $n \geq 2$ có đúng một phân tích ra thừa số nguyên tố. Nghĩa là, $n = p_1 \cdots p_k$ với các số nguyên tố $p_1 \leq \dots \leq p_k$, và nếu cũng có $n = q_1 \cdots q_l$ với các số nguyên tố $q_1 \leq \dots \leq q_l$, thì $k = l$ và $p_i = q_i$ với mỗi $i$.
:::

::: proof
Sự tồn tại là @prop:ind-prime-product: $n$ là một tích các số nguyên tố, và ta sắp chúng theo thứ tự.

Ta chứng minh tính duy nhất bằng quy nạp mạnh theo $n$. Cho $n \geq 2$, và giả sử mỗi $m$ với $2 \leq m < n$ chỉ có một phân tích ra thừa số nguyên tố. Cho $n = p_1 \cdots p_k = q_1 \cdots q_l$ là hai phân tích ra thừa số nguyên tố.

Số nguyên tố $p_1$ chia hết $n = q_1 \cdots q_l$, nên $p_1 = q_j$ với một $j$ nào đó (@cor:pc-euclid-many). Tương tự, $q_1 = p_i$ với một $i$ nào đó. Khi đó $p_1 = q_j \geq q_1$ và $q_1 = p_i \geq p_1$, nên $p_1 = q_1$.

Nếu $k = 1$ thì $n = p_1$ là số nguyên tố, và $q_2 \cdots q_l = n / q_1 = 1$. Một tích của một hay nhiều số nguyên tố thì ít nhất bằng 2, nên $l = 1$. Tương tự, $l = 1$ kéo theo $k = 1$. Bây giờ cho $k, l \geq 2$, và giản ước $p_1 = q_1$:
$$ m = p_2 \cdots p_k = q_2 \cdots q_l . $$
Ở đây $2 \leq m < n$, nên theo giả thiết quy nạp, hai phân tích của $m$ là như nhau: $k - 1 = l - 1$, và $p_i = q_i$ với $i \geq 2$.
:::

::: lean thm:fundamental-theorem-arithmetic
:::

Đây là **định lý cơ bản của số học**. Chương 7 đã chứng minh nửa về sự tồn tại bằng quy nạp mạnh, và cùng phương pháp đó chứng minh nửa về tính duy nhất. Thành phần mới là bổ đề Euclid, và qua nó là đẳng thức Bézout. Ta viết phân tích dưới dạng lũy thừa, $n = p_1^{a_1} p_2^{a_2} \cdots p_r^{a_r}$ với các số nguyên tố khác nhau $p_1 < \dots < p_r$ và các số mũ $a_i \geq 1$. Chẳng hạn, $360 = 2^3 \cdot 3^2 \cdot 5$ và $1001 = 7 \cdot 11 \cdot 13$.

## Phân tích cho ta biết gì

::: example ex:pc-divisors-of-12 (Các ước của 12)
Số $12 = 2^2 \cdot 3$ có các ước 1, 2, 3, 4, 6 và 12. Hãy viết mỗi ước bằng các số nguyên tố của 12: $1 = 2^0 3^0$, $2 = 2^1 3^0$, $4 = 2^2 3^0$, $3 = 2^0 3^1$, $6 = 2^1 3^1$ và $12 = 2^2 3^1$. Số mũ của 2 chạy qua 0, 1, 2, và số mũ của 3 chạy qua 0, 1. Vậy có $3 \cdot 2 = 6$ ước.
:::

::: proposition prop:pc-divisors (Các ước suy từ phân tích)
Cho $n = p_1^{a_1} \cdots p_r^{a_r}$. Một số nguyên dương $d$ chia hết $n$ khi và chỉ khi $d = p_1^{b_1} \cdots p_r^{b_r}$ với $0 \leq b_i \leq a_i$ với mỗi $i$.
:::

::: proof
Nếu $d$ có dạng này thì $n = d \cdot p_1^{a_1 - b_1} \cdots p_r^{a_r - b_r}$, nên $d \mid n$. Ngược lại, cho $n = de$. Đặt các phân tích ra thừa số nguyên tố của $d$ và $e$ cạnh nhau. Gộp lại, chúng tạo thành một phân tích ra thừa số nguyên tố của $n$, và theo tính duy nhất, đó chính là phân tích của $n$. Vậy mỗi số nguyên tố của $d$ là một trong các số $p_1, \dots, p_r$, và nó xuất hiện trong $d$ không nhiều lần hơn trong $n$.
:::

::: lean prop:pc-divisors
:::

Mệnh đề biến các câu hỏi về ước thành các câu hỏi về số mũ. Chẳng hạn, $360 = 2^3 \cdot 3^2 \cdot 5$ có $4 \cdot 3 \cdot 2 = 24$ ước dương, và $60 = 2^2 \cdot 3 \cdot 5$ có 12 ước, là các điểm của @fig:divisor-lattice-60. Một ước chung của $a$ và $b$ có, với mỗi số nguyên tố, số mũ không lớn hơn số nhỏ hơn trong hai số mũ. Vậy ước chung lớn nhất lấy số mũ nhỏ hơn của mỗi số nguyên tố, còn bội chung nhỏ nhất lấy số mũ lớn hơn:
$$ 360 = 2^3 \cdot 3^2 \cdot 5, \quad 84 = 2^2 \cdot 3 \cdot 7, \quad \gcd = 2^2 \cdot 3 = 12, \quad \operatorname{lcm} = 2^3 \cdot 3^2 \cdot 5 \cdot 7 = 2520 . $$
Vì $\min(x, y) + \max(x, y) = x + y$, điều này cho một chứng minh thứ hai của $\gcd(a, b) \operatorname{lcm}(a, b) = ab$ (@prop:gcd-times-lcm). Với các số lớn, thuật toán Euclid vẫn là cách tốt hơn: nó không cần phân tích ra thừa số, và chưa ai biết một cách nhanh để phân tích các số lớn. @sec:rsa dùng sự kiện này.

Định lý cũng cho một chứng minh ngắn rằng $\sqrt{2}$ là số vô tỉ (@thm:no-rational-square-two). Nếu $a^2 = 2b^2$ với các số nguyên dương $a$ và $b$, hãy đếm các thừa số 2 ở hai vế. Trong $a^2$, số mũ của 2 gấp đôi số mũ của nó trong $a$, nên đó là số chẵn. Trong $2b^2$, nó là số lẻ. Theo tính duy nhất, hai số mũ bằng nhau, và đó là một mâu thuẫn.

::: pitfall pit:pc-uniqueness-not-free
Đừng nghĩ rằng tính duy nhất là hiển nhiên, để chỉ sự tồn tại mới cần chứng minh. Sau đây là một hệ thống số mà ở đó tính duy nhất không còn đúng. Chỉ làm việc với các số chẵn $2, 4, 6, \dots$, và gọi một số chẵn là “nguyên tố E” nếu nó không phải là tích của hai số chẵn. Khi đó 2, 6, 10 và 30 là nguyên tố E, và
$$ 60 = 2 \cdot 30 = 6 \cdot 10 $$
là hai cách phân tích khác nhau ra các thừa số nguyên tố E. Chỗ hỏng là bổ đề Euclid: số 6, một số nguyên tố E, chia hết $2 \cdot 30$, nhưng cả 2 lẫn 30 đều không bằng 6 nhân với một số chẵn. Tính duy nhất trong $\mathbb{N}$ phụ thuộc vào đẳng thức Bézout.
:::

::: check chk:pc-fta
1. Hãy tìm các phân tích ra thừa số nguyên tố của 1001, 720 và 2024.
2. 720 có bao nhiêu ước dương?
3. Hãy tìm ước chung lớn nhất và bội chung nhỏ nhất của $2^3 \cdot 3^2 \cdot 5$ và $2 \cdot 3^4 \cdot 7$.
4. Trong chứng minh tính duy nhất, vì sao $k = 1$ và $l = 1$ phải đi cùng nhau?
:::
