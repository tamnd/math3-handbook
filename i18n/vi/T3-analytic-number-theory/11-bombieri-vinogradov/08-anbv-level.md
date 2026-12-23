---
title: "Mức phân bố"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/08-anbv-level.md
source_hash: "89243c9c"
translator: agent
reviewed_by: ""
---

Tổng các sai số còn nhỏ cho tới đâu?

## Một tên gọi cho số mũ

::: definition def:anbv-level (Mức phân bố)
Cho $0 < \theta \le 1$. Các số nguyên tố có [[level-of-distribution|**mức phân bố**]] $\theta$ nếu với mọi $\varepsilon > 0$ và $A > 0$ và mọi $x \ge 3$
$$ \sum_{q \le x^{\theta - \varepsilon}} \ \max_{\gcd(a, q) = 1} \Big| \pi(x; q, a) - \frac{\operatorname{li}(x)}{\varphi(q)} \Big| = O_{A, \varepsilon}\Big( \frac{x}{(\log x)^A} \Big) . $$ {#eq:anbv-level}
:::

Nếu các số nguyên tố có mức $\theta$, thì chúng có mọi mức nhỏ hơn. Theo cách nói này, định lý Bombieri-Vinogradov khẳng định rằng *các số nguyên tố có mức $\frac12$*, theo @cor:anbv-pi-form: với mỗi $B$, ta có $x^{1/2 - \varepsilon} \le \sqrt x \, (\log x)^{-B}$ khi $x$ lớn. Theo @eq:anbv-under-grh, giả thuyết Riemann tổng quát không cho mức nào tốt hơn.

::: pitfall pit:anbv-level-definitions
Một số tác giả bỏ $\varepsilon$ và xét tổng trên $q \le x^\theta$. Khi đó định lý nói rằng mọi $\theta < \frac12$ là một mức.
:::

## Giả thuyết

Nếu các sai số là ngẫu nhiên với độ lớn $\sqrt{x / q}$, thì tổng của chúng với $q \le Q$ vào khoảng $\sqrt{xQ}$. Số này nhỏ hơn $x$ với mọi $Q$ cho tới $x$ chia cho các lũy thừa của lôgarit. Vậy ta có thể hy vọng nhiều hơn $\frac12$. [[elliott-halberstam-conjecture|**Giả thuyết Elliott-Halberstam**]] nói rằng *các số nguyên tố có mức 1* [@elliotthalberstam1970]. Nói cách khác, với mỗi $\theta < 1$ cố định, tổng trên $q \le x^\theta$ là $O_{A, \theta}(x (\log x)^{-A})$.

Có thể thay $x^{1 - \varepsilon}$ bằng $x (\log x)^{-B}$ không? Mô hình ngẫu nhiên cho phép điều đó, nhưng câu trả lời là không. Friedlander và Granville lấy một số nguyên $a$ và cộng các sai số $|\psi(x; q, a) - \frac{x}{\varphi(q)}|$ trên các $q \le x (\log x)^{-B}$ nguyên tố cùng nhau với $a$. Với mỗi $B > 0$ cố định, có $x$ và $a$ lớn tùy ý để tổng này ít nhất là một hằng số dương nhân với $x$ [@friedlandergranville1989]. Trong miền như vậy, một lớp chỉ có ít số nguyên tố, số lượng cỡ một lũy thừa của $\log x$. Với mỗi $\theta < 1$ cố định, giả thuyết vẫn còn mở.

## Các môđun vượt quá căn bậc hai

Chưa ai chứng minh được mức nào lớn hơn $\frac12$. Nhưng có những kết quả với các môđun vượt quá $\sqrt x$, nếu ta đòi hỏi ít hơn giá trị lớn nhất trên mọi lớp và các giá trị tuyệt đối. @fig:anbv-levels cho thấy hai kết quả như vậy. Ta phát biểu chúng mà không chứng minh.

::: figure fig:anbv-levels {fig=t3-anbv-levels width=0.95}
Các số mũ $\theta$ của $Q = x^\theta$. Tới $\frac12$: định lý Bombieri-Vinogradov. Tới $\frac12 + \frac{1}{584}$: các môđun trơn và các lớp mà Zhang cần. Tới $\frac47$: một lớp cố định và các trọng số đặc biệt. Tới 1: giả thuyết của Elliott và Halberstam. Đường bên dưới phóng to phần gần $\frac12$.
:::

Bombieri, Friedlander và Iwaniec cố định một số nguyên $a \ne 0$. Họ nghiên cứu các tổng của $\lambda(q) \big( \psi(x; q, a) - \frac{x}{\varphi(q)} \big)$ trên $q \le Q$ với $\gcd(a, q) = 1$, trong đó các trọng số $\lambda(q)$ có những dạng đặc biệt. Với các trọng số dễ tách thành tích, họ đạt tới $Q = x^{4/7 - \varepsilon}$. Với trọng số hằng $\lambda(q) = 1$, các sai số có thể triệt tiêu nhau, và họ đạt tới $Q = x (\log x)^{-B}$ với $B$ phụ thuộc vào $A$. Điều này cho một số hạng chính thứ hai trong bài toán của Titchmarsh, và một sai số nhỏ hơn $x$ một thừa số là lũy thừa bất kỳ của $\log x$ [@bfi1986].

## Khoảng cách nhỏ giữa các số nguyên tố

Vì sao việc mức có lớn hơn $\frac12$ hay không lại quan trọng? Goldston, Pintz và Yıldırım tìm ra một cái sàng cho các cặp số nguyên tố, trong đó mức quyết định kết quả [@goldston2009]:

- nếu các số nguyên tố có một mức $\theta > \frac12$, thì có một hằng số $H(\theta)$ sao cho có vô hạn cặp số nguyên tố cách nhau không quá $H(\theta)$;
- nếu giả thuyết Elliott-Halberstam đúng, thì có vô hạn cặp số nguyên tố cách nhau không quá 16;
- không cần giả thuyết nào, $\liminf \frac{p_{n + 1} - p_n}{\log p_n} = 0$, trong đó $p_n$ là số nguyên tố thứ $n$.

Định lý của chương này đứng ngay ở ranh giới của khẳng định thứ nhất. Zhang đã vượt qua ranh giới đó. Ông chứng minh một kết quả như @eq:anbv-level cho các môđun tới $x^{1/2 + 1/584}$. Tổng của ông chỉ gồm các $q$ không có ước chính phương mà mọi ước nguyên tố đều nhỏ hơn một lũy thừa nhỏ cố định của $x$. Nó cũng chỉ gồm các lớp mà cái sàng cần. Từ đó ông kết luận rằng có vô hạn cặp số nguyên tố cách nhau ít hơn $7 \cdot 10^7$ [@zhang2014].

Maynard thay đổi các trọng số của cái sàng, và khi đó mọi mức $\theta > 0$ đều đủ. Với định lý Bombieri-Vinogradov, ông chứng minh rằng có vô hạn cặp số nguyên tố cách nhau không quá 600. Nếu giả thuyết Elliott-Halberstam đúng, cận của ông là 12 [@maynard2015].

::: check chk:anbv-level
1. Giả sử các số nguyên tố có mức $\theta$. Từ @def:anbv-level, hãy chứng tỏ rằng chúng có mức $\theta'$ với mọi $0 < \theta' < \theta$.
2. Vì sao @thm:anbv-bdh không chứng minh được mức 1?
3. Người ta phỏng đoán điều gì với $Q = x^{0.99}$, và đã biết điều gì với $Q = x (\log x)^{-10}$?
:::
