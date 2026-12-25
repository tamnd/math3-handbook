---
title: 'Số $\pi$ siêu việt'
source: content/T8-diophantine-approximation/03-liouville-e-pi/06-dliu-pi.md
source_hash: "0bf2de01"
translator: agent
reviewed_by: ""
---

Với $\pi$, ta không có một dãy các lũy thừa. Ta có một phương trình, $e^{i\pi} = -1$. Nếu $\pi$ là số đại số, thì $i\pi$ cũng vậy. Lindemann đã thấy cách dùng điều này. Ta nhân các thừa số $1 + e^{\alpha}$ trên mọi liên hợp $\alpha$ của $i\pi$. Thừa số ứng với $i\pi$ bằng $0$, nên tích bằng $0$. Sau đó ta khai triển tích. Khi đó tích phân Hermite dùng được cho các số mũ mới. Chúng là các số đại số thay cho các số nguyên.

::: theorem thm:dliu-pi (Định lý Lindemann về $\pi$) {lean="none: not in the pinned Mathlib, which has irrational_pi; later versions have Real.transcendental_pi"}
Số $\pi$ siêu việt.
:::

Định lý nói rằng $\pi$ siêu việt là **định lý Lindemann** về $\pi$. Kế hoạch của chứng minh:

1. Nếu $i\pi$ là số đại số, thì ta có một hệ thức $A + e^{\beta_1} + \dots + e^{\beta_n} = 0$ với một số nguyên $A \geq 1$ và các $\beta_j$ khác không. Hàm phụ trợ có không điểm cấp $p$ tại mọi $\beta_j$ và cấp $p - 1$ tại $0$.
2. Tổng của các tích phân $I(\beta_j)$, chia cho $(p-1)!$, là nhỏ.
3. Cũng số đó là một số nguyên, vì tổng chạy qua mọi $\beta_j$. Nó không chia hết cho số nguyên tố $p$.
4. Một số nguyên khác không có giá trị tuyệt đối ít nhất là $1$.

::: proof
Giả sử $\pi$ là số đại số. Các số đại số tạo thành một trường chứa $i$, nên $i\pi$ là số đại số. Gọi $\alpha_1 = i\pi, \alpha_2, \dots, \alpha_d$ là các nghiệm của đa thức tối tiểu của nó trên $\mathbb{Q}$.

*Hệ thức.* Một thừa số của $\prod_k(1 + e^{\alpha_k})$ là $1 + e^{i\pi} = 0$. Khai triển tích này. Với mỗi tập con $S$ của $\{1, \dots, d\}$, ta được một số hạng $e^{\sigma_S}$ với $\sigma_S = \sum_{k \in S}\alpha_k$, và do đó
$$ \sum_Se^{\sigma_S} = 0 \qquad (2^d \text{ số hạng}) . $$
Một số tổng $\sigma_S$ bằng $0$. Gọi $A$ là số các tổng như vậy. Tập rỗng cho $\sigma_{\varnothing} = 0$, nên $A \geq 1$. Gọi $\beta_1, \dots, \beta_n$ là các tổng còn lại, mỗi tổng được lặp lại đúng số lần nó xuất hiện, với $n = 2^d - A$. Khi đó
$$ A + e^{\beta_1} + \dots + e^{\beta_n} = 0 . $$ {#eq:dliu-pi-relation}
Nói riêng, $n \geq 1$, vì $A \neq 0$.

*Một đa thức có hệ số nguyên.* Các hệ số của $\prod_S(x - \sigma_S)$ là các đa thức theo $\alpha_1, \dots, \alpha_d$ với hệ số nguyên. Một hoán vị của các $\alpha_k$ hoán vị các tập con, nên các đa thức này đối xứng. Theo @cor:splf-symmetric-roots, các hệ số là số hữu tỉ. Tích này là $x^A\prod_j(x - \beta_j)$, nên $g(x) = \prod_j(x - \beta_j)$ cũng có hệ số hữu tỉ. Chọn một số nguyên $l \geq 1$ sao cho $h = lg$ có hệ số nguyên. Hệ số cao nhất của $h$ là $l$, và $h(0) = l(-1)^n\beta_1 \cdots \beta_n \neq 0$.

Các số $\beta_j$ không nhất thiết là số nguyên đại số, nhưng các $l\beta_j$ thì là số nguyên đại số. Chúng là các nghiệm của
$$ \prod_{j=1}^{n}(x - l\beta_j) = l^{n-1}h(x/l) , $$
một đa thức monic có hệ số nguyên. Vậy theo @thm:splf-symmetric-fundamental, với mỗi $i \geq 0$, tổng $\sum_j(l\beta_j)^i$ là một số nguyên.

*Hàm phụ trợ.* Với một số nguyên tố $p$, đặt
$$ f(x) = l^{np-1}x^{p-1}h(x)^p . $$ {#eq:dliu-pi-function}
Bậc của nó là $np + p - 1$. Lấy $F$ và $I$ như trong @lem:dliu-hermite-identity. Theo @eq:dliu-pi-relation,
$$ J = \sum_{j=1}^{n}I(\beta_j) = F(0)\sum_{j=1}^{n}e^{\beta_j} - \sum_{j=1}^{n}F(\beta_j) = -AF(0) - \sum_{j=1}^{n}F(\beta_j) . $$ {#eq:dliu-pi-sum}

*Tổng trên các $\beta_j$ chia hết cho $p!$.* Vì $f$ có không điểm cấp ít nhất $p$ tại $\beta_j$, chỉ các đạo hàm $f^{(i)}$ với $i \geq p$ đóng góp vào $F(\beta_j)$. Một đạo hàm như vậy có dạng $i!\,l^{np-1}g_i(x)$ với $g_i \in \mathbb{Z}[x]$, vì các hệ số của $f^{(i)}/i!$ là các số nguyên nhân với các hệ số nhị thức. Bậc của $g_i$ không quá $np + p - 1 - i \leq np - 1$. Vậy $l^{np-1}g_i(\beta_j)$ là một tổ hợp của các số $l^{np-1-r}(l\beta_j)^r$ với $r \leq np - 1$, với các hệ số nguyên không phụ thuộc vào $j$. Tổng theo $j$ là một số nguyên. Do đó $\sum_jF(\beta_j)$ là một bội nguyên của $p!$.

*Giá trị tại $0$ thì không.* Lũy thừa nhỏ nhất của $x$ trong $f$ là $x^{p-1}$, với hệ số $l^{np-1}h(0)^p$. Vậy $F(0)$ là một số nguyên, và
$$ \frac{F(0)}{(p-1)!} \equiv l^{np-1}h(0)^p \pmod p . $$
Chọn $p$ lớn hơn $A$, $l$ và $\lvert h(0)\rvert$. Khi đó $J/(p-1)!$ là một số nguyên với
$$ \frac{J}{(p-1)!} \equiv -A\,l^{np-1}h(0)^p \not\equiv 0 \pmod p . $$
Vậy $\lvert J\rvert \geq (p-1)!$.

*Số $J$ nhỏ.* Gọi $B$ là $\lvert\beta_j\rvert$ lớn nhất, và gọi $M$ là giá trị lớn nhất của $\lvert h\rvert$ trên đĩa $\lvert x\rvert \leq B$. Đĩa này chứa các đoạn thẳng từ $0$ đến $\beta_j$. Cận trong @lem:dliu-hermite-identity cho
$$ \lvert J\rvert \leq nBe^B \cdot l^{np-1}B^{p-1}M^p \leq C^p $$
với một hằng số $C$ phụ thuộc vào $n$, $l$, $B$ và $M$, nhưng không phụ thuộc vào $p$. Với một số nguyên tố $p$ lớn, ta có $C^p < (p-1)!$, và đây là một mâu thuẫn.
:::

Điểm mới là một $F(\beta_j)$ riêng lẻ không nhất thiết là số nguyên. Nhưng tổng trên tất cả chúng là số nguyên, vì tổng này đối xứng.

::: example ex:dliu-root-ten (Số $\pi$ có bằng căn bậc hai của mười không?)
Số $\sqrt{10} = 3.162\ldots$ gần $\pi$. Ta hãy theo chứng minh với giả thiết $\pi = \sqrt{10}$. Các liên hợp của $i\sqrt{10}$ là $\pm i\sqrt{10}$, nên $d = 2$. Bốn tổng là $0$, $i\sqrt{10}$, $-i\sqrt{10}$ và $0$. Hai trong số đó bằng $0$, nên $A = 2$ và $n = 2$, và
$$ h(x) = g(x) = x^2 + 10, \qquad l = 1, \qquad f(x) = x^{p-1}(x^2+10)^p . $$
Giả thiết này sẽ cho $2 + 2\cos\sqrt{10} = 0$. Với $p = 3$, số nguyên $-\bigl(2F(0) + F(i\sqrt{10}) + F(-i\sqrt{10})\bigr)/2!$ là $1360$. Nó đồng dư với $1$ theo môđun $3$, đúng như đồng dư thức với $-2 \cdot 10^3$ nói. Chứng minh lấy $p > 10$, và sau đó lấy $p$ lớn. Giá trị thật của $2 + 2\cos\sqrt{10}$ là $0.00042\ldots$.
:::

## Hình tròn và hình vuông

::: corollary cor:dliu-circle (Không thể cầu phương hình tròn) {lean="none: rests on Lindemann's theorem"}
Cho trước một đường tròn bán kính $1$. Không có phép dựng nào bằng thước và compa cho một hình vuông có cùng diện tích.
:::

::: proof
Diện tích của hình tròn là $\pi$, nên cạnh của hình vuông là $\sqrt\pi$, như trong @fig:dliu-circle. Giả sử ta dựng được độ dài này. Khi đó $\sqrt\pi$ là một [[constructible-number]] (@def:rcc-constructible-number), và $\pi = \sqrt\pi \cdot \sqrt\pi$ cũng vậy (@prop:rcc-field). Một số dựng được là số đại số theo @thm:rcc-wantzel. Nhưng $\pi$ siêu việt.
:::

::: figure fig:dliu-circle {fig=t8-dliu-circle width=0.55}
Một đường tròn bán kính $1$ và một hình vuông có cùng diện tích. Cạnh của hình vuông là $\sqrt\pi = 1.772\ldots$, và không phép dựng nào bằng thước và compa cho cạnh này.
:::

A5 đã chứng minh các phép dựng không thể khác bằng bậc của các trường. Với hình tròn, tập đó phải phát biểu định lý về $\pi$ mà không chứng minh, và chỗ trống này giờ đã được lấp.

Hai chứng minh có cùng một bộ khung. Chương 4 dùng nó cho một hệ thức $\sum\gamma_je^{\alpha_j} = 0$ với các số đại số $\gamma_j$ và $\alpha_j$ tùy ý. Định lý Lindemann-Weierstrass ở đó chứa cả hai định lý của chương này (@prop:aclo-hermite-lindemann phát biểu một phần của nó).

::: check chk:dliu-pi
1. Vì sao $A \geq 1$, và vì sao chứng minh cần $A \neq 0$?
2. Bước nào hỏng nếu ta chỉ dùng $\beta_1 = i\pi$ thay cho mọi $\beta_j$?
3. Số $\sqrt\pi$ có siêu việt không? Số $\pi^2 + \pi$ thì sao?
:::
