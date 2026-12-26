---
title: "Cả mặt phẳng"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/09-dzet-functional-equation.md
source_hash: "1d985fc7"
translator: agent
reviewed_by: ""
---

Các chứng minh của chúng tôi chỉ dùng $\zeta_K(s)$ với $\operatorname{Re} s > 1 - \frac1n$. Hàm này tồn tại trên cả mặt phẳng, và nó có một đối xứng. Mục này phát biểu các sự kiện mà không chứng minh, và một giả thuyết. Phần sau của tập này không dựa vào chúng.

## Phương trình hàm

Với một trường số $K$ có ký số $(r_1, r_2)$, đặt
$$ \Lambda_K(s) = \lvert d_K\rvert^{s/2}\bigl(\pi^{-s/2}\,\Gamma(\tfrac s2)\bigr)^{r_1}\bigl((2\pi)^{-s}\,\Gamma(s)\bigr)^{r_2}\,\zeta_K(s) . $$
Có một nhân tử cho mỗi phép nhúng thực và một nhân tử cho mỗi cặp phép nhúng phức.

::: theorem thm:dzet-functional-equation (Hecke) {lean="none: phương trình hàm của hàm zeta Dedekind cần lập luận hàm theta của Hecke, mà Mathlib không có"}
Hàm $\zeta_K$ thác triển thành một hàm chỉnh hình trên $\mathbb{C} \setminus \{1\}$, và
$$ \Lambda_K(s) = \Lambda_K(1 - s) . $$ {#eq:dzet-functional-equation}
:::

Ta phát biểu định lý này mà không chứng minh [@hecke1917; @neukirch1999]. Với $K = \mathbb{Q}$, đây là phương trình hàm của $\zeta(s)$. Phương trình chuyển cực điểm tại $s = 1$ tới điểm $s = 0$, và ở đó công thức số lớp có dạng ngắn nhất.

::: example ex:dzet-at-zero (Công thức tại $s = 0$)
Cho $s \to 0$. Theo @eq:dzet-functional-equation và thặng dư tại $1$, với $\Gamma(\frac12) = \sqrt\pi$,
$$ \Lambda_K(s) \sim \lvert d_K\rvert^{1/2}(2\pi)^{-r_2} \cdot \frac{h_K\kappa_K}{-s} = -\frac{2^{r_1}h_KR_K}{w_K} \cdot \frac1s . $$
Ở phía bên kia, $\Gamma(\frac s2) \sim \frac2s$ và $\Gamma(s) \sim \frac1s$, nên $\Lambda_K(s) \sim 2^{r_1}s^{-r_1-r_2}\zeta_K(s)$. Do đó
$$ \zeta_K(s) \sim -\frac{h_KR_K}{w_K}\,s^{r_1+r_2-1} . $$ {#eq:dzet-at-zero}
Biệt thức và mọi lũy thừa của $\pi$ đã biến mất. Cấp của không điểm là hạng của nhóm các phần tử khả nghịch. Với $K = \mathbb{Q}$ ta được $\zeta(0) = -\frac12$.
:::

## Các giá trị tại các số nguyên khác

::: example ex:dzet-value-two (Giá trị tại $2$ với $\mathbb{Q}(\sqrt5)$)
Ở đây $\zeta_K(2) = \zeta(2)L(2, \chi_5)$ với $\zeta(2) = \pi^2/6$. Ta dùng một chuỗi mà không chứng minh: với $0 \leq x \leq 1$, tổng của $\cos(2\pi mx)/m^2$ theo $m \geq 1$ là $\pi^2(x^2 - x + \frac16)$. Như trong chứng minh của @thm:dzet-finite-formula, tổng Gauss cho
$$ \sqrt5\,L(2, \chi_5) = \sum_{a=1}^{4}\chi_5(a)\,\pi^2\left(\frac{a^2}{25} - \frac a5 + \frac16\right) = \frac{4\pi^2}{25} . $$
Do đó $\zeta_K(2) = \frac{\pi^2}{6} \cdot \frac{4\pi^2}{25\sqrt5} = \frac{2\pi^4}{75\sqrt5} = 1.1616\ldots$. Phương trình hàm biến số này thành một số hữu tỉ, $\zeta_K(-1) = \frac{1}{30}$.
:::

## Các không điểm và độ lớn của $h_KR_K$

Theo tích Euler, $\zeta_K$ không có không điểm nào với $\operatorname{Re} s > 1$. *Giả thuyết Riemann suy rộng* là giả thuyết rằng mọi không điểm $s$ của $\zeta_K$ với $0 < \operatorname{Re} s < 1$ có $\operatorname{Re} s = \frac12$, với mỗi trường số $K$. Tính đến tháng 12 năm 2026, nó chưa có chứng minh nào đã được bình duyệt, ngay cả với $K = \mathbb{Q}$. Một bản thảo của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố giả thuyết này cho mọi trường số [@openai2026da]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Các chương trình tính nhóm lớp dùng giả thuyết này (Chương 6).

Công thức số lớp so sánh $h_KR_K$ với $\sqrt{\lvert d_K\rvert}$. Thặng dư là thương của chúng, sai khác $w_K$ và các lũy thừa của $2$ và $\pi$, và với điều kiện dưới đây, lôgarit của nó nhỏ so với $\log\sqrt{\lvert d_K\rvert}$ [@brauer1947a].

::: theorem thm:dzet-brauer-siegel (Brauer và Siegel) {lean="none: Mathlib không có định lý Brauer và Siegel"}
Cho $K_1, K_2, \dots$ là các mở rộng Galois của $\mathbb{Q}$ có các bậc $n_i$ và các biệt thức $d_i$ sao cho $n_i/\log\lvert d_i\rvert \to 0$. Khi đó
$$ \frac{\log(h_{K_i}R_{K_i})}{\log\sqrt{\lvert d_i\rvert}} \longrightarrow 1 . $$
:::

Định lý này cũng được phát biểu mà không chứng minh. Với các trường bậc hai ảo, $R_K = 1$, và định lý nói rằng $h(d)$ tăng khoảng như $\sqrt{\lvert d\rvert}$. Đó là định lý Siegel từ @sec:qfld-euler. Với các trường bậc hai thực, nó chỉ nói về $h\log\varepsilon$. Nó để ngỏ câu hỏi có vô hạn trường trong số đó có số lớp $1$ hay không.

::: check chk:dzet-functional-equation
1. Với những trường số nào thì $\zeta_K(0) \neq 0$? Tìm giá trị này với $\mathbb{Q}(i)$.
2. Kiểm tra tổng $\frac{4}{25}$ trong @ex:dzet-value-two.
3. Vì sao @thm:dzet-brauer-siegel không nói rằng $h(d) \to \infty$ với các trường bậc hai thực?
:::
