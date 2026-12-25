---
title: "Phân bố"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/06-cdiv-repartitions.md
source_hash: "73c322c6"
translator: agent
reviewed_by: ""
---

## Cho trước các cực điểm

Ta muốn tìm số hạng còn thiếu trong định lý Riemann. Ta đặt một câu hỏi về các cực điểm của hàm. Tại hữu hạn điểm $p$ của $C$ ta cho trước phần chính của một hàm. Có hàm nào trong $k(C)$ với đúng các phần chính này và không có cực điểm nào khác không?

Trên đường thẳng câu trả lời luôn là có. Chọn các phần chính $\sum_{j \ge 1} c_{a,j}(t - a)^{-j}$ tại hữu hạn điểm $a$, và chọn một đa thức không có hạng tử tự do làm phần chính tại $\infty$. Tổng của mọi biểu thức này là hàm cần tìm (@fig:cdiv-repartition). Đây là phép phân tích thành phân thức đơn giản.

::: figure fig:cdiv-repartition {fig=g7-cdiv-repartition width=0.95}
Các phần chính tại bốn điểm $0$, $1$, $3$ và $4$ của đường thẳng, và một hàm có tất cả các phần chính đó. Hàm này là tổng $\frac{1}{t} - \frac{1}{t - 1} + \frac{1}{(t - 3)^2} - \frac{1}{t - 4}$. Trên một đường cong có giống dương, một hàm như thế không nhất thiết tồn tại.
:::

Trên đường bậc ba câu trả lời có thể là không. Không có hàm nào có phần chính $1/w$ tại $O$ và không có cực điểm nào khác, trong đó $w = x/y$ là phần tử đơn trị hóa.

::: definition def:cdiv-repartition (Phân bố)
Một **phân bố trên đường cong** $C$ là một họ $r = (r_p)_{p \in C}$ các hàm $r_p \in k(C)$ sao cho $r_p \in \mathcal{O}_{C,p}$ với mọi $p$ trừ hữu hạn điểm. Tập các phân bố là $\mathcal{R}$. Với một ước $D$, đặt
$$ \mathcal{R}(D) = \{ r \in \mathcal{R} : \operatorname{ord}_p r_p \ge -n_p(D) \ \text{với mọi } p \in C \} . $$ {#eq:cdiv-repartition-space}
:::

::: lean def:cdiv-repartition
:::

Ta cộng và nhân các phân bố theo từng điểm. Một hàm $f \in k(C)$ chỉ có hữu hạn cực điểm, nên họ hằng $r_p = f$ là một phân bố. Theo cách này $k(C) \subseteq \mathcal{R}$, và $\mathcal{R}$ là một không gian vectơ trên $k(C)$. Ta có $\mathcal{R}(D) \cap k(C) = L(D)$.

Lấy $D = 0$. Hai phân bố có cùng các phần chính nếu chúng sai khác một phần tử của $\mathcal{R}(0)$. Vậy các phần chính của $r$ là của một hàm khi và chỉ khi $r \in \mathcal{R}(0) + k(C)$. Không gian thương $\mathcal{R}/(\mathcal{R}(0) + k(C))$ đo xem câu trả lời cho câu hỏi của ta cách “có” bao xa.

::: definition def:cdiv-index (Chỉ số đặc biệt)
Cho $C$ có giống $g$. **Chỉ số đặc biệt của ước** $D$ là $i(D) = l(D) - \deg D - 1 + g$.
:::

::: lean def:cdiv-index
:::

Theo định lý Riemann, $i(D) \ge 0$ với mọi $D$, và $i(D) = 0$ nếu $\deg D$ đủ lớn. Một ước với $i(D) > 0$ được gọi là *đặc biệt*.

::: lemma lem:cdiv-index-step (Hai ước) {lean="none: Mathlib has no finiteness of the quotients of repartitions, so the dimension formula for two divisors has no statement there"}
Nếu $D \le E$ thì
$$ \dim_k \frac{\mathcal{R}(E) + k(C)}{\mathcal{R}(D) + k(C)} = i(D) - i(E) . $$ {#eq:cdiv-index-step}
:::

::: proof
Trước hết, $\dim_k \mathcal{R}(E)/\mathcal{R}(D) = \deg E - \deg D$. Chỉ các điểm với $n_p(D) < n_p(E)$ có vai trò, và chúng là hữu hạn. Tại một điểm như thế, các hàm $t^{-j}$ với $n_p(D) < j \le n_p(E)$ và một phần tử đơn trị hóa $t$ cho một cơ sở.

Ánh xạ từ $\mathcal{R}(E)/\mathcal{R}(D)$ tới không gian thương trong @eq:cdiv-index-step là toàn ánh. Hạt nhân của nó gồm các lớp của những $r \in \mathcal{R}(E)$ có dạng $r = r' + f$ với $r' \in \mathcal{R}(D)$ và $f \in k(C)$. Khi đó $f = r - r'$ nằm trong $\mathcal{R}(E) \cap k(C) = L(E)$. Vậy hạt nhân là $(\mathcal{R}(D) + L(E))/\mathcal{R}(D) \cong L(E)/L(D)$. Số chiều cần tìm là
$$ (\deg E - \deg D) - (l(E) - l(D)) = i(D) - i(E) . $$
:::

::: proposition prop:cdiv-index (Chỉ số là một số chiều) {lean="none: Mathlib has no finiteness of l(D) and of the quotients of repartitions, so the index as a dimension has no statement there"}
Với mọi ước $D$ trên $C$
$$ \dim_k \mathcal{R}/(\mathcal{R}(D) + k(C)) = i(D) . $$ {#eq:cdiv-index}
:::

::: proof
Chọn $E \ge D$ có bậc đủ lớn để $i(E') = 0$ với mọi $E' \ge E$ (@thm:cdiv-riemann). Theo bổ đề, $\mathcal{R}(E') + k(C) = \mathcal{R}(E) + k(C)$ với mọi $E' \ge E$. Mỗi phân bố nằm trong $\mathcal{R}(E')$ với một $E' \ge E$ nào đó. Vậy $\mathcal{R} = \mathcal{R}(E) + k(C)$. Bây giờ bổ đề áp dụng cho $D \le E$ cho số chiều $i(D) - i(E) = i(D)$.
:::

Với $D = 0$ ta có $i(0) = 1 - 0 - 1 + g = g$. *Giống là số điều kiện độc lập đặt lên các phần chính của một hàm.* Trên đường thẳng không có điều kiện nào.

::: example ex:cdiv-cubic-condition (Điều kiện trên đường bậc ba)
Trên $y^2 = x^3 - x$ có một điều kiện. Không có hàm nào có phần chính $1/w$ tại $O$ và không có cực điểm nào khác. Vậy phân bố $r^O$ có thành phần $1/w$ tại $O$ và $0$ ở những nơi khác sinh ra không gian $\mathcal{R}/(\mathcal{R}(0) + k(C))$. Lấy điểm $p = (0, 0)$ với phần tử đơn trị hóa $y$. Hàm $y/x = 1/w$ có một cực điểm cấp $1$ tại $O$ và một cực điểm cấp $1$ tại $p$. Gần $p$ hàm này là $(x^2 - 1)/y$, nên phần chính của nó là $-1/y$. Do đó các phần chính $a/w$ tại $O$ và $b/y$ tại $p$ là của một hàm khi và chỉ khi $a + b = 0$. Mục 8.8 giải thích quy tắc này: sai khác một nhân tử chung, $a$ và $b$ là các thặng dư của một vi phân.
:::

## Dạng tuyến tính trên các phân bố

Một điều kiện trên các phần chính là một dạng tuyến tính trên $\mathcal{R}$ bằng $0$ trên $\mathcal{R}(D) + k(C)$. Gọi $\Omega(D)$ là không gian các ánh xạ $k$-tuyến tính $\omega : \mathcal{R} \to k$ với $\omega = 0$ trên $\mathcal{R}(D) + k(C)$. Theo @prop:cdiv-index
$$ \dim_k \Omega(D) = i(D) . $$ {#eq:cdiv-omega-dimension}
Nếu $D \le E$ thì $\Omega(E) \subseteq \Omega(D)$. Gọi $\Omega$ là hợp của mọi $\Omega(D)$. Tổng của một dạng trong $\Omega(D)$ và một dạng trong $\Omega(E)$ nằm trong $\Omega(\min(D, E))$, trong đó số nhỏ nhất được lấy tại từng điểm. Vậy $\Omega$ là một không gian vectơ trên $k$. Với $f \in k(C)$ và $\omega \in \Omega$ ta đặt
$$ (f\omega)(r) = \omega(fr) . $$ {#eq:cdiv-omega-product}
Nếu $\omega \in \Omega(D)$ và $f \ne 0$ thì $f\omega \in \Omega(D + \operatorname{div} f)$. Thật vậy, cho $r \in \mathcal{R}(D + \operatorname{div} f)$. Khi đó $\operatorname{ord}_p(fr_p) \ge -n_p(D)$, nên $fr \in \mathcal{R}(D)$ và $\omega(fr) = 0$. Ngoài ra $f \cdot k(C) = k(C)$. Vậy $\Omega$ là một không gian vectơ trên $k(C)$.

::: example ex:cdiv-line-form (Một dạng trên đường thẳng)
Cho $C = \mathbb{P}^1$ và $u = 1/t$. Với một phân bố $r$ có $f \in k(t)$ sao cho $r_a - f$ chính quy tại mọi $a \ne \infty$. Hàm này là duy nhất sai khác việc cộng thêm một đa thức. Viết $r_\infty - f = \sum_j c_ju^j$ sai khác các số hạng có cấp cao theo $u$, và đặt $\omega(r) = c_1$. Một đa thức theo $t = u^{-1}$ không làm thay đổi $c_1$, nên $\omega$ được xác định tốt. Nó bằng $0$ trên $k(t)$ và trên $\mathcal{R}(-2[\infty])$. Nó khác $0$, vì phân bố có thành phần $u$ tại $\infty$ và $0$ ở những nơi khác có $\omega(r) = 1$. Vậy $\omega \in \Omega(-2[\infty])$.
:::

::: proposition prop:cdiv-dual (Số chiều một) {lean="none: Mathlib has no space of the linear forms on repartitions that vanish on some R(D) + k(C), so its dimension over k(C) has no statement there"}
Không gian vectơ $\Omega$ trên $k(C)$ có số chiều $1$.
:::

::: proof
*Không gian này khác $0$.* Với một ước $D$ bậc $-2$ ta có $l(D) = 0$ và $i(D) = 0 + 2 - 1 + g = g + 1 \ge 1$. Vậy $\Omega(D) \ne 0$.

*Số chiều không lớn hơn.* Giả sử $\omega_1, \omega_2 \in \Omega$ độc lập tuyến tính trên $k(C)$. Có một ước $D$ với $\omega_1, \omega_2 \in \Omega(D)$. Cho $q \in C$ và $n \ge 1$. Với hàm khác không $f \in L(nq)$ ta có $D + \operatorname{div} f \ge D - nq$, nên $f\omega_j \in \Omega(D - nq)$. Ánh xạ
$$ L(nq) \times L(nq) \to \Omega(D - nq) , \qquad (f_1, f_2) \mapsto f_1\omega_1 + f_2\omega_2 $$ {#eq:cdiv-dual-map}
là đơn ánh. Do đó $2 \, l(nq) \le i(D - nq)$. Ở vế trái ta dùng định lý Riemann. Ở vế phải $l(D - nq) = 0$ nếu $n > \deg D$. Vậy với mọi $n$ đủ lớn
$$ 2(n + 1 - g) \le n - \deg D - 1 + g . $$ {#eq:cdiv-dual-count}
Điều này sai nếu $n$ đủ lớn.
:::

## Lớp chính tắc

::: lemma lem:cdiv-form-divisor (Ước lớn nhất của một dạng) {lean="none: Mathlib has no divisors of the linear forms on repartitions, so the largest divisor of a form has no statement there"}
Cho $\omega \in \Omega$ với $\omega \ne 0$. Trong số các ước $D$ với $\omega \in \Omega(D)$ có một ước lớn nhất. Ta gọi nó là $\operatorname{div} \omega$. Với $f \in k(C)$ mà $f \ne 0$ ta có $\operatorname{div}(f\omega) = \operatorname{div} f + \operatorname{div} \omega$.
:::

::: proof
Nếu $\omega \in \Omega(D)$ thì $i(D) \ge 1$, nên $\deg D$ bị chặn từ phía trên theo @thm:cdiv-riemann. Chọn $D$ có bậc lớn nhất với $\omega \in \Omega(D)$. Giả sử cũng có $\omega \in \Omega(E)$, và đặt $M = \max(D, E)$, trong đó số lớn nhất được lấy tại từng điểm. Khi đó $\mathcal{R}(M) = \mathcal{R}(D) + \mathcal{R}(E)$, vì tại mỗi điểm một trong hai điều kiện là điều kiện yếu hơn. Vậy $\omega \in \Omega(M)$. Theo cách chọn $D$, $\deg M \le \deg D$. Vì $M \ge D$, ta có $M = D$ và $E \le D$.

Ta đã thấy ở trên rằng $f\omega \in \Omega(\operatorname{div}\omega + \operatorname{div} f)$. Vậy $\operatorname{div}(f\omega) \ge \operatorname{div} f + \operatorname{div}\omega$. Cùng bất đẳng thức đó cho $1/f$ và dạng $f\omega$ cho chiều còn lại.
:::

::: definition def:cdiv-canonical (Ước chính tắc) {lean="none: Mathlib has no divisors of the linear forms on repartitions, so canonical divisors have no statement there"}
Một ước $K = \operatorname{div}\omega$ với $\omega \in \Omega$ khác không là một *ước chính tắc* của $C$. Theo @prop:cdiv-dual và @lem:cdiv-form-divisor, các ước chính tắc lập thành đúng một lớp trong $\operatorname{Cl}(C)$. Đây là **lớp chính tắc của đường cong**.
:::

Với dạng trong @ex:cdiv-line-form ta có $\operatorname{div}\omega = -2[\infty]$. Thật vậy, nó ít nhất là ước này. Nó không thể lớn hơn, vì trên đường thẳng $i(D) = l(D) - \deg D - 1 = 0$ nếu $\deg D \ge -1$. Vậy trên $\mathbb{P}^1$ các ước chính tắc là các ước bậc $-2$.

::: check chk:cdiv-repartitions
1. Trên $\mathbb{P}^1$ hãy tìm một hàm có phần chính $t^2$ tại $\infty$, phần chính $3/t$ tại $0$, và không có cực điểm nào khác. Có bao nhiêu hàm như thế?
2. Trên đường bậc ba của @ex:cdiv-cubic-condition, một hàm có thể có phần chính $1/w^2$ tại $O$, sai khác một bội của $1/w$, và không có cực điểm nào khác không?
3. Cho $\omega \in \Omega(D)$ và $\omega \in \Omega(E)$ với $\omega \ne 0$. Vì sao $i(\max(D, E)) \ge 1$?
:::
