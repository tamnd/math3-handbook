---
title: "Các hàm giống hàm mũ"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/07-dlwt-e-functions.md
source_hash: "2cef9f9a"
translator: agent
reviewed_by: ""
---

Chứng minh đã dùng những gì của hàm mũ? Trong $\sum z^n/n!$, các giai thừa là mẫu số, và các tử số là những số nguyên không tăng. Ngoài ra, đạo hàm của $e^z$ không cho hàm mới nào. Năm 1929, Siegel mô tả một lớp hàm lớn có các tính chất này [@siegel1929]. Với một trường số $K$ và $a \in K$, gọi $\operatorname{house}(a)$ là giá trị tuyệt đối lớn nhất của một liên hợp của $a$ (@def:nfld-house).

::: definition def:dlwt-e-function (Hàm $E$)
Cho $K$ là một trường số và $a_n \in K$ với $n \geq 0$. Chuỗi $f(z) = \sum_{n \geq 0}a_n\frac{z^n}{n!}$ là một **hàm E** nếu các điều kiện sau đúng.

1. Hàm $f$ thỏa mãn một phương trình vi phân tuyến tính $q_mf^{(m)} + \dots + q_1f' + q_0f = 0$ với các đa thức $q_j$ trên $\overline{\mathbb{Q}}$ không cùng bằng không.
2. Với mỗi $\varepsilon > 0$, ta có $\operatorname{house}(a_n) \leq n^{\varepsilon n}$ với mọi $n$ đủ lớn.
3. Với mỗi $\varepsilon > 0$ và mọi $n$ đủ lớn, tồn tại một số nguyên $d$ với $1 \leq d \leq n^{\varepsilon n}$ sao cho $da_0, \dots, da_n$ là số nguyên đại số.
:::

Điều kiện 2 với $\varepsilon = \frac12$ cho thấy rằng chuỗi hội tụ với mọi $z \in \mathbb{C}$. Mỗi cận $C^n$ đều được phép trong các điều kiện 2 và 3, vì $C \leq n^\varepsilon$ với $n$ đủ lớn.

::: example ex:dlwt-bessel (Hàm mũ và một hàm Bessel)
Với $\alpha$ đại số, hàm $e^{\alpha z}$ là một hàm $E$: ta có $a_n = \alpha^n$, và $d = l^n$ là một mẫu số chung nếu $l\alpha$ là số nguyên đại số. Hàm Bessel
$$ J_0(z) = \sum_{k=0}^\infty\frac{(-1)^k}{(k!)^2}\Bigl(\frac z2\Bigr)^{2k} = \sum_{k=0}^\infty(-1)^k\,4^{-k}\binom{2k}{k}\,\frac{z^{2k}}{(2k)!} $$
là một hàm $E$. Các số $4^{-k}\binom{2k}{k}$ nằm giữa $0$ và $1$, và $4^k$ là một mẫu số chung cho đến chỉ số $2k$. Phương trình là $zJ_0'' + J_0' + zJ_0 = 0$. Chuỗi $\sum_{n \geq 1}z^n/n = \sum_{n \geq 1}(n-1)!\,z^n/n!$ không phải là một hàm $E$, vì các $a_n$ của nó tăng quá nhanh.
:::

::: theorem thm:dlwt-siegel-shidlovskii (Siegel và Shidlovskii, phát biểu mà không chứng minh) {lean="none: far from Mathlib; T22 proves the theorem"}
Cho $f_1, \dots, f_n$ là các hàm $E$ với $f_i' = \sum_{j=1}^nq_{ij}f_j$ với $1 \leq i \leq n$, trong đó các $q_{ij}$ là hàm hữu tỉ trên $\overline{\mathbb{Q}}$. Giả sử $f_1, \dots, f_n$ độc lập đại số trên trường $\mathbb{C}(z)$ các hàm hữu tỉ. Cho $\alpha \neq 0$ là một số đại số không phải là cực điểm của $q_{ij}$ nào. Khi đó các số $f_1(\alpha), \dots, f_n(\alpha)$ độc lập đại số trên $\mathbb{Q}$.
:::

Đây là **định lý Siegel-Shidlovskii**. Các chứng minh có trong [@shidlovskii1989] và trong [@baker1975b, Chapter 11], và T22 đưa ra một chứng minh. Vậy một câu hỏi về các số trở thành một câu hỏi về các hàm, và câu hỏi này thường dễ hơn.

Lấy các số đại số $\alpha_i$ độc lập tuyến tính trên $\mathbb{Q}$. Khi đó các hàm $e^{\alpha_1z}, \dots, e^{\alpha_nz}$ độc lập đại số trên $\mathbb{C}(z)$, và định lý tại điểm $1$ lại cho @thm:dlwt-independence. Với $f_1 = J_0$ và $f_2 = J_0'$, hệ là $f_1' = f_2$ và $f_2' = -f_1 - f_2/z$, chỉ có một cực điểm tại $0$. Siegel đã chứng minh rằng hai hàm này độc lập đại số. Vậy $J_0(1) = 0.76519\ldots$ siêu việt, và mọi không điểm của $J_0$ đều siêu việt.

## Phương pháp dừng lại ở đâu

Số $e^\pi$ là giá trị của $e^z$ tại điểm $\pi$, và điểm này không phải là số đại số. Nó cũng là giá trị của $e^{\pi z}$ tại điểm $1$, nhưng các hệ số $\pi^n$ của hàm này không cùng nằm trong một trường số nào. Với $2^{\sqrt2}$, giá trị của $e^{z\log2}$ tại $\sqrt2$, ta cũng phải chọn giữa một điểm xấu và các hệ số xấu. Trong cả hai trường hợp, các số $F_i(\alpha_k)$ không phải là số đại số, và cận dưới ở bước 3 của kế hoạch trong @sec:dlwt-opening không còn đúng với chúng.

Chương 5 dùng một sự kiện khác: hai hàm $2^z$ và $2^{\sqrt2z}$ sẽ có giá trị đại số tại mọi điểm $a + b\sqrt2$ với $a$ và $b$ nguyên, nếu $2^{\sqrt2}$ là số đại số. Việc này cần một hàm phụ trợ mà không ai có thể viết ra.

::: check chk:dlwt-e-functions
1. Chứng tỏ rằng $\cos z$ là một hàm $E$.
2. Tính $a_4$ của $J_0$.
3. Tại sao định lý loại trừ $\alpha = 0$?
:::
