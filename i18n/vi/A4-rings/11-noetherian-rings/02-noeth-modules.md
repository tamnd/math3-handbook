---
title: Môđun Noether
source: content/A4-rings/11-noetherian-rings/02-noeth-modules.md
source_hash: "74147113"
translator: agent
reviewed_by: ""
---

## Môđun con, thương và mở rộng

Điều kiện dây chuyền truyền xuống môđun con và môđun thương, và nó truyền ngược lại từ chúng.

::: proposition prop:noeth-module-extension (Môđun con, thương và mở rộng)
Cho $N$ là một môđun con của một $R$-môđun $M$. Khi đó $M$ là môđun Noether khi và chỉ khi $N$ và $M/N$ là môđun Noether.
:::

::: proof
Giả sử $M$ là môđun Noether. Một dây chuyền các môđun con của $N$ là một dây chuyền các môđun con của $M$, nên nó dừng. Theo định lý tương ứng (@thm:modh-isomorphism-theorems), các môđun con của $M/N$ là các thương $L/N$ với các môđun con $L \supseteq N$ của $M$, và phép tương ứng giữ nguyên quan hệ bao hàm. Vậy một dây chuyền các môđun con của $M/N$ đến từ một dây chuyền các môđun con của $M$, và nó dừng.

Giả sử $N$ và $M/N$ là môđun Noether, và cho $L_1 \subseteq L_2 \subseteq \cdots$ là một dây chuyền các môđun con của $M$. Các dây chuyền $L_k \cap N$ trong $N$ và $(L_k + N)/N$ trong $M/N$ dừng, nên có một $n$ sao cho với $m \geq n$
$$ L_m \cap N = L_n \cap N \quad \text{và} \quad L_m + N = L_n + N . $$
Ta chứng minh $L_m = L_n$. Cho $x \in L_m$. Vì $x \in L_m + N = L_n + N$, ta có thể viết $x = y + z$ với $y \in L_n$ và $z \in N$. Khi đó $z = x - y$ nằm trong $L_m$, vì $L_n \subseteq L_m$. Vậy $z \in L_m \cap N = L_n \cap N$, và $x = y + z \in L_n$. Vậy $L_m = L_n$ với $m \geq n$.
:::

::: lean prop:noeth-module-extension
:::

Bước cuối chứng minh một sự kiện nhỏ mà ta sẽ dùng lại: nếu $L \subseteq L'$ là các môđun con có cùng giao với $N$ và cùng tổng với $N$, thì $L = L'$.

::: corollary cor:noeth-direct-sum (Tổng trực tiếp hữu hạn)
Một tổng trực tiếp $M_1 \oplus \dots \oplus M_n$ các môđun Noether là môđun Noether. Nếu $R$ là một vành Noether, thì $R^n$ là một môđun Noether.
:::

::: proof
Với $n = 2$, môđun $M_1$ là một môđun con của $M_1 \oplus M_2$ với thương $M_2$, và áp dụng @prop:noeth-module-extension. Quy nạp theo $n$ làm nốt phần còn lại.
:::

::: lean cor:noeth-direct-sum
:::

::: proposition prop:noeth-fg-module (Môđun hữu hạn sinh trên một vành Noether)
Cho $R$ là một vành Noether. Mọi $R$-môđun hữu hạn sinh đều là môđun Noether. Vậy mọi môđun con của một $R$-môđun hữu hạn sinh đều hữu hạn sinh.
:::

::: proof
Nếu $M$ được sinh bởi $n$ phần tử, thì $M$ là một thương của $R^n$ (@prop:modh-quotient-of-free). Môđun $R^n$ là môđun Noether theo @cor:noeth-direct-sum, và thương $M$ của nó là môđun Noether theo @prop:noeth-module-extension.
:::

::: lean prop:noeth-fg-module
:::

Do đó, trên một vành Noether, mọi môđun hữu hạn sinh có một trình bày bởi một ma trận có hữu hạn cột, theo nghĩa của @def:modh-presentation. Môđun các quan hệ là một môđun con của $R^n$, và nó hữu hạn sinh. Trên $\mathbb{Z}$, đây là sự kiện mà Chương 9 dùng. @exr:modh-not-finitely-generated của Chương 8 chỉ ra một vành mà ở đó điều này sai.

::: example ex:noeth-q-not-noetherian (Các môđun không Noether)
$\mathbb{Z}$-môđun $\mathbb{Q}$ không phải là môđun Noether. Dây chuyền
$$ \mathbb{Z} \subsetneq \tfrac12 \mathbb{Z} \subsetneq \tfrac14 \mathbb{Z} \subsetneq \tfrac18 \mathbb{Z} \subsetneq \cdots $$
không bao giờ dừng. Vậy một môđun trên một vành Noether không nhất thiết là môđun Noether; @prop:noeth-fg-module cần tính hữu hạn sinh. Vì $\mathbb{Z}$ là một môđun con Noether và thương $\mathbb{Q}/\mathbb{Z}$ chứa dây chuyền các ảnh, nên $\mathbb{Q}/\mathbb{Z}$ cũng không phải là môđun Noether.
:::

## Vành thương

::: proposition prop:noeth-quotient (Thương của một vành Noether)
Cho $R$ là một vành Noether và $I$ là một iđêan. Khi đó $R/I$ là một vành Noether. Nếu $\varphi: R \to S$ là một đồng cấu vành toàn ánh, thì $S$ là vành Noether.
:::

::: proof
Theo định lý tương ứng cho vành (@thm:rquo-correspondence), các iđêan của $R/I$ là các $J/I$ với các iđêan $J \supseteq I$ của $R$, và phép tương ứng giữ nguyên quan hệ bao hàm. Một dây chuyền các iđêan của $R/I$ đến từ một dây chuyền các iđêan của $R$, và dây chuyền này dừng. Với phần thứ hai, $S \cong R/\ker\varphi$ theo định lý đẳng cấu thứ nhất (@thm:rquo-first-isomorphism).
:::

::: lean prop:noeth-quotient
:::

Các iđêan của $R/I$ là các $R$-môđun con của $R/I$, nên mệnh đề này cũng là trường hợp $M = R$, $N = I$ của @prop:noeth-module-extension.

Một vành là môđun hữu hạn sinh trên một vành con Noether thì là vành Noether. Thật vậy, cho $R \subseteq S$ là các vành, với $R$ là vành Noether và $S$ hữu hạn sinh như một $R$-môđun. Mọi iđêan của $S$ là một $R$-môđun con của $S$. Theo @prop:noeth-fg-module, nó hữu hạn sinh như một $R$-môđun, nên nó hữu hạn sinh như một iđêan của $S$.

::: example ex:noeth-quadratic (Vành số nguyên bậc hai)
Vành $\mathbb{Z}[\sqrt{-5}] = \{ a + b\sqrt{-5} : a, b \in \mathbb{Z} \}$ được sinh như một $\mathbb{Z}$-môđun bởi $1$ và $\sqrt{-5}$. Vậy nó là vành Noether, và mọi iđêan được sinh bởi không quá hai phần tử: một iđêan là một nhóm con của $\mathbb{Z}^2$, và một nhóm con như vậy là tự do với hạng không quá $2$ (A3, @thm:fab-subgroup-free). Cùng lập luận đó dùng được cho mọi vành số nguyên bậc hai của Chương 3. Chẳng hạn, iđêan $(2, 1 + \sqrt{-5})$ không chính, nhưng nó có hai phần tử sinh.
:::

::: check chk:noeth-modules
1. Chứng minh rằng $\mathbb{Z}/4 \oplus \mathbb{Z}$ là một $\mathbb{Z}$-môđun Noether.
2. $\mathbb{Z}$-môđun $\mathbb{Z}[\tfrac12] = \{ a/2^k : a \in \mathbb{Z},\ k \geq 0 \}$ có phải là môđun Noether không? Vành $\mathbb{Z}[\tfrac12]$ có phải là vành Noether không? Gợi ý cho vành: một iđêan $J$ của $\mathbb{Z}[\tfrac12]$ được sinh bởi $J \cap \mathbb{Z}$.
3. Cho $R$ là vành Noether. Vì sao $R[x]/(x^3)$ là một vành Noether, mà không cần định lý của Hilbert?
:::
