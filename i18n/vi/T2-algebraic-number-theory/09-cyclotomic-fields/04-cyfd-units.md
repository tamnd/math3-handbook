---
title: "Các đơn vị"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/04-cyfd-units.md
source_hash: "e44e236d"
translator: agent
reviewed_by: ""
---

Từ đây trở đi $p$ là một số nguyên tố lẻ, $\zeta = \zeta_p$ và $\lambda = 1 - \zeta$. Chứng minh năm 1847 cần thông tin về các đơn vị của $\mathbb{Z}[\zeta]$. Trong mục này, trước hết ta viết ra nhiều đơn vị. Sau đó ta chứng minh rằng mọi đơn vị là một lũy thừa của $\zeta$ nhân một số thực.

## Những đơn vị có thể viết ra

Với $p \nmid a$, thương $(1 - \zeta^a)/(1 - \zeta)$ là một đơn vị theo @eq:cyfd-ratio, và theo cùng công thức đó thương $(1 - \zeta^a)/(1 - \zeta^b)$ là một đơn vị với $p \nmid ab$. Với $a = 2$ và $b = 1$, đây là $1 + \zeta$.

::: definition def:cyfd-cyclotomic-unit (Đơn vị chia đường tròn)
Ta gọi **đơn vị chia đường tròn** của $\mathbb{Q}(\zeta_p)$ là một tích của các số $\pm\zeta^k$ và các số $(1 - \zeta^a)/(1 - \zeta)$ với $p \nmid a$, và các nghịch đảo của chúng.
:::

::: lean def:cyfd-cyclotomic-unit
:::

::: example ex:cyfd-units-five (Các đơn vị với $p = 5$)
Cho $\gamma = \frac{1 + \sqrt5}{2}$. Ta có $1 + e^{it} = 2\cos\frac t2 \, e^{it/2}$. Với $t = \frac{2\pi}{5}$ và $2\cos\frac{\pi}{5} = \gamma$ ta được $1 + \zeta_5 = \gamma e^{i\pi/5}$. Ngoài ra $e^{i\pi/5} = -e^{6\pi i/5} = -\zeta_5^3$. Vậy
$$ 1 + \zeta_5 = -\zeta_5^3 \, \gamma . $$ {#eq:cyfd-one-plus-zeta}
Đơn vị $1 + \zeta_5$ là một căn của đơn vị nhân đơn vị thực $\gamma$. Các lũy thừa của $\gamma$ đều khác nhau, nên $\mathbb{Z}[\zeta_5]$ có vô hạn đơn vị. Nếu ta chọn một căn nguyên thủy bậc năm khác của đơn vị làm $\zeta_5$ thì $\gamma$ có thể đổi thành liên hợp $\frac{1 - \sqrt5}{2}$ của nó.
:::

Với mọi $p$ lẻ, ta có thể nhân đơn vị $(1 - \zeta^a)/(1 - \zeta)$ với một lũy thừa của $\zeta$ và được một số thực. Cho $s$ là một số nguyên với $2s \equiv 1 - a \pmod p$. Khi đó
$$ \varepsilon_a = \zeta^s \, \frac{1 - \zeta^a}{1 - \zeta} $$ {#eq:cyfd-real-unit}
là số thực. Thật vậy $\frac{1 - \zeta^{-a}}{1 - \zeta^{-1}} = \zeta^{1-a}\,\frac{1 - \zeta^a}{1 - \zeta}$, nên $\bar\varepsilon_a = \zeta^{-s + 1 - a}\,\frac{1 - \zeta^a}{1 - \zeta} = \varepsilon_a$. Sai khác dấu, $\varepsilon_a$ là $\sin\frac{\pi a}{p}/\sin\frac{\pi}{p}$.

## Bổ đề Kummer

Bây giờ cho $u$ là một đơn vị bất kỳ. Nó có thể rất khác một đơn vị chia đường tròn, nhưng thương $u/\bar u$ luôn nằm trên đường tròn đơn vị, và mọi liên hợp của thương cũng ở đó. Đây là ý tưởng của chứng minh, và @fig:cyfd-units cho một ví dụ.

::: lemma lem:cyfd-kummer-units (Bổ đề Kummer về đơn vị) {lean="none: bổ đề Kummer về đơn vị cần trường con thực và một lập luận của Kronecker về các liên hợp, một chứng minh dài mà Mathlib không có"}
Cho $u$ là một đơn vị của $\mathbb{Z}[\zeta]$. Khi đó $u/\bar u = \zeta^k$ với một số nguyên $k$ nào đó. Có một số nguyên $r$ và một đơn vị thực $\varepsilon$ của $\mathbb{Z}[\zeta]$ với $u = \zeta^r\varepsilon$.
:::

::: proof
Phép lấy liên hợp phức là tự đẳng cấu $\sigma_{-1}$. Vậy $\bar u$ là một đơn vị của $\mathbb{Z}[\zeta]$, và $v = u/\bar u$ là một số nguyên. Nhóm Galois là abel, nên với mỗi $\sigma_a$ ta có $\sigma_a(\bar u) = \overline{\sigma_a(u)}$. Do đó $\sigma_a(v)$ là một số phức chia cho liên hợp của nó, và giá trị tuyệt đối của nó là $1$. Theo định lý Kronecker (@thm:nfld-kronecker), $v$ là một căn của đơn vị. Các căn của đơn vị trong $\mathbb{Q}(\zeta)$ là các số $\pm\zeta^k$ (@ex:nfld-cyclotomic-w). Vậy $u = \zeta^k\bar u$ hoặc $u = -\zeta^k\bar u$.

Ta loại trường hợp thứ hai. Viết $u = \sum a_i\zeta^i$ với các số nguyên $a_i$. Vì $\zeta \equiv 1 \pmod\lambda$, cả $u$ và $\bar u = \sum a_i\zeta^{-i}$ đồng dư với $\sum a_i$ modulo $\lambda$. Vậy $u \equiv \bar u \pmod\lambda$. Nếu $u = -\zeta^k\bar u$ thì $u \equiv -\bar u \equiv -u$, và $\lambda$ chia hết $2u$. Khi đó $\lambda$ chia hết $2$, và $\operatorname{N}(\lambda) = p$ chia hết $\operatorname{N}(2) = 2^{p-1}$. Điều này sai với $p$ lẻ.

Vậy $u = \zeta^k\bar u$. Vì $p$ lẻ, có $r$ với $2r \equiv k \pmod p$. Đặt $\varepsilon = \zeta^{-r}u$. Khi đó $\bar\varepsilon = \zeta^r\bar u = \zeta^{r-k}u = \zeta^{-r}u = \varepsilon$.
:::

Đây là **bổ đề Kummer về đơn vị**. Có một khẳng định thứ hai với tên gần giống, nói khi nào một đơn vị là một lũy thừa bậc $p$. Ta phát biểu nó trong Mục 8, nơi trường hợp thứ hai cần tới nó.

::: figure fig:cyfd-units {fig=t2-cyfd-units width=0.95}
Đơn vị $u = 1 + \zeta - \zeta^3$ của $\mathbb{Z}[\zeta_5]$ và ảnh $\sigma_2(u)$ của nó, cùng với các liên hợp phức của chúng. Thương $u/\bar u$ là $\zeta$, và ảnh $\sigma_2(u)/\sigma_2(\bar u)$ của nó là $\zeta^2$. Cả hai nằm trên đường tròn đơn vị.
:::

Một số không phải đơn vị không nhất thiết có tính chất này. Với $x = 2 + \zeta_5$, thương $x/\bar x$ có giá trị tuyệt đối $1$, nhưng nó không phải một số nguyên, vì $x$ và $\bar x$ sinh ra hai nguyên tố khác nhau có chuẩn $11$.

::: remark rem:cyfd-hypothesis (Các giả thiết được dùng ở đâu)
Trong $\mathbb{Z}[i]$, bước loại dấu trừ không dùng được, vì nguyên tố $1 - i$ chia hết $2$. Với $n$ là hợp số, kết luận cũng có thể sai. Số $u = 1 - \zeta_{15}$ là một đơn vị với $u/\bar u = -\zeta_{15}$, và đây không phải bình phương của một căn của đơn vị trong trường. Chứng minh cũng dùng việc phép lấy liên hợp phức giao hoán với mọi tự đẳng cấu. Trong trường $\mathbb{Q}(\sqrt[3]{2}, \zeta_3)$ điều này sai, và ở đó một đơn vị $u$ có thể có thương $u/\bar u$ không phải một căn của đơn vị.
:::

## Trường con thực

Các phần tử thực của $\mathbb{Q}(\zeta)$ tạo thành trường $K^+ = \mathbb{Q}(\zeta + \zeta^{-1})$ có bậc $\frac{p-1}{2}$. Bổ đề nói rằng các đơn vị của $\mathbb{Z}[\zeta]$ là các tích của một lũy thừa của $\zeta$ và một đơn vị của $K^+$. Với $p = 3$, trường thực là $\mathbb{Q}$, và các đơn vị là sáu số $\pm\zeta_3^j$.

Với $p = 5$, trường $K^+$ là $\mathbb{Q}(\sqrt5)$. Cho $\varepsilon = \frac{a + b\sqrt5}{2} > 1$ là một đơn vị của nó, với các số nguyên $a$ và $b$. Liên hợp $\varepsilon'$ của nó là $\pm1/\varepsilon$, nên $a = \varepsilon + \varepsilon' > 0$ và $b\sqrt5 = \varepsilon - \varepsilon' > 0$. Do đó $a, b \geq 1$ và $\varepsilon \geq \gamma$. Vậy $\gamma$ là đơn vị nhỏ nhất lớn hơn $1$. Với một đơn vị $\varepsilon > 0$ bất kỳ, chọn $k$ với $\gamma^k \leq \varepsilon < \gamma^{k+1}$. Khi đó $\varepsilon\gamma^{-k}$ là một đơn vị trong $[1, \gamma)$, nên nó là $1$. Vậy các đơn vị của $\mathbb{Z}[\zeta_5]$ đúng là các số $\pm\zeta_5^j\gamma^k$, và tất cả là các đơn vị chia đường tròn.

::: corollary cor:cyfd-units-integer (Một đồng dư với liên hợp) {lean="none: chứng minh dùng bổ đề Kummer về đơn vị, mà Mathlib không có"}
Cho $x$ và $y$ là các số nguyên, cho $\alpha \in \mathbb{Z}[\zeta]$, và cho $u$ là một đơn vị với $x + \zeta y = u\alpha^p$. Khi đó có một số nguyên $k$ với
$$ x + \zeta y \equiv \zeta^k(x + \zeta^{-1}y) \pmod p . $$ {#eq:cyfd-conjugate-congruence}
:::

::: proof
Viết $\alpha = \sum a_i\zeta^i$. Modulo $p$, lũy thừa bậc $p$ có tính cộng, nên $\alpha^p \equiv \sum a_i^p\zeta^{ip} = \sum a_i^p$. Đây là một số nguyên $c$. Vậy cũng có $\bar\alpha^p \equiv c$. Với $u = \zeta^k\bar u$ ta được $x + \zeta y \equiv \zeta^k\bar u c \equiv \zeta^k\bar u\bar\alpha^p$, và $\bar u\bar\alpha^p$ là liên hợp của $x + \zeta y$.
:::

Đồng dư @eq:cyfd-conjugate-congruence có bốn số hạng với hệ số nguyên, và nó sẽ là mâu thuẫn trong trường hợp thứ nhất. Đơn vị $u$ đã biến mất. Chứng minh chỉ dùng một chút thông tin về nó, là số mũ $k$.

::: check chk:cyfd-units
1. Viết đơn vị $1 + \zeta_7$ của $\mathbb{Z}[\zeta_7]$ dưới dạng $\zeta_7^r\varepsilon$ với một đơn vị thực $\varepsilon$ và $0 \leq r < 7$.
2. $1 - \zeta$ có bằng một lũy thừa của $\zeta$ nhân một số thực không? Vì sao điều này không mâu thuẫn với bổ đề?
3. Tìm $r$ và một đơn vị thực $\varepsilon$ cho $u = \zeta_5 + \zeta_5^2$.
:::
