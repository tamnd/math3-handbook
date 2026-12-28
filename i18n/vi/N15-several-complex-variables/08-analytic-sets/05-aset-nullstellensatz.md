---
title: "Định lý không điểm"
source: content/N15-several-complex-variables/08-analytic-sets/05-aset-nullstellensatz.md
source_hash: "8380e87f"
translator: agent
reviewed_by: ""
---

Những mầm nào bằng $0$ trên các không điểm chung của $f_1, \dots, f_m$? Mọi tổ hợp $\sum g_if_i$ đều có tính chất này. Nếu một lũy thừa $f^N$ là một tổ hợp như vậy, thì $f$ cũng bằng $0$ trên đó. Với các hàm thực, còn có những hàm khác. Đa thức $x^2 + y^2$ chỉ có không điểm thực là $0$, và $x$ bằng $0$ tại đó, nhưng không lũy thừa nào của $x$ là bội của $x^2 + y^2$. Trên các số phức, không còn hàm nào khác.

::: theorem thm:aset-nullstellensatz (Định lý không điểm Rückert) {lean="none: thư viện có dạng của định lý này cho các đa thức"}
Với mỗi iđêan $I \subseteq \mathcal{O}_n$, ta có $\mathcal{I}(\mathcal{V}(I)) = \sqrt{I}$.
:::

Đây là **định lý không điểm Rückert**. Từ tiếng Đức “Nullstellensatz” có nghĩa là định lý về các không điểm. Với một iđêan nguyên tố, phần chính của công việc đã được làm trong mục trước.

::: proof
*Iđêan nguyên tố.* Giả sử $I = \mathfrak{p}$ là nguyên tố, và đặt $d = \dim \mathcal{O}_n/\mathfrak{p}$. Khẳng định không phụ thuộc vào các tọa độ tuyến tính. Với $d = n$, ta có $\mathfrak{p} = 0$, và một mầm bằng $0$ ở gần $0$ là mầm $0$. Cho $d < n$, và lấy các tọa độ của @lem:aset-coordinates. Giả sử $f$ bằng $0$ trên $\mathcal{V}(\mathfrak{p})$. Có một đa thức $G \in \mathcal{O}_d[t]$ có bậc nhỏ hơn $k$ với $\delta f - G(z_{d + 1}) \in \mathfrak{p}$. Với $z'$ gần $0$ và $\delta(z') \ne 0$, tập này có $k$ điểm trên $z'$ theo @thm:aset-parametrization, và các tọa độ $z_{d + 1}$ của chúng khác nhau. Đa thức $G(z', \cdot)$ bằng $0$ tại $k$ số này, nên nó là đa thức $0$. Do đó $G = 0$ và $\delta f \in \mathfrak{p}$. Vì $\delta \notin \mathfrak{p}$, ta được $f \in \mathfrak{p}$.

*Mọi iđêan.* Với $I = \mathcal{O}_n$, mầm $\mathcal{V}(I)$ rỗng, và cả hai vế đều là $\mathcal{O}_n$. Cho $I \ne \mathcal{O}_n$. Vành này là vành Noether, nên theo @prop:pdec-minimal-exists, $I$ là một giao hữu hạn các iđêan nguyên sơ. Căn của các iđêan nguyên sơ này là nguyên tố, nên $\sqrt{I} = \mathfrak{p}_1 \cap \dots \cap \mathfrak{p}_r$ với các iđêan nguyên tố $\mathfrak{p}_i$. Theo @lem:aset-dictionary,
$$ \mathcal{I}(\mathcal{V}(I)) = \mathcal{I} \Bigl( \bigcup_i \mathcal{V}(\mathfrak{p}_i) \Bigr) = \bigcap_i \mathcal{I}(\mathcal{V}(\mathfrak{p}_i)) = \bigcap_i \mathfrak{p}_i = \sqrt{I} . $$
:::

::: corollary cor:aset-primes (Mầm và iđêan căn) {lean="none: dựa trên thm:aset-nullstellensatz"}
1. Các ánh xạ $A_x \mapsto \mathcal{I}(A_x)$ và $I \mapsto \mathcal{V}(I)$ là hai song ánh ngược nhau giữa các mầm của tập giải tích tại $x$ và các iđêan $I$ của $\mathcal{O}_{n, x}$ với $I = \sqrt{I}$. Các mầm bất khả quy ứng với các iđêan nguyên tố.
2. Cho $f_1, \dots, f_m$ và $f$ chỉnh hình ở gần $0$, và giả sử $f$ bằng $0$ tại mỗi không điểm chung của các $f_i$ ở gần $0$. Khi đó $f^N = \sum_i g_if_i$ ở gần $0$ với một $N$ nào đó và các hàm chỉnh hình $g_i$ nào đó.
3. Cho $f_1, \dots, f_m \in \mathfrak{m}_n$. Ở gần $0$, không điểm chung duy nhất của chúng là $0$ khi và chỉ khi iđêan $I = (f_1, \dots, f_m)$ chứa một lũy thừa của $\mathfrak{m}_n$, tức là khi và chỉ khi $\dim_{\mathbb{C}} \mathcal{O}_n/I < \infty$.
:::

::: proof
1. Điều này suy ra từ @thm:aset-nullstellensatz, @lem:aset-dictionary và @prop:aset-components.
2. Đây là định lý với $I = (f_1, \dots, f_m)$, viết cho các hàm.
3. Nếu $\mathcal{V}(I) = \{0\}$, thì một lũy thừa $z_j^N$ của mỗi tọa độ thuộc $I$. Vậy $I$ chứa mỗi đơn thức có bậc ít nhất là $nN$, và $\mathfrak{m}_n^{nN} \subseteq I$. Khi đó hữu hạn đơn thức còn lại sinh ra không gian vectơ $\mathcal{O}_n/I$. Ngược lại, giả sử $\dim_{\mathbb{C}} \mathcal{O}_n/I$ hữu hạn. Các lũy thừa của $z_j$ thỏa mãn một hệ thức tuyến tính modulo $I$. Ta chia hệ thức này cho lũy thừa thấp nhất nhân với một phần tử khả nghịch, và được $z_j^N \in I$ với một $N$ nào đó. Vậy mọi tọa độ đều bằng $0$ trên $\mathcal{V}(I)$.
:::

Theo phần 1, các kết quả của @sec:aset-parametrization đúng cho mỗi mầm bất khả quy $A_x$, với $\mathfrak{p} = \mathcal{I}(A_x)$. Từ nay ta dùng @thm:aset-parametrization dưới dạng này, với điểm $x$ thay cho $0$.

::: example ex:aset-power (Lũy thừa nào?)
Cho $I = (w^2 - z^3, zw) \subseteq \mathcal{O}_2$. Tại một không điểm chung, $z = 0$ hoặc $w = 0$, và khi đó cả hai đều bằng $0$. Vậy có các lũy thừa của $z$ và của $w$ thuộc $I$. Ta tìm được
$$ z^4 = w \cdot zw - z(w^2 - z^3) , \qquad w^3 = w(w^2 - z^3) + z^2 \cdot zw . $$ {#eq:aset-power}
Modulo $I$, mỗi mầm là một tổ hợp của $1, z, z^2, z^3, w$, vì $w^2 = z^3$. Vậy số chiều của $\mathcal{O}_2/I$ nhiều nhất là 5. Số chiều này đúng bằng 5. Thật vậy, một phần tử của $I$ là $a(w^2 - z^3) + b \, zw$. Các hệ số của $1$, $z$, $z^2$ và $w$ trong phần tử này bằng $0$, và tổng các hệ số của $w^2$ và $z^3$ bằng $0$. Nếu một tổ hợp $c_0 + c_1z + c_2z^2 + c_3z^3 + c_4w$ thuộc $I$, thì mọi $c_i$ đều bằng $0$. Nói riêng, $z^3 \notin I$, nên $N = 4$ là số mũ nhỏ nhất đối với $z$.

Số 5 có một ý nghĩa đối với các đường cong. Đường thẳng $z = 0$ gặp đường cong có điểm lùi $(t^2, t^3)$ với cấp 2, đường thẳng $w = 0$ gặp đường cong này với cấp 3, và $2 + 3 = 5$.
:::

::: check chk:aset-nullstellensatz
1. Cho $I = (z^2, zw)$. Tìm $\mathcal{V}(I)$ và $\sqrt{I}$. Có hay không một $N$ với $\mathfrak{m}_2^N \subseteq I$?
2. Cho $f \in \mathcal{O}_n$ bằng $0$ trên các không điểm của một mầm bất khả quy $p$. Trong phần 2 của @cor:aset-primes, $N$ bằng bao nhiêu là đủ?
:::
