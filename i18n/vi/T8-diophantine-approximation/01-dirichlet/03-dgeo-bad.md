---
title: "Các hệ xấp xỉ kém"
source: content/T8-diophantine-approximation/01-dirichlet/03-dgeo-bad.md
source_hash: "7f29ab47"
translator: agent
reviewed_by: ""
---

Có ma trận nào mà với nó sai số $|q|_\infty^{-m/n}$ của Dirichlet là tốt nhất có thể không? Mục này tìm những ma trận như vậy có một hàng. Lý do là công cụ đầu tiên của quyển này: một số nguyên khác $0$ có giá trị tuyệt đối ít nhất là $1$.

::: definition def:dgeo-bad (Hệ xấp xỉ kém) {lean="none: Mathlib has no badly approximable matrices"}
Một ma trận thực $A$ cỡ $n \times m$ là *xấp xỉ kém* nếu có một số $c > 0$ sao cho
$$ |Aq - p|_\infty \geq c\,|q|_\infty^{-m/n} \quad \text{với mọi } q \in \mathbb{Z}^m, \ q \neq 0, \text{ và mọi } p \in \mathbb{Z}^n . $$ {#eq:dgeo-bad}
Một điểm $\alpha \in \mathbb{R}^n$ là một **vectơ xấp xỉ kém** nếu cột $\alpha$ là xấp xỉ kém. Điều này có nghĩa là $\max_i\lVert q\alpha_i \rVert \geq cq^{-1/n}$ với mọi số nguyên $q \geq 1$.
:::

Nếu cột $\alpha$ là xấp xỉ kém, thì $\lambda(\alpha) = \frac1n$. Nếu hàng $\alpha$ là xấp xỉ kém, thì $\omega(\alpha) = n$. Với $m = n = 1$, điều kiện là $q\lVert q\alpha \rVert \geq c$. Một số vô tỉ thỏa mãn điều này khi và chỉ khi các thương riêng của nó bị chặn (T1, @thm:cfr-error). Với nhiều số hơn, ta lấy các ví dụ từ các trường số.

::: theorem thm:dgeo-perron (Cơ sở của một trường số thực) {lean="none: Mathlib has no such lower bound for a linear form"}
Cho $F \subset \mathbb{R}$ là một trường số có bậc $n + 1 \geq 2$, và cho $1, \alpha_1, \dots, \alpha_n$ là một cơ sở của $F$ trên $\mathbb{Q}$. Có một số $c > 0$ sao cho
$$ |q_1\alpha_1 + \dots + q_n\alpha_n - p| \geq \frac{c}{|q|_\infty^n} $$ {#eq:dgeo-perron}
với mọi $q \in \mathbb{Z}^n$ có $q \neq 0$ và mọi $p \in \mathbb{Z}$. Vậy hàng $(\alpha_1, \dots, \alpha_n)$ là xấp xỉ kém.
:::

Ý tưởng như sau. Chuẩn của $\beta = q \cdot \alpha - p$ là một số hữu tỉ khác không có mẫu số bị chặn. Nó là tích của $\beta$ và $n$ liên hợp khác của nó, mà độ lớn của các liên hợp này không quá cỡ $|q|_\infty$. Vậy $\beta$ không thể nhỏ hơn khoảng $|q|_\infty^{-n}$.

::: proof
Cho $\sigma_0, \sigma_1, \dots, \sigma_n$ là các phép nhúng của $F$ vào $\mathbb{C}$, trong đó $\sigma_0$ là phép bao hàm $F \subset \mathbb{R}$. Chọn một số nguyên $d \geq 1$ sao cho mọi $d\alpha_i$ là số nguyên đại số (T2, @prop:nfld-fractions). Đặt
$$ C = 1 + \sum_{i=1}^{n} \max_j|\sigma_j(\alpha_i) - \alpha_i| , \qquad c = d^{-(n+1)}C^{-n} . $$ {#eq:dgeo-perron-constant}
Khi đó $C \geq 1$ và $0 < c \leq 1$. Cho $\beta = q \cdot \alpha - p$ với $q \neq 0$. Vì $1, \alpha_1, \dots, \alpha_n$ là một cơ sở, ta có $\beta \neq 0$. Nếu $|\beta| \geq 1$, thì @eq:dgeo-perron đúng. Giả sử $|\beta| < 1$. Vì $\sigma_j(\beta) - \beta$ là tổng của các $q_i(\sigma_j(\alpha_i) - \alpha_i)$, ta được $|\sigma_j(\beta)| \leq C\,|q|_\infty$ với mọi $j$. Số $d\beta$ là một số nguyên đại số của $F$ và khác $0$. Chuẩn của nó là một số nguyên khác $0$, và là tích của các $\sigma_j(d\beta)$ (T2, @prop:nfld-embeddings). Vậy $1 \leq \prod_j|\sigma_j(d\beta)| \leq d^{n+1}\,|\beta|\,(C\,|q|_\infty)^n$, và đây là @eq:dgeo-perron.
:::

Hằng số $c$ chỉ phụ thuộc vào cơ sở, và có thể tính nó từ các liên hợp. Với mỗi $n$ đều có một trường như vậy: đa thức $x^{n+1} - 2$ là bất khả quy (A4, @cor:irrt-x-n-minus-p), nên $\mathbb{Q}(\sqrt[n+1]{2})$ có bậc $n + 1$. Perron đã dùng các lũy thừa của số này vào năm 1921 [@perron1921]. Vậy số mũ $n$ trong định lý Dirichlet cho một dạng tuyến tính là tốt nhất có thể với mỗi $n$.

::: example ex:dgeo-cubic (Các số $\sqrt[3]2$ và $\sqrt[3]4$)
Cho $\alpha = (\sqrt[3]2, \sqrt[3]4)$, nên $n = 2$. Các số này là số nguyên đại số, nên $d = 1$. Một phép liên hợp nhân $\sqrt[3]2$ với một căn bậc ba $\zeta \neq 1$ của đơn vị và nhân $\sqrt[3]4$ với $\zeta^2$. Vì $|\zeta - 1| = |\zeta^2 - 1| = \sqrt3$, ta được $C = 1 + \sqrt3(\sqrt[3]2 + \sqrt[3]4) = 5.93\ldots$. Vậy $|q|_\infty^2 \, \lVert q \cdot \alpha \rVert \geq C^{-2} = 0.0284\ldots$ với mọi $q \neq 0$. Phép tìm trong phạm vi $|q|_\infty \leq 300$ cho giá trị nhỏ nhất $0.0759\ldots$ tại $q = (5, 8)$.
:::

::: pitfall pit:dgeo-degree (Các số phải là một cơ sở của trường)
Các số $1, \sqrt2, \sqrt3$ không là cơ sở của một trường nào. Chúng nằm trong $\mathbb{Q}(\sqrt2, \sqrt3)$, trường có cơ sở $1, \sqrt2, \sqrt3, \sqrt6$. Định lý với $q_3 = 0$ cho $\lVert q_1\sqrt2 + q_2\sqrt3 \rVert \geq c\,|q|_\infty^{-3}$, với số mũ $3$ chứ không phải $2$. Chương 9 hạ số mũ xuống $2 + \varepsilon$, nhưng không cho giá trị của hằng số.
:::

@sec:dgeo-transference chuyển tính chất này từ một ma trận sang ma trận chuyển vị của nó, nên @thm:dgeo-perron cũng cho một cột. Bước đó dùng định nghĩa dưới dạng sau.

::: lemma lem:dgeo-bad-box (Tính xấp xỉ kém qua các hộp) {lean="none: Mathlib has no badly approximable matrices"}
Cho $A$ là một ma trận thực cỡ $n \times m$. Khi đó $A$ là xấp xỉ kém khi và chỉ khi có một số $\delta > 0$ sao cho với mọi số thực $T \geq 1$ và mọi $(q, p) \in \mathbb{Z}^m \times \mathbb{Z}^n$ có $(q, p) \neq (0, 0)$, ta có
$$ \max\bigl(T^{-n}|q|_\infty, \ T^m|Aq - p|_\infty\bigr) \geq \delta . $$ {#eq:dgeo-bad-box}
:::

::: proof
Giả sử $A$ thỏa mãn @eq:dgeo-bad với một hằng số $c \leq 1$, và cho $X$ và $Y$ là hai số trong dấu max. Nếu $q = 0$, thì $p \neq 0$ và $Y \geq T^m \geq 1$. Nếu $q \neq 0$, thì $\max(X, Y)^{m+n} \geq X^mY^n = |q|_\infty^m \, |Aq - p|_\infty^n \geq c^n$. Vậy $\delta = c^{n/(m+n)}$ dùng được trong cả hai trường hợp.

Ngược lại, cho trước $\delta$. Ta có thể giả sử $\delta \leq 1$. Cho trước $q \neq 0$ và $p$. Chọn $T$ với $T^n = 2|q|_\infty/\delta$, nên $T \geq 1$. Số thứ nhất trong @eq:dgeo-bad-box là $\frac\delta2 < \delta$, nên số thứ hai ít nhất là $\delta$. Do đó $|Aq - p|_\infty \geq \delta T^{-m} = \delta\,(\delta/2)^{m/n}\,|q|_\infty^{-m/n}$. Đây là @eq:dgeo-bad với một hằng số chỉ phụ thuộc vào $\delta$, $m$ và $n$.
:::

::: check chk:dgeo-bad
1. Chứng tỏ rằng một điểm xấp xỉ kém $\alpha \in \mathbb{R}^n$ có ít nhất một tọa độ vô tỉ.
2. Tìm một hằng số $c$ cho hàng $(\sqrt2)$ từ @eq:dgeo-perron-constant.
3. Hàng $(\sqrt2, 1 - \sqrt2)$ có xấp xỉ kém không?
:::
