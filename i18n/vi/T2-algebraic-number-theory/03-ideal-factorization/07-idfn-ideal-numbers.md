---
title: "Các số lý tưởng"
source: content/T2-algebraic-number-theory/03-ideal-factorization/07-idfn-ideal-numbers.md
source_hash: "ea253de9"
translator: agent
reviewed_by: ""
---

Kummer đã gặp sự thất bại của phân tích duy nhất trước khi có các iđêan, trong các vành $\mathbb{Z}[\zeta]$ với một căn của đơn vị $\zeta$ có cấp nguyên tố. T1 đã nói rằng ông sửa các chứng minh của mình bằng các số lý tưởng. Ông thêm vào các ước không nằm trong vành, và ông mô tả mỗi ước bằng các số mà nó chia hết [@kummer1847]. Trong mục này ta tìm một ước như vậy cho mọi iđêan có một lũy thừa là iđêan chính. Nó là một số thật sự, nhưng nó nằm trong một trường lớn hơn.

## Các iđêan trong một trường lớn hơn

Cho $K \subseteq L$ là các trường số. Một iđêan $\mathfrak{a}$ của $\mathcal{O}_K$ sinh ra [[extended-ideal|iđêan mở rộng]] $\mathfrak{a}\mathcal{O}_L$ của $\mathcal{O}_L$, tập hợp các tổng hữu hạn $\sum x_iy_i$ với $x_i \in \mathfrak{a}$ và $y_i \in \mathcal{O}_L$. Ta dùng cùng những từ đó cho các iđêan phân. Các phần tử sinh cho thấy $(\mathfrak{a}\mathfrak{b})\mathcal{O}_L = \mathfrak{a}\mathcal{O}_L \cdot \mathfrak{b}\mathcal{O}_L$ và $(\alpha\mathcal{O}_K)\mathcal{O}_L = \alpha\mathcal{O}_L$. Bổ đề tiếp theo nói rằng không có gì bị mất.

::: lemma lem:idfn-extension (Phép mở rộng không làm mất gì) {lean="none: thư viện này chỉ có kết quả cho iđêan nguyên, chưa có cho iđêan phân"}
Cho $K \subseteq L$ là các trường số và $\mathfrak{a}$ là một iđêan phân khác không của $\mathcal{O}_K$. Khi đó $\mathfrak{a}\mathcal{O}_L \cap K = \mathfrak{a}$. Vậy các iđêan khác nhau của $\mathcal{O}_K$ sinh ra các iđêan khác nhau của $\mathcal{O}_L$.
:::

Chứng minh là @exr:idfn-extension. Với một mở rộng vành bất kỳ bổ đề này sai: mọi iđêan khác không của $\mathbb{Z}$ sinh ra toàn bộ vành $\mathbb{Q}$.

## Một số cho mỗi iđêan

::: definition def:idfn-ideal-number (Số lý tưởng)
Cho $\mathfrak{a}$ là một iđêan khác không của $\mathcal{O}_K$. Một **số lý tưởng** của $\mathfrak{a}$ là một số nguyên $\beta$ của một trường số $L$ chứa $K$, sao cho $\mathfrak{a}\mathcal{O}_L = \beta\mathcal{O}_L$.
:::

::: lean def:idfn-ideal-number
:::

::: theorem thm:idfn-ideal-numbers (Các iđêan trở thành các số) {lean="none: chứng minh ghép thêm một căn bậc m của một phần tử, chặn bậc của mở rộng và phân tích iđêan trong vành các số nguyên lớn hơn, một lập luận dài mà Mathlib không có"}
Cho $\mathfrak{a}$ là một iđêan khác không của $\mathcal{O}_K$ và cho $\mathfrak{a}^m = \alpha\mathcal{O}_K$ với $m \geq 1$. Cho $\beta$ là một nghiệm của $x^m - \alpha$ trong một mở rộng của $K$, và cho $L = K(\beta)$. Khi đó $[L : K] \leq m$, và $\beta$ là một số lý tưởng của $\mathfrak{a}$. Hơn nữa
$$ \mathfrak{a} = \{x \in \mathcal{O}_K : \beta \text{ chia hết } x \text{ trong } \mathcal{O}_L\} . $$ {#eq:idfn-divisible}
:::

::: proof
Đa thức tối tiểu của $\beta$ trên $K$ chia hết $x^m - \alpha$, nên $[L : K] \leq m$. Số $\beta$ là nguyên trên $\mathcal{O}_K$, nên nó thuộc $\mathcal{O}_L$ theo A7, @prop:intx-tower. Trong $\mathcal{O}_L$ ta có
$$ (\mathfrak{a}\mathcal{O}_L)^m = \mathfrak{a}^m\mathcal{O}_L = \alpha\mathcal{O}_L = (\beta\mathcal{O}_L)^m . $$
Với mỗi nguyên tố $\mathfrak{P}$ của $L$ điều này cho $m\,v_{\mathfrak{P}}(\mathfrak{a}\mathcal{O}_L) = m\,v_{\mathfrak{P}}(\beta)$. Vậy hai iđêan có cùng các số mũ, và $\mathfrak{a}\mathcal{O}_L = \beta\mathcal{O}_L$. Theo @lem:idfn-extension một phần tử $x \in \mathcal{O}_K$ thuộc $\mathfrak{a}$ khi và chỉ khi nó thuộc $\mathfrak{a}\mathcal{O}_L = \beta\mathcal{O}_L$, và đây là @eq:idfn-divisible.
:::

Theo @eq:idfn-divisible iđêan là tập hợp mọi số của $\mathcal{O}_K$ mà $\beta$ chia hết. Vậy ước của Kummer và iđêan của Dedekind là hai cách mô tả cùng một đối tượng. Trường lớn hơn phụ thuộc vào các lựa chọn, còn iđêan thì không.

::: example ex:idfn-sqrt-2 (Số phía sau $\mathfrak{p}_2$)
Trong $\mathbb{Z}[\sqrt{-5}]$ ta có $\mathfrak{p}_2^2 = (2)$. Vậy $\sqrt 2$ là một số lý tưởng của $\mathfrak{p}_2$, trong trường $L = \mathbb{Q}(\sqrt{-5}, \sqrt 2)$. Một số $x \in \mathbb{Z}[\sqrt{-5}]$ thuộc $\mathfrak{p}_2$ khi và chỉ khi $x/\sqrt 2$ là một số nguyên đại số. Với $x = 1 + \sqrt{-5}$ thương $\gamma = (1 + \sqrt{-5})/\sqrt 2$ có bình phương là $-2 + \sqrt{-5}$, nên nó là một nghiệm của $x^4 + 4x^2 + 9$. Với $\gamma' = (1 - \sqrt{-5})/\sqrt 2$ ta được $\gamma\gamma' = 3$ và $\sqrt 2\,\gamma = 1 + \sqrt{-5}$. Vậy hai cách phân tích của $6$ có một cách phân tích mịn hơn chung trong $\mathcal{O}_L$,
$$ 6 = \sqrt 2 \cdot \sqrt 2 \cdot \gamma \cdot \gamma' . $$
Các số $\gamma$ và $\gamma'$ là các số lý tưởng của $\mathfrak{p}_3$ và $\mathfrak{p}_3'$, vì $\mathfrak{p}_2\mathfrak{p}_3 = (1 + \sqrt{-5})$. @fig:idfn-ideal-number vẽ $\mathfrak{p}_2$ và thương của nó cho $\sqrt 2$.
:::

::: figure fig:idfn-ideal-number {fig=t2-idfn-ideal-number width=0.95}
Bên trái: iđêan $\mathfrak{p}_2 = (2, 1 + \sqrt{-5})$ giữa các điểm của $\mathbb{Z}[\sqrt{-5}]$. Bên phải: các số $x/\sqrt 2$ với $x \in \mathfrak{p}_2$, ở cùng tỉ lệ. Tất cả đều là các số nguyên đại số, và dàn ở bên phải có một ô có cùng diện tích với ô của $\mathbb{Z}[\sqrt{-5}]$.
:::

::: example ex:idfn-cube-root (Số phía sau $\mathfrak{q}$)
Trong $\mathbb{Z}[\sqrt{-26}]$ ta có $\mathfrak{q}^3 = (1 + \sqrt{-26})$. Vậy $\mathfrak{q}$ có một số lý tưởng $\rho$ với $\rho^3 = 1 + \sqrt{-26}$. Ta lấy $K$ và $\rho$ bên trong $\mathbb{C}$. Cho $\rho'$ là liên hợp phức của $\rho$, với $\rho'^3 = 1 - \sqrt{-26}$. Khi đó $(\rho\rho')^3 = 27$ và $\rho\rho' = \lvert \rho \rvert^2 > 0$, nên $\rho\rho' = 3$. Hai cách phân tích của $27$ đều là các cách gom nhóm của $\rho\rho\rho\rho'\rho'\rho'$, bây giờ với các số. Tổng $\theta = \rho + \rho'$ thỏa mãn
$$ \theta^3 = \rho^3 + \rho'^3 + 3\rho\rho'\theta = 2 + 9\theta . $$ {#eq:idfn-theta}
Nó trở lại trong @sec:idfn-equations.
:::

::: remark rem:idfn-all-ideals (Một trường cho mọi iđêan)
Cho $\operatorname{Cl}(K)$ hữu hạn, và cho $\mathfrak{a}_1, \dots, \mathfrak{a}_h$ là các iđêan của $\mathcal{O}_K$ đại diện cho các lớp. Thêm vào $K$ một số lý tưởng cho mỗi iđêan này. Trong trường $L$ thu được, mọi iđêan của $\mathcal{O}_K$ trở thành iđêan chính, vì $\mathfrak{a} = \lambda\mathfrak{a}_i$ cho $\mathfrak{a}\mathcal{O}_L = \lambda\mathfrak{a}_i\mathcal{O}_L$. Nhưng $\mathcal{O}_L$ có thể có các iđêan mới không có phần tử sinh. Ngoài ra, hai số nguyên bất kỳ của $K$, không cùng bằng $0$, có một ước chung lớn nhất trong $\mathcal{O}_L$, và nó là một tổ hợp của chúng (@exr:idfn-gcd).
:::

::: check chk:idfn-ideal-numbers
1. Tìm một số lý tưởng của iđêan $(2, \sqrt{-6})$ của $\mathbb{Z}[\sqrt{-6}]$.
2. Dùng @eq:idfn-divisible để quyết định $7 + 3\sqrt{-5}$ có thuộc $\mathfrak{p}_2$ hay không. Tìm thương của nó cho $\sqrt 2$ và bình phương của thương đó.
3. Một số lý tưởng của $\mathfrak{a}$ có được xác định bởi $\mathfrak{a}$ và $L$ không?
:::
