---
title: Phép dựng Kronecker
source: content/A5-galois-theory/02-splitting-fields/02-splf-kronecker.md
source_hash: "10edc073"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{Q}$, các nghiệm của một đa thức đã nằm sẵn trong $\mathbb{C}$, và ta chỉ cần chọn ra một trường con. Trên $\mathbb{F}_2$, hoặc trên một trường trừu tượng $K$, không có $\mathbb{C}$ nào để tìm trong đó. Phép dựng Kronecker tạo ra một nghiệm khi chưa có nghiệm nào trong tay. A4 đã chứng minh nó (@cor:rquo-root-exists). Cho $f \in K[x]$ có bậc ít nhất 1, và cho $p$ là một nhân tử bất khả quy của $f$. Khi đó $K[x]/(p)$ là một trường chứa $K$, và lớp của $x$ là một nghiệm của $f$ trong trường đó. Bậc của nó trên $K$ là $\deg p \le \deg f$.

Để đi tới mọi nghiệm, ta lặp lại phép dựng. Ghép thêm một nghiệm $\alpha_1$. Trên $K(\alpha_1)$, định lý về nghiệm và nhân tử tách ra $x - \alpha_1$, và thương có bậc nhỏ hơn một. Ghép thêm một nghiệm của thương, và cứ thế tiếp tục. @fig:splf-kronecker cho thấy dãy các trường.

::: figure fig:splf-kronecker {fig=a5-splf-kronecker width=0.95}
Phép dựng Kronecker cho một đa thức $f$ bậc $n$. Mỗi bước ghép thêm một nghiệm của phần còn lại của $f$. Ở bước từ $K_{i-1}$ tới $K_i = K_{i-1}(\alpha_i)$, đa thức còn lại có bậc $n - i + 1$, nên bước đó có bậc nhiều nhất là $n - i + 1$. Tích các bậc nhiều nhất là $n!$.
:::

::: theorem thm:splf-existence (Sự tồn tại của một trường chứa mọi nghiệm)
Cho $f \in K[x]$ có bậc $n \geq 1$. Có một mở rộng $L/K$ sao cho $f$ tách được hoàn toàn trên $L$ dưới dạng $f = c(x - \alpha_1) \cdots (x - \alpha_n)$ và $L = K(\alpha_1, \dots, \alpha_n)$. Với mọi $L$ như vậy, $[L : K] \le n!$.
:::

::: proof
Quy nạp theo $n$. Với $n = 1$, $f = c(x - \alpha_1)$ với $\alpha_1 \in K$, và $L = K$ thỏa mãn. Cho $n \geq 2$. Theo A4, @cor:rquo-root-exists, có một mở rộng $K_1 = K(\alpha_1)$ trong đó $f$ có một nghiệm $\alpha_1$, với $[K_1 : K] \le n$. Theo định lý về nghiệm và nhân tử, $f = (x - \alpha_1)g$ với $g \in K_1[x]$ có bậc $n - 1$. Theo giả thiết quy nạp, áp dụng cho $g$ trên $K_1$, có một mở rộng $L = K_1(\alpha_2, \dots, \alpha_n)$ trên đó $g$ tách được hoàn toàn dưới dạng $c(x - \alpha_2) \cdots (x - \alpha_n)$. Khi đó $f$ tách được hoàn toàn trên $L$, và $L = K(\alpha_1, \dots, \alpha_n)$.

Với cận trên, cho $L = K(\alpha_1, \dots, \alpha_n)$ là một trường bất kỳ như vậy, và cho $K_i = K(\alpha_1, \dots, \alpha_i)$. Trên $K_{i-1}$, đa thức $f_i = f/(c(x - \alpha_1) \cdots (x - \alpha_{i-1}))$ có bậc $n - i + 1$ và có nghiệm $\alpha_i$. Vậy $[K_i : K_{i-1}] = \deg m_{\alpha_i, K_{i-1}} \le n - i + 1$. Theo công thức tháp (A2, @thm:fld-tower),
$$ [L : K] = \prod_{i=1}^{n} [K_i : K_{i-1}] \le n(n-1)\cdots 1 = n! . $$
:::

::: lean thm:splf-existence
:::

Chứng minh không cần một trường nào trong đó các nghiệm đã tồn tại sẵn. Mỗi $K_i$ là một vành thương của một vành đa thức trên $K_{i-1}$, nên phép dựng áp dụng được như nhau trên $\mathbb{Q}$, trên $\mathbb{F}_p$ và trên $\mathbb{F}_p(t)$.

::: example ex:splf-kronecker-cbrt2 (Phép dựng Kronecker cho x³ − 2)
Trên $\mathbb{Q}$, đa thức $x^3 - 2$ là bất khả quy, nên bước đầu tiên là $K_1 = \mathbb{Q}[x]/(x^3 - 2)$, có bậc 3. Gọi lớp của $x$ trong đó là $t$. Trên $K_1$,
$$ x^3 - 2 = (x - t)(x^2 + tx + t^2) . $$
Trường $K_1$ đẳng cấu với $\mathbb{Q}(\sqrt[3]{2}) \subset \mathbb{R}$ qua $t \mapsto \sqrt[3]{2}$, và @sec:splf-roots đã chỉ ra rằng đa thức bậc hai không có nghiệm ở đó. Vậy nó bất khả quy trên $K_1$, và $K_2 = K_1[x]/(x^2 + tx + t^2)$ có bậc 2 trên $K_1$. Trong $K_2$ đa thức bậc hai tách được hoàn toàn, nên $K_3 = K_2$. Các bậc là $3 \cdot 2 \cdot 1 = 6 = 3!$, và cận của định lý đạt được.
:::

::: example ex:splf-kronecker-f2 (Phép dựng Kronecker trên F₂)
Trên $\mathbb{F}_2$, đa thức $x^2 + x + 1$ là bất khả quy. Bước đầu tiên cho $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$, với lớp $\alpha$ của $x$. Khi đó $x^2 + x + 1 = (x - \alpha)(x - \alpha - 1)$, nên bước thứ hai có bậc 1, và $[L : \mathbb{F}_2] = 2 = 2!$. Với $x^3 + x + 1$ trên $\mathbb{F}_2$, bước đầu tiên có bậc 3 và bước thứ hai có bậc 1: nếu $\beta$ là một nghiệm thì $\beta^2$ và $\beta^4 = \beta^2 + \beta$ cũng vậy. Vậy cận $3! = 6$ còn rất xa mới đạt được. Chương 5 giải thích vì sao: trên một trường hữu hạn, một nghiệm luôn cho mọi nghiệm khác.
:::

::: pitfall pit:splf-factor-first (Hãy ghép thêm một nghiệm của một nhân tử bất khả quy)
Vành $K[x]/(f)$ chỉ là một trường khi $f$ bất khả quy. Với $f = (x^2 - 2)(x^2 - 3)$, vành $\mathbb{Q}[x]/(f)$ có ước của không: các lớp của $x^2 - 2$ và $x^2 - 3$ khác không và tích của chúng bằng không. Phép dựng Kronecker trước hết chọn một nhân tử bất khả quy $p$ của $f$, rồi mới lập $K[x]/(p)$.
:::

::: check chk:splf-kronecker
1. Kiểm tra rằng $\beta^2$ là một nghiệm của $x^3 + x + 1$ trên $\mathbb{F}_2$ mỗi khi $\beta$ là nghiệm, dùng $(a + b)^2 = a^2 + b^2$.
2. Các bậc $[K_1 : K]$ có thể có của bước đầu tiên trong phép dựng Kronecker cho $f = (x^2 - 2)(x^3 - 2)$ trên $\mathbb{Q}$ là gì?
3. Cho một đa thức bậc 4 trên $\mathbb{Q}$ mà phép dựng của nó có mọi bước đều có bậc 1.
:::
