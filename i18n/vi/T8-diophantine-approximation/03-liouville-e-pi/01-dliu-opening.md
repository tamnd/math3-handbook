---
title: "Một số không phải là số đại số"
source: content/T8-diophantine-approximation/03-liouville-e-pi/01-dliu-opening.md
source_hash: "de2befee"
translator: agent
reviewed_by: ""
---

Năm 1844, Liouville đưa ra những số đầu tiên được chứng minh là không phải nghiệm của đa thức nào với hệ số nguyên, trừ đa thức $0$. Ví dụ nổi tiếng nhất là
$$ L = \sum_{k=1}^{\infty} 10^{-k!} = 0.110001000000000000000001000\dots $$
Chứng minh nằm trong A5, và nó có hai phần. Một số đại số thực $\alpha$ có bậc $d$ thỏa mãn $\lvert\alpha - p/q\rvert \geq c/q^d$ với mọi phân số $p/q \neq \alpha$, trong đó hằng số $c > 0$ phụ thuộc vào $\alpha$ (@thm:aclo-liouville). Nhưng ta có thể cắt các chữ số thập phân của $L$ trước một dãy dài các chữ số không. Khi đó ta được một phân số có mẫu số $q_n = 10^{n!}$ và sai số nhỏ hơn $2/q_n^{n+1}$ (@ex:aclo-liouville-constant). Không có $d$ và $c$ nào cho phép điều này với mọi $n$. Vậy $L$ là một [[transcendental-number]].

Một số thực $\xi$ là một [[liouville-number]] nếu với mỗi $n \geq 1$, có các số nguyên $p$ và $q \geq 2$ với $0 < \lvert\xi - p/q\rvert < q^{-n}$ (@def:aclo-liouville). @fig:dliu-constant cho thấy vì sao $L$ là một số như vậy. Số này được dựng ra chính là để thỏa mãn phép thử đó.

## Phép thử thất bại với $e$

Các số $e$ và $\pi$ có thỏa mãn phép thử này không? Với $e$, câu trả lời là không. Chương 2 đã tìm được số mũ vô tỉ $\mu(e) = 2$ (@ex:dcfr-exponent-e). Với mỗi $\nu > 2$, chỉ có hữu hạn phân số thỏa mãn $0 < \lvert e - p/q\rvert < q^{-\nu}$. Số $\sqrt2$ có cùng số mũ $2$. Vậy chất lượng của các phân số tốt nhất cho một số không thể cho ta biết rằng $e$ siêu việt còn $\sqrt2$ thì không. Ý tưởng mới là xấp xỉ nhiều số cùng một lúc. Cho $m \geq 1$, và xét đồng thời $e, e^2, \dots, e^m$. Nếu chúng có các xấp xỉ tốt với một mẫu số chung, thì một phương trình đa thức bậc $m$ của $e$ trở thành một phương trình giữa các số nguyên.

::: proposition prop:dliu-criterion (Một mẫu số cho nhiều số) {lean="none: an elementary step, used in the proofs of this chapter"}
Cho $\xi_1, \dots, \xi_m$ là các số thực, và cho $a_0, a_1, \dots, a_m$ là các số nguyên. Giả sử với mỗi $\varepsilon > 0$, có các số nguyên $q, p_1, \dots, p_m$ với
$$ \lvert q\xi_k - p_k\rvert < \varepsilon \quad (1 \leq k \leq m) \qquad\text{và}\qquad a_0q + a_1p_1 + \dots + a_mp_m \neq 0 . $$
Khi đó $a_0 + a_1\xi_1 + \dots + a_m\xi_m \neq 0$.
:::

::: proof
Giả sử tổng này bằng $0$. Nhân nó với $q$ và lấy số nguyên $N = a_0q + a_1p_1 + \dots + a_mp_m$ trừ đi kết quả. Ta được
$$ N = \sum_{k=1}^{m}a_k(p_k - q\xi_k), \qquad\text{nên}\qquad \lvert N\rvert \leq \varepsilon\sum_{k=1}^{m}\lvert a_k\rvert . $$
Chọn $\varepsilon > 0$ sao cho $\varepsilon\sum\lvert a_k\rvert < 1$. Khi đó $\lvert N\rvert < 1$. Nhưng $N$ là một số nguyên khác $0$, và ta có mâu thuẫn.
:::

Chứng minh này dùng một sự kiện về các số nguyên: không có số nguyên nào nằm thực sự giữa $0$ và $1$. Mọi chứng minh tính siêu việt trong tập này đều dựa vào sự kiện đó, hoặc vào dạng của nó cho các số đại số.

Điều kiện $N \neq 0$ không phải là một điều kiện hình thức. Cho $\xi_1 = \sqrt2$ và $\xi_2 = 1 + \sqrt2$, nên $1 + \xi_1 - \xi_2 = 0$. Nếu cả hai sai số đều nhỏ hơn $\frac12$, thì $q + p_1 - p_2 = 0$. Với một hệ thức đúng, điều kiện này phải bị vi phạm ngay khi các sai số nhỏ. Vì vậy, một chứng minh phải chỉ ra $N \neq 0$ từ cách mà các số nguyên được dựng. Đây là phần khó với $e$, và một số nguyên tố sẽ làm việc này.

::: example ex:dliu-two-powers (Hai lũy thừa của $e$)
Lấy $q = 6272$, $p_1 = 17049$ và $p_2 = 46344$. Khi đó
$$ 6272e - 17049 = 0.0636\ldots, \qquad 6272e^2 - 46344 = 0.1598\ldots $$
Giả sử $a_0 + a_1e + a_2e^2 = 0$ với $\lvert a_1\rvert, \lvert a_2\rvert \leq 4$. Khi đó $N = 6272a_0 + 17049a_1 + 46344a_2$ thỏa mãn $\lvert N\rvert \leq 4(0.0637 + 0.1599) < 1$, nên $N = 0$. Theo môđun $3$, ta có $6272 \equiv 2$, và hai số kia chia hết cho $3$. Do đó $3 \mid a_0$. Như vậy, một dòng số học loại trừ mọi hệ thức cỡ này có $3 \nmid a_0$.
:::

Ba số nguyên này đến từ một tích phân mà Hermite đã dùng vào năm 1873. @sec:dliu-hermite dựng chúng, @sec:dliu-e chứng minh rằng $e$ siêu việt, và @sec:dliu-pi sửa cách dựng đó cho $\pi$. Trước đó, ta hỏi các số Liouville đặc biệt đến mức nào, và ta định nghĩa các cận dưới. Ở cuối chương, @sec:dliu-zeta-two chứng minh rằng $\pi$ cũng không phải là số Liouville.

::: check chk:dliu-opening
1. Phân số nào có mẫu số $10^6$ gần $L$, và sai số là bao nhiêu?
2. Một số thực $\xi$ có $\mu(\xi) = 3$. Với $\xi$, @thm:aclo-liouville loại trừ những bậc nào?
3. Trong @prop:dliu-criterion, cho $m = 1$, và cho $\xi_1$ vô tỉ. Với những $(a_0, a_1)$ nào thì kết luận sai?
:::
