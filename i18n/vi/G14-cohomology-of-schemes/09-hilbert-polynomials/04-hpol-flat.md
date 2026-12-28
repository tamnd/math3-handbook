---
title: "Các họ phẳng"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/04-hpol-flat.md
source_hash: "a8ca8d17"
translator: agent
reviewed_by: ""
---

## Tiêu chuẩn

Một lược đồ con đóng $X \subseteq \mathbb{P}^n_T$ là một họ các lược đồ con đóng $X_t \subseteq \mathbb{P}^n_{\kappa(t)}$, mỗi điểm $t$ của $T$ cho một lược đồ. Trong một họ phẳng trên một cơ sở liên thông, mọi $X_t$ có cùng một đa thức Hilbert (@cor:cohb-hilbert). Trên một cơ sở nguyên, chiều ngược lại cũng đúng. Đây là phát biểu của @thm:flt-hilbert-polynomial, chưa được chứng minh trong A7.

Hai ví dụ sau cho thấy đa thức Hilbert cho biết những gì.

::: example ex:hpol-extra-line (Một mặt phẳng có thêm một đường thẳng)
Cho $T = \mathbb{A}^2_k$ với các tọa độ $t_1, t_2$, và cho $X \subset \mathbb{P}^1_T$ xác định bởi $t_1y_1 = t_2y_0$, trong đó $y_0, y_1$ là các tọa độ của $\mathbb{P}^1$. Với $t \neq (0, 0)$, thớ là điểm $(t_1 : t_2)$, có đa thức $1$. Với $t = (0, 0)$, phương trình là $0 = 0$, và thớ là toàn bộ đường thẳng $\mathbb{P}^1$, có đa thức $m + 1$. Vậy $X$ là một mặt phẳng mà gốc tọa độ được thay bằng một đường thẳng. Lược đồ $X$ là nguyên và ánh xạ của nó xuống $T$ là toàn ánh, nhưng theo @cor:cohb-hilbert, nó không phẳng trên $T$.
:::

::: example ex:hpol-two-points (Hai điểm chập lại với nhau)
Cho $k$ là một trường, $T = \mathbb{A}^1_k$ với tọa độ $a$, và cho $(\alpha : \beta)$ là một $k$-điểm của $\mathbb{P}^1$. Với $a \neq 0$, cho $X_a \subset \mathbb{P}^2_k$ gồm hai điểm $(0 : 0 : 1)$ và $(a\alpha : a\beta : 1)$. Ta lấy $\alpha = 1$; trường hợp $\beta = 1$ cũng như vậy sau khi đổi chỗ $x$ và $y$. Cho $X \subset \mathbb{P}^2_T$ được xác định bởi
$$ y - \beta x = 0 , \qquad x(x - az) = 0 . $$
Với $a \neq 0$, các phương trình này cho ta hai điểm đó. Với $a = 0$, ta được $y = \beta x$, $x^2 = 0$. Mỗi thớ là một lược đồ trên một đường thẳng, ở đó nó được cho bởi một dạng bậc $2$, và nó có đa thức $2$. Định lý dưới đây cho thấy $X$ là phẳng. Vậy giới hạn là một điểm có độ dài $2$ trên đường thẳng có phương $(1 : \beta)$. Tập các điểm của giới hạn không phụ thuộc vào $\beta$, nhưng lược đồ thì có.
:::

::: theorem thm:hpol-flat (Tính phẳng và các đa thức Hilbert) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $T$ là một lược đồ Noether nguyên và $\mathcal{F}$ là một bó mạch lạc trên $\mathbb{P}^n_T$. Với $t \in T$, gọi $\mathcal{F}_t$ là thu hẹp của $\mathcal{F}$ lên $\mathbb{P}^n_{\kappa(t)}$. Khi đó $\mathcal{F}$ phẳng trên $T$ khi và chỉ khi đa thức Hilbert $P_{\mathcal{F}_t}$ là như nhau với mọi $t \in T$. Nói riêng, một lược đồ con đóng $X \subseteq \mathbb{P}^n_T$ phẳng trên $T$ khi và chỉ khi $P_{X_t}$ không phụ thuộc vào $t$.
:::

Trong chứng minh, ta so sánh các thớ với cùng một môđun $H^0(\mathcal{F}(m))$, trong đó $m$ lớn. Trước hết ta cần biết rằng các lát cắt trên một thớ nâng lên được, với mọi bó mạch lạc.

::: lemma lem:hpol-fibre-sections (Các lát cắt trên một thớ đóng) {lean="none: phát biểu dùng đối đồng điều của các bó mạch lạc trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành Noether, $\mathfrak{m}$ là một iđêan tối đại với trường thặng dư $\kappa$, và $\mathcal{F}$ là một bó mạch lạc trên $\mathbb{P}^n_A$ có thu hẹp $\mathcal{F}_\kappa$ lên $\mathbb{P}^n_\kappa$. Với mọi $m$ đủ lớn, ánh xạ tự nhiên
$$ H^0(\mathbb{P}^n_A, \mathcal{F}(m)) \otimes_A \kappa \to H^0(\mathbb{P}^n_\kappa, \mathcal{F}_\kappa(m)) $$
là một đẳng cấu.
:::

::: proof
Cho $a_1, \dots, a_s$ là các phần tử sinh của $\mathfrak{m}$. Xem như một bó trên $\mathbb{P}^n_A$, thu hẹp $\mathcal{F}_\kappa$ là $\mathcal{F}/\mathfrak{m}\mathcal{F}$. Ta có hai dãy khớp các bó mạch lạc:
$$ 0 \to \mathfrak{m}\mathcal{F} \to \mathcal{F} \to \mathcal{F}_\kappa \to 0 , \qquad 0 \to \mathcal{K} \to \mathcal{F}^s \xrightarrow{(a_1, \dots, a_s)} \mathfrak{m}\mathcal{F} \to 0 . $$
Theo @thm:sfin-serre, $H^1(\mathfrak{m}\mathcal{F}(m))$ và $H^1(\mathcal{K}(m))$ bằng $0$ với mọi $m$ đủ lớn. Với các $m$ này, đặt $M = H^0(\mathcal{F}(m))$. Khi đó $M \to H^0(\mathcal{F}_\kappa(m))$ là toàn ánh với hạt nhân $H^0(\mathfrak{m}\mathcal{F}(m))$. Ánh xạ $(a_1, \dots, a_s) : M^s \to H^0(\mathfrak{m}\mathcal{F}(m))$ là toàn ánh. Vậy hạt nhân là $\mathfrak{m}M$.
:::

::: proof {of=thm:hpol-flat}
Nếu $\mathcal{F}$ phẳng thì mọi $\chi(\mathcal{F}_t(m))$ là hằng địa phương theo $t$, theo @cor:cohb-hilbert. Lược đồ nguyên $T$ liên thông, nên các đa thức trùng nhau.

Đảo lại, giả sử mọi đa thức đều bằng $P$, và cho $t \in T$. Ta chỉ ra rằng $\mathcal{F}$ phẳng trên $T$ tại các điểm nằm trên $t$. Để làm điều này, ta có thể thay $T$ bằng $\operatorname{Spec} A$ với vành địa phương $A = \mathcal{O}_{T,t}$, một miền nguyên Noether. Điểm đóng của nó là $t$, với trường thặng dư $\kappa$, và điểm tổng quát của nó có trường thặng dư là trường các thương $K$ của $A$. Các thớ vẫn là các thớ cũ. Đặt $M_m = H^0(\mathbb{P}^n_A, \mathcal{F}(m))$. Đây là một $A$-môđun hữu hạn sinh (@thm:sfin-serre).

Với $m$ đủ lớn, ta có $\dim_\kappa M_m \otimes_A \kappa = h^0(\mathcal{F}_t(m)) = P(m)$ theo @lem:hpol-fibre-sections và @thm:hpol-polynomial. Phép đổi cơ sở phẳng (@thm:cech-flat-base-change) cho ta $\dim_K M_m \otimes_A K = h^0(\mathcal{F}_K(m)) = P(m)$ với $m$ đủ lớn.

Vậy môđun $M_m$ là tự do: theo bổ đề Nakayama, môđun này được sinh bởi $P(m)$ phần tử, và điều này cho ta một toàn ánh $A^{P(m)} \to M_m$. Sau khi lấy tích tensor với $K$, hai vế có cùng số chiều, nên ánh xạ trở thành một đẳng cấu. Hạt nhân của ánh xạ $A^{P(m)} \to M_m$ là một môđun con $N$ của $A^{P(m)}$ với $N \otimes_A K = 0$. Vì $A$ là một miền nguyên, ta có $N = 0$.

Chọn $m_0$ sao cho $M_m$ tự do với $m \geq m_0$. Trên mảnh afin $U_i$ nơi $x_i \neq 0$, mỗi lát cắt của $\mathcal{F}$ có dạng $s/x_i^m$ với $s \in M_m$ và $m$ lớn tùy ý. Lát cắt $s/x_i^m$ bằng $0$ khi và chỉ khi $s$ bị triệt tiêu khi nhân với một lũy thừa của $x_i$ (@lem:qcoh-extend cho $\mathcal{O}(1)$ và $x_i$). Vậy $\Gamma(U_i, \mathcal{F})$ là giới hạn trực tiếp của các $M_m$, $m \geq m_0$, với các phép nhân với $x_i$ làm ánh xạ. Một giới hạn trực tiếp của các môđun phẳng là phẳng. Vậy $\mathcal{F}$ phẳng trên $A$.
:::

Trong chứng minh, giả thiết $T$ nguyên chỉ được dùng để thấy rằng môđun $M_m$ tự do. Nếu $T$ chỉ rút gọn thì cùng chứng minh đó vẫn dùng được. Ta lấy một $m$ đủ lớn cho điểm đóng của $\operatorname{Spec} A$ và cho hữu hạn iđêan nguyên tố tối tiểu của $A$. Khi đó hạt nhân $N$ bằng $0$ tại mỗi iđêan nguyên tố tối tiểu, và do đó $N = 0$, vì vành rút gọn $A$ được chứa trong tích của các địa phương hóa của nó tại các iđêan nguyên tố này. Với một cơ sở có các hàm lũy linh thì tiêu chuẩn này sai: trên $\operatorname{Spec} k[\varepsilon]/(\varepsilon^2)$ chỉ có một thớ, và do đó chỉ có một đa thức (@exr:hpol-nonreduced).

## Cách tìm một giới hạn

Cho $T$ là một lược đồ Noether nguyên, chính quy, có số chiều $1$, và $o \in T$ là một điểm đóng. Một lược đồ con đóng của $\mathbb{P}^n_{T \setminus o}$ phẳng trên $T \setminus o$ có đúng một phần mở rộng đóng lên $\mathbb{P}^n_T$ phẳng trên $T$ (@thm:flm-limit). Thớ của phần mở rộng này trên $o$ là [[flat-limit|giới hạn phẳng]]. Tiêu chuẩn trên cho ta một phép thử không cần đến thương iđêan nào.

::: corollary cor:hpol-limit (Một phép thử cho giới hạn) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $T$ và $o$ như trên, và cho $X \subseteq \mathbb{P}^n_T$ là một lược đồ con đóng phẳng trên $T \setminus o$. Nếu $X_o$ có cùng đa thức Hilbert với thớ tổng quát thì $X$ phẳng trên $T$, và $X_o$ là giới hạn phẳng.
:::

::: proof
Theo @cor:cohb-hilbert, mọi thớ trên $T \setminus o$ có đa thức của thớ tổng quát. Vậy mọi thớ của $X$ có cùng một đa thức, và $X$ phẳng theo định lý. Tính duy nhất trong @thm:flm-limit cho ta khẳng định thứ hai.
:::

Vậy ta có thể thu thập các phương trình đúng với $a \neq 0$, đặt $a = 0$, và đếm. Nếu số đếm quá lớn thì còn thiếu một phương trình. Nếu đa thức là đúng thì danh sách đã đầy đủ.

::: example ex:hpol-cubic-limit (Giới hạn của các đường bậc ba xoắn)
Cho $T = \mathbb{A}^1_k$ với tọa độ $a$, và cho $X \subset \mathbb{P}^3_T$ là lược đồ con đóng của bốn dạng @eq:hpol-cubic-forms.

*Các thớ với $a \neq 0$.* Ta dùng các quy tắc $xz \mapsto ay^2$, $yz \mapsto axw$, $z^2 \mapsto a^2yw$ và $y^3 \mapsto x^2w$. Ta gán cho $x, y, z, w$ các trọng số $3, 2, 3, 0$. Ba quy tắc đầu biến một đơn thức thành một đơn thức có trọng số nhỏ hơn hoặc thành $0$. Quy tắc cho $y^3$ giữ nguyên trọng số và làm giảm số mũ của $y$. Vậy quá trình này dừng. Do đó, modulo bốn dạng đã cho, mỗi dạng bậc $m \geq 1$ là một tổ hợp của các đơn thức
$$ x^iy^jw^{m-i-j} \ (0 \leq j \leq 2) , \qquad zw^{m-1} . $$ {#eq:hpol-cubic-monomials}
Với $j = 0, 1, 2$, có $m + 1$, $m$ và $m - 1$ đơn thức thuộc loại thứ nhất. Vậy số đơn thức trong danh sách là $3m + 1$. Trên đường cong $C_a$, cả bốn dạng đều bằng $0$, và theo Mục 9.1, các thu hẹp bậc $m$ lập thành một không gian có số chiều $3m + 1$. Vậy các đơn thức này độc lập tuyến tính trên $C_a$. Do đó bốn dạng sinh ra toàn bộ iđêan của $C_a$, và thớ là $C_a$. Phép đếm này cũng dùng được trên trường $k(a)$ của điểm tổng quát và trên mỗi mở rộng của $k$. Trên $T \setminus o$, họ là phẳng, vì mỗi thớ có đa thức $3m + 1$.

*Thớ $X_0$.* Iđêan của nó là $I_0 = (xz, yz, z^2, y^3 - x^2w)$. Các quy tắc bây giờ là $xz, yz, z^2 \mapsto 0$ và $y^3 \mapsto x^2w$, và các đơn thức @eq:hpol-cubic-monomials lại là một cơ sở: một dạng $G + czw^{m-1}$ với $G \in k[x, y, w]$ chỉ thuộc $I_0$ khi $c = 0$ và $y^3 - x^2w$ chia hết $G$. Vậy đa thức là $3m + 1$. Theo @cor:hpol-limit, $X$ phẳng trên $T$, và $X_0$ là giới hạn phẳng của các đường bậc ba xoắn $C_a$.

*Điểm nhúng.* Ta có
$$ I_0 = (z, \ y^3 - x^2w) \cap (x, y, z)^2 . $$ {#eq:hpol-cubic-primary}
Bốn phần tử sinh thuộc cả hai iđêan. Đảo lại, modulo $I_0$, một phần tử của $(z, y^3 - x^2w)$ có dạng $zc$ với $c \in k[w]$, và $zc \in (x, y, z)^2$ chỉ khi $c = 0$. Iđêan thứ nhất là nguyên tố, và nó là iđêan của đường bậc ba phẳng cùng với điểm lùi của đường đó. Iđêan thứ hai là nguyên sơ với căn $(x, y, z)$, iđêan của điểm lùi $(0 : 0 : 0 : 1)$. Vậy giới hạn có một điểm nhúng tại điểm lùi. Trong mảnh $w = 1$, lớp của $z$ là một hàm khác $0$, và hàm này bị triệt tiêu khi nhân với mỗi biến $x$, $y$, $z$.
:::

Điều này trả lời câu hỏi ở phần mở đầu. Đường bậc ba phẳng $C_0$ có đa thức $3m$, và dãy $0 \to \mathcal{N} \to \mathcal{O}_{X_0} \to \mathcal{O}_{C_0} \to 0$ với $\mathcal{N} = z\mathcal{O}_{X_0}$ có độ dài $1$ cho ta số $1$ còn thiếu. Một đường bậc ba xoắn cũng có thể trở thành một đường bậc ba có điểm nút. Trong @ex:flm-cubic, giới hạn này được tìm bằng một cơ sở trên $k[a]$, và ở đó điểm nhúng nằm tại điểm nút.

::: check chk:hpol-flat

1. Hợp của hai đường thẳng trong $\mathbb{P}^3$ chuyển động, và hai đường thẳng này chéo nhau với $a \neq 0$ và cắt nhau với $a = 0$. Vì sao hợp của hai đường thẳng giới hạn không phải là giới hạn phẳng?
2. Trong @ex:hpol-cubic-limit, hãy bỏ dạng $y^3 - x^2w$. Thớ tại $a = 0$ có đa thức nào, và các thớ với $a \neq 0$ có đa thức nào?
3. Chứng minh của @thm:hpol-flat dùng giả thiết cho điểm tổng quát của $T$ ở chỗ nào?
:::
