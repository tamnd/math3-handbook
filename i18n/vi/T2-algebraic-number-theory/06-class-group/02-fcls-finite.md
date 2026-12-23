---
title: "Nhóm lớp là hữu hạn"
source: content/T2-algebraic-number-theory/06-class-group/02-fcls-finite.md
source_hash: "c33c2191"
translator: agent
reviewed_by: ""
---


Chương 5 tìm được một phần tử nhỏ trong mỗi iđêan: mọi iđêan khác không $\mathfrak{a}$ của $\mathcal{O}_K$ chứa một $\alpha \neq 0$ với $\lvert\operatorname{N}(\alpha)\rvert \leq M_K\operatorname{N}\mathfrak{a}$ (@thm:geon-small-element). Ở đây $K$ là một trường số bậc $n$ với $r_2$ cặp phép nhúng phức, và
$$ M_K = \Bigl( \frac4\pi \Bigr)^{r_2}\frac{n!}{n^n}\sqrt{\lvert d_K \rvert} $$
là cận Minkowski của nó (@eq:geon-mk). Trong mục này, ta biến phần tử nhỏ đó thành một iđêan nhỏ trong mỗi lớp.

## Các iđêan nhỏ trong mỗi lớp

Phần tử $\alpha$ của $\mathfrak{a}$ cho một iđêan thứ hai. Vì $(\alpha) \subseteq \mathfrak{a}$, iđêan $\mathfrak{a}$ chia hết $(\alpha)$ (@prop:idfn-divides), nên $(\alpha) = \mathfrak{a}\mathfrak{c}$ với một iđêan $\mathfrak{c}$ của $\mathcal{O}_K$. Chuẩn có tính nhân (@thm:idfn-norm-multiplicative), và chuẩn của $(\alpha)$ là $\lvert\operatorname{N}(\alpha)\rvert$ (@prop:idfn-norm-principal). Vậy
$$ \operatorname{N}\mathfrak{c} = \frac{\lvert\operatorname{N}(\alpha)\rvert}{\operatorname{N}\mathfrak{a}} \leq M_K . $$
Iđêan mới $\mathfrak{c}$ là nhỏ, nhưng nó nằm trong lớp $[\mathfrak{c}] = [\mathfrak{a}]^{-1}$, không phải trong lớp của $\mathfrak{a}$. Vậy để tìm một iđêan nhỏ trong một lớp $c$ cho trước, ta áp dụng định lý cho một iđêan của lớp nghịch đảo $c^{-1}$.

::: theorem thm:fcls-finite (Nhóm lớp là hữu hạn)
Cho $K$ là một trường số. Mỗi lớp của $\operatorname{Cl}(K)$ chứa một iđêan $\mathfrak{c}$ của $\mathcal{O}_K$ với $\operatorname{N}\mathfrak{c} \leq M_K$. Vậy $\operatorname{Cl}(K)$ là một nhóm hữu hạn.
:::

::: proof
Cho $c$ là một lớp. Mỗi lớp chứa một iđêan của $\mathcal{O}_K$, vì $m\mathfrak{b} \subseteq \mathcal{O}_K$ với một iđêan phân $\mathfrak{b}$ và một số nguyên dương $m$ thích hợp. Chọn một iđêan như vậy, $\mathfrak{a}$, trong lớp $c^{-1}$. Theo @thm:geon-small-element, có một $\alpha \neq 0$ trong $\mathfrak{a}$ với $\lvert\operatorname{N}(\alpha)\rvert \leq M_K\operatorname{N}\mathfrak{a}$. Như trên, $(\alpha) = \mathfrak{a}\mathfrak{c}$ với một iđêan $\mathfrak{c}$ của $\mathcal{O}_K$ và $\operatorname{N}\mathfrak{c} \leq M_K$. Trong $\operatorname{Cl}(K)$, lớp của $(\alpha)$ là $1$, nên $[\mathfrak{c}] = [\mathfrak{a}]^{-1} = c$.

Vậy mỗi lớp chứa một trong các iđêan có chuẩn nhiều nhất là $M_K$. Chỉ có hữu hạn iđêan như vậy (@prop:idfn-finite), và mỗi iđêan trong số đó nằm trong đúng một lớp. Vậy chỉ có hữu hạn lớp.
:::

::: lean thm:fcls-finite
:::

Kết quả này là **tính hữu hạn của nhóm lớp**. Nó giữ lời hứa của Chương 3, nơi chỉ chứng minh điều này cho các trường bậc hai ảo (@prop:idfn-class-bound). Chứng minh còn cho một cách tính. Các iđêan có chuẩn nhiều nhất là $M_K$ tạo thành một danh sách hữu hạn, và mỗi lớp có một phần tử trong danh sách. Điều mà định lý không nói là những iđêan nào của danh sách nằm trong cùng một lớp. Đó là công việc của hai mục tiếp theo.

::: definition def:fcls-class-number (Số lớp)
Cấp của $\operatorname{Cl}(K)$ là **số lớp** của $K$, ký hiệu $h_K$.
:::

::: lean def:fcls-class-number
:::

Vậy $h_K = 1$ khi và chỉ khi mọi iđêan của $\mathcal{O}_K$ là iđêan chính, và khi đó $\mathcal{O}_K$ có tính phân tích duy nhất (@prop:dede-class-trivial). Với một trường bậc hai thực, $h_K$ là cấp của nhóm lớp của Chương 3, không phải cấp của nhóm lớp hẹp của Chương 8.

## Các hệ quả đầu tiên

Cấp của một phần tử của một nhóm hữu hạn chia hết cấp của nhóm. Vậy $\mathfrak{a}^{h_K}$ là iđêan chính với mọi iđêan phân khác không $\mathfrak{a}$. Cùng với @lem:idfn-power-principal, ta được quy tắc mà Chương 3 đã dùng cho từng trường riêng lẻ: nếu $\mathfrak{a}^m$ là iđêan chính và $m$ nguyên tố cùng nhau với $h_K$, thì $\mathfrak{a}$ là iđêan chính. @sec:fcls-equations áp dụng nó với $m = 3$.

Một trường có $M_K < 2$ thì có $h_K = 1$. Thật vậy, iđêan duy nhất có chuẩn $1$ là $\mathcal{O}_K$, nên mỗi lớp chứa $\mathcal{O}_K$, và chỉ có một lớp. Điều này giải quyết tám trường bậc hai. Sáu trường trong số đó có ngay ở đây, còn $\mathbb{Q}(\sqrt{-7})$ và $\mathbb{Q}(\sqrt{13})$ được để lại cho bạn đọc, trong một bài tập và trong phần tự kiểm tra. Các trường thực $\mathbb{Q}(\sqrt2)$, $\mathbb{Q}(\sqrt3)$ và $\mathbb{Q}(\sqrt5)$ có $r_2 = 0$ và các cận $\frac12\sqrt{d_K}$:
$$ \tfrac12\sqrt8 = 1.414\ldots, \qquad \tfrac12\sqrt{12} = 1.732\ldots, \qquad \tfrac12\sqrt5 = 1.118\ldots . $$
Các trường ảo $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt{-2})$ và $\mathbb{Q}(\sqrt{-3})$ có $r_2 = 1$ và các cận $\frac2\pi\sqrt{\lvert d_K\rvert}$, tức là $1.273\ldots$, $1.800\ldots$ và $1.102\ldots$. Vậy cả sáu vành các số nguyên đều là miền iđêan chính, và chúng có tính phân tích duy nhất. Với $\mathbb{Z}[i]$ và $\mathbb{Z}[\sqrt{-2}]$, lý thuyết của T1 đã chứng minh điều này bằng một phép chia có dư.

::: example ex:fcls-minus-5 (Trường $\mathbb{Q}(\sqrt{-5})$ một lần nữa)
Ở đây $d_K = -20$ và $M_K = \frac2\pi\sqrt{20} = 2.847\ldots$. Các iđêan có chuẩn nhiều nhất là $2$ là $\mathcal{O}_K$ và các iđêan có chuẩn $2$. Vì $2$ phân nhánh, $(2) = \mathfrak{p}_2^2$ với $\mathfrak{p}_2 = (2, 1 + \sqrt{-5})$, và $\mathfrak{p}_2$ là iđêan duy nhất có chuẩn $2$. Vậy $h_K \leq 2$. Một phần tử $a + b\sqrt{-5}$ có chuẩn $2$ sẽ giải $a^2 + 5b^2 = 2$, một phương trình không có nghiệm nguyên. Vậy $\mathfrak{p}_2$ không phải là iđêan chính, và $h_K = 2$. Điều này khớp với A7 (@prop:dede-class-z-sqrt-5), nơi chứng minh nó tốn nhiều công hơn.
:::

Cận của @prop:idfn-class-bound cho các trường bậc hai ảo là $\sqrt{\lvert d_K\rvert/3} = 0.577\ldots\sqrt{\lvert d_K\rvert}$. Nó nhỏ hơn $M_K = 0.636\ldots\sqrt{\lvert d_K\rvert}$, vì vectơ ngắn nhất của một dàn phẳng là một công cụ sắc hơn một vật lồi. Khi tính toán, cận nhỏ hơn thì tốt hơn. Điểm chính của @thm:fcls-finite là nó đúng với mọi bậc.

## Cận này lớn đến đâu?

Với bậc $n$ và ký số cố định, $M_K$ là một hằng số nhân với $\sqrt{\lvert d_K\rvert}$. Hằng số $\frac{n!}{n^n}(\frac4\pi)^{r_2}$ giảm nhanh: với $n = 2, 3, 4, 6$ và một trường hoàn toàn phức (hoặc $r_2 = 1$ khi $n = 3$), nó là $0.637$, $0.283$, $0.152$ và $0.032$. Nhưng biệt thức tăng nhanh hơn. Với trường chia đường tròn $\mathbb{Q}(\zeta_7)$ có bậc $6$, $\lvert d_K \rvert = 7^5$ và $M_K = 4.13$. Với $\mathbb{Q}(\zeta_{11})$ có bậc $10$, $\lvert d_K \rvert = 11^9$ và $M_K = 58.96$. Với $\mathbb{Q}(\zeta_{23})$ có bậc $22$, cận vào khoảng $9.3 \cdot 10^6$, và Chương 9 tìm được một lớp có cấp $3$ ở đó bằng cách khác. Vậy cận này là một công cụ cho các trường nhỏ. Số các iđêan không vượt quá nó chỉ là một cận trên của $h_K$, và thường là một cận yếu.

::: check chk:fcls-finite
1. Tính $M_K$ với $\mathbb{Q}(\sqrt{-11})$ và với $\mathbb{Q}(\sqrt{13})$, rồi suy ra rằng cả hai số lớp là $1$.
2. Trong chứng minh, lớp nào chứa iđêan nhỏ $\mathfrak{c}$ nếu ta áp dụng @thm:geon-small-element cho một iđêan của chính lớp $c$? Vì sao lập luận vẫn chứng tỏ rằng mỗi lớp có một iđêan nhỏ?
3. Cho $h_K = 4$, và cho $\mathfrak{a}^6$ là iđêan chính. Các cấp có thể có của $[\mathfrak{a}]$ là gì?
:::
