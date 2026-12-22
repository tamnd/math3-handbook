---
title: "Tính hữu hạn của bao đóng nguyên"
source: content/A7-commutative-algebra/05-integral-extensions/07-intx-finite.md
source_hash: "6ded7144"
translator: agent
reviewed_by: ""
---

Bao đóng nguyên của $\mathbb{Z}$ trong $\mathbb{Q}(\sqrt d)$ có một $\mathbb{Z}$-cơ sở gồm hai phần tử, theo @prop:intx-quadratic. Mục này chứng minh rằng một cơ sở hữu hạn như vậy tồn tại cho mọi trường số, và tổng quát hơn, rằng bao đóng nguyên là một môđun hữu hạn (@thm:intx-finite-closure). Công cụ là vết của mở rộng trong A5 (A5, @def:fext-norm-trace), thứ biến một cơ sở của trường thành một cơ sở đối ngẫu chặn bao đóng nguyên. Chứng minh có ba bước, mỗi bước là một bổ đề. Trong suốt mục này, $K$ là một trường các thương, $L/K$ hữu hạn, $n = [L : K]$, và $\operatorname{Tr}$ là vết từ $L$ xuống $K$.

::: lemma lem:intx-denominators (Khử mẫu số)
Cho $A$ là một miền nguyên với trường các thương $K$, và $L/K$ đại số. Với mỗi $y \in L$ có một $a \in A$ khác không sao cho $ay$ nguyên trên $A$. Vậy $L$ có một $K$-cơ sở nằm trong bao đóng nguyên của $A$ trong $L$.
:::

::: proof
Cho $y^m + c_1 y^{m-1} + \dots + c_m = 0$ với $c_i \in K$, và cho $a \ne 0$ là một mẫu số chung, nên mọi $ac_i \in A$. Nhân với $a^m$ ta được
$$ (ay)^m + (ac_1)(ay)^{m-1} + (a^2 c_2)(ay)^{m-2} + \dots + a^m c_m = 0 , $$
một phương trình monic trên $A$. Để có cơ sở, ta nhân mỗi vectơ của một $K$-cơ sở bất kỳ của $L$ với một $a$ như vậy.
:::

::: lean lem:intx-denominators
:::

::: lemma lem:intx-trace-integral (Vết của các phần tử nguyên)
Cho $A$ là một miền đóng nguyên với trường các thương $K$, và $L/K$ hữu hạn. Nếu $y \in L$ nguyên trên $A$, thì $\operatorname{Tr}(y) \in A$.
:::

::: proof
Cho $m_y$ là đa thức tối tiểu của $y$ trên $K$, có bậc $r$, và đặt $s = [L : K(y)]$. Chọn một $K(y)$-cơ sở $e_1, \dots, e_s$ của $L$. Khi đó $L$ là tổng trực tiếp của các không gian con $K(y)e_j$, và phép nhân với $y$ gửi mỗi không gian con vào chính nó. Trên mỗi không gian con, ma trận của nó trong cơ sở $e_j, ye_j, \dots, y^{r-1}e_j$ là ma trận đồng hành của $m_y$, theo A5, @prop:fext-operator-minpoly. Vậy đa thức đặc trưng của $\mu_y$ trên $L$ là $m_y^s$, và $\operatorname{Tr}(y) = -s u_1$, trong đó $u_1$ là hệ số của $x^{r-1}$ trong $m_y$. Theo @lem:intx-minpoly, $m_y \in A[x]$, nên $\operatorname{Tr}(y) \in A$.
:::

::: lean lem:intx-trace-integral
:::

Với $y = \omega$ trong $\mathbb{Q}(\sqrt{-3})$, đa thức $m_\omega = x^2 - x + 1$ cho $\operatorname{Tr}(\omega) = 1$. Với $y = 1/2$, phần tử không nguyên, ta cũng có $\operatorname{Tr}(1/2) = 1 \in \mathbb{Z}$, nên chiều ngược lại của bổ đề không đúng.

## Dạng vết

*Dạng vết* của $L/K$ là dạng $K$-song tuyến tính $(x, y) \mapsto \operatorname{Tr}(xy)$ trên $L$. Với một $K$-cơ sở $w_1, \dots, w_n$ của $L$, ma trận của nó là $G = (\operatorname{Tr}(w_i w_j))$, và *biệt thức* của cơ sở là
$$ \operatorname{disc}(w_1, \dots, w_n) = \det\bigl( \operatorname{Tr}(w_i w_j) \bigr)_{i, j} . $$ {#eq:intx-discriminant}
Nếu $w'_i = \sum_j p_{ij} w_j$ là một cơ sở khác, ma trận của dạng trở thành $PGP^{\mathsf T}$, nên
$$ \operatorname{disc}(w'_1, \dots, w'_n) = \det(P)^2 \operatorname{disc}(w_1, \dots, w_n) . $$ {#eq:intx-disc-change}

::: lemma lem:intx-trace-form (Dạng vết không suy biến)
Cho $L/K$ hữu hạn và tách được. Khi đó biệt thức của mọi $K$-cơ sở của $L$ đều khác không.
:::

::: proof
Theo @eq:intx-disc-change, chỉ cần chứng minh điều này cho một cơ sở. Theo định lý phần tử nguyên thủy (A5, @thm:sepn-primitive-element), $L = K(\alpha)$ với một $\alpha$ nào đó. Lấy cơ sở $1, \alpha, \dots, \alpha^{n-1}$. Cho $\alpha_1, \dots, \alpha_n$ là các nghiệm của $m_\alpha$ trong một trường phân rã $M$. Chúng đôi một khác nhau vì $L/K$ tách được. Theo A5, @prop:fext-operator-minpoly, đa thức đặc trưng của $\mu_\alpha$ là $m_\alpha$. Trên $M$, toán tử $\mu_\alpha$ có $n$ trị riêng phân biệt $\alpha_i$, nên nó chéo hóa được, và $\mu_\alpha^h = \mu_{\alpha^h}$ có các trị riêng $\alpha_i^h$. Do đó
$$ \operatorname{Tr}(\alpha^h) = \alpha_1^h + \dots + \alpha_n^h . $$
Cho $V$ là ma trận Vandermonde với các phần tử $V_{ij} = \alpha_i^{j}$ cho $1 \le i \le n$ và $0 \le j \le n - 1$. Khi đó $\operatorname{Tr}(\alpha^{j}\alpha^{l}) = \sum_i \alpha_i^{j}\alpha_i^{l}$ là phần tử $(j, l)$ của $V^{\mathsf T}V$. Vậy biệt thức là $\det(V)^2 = \prod_{i < j} (\alpha_j - \alpha_i)^2$, và nó khác không.
:::

::: lean lem:intx-trace-form
:::

Tính tách được là cần thiết ở đây. Với $K = \mathbb{F}_p(t)$ và $L = K(t^{1/p})$, mọi phần tử của $L$ đều có vết $0$. Mỗi lũy thừa của $\alpha = t^{1/p}$ hoặc nằm trong $K$, với vết $p\,\alpha^h = 0$, hoặc có đa thức tối tiểu $x^p - t^h$, với vết $0$.

## Định lý

::: theorem thm:intx-finite-closure (Bao đóng nguyên là hữu hạn)
Cho $A$ là một miền Noether đóng nguyên với trường các thương $K$, và cho $L/K$ là một mở rộng hữu hạn tách được. Khi đó bao đóng nguyên $B$ của $A$ trong $L$ là một $A$-môđun hữu hạn. Nói riêng, $B$ là một vành Noether.
:::

::: proof
Theo @lem:intx-denominators, $L$ có một $K$-cơ sở $w_1, \dots, w_n$ nằm trong $B$. Theo @lem:intx-trace-form, ánh xạ $L \to \operatorname{Hom}_K(L, K)$ gửi $y$ tới $x \mapsto \operatorname{Tr}(xy)$ là đơn ánh. Cả hai không gian đều có số chiều $n$, nên nó là song ánh. Vậy có một [[dual-basis|cơ sở đối ngẫu]] $w_1^*, \dots, w_n^*$ của $L$ với $\operatorname{Tr}(w_i w_j^*) = 1$ khi $i = j$ và bằng $0$ trong các trường hợp còn lại.

Cho $b \in B$, và viết $b = \sum_j c_j w_j^*$ với $c_j \in K$. Khi đó $\operatorname{Tr}(b w_i) = c_i$. Vì $b w_i \in B$ nguyên trên $A$, @lem:intx-trace-integral cho $c_i \in A$. Vậy
$$ B \subseteq A w_1^* + \dots + A w_n^* , $$
một $A$-môđun hữu hạn sinh. Vì $A$ là Noether, môđun con $B$ của nó hữu hạn sinh (A4, @prop:noeth-fg-module). Mọi iđêan của $B$ là một $A$-môđun con của $B$, nên nó cũng hữu hạn sinh, và $B$ là một vành Noether.
:::

::: lean thm:intx-finite-closure
:::

Với $A = \mathbb{Z}$ và $L$ là một trường số, $B$ là *vành các số nguyên* $\mathcal{O}_L$. Nó là một môđun con của một $\mathbb{Z}$-môđun tự do hạng $n$, và nó chứa cơ sở $w_i$, nên nó tự do hạng $n$ (A4, @thm:snf-submodule-free). Chương 10 chỉ ra rằng $\mathcal{O}_L$ là một miền Dedekind, và định lý này là bước cho nó một cơ sở hữu hạn.

## Biệt thức của một vành bậc hai

Với một $\mathbb{Z}$-cơ sở của một vành $R \subseteq L$, biệt thức không phụ thuộc vào cơ sở. Hai cơ sở sai khác nhau một ma trận nguyên $P$ có nghịch đảo nguyên, nên $\det P = \pm 1$, và @eq:intx-disc-change cho cùng một giá trị. Ta viết $\operatorname{disc} R$.

::: proposition prop:intx-discriminant (Biệt thức của các vành bậc hai)
Cho $d \ne 0, 1$ là một số nguyên không có nhân tử bình phương.

1. Ta có $\operatorname{disc}\mathbb{Z}[\sqrt d] = 4d$.
2. Với $d \equiv 1 \pmod 4$, ta có $\operatorname{disc}\mathbb{Z}\bigl[\tfrac{1 + \sqrt d}{2}\bigr] = d$.
3. Nếu $R' \subseteq R$ đều có các $\mathbb{Z}$-cơ sở gồm $n$ phần tử và $R'$ có chỉ số $m$ trong $R$, thì $\operatorname{disc} R' = m^2 \operatorname{disc} R$.
:::

::: proof
1. Ta có $\operatorname{Tr}(1) = 2$, $\operatorname{Tr}(\sqrt d) = 0$ và $\operatorname{Tr}(d) = 2d$, nên ma trận là $\begin{pmatrix} 2 & 0 \\ 0 & 2d \end{pmatrix}$ với định thức $4d$.
2. Với $\omega = (1 + \sqrt d)/2$, ta có $\operatorname{Tr}(\omega) = 1$, và $\omega^2 = (1 + d + 2\sqrt d)/4$ có vết $(1 + d)/2$. Định thức của $\begin{pmatrix} 2 & 1 \\ 1 & (1 + d)/2 \end{pmatrix}$ là $1 + d - 1 = d$.
3. Một cơ sở của $R'$ bằng $P$ nhân với một cơ sở của $R$, với một ma trận nguyên $P$ có $|\det P| = m$. Để thấy điều này, ta đưa $P$ về dạng chuẩn Smith của nó (A4, @thm:snf-smith): chỉ số $m$ là tích các phần tử trên đường chéo. Áp dụng @eq:intx-disc-change.
:::

::: lean prop:intx-discriminant
:::

Vậy biệt thức của bao đóng nguyên của $\mathbb{Z}$ trong $\mathbb{Q}(\sqrt d)$ bằng $d$ khi $d \equiv 1 \pmod 4$, và bằng $4d$ trong các trường hợp còn lại. Vành $\mathbb{Z}[\sqrt{-3}]$ có $\operatorname{disc} = -12 = 2^2 \cdot (-3)$, và phần 3 xác nhận rằng nó có chỉ số 2 trong $\mathbb{Z}[\omega]$. Biệt thức cho ta một phép kiểm tra. Nếu $\operatorname{disc} R$ không có nhân tử bình phương, thì $R$ là toàn bộ vành các số nguyên, vì một vành lớn hơn có chỉ số $m > 1$ sẽ cho nhân tử $m^2$. Chiều ngược lại không đúng: $\mathbb{Z}[i]$ đóng nguyên, và $\operatorname{disc}\mathbb{Z}[i] = -4$.

Cơ sở đối ngẫu là một bức tranh về lưới (@fig:intx-trace). Với $\mathbb{Z}[i]$ và $x = a + bi$, $y = c + ei$, dạng vết là $\operatorname{Tr}(xy) = 2(ac - be)$. Cơ sở đối ngẫu của $1, i$ là $1/2, -i/2$, và lưới đối ngẫu $\tfrac12\mathbb{Z}[i]$ chứa $\mathbb{Z}[i]$ với chỉ số $4 = |\operatorname{disc}\mathbb{Z}[i]|$. Điều này đúng trong trường hợp tổng quát: vì $w_i = \sum_j \operatorname{Tr}(w_i w_j) w_j^*$, ma trận chuyển từ cơ sở đối ngẫu sang cơ sở là $G$, và chỉ số là $|\det G|$.

::: figure fig:intx-trace {fig=a7-intx-trace width=0.6}
Dạng vết của $\mathbb{Z}[i]$. Các chấm đặc là $\mathbb{Z}[i]$. Các chấm đặc và chấm rỗng cùng nhau tạo thành lưới đối ngẫu $\tfrac12\mathbb{Z}[i]$ gồm các $y$ với $\operatorname{Tr}(xy) \in \mathbb{Z}$ cho mọi $x \in \mathbb{Z}[i]$. Các mũi tên chỉ cơ sở đối ngẫu $1/2$ và $-i/2$. Hình vuông đơn vị được tô, bỏ đi cạnh trên và cạnh phải, chứa 4 điểm của lưới đối ngẫu, mỗi điểm cho một lớp ghép của $\mathbb{Z}[i]$.
:::

Chương trình dưới đây tính biệt thức của một cơ sở của một vành bậc hai từ dạng vết, bằng số học hữu tỉ chính xác. Các bài kiểm thử kiểm tra giá trị $-4$ cho $\mathbb{Z}[i]$, $-20$ cho $\mathbb{Z}[\sqrt{-5}]$, $-12$ cho $\mathbb{Z}[\sqrt{-3}]$, $-3$ cho $\mathbb{Z}[\omega]$, $8$ cho $\mathbb{Z}[\sqrt 2]$, và $5$ cho $\mathbb{Z}[(1 + \sqrt 5)/2]$.

::: algorithm alg:intx-discriminant (Biệt thức của một vành bậc hai)
Đầu vào: hai số $w_0, w_1$ của $\mathbb{Q}(\sqrt d)$, tạo thành một $\mathbb{Z}$-cơ sở của một vành. Đầu ra: $\det(\operatorname{Tr}(w_i w_j))$.

```go file=examples/A7/integral/integral.go region=discriminant
var m [2][2]*big.Rat
for i := range 2 {
    for j := range 2 {
        m[i][j] = Trace(Mul(w[i], w[j])) // the trace form on the basis
    }
}
det := new(big.Rat).Mul(m[0][0], m[1][1])
return det.Sub(det, new(big.Rat).Mul(m[0][1], m[1][0]))
```
:::

::: check chk:intx-finite
1. Tìm $\operatorname{disc}\mathbb{Z}[2i]$, và so sánh nó với $\operatorname{disc}\mathbb{Z}[i]$.
2. Trong $\mathbb{Q}(\sqrt 2)$, tìm cơ sở đối ngẫu của $1, \sqrt 2$ đối với dạng vết.
3. Vì sao @lem:intx-trace-integral cần $A$ đóng nguyên? Hãy thử $A = \mathbb{Z}[\sqrt{-3}]$, $L = \mathbb{Q}(\sqrt{-3})$ và $y = \omega$.
:::
