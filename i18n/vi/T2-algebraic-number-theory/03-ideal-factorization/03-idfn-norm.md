---
title: "Chuẩn của một iđêan"
source: content/T2-algebraic-number-theory/03-ideal-factorization/03-idfn-norm.md
source_hash: "341a5dd5"
translator: agent
reviewed_by: ""
---

Chuẩn $\operatorname{N}(\alpha)$ đo độ lớn của một số và có tính nhân. Trong Chương 1, nó đã chứng minh rằng các nhân tử là bất khả quy. Trong mục này ta cho mỗi iđêan một độ lớn có cùng tính chất đó.

## Số các lớp thặng dư

::: definition def:idfn-norm (Chuẩn của iđêan)
Ta gọi **chuẩn của iđêan** $\mathfrak{a} \neq 0$ của $\mathcal{O}_K$ là số $\operatorname{N}\mathfrak{a}$ các phần tử của $\mathcal{O}_K/\mathfrak{a}$.
:::

::: lean def:idfn-norm
:::

Nó hữu hạn theo @cor:nfld-ideal-rank. Chẳng hạn $\operatorname{N}\mathfrak{p} = p^f$ trong @prop:idfn-primes, và $\operatorname{N}\mathfrak{a} = 1$ chỉ khi $\mathfrak{a} = \mathcal{O}_K$. @fig:idfn-norm vẽ một iđêan có chuẩn $6$.

::: figure fig:idfn-norm {fig=t2-idfn-norm width=0.75}
Iđêan $\mathfrak{a} = (1 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$ và sáu lớp kề của nó. Điểm $a + b\sqrt{-5}$ mang số dư của $a - b$ modulo $6$. Các chữ số bằng nhau là một lớp kề, và chữ số $0$ đánh dấu $\mathfrak{a}$. Một ô của $\mathfrak{a}$ có diện tích gấp sáu lần một ô của vành.
:::

Một cơ sở của iđêan cho chuẩn dưới dạng một định thức.

::: proposition prop:idfn-norm-determinant (Chuẩn từ một cơ sở)
Cho $\omega_1, \dots, \omega_n$ là một cơ sở nguyên của $K$, cho $\alpha_1, \dots, \alpha_n$ là một cơ sở của iđêan $\mathfrak{a} \neq 0$ như một nhóm abel, và cho $\alpha_i = \sum_j a_{ij}\omega_j$. Khi đó $\operatorname{N}\mathfrak{a} = \lvert \det(a_{ij}) \rvert$.

Hơn nữa có một cơ sở nguyên $\eta_1, \dots, \eta_n$ và các số nguyên dương $d_1 \mid d_2 \mid \dots \mid d_n$ sao cho $d_1\eta_1, \dots, d_n\eta_n$ là một cơ sở của $\mathfrak{a}$. Khi đó $\mathcal{O}_K/\mathfrak{a} \cong \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_n$ như các nhóm, và $\operatorname{N}\mathfrak{a} = d_1 \cdots d_n$.
:::

::: proof
Trong các tọa độ của cơ sở $\omega_j$, iđêan $\mathfrak{a}$ là nhóm con của $\mathbb{Z}^n$ mà các hàng của ma trận sinh ra. Nó có chỉ số hữu hạn, nên định thức khác $0$. Theo A3, @prop:fab-index-det, chỉ số là giá trị tuyệt đối của định thức. Phần thứ hai là A4, @prop:snf-stacked và @cor:snf-quotient-of-stacked, với $r = n$, vì $\mathfrak{a}$ có hạng $n$ (@cor:nfld-ideal-rank).
:::

::: lean prop:idfn-norm-determinant
:::

::: proposition prop:idfn-norm-principal (Chuẩn của một iđêan chính)
Với mọi phần tử khác không $\alpha \in \mathcal{O}_K$, $\operatorname{N}(\alpha\mathcal{O}_K) = \lvert \operatorname{N}(\alpha) \rvert$.
:::

::: proof
Các số $\alpha\omega_1, \dots, \alpha\omega_n$ là một cơ sở của $\alpha\mathcal{O}_K$. Các tọa độ của chúng tạo thành ma trận của ánh xạ $x \mapsto \alpha x$ trong cơ sở $\omega_1, \dots, \omega_n$, hoặc chuyển vị của nó. Định thức của ma trận này là $\operatorname{N}(\alpha)$ theo A5, @def:fext-norm-trace. Bây giờ dùng @prop:idfn-norm-determinant.
:::

::: lean prop:idfn-norm-principal
:::

Vậy chuẩn của các iđêan mở rộng giá trị tuyệt đối của chuẩn của các số, như A5 đã báo trước. Nói riêng $\operatorname{N}(m\mathcal{O}_K) = m^n$ với một số nguyên dương $m$. Một phần tử sinh của $\mathfrak{a}$ là một phần tử của $\mathfrak{a}$ có chuẩn $\pm\operatorname{N}\mathfrak{a}$, và điều ngược lại cũng đúng. Nếu $\alpha \in \mathfrak{a}$ có chuẩn như vậy, thì $\alpha\mathcal{O}_K \subseteq \mathfrak{a}$ có cùng chỉ số trong $\mathcal{O}_K$, nên chúng bằng nhau. Ta dùng phép thử này nhiều lần. Trong $\mathbb{Z}[\sqrt{-26}]$ iđêan $\mathfrak{q}$ có chuẩn $3$ theo A7, @prop:dede-quadratic-primes. Và $a^2 + 26b^2 = 3$ không có nghiệm, nên $\mathfrak{q}$ không phải là iđêan chính.

## Chuẩn có tính nhân

::: theorem thm:idfn-norm-multiplicative (Chuẩn có tính nhân)
Với mọi iđêan khác không $\mathfrak{a}$ và $\mathfrak{b}$ của $\mathcal{O}_K$, $\operatorname{N}(\mathfrak{a}\mathfrak{b}) = \operatorname{N}\mathfrak{a} \cdot \operatorname{N}\mathfrak{b}$.
:::

::: lean thm:idfn-norm-multiplicative
:::

A7, @lem:dede-norm, có một chứng minh xét từng nhân tử nguyên tố một. Chứng minh sau đây so sánh hai thương bằng một ánh xạ.

::: proof
Theo A7, @prop:dede-two-generators, áp dụng cho $\mathfrak{a}$ và một phần tử khác không của $\mathfrak{a}\mathfrak{b} \subseteq \mathfrak{a}$, có $\alpha \in \mathfrak{a}$ với
$$ \mathfrak{a} = \alpha\mathcal{O}_K + \mathfrak{a}\mathfrak{b} . $$ {#eq:idfn-one-generator}
Xét đồng cấu nhóm $\mathcal{O}_K \to \mathfrak{a}/\mathfrak{a}\mathfrak{b}$ biến $x$ thành lớp kề của $\alpha x$. Nó là toàn ánh theo @eq:idfn-one-generator. Hạt nhân của nó chứa $\mathfrak{b}$, vì $\alpha\mathfrak{b} \subseteq \mathfrak{a}\mathfrak{b}$. Ngược lại cho $\alpha x \in \mathfrak{a}\mathfrak{b}$. Nhân @eq:idfn-one-generator với $x$. Khi đó $x\mathfrak{a} \subseteq \mathfrak{a}\mathfrak{b}$, và phép nhân với $\mathfrak{a}^{-1}$ cho $x \in \mathfrak{b}$. Vậy hạt nhân là $\mathfrak{b}$, và $\mathfrak{a}/\mathfrak{a}\mathfrak{b}$ có $\operatorname{N}\mathfrak{b}$ phần tử. Chỉ số của $\mathfrak{a}\mathfrak{b}$ trong $\mathcal{O}_K$ là chỉ số của $\mathfrak{a}$ nhân với chỉ số của $\mathfrak{a}\mathfrak{b}$ trong $\mathfrak{a}$, tức là $\operatorname{N}\mathfrak{a} \cdot \operatorname{N}\mathfrak{b}$.
:::

Vậy $\operatorname{N}\mathfrak{a}$ là tích của các $\operatorname{N}\mathfrak{p}^{v_{\mathfrak{p}}(\mathfrak{a})}$, và cũng công thức đó định nghĩa chuẩn của một iđêan phân, một số hữu tỉ dương. Ở đó nó cũng có tính nhân, và $\operatorname{N}(\alpha\mathcal{O}_K) = \lvert \operatorname{N}(\alpha) \rvert$ với mọi phần tử khác không $\alpha \in K$, như ta thấy khi viết $\alpha$ thành thương của hai số nguyên.

Các chuẩn giới hạn số nguyên tố nằm trên $p$. Chuẩn của chúng là các lũy thừa của $p$ lớn hơn $1$, và tích của các chuẩn này, mỗi chuẩn với số mũ của nó trong $p\mathcal{O}_K$, là $\operatorname{N}(p\mathcal{O}_K) = p^n$. Vậy có nhiều nhất $n$ nguyên tố của $K$ nằm trên $p$.

::: pitfall pit:idfn-norm-generators
Chuẩn của $(\alpha, \beta)$ chia hết $\operatorname{N}(\alpha)$ và $\operatorname{N}(\beta)$, nhưng nó không nhất thiết là ước chung lớn nhất của chúng. Trong $\mathbb{Z}[i]$ các số $1 + 2i$ và $1 - 2i$ đều có chuẩn $5$, và iđêan mà chúng sinh ra chứa $5$ và tổng $2$ của chúng, nên nó là $(1)$. Ngoài ra, các iđêan có chuẩn bằng nhau có thể khác nhau, như $\mathfrak{p}_3$ và $\mathfrak{p}_3'$.
:::

## Chỉ có hữu hạn iđêan với mỗi chuẩn

::: proposition prop:idfn-finite (Chỉ có hữu hạn iđêan có chuẩn bị chặn)
Với mọi $X > 0$ chỉ có hữu hạn iđêan $\mathfrak{a}$ của $\mathcal{O}_K$ có $\operatorname{N}\mathfrak{a} \leq X$.
:::

::: lean prop:idfn-finite
:::

Chứng minh là @exr:idfn-finite. Lý do là $\mathfrak{a}$ chứa số $\operatorname{N}\mathfrak{a}$ (@exr:idfn-norm-inside). Với các số, phát biểu tương tự là sai: $\mathbb{Z}[\sqrt 2]$ có vô hạn phần tử khả nghịch, tất cả đều có chuẩn $\pm 1$.

::: example ex:idfn-cubic-norms (Các iđêan có chuẩn nhỏ trong một trường bậc ba)
Cho $\theta = \sqrt[3]{2}$ và $K = \mathbb{Q}(\theta)$. Khi đó $\mathcal{O}_K = \mathbb{Z}[\theta]$ theo @ex:nrmd-cube-root-10. Một iđêan có chuẩn là một số nguyên tố $p$ là hạt nhân của một đồng cấu vành toàn ánh $\mathbb{Z}[\theta] \to \mathbb{F}_p$, biến $\theta$ thành một nghiệm của $x^3 - 2$ trong $\mathbb{F}_p$. Mỗi nghiệm cho một iđêan. Modulo $2$ nghiệm duy nhất là $0$, modulo $3$ là $2$, và modulo $5$ là $3$. Các lập phương modulo $7$ là $0, 1, 6$, nên không iđêan nào có chuẩn $7$. Với các chuẩn khác đến $10$ một chương trình tìm thấy đúng một iđêan cho mỗi chuẩn, nên có $9$ iđêan có chuẩn nhiều nhất $10$. @fig:idfn-counting tiếp tục phép đếm đến chuẩn $100$.
:::

::: figure fig:idfn-counting {fig=t2-idfn-counting width=0.8}
Số các iđêan có chuẩn nhiều nhất $X$ trong $\mathbb{Z}[\sqrt[3]{2}]$ với $X \leq 100$. Có $9$ iđêan tại $X = 10$, $43$ tại $X = 50$ và $82$ tại $X = 100$.
:::

Hình bậc thang nằm gần một đường thẳng qua gốc. Chương 10 chứng minh rằng điều này đúng với mọi trường số, và tính hệ số góc.

::: check chk:idfn-norm
1. Tìm $\operatorname{N}\mathfrak{p}_2$, $\operatorname{N}\mathfrak{p}_3$ và $\operatorname{N}(\mathfrak{p}_2^3\mathfrak{p}_3)$ trong $\mathbb{Z}[\sqrt{-5}]$.
2. Tìm các số nguyên $d_1 \mid d_2$ của @prop:idfn-norm-determinant cho các iđêan $(2)$ và $(1 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$.
3. Iđêan $(5, 1 + 2i)$ của $\mathbb{Z}[i]$ có thể có chuẩn $25$ không?
:::
