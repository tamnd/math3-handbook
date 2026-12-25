---
title: "Vành các số nguyên là một miền Dedekind"
source: content/T2-algebraic-number-theory/03-ideal-factorization/02-idfn-dedekind.md
source_hash: "7f44e6bf"
translator: agent
reviewed_by: ""
---

A7 đã làm phần việc chính cho cả một lớp vành. Trong mục này ta áp dụng nó cho các trường số và xem các nguyên tố xuất hiện ở đó. $K$ là một trường số bậc $n$.

## Các nguyên tố của một trường số

Vành $\mathcal{O}_K$ là [[integral-closure|bao đóng nguyên]] của $\mathbb{Z}$ trong $K$, và $\mathbb{Z}$ là một [[dedekind-domain|miền Dedekind]]. Vậy $\mathcal{O}_K$ là một miền Dedekind theo A7, @prop:dede-closure. Theo A7, @thm:dede-factorization, mọi iđêan khác không của $\mathcal{O}_K$ là tích của các iđêan nguyên tố khác không, và các nhân tử là duy nhất sai khác thứ tự. Đây là định lý Dedekind, mà A4 đã phát biểu cho mọi vành các số nguyên đại số.

::: definition def:idfn-prime (Nguyên tố của trường số)
Một **nguyên tố của trường số** $K$ là một iđêan nguyên tố khác không của $\mathcal{O}_K$.
:::

::: lean def:idfn-prime
:::

Vậy một nguyên tố $\mathfrak{p}$ của $\mathbb{Q}$ là một iđêan $p\mathbb{Z}$. Một “số nguyên tố” luôn là một số nguyên tố dương của $\mathbb{Z}$.

::: proposition prop:idfn-primes (Các nguyên tố và các số nguyên tố)
Cho $\mathfrak{p}$ là một nguyên tố của $K$.

1. $\mathfrak{p}$ chứa đúng một số nguyên tố $p$, và $\mathfrak{p} \cap \mathbb{Z} = p\mathbb{Z}$.
2. $\mathfrak{p}$ là tối đại, và $\mathcal{O}_K/\mathfrak{p}$ là một trường hữu hạn có $p^f$ phần tử, trong đó $1 \leq f \leq n$.
3. Với mỗi số nguyên tố $p$, các nguyên tố của $K$ chứa $p$ là các nhân tử nguyên tố của iđêan $p\mathcal{O}_K$. Có ít nhất một nguyên tố như vậy, và chỉ có hữu hạn.
:::

::: lean prop:idfn-primes
:::

Chứng minh là @exr:idfn-primes. Ta nói rằng các nguyên tố trong phần 3 nằm trên $p$. Trong $\mathbb{Z}[\sqrt{-5}]$ iđêan $\mathfrak{p}_2$ là nguyên tố duy nhất nằm trên $2$, còn $\mathfrak{p}_3$ và $\mathfrak{p}_3'$ là hai nguyên tố nằm trên $3$. Chương 4 tìm các nguyên tố nằm trên $p$ trong mọi trường số.

## Chứa là chia hết

Cũng theo định lý đó của A7, mỗi [[fractional-ideal|iđêan phân]] khác không $\mathfrak{a}$ của $\mathcal{O}_K$ có một cách phân tích duy nhất
$$ \mathfrak{a} = \prod_{\mathfrak{p}} \mathfrak{p}^{v_{\mathfrak{p}}(\mathfrak{a})} $$ {#eq:idfn-factorization}
với các số mũ trong $\mathbb{Z}$, hầu hết đều bằng $0$. Với $\alpha \in K$, $\alpha \neq 0$, ta viết $v_{\mathfrak{p}}(\alpha)$ cho số mũ $v_{\mathfrak{p}}(\alpha\mathcal{O}_K)$. Chẳng hạn trong $\mathbb{Z}[\sqrt{-26}]$, @eq:idfn-27 cho $v_{\mathfrak{q}}(3) = 1$ và $v_{\mathfrak{q}}(\beta) = 3$ và $v_{\mathfrak{q}}(\beta') = 0$. Vậy $v_{\mathfrak{q}}(\beta/3) = 2$ và $v_{\mathfrak{q}'}(\beta/3) = -1$, và $\beta/3$ không phải là số nguyên.

::: proposition prop:idfn-divides (Chứa là chia hết) {lean="none: thư viện này chỉ có kết quả cho iđêan nguyên, chưa có cho iđêan phân"}
Với các iđêan phân khác không $\mathfrak{a}$ và $\mathfrak{b}$ của $\mathcal{O}_K$, các điều sau tương đương:

1. $\mathfrak{a} \subseteq \mathfrak{b}$;
2. $\mathfrak{a} = \mathfrak{b}\mathfrak{c}$ với một iđêan $\mathfrak{c}$ của $\mathcal{O}_K$;
3. $v_{\mathfrak{p}}(\mathfrak{a}) \geq v_{\mathfrak{p}}(\mathfrak{b})$ với mọi nguyên tố $\mathfrak{p}$ của $K$.

Nói riêng $\alpha \in \mathfrak{b}$ khi và chỉ khi $v_{\mathfrak{p}}(\alpha) \geq v_{\mathfrak{p}}(\mathfrak{b})$ với mọi $\mathfrak{p}$, với mỗi phần tử khác không $\alpha \in K$.
:::

::: proof
Cho $\mathfrak{c} = \mathfrak{a}\mathfrak{b}^{-1}$. Nếu $\mathfrak{a} \subseteq \mathfrak{b}$, thì $\mathfrak{c} \subseteq \mathfrak{b}\mathfrak{b}^{-1} = \mathcal{O}_K$, nên $\mathfrak{c}$ là một iđêan của $\mathcal{O}_K$ và $\mathfrak{a} = \mathfrak{b}\mathfrak{c}$. Ngược lại $\mathfrak{b}\mathfrak{c} \subseteq \mathfrak{b}$. Vậy 1 và 2 tương đương. Một iđêan $\mathfrak{c}$ của $\mathcal{O}_K$ có các số mũ ít nhất bằng $0$ theo phần đầu của A7, @thm:dede-factorization, và một tích với các số mũ như vậy là một iđêan của $\mathcal{O}_K$. Điều này cho sự tương đương của 2 và 3. Phát biểu cuối cùng là trường hợp $\mathfrak{a} = \alpha\mathcal{O}_K$.
:::

Vậy ta nói rằng $\mathfrak{b}$ chia hết $\mathfrak{a}$ khi $\mathfrak{a} \subseteq \mathfrak{b}$. Iđêan lớn hơn là ước. Bây giờ các quy tắc A7, @eq:dede-exponents, đọc giống như trong $\mathbb{Z}$: tích cộng các số mũ, tổng $\mathfrak{a} + \mathfrak{b}$ là ước chung lớn nhất, và giao $\mathfrak{a} \cap \mathfrak{b}$ là bội chung nhỏ nhất. Hai iđêan là [[coprime-ideals|nguyên tố cùng nhau]], $\mathfrak{a} + \mathfrak{b} = \mathcal{O}_K$, khi và chỉ khi không nguyên tố nào chia hết cả hai.

::: example ex:idfn-divisors-six (Mọi ước của 6)
Trong $\mathbb{Z}[\sqrt{-5}]$ ta có $(6) = \mathfrak{p}_2^2\,\mathfrak{p}_3\,\mathfrak{p}_3'$ theo @ex:idfn-six. Vậy có đúng $3 \cdot 2 \cdot 2 = 12$ iđêan chứa $6$, mỗi cách chọn các số mũ cho một iđêan. @fig:idfn-lattice vẽ chúng. Sáu iđêan trong đó có một phần tử sinh, đó là $1, 2, 3, 6, \alpha, \alpha'$. Số $6$ chỉ có các ước này, sai khác dấu.
:::

::: figure fig:idfn-lattice {fig=t2-idfn-lattice width=0.8}
$12$ iđêan của $\mathbb{Z}[\sqrt{-5}]$ chia hết $(6)$. Một đoạn thẳng nối hai iđêan khi iđêan này là iđêan kia nhân với một nguyên tố, và iđêan lớn hơn nằm ở trên. Các iđêan được đánh dấu là các iđêan chính.
:::

Phân tích duy nhất của các iđêan sửa được một bước của @sec:idfn-opening.

::: proposition prop:idfn-product-power (Một tích là một lũy thừa)
Cho $\mathfrak{a}$ và $\mathfrak{b}$ là các iđêan khác không nguyên tố cùng nhau của $\mathcal{O}_K$, và cho $\mathfrak{a}\mathfrak{b} = \mathfrak{c}^m$ với một iđêan $\mathfrak{c}$ và $m \geq 1$. Khi đó $\mathfrak{a}$ và $\mathfrak{b}$ là các lũy thừa bậc $m$ của các iđêan.
:::

::: proof
Với mỗi nguyên tố $\mathfrak{p}$ một trong hai số $v_{\mathfrak{p}}(\mathfrak{a})$ và $v_{\mathfrak{p}}(\mathfrak{b})$ là $0$, và tổng của chúng là $m\,v_{\mathfrak{p}}(\mathfrak{c})$. Vậy cả hai số mũ chia hết cho $m$ với mọi $\mathfrak{p}$.
:::

::: lean prop:idfn-product-power
:::

Với các số, phát biểu này gặp hai trở ngại. Một tích nguyên tố cùng nhau $\beta\gamma = \delta^m$ cho $(\beta) = \mathfrak{a}^m$ theo mệnh đề. Nhưng $\mathfrak{a}$ có thể không có phần tử sinh, và nếu $\mathfrak{a} = (\varepsilon)$, thì $\beta$ chỉ bằng $\varepsilon^m$ sai khác một phần tử khả nghịch. Nhóm lớp trong @sec:idfn-classes đo trở ngại thứ nhất, và Chương 7 nghiên cứu trở ngại thứ hai.

::: check chk:idfn-dedekind
1. Những iđêan nào của $\mathbb{Z}[\sqrt{-5}]$ chứa $2$? Những iđêan nào chứa $1 + \sqrt{-5}$?
2. Tìm $\mathfrak{p}_2^2 + \mathfrak{p}_2\mathfrak{p}_3$ và $\mathfrak{p}_2^2 \cap \mathfrak{p}_2\mathfrak{p}_3$ dưới dạng tích của các nguyên tố. Có iđêan nào trong hai iđêan đó là iđêan chính không?
3. Trong $\mathbb{Z}$ phương trình $ab = c^2$ với $a$ và $b$ nguyên tố cùng nhau không nói rằng $a$ là một số chính phương. Đây là trở ngại nào?
:::
