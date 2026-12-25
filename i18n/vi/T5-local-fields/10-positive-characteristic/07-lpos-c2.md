---
title: "Đủ nhiều biến"
source: content/T5-local-fields/10-positive-characteristic/07-lpos-c2.md
source_hash: "f55fd0b5"
translator: agent
reviewed_by: ""
---

Một phương trình tuyến tính thuần nhất hai ẩn có một nghiệm không tầm thường trên mọi trường. Với các phương trình bậc cao hơn, số ẩn cũng có ích, nhưng bao nhiêu ẩn là đủ thì còn tùy vào trường. Trên $\mathbb{R}$, không có số ẩn nào là đủ đối với $x_1^2 + \dots + x_n^2 = 0$. Trong mục này, ta chứng tỏ rằng các trường hữu hạn chỉ cần ít biến, và $\mathbb{F}_q((t))$ chỉ cần nhiều hơn một chút.

Một *dạng* bậc $d \geq 1$ là một đa thức thuần nhất bậc đó. Mỗi dạng đều có nghiệm $(0, \dots, 0)$, và ta gọi mọi nghiệm khác là nghiệm không tầm thường.

::: definition def:lpos-cr (Tính chất $C_r$)
Cho $r \geq 0$ là một số nguyên. Một trường $k$ là một **trường $C_r$** nếu với mỗi $d \geq 1$, mỗi dạng bậc $d$ trên $k$ có nhiều hơn $d^r$ biến đều có một nghiệm không tầm thường trong $k$.
:::

::: lean def:lpos-cr
:::

Với $r = 0$, điều này nói rằng mỗi dạng hai biến đều có một nghiệm không tầm thường, và điều này đúng khi và chỉ khi $k$ là trường đóng đại số. Một trường có tính chất $C_r$ thì cũng có tính chất $C_{r + 1}$.

## Các trường hữu hạn

::: theorem thm:lpos-chevalley-warning (Định lý Chevalley-Warning)
Cho $f_1, \dots, f_m \in \mathbb{F}_q[x_1, \dots, x_n]$ là các đa thức có bậc lần lượt không vượt quá $d_1, \dots, d_m$, với $d_1 + \dots + d_m < n$. Khi đó số nghiệm chung trong $\mathbb{F}_q^n$ chia hết cho $p$.
:::

::: proof
Trước hết ta tính $s_a = \sum_{x \in \mathbb{F}_q} x^a$ với $0 \leq a < q - 1$, trong đó $0^0 = 1$. Với $a = 0$, tổng này là $q = 0$. Với $a > 0$, cho $g$ là một phần tử sinh của nhóm cyclic $\mathbb{F}_q^\times$. Khi đó $g^a \neq 1$. Phép nhân với $g$ hoán vị $\mathbb{F}_q$, nên $s_a = g^as_a$, và $s_a = 0$.

Bây giờ ta xét đa thức
$$ N(x) = \prod_{i = 1}^m \bigl( 1 - f_i(x)^{q - 1} \bigr) . $$ {#eq:lpos-indicator}
Với $y \in \mathbb{F}_q$, lũy thừa $y^{q - 1}$ bằng $1$ nếu $y \neq 0$, và bằng $0$ nếu $y = 0$. Vậy $N(x)$ bằng $1$ tại mỗi nghiệm chung và bằng $0$ tại mọi điểm khác. Tổng của $N(x)$ trên mọi $x \in \mathbb{F}_q^n$ là số nghiệm chung modulo $p$.

Bậc của $N(x)$ không vượt quá $(q - 1)(d_1 + \dots + d_m) < (q - 1)n$. Vậy trong mỗi đơn thức $x_1^{a_1} \cdots x_n^{a_n}$ của $N(x)$, có một số mũ $a_j$ nhỏ hơn $q - 1$. Tổng của đơn thức này trên $\mathbb{F}_q^n$ là tích $s_{a_1} \cdots s_{a_n}$, và thừa số $s_{a_j}$ bằng $0$. Vậy toàn bộ tổng bằng $0$.
:::

::: lean thm:lpos-chevalley-warning
:::

Đây là **định lý Chevalley-Warning**. Ta dùng nó chủ yếu cho các dạng.

::: corollary cor:lpos-common-zero (Các dạng trên một trường hữu hạn) {lean="none: thư viện này chỉ có phát biểu cho một dạng, không có cho một hệ các dạng"}
Nếu $f_1, \dots, f_m$ là các dạng trên $\mathbb{F}_q$ và tổng các bậc của chúng nhỏ hơn số biến thì chúng có một nghiệm chung không tầm thường. Nói riêng, $\mathbb{F}_q$ là một trường $C_1$.
:::

::: proof
Điểm $0$ là một nghiệm chung, và số nghiệm chung chia hết cho $p \geq 2$.
:::

Vậy mỗi dạng toàn phương ba biến trên $\mathbb{F}_q$ đều có một nghiệm không tầm thường. Số biến không thể nhỏ hơn: chuẩn của $\mathbb{F}_{q^d}$ trên $\mathbb{F}_q$ là một dạng bậc $d$ có $d$ biến và chỉ có nghiệm tầm thường (@exr:lpos-warning).

## Chuỗi Laurent trên một trường hữu hạn

::: theorem thm:lpos-lang (Định lý Lang cho chuỗi Laurent) {lean="none: Mathlib có định lý Chevalley-Warning, nhưng không có định lý Lang cho các trường chuỗi Laurent"}
Trường $K = \mathbb{F}_q((t))$ là một trường $C_2$: mỗi dạng bậc $d$ trên $K$ có $n > d^2$ biến đều có một nghiệm không tầm thường trong $K$.
:::

::: proof
Cho $f(x_1, \dots, x_n)$ là dạng đã cho. Ta nhân nó với một lũy thừa của $t$ để các hệ số của nó thuộc $\mathcal{O} = \mathbb{F}_q[[t]]$. Ta chứng tỏ rằng $f$ có một nghiệm nguyên thủy modulo $t^m$ với mỗi $m \geq 1$. Khi đó $f$ có một nghiệm không tầm thường trong $K$ theo phần 2 của @prop:lhen-compactness.

Cho $N \geq 0$ là một số nguyên mà ta sẽ chọn sau. Ta tìm một nghiệm trong số các đa thức theo $t$ có bậc không vượt quá $N$,
$$ x_i = x_{i0} + x_{i1}t + \dots + x_{iN}t^N \qquad (1 \leq i \leq n) , $$ {#eq:lpos-unknown-digits}
với $n(N + 1)$ chữ số chưa biết $x_{ij} \in \mathbb{F}_q$. Ta thế chúng vào $f$ và sắp xếp theo các lũy thừa của $t$. Kết quả là
$$ f(x) = F_0 + F_1t + F_2t^2 + \cdots , $$
trong đó mỗi $F_\ell$ là $0$ hoặc là một dạng bậc $d$ theo các chữ số với các hệ số trong $\mathbb{F}_q$. Đặt $M = dN + m$. Theo @cor:lpos-common-zero, $M$ dạng $F_0, \dots, F_{M - 1}$ có một nghiệm chung không tầm thường nếu
$$ d(dN + m) < n(N + 1) . $$ {#eq:lpos-count-unknowns}
Vì $n > d^2$, điều này đúng với mọi $N$ đủ lớn. Ta cố định một $N$ như vậy và một nghiệm như vậy. Nó cho một vectơ $x \neq 0$ với $f(x) \equiv 0 \pmod{t^M}$.

Cho $t^s$ là lũy thừa lớn nhất của $t$ mà mọi $x_i$ đều chia hết cho nó. Khi đó $s \leq N$, vì ít nhất một $x_i$ không phải là đa thức không, và bậc của nó không vượt quá $N$. Vectơ $y = t^{-s}x$ là nguyên thủy, và $f(y) = t^{-ds}f(x)$ chia hết cho $t^{M - ds}$. Ở đây $M - ds \geq M - dN = m$. Vậy $y$ là một nghiệm nguyên thủy modulo $t^m$.
:::

Chứng minh này là một phép đếm số ẩn và số phương trình. Trong @fig:lpos-lang, phép đếm được vẽ thành hình.

::: example ex:lpos-lang-count (Năm biến và bốn biến)
Cho $d = 2$ và $m = 5$. Với $n = 5$, bất đẳng thức @eq:lpos-count-unknowns là $4N + 10 < 5N + 5$. Nó đúng khi $N \geq 6$. Vậy $35$ chữ số thỏa mãn $17$ phương trình bậc hai, và $2 \cdot 17 = 34 < 35$. Với $n = 4$, bất đẳng thức là $4N + 10 < 4N + 4$, và nó sai với mọi $N$.
:::

::: figure fig:lpos-lang {fig=t5-lpos-lang width=0.85}
Số ẩn và số phương trình đối với một dạng toàn phương và $m = 5$. Đường liền là tổng $2(2N + 5)$ các bậc của các phương trình. Các chấm trên đường dốc hơn là $5(N + 1)$ ẩn khi có năm biến. Chúng vượt lên trên đường liền tại $N = 6$. Các chấm rỗng ứng với bốn biến có cùng độ dốc với đường liền và luôn ở dưới nó.
:::

Với $n = d^2$, đây không chỉ là thất bại của phương pháp. Cận $d^2$ là chặt.

::: example ex:lpos-sharp (Bốn biến là không đủ)
Cho $q$ lẻ, và cho $u \in \mathbb{F}_q^\times$ không phải là bình phương. Dạng
$$ f(x, y, z, w) = (x^2 - uy^2) + t(z^2 - uw^2) $$
chỉ có nghiệm tầm thường trong $\mathbb{F}_q((t))$. Thật vậy, $x^2 - uy^2$ là chuẩn của $x + y\sqrt u$ từ mở rộng bậc hai không phân nhánh, nên định giá của nó là số chẵn hoặc $\infty$ (@prop:lunr-norm-units). Định giá của phần thứ hai là số lẻ hoặc $\infty$. Hai phần tử như vậy có tổng bằng $0$ chỉ khi cả hai đều bằng $0$.

Cách xây dựng này cũng dùng được cho mọi trường địa phương và mọi bậc $d$, với dạng chuẩn của mở rộng không phân nhánh bậc $d$ và với các thừa số $1, \pi, \dots, \pi^{d - 1}$. Với $\mathbb{Q}_p$ và $d = 3$, đây là @exr:lpos-nine.
:::

::: corollary cor:lpos-five (Dạng toàn phương năm biến) {lean="none: chứng minh cần định lý Lang, mà Mathlib không có"}
Mỗi dạng toàn phương có ít nhất năm biến trên $\mathbb{F}_q((t))$ đều có một nghiệm không tầm thường. Điều này đúng cả khi $q$ chẵn.
:::

Chương 11 chứng minh cùng một phát biểu cho $\mathbb{Q}_p$, bằng một phương pháp khác.

## Vì sao phép đếm thất bại với $\mathbb{Q}_p$

Các phần tử của $\mathbb{Z}_p$ cũng có các chữ số. Vì sao ta không thể dùng lại chứng minh trên? Bước thất bại là việc sắp xếp theo các lũy thừa của $t$. Trong $\mathbb{F}_q[[t]]$, hai chuỗi được cộng theo từng chữ số, nên hệ số $F_\ell$ là một dạng bậc $d$ theo các chữ số. Trong $\mathbb{Z}_p$ có các số nhớ. Theo @thm:lwit-integral, chữ số thứ $\ell$ của một tổng là một đa thức theo các chữ số của các số hạng, nhưng bậc của nó có thể bằng $p^\ell$. Vậy tổng các bậc tăng như một lũy thừa của $p$, trong khi số ẩn chỉ tăng tuyến tính theo $N$. Khi đó bất đẳng thức sai với mọi $m$ đủ lớn.

Điều này cho thấy chứng minh trên không áp dụng được. Nó không cho thấy định lý là sai đối với $\mathbb{Q}_p$. Mục tiếp theo trả lời câu hỏi đó.

::: check chk:lpos-c2
1. Hãy kiểm tra định lý Chevalley-Warning với $x^2 + y^2 + z^2 = 0$ trên $\mathbb{F}_3$ bằng cách đếm các nghiệm.
2. Trong chứng minh của @thm:lpos-lang, $N$ nào là đủ cho một dạng bậc ba có $10$ biến và $m = 5$?
3. Cho $k$ là một trường $C_1$ và $\ell/k$ là một mở rộng hữu hạn bậc $d$. Hãy chứng tỏ rằng mỗi $a \in k$ là chuẩn của một phần tử thuộc $\ell$. Gợi ý: dạng $N_{\ell/k}(x) - ay^d$ có $d + 1$ biến.
:::
