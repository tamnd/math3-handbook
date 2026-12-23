---
title: "Lời giải"
source: content/G13-schemes/06-separated-and-proper/solutions.md
source_hash: "a718f306"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vlc-opening
1. Chuyển động thứ nhất có giới hạn $1$. Chuyển động thứ hai là $1 + 1/t$, và nó không nằm trong $k[t]_{(t)}$, nên nó không có giới hạn. Chuyển động thứ ba là $1/(1 + t)$, với giới hạn $1$.
2. Trong mặt phẳng, chuyển động thứ nhất có giới hạn $(0, 0)$, và điểm này không nằm trong $X$. Vậy không có giới hạn trong $X$. Chuyển động thứ hai có giới hạn $(0, 1)$, và điểm này nằm trong $X$.
3. Đây là đường thẳng xạ ảnh. Chuyển động $t$ có giới hạn $0$ trong mảnh thứ nhất. Trong mảnh thứ hai nó là $u = 1/t$, và nó không có giới hạn ở đó. Với đường thẳng có hai gốc, chuyển động có tọa độ $t$ trong cả hai mảnh.
4. Với mọi $p$ trừ $2$ và $3$. Modulo $5$ ta có $7/12 = 2/2 = 1$.
:::

::: answer chk:vlc-separated
1. Với $\operatorname{Spec} A \to \operatorname{Spec} R$, đường chéo được cho bởi $A \otimes_R A \to A$, $a \otimes a' \mapsto aa'$. Đồng cấu này là toàn ánh, nên đường chéo là một phép nhúng đóng.
2. Bao đóng chứa mọi cặp $(o_i, o_j)$ gồm các gốc. Có $9$ cặp, và $3$ cặp trong số đó nằm trên đường chéo. Vậy có $6$ điểm bị thiếu.
3. Có. Ảnh của đường chéo là đóng, và như vậy là đủ theo @prop:vlc-diagonal.
4. Đường chéo của cấu xạ đồng nhất là một đẳng cấu $S \to S \times_S S$. Vậy cấu xạ đồng nhất là tách. Cấu xạ thứ hai không tách, theo @ex:vlc-two-gluings.
:::

::: answer chk:vlc-consequences
1. Có, với $n \ge 1$. Theo quy nạp, nó là giao của các tập mở afin $U_1 \cap \dots \cap U_{n - 1}$ và $U_n$, và @prop:vlc-affine-intersection áp dụng được.
2. Iđêan của đồ thị là $(y - x^2)$. Lược đồ con $E$ của đường thẳng có iđêan $(x^2 - x)$. Nó gồm các điểm $0$ và $1$.
3. Lược đồ $\operatorname{Spec}\mathbb{Z}$ là nguyên với trường thặng dư $\mathbb{Q}$ tại điểm tổng quát. Vậy đây là phần 2 của @prop:vlc-agree.
4. Chứng minh dùng tính đóng của $E$. Trong một lược đồ không tách, tập mà trên đó hai cấu xạ trùng nhau có thể trù mật và khác $T$, như trong @ex:vlc-agree-fails.
:::

::: answer chk:vlc-specialization
1. Các cặp $(\mathfrak{p}, \mathfrak{p})$ với mọi $\mathfrak{p}$, và các cặp $((0), (p))$ với mọi số nguyên tố $p$.
2. Ảnh là $\{(0), (3)\}$. Điểm $(5)$ là một điểm đặc biệt hóa của $(0)$ và không nằm trong ảnh. Vậy ảnh không ổn định, và không đóng.
3. Ảnh là $\{(0)\}$, và bao đóng của nó là $\operatorname{Spec}\mathbb{Z}$. Mỗi điểm là một điểm đặc biệt hóa của $(0)$, như định lý nói.
4. Vành $R$ chứa $k[t]_{(t)}$ và trội hơn nó. Nếu $R$ chứa một phần tử khác thì nó sẽ chứa $t^{-m}$ với một $m \ge 1$ nào đó. Lý do là mỗi phần tử khác không của $k(t)$ là một phần tử khả nghịch nhân với một lũy thừa của $t$. Nhưng $t$ nằm trong iđêan tối đại của $R$. Vậy $R = k[t]_{(t)}$.
:::

::: answer chk:vlc-valuative-separated
1. Cho $X = \operatorname{Spec} B$. Một phép nâng là một đồng cấu $B \to R$, và hợp thành của nó với $R \to K$ đã cho trước. Ánh xạ $R \to K$ là đơn ánh, nên có nhiều nhất một phép nâng.
2. Vành địa phương tại $z$ là một miền nguyên địa phương với đúng trường các thương cần có, nhưng nó không nhất thiết là một vành định giá. Giả thiết chỉ nói về các vành định giá. Vậy ta cần một vành lớn hơn và trội hơn nó.
3. Một biểu đồ cho $U \to S$ với hai phép nâng cho một biểu đồ cho $X \to S$ với hai phép nâng. Chúng khác nhau, vì $U \to X$ là một phép nhúng mở, nên nó là một đơn cấu.
4. Trong tích $\operatorname{Spec} A \times_k \operatorname{Spec} A$, đường chéo của $X$ gồm các điểm $(n, n)$. Bao đóng của nó là cả đường chéo, với một điểm mới là $(\infty, \infty)$.
:::

::: answer chk:vlc-proper
1. Cấu xạ thứ nhất là hữu hạn, nên nó là riêng. Ảnh của cấu xạ thứ hai là $D(2)$, và ảnh này không đóng. Vậy nó không phải là riêng.
2. Đường thẳng $X$ có hai gốc là hợp của hai bản sao của $\mathbb{A}^1_k$, nên nó có kiểu hữu hạn trên $\mathbb{A}^1_k$. Sau một phép đổi cơ sở sang $T$, nó là hợp của hai bản sao $T_1$ và $T_2$ của $T$. Một tập đóng $Z$ có các phần đóng $Z \cap T_i$, và ảnh của nó là hợp của hai tập đóng của $T$. Cấu xạ này không tách.
3. Nếu $X = \operatorname{Spec} A$ thì $A$ là hữu hạn trên $k$ theo @exr:vlc-proper-affine. Vậy $X$ là hữu hạn và rời rạc. Nó liên thông, nên nó là một điểm.
4. Ta dùng tính tựa compact của $X$ để có phủ afin hữu hạn. Phần đầu chỉ dùng giả thiết $X$ là đóng phổ dụng.
:::

::: answer chk:vlc-valuative-proper
1. Lấy $a = \mathrm{id}$ và $b = \mathrm{id}$. Một phép nâng sẽ là một đồng cấu $K \to R$ mà hợp thành với $R \to K$ là ánh xạ đồng nhất của $K$. Vậy $R = K$, điều này không đúng.
2. Chọn các phần tử khác nhau $a_n \in k$, và lấy điểm $a_n$ trong bản sao của $\mathbb{A}^1_k$ với số thứ tự $n$. Tập các điểm này là đóng. Ảnh của nó là một tập vô hạn các điểm đóng, và ảnh này không đóng.
3. Các giá trị là $-1$, $0$ và $-2$. Vậy ta nhân với $9$ và được $(3 : 18 : 5)$, với giới hạn $(0 : 0 : 1)$.
4. Ở khẳng định $O = R$. Với một miền nguyên địa phương $R$, một phần tử $e \in O \setminus R$ không nhất thiết có nghịch đảo nằm trong $\mathfrak{m}_R$.
:::

::: answer chk:vlc-curves
1. Ta có $(t^2 : t^3 : t) = (t : t^2 : 1)$. Tại $t = 0$, điều này cho $(0 : 0 : 1)$. Với $s = 1/t$, nó là $(s : 1 : s^2)$, nên $\infty$ đi đến $(0 : 1 : 0)$.
2. Một phần tử $f$ của trường hàm là một lát cắt trên một tập mở khác rỗng $U$, nên nó là một cấu xạ $U \to \mathbb{A}^1_k \subset \mathbb{P}^1_k$. Nó thác triển được theo @thm:vlc-extend. Cấu xạ hằng với giá trị $\infty$ không đến từ một hàm. Với mọi cấu xạ khác, nghịch ảnh của $\mathbb{A}^1_k$ là khác rỗng, nên cấu xạ ấy đến từ một hàm.
3. Ở đây $h$ là cấu xạ đồng nhất của $\operatorname{Spec} k[t]_{(t)}$. Xét một cấu xạ $V \to X$ trên một lân cận $V \supseteq D(g)$ của $0$, với $g(0) \ne 0$. Nó sẽ làm cho mọi đa thức $q$ với $q(0) \ne 0$ trở nên khả nghịch trong $k[t]_g$. Nhưng ở đó chỉ các nhân tử nguyên tố của $g$ trở nên khả nghịch, và có vô hạn đa thức bất khả quy. Vành $k[t]_{(t)}$ không có kiểu hữu hạn trên $k$.
4. Không. Tập $X(\mathbb{Z})$ là rỗng, và $X(\mathbb{Q})$ có một điểm duy nhất $1/2$. Lược đồ này là $\operatorname{Spec}\mathbb{Z}[1/2]$, và nó không riêng trên $\mathbb{Z}$.
:::

::: answer chk:vlc-computing
1. Tại $t = 0$, số mũ nhỏ nhất là $1$, và giới hạn là $(1 : 3 : 0)$. Tại $t = \infty$, ta xét số mũ lớn nhất. Nó là $4$, và giới hạn là $(0 : 0 : 1)$.
2. Các giá trị tại $2$ là $-1$, $0$ và $-2$, nên phép rút gọn là $(0 : 0 : 1)$. Tại $3$ chúng là $0$, $-1$ và $0$, nên phép rút gọn là $(0 : 1 : 0)$. Vectơ chung là $(6 : 4 : 3)$, với cùng các phép rút gọn.
3. Cho $M(t)$ là ma trận chéo với các phần tử $t$ và $1$, và $f = (1, t)$. Giới hạn của $f$ là $(1 : 0)$, và $M(0)$ biến $(1, 0)$ thành vectơ không. Đây không phải là một điểm. Giới hạn của $M(t)f = (t, t)$ là $(1 : 1)$.
4. Cho $\lambda(2, 1 + \sqrt{-5})$ là unimodular với $\lambda \in K^\times$. Khi đó $\lambda I = A$ với iđêan $I = (2, 1 + \sqrt{-5})$, nên $I = \lambda^{-1}A$ là iđêan chính. Một phần tử sinh sẽ có chuẩn là ước của $4$ và $6$, tức là chuẩn $1$ hoặc $2$. Phương trình $a^2 + 5b^2 = 2$ vô nghiệm. Chuẩn $1$ sẽ cho $I = A$. Nhưng $A/I = \mathbb{F}_2$, nên $I \ne A$.
:::

## Bài tập

::: solution exr:vlc-limits
Tại $t = 0$, điểm thứ nhất có giới hạn $(0 : 0 : 1)$. Điểm thứ hai là $(t : 1 : t^2)$ sau khi nhân với $t^2$, nên giới hạn của nó là $(0 : 1 : 0)$. Tại $t = \infty$, điểm thứ nhất là $(1 : 1/t : 1/t^2)$ với giới hạn $(1 : 0 : 0)$, và điểm thứ hai có giới hạn $(0 : 0 : 1)$.
:::

::: solution exr:vlc-reduction
Các thành phần là các số nguyên không có nhân tử chung. Vậy ta rút gọn chúng: $(0 : 0 : 1)$ modulo $2$, $(0 : 1 : 0)$ modulo $3$ và $(1 : 0 : 0)$ modulo $5$. Với phần thứ hai, giải các đồng dư thức cho từng thành phần. Vectơ $(3, 1, 4)$ là $(1, 1, 0)$ modulo $2$ và $(0, 1, 1)$ modulo $3$.
:::

::: solution exr:vlc-diagonal-line
1. Đường chéo được cho bởi $k[x, y] \to k[x]$ với $x, y \mapsto x$. Hạt nhân là $(x - y)$: modulo $x - y$, mỗi đa thức là một đa thức theo $x$.
2. Theo @prop:fpr-points, các điểm này là các điểm của $\operatorname{Spec}(\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}) = \operatorname{Spec}(\mathbb{C} \times \mathbb{C})$. Có hai điểm, $(x^2 + 1, y - x)$ và $(x^2 + 1, y + x)$. Chỉ điểm thứ nhất chứa $x - y$. Vậy một điểm trên cặp $(P, P)$ không nhất thiết nằm trên đường chéo.
:::

::: solution exr:vlc-closed-immersion
Một phép nhúng đóng $f$ là afin, nên nó là tách theo @prop:vlc-examples và @prop:vlc-separated-rules. Trên các mảnh afin nó là $\operatorname{Spec} A/I \to \operatorname{Spec} A$, nên nó có kiểu hữu hạn. Nó là đóng, vì nó là một phép đồng phôi lên một tập đóng. Mỗi phép đổi cơ sở của nó là một phép nhúng đóng (@prop:fpr-immersions), nên cũng là đóng.

Một phép nhúng mở $U \to X$ là riêng khi và chỉ khi $U$ là đóng trong $X$. Nếu nó là riêng thì ảnh là đóng. Nếu $U$ là mở và đóng thì $U \to X$ cũng là một phép nhúng đóng.
:::

::: solution exr:vlc-composition
Đường chéo của $X$ trên $Z$ là hợp thành
$$ X \xrightarrow{\ \Delta_{X/Y}\ } X \times_Y X \xrightarrow{\ i\ } X \times_Z X . $$
Trên các điểm với giá trị trong $T$, tập $(X \times_Y X)(T)$ gồm các cặp $(a, a')$ trong $(X \times_Z X)(T)$ với $f(a) = f(a')$. Vậy $i$ là phép đổi cơ sở của $\Delta_{Y/Z} : Y \to Y \times_Z Y$ dọc theo $X \times_Z X \to Y \times_Z Y$. Nó là một phép nhúng đóng, vì $g$ là tách. Cấu xạ thứ nhất là một phép nhúng đóng, vì $f$ là tách. Các phép nhúng đóng được bảo toàn khi lấy hợp thành (@prop:fpr-immersions).
:::

::: solution exr:vlc-two-planes
1. Giao là mặt phẳng bỏ đi gốc tọa độ. Các hàm của nó là $k[x, y]$, giống như của mặt phẳng. Nếu nó là afin thì phép bao hàm vào mặt phẳng sẽ là một đẳng cấu, nhưng gốc tọa độ bị thiếu. Trong một lược đồ tách trên $k$, giao của hai tập mở afin là afin (@prop:vlc-affine-intersection). Vậy $X$ không tách.
2. Cho $R = k[t]_{(t)}$, và cho $a$ là điểm $(t, t)$ của $U_1 \cap U_2$ với giá trị trong $k(t)$. Nó có một phép nâng vào $U_1$ và một phép nâng vào $U_2$. Chúng biến điểm đóng thành các gốc khác nhau.
3. Có. Lược đồ $X$ là Noether, nên mỗi cấu xạ từ $X$ là tựa tách.
:::

::: solution exr:vlc-open-point
Cho $\pi$ là một phần tử đơn trị hóa. Khi đó $K = R[1/\pi]$ được sinh bởi một phần tử. Các thớ có một điểm và không có điểm nào, nên cấu xạ là tựa hữu hạn. Ảnh là điểm tổng quát, và bao đóng của nó là $\operatorname{Spec} R$. Vậy cấu xạ không đóng.

Với $R$ tổng quát, câu trả lời là không. Cho $K$ được sinh trên $R$ bởi hữu hạn phần tử. Chúng có một mẫu số chung $g \in R$, nên $K = R_g$. Khi đó mỗi iđêan nguyên tố khác không của $R$ chứa $g$. Vậy chỉ cần tìm một vành định giá trong đó các iđêan nguyên tố khác không có giao là $(0)$.

Cho $K = k(x_1, x_2, x_3, \dots)$ với vô hạn biến. Các số mũ của một đơn thức là một dãy các số nguyên với hữu hạn số khác không. So sánh hai dãy như vậy tại chỗ cuối cùng mà chúng khác nhau. Với một đa thức $f \ne 0$, cho $v(f)$ là dãy số mũ nhỏ nhất xuất hiện trong $f$, và cho $v(f/g) = v(f) - v(g)$. Đây là một định giá, như trong @ex:dede-lex, vì tích của các hạng tử nhỏ nhất của $f$ và $g$ là hạng tử nhỏ nhất của $fg$. Cho $R$ là vành định giá của nó.

Cho $\mathfrak{p}_n$ gồm $0$ và mọi $f$ có $v(f) > m\,v(x_n)$ với mỗi số nguyên $m$. Đây là một iđêan nguyên tố của $R$, và nó chứa $x_{n + 1}$, nên nó khác $0$. Cho $f \in R$ với $f \ne 0$, và cho mọi thành phần của $v(f)$ sau chỗ thứ $n$ là $0$. Khi đó $v(f) \le m\,v(x_n)$ với một $m$ nào đó, nên $f \notin \mathfrak{p}_n$. Vậy giao của mọi $\mathfrak{p}_n$ là $(0)$.
:::

::: solution exr:vlc-proper-affine
Lược đồ $\operatorname{Spec} A$ có kiểu hữu hạn trên $k$, nên $A = k[a_1, \dots, a_m]$. Cho $a$ là một trong các $a_i$. Đồng cấu $k[x] \to A$ với $x \mapsto a$ cho $\operatorname{Spec} A \to \mathbb{A}^1_k \subset \mathbb{P}^1_k$. Theo @prop:vlc-image, ảnh là đóng trong $\mathbb{P}^1_k$. Nó không chứa $\infty$, nên nó là một tập hữu hạn các điểm đóng của $\mathbb{A}^1_k$. Cho $g \in k[x]$ là tích của các đa thức monic của chúng. Khi đó $g(a)$ nằm trong mọi iđêan nguyên tố của $A$, nên $g(a)^N = 0$ với một $N$ nào đó. Vậy $a$ là nguyên trên $k$. Một đại số được sinh bởi hữu hạn phần tử nguyên là một môđun hữu hạn.
:::

::: solution exr:vlc-image
1. Theo @eq:vlc-graph, $u$ là hợp thành của một phép nhúng đóng và một phép đổi cơ sở của $X \to S$, nên nó là tựa compact. Theo @thm:vlc-closed-image, chỉ cần $u(X)$ ổn định qua đặc biệt hóa. Cho $x \in X$ và cho $y'$ là một điểm đặc biệt hóa của $u(x)$. Theo @prop:vlc-valuation, có một vành định giá $R$ của $\kappa(x)$ và $h : \operatorname{Spec} R \to Y$ sao cho $h \circ j = u \circ i_x$ và $h$ biến điểm đóng thành $y'$. Cho $b$ là hợp thành của $h$ với $Y \to S$. Khi đó $(i_x, b)$ là một biểu đồ cho $X \to S$, và nó có một phép nâng $c$, vì $X \to S$ là riêng. Các cấu xạ $u \circ c$ và $h$ trùng nhau tại điểm tổng quát, và $Y$ là tách. Vậy $u \circ c = h$ theo @prop:vlc-agree. Khi đó $y'$ là ảnh qua $u$ của một điểm của $X$.
2. Theo @prop:vlc-image, $u(X)$ với cấu trúc rút gọn của nó là riêng trên $k$. Nó đóng trong $Y$, nên nó là afin. Theo @exr:vlc-proper-affine, nó là phổ của một đại số có số chiều hữu hạn, và phổ này có hữu hạn điểm.
:::

::: solution exr:vlc-cancel
Như trong @eq:vlc-graph, $f$ là hợp thành của đồ thị $X \to X \times_Z Y$ và phép chiếu $X \times_Z Y \to Y$. Đồ thị là một phép nhúng đóng, vì $g$ là tách. Phép chiếu là một phép đổi cơ sở của $g \circ f$, nên nó là riêng. Vậy $f$ là riêng theo @prop:vlc-proper-rules.

Để có ví dụ, cho $Y$ là đường thẳng có hai gốc, $g : Y \to \mathbb{A}^1_k$ là cấu xạ $t$, và $f$ là phép bao hàm của một trong hai đường thẳng. Khi đó $g \circ f$ là cấu xạ đồng nhất. Ảnh của $f$ là mở và trù mật, và nó không phải là $Y$. Vậy nó không đóng, và $f$ không phải là riêng.
:::

::: solution exr:vlc-g7
1. Phủ $Y$ bằng các tập mở afin $V_i = \operatorname{Spec} A_i$. Khi đó $Y \times_k Y$ được phủ bởi các $\operatorname{Spec}(A_i \otimes_k A_j)$. Vành $A_j$ nhúng vào một tích hữu hạn các trường $K_l$. Vậy $A_i \otimes_k A_j$ nhúng vào tích của các vành $A_i \otimes_k K_l$. Các vành này là rút gọn theo @prop:fpr-perfect, vì $k$ là hoàn chỉnh. Các điểm đóng là các cặp điểm đóng, vì $\kappa = k$ tại mỗi điểm đóng. Trong G7, tích $Y_0 \times Y_0$ được phủ bởi các đa tạp afin $(V_i)_0 \times (V_j)_0$, với các vành tọa độ $A_i \otimes_k A_j$. Vậy các mảnh và cách dán chúng là như nhau, và $(Y \times_k Y)_0 = Y_0 \times Y_0$ như các tiền đa tạp theo @thm:schm-varieties. Các tập đóng của $Y_0 \times Y_0$ là các tập điểm đóng của các tập đóng của $Y \times_k Y$ (@lem:schm-closed-points). Lập luận ấy cũng đúng cho $Y \times_k T$, trong đó $T$ là một lược đồ rút gọn thứ hai kiểu hữu hạn trên $k$.

Tập $\Delta(Y)$ là đóng địa phương trong $Y \times_k Y$ theo @prop:vlc-diagonal, và các điểm đóng của nó là đường chéo của $Y_0 \times Y_0$. Nếu $\Delta(Y)$ là đóng thì đường chéo của $Y_0$ là đóng. Ngược lại, cho đường chéo của $Y_0$ là đóng. Cho $W$ là bao đóng của $\Delta(Y)$, và cho $F$ là tập đóng của $Y \times_k Y$ có các điểm đóng là đường chéo của $Y_0$. Các điểm đóng của $\Delta(Y)$ là trù mật trong nó, nên $W \subseteq F$. Tập $W \setminus \Delta(Y)$ là đóng, vì $\Delta(Y)$ là mở trong bao đóng của nó. Mọi điểm đóng của $W$ nằm trong $F$, nên chúng là các cặp trên đường chéo, và chúng nằm trong $\Delta(Y)$. Vậy tập đóng $W \setminus \Delta(Y)$ không có điểm đóng nào, và nó là rỗng.

2. Theo phần 1, $Y_0$ là một đa tạp. Ta dùng định nghĩa của một đa tạp đầy đủ trong @sec:vspc-complete. Cho $T_0$ là một đa tạp với lược đồ $T$, và cho $C_0$ là một tập đóng của $Y_0 \times T_0$. Nó gồm các điểm đóng của một tập đóng $C$ của $Y \times_k T$. Ảnh $D$ của $C$ trong $T$ là đóng. Một điểm đóng của $C$ đi đến một điểm đóng của $T$. Cho $t$ là một điểm đóng của $D$. Các điểm của $C$ trên $t$ tạo thành một tập đóng khác rỗng của $Y \times_k T$, nên tập ấy có một điểm đóng. Vậy ảnh của $C_0$ là tập các điểm đóng của $D$, và nó đóng trong $T_0$.
:::

::: solution exr:vlc-dvr-not-enough
1. Các vành $V_n = k[x^{1/n}]_{(x^{1/n})}$ là các vành định giá rời rạc với phần tử đơn trị hóa $x^{1/n}$. Nếu $n$ là ước của $m$ thì $V_n \subseteq V_m$, và $V_m$ trội hơn $V_n$. Mỗi $f \in K^\times$ nằm trong một $k(x^{1/n})$ nào đó, và $f$ hoặc $f^{-1}$ nằm trong $V_n$. Vậy $V$ là một vành định giá của $K$. Cho $v(f) = \operatorname{ord}(f)/n$, với cấp lấy trong $V_n$. Số này không phụ thuộc vào $n$, và các giá trị của nó là mọi số hữu tỉ. Với $f \in V$ mà $f \ne 0$, có một $N$ với $v(x^N) = N \ge v(f)$. Vậy $f$ là ước của $x^N$ trong $V$, và mỗi iđêan nguyên tố khác không của $V$ chứa $x$. Ta cũng có $1/f = (x^N/f)\,x^{-N}$ nằm trong $V[1/x]$, nên $K = V[1/x]$. Vậy $j$ là phép nhúng mở của $D(x)$, và nó có kiểu hữu hạn.
2. Cho $D$ là một vành định giá rời rạc với định giá $w$ và trường các thương $L$. Một biểu đồ là một đồng cấu $\varphi : K \to L$ với $\varphi(V) \subseteq D$. Với mỗi $n$ ta có $w(\varphi(x)) = n \cdot w(\varphi(x^{1/n}))$. Vậy số nguyên $w(\varphi(x))$ chia hết cho mọi $n$, và nó là $0$. Khi đó $\varphi(x)$ là một phần tử khả nghịch của $D$, và $\varphi(K) = \varphi(V[1/x]) \subseteq D$. Đây là một phép nâng, và nó là phép nâng duy nhất, vì $D \to L$ là đơn ánh.
3. Ảnh của $j$ là điểm tổng quát, và ảnh này không đóng. Hoặc lấy biểu đồ với vành $V$ và hai cấu xạ đồng nhất: nó không có phép nâng. Vành $V$ không phải là Noether, vì iđêan gồm các phần tử có $v > 0$ không hữu hạn sinh. Vậy cơ sở không phải là Noether địa phương. Mọi giả thiết khác đều đúng.
:::

::: solution exr:vlc-plane
Cho $w$ là một thác triển. Trên đường thẳng $\mathbb{A}^1_k \to \mathbb{A}^2_k$, $s \mapsto (s, 0)$, cấu xạ là hằng với giá trị $(1 : 0)$ khi $s \ne 0$. Theo @prop:vlc-agree, nó là hằng trên cả đường thẳng, nên $w(0) = (1 : 0)$. Trên đường thẳng $s \mapsto (0, s)$ ta được $w(0) = (0 : 1)$. Đây là một mâu thuẫn.

Chứng minh của định lý không dùng được ở bước “một phép nâng tại mỗi điểm bị thiếu”. Vành địa phương tại gốc tọa độ có số chiều $2$. Nó không phải là một vành định giá, vì cả $x/y$ và $y/x$ đều không nằm trong nó.
:::

::: solution exr:vlc-valuations
Cho $K = k(t)$. Vành địa phương tại điểm tổng quát là $K$. Tại một điểm đóng, vành địa phương là một địa phương hóa của $k[t]$ hoặc $k[1/t]$ tại một iđêan nguyên tố khác không. Vậy nó là một vành định giá rời rạc với trường các thương $K$.

Cho $V$ là một vành định giá của $K$ với $k \subseteq V$. Điểm tổng quát cho $a : \operatorname{Spec} K \to \mathbb{P}^1_k$. Vì $\mathbb{P}^1_k$ là riêng trên $k$, có đúng một phép nâng $c : \operatorname{Spec} V \to \mathbb{P}^1_k$. Cho $x$ là ảnh của điểm đóng. Khi đó $V$ trội hơn $O = \mathcal{O}_{\mathbb{P}^1_k, x}$. Vành $O$ là một vành định giá, nên $V = O$ theo lập luận sau @eq:vlc-domination. Nếu $\mathcal{O}_{\mathbb{P}^1_k, x} = \mathcal{O}_{\mathbb{P}^1_k, y} = V$ thì các cấu xạ chính tắc của $x$ và $y$ là hai phép nâng cho $V$. Chúng bằng nhau, nên $x = y$.
:::

::: solution exr:vlc-curves-isomorphic
Cho $K$ là trường hàm chung. Điểm tổng quát của $C'$ cho một cấu xạ $\operatorname{Spec} K \to C'$ trên $k$. Vành địa phương của $C$ tại điểm tổng quát của nó là $K$. Theo @lem:vlc-spread, cấu xạ thác triển lên một tập mở khác rỗng $U$ của $C$, và theo @thm:vlc-extend, nó thác triển thành một cấu xạ $u : C \to C'$. Theo cùng cách đó ta được $u' : C' \to C$. Hợp thành $u' \circ u$ trùng với cấu xạ đồng nhất của $C$ tại điểm tổng quát, nên nó là cấu xạ đồng nhất theo @prop:vlc-agree. Điều tương tự đúng cho $u \circ u'$.
:::

::: solution exr:vlc-quasi-finite
Một cấu xạ riêng là tách, nên @thm:mph-zariski cho $f = g \circ j$ với một phép nhúng mở $j : X \to \overline{X}$ và một cấu xạ hữu hạn $g$. Vì $g$ là tách và $f$ là riêng, $j$ là riêng theo @exr:vlc-cancel. Vậy $j(X)$ là mở và đóng trong $\overline{X}$, và $j$ là một phép nhúng đóng (@exr:vlc-closed-immersion). Các phép nhúng đóng là hữu hạn, và một hợp thành của các cấu xạ hữu hạn là hữu hạn.

Để có ví dụ, lấy hợp rời của $\mathbb{A}^1_k \setminus \{0\}$ và $\mathbb{A}^1_k$ với cấu xạ của nó đến $\mathbb{A}^1_k$. Các thớ có một hoặc hai điểm. Phần $\mathbb{A}^1_k \setminus \{0\}$ là đóng, và ảnh của nó không đóng. Vậy cấu xạ không hữu hạn.
:::

::: solution exr:vlc-random
Nhân với một mẫu số chung rồi chia cho ước chung lớn nhất.

```go file=examples/G13/limits/limits.go region=primitive
// Primitive returns integers without a common factor that give the same point of projective space over Q as a.
func Primitive(a []*big.Rat) []*big.Int {
    d, g := big.NewInt(1), new(big.Int)
    for _, x := range a { // d becomes a common denominator
        d.Mul(d, new(big.Int).Div(x.Denom(), new(big.Int).GCD(nil, nil, d, x.Denom())))
    }
    z := make([]*big.Int, len(a))
    for i, x := range a {
        z[i] = new(big.Int).Mul(x.Num(), new(big.Int).Div(d, x.Denom()))
        g.GCD(nil, nil, g, new(big.Int).Abs(z[i]))
    }
    for i := range z {
        z[i].Quo(z[i], g)
    }
    return z
}
```

Phép rút gọn của vectơ này khác $0$ modulo mọi số nguyên tố. Phép kiểm tra `TestReduceCommonDenominator` thực hiện $1000$ phép so sánh và không tìm thấy sự khác nhau nào. Nói chung hai vectơ khác nhau một nhân tử trong $\mathbb{F}_p^\times$. Vectơ thứ nhất là vectơ thứ hai nhân với một số hữu tỉ khả nghịch trong $\mathbb{Z}_{(p)}$. Vì vậy phép kiểm tra so sánh các tích $a_ib_j$ và $a_jb_i$ modulo $p$, và nó kiểm tra rằng cả hai vectơ khác $0$.
:::

::: solution exr:vlc-lean
Trong Mathlib, `IsProper` mở rộng ba lớp `IsSeparated`, `UniversallyClosed` và `LocallyOfFiniteType`. Điều kiện còn thiếu “tựa compact” là một hệ quả của lớp thứ hai. Với phần thứ nhất, đường chéo của một đơn cấu là một đẳng cấu, như trong @prop:vlc-examples. Với phần thứ hai, mỗi phép đổi cơ sở `f'` là một phép nhúng đóng, nên nó là một ánh xạ đóng.

```lean
import Mathlib.AlgebraicGeometry.Morphisms.Proper

open AlgebraicGeometry CategoryTheory Limits

theorem isProper_of_isClosedImmersion' {X Y : Scheme} (f : X ⟶ Y) [IsClosedImmersion f] :
    IsProper f := by
  have separated : IsSeparated f :=
    ⟨by
      -- a closed immersion is a monomorphism, so its diagonal is an isomorphism
      have : IsIso (pullback.diagonal f) := inferInstance
      infer_instance⟩
  have closed : UniversallyClosed f :=
    ⟨fun _ _ _ _ f' h ↦
      have : IsClosedImmersion f' := MorphismProperty.of_isPullback h.flip inferInstance
      f'.isClosedEmbedding.isClosedMap⟩
  have finiteType : LocallyOfFiniteType f := inferInstance
  exact { separated, closed, finiteType with }
```
:::
