---
title: "Làm cho các iđêan trở thành iđêan chính"
source: content/T2-algebraic-number-theory/06-class-group/06-fcls-s-integers.md
source_hash: "1c10b444"
translator: agent
reviewed_by: ""
---


Nhóm lớp là hữu hạn, nên chỉ hữu hạn iđêan chịu trách nhiệm cho mọi iđêan không phải là iđêan chính. Trong mục này, ta loại bỏ chúng theo hai cách. Theo cách thứ nhất, ta cho phép hữu hạn iđêan nguyên tố ở mẫu số. Theo cách thứ hai, ta mở rộng trường.

## Hữu hạn iđêan nguyên tố ở mẫu số

::: definition def:fcls-s-integers (Các số S-nguyên)
Cho $S$ là một tập hữu hạn các iđêan nguyên tố khác không của $K$. Một phần tử $\alpha \in K$ là một **số S-nguyên** nếu $\alpha = 0$ hoặc $v_{\mathfrak{p}}(\alpha) \geq 0$ với mọi iđêan nguyên tố khác không $\mathfrak{p} \notin S$. Tập mọi số S-nguyên của $K$ được viết là $\mathcal{O}_{K,S}$.
:::

::: lean def:fcls-s-integers
:::

Tập $\mathcal{O}_{K,S}$ là một vành, vì $v_{\mathfrak{p}}(\alpha\beta) = v_{\mathfrak{p}}(\alpha) + v_{\mathfrak{p}}(\beta)$ và $v_{\mathfrak{p}}(\alpha + \beta) \geq \min(v_{\mathfrak{p}}(\alpha), v_{\mathfrak{p}}(\beta))$. Nó chứa $\mathcal{O}_K$. Tập $S$ có thể rỗng, và khi đó $\mathcal{O}_{K,S} = \mathcal{O}_K$ (@prop:idfn-divides). Với $K = \mathbb{Q}$ và $S = \{(2), (5)\}$, các số S-nguyên là các phân số $a/10^m$, tức là các số thập phân hữu hạn. Mệnh đề tiếp theo nói rằng ví dụ này là điển hình.

::: proposition prop:fcls-s-integers (Vành các số S-nguyên) {lean="none: mô tả vành các số S-nguyên như một địa phương hóa và nhóm lớp của nó cần một lập luận dài mà Mathlib không có"}
Cho $S$ là một tập hữu hạn các iđêan nguyên tố khác không của $K$.

1. Có một $f \in \mathcal{O}_K$ nằm trong các iđêan nguyên tố của $S$ và không nằm trong iđêan nguyên tố nào khác, và $\mathcal{O}_{K,S} = \mathcal{O}_K[1/f]$.
2. Vành $\mathcal{O}_{K,S}$ là một miền Dedekind. Các iđêan nguyên tố khác không của nó là các iđêan $\mathfrak{p}\mathcal{O}_{K,S}$ với $\mathfrak{p} \notin S$. Với $\mathfrak{p} \in S$ ta có $\mathfrak{p}\mathcal{O}_{K,S} = \mathcal{O}_{K,S}$.
3. Nếu các lớp của các iđêan nguyên tố trong $S$ sinh ra $\operatorname{Cl}(K)$, thì $\mathcal{O}_{K,S}$ là một miền iđêan chính.
:::

::: proof
1. Cho $h = h_K$. Với $\mathfrak{p} \in S$, iđêan $\mathfrak{p}^h$ là iđêan chính, chẳng hạn $\mathfrak{p}^h = (\pi_{\mathfrak{p}})$. Cho $f$ là tích của các số $\pi_{\mathfrak{p}}$ này, với $f = 1$ khi $S$ rỗng. Khi đó $v_{\mathfrak{p}}(f) = h$ với $\mathfrak{p} \in S$ và $v_{\mathfrak{q}}(f) = 0$ với $\mathfrak{q} \notin S$. Vậy các phần tử $a/f^m$ với $a \in \mathcal{O}_K$ là các số S-nguyên. Ngược lại, cho $\alpha \neq 0$ là một số S-nguyên. Chọn $m \geq 0$ với $mh + v_{\mathfrak{p}}(\alpha) \geq 0$ cho hữu hạn các $\mathfrak{p} \in S$. Khi đó $f^m\alpha$ không có định giá âm nào, nên nó nằm trong $\mathcal{O}_K$, và $\alpha \in \mathcal{O}_K[1/f]$.

2. Vậy $\mathcal{O}_{K,S}$ là địa phương hóa của $\mathcal{O}_K$ tại phần tử $f$ (@def:lclz-away). Nó là vành Noether (@prop:lclz-noetherian). Nó đóng nguyên trong $K$, vì $\mathcal{O}_K$ đóng nguyên, và địa phương hóa bảo toàn bao đóng nguyên (@prop:intx-normal-local). Theo @thm:lclz-prime-correspondence, các iđêan nguyên tố của nó là các mở rộng của các iđêan nguyên tố của $\mathcal{O}_K$ không chứa $f$, và các bao hàm được giữ nguyên. Vậy các iđêan nguyên tố khác không của nó là các $\mathfrak{p}\mathcal{O}_{K,S}$ với $\mathfrak{p} \notin S$, và mỗi iđêan trong số đó là tối đại. Một miền nguyên Noether đóng nguyên có số chiều nhiều nhất là $1$ là một miền Dedekind. Nếu $\mathfrak{p} \in S$, thì $\mathfrak{p}$ chứa phần tử khả nghịch $f$ của $\mathcal{O}_{K,S}$, nên nó sinh ra cả vành.

3. Cho $J$ là một iđêan khác không của $\mathcal{O}_{K,S}$. Khi đó $J = \mathfrak{a}\mathcal{O}_{K,S}$ với iđêan $\mathfrak{a} = J \cap \mathcal{O}_K$ (@lem:lclz-ideals). Theo giả thiết, $[\mathfrak{a}]$ là một tích các lũy thừa của các lớp $[\mathfrak{p}]$ với $\mathfrak{p} \in S$. Vậy $\mathfrak{a} = \alpha\prod_{\mathfrak{p} \in S}\mathfrak{p}^{k_{\mathfrak{p}}}$ với $\alpha \in K^\times$ và các số nguyên $k_{\mathfrak{p}}$. Ta mở rộng cả hai vế lên $\mathcal{O}_{K,S}$. Mỗi thừa số $\mathfrak{p}$ trở thành cả vành theo phần 2, nên $J = \alpha\mathcal{O}_{K,S}$.
:::

Theo @prop:fcls-generators, tập các iđêan nguyên tố có chuẩn nhiều nhất là $M_K$ luôn đủ lớn cho phần 3. Thường thì một tập nhỏ hơn là đủ, vì ta chỉ cần các phần tử sinh.

::: example ex:fcls-half (Vành $\mathbb{Z}[\sqrt{-5}, \frac12]$)
Nhóm lớp của $\mathbb{Q}(\sqrt{-5})$ được sinh bởi lớp của $\mathfrak{p}_2$. Vậy với $S = \{\mathfrak{p}_2\}$, vành $\mathcal{O}_{K,S} = \mathbb{Z}[\sqrt{-5}, \frac12]$ là một miền iđêan chính. Ở đây $\mathfrak{p}_2^2 = (2)$, nên ta có thể lấy $f = 2$. Hai cách phân tích của $6$ trở thành một. Trong vành này, $2$ là phần tử khả nghịch, và
$$ 3 = \tfrac12(1 + \sqrt{-5})(1 - \sqrt{-5}) . $$
Vậy $3$ là một phần tử khả nghịch nhân với hai phần tử nguyên tố, và $1 + \sqrt{-5}$ sinh ra mở rộng của $\mathfrak{p}_3$.
:::

Cái giá là một nhóm lớn hơn các phần tử khả nghịch: giờ đây $2$ là phần tử khả nghịch. Chương 7 chứng tỏ rằng các phần tử khả nghịch của $\mathcal{O}_{K,S}$ tạo thành một nhóm hữu hạn sinh. Điều này làm cho vành $\mathcal{O}_{K,S}$ có ích trong các lập luận xuống thang, như mục cuối của chương này giải thích cho bạn đọc của T4.

## Một trường lớn hơn

Cách thứ hai giữ nguyên các mẫu số và mở rộng trường. Theo @thm:idfn-ideal-numbers, một iđêan riêng lẻ trở thành iđêan chính trong một mở rộng thích hợp, phụ thuộc vào iđêan đó. Giờ ta đã có tính hữu hạn, một mở rộng dùng được cho tất cả.

::: corollary cor:fcls-all-principal (Mọi iđêan của $K$ trở thành iđêan chính) {lean="none: chứng minh dùng định lý rằng các iđêan trở thành iđêan chính trong một trường lớn hơn, mà Mathlib không có"}
Cho $K$ là một trường số. Có một mở rộng $L$ của $K$ với $[L : K] \leq h_K$ sao cho $\mathfrak{a}\mathcal{O}_L$ là iđêan chính với mọi iđêan $\mathfrak{a}$ của $\mathcal{O}_K$.
:::

Chứng minh là @exr:fcls-all-principal. Nó thêm vào một căn cho mỗi nhân tử cyclic của $\operatorname{Cl}(K)$, và nó dùng việc chính iđêan $\mathfrak{a}\mathcal{O}_L$, chứ không chỉ một lũy thừa của nó, có một phần tử sinh. Hệ quả này nói về các iđêan đến từ $K$. Nó không nói rằng $h_L = 1$, vì $\mathcal{O}_L$ có thể có các iđêan mới.

::: example ex:fcls-hilbert (Hai mở rộng của $\mathbb{Q}(\sqrt{-5})$)
Cho $K = \mathbb{Q}(\sqrt{-5})$. Mọi iđêan của $\mathcal{O}_K$ là $(\alpha)$ hoặc $\alpha\mathfrak{p}_2$ với $\alpha \in K$, nên ta cần một mở rộng trong đó $\mathfrak{p}_2 = (2, 1 + \sqrt{-5})$ trở thành iđêan chính. Trường $K(\sqrt 2)$ là một mở rộng như vậy (@ex:idfn-sqrt-2). Trường $L = K(i)$ là một mở rộng khác. Thật vậy $(1 + i)^2 = 2i$, và $i$ là một phần tử khả nghịch của $\mathcal{O}_L$, nên
$$ (\mathfrak{p}_2\mathcal{O}_L)^2 = 2\mathcal{O}_L = ((1 + i)\mathcal{O}_L)^2 . $$
Các iđêan của $\mathcal{O}_L$ có phân tích duy nhất, nên $\mathfrak{p}_2\mathcal{O}_L = (1 + i)\mathcal{O}_L$. Từ $\mathfrak{p}_2\mathfrak{p}_3 = (1 + \sqrt{-5})$ ta được phần tử sinh
$$ \frac{1 + \sqrt{-5}}{1 + i} = \frac{1 + \sqrt5}{2} + \frac{\sqrt5 - 1}{2}\,i $$
của $\mathfrak{p}_3\mathcal{O}_L$. Nó là một số nguyên của $L$, như vế phải cho thấy (@ex:nrmd-i-sqrt5).
:::

Hai trường này khác nhau ở một điểm quan trọng. Không iđêan nguyên tố nào của $K$ phân nhánh trong $K(i)$ (@exr:ramk-unramified). Nhưng $2$ phân nhánh trong mỗi trường con trong ba trường con bậc hai $\mathbb{Q}(\sqrt2)$, $\mathbb{Q}(\sqrt{-5})$ và $\mathbb{Q}(\sqrt{-10})$ của $K(\sqrt2)$. Vậy chỉ số phân nhánh trên $2$ là $4$ trong $K(\sqrt2)$ và chỉ là $2$ trong $K$, và $\mathfrak{p}_2$ phân nhánh trong $K(\sqrt 2)$. Tập T6 chứng minh rằng mọi trường số $K$ có một mở rộng không phân nhánh lớn nhất $H$ với nhóm Galois abel, trong đó không phân nhánh còn có nghĩa là các phép nhúng thực của $K$ vẫn là thực. Bậc của nó đúng bằng $h_K$, nhóm Galois của nó đẳng cấu với $\operatorname{Cl}(K)$, và mọi iđêan của $K$ trở thành iđêan chính trong nó. Nó được gọi là *trường các lớp Hilbert* của $K$. Chúng tôi phát biểu điều này mà không chứng minh và không dùng nó. Với $\mathbb{Q}(\sqrt{-5})$, nó là trường $K(i)$ của ví dụ, vì mở rộng này không phân nhánh, có bậc $2 = h_K$ và $K$ không có phép nhúng thực nào.

::: check chk:fcls-s-integers
1. Với $K = \mathbb{Q}$ và $S = \{(2), (3)\}$, mô tả $\mathcal{O}_{K,S}$ và các phần tử khả nghịch của nó.
2. Tìm một tập $S$ có một phần tử sao cho $\mathcal{O}_{K,S}$ là một miền iđêan chính, với $K = \mathbb{Q}(\sqrt{-14})$. Tập $S = \{\mathfrak{p}_2\}$ có dùng được không?
3. Trong $\mathbb{Z}[\sqrt{-5}, \frac13]$, mọi iđêan có phải là iđêan chính không?
:::
