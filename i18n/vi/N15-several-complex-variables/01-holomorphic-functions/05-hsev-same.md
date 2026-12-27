---
title: "Điều gì vẫn đúng, và điều gì không còn đúng"
source: content/N15-several-complex-variables/01-holomorphic-functions/05-hsev-same.md
source_hash: "4c9db9ac"
translator: agent
reviewed_by: ""
---

Nhiều định lý của một biến chuyển sang $\mathbb{C}^n$ bằng cùng một phương pháp: cắt tập mở bằng các đường thẳng phức. Với $a \in \mathbb{C}^n$ và $v \ne 0$, *đường thẳng phức* đi qua $a$ theo hướng $v$ là $\{ a + \tau v : \tau \in \mathbb{C} \}$. Nếu $f \in \mathcal{O}(\Omega)$, thì
$$ \tau \mapsto f(a + \tau v) $$ {#eq:hsev-slice}
là một hàm chỉnh hình một biến trên tập mở gồm mọi $\tau$ có $a + \tau v \in \Omega$. Điều này suy ra từ @eq:hsev-derivative, và đạo hàm của hàm này là $\sum_j v_j \partial_j f$. Ta gọi hàm này là một *lát cắt* của $f$. @fig:hsev-lines cho thấy các lát cắt của một hình cầu.

::: figure fig:hsev-lines {fig=n15-hsev-lines width=0.62}
Hình cầu $B(a, \varepsilon)$ trong $\Omega$ bị cắt bởi các đường thẳng phức đi qua $a$. Mỗi đường thẳng cắt hình cầu theo một đĩa tâm $a$. Các đĩa này lấp đầy hình cầu, và hai đĩa khác nhau bất kỳ chỉ gặp nhau tại $a$.
:::

## Đồng nhất, cực đại, ánh xạ mở

::: theorem thm:hsev-identity (Định lý đồng nhất) {lean="none: thư viện có định lý này cho các hàm giải tích"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một miền và $f, g \in \mathcal{O}(\Omega)$. Giả sử $f = g$ trên một tập con mở khác rỗng của $\Omega$, hoặc $\partial^\nu f(a) = \partial^\nu g(a)$ với một $a \in \Omega$ và mọi $\nu$. Khi đó $f = g$ trên $\Omega$.
:::

::: proof
Đặt $h = f - g$, và gọi $A$ là tập mọi $z \in \Omega$ có $\partial^\nu h(z) = 0$ với mọi $\nu$. Trong cả hai trường hợp, $A$ khác rỗng. Tập $A$ đóng trong $\Omega$, vì mọi $\partial^\nu h$ đều liên tục. Nếu $z \in A$, thì chuỗi @eq:hsev-taylor của $h$ tại $z$ bằng 0, nên $h = 0$ trên một đa đĩa tâm $z$. Mọi điểm của đa đĩa này thuộc $A$. Vậy $A$ cũng mở, và vì $\Omega$ liên thông, $A = \Omega$.
:::

::: theorem thm:hsev-maximum (Nguyên lý cực đại) {lean="none: thư viện có định lý này dưới dạng một kết quả về chuẩn đạt cực đại trên một tập liên thông"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một miền và $f \in \mathcal{O}(\Omega)$. Nếu $\lvert f \rvert$ có một cực đại địa phương tại một $a \in \Omega$ nào đó, thì $f$ là hàm hằng. Nếu $\Omega$ bị chặn và $f$ liên tục trên $\overline\Omega$, thì $\lvert f \rvert$ đạt giá trị lớn nhất trên $\overline\Omega$ tại một điểm của biên.
:::

::: proof
Giả sử $\lvert f \rvert \le \lvert f(a) \rvert$ trên $B(a, \varepsilon) \subseteq \Omega$. Với mỗi $v$ có $\lvert v \rvert = 1$, giá trị tuyệt đối của lát cắt @eq:hsev-slice trên đĩa $\lvert \tau \rvert < \varepsilon$ có một cực đại địa phương tại $\tau = 0$. Theo @thm:cif-maximum-modulus, lát cắt này là hằng. Vậy $f = f(a)$ trên hình cầu, và theo @thm:hsev-identity, cả trên $\Omega$.

Nếu $\Omega$ bị chặn, thì $\overline\Omega$ compact, và $\lvert f \rvert$ đạt giá trị lớn nhất tại một $p \in \overline\Omega$ nào đó. Nếu $p \in \Omega$, thì $f$ là hằng trên $\Omega$, và do tính liên tục, là hằng trên $\overline\Omega$. Biên khác rỗng, vì $\Omega$ bị chặn, nên giá trị lớn nhất cũng đạt được tại mỗi điểm biên.
:::

::: theorem thm:hsev-open (Định lý ánh xạ mở cho hàm) {lean="none: thư viện có định lý này cho các hàm giải tích"}
Cho $f$ là một hàm chỉnh hình khác hằng trên miền $\Omega \subseteq \mathbb{C}^n$. Khi đó $f(U)$ mở trong $\mathbb{C}$ với mỗi tập mở $U \subseteq \Omega$.
:::

::: proof
Cho $a \in U$ và $B(a, \varepsilon) \subseteq U$. Theo @thm:hsev-identity, $f$ không là hằng trên hình cầu này. Vậy có một lát cắt qua $a$ không là hằng trên $\lvert \tau \rvert < \varepsilon$. Theo @thm:argp-open-mapping, ảnh của lát cắt này là một tập mở. Tập này chứa $f(a)$ và là tập con của $f(U)$.
:::

Với các ánh xạ nhận giá trị trong $\mathbb{C}^2$, định lý này sai, và @sec:hsev-maps đưa ra một ví dụ.

## Giới hạn và tính compact

Một dãy $f_k$ hội tụ *đều địa phương* trên $\Omega$ nếu dãy hội tụ đều trên mỗi tập con compact của $\Omega$.

::: theorem thm:hsev-weierstrass (Định lý Weierstrass) {lean="none: thư viện chỉ có trường hợp một biến"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, $f_k \in \mathcal{O}(\Omega)$ và $f_k \to f$ đều địa phương trên $\Omega$. Khi đó $f \in \mathcal{O}(\Omega)$, và $\partial^\nu f_k \to \partial^\nu f$ đều địa phương trên $\Omega$ với mỗi $\nu$.
:::

::: proof
Giới hạn $f$ liên tục. Theo @thm:cif-weierstrass, $f$ chỉnh hình theo từng biến. Vậy $f \in \mathcal{O}(\Omega)$ theo @thm:hsev-equivalent. Cho $K \subset \Omega$ là một tập compact. Theo @cor:mcont-nearest-point, $K$ có khoảng cách dương đến phần bù của $\Omega$, nên có $\delta > 0$ sao cho $K_\delta$ trong @eq:hsev-compact-estimate là một tập con compact của $\Omega$. Với $\Omega = \mathbb{C}^n$, có thể lấy $\delta$ tùy ý. Áp dụng ước lượng này cho $f_k - f$, ta được $\sup_K \lvert \partial^\nu (f_k - f) \rvert \le \nu! \, \delta^{-\lvert \nu \rvert} \sup_{K_\delta} \lvert f_k - f \rvert \to 0$.
:::

Ta có thể phát biểu điều này bằng một tôpô trên $\mathcal{O}(\Omega)$. Đặt
$$ K_m = \{ z \in \Omega : \lvert z \rvert \le m , \ \lvert z - w \rvert \ge \tfrac1m \text{ với mọi } w \notin \Omega \} , \qquad \lVert f \rVert_m = \sup_{K_m} \lvert f \rvert , $$ {#eq:hsev-exhaustion}
trong đó $\lVert f \rVert_m = 0$ nếu $K_m$ rỗng. Các tập $K_m$ compact, hợp của chúng là $\Omega$, và $K_m$ là tập con của phần trong của $K_{m+1}$. Vậy mỗi tập con compact của $\Omega$ là tập con của một $K_m$ nào đó, và $f_k \to f$ đều địa phương có nghĩa là $\lVert f_k - f \rVert_m \to 0$ với mỗi $m$.

::: proposition prop:hsev-frechet (Không gian các hàm chỉnh hình) {lean="none: thư viện không có mệnh đề này cho nhiều biến phức"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở. Với các nửa chuẩn $\lVert \cdot \rVert_m$ của @eq:hsev-exhaustion, $\mathcal{O}(\Omega)$ là một không gian Fréchet, @def:lcvx-frechet.
:::

::: proof
Nếu mọi $\lVert f \rVert_m$ đều bằng 0, thì $f = 0$. Giả sử $(f_k)$ là một dãy Cauchy đối với mỗi nửa chuẩn. Khi đó dãy hội tụ đều trên mỗi $K_m$ tới một hàm $f$, và $f \in \mathcal{O}(\Omega)$ theo @thm:hsev-weierstrass. Vậy không gian này đầy đủ.
:::

Một họ $\mathcal{F} \subseteq \mathcal{O}(\Omega)$ *bị chặn địa phương* nếu với mỗi tập compact $K \subset \Omega$, có một số $M_K$ sao cho $\lvert f \rvert \le M_K$ trên $K$ với mọi $f \in \mathcal{F}$.

::: theorem thm:hsev-montel (Định lý Montel) {lean="none: thư viện không có định lý này cho nhiều biến phức"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và giả sử $\mathcal{F} \subseteq \mathcal{O}(\Omega)$ bị chặn địa phương. Khi đó mỗi dãy trong $\mathcal{F}$ có một dãy con hội tụ đều địa phương trên $\Omega$, và giới hạn của dãy con này thuộc $\mathcal{O}(\Omega)$.
:::

::: proof
Ta chỉ ra rằng các hàm có một môđun liên tục chung trên mỗi $K_m$. Sau đó ta dùng định lý Arzelà-Ascoli.

Cố định $m$ và viết $K = K_m$. Lấy $\delta > 0$ sao cho $K_\delta$ là một tập con compact của $\Omega$, và giả sử $\lvert f \rvert \le M$ trên $K_\delta$ với mọi $f \in \mathcal{F}$. Cho $z, w \in K$ với $\lvert z - w \rvert_\infty < \frac12 \delta$. Trên đa đĩa tâm $w$ có mọi bán kính bằng $\delta$, ta có $\lvert f \rvert \le M$. Theo @eq:hsev-osgood,
$$ \lvert f(z) - f(w) \rvert \le \frac{4M}{\delta} \sum_{j=1}^n \lvert z_j - w_j \rvert \qquad \text{với mọi } f \in \mathcal{F} . $$
Vậy các phần thực và các phần ảo của các hàm trong $\mathcal{F}$ bị chặn và đồng liên tục trên $K_m$. Theo @thm:asc-arzela-ascoli, dùng hai lần, mỗi dãy trong $\mathcal{F}$ có một dãy con hội tụ đều trên $K_m$.

Với một dãy cho trước, ta chọn một dãy con hội tụ đều trên $K_1$, từ dãy con này chọn một dãy con hội tụ đều trên $K_2$, và cứ thế tiếp tục. Với mỗi $m$, lấy phần tử thứ $m$ của dãy con thứ $m$. Dãy thu được hội tụ đều trên mỗi $K_m$. Giới hạn chỉnh hình theo @thm:hsev-weierstrass.
:::

Định lý Hurwitz về giới hạn của các hàm không có không điểm cũng đúng trong $\mathbb{C}^n$, xem @exr:hsev-hurwitz.

## Không điểm

Với $n = 1$, các không điểm của một hàm $f \ne 0$ trên một miền không có điểm giới hạn nào trong miền đó. Với $n \ge 2$, không có không điểm nào cô lập, như bạn sẽ chỉ ra trong @exr:hsev-hurwitz.

::: example ex:hsev-zero (Các không điểm của zw)
Tập không điểm của $f(z, w) = zw$ là hợp của hai đường thẳng phức $z = 0$ và $w = 0$. @fig:hsev-zero cho thấy các điểm thực của tập này.

Vậy $f$ không đồng nhất bằng 0, nhưng bằng 0 trên một tập có nhiều điểm giới hạn. Định lý đồng nhất của N5, @thm:cif-identity, chỉ đòi hỏi một điểm giới hạn, và trong $\mathbb{C}^n$ điều kiện này không đủ. @thm:hsev-identity cần một tập mở, hoặc mọi đạo hàm tại một điểm.
:::

::: figure fig:hsev-zero {fig=n15-hsev-zero width=0.55}
Các điểm thực của tập không điểm của $zw$ là hai trục. Các đường cong $zw = c$ với bốn giá trị nhỏ của $c$ đến gần hình chữ thập. Các đường cong này không có điểm gãy và không có điểm kép.
:::

Tập $zw = c$ với $c \ne 0$ là một đồ thị, $w = c/z$. Ở gần gốc tọa độ, hình chữ thập không là đồ thị của một hàm chỉnh hình trong bất kỳ hệ tọa độ chỉnh hình nào. Mục tiếp theo chỉ ra điều này.

::: check chk:hsev-same
1. Tập $\mathbb{C}^n \setminus \{ z : z_1 = 0 \}$ có liên thông không? Hãy dùng các lát cắt để tìm một đường đi giữa hai điểm của tập này.
2. Cho $f \in \mathcal{O}(B_2)$ sao cho $f(z, 0) = 0$ với mọi $\lvert z \rvert < 1$. Hàm $f$ có nhất thiết bằng 0 không? Có nhất thiết $\partial_1^k f(0) = 0$ với mọi $k$ không?
3. Họ mọi hàm $f_k(z, w) = z^k w$ có bị chặn địa phương trên $\Delta^2$ không? Họ này có bị chặn địa phương trên $\mathbb{C}^2$ không?
:::
