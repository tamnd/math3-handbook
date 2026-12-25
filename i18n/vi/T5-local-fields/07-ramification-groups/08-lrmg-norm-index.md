---
title: "Chỉ số của nhóm chuẩn"
source: content/T5-local-fields/07-ramification-groups/08-lrmg-norm-index.md
source_hash: "b3a7b219"
translator: agent
reviewed_by: ""
---

Cho $L/K$ là một mở rộng hữu hạn của các trường địa phương. Các chuẩn của các phần tử của $L^\times$ lập thành một nhóm con $N_{L/K}(L^\times)$ của $K^\times$, gọi là nhóm chuẩn. Nhóm này lớn đến đâu? Với một mở rộng không phân nhánh bậc $n$, chỉ số là $n$ (@prop:lunr-norm-units). Chứng minh của điều đó đi qua từng mức của nhóm các phần tử khả nghịch. Bây giờ ta làm như vậy với mọi mở rộng cyclic có bậc nguyên tố.

::: theorem thm:lrmg-norm-index (Chỉ số chuẩn khi bậc là số nguyên tố) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $L/K$ là một mở rộng Galois của các trường địa phương có bậc nguyên tố $r$. Khi đó
$$ [K^\times : N_{L/K}(L^\times)] = r . $$ {#eq:lrmg-norm-index}
Nếu $L/K$ phân nhánh hoàn toàn với điểm nhảy $t \geq 0$ thì $N_{L/K}(L^\times)$ chứa $U_K^{(t + 1)}$ và không chứa $U_K^{(t)}$.
:::

Ta có $e f = r$, nên $L/K$ là không phân nhánh hoặc phân nhánh hoàn toàn. Trường hợp thứ nhất đã xong. Trong trường hợp thứ hai, ta có $\ell = k$, và trường này có $q$ phần tử. Ta ký hiệu $N$ và $\operatorname{Tr}$ là chuẩn và vết của $L/K$. Vì $L = K(\Pi)$ phân nhánh hoàn toàn, $\pi = N(\Pi)$ là một phần tử đơn trị hóa của $K$. Mỗi phần tử của $K^\times$ có dạng $\pi^mu$ với $u$ là một phần tử khả nghịch, và mỗi phần tử của $L^\times$ có dạng $\Pi^mw$ với $w$ là một phần tử khả nghịch. Do đó
$$ [K^\times : N(L^\times)] = [U_K : N(U_L)] . $$ {#eq:lrmg-units-index}

*Trường hợp phân nhánh hiền.* Giả sử $r$ khác đặc số thặng dư $p$. Khi đó $G_1 = 1$, nên $t = 0$, và $r$ là ước của $q - 1$ theo @cor:lrmg-structure. Một phần tử khả nghịch $w$ của $L$ thỏa mãn $\sigma(w) \equiv w \pmod \Pi$ với mọi $\sigma$, nên $N(w) \equiv w^r$. Do đó lớp của $N(w)$ trong $k^\times$ là một lũy thừa bậc $r$. Ngược lại, cho $u$ là một phần tử khả nghịch của $K$ có lớp là một lũy thừa bậc $r$. Đa thức $x^r - \bar u$ có một nghiệm đơn trong $k$, nên $u = y^r$ với $y \in U_K$ theo @prop:lhen-newton. Do đó $u = N(y)$. Vậy $N(U_L)$ là nghịch ảnh của $k^{\times r}$. Nhóm $k^\times$ là nhóm cyclic cấp $q - 1$, nên $k^{\times r}$ có chỉ số $r$. Từ đó suy ra định lý trong trường hợp phân nhánh hiền, vì $N(U_L)$ chứa $U_K^{(1)}$ và không chứa $U_K$.

## Vết của các lũy thừa của $\Pi$

Bây giờ xét $r = p$. Nhóm $G$ là một $p$-nhóm, nên $G = G_1$ và $t \geq 1$. Mọi $\sigma \neq 1$ đều có $i_G(\sigma) = t + 1$. Ta cần biết vết lớn đến đâu.

::: lemma lem:lrmg-trace (Vết của $\Pi^m\mathcal{O}_L$) {lean="none: chứng minh cần iđêan sai phân của một mở rộng phân nhánh hoàn toàn bậc p, mà thư viện này chưa phát biểu"}
Với $m \geq 0$, ta có $\operatorname{Tr}(\Pi^m\mathcal{O}_L) = \pi^{s(m)}\mathcal{O}_K$, trong đó
$$ s(m) = \Bigl\lfloor \frac{m + (p - 1)(t + 1)}p \Bigr\rfloor = t + \Bigl\lceil \frac{m - t}p \Bigr\rceil . $$ {#eq:lrmg-trace}
:::

::: proof
Gọi $g(x)$ là đa thức tối tiểu của $\Pi$ trên $K$. Khi đó $g'(\Pi) = \prod_{\sigma \neq 1}(\Pi - \sigma(\Pi))$ có định giá $d = (p - 1)(t + 1)$. Công thức Euler @eq:ramk-euler được suy ra từ phép phân tích $\frac1{g(x)}$ thành các phân thức đơn giản, nên nó cũng đúng trên $K$: vết của $\frac{\Pi^j}{g'(\Pi)}$ là $0$ với $0 \leq j \leq p - 2$ và là $1$ với $j = p - 1$. Cũng phép phân tích đó tại $x = 0$ cho
$$ \operatorname{Tr}\Bigl( \frac1{\Pi\,g'(\Pi)} \Bigr) = -\frac1{g(0)} , $$ {#eq:lrmg-euler-zero}
là một phần tử có định giá $-1$. Các lũy thừa $\Pi^j$ với $0 \leq j < p$ là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$. Do đó
$$ \operatorname{Tr}\bigl( g'(\Pi)^{-1}\mathcal{O}_L \bigr) = \mathcal{O}_K , \qquad \operatorname{Tr}\bigl( \Pi^{-1}g'(\Pi)^{-1}\mathcal{O}_L \bigr) \not\subseteq \mathcal{O}_K . $$

Đặt $s = \lfloor \frac{m + d}p \rfloor$. Khi đó $\Pi^m\mathcal{O}_L = \Pi^{m + d}g'(\Pi)^{-1}\mathcal{O}_L$ được chứa trong $\pi^sg'(\Pi)^{-1}\mathcal{O}_L$, nên vết của nó nằm trong $\pi^s\mathcal{O}_K$. Mặt khác, $m + d \leq p(s + 1) - 1$. Do đó $\Pi^m\mathcal{O}_L$ chứa $\pi^{s + 1}\Pi^{-1}g'(\Pi)^{-1}\mathcal{O}_L$, và vết của nó không nằm trong $\pi^{s + 1}\mathcal{O}_K$. Vết này là một $\mathcal{O}_K$-môđun con của $K$, nên nó là $\pi^s\mathcal{O}_K$. Dạng thứ hai của $s(m)$ được suy ra từ đẳng thức $\lfloor \frac{x + p - 1}p \rfloor = \lceil \frac xp \rceil$, đúng với mọi số nguyên $x$.
:::

Các giá trị ta cần là $s(m) > m$ với $m < t$, tiếp theo là $s(t) = t$, và $s(t + p(m - t)) = m$ với $m \geq t$.

## Chuẩn trên từng mức

Đặt $\psi = \psi_{L/K}$. Hàm $\varphi_{L/K}$ có hệ số góc $1$ cho đến $t$, và sau đó có hệ số góc $\frac1p$. Do đó với các số nguyên $m$, ta có
$$ \psi(m) = m \quad (0 \leq m \leq t) , \qquad \psi(m) = t + p(m - t) \quad (m \geq t) . $$ {#eq:lrmg-psi-prime}

::: lemma lem:lrmg-norm-filtration (Chuẩn trên các mức) {lean="none: chứng minh cần vết của các lũy thừa của iđêan cực đại, mà thư viện này chưa phát biểu"}
Cho $L/K$ là một mở rộng cyclic phân nhánh hoàn toàn bậc $p$ với điểm nhảy $t$, và đặt $\pi = N(\Pi)$. Với mỗi $m \geq 0$, chuẩn ánh xạ $U_L^{(\psi(m))}$ vào $U_K^{(m)}$ và $U_L^{(\psi(m) + 1)}$ vào $U_K^{(m + 1)}$. Do đó nó cho một đồng cấu $N_m$ giữa các nhóm thương. Với $m = 0$, đó là ánh xạ $x \mapsto x^p$ trên $k^\times$. Với $m \geq 1$, ta đồng nhất lớp của $1 + a\Pi^{\psi(m)}$ và lớp của $1 + a\pi^m$ với $\bar a \in k$. Khi đó
$$ N_m(x) = \begin{cases} x^p & \text{với } 1 \leq m < t , \\ x^p - \beta x & \text{với } m = t , \\ \beta_mx & \text{với } m > t , \end{cases} $$ {#eq:lrmg-norm-levels}
trong đó $\beta, \beta_m \in k^\times$. Ánh xạ $N_m$ là song ánh với $m \neq t$. Với $m = t$, hạt nhân và đối hạt nhân của nó đều có $p$ phần tử.
:::

::: proof
Cho $y \in \Pi^n\mathcal{O}_L$ với $n \geq 1$. Chuẩn của $1 + y$ là tích của các $1 + \sigma(y)$. Ta khai triển tích này thành tổng, lấy theo các tập con $S$ của $G$, của các tích $\prod_{\sigma \in S} \sigma(y)$. Tập rỗng cho $1$, các tập có một phần tử cho $\operatorname{Tr}(y)$, và $S = G$ cho $N(y)$. Xét các tập $S$ có $j$ phần tử với $1 < j < p$. Nhóm $G$ cấp $p$ tác động lên các tập con này bằng phép tịnh tiến, và không tập con nào được giữ cố định. Vì thế các tập con này chia thành các quỹ đạo có $p$ phần tử, và tổng theo một quỹ đạo là vết của một phần tử của $\Pi^{jn}\mathcal{O}_L \subseteq \Pi^{2n}\mathcal{O}_L$. Do đó
$$ N(1 + y) \equiv 1 + \operatorname{Tr}(y) + N(y) \pmod{\pi^{s(2n)}} . $$ {#eq:lrmg-norm-expansion}
Ở đây $\operatorname{Tr}(y) \in \pi^{s(n)}\mathcal{O}_K$ và $N(y) \in \pi^n\mathcal{O}_K$. Với $y = a\Pi^n$ và $a \in \mathcal{O}_K$, ta có $N(y) = a^p\pi^n$ và $\operatorname{Tr}(y) = a\operatorname{Tr}(\Pi^n)$.

*Mức $0$.* Một phần tử khả nghịch $w$ thỏa mãn $N(w) \equiv w^p \pmod \Pi$, và @eq:lrmg-norm-expansion với $n = 1$ cho thấy ảnh của $U_L^{(1)}$ nằm trong $U_K^{(1)}$. Ánh xạ $x \mapsto x^p$ là song ánh trên trường hữu hạn $k$.

*Các mức $1 \leq m < t$.* Lấy $n = m$. Khi đó $s(2m) \geq s(m) \geq m + 1$. Do đó $N(1 + a\Pi^m) \equiv 1 + a^p\pi^m \pmod{\pi^{m + 1}}$.

*Mức $t$.* Ở đây $s(t) = t$ và $s(2t) \geq s(t + 1) = t + 1$. Mỗi phần tử của $\Pi^t\mathcal{O}_L$ là tổng của một phần tử $a\Pi^t$ với $a \in \mathcal{O}_K$ và một phần tử của $\Pi^{t + 1}\mathcal{O}_L$. Vết của $\Pi^{t + 1}\mathcal{O}_L$ là $\pi^{t + 1}\mathcal{O}_K$, nhưng vết của $\Pi^t\mathcal{O}_L$ là $\pi^t\mathcal{O}_K$. Do đó $\operatorname{Tr}(\Pi^t) = -b\pi^t$ với $b$ là một phần tử khả nghịch của $K$. Với $\beta = \bar b$, ta được công thức $x^p - \beta x$.

*Các mức $m > t$.* Lấy $n = \psi(m) = t + p(m - t)$. Khi đó $n > m$, nên $N(y) \in \pi^{m + 1}\mathcal{O}_K$. Ngoài ra $s(n) = m$ và $s(2n) \geq s(n + 1) = m + 1$. Giống như ở mức $t$, vết của $\Pi^n$ có định giá đúng bằng $m$, và từ đó ta được $\beta_mx$.

Trong mọi trường hợp, $N(1 + y) \in U_K^{(m + 1)}$ với $y \in \Pi^{\psi(m) + 1}\mathcal{O}_L$, theo cùng các ước lượng đó của $s(n)$. Vậy $N_m$ được xác định đúng đắn.

*Hạt nhân khi $m = t$.* Đó là tập các nghiệm của $x^p - \beta x$ trong $k$, nên nó có nhiều nhất $p$ phần tử. Với $\sigma \in G$, phần tử $\frac{\sigma(\Pi)}\Pi$ thuộc $U_L^{(t)}$ và có chuẩn $1$. Do đó $\theta_t(\sigma)$ thuộc hạt nhân. Theo @thm:lrmg-quotients, $\theta_t$ là đơn ánh trên $G = G_t$, và điều này cho $p$ phần tử. Ánh xạ $N_t$ là một đồng cấu từ $k$ vào $k$, nên ảnh của nó có chỉ số $p$.
:::

Hạt nhân là nhóm $\theta_t(G)$. Như vậy chính nhóm Galois nằm ở mức mà tại đó chuẩn mất một thừa số $p$, như @fig:lrmg-norm cho thấy.

::: figure fig:lrmg-norm {fig=t5-lrmg-norm width=0.95}
Chuẩn trên các mức của nhóm các phần tử khả nghịch với điểm nhảy $t = 2$ và $p = 2$, như đối với $\mathbb{Q}_2(\sqrt2)$. Mức $\psi(m)$ của $L$ được biến thành mức $m$ của $K$. Ánh xạ là song ánh ở mỗi mức, trừ mức $m = t$. Ở mức đó, hạt nhân và đối hạt nhân đều có $p$ phần tử.
:::

::: proof of=thm:lrmg-norm-index
Còn lại trường hợp mở rộng phân nhánh hoàn toàn với $r = p$.

*Nhóm $U_K^{(t + 1)}$ gồm toàn các chuẩn.* Cho $u \in U_K^{(m)}$ với $m > t$. Vì $N_m$ là toàn ánh, có một $w_m \in U_L^{(\psi(m))}$ sao cho $u \cdot N(w_m)^{-1} \in U_K^{(m + 1)}$. Ta tiếp tục với thương này. Tích $w = w_mw_{m + 1} \cdots$ hội tụ theo @prop:lcdv-filtration. Chuẩn là liên tục, vì nó là tích của các ánh xạ liên tục $\sigma$. Do đó $N(w) = u$.

*Chỉ số.* Các ánh xạ $N_m$ với $m < t$ là toàn ánh. Do đó mỗi $u \in U_K$ là tích của một chuẩn và một phần tử của $U_K^{(t)}$, và
$$ [U_K : N(U_L)] = [U_K^{(t)} : U_K^{(t)} \cap N(U_L)] . $$
Cho $w \in U_L$ với $N(w) \in U_K^{(t)}$. Các ánh xạ $N_m$ với $m < t$ là đơn ánh, nên $w \in U_L^{(t)}$. Do đó $U_K^{(t)} \cap N(U_L) = N(U_L^{(t)})$. Nhóm này chứa $U_K^{(t + 1)}$, và ảnh của nó trong $U_K^{(t)}/U_K^{(t + 1)}$ là ảnh của $N_t$. Vậy chỉ số là $p$. Cùng với @eq:lrmg-units-index, điều này chứng minh định lý.
:::

::: example ex:lrmg-norms-three (Các chuẩn từ $\mathbb{Q}_2(\sqrt3)$)
Điểm nhảy là $t = 1$. Do đó nhóm chuẩn chứa $U^{(2)} = 1 + 4\mathbb{Z}_2$, và có chỉ số $2$ trong $\mathbb{Q}_2^\times$. Nó chứa các bình phương. Chuẩn của $\sqrt3$, $1 + \sqrt3$ và $3 + \sqrt3$ lần lượt là $-3$, $-2$ và $6$. Theo ký hiệu của @ex:lcdv-square-classes-two, đó là các lớp $5$, $14$ và $6$. Vậy nhóm chuẩn là hợp của các lớp
$$ 1, 5, 6, 14 . $$
Các số $-1$, $2$ và $3$ không phải là chuẩn: phương trình $x^2 - 3y^2 = -1$ không có nghiệm trong $\mathbb{Q}_2$. Trường $\mathbb{Q}_2(\sqrt3)$ là phân nhánh, vậy mà một nửa số phần tử khả nghịch vẫn là chuẩn.
:::

::: example ex:lrmg-norms-two (Các chuẩn từ $\mathbb{Q}_2(\sqrt2)$)
Ở đây $t = 2$. Do đó $1 + 8\mathbb{Z}_2$ gồm toàn các chuẩn, còn $1 + 4\mathbb{Z}_2$ thì không. Vậy $5$ không phải là chuẩn. Chuẩn $-1$ của $1 + \sqrt2$ và chuẩn $2$ của $2 + \sqrt2$ cho thấy các lớp là $1, 2, 7, 14$. Vì $3 \equiv -5 \pmod 8$, số $3$ bằng $-5$ nhân với một bình phương, nên nó cũng không phải là chuẩn.
:::

Hai mở rộng bậc hai khác nhau của $\mathbb{Q}_2$ có hai nhóm chuẩn khác nhau. Đây không phải là ngẫu nhiên. Với một trường địa phương $K$, ánh xạ $L \mapsto N_{L/K}(L^\times)$ là một song ánh giữa các mở rộng abel hữu hạn của $K$ và các nhóm con mở có chỉ số hữu hạn trong $K^\times$, và chỉ số đó là $[L : K]$. Đây là định lý chính của lý thuyết trường các lớp địa phương, và T6 chứng minh nó. Khi nhóm Galois không phải là nhóm abel, chỉ số của nhóm chuẩn nhỏ hơn bậc của mở rộng. Chương 11 dùng trường hợp bậc hai cho ký hiệu Hilbert.

::: check chk:lrmg-norm-index
1. Tìm nhóm chuẩn của $\mathbb{Q}_3(\sqrt3)$ trong $\mathbb{Q}_3^\times$.
2. Tính $s(m)$ với $p = 3$, $t = 1$ và $m = 0, 1, 2, 3, 4$.
3. Giả thiết $k$ hữu hạn được dùng ở đâu trong chứng minh?
:::
