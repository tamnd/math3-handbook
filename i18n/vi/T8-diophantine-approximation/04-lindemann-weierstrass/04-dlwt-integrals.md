---
title: "Các tích phân"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/04-dlwt-integrals.md
source_hash: "91ebdb25"
translator: agent
reviewed_by: ""
---

Trong Chương 3, các số mũ là $0, 1, \dots, m$. Một đa thức $f$ là đủ, và không điểm của nó tại $0$ có cấp nhỏ hơn các không điểm khác. Bây giờ các số mũ là các số đại số. Nếu ta ưu tiên một số mũ trong một tập liên hợp, ta sẽ mất tính đối xứng. Vì vậy, ta lấy một đa thức cho mỗi số mũ, rồi nhân các kết quả với nhau.

Trong mục này và mục tiếp theo, ta cố định các dữ kiện sau. Cho
$$ C = \beta_1[\alpha_1] + \dots + \beta_n[\alpha_n] $$ {#eq:dlwt-complete-sum}
là một tổng hình thức đầy đủ với $n \geq 2$ số mũ phân biệt và các số nguyên khác không $\beta_i$. Gọi $K \subset \mathbb{C}$ là một trường số là Galois trên $\mathbb{Q}$ và chứa các $\alpha_i$. Theo @prop:nfld-fractions, tồn tại một số nguyên $l \geq 1$ sao cho mọi $l\alpha_i$ là số nguyên đại số. Ta cố định một số như vậy, chẳng hạn tích của các mẫu số, mỗi mẫu số ứng với một $\alpha_i$.

::: definition def:dlwt-integrals (Các số $J_i$)
Cho $p$ là một số nguyên tố. Với $1 \leq i \leq n$, đặt
$$ f_i(x) = l^{np}\,\frac{\bigl((x-\alpha_1) \cdots (x-\alpha_n)\bigr)^p}{x - \alpha_i} . $$ {#eq:dlwt-auxiliary}
Đặt $F_i = f_i + f_i' + f_i'' + \dots$, và đặt
$$ I_i(t) = \int_0^te^{t-u}f_i(u)\,du, \qquad J_i = \beta_1I_i(\alpha_1) + \dots + \beta_nI_i(\alpha_n) , $$
với tích phân dọc theo đoạn thẳng từ $0$ đến $t$.
:::

Đa thức $f_i$ có bậc $np - 1$. Nó có một không điểm cấp $p - 1$ tại $\alpha_i$ và các không điểm cấp $p$ tại mọi $\alpha_k$ khác, như trong @fig:dlwt-polynomials. Tất cả các đối tượng này phụ thuộc vào $p$. Ở cuối chứng minh, ta chọn một $p$ lớn.

::: figure fig:dlwt-polynomials {fig=t8-dlwt-polynomials width=0.95}
Các đa thức $f_1$ và $f_2$ với các số mũ $\alpha_1 = 0$, $\alpha_2 = \sqrt2$, $\alpha_3 = -\sqrt2$, với $p = 3$ và $l = 1$. Các số ghi tại các không điểm là cấp của chúng. Một không điểm cấp $2$ đánh dấu số mũ tương ứng với đa thức.
:::

## Một hệ thức làm mất các hàm mũ

::: lemma lem:dlwt-values (Các số $J_i$ dưới dạng tổng các giá trị) {lean="none: Mathlib has a related statement in LindemannWeierstrass.exp_polynomial_approx"}
Với mỗi $i$, ta có
$$ J_i = \operatorname{ev}(C)F_i(0) - \sum_{k=1}^n\beta_kF_i(\alpha_k) . $$ {#eq:dlwt-values}
Vậy nếu $\operatorname{ev}(C) = 0$, thì $J_i = -\sum_k\beta_kF_i(\alpha_k)$.
:::

::: proof
Đồng nhất thức Hermite (@lem:dliu-hermite-identity) đúng với các đa thức phức và $t$ phức. Nó cho $I_i(\alpha_k) = e^{\alpha_k}F_i(0) - F_i(\alpha_k)$. Nhân với $\beta_k$ rồi cộng lại.
:::

Số $F_i(0)$ có thể lớn, và ta không biết gì về nó. Nó được nhân với không. Phần còn lại là một số đại số, và số này có một thừa số chung lớn.

::: lemma lem:dlwt-divisible (Các giai thừa trong các giá trị) {lean="none: a step of the proof on paper"}
Đặt $D_i = \prod_{k \neq i}(l\alpha_i - l\alpha_k)$. Đây là một số nguyên đại số của $K$, và nó khác không.

1. Với $k \neq i$, số $F_i(\alpha_k)$ bằng $p!$ nhân với một số nguyên đại số của $K$.
2. Ta có $F_i(\alpha_i) = (p-1)!\,l^pD_i^p + p!\,\theta$ với một số nguyên đại số $\theta$ của $K$.
:::

::: proof
Khai triển $f_i$ tại $\alpha_k$ và viết $f_i(\alpha_k + y) = \sum_jc_jy^j$. Theo @eq:dlwt-auxiliary, đa thức này theo $y$ bằng $l$ nhân với một tích của $np - 1$ thừa số
$$ l(\alpha_k - \alpha_m + y) = (l\alpha_k - l\alpha_m) + ly . $$
Mỗi thừa số bậc nhất nhận một thừa số $l$, và còn dư một $l$. Các hệ số của mọi thừa số là số nguyên đại số, nên mọi $c_j$ cũng vậy. Như trong @lem:dliu-factorials, công thức Taylor cho $f_i^{(j)}(\alpha_k) = j!\,c_j$ và $F_i(\alpha_k) = \sum_jj!\,c_j$.

(1) Với $k \neq i$, không điểm của $f_i$ tại $\alpha_k$ có cấp $p$. Vậy $c_j = 0$ với $j < p$, và $p!$ là ước của $j!$ với $j \geq p$.

(2) Tại $\alpha_i$, không điểm có cấp $p - 1$. Vậy $c_j = 0$ với $j < p - 1$. Các số hạng với $j \geq p$ cho $p!\,\theta$. Hệ số của $y^{p-1}$ là
$$ c_{p-1} = l^{np}\prod_{k \neq i}(\alpha_i - \alpha_k)^p = l^p\prod_{k \neq i}(l\alpha_i - l\alpha_k)^p = l^pD_i^p . $$
Các số mũ phân biệt, nên $D_i \neq 0$.
:::

## Các tích phân nhỏ

Các đường lấy tích phân là các đoạn thẳng từ $0$ đến các số mũ, như trong @fig:dlwt-paths. Đặt $R = \max_k\lvert\alpha_k\rvert$. Mọi đoạn thẳng đều nằm trong đĩa $\lvert z\rvert \leq R$. Ta có $R > 0$, vì có ít nhất hai số mũ.

::: figure fig:dlwt-paths {fig=t8-dlwt-paths width=0.6}
Các đường lấy tích phân với các số mũ $\pm1 \pm i$, $\sqrt[3]{2}$ và các liên hợp của $\sqrt[3]{2}$. Đĩa bán kính $R = \sqrt2$ chứa tất cả chúng, và hai điểm bất kỳ của đĩa cách nhau không quá $2R$.
:::

::: lemma lem:dlwt-small (Cận trên) {lean="none: an estimate on paper"}
Tồn tại một hằng số $c \geq 1$ phụ thuộc vào $n$, $l$, các $\alpha_i$ và các $\beta_i$, nhưng không phụ thuộc vào $p$ và $i$, sao cho $\lvert J_i\rvert \leq c^p$ với mỗi $i$ và mỗi số nguyên tố $p$.
:::

::: proof
Với $\lvert u\rvert \leq R$, mỗi thừa số $u - \alpha_m$ có giá trị tuyệt đối không quá $2R$. Vậy $\lvert f_i(u)\rvert \leq l^{np}(2R)^{np-1}$ trên các đoạn thẳng. Với $S = \sum_k\lvert\beta_k\rvert$, cận trong @lem:dliu-hermite-identity cho $\lvert J_i\rvert \leq S\,Re^R\,l^{np}(2R)^{np-1}$. Cả $l$ và $1 + 2R$ đều lớn hơn hoặc bằng $1$. Vậy vế phải không quá $c^p$ với $c = (1 + S\,Re^R)\bigl(l(1 + 2R)\bigr)^n$.
:::

Cận này đúng với mọi tổng đầy đủ, dù giá trị của nó bằng không hay không. Một cận dưới của $J_i$ sẽ đến từ đại số, và chỉ khi giá trị bằng không.

::: example ex:dlwt-pair (Các số với một cặp)
Lấy $C = [\sqrt2] + [-\sqrt2]$ với $\alpha_1 = \sqrt2$, $\alpha_2 = -\sqrt2$, $l = 1$ và $p = 2$. Khi đó $f_1(x) = (x - \sqrt2)(x + \sqrt2)^2 = x^3 + \sqrt2\,x^2 - 2x - 2\sqrt2$. Tại $\alpha_1$, ta có $f_1 = 0$, $f_1' = 8$, $f_1'' = 8\sqrt2$, $f_1''' = 6$. Tại $\alpha_2$, ta có $f_1 = f_1' = 0$, $f_1'' = -4\sqrt2$, $f_1''' = 6$. Vậy $F_1(\sqrt2) = 14 + 8\sqrt2$ và $F_1(-\sqrt2) = 6 - 4\sqrt2$. Cả hai số hạng của số thứ hai đều chia hết cho $2! = 2$. Số thứ nhất là $1!\,D_1^2 + 2\theta$ với $D_1 = 2\sqrt2$, tức là $8 + 2(3 + 4\sqrt2)$. Nếu $e^{\sqrt2} + e^{-\sqrt2}$ bằng $0$, thì $J_1$ sẽ bằng $-(20 + 4\sqrt2)$.
:::

Số $20 + 4\sqrt2$ không phải là số hữu tỉ, nên “một số nguyên khác không có giá trị tuyệt đối ít nhất là $1$” không áp dụng được cho nó. Số liên hợp thuộc về $J_2$. Tích của hai số là $400 - 32 = 368$, một số nguyên.

::: check chk:dlwt-integrals
1. Cho biết bậc của $f_i$ và cấp các không điểm của nó với $n = 3$, $p = 5$.
2. Chứng minh của @lem:dlwt-divisible dùng thừa số $l^{np}$ ở chỗ nào?
3. Với @ex:dlwt-pair, tính giá trị thật của $J_1$ từ @eq:dlwt-values, với $F_1(0) = 4$.
:::
