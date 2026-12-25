---
title: "Iđêan sai phân của một mở rộng các vành định giá rời rạc"
source: content/T5-local-fields/08-different-discriminant/02-ldif-different.md
source_hash: "0a161d7f"
translator: agent
reviewed_by: ""
---

Cho $L/K$ là một mở rộng hữu hạn tách được của trường đầy đủ $K$. Vết của một phần tử của $\mathcal{O}_L$ nằm trong $\mathcal{O}_K$, vì mọi phần tử liên hợp có cùng định giá (@cor:lext-conjugates). Như trong @eq:ramk-dual, ta tìm mọi phần tử của $L$ có tính chất này theo nghĩa mạnh:
$$ \mathcal{O}_L^\vee = \{x \in L : \operatorname{Tr}_{L/K}(xy) \in \mathcal{O}_K \text{ với mọi } y \in \mathcal{O}_L\} . $$ {#eq:ldif-dual}
Đây là đối ngẫu của $\mathcal{O}_L$ đối với dạng vết. Nó chứa $\mathcal{O}_L$, và nó đóng với phép nhân với các phần tử của $\mathcal{O}_L$. Dạng vết của một mở rộng tách được không suy biến (A7, @lem:intx-trace-form). Do đó các phần tử của đối ngẫu có một mẫu số chung, theo đúng chứng minh của @lem:ramk-dual. Vậy đối ngẫu là một iđêan phân của $\mathcal{O}_L$, và trong một vành định giá rời rạc, điều này có nghĩa là
$$ \mathcal{O}_L^\vee = \Pi^{-d}\mathcal{O}_L \quad \text{với một số nguyên } d \geq 0 . $$ {#eq:ldif-exponent}

::: definition def:ldif-different (Iđêan sai phân và biệt thức)
1. **Iđêan sai phân của một mở rộng** $L/K$ là iđêan $\mathfrak{D}_{L/K} = (\mathcal{O}_L^\vee)^{-1} = \Pi^d\mathcal{O}_L$. Ta ký hiệu số mũ $d$ của nó là $d(L/K)$.
2. Gọi $w_1, \dots, w_n$ là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$. **Biệt thức của một mở rộng** $L/K$ là iđêan $\mathfrak{d}_{L/K}$ của $\mathcal{O}_K$ sinh bởi $\det(\operatorname{Tr}_{L/K}(w_iw_j))$.
:::

::: lean def:ldif-different
:::

Khi đổi cơ sở, định thức được nhân với bình phương của một phần tử khả nghịch của $\mathcal{O}_K$. Vì vậy biệt thức không phụ thuộc vào cơ sở. Thật ra định thức còn xác định một lớp của $K^\times$ modulo bình phương của các phần tử khả nghịch, và lớp này tinh hơn iđêan. Ta chỉ cần iđêan. Iđêan sai phân nằm trong $L$, còn biệt thức nằm trong $K$.

::: example ex:ldif-two-fields (Hai trường bậc hai)
Xét $L = \mathbb{Q}_2(\sqrt3)$. Khi đó $\mathcal{O}_L = \mathbb{Z}_2[\sqrt3]$ theo @ex:lrmg-quadratic-two, và $1, \sqrt3$ là một cơ sở. Ma trận các vết là ma trận chéo với các phần tử $2$ và $6$. Do đó $\mathfrak{d}_{L/\mathbb{Q}_2} = 4\mathbb{Z}_2$. Số $x + y\sqrt3$ thuộc đối ngẫu khi và chỉ khi $2x$ và $6y$ thuộc $\mathbb{Z}_2$. Vậy đối ngẫu là $\frac12\mathcal{O}_L$. Vì $v_L(2) = 2$, ta có $d(L/\mathbb{Q}_2) = 2$.

Xét $L = \mathbb{Q}_2(\sqrt2)$ với cơ sở $1, \sqrt2$. Ma trận các vết có các phần tử $2$ và $4$, nên $\mathfrak{d}_{L/\mathbb{Q}_2} = 8\mathbb{Z}_2$. Bây giờ $x + y\sqrt2$ thuộc đối ngẫu khi và chỉ khi $2x$ và $4y$ thuộc $\mathbb{Z}_2$. Các số $\frac12$ và $\frac14\sqrt2$ có định giá $-2$ và $4 \cdot (-1) + 1 = -3$. Vậy đối ngẫu là $\Pi^{-3}\mathcal{O}_L$, và $d(L/\mathbb{Q}_2) = 3$. @fig:ldif-dual minh họa các mức.
:::

::: figure fig:ldif-dual {fig=t5-ldif-dual width=0.95}
Đối ngẫu của $\mathcal{O}_L$ khi $L = \mathbb{Q}_2(\sqrt2)$. Hàng trên gồm các mức của $v_L$, với một phần tử $2^i$ hoặc $2^i\sqrt2$ ở mỗi mức. Đối ngẫu bắt đầu ở mức $-3$. Mỗi mũi tên đi từ một mức đến định giá của vết lớn nhất trên mức đó, ở hàng dưới. Vết của một phần tử ở mức $\geq -3$ không bao giờ có định giá âm.
:::

Hình này không chỉ cho biết số mũ $d$ mà còn cho biết vết của mọi iđêan. Mệnh đề sau đây chứa sự kiện này và hai sự kiện khác.

::: proposition prop:ldif-rules (Các quy tắc cho iđêan sai phân) {lean="none: thư viện này mới chỉ phát biểu quy tắc cho iđêan sai phân trong một tháp"}
1. Ta có $v_K(\mathfrak{d}_{L/K}) = f \cdot d(L/K)$. Vậy $\mathfrak{d}_{L/K}$ là iđêan sinh bởi chuẩn của các phần tử của $\mathfrak{D}_{L/K}$.
2. Cho $M/L$ là một mở rộng hữu hạn tách được. Khi đó
$$ d(M/K) = d(M/L) + e(M/L)\,d(L/K) , $$ {#eq:ldif-tower}
tức là $\mathfrak{D}_{M/K} = \mathfrak{D}_{M/L} \cdot \mathfrak{D}_{L/K}\mathcal{O}_M$. Đối với biệt thức, ta có
$$ \mathfrak{d}_{M/K} = \mathfrak{d}_{L/K}^{\,[M : L]} \cdot N_{L/K}(\mathfrak{d}_{M/L}) . $$ {#eq:ldif-tower-disc}
3. Với mọi số nguyên $m$, ta có $\operatorname{Tr}_{L/K}(\Pi^m\mathcal{O}_L) = \pi^r\mathcal{O}_K$, trong đó $r = \bigl\lfloor \frac{m + d(L/K)}e \bigr\rfloor$.
:::

::: proof
*Phần 1.* Gọi $w_1, \dots, w_n$ là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$, và $w_1^\vee, \dots, w_n^\vee$ là cơ sở đối ngẫu của $L$ đối với dạng vết. Như trong chứng minh của @thm:ramk-different-norm, các $w_j^\vee$ là một cơ sở của $\mathcal{O}_L^\vee$ trên $\mathcal{O}_K$, và $w_i = \sum_j \operatorname{Tr}(w_iw_j)w_j^\vee$. Vậy ma trận các vết là ma trận của một ánh xạ $K$-tuyến tính $L \to L$ biến $\mathcal{O}_L^\vee$ thành toàn bộ $\mathcal{O}_L$. Phép nhân với $\Pi^d$ cũng là một ánh xạ như vậy. Hai ánh xạ này chỉ khác nhau một tự đẳng cấu của $\mathcal{O}_K$-môđun $\mathcal{O}_L$, và định thức của tự đẳng cấu đó là một phần tử khả nghịch. Do đó $\det(\operatorname{Tr}(w_iw_j))$ có cùng định giá với $N_{L/K}(\Pi^d)$. Định giá này bằng $f \cdot d$ theo phần 3 của @thm:lext-ef.

*Phần 2.* Lấy $x \in M$. Tập $\operatorname{Tr}_{M/L}(x\mathcal{O}_M)$ đóng với phép nhân với các phần tử của $\mathcal{O}_L$. Do đó, theo định nghĩa của đối ngẫu, $\operatorname{Tr}_{L/K}$ biến tập này vào $\mathcal{O}_K$ khi và chỉ khi nó nằm trong $\mathcal{O}_L^\vee = \Pi^{-d(L/K)}\mathcal{O}_L$. Vết của $M/K$ là $\operatorname{Tr}_{L/K} \circ \operatorname{Tr}_{M/L}$. Do đó
$$ x \in \mathcal{O}_M^\vee \text{ đối với } M/K \iff \operatorname{Tr}_{M/L}\bigl( \Pi^{d(L/K)}x\,\mathcal{O}_M \bigr) \subseteq \mathcal{O}_L \iff v_M(\Pi^{d(L/K)}x) \geq -d(M/L) . $$
Vì $v_M(\Pi) = e(M/L)$, điều này có nghĩa là $v_M(x) \geq -d(M/L) - e(M/L)d(L/K)$, và ta được @eq:ldif-tower. Đối với biệt thức, ta nhân hai vế với $f(M/K) = f(M/L)f(L/K)$ và dùng phần 1 cho cả ba mở rộng, với $e(M/L)f(M/L) = [M : L]$.

*Phần 3.* Tập $T = \operatorname{Tr}_{L/K}(\Pi^m\mathcal{O}_L)$ đóng với phép nhân với các phần tử của $\mathcal{O}_K$. Nó khác $0$ vì dạng vết không suy biến, và nó nằm trong một $\pi^r\mathcal{O}_K$ nào đó. Với một số nguyên $r$, ta có $T \subseteq \pi^r\mathcal{O}_K$ khi và chỉ khi $\operatorname{Tr}_{L/K}(\pi^{-r}\Pi^m\mathcal{O}_L) \subseteq \mathcal{O}_K$, tức là khi và chỉ khi $m - er \geq -d(L/K)$. Số $r$ lớn nhất như vậy là $\lfloor \frac{m + d(L/K)}e \rfloor$, và với số $r$ này ta có $T = \pi^r\mathcal{O}_K$.
:::

::: example ex:ldif-traces (Vết của các mức)
Khi $L = \mathbb{Q}_2(\sqrt2)$, ta có $e = 2$ và $d = 3$. Do đó $\operatorname{Tr}(\mathcal{O}_L) = 2\mathbb{Z}_2$, vì $\lfloor \frac32 \rfloor = 1$, và $\operatorname{Tr}(\Pi\mathcal{O}_L) = 4\mathbb{Z}_2$. Quả thật $\operatorname{Tr}(x + y\sqrt2) = 2x$, và $x$ là số chẵn nếu $x + y\sqrt2$ chia hết cho $\sqrt2$.

Khi $L = \mathbb{Q}_2(\sqrt3)$, ta có $d = 2$. Tập các vết của $\mathcal{O}_L$ và tập các vết của $\Pi\mathcal{O}_L$ đều là $2\mathbb{Z}_2$. Phần tử $1 + \sqrt3$ có định giá $1$ và vết $2$.
:::

::: pitfall pit:ldif-inseparable (Mở rộng không tách được không có iđêan sai phân)
Giả thiết $L/K$ tách được là cần thiết. Xét $K = \mathbb{F}_p((t))$ và $L = K(\sqrt[p]t)$. Vết của mọi phần tử của $L$ đều bằng $0$, nên tập trong @eq:ldif-dual là toàn bộ $L$. Tập này không phải là một iđêan phân.

Điều kiện này nói về $L/K$ chứ không nói về $\ell/k$. Một mở rộng của các trường có đặc số $0$ luôn tách được. Nó có iđêan sai phân ngay cả khi $\ell/k$ không tách được. Nhưng khi đó một số công thức trong các mục sau không còn đúng.
:::

::: check chk:ldif-different
1. Tính $\mathfrak{D}_{L/K}$ và $\mathfrak{d}_{L/K}$ khi $L = \mathbb{Q}_2(\sqrt5)$ từ cơ sở $1, \frac{1 + \sqrt5}2$.
2. Đặt $M = \mathbb{Q}_2(\sqrt5, \sqrt3)$. Tìm $d(M/\mathbb{Q}_2)$ từ tháp mở rộng qua $\mathbb{Q}_2(\sqrt5)$. Dùng sự kiện là $\sqrt3 - 1$ vẫn là một phần tử đơn trị hóa của $M$.
3. Có mở rộng $L/K$ nào sao cho $\operatorname{Tr}_{L/K}(\mathcal{O}_L) = \mathcal{O}_K$ và $d(L/K) \geq e$ hay không?
:::
