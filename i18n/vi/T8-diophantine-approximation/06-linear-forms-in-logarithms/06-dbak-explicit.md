---
title: "Các cận tường minh"
source: content/T8-diophantine-approximation/06-linear-forms-in-logarithms/06-dbak-explicit.md
source_hash: "cf14c6c4"
translator: agent
reviewed_by: ""
---

@thm:dbak-quantitative hứa một hằng số $C$. Để giải một phương trình, ta cần giá trị của nó. Ba định lý được dùng hằng ngày. Ta phát biểu chúng mà không chứng minh. Hai định lý tổng quát có cùng một dạng:
$$ \log\lvert\Lambda\rvert > -C(n, d) \cdot h_1 \cdots h_n \cdot \log B . $$ {#eq:dbak-shape}
Ở đây $d$ là bậc của trường, $h_i$ là một độ cao đã sửa đổi của $\alpha_i$, và $B$ là cận của các hệ số nguyên. Các độ cao có mặt như những thừa số. Các hệ số chỉ có mặt qua $\log B$, và nhờ vậy có thể chặn một số mũ chưa biết.

::: theorem thm:dbak-baker-wustholz (Baker và Wüstholz, phát biểu mà không chứng minh) {lean="none: not in the pinned Mathlib"}
Cho $\alpha_1, \dots, \alpha_n$ là các số đại số khác $0$ và $1$ với các lôgarit cố định, và cho $d$ là bậc của $\mathbb{Q}(\alpha_1, \dots, \alpha_n)$. Cho $b_1, \dots, b_n$ là các số nguyên với $\lvert b_i\rvert \leq B$, trong đó $B \geq 3$. Nếu $\Lambda = b_1\log\alpha_1 + \dots + b_n\log\alpha_n$ khác $0$, thì
$$ \log\lvert\Lambda\rvert > -18(n+1)!\,n^{n+1}(32d)^{n+2}\log(2nd) \cdot h'(\alpha_1)\cdots h'(\alpha_n) \cdot \log B , $$ {#eq:dbak-baker-wustholz}
trong đó $h'(\alpha) = \max\bigl(h(\alpha), \frac1d\lvert\log\alpha\rvert, \frac1d\bigr)$.
:::

Đây là **định lý Baker-Wüstholz** năm 1993 [@bakerwustholz1993], được đơn giản hóa một chút. Số $\log\alpha$ trong $h'$ là lôgarit đã cố định.

::: theorem thm:dbak-matveev (Matveev, phát biểu mà không chứng minh) {lean="none: not in the pinned Mathlib"}
Cho $K \subset \mathbb{R}$ là một trường số thực bậc $d$, và cho $\alpha_1, \dots, \alpha_n \in K$ dương. Cho $b_1, \dots, b_n$ là các số nguyên không cùng bằng $0$, với $\lvert b_i\rvert \leq B$, và cho $\Gamma = \alpha_1^{b_1}\cdots\alpha_n^{b_n} - 1$. Lấy các số thực $A_i \geq \max\bigl(d\,h(\alpha_i), \lvert\log\alpha_i\rvert, 0.16\bigr)$ với lôgarit thực. Nếu $\Gamma \neq 0$, thì
$$ \log\lvert\Gamma\rvert > -1.4 \cdot 30^{n+3} \cdot n^{4.5} \cdot d^2(1 + \log d)(1 + \log B) \cdot A_1 \cdots A_n . $$ {#eq:dbak-matveev}
:::

**Định lý Matveev** ra đời năm 2000 [@matveev2000]. Dạng ở trên là một hệ quả mà Bugeaud, Mignotte và Siksek rút từ bài báo của ông cho công trình của họ về các số Fibonacci [@bugeaudmignottesiksek2006, Theorem 9.4]. Các số $A_i$ chứa thừa số $d$, còn $h'$ thì không. Với $\Gamma$ gần $0$, số $\Lambda = b_1\log\alpha_1 + \dots + b_n\log\alpha_n$ thỏa mãn $e^\Lambda = 1 + \Gamma$. Vậy các cận cho $\Gamma$ và cho $\Lambda$ là như nhau, sai khác một thừa số gần $1$. Với một trường phức, có một cận tương tự với hằng số lớn hơn.

Với hai lôgarit, một phương pháp khác, dùng các định thức nội suy của Chương 5, cho một hằng số nhỏ hơn nhiều. Cái giá là bình phương của $\log B$.

::: theorem thm:dbak-two-logs (Laurent, Mignotte và Nesterenko, phát biểu mà không chứng minh) {lean="none: not in the pinned Mathlib"}
Cho $\alpha_1, \alpha_2$ là các số đại số thực dương độc lập nhân tính, và cho $d = [\mathbb{Q}(\alpha_1, \alpha_2) : \mathbb{Q}]$. Cho $a_i \geq \max\bigl(h(\alpha_i), \frac1d\lvert\log\alpha_i\rvert, \frac1d\bigr)$ với $i = 1, 2$, cho $b_1, b_2$ là các số nguyên dương, $b' = \frac{b_1}{d\,a_2} + \frac{b_2}{d\,a_1}$ và $\Lambda = b_2\log\alpha_2 - b_1\log\alpha_1$. Khi đó
$$ \log\lvert\Lambda\rvert \geq -24.34\,d^4\Bigl(\max\bigl(\log b' + 0.14, \tfrac{21}d, \tfrac12\bigr)\Bigr)^2a_1a_2 . $$ {#eq:dbak-two-logs}
:::

Đây là Hệ quả 2 của bài báo [@laurentmignottenesterenko1995]. Sự độc lập có nghĩa là $\alpha_1^{b_1} \neq \alpha_2^{b_2}$ với các số nguyên không cùng bằng $0$, nên $\Lambda \neq 0$ tự động đúng.

::: example ex:dbak-three-constants (Trở lại các lũy thừa của 2 và 3)
Cho $\Lambda = a\log2 - b\log3$ với các số nguyên dương và $B = \max(a, b)$. Ở đây $n = 2$ và $d = 1$. Các độ cao là $\log2$ và $\log3$. Trong @eq:dbak-baker-wustholz và @eq:dbak-two-logs, phải thay độ cao thứ nhất bằng $1$. Ta được
$$ \begin{aligned} \log\lvert\Lambda\rvert &> -1.38 \cdot 10^9 \cdot \log B &&\text{(Baker và Wüstholz)}, \\ \log\lvert\Gamma\rvert &> -5.87 \cdot 10^8 \cdot (1 + \log B) &&\text{(Matveev)}, \\ \log\lvert\Lambda\rvert &\geq -26.8\max(\log b' + 0.14, 21)^2 &&\text{(hai lôgarit)} . \end{aligned} $$
Cận thứ ba tốt hơn với mọi $B$ gặp trong thực tế. Các cận này cách sự thật bao xa? Với $(1054, 665)$, cận thứ ba là $\lvert\Lambda\rvert \geq e^{-11793}$, còn giá trị là $e^{-10.04}$. Cận thứ nhất của @sec:dbak-opening ở đó là $e^{-731}$, nên nó tốt hơn. Nếu lấy $a$ tốt nhất cho mỗi $b$, nó trở nên kém hơn kể từ $b = 10734$.
:::

Vậy các định lý không nói điều gì có ích cho các số nhỏ. Chúng chặn các nghiệm của một phương trình bởi một số tường minh khổng lồ, và một phép tính phải tìm các nghiệm nằm dưới số đó. Mục tiếp theo làm việc này. Về lịch sử của các hằng số, xem [@bakerwustholz2007] và [@bugeaud2018]. Yu có các định lý $p$-adic cùng loại [@yu2007].

::: pitfall pit:dbak-hypotheses (Trước khi dùng một cận)
Hãy chứng minh riêng rằng $\Lambda \neq 0$ hoặc $\Gamma \neq 0$. Lấy $d$ là bậc của một trường chứa *mọi* $\alpha_i$, và lấy $B$ là một cận cho *từng* số mũ.
:::

::: check chk:dbak-explicit
1. Trong @thm:dbak-matveev, cho $n$ và $d$ cố định. Cận cho $\log\lvert\Gamma\rvert$ thay đổi theo thừa số nào nếu thay $B$ bằng $B^2$?
2. Số $A_i$ nào ứng với $\alpha = 1.1$ trong $K = \mathbb{Q}$?
3. Vì sao không thể dùng @thm:dbak-two-logs với $\alpha_1 = 2$ và $\alpha_2 = 8$?
:::
