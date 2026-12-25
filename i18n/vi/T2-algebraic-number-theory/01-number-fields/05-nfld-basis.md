---
title: "Một cơ sở nguyên"
source: content/T2-algebraic-number-theory/01-number-fields/05-nfld-basis.md
source_hash: "822f6c90"
translator: agent
reviewed_by: ""
---

Các số nguyên của $\mathbb{Q}(\sqrt d)$ là các tổng $a + b\omega$ với $a$ và $b$ nguyên. Bây giờ ta chứng tỏ rằng các số nguyên của mọi trường số có dạng như vậy. Khi đó một số nguyên của $K$ được lưu dưới dạng một vectơ gồm $n$ số nguyên hữu tỉ.

::: definition def:nfld-integral-basis (Cơ sở nguyên)
Một **cơ sở nguyên** của một trường số $K$ là một danh sách $\omega_1, \dots, \omega_n$ các số nguyên của $K$ sao cho mỗi $\alpha \in \mathcal{O}_K$ là $a_1\omega_1 + \dots + a_n\omega_n$ với đúng một cách chọn $a_1, \dots, a_n \in \mathbb{Z}$.
:::

::: lean def:nfld-integral-basis
:::

Vậy một cơ sở nguyên là một cơ sở của nhóm abel $\mathcal{O}_K$. Một cơ sở của $K$ trên $\mathbb{Q}$ gồm các số nguyên không nhất thiết là cơ sở nguyên. Danh sách $1, \sqrt{-3}$ là một cơ sở của $\mathbb{Q}(\sqrt{-3})$, nhưng $(1 + \sqrt{-3})/2$ không phải là một tổ hợp của nó với hệ số nguyên.

::: theorem thm:nfld-integral-basis (Có một cơ sở nguyên)
Cho $K$ là một trường số bậc $n$. Khi đó $\mathcal{O}_K$ là một nhóm abel tự do hạng $n$. Mọi cơ sở nguyên của $K$ cũng là một cơ sở của $K$ trên $\mathbb{Q}$.
:::

::: proof
Chọn một cơ sở của $K$ trên $\mathbb{Q}$. Theo @prop:nfld-fractions, tích của một số nguyên dương với mỗi phần tử của nó thuộc $\mathcal{O}_K$. Vậy có một cơ sở $e_1, \dots, e_n$ của $K$ trên $\mathbb{Q}$ với mọi $e_i \in \mathcal{O}_K$.

Với $\alpha \in \mathcal{O}_K$ các tích $\alpha e_i$ là các số nguyên của $K$, nên các vết của chúng trên $\mathbb{Q}$ thuộc $\mathbb{Z}$ (A7, @lem:intx-trace-integral). Điều này cho một đồng cấu nhóm abel
$$ T \colon \mathcal{O}_K \to \mathbb{Z}^n, \qquad T(\alpha) = (\operatorname{Tr}(\alpha e_1), \dots, \operatorname{Tr}(\alpha e_n)) . $$ {#eq:nfld-trace-map}
Ta chứng tỏ rằng $T$ đơn ánh. Cho $T(\alpha) = 0$. Vết là tuyến tính trên $\mathbb{Q}$, và các $e_i$ là một cơ sở, nên $\operatorname{Tr}(\alpha\beta) = 0$ với mọi $\beta \in K$. Nếu $\alpha \neq 0$, thì $\beta = \alpha^{-1}$ cho $\operatorname{Tr}(1) = 0$. Nhưng $\operatorname{Tr}(1) = n \neq 0$. Vậy $\alpha = 0$.

Khi đó $\mathcal{O}_K$ đẳng cấu với một nhóm con của $\mathbb{Z}^n$, và nó tự do với một hạng $r \leq n$ (A4, @thm:snf-submodule-free). $n$ phần tử $e_1, \dots, e_n$ của $\mathcal{O}_K$ độc lập tuyến tính trên $\mathbb{Z}$. Trong một nhóm abel tự do hạng $r$, bất kỳ $r + 1$ phần tử nào cũng phụ thuộc, nên $r = n$.

Cho $\omega_1, \dots, \omega_n$ là một cơ sở nguyên. Một hệ thức giữa các $\omega_i$ với hệ số hữu tỉ cho một hệ thức với hệ số nguyên, sau khi nhân với một mẫu số chung. Vậy các $\omega_i$ độc lập trên $\mathbb{Q}$, và $n$ phần tử độc lập tạo thành một cơ sở của $K$.
:::

::: lean thm:nfld-integral-basis
:::

Chứng minh cho nhiều hơn phát biểu. Đơn ánh $T$ đưa $e_1, \dots, e_n$ đến các vectơ độc lập, và những vectơ này sinh ra một nhóm con có chỉ số hữu hạn trong $\mathbb{Z}^n$. Vậy các tổng của các $e_i$ với hệ số nguyên có chỉ số hữu hạn trong $\mathcal{O}_K$, và chỉ có hữu hạn mẫu số là có thể. Chương 2 biến điều này thành một thuật toán, với định thức của ma trận $(\operatorname{Tr}(e_ie_j))$ làm thước đo.

::: corollary cor:nfld-ideal-rank (Các iđêan là tự do hạng $n$)
Cho $I$ là một iđêan khác không của $\mathcal{O}_K$. Khi đó $I$ là một nhóm abel tự do hạng $n$, và vành $\mathcal{O}_K/I$ hữu hạn.
:::

::: proof
Theo @prop:nfld-fractions, iđêan $I$ chứa một số nguyên dương $m$, nên $m\mathcal{O}_K \subseteq I \subseteq \mathcal{O}_K$. Là một nhóm con của một nhóm tự do hạng $n$, $I$ tự do với một hạng $r \leq n$. Nó chứa $m\mathcal{O}_K$, tự do hạng $n$, nên $r = n$. Thương $\mathcal{O}_K/I$ là một thương của $\mathcal{O}_K/m\mathcal{O}_K$, và nhóm này đẳng cấu với $(\mathbb{Z}/m\mathbb{Z})^n$, có $m^n$ phần tử.
:::

::: lean cor:nfld-ideal-rank
:::

::: example ex:nfld-ideal-basis (Một cơ sở của một iđêan)
Trong $\mathbb{Z}[\sqrt{-5}]$ cho $I = (2, 1 + \sqrt{-5})$. Các phần tử của $I$ là các tổng của $2$, $2\sqrt{-5}$, $1 + \sqrt{-5}$ và $\sqrt{-5}(1 + \sqrt{-5}) = -5 + \sqrt{-5}$ với hệ số nguyên. Cả bốn đều là tổ hợp của $2$ và $1 + \sqrt{-5}$, vì $2\sqrt{-5} = 2(1 + \sqrt{-5}) - 2$ và $-5 + \sqrt{-5} = (1 + \sqrt{-5}) - 3 \cdot 2$. Vậy $2, 1 + \sqrt{-5}$ là một cơ sở của nhóm $I$, và $I$ gồm mọi $a + b\sqrt{-5}$ với $a \equiv b \pmod 2$. Thương có hai phần tử.
:::

Trong ví dụ này hai phần tử sinh của iđêan cũng là một cơ sở của nhóm. Đây là may mắn. Iđêan $(3)$ có một phần tử sinh và có cơ sở $3, 3\sqrt{-5}$.

## Đổi cơ sở

Một trường có nhiều cơ sở nguyên. Cho $\omega_1, \dots, \omega_n$ là một cơ sở như vậy, và cho $\eta_j = \sum_i c_{ij}\omega_i$ với $c_{ij} \in \mathbb{Z}$. Các $\eta_j$ là một cơ sở nguyên khi và chỉ khi ma trận $C = (c_{ij})$ có một nghịch đảo với các phần tử nguyên, tức là khi $\det C = \pm 1$. Với $\mathbb{Q}(\sqrt{-5})$ các danh sách $1, \sqrt{-5}$ và $1, 7 + \sqrt{-5}$ là các cơ sở nguyên. Danh sách $1, 2 + 3\sqrt{-5}$ có định thức $3$, và nó là một cơ sở của một nhóm con có chỉ số $3$.

## Một phần tử sinh cho vành

Với một trường bậc hai, $1, \omega$ là một cơ sở nguyên, và vì vậy $\mathcal{O}_K = \mathbb{Z}[\omega]$. Trường có một phần tử nguyên thủy, và ở đây vành các số nguyên cũng có một phần tử như vậy.

::: definition def:nfld-power-basis (Cơ sở nguyên lũy thừa)
Một **cơ sở nguyên lũy thừa** của $K$ là một cơ sở nguyên có dạng $1, \alpha, \dots, \alpha^{n-1}$. Nó tồn tại khi và chỉ khi $\mathcal{O}_K = \mathbb{Z}[\alpha]$ với một $\alpha \in \mathcal{O}_K$ nào đó. Một trường có một cơ sở như vậy được gọi là đơn sinh.
:::

::: lean def:nfld-power-basis
:::

Hai điều kiện trùng nhau vì lý do sau. Nếu $\mathcal{O}_K = \mathbb{Z}[\alpha]$, thì $\alpha$ sinh ra $K$, và đa thức tối tiểu của nó là monic bậc $n$ với hệ số nguyên. Phép chia cho đa thức này viết mỗi phần tử của $\mathbb{Z}[\alpha]$ bằng các lũy thừa đến $\alpha^{n-1}$.

::: example ex:nfld-power-basis (Vành $R$ trong $\mathbb{Q}(\sqrt[3]{10})$)
Trong @ex:nfld-cbrt10 và @eq:nfld-cbrt10-products ta đã gặp vành $R = \mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}b$ với $\theta = \sqrt[3]{10}$. Cả $\mathbb{Z}[\theta]$ lẫn mẫu số của $b$ đều không gợi ý một phần tử sinh cho $R$. Nhưng $b^2 = b + 2 + \theta$, nên $\theta = b^2 - b - 2$ thuộc $\mathbb{Z}[b]$, và $R = \mathbb{Z}[b]$. Chương 2 chứng tỏ $R = \mathcal{O}_K$, nên $1, b, b^2$ là một cơ sở nguyên lũy thừa.
:::

Các trường chia đường tròn cũng đơn sinh. Các số $1, \zeta_5, \zeta_5^2, \zeta_5^3$ là các số nguyên và là một cơ sở của $\mathbb{Q}(\zeta_5)$ trên $\mathbb{Q}$, và Chương 9 chứng minh rằng $\mathbb{Z}[\zeta_m]$ là vành các số nguyên của $\mathbb{Q}(\zeta_m)$ với mọi $m$. Một danh sách các số nguyên là một cơ sở trên $\mathbb{Q}$ thì không bao giờ đủ để chứng minh điều này, như $1, \sqrt{-3}$ cho thấy.

Mọi trường số có một cơ sở nguyên lũy thừa không? Mọi vành các số nguyên mà ta đã tính đều có một cơ sở như vậy. Nhưng câu trả lời là không: trường của một nghiệm của $x^3 - x^2 - 2x - 8$ không có cơ sở nào. Đây là một ví dụ của Dedekind, và Chương 4 giải thích nó bằng cách đếm các số nguyên tố nằm trên $2$. Vậy ta không thể xây dựng lý thuyết trên một phần tử sinh, và định lý ở trên, cho $n$ phần tử sinh của nhóm, là phát biểu tổng quát đúng.

::: check chk:nfld-basis
1. $1, \sqrt 2, \sqrt 3, \sqrt 6$ có phải là một cơ sở nguyên của $\mathbb{Q}(\sqrt 2, \sqrt 3)$ không? Hãy xét $(\sqrt 2 + \sqrt 6)/2$.
2. $\mathcal{O}_K/2\mathcal{O}_K$ có bao nhiêu phần tử trong một trường bậc ba?
3. Với những số nguyên $a, b$ nào thì $1, a + bi$ là một cơ sở nguyên của $\mathbb{Q}(i)$?
:::
