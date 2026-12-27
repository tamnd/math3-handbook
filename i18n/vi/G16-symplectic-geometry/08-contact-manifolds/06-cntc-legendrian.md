---
title: "Các đường cong Legendre"
source: content/G16-symplectic-geometry/08-contact-manifolds/06-cntc-legendrian.md
source_hash: "ca4bdee7"
translator: agent
reviewed_by: ""
---

Không có mặt nào tiếp xúc với các mặt phẳng của một cấu trúc tiếp xúc trong số chiều $3$, nhưng có nhiều đường cong như vậy. Đường đi của một chiếc giày trượt trong không gian các vị trí của nó là một ví dụ. Một đa tạp con có thể lớn đến đâu nếu nó tiếp xúc với $\xi$? Và các đường cong đóng loại này biết gì về $\xi$?

::: definition def:cntc-legendrian (Đa tạp con Legendre) {lean="none: Mathlib has no contact manifolds"}
Cho $\xi = \ker\alpha$ là một cấu trúc tiếp xúc trên một đa tạp $N$ có số chiều $2n + 1$. Một **đa tạp con Legendre** là một đa tạp con $L$ có số chiều $n$ với $T_xL \subset \xi_x$ với mọi $x \in L$.
:::

Số chiều $n$ là lớn nhất có thể. Nếu $L$ tiếp xúc với $\xi$ thì $\alpha|_L = 0$, nên $d\alpha|_L = 0$. Vậy $T_xL$ là một không gian con đẳng hướng của không gian symplectic $(\xi_x, d\alpha)$, không gian này có số chiều $2n$. Trong trường hợp $\dim L = n$, nó là Lagrange. Định nghĩa chỉ phụ thuộc vào $\xi$. Với một hàm $f$ trên $Q$, các điểm $(x, df_x, f(x))$ tạo thành một đa tạp con Legendre của $J^1Q$ với dạng $dz - \lambda$, vì $\lambda$ kéo lùi thành $df$.

## Lân cận của một đa tạp con Legendre

Ở gần một điểm, mọi cấu trúc tiếp xúc trông giống nhau. Định lý tiếp theo nói điều này dọc theo toàn bộ một đa tạp con Legendre.

::: theorem thm:cntc-legendrian-neighborhood (Lân cận của một đa tạp con Legendre) {lean="none: Mathlib has no contact manifolds and no tubular neighborhood theorem"}
Cho $L$ là một đa tạp con Legendre đóng của $N$, và cho $\alpha$ là một dạng tiếp xúc với $\xi = \ker\alpha$. Có một vi phôi $\Phi$ từ một lân cận của $L \times \{0\} \times \{0\}$ trong $J^1L = T^*L \times \mathbb{R}$ lên một lân cận của $L$ trong $N$ với
$$ \Phi^*\alpha = dz - \lambda , \qquad \Phi(x, 0, 0) = x \quad (x \in L) . $$ {#eq:cntc-legendrian-neighborhood}
:::

::: proof
Ta dựng một siêu mặt chứa $L$, áp dụng định lý Weinstein trong nó, và dùng dòng Reeb cho hướng cuối cùng.

*Bước 1: siêu mặt.* Với $x \in L$ cho $N_x$ là phần bù trực giao của $T_xL$ trong $\xi_x$, đối với một mêtric Riemann nào đó. Các không gian $N_x \oplus \mathbb{R}R(x)$ tạo thành một phần bù của $TL$. Theo @thm:darb-tubular, ánh xạ mũ đưa các vectơ nhỏ của phần bù này vi phôi lên một lân cận của $L$. Cho $\Sigma$ là ảnh của các vectơ nhỏ trong các không gian $N_x$. Đây là một đa tạp con có số chiều $2n$ chứa $L$, và $T_x\Sigma = \xi_x$ với $x \in L$.

*Bước 2: định lý Weinstein.* Cho $\beta = \alpha|_\Sigma$. Dạng $d\beta$ không suy biến tại các điểm của $L$, nên nó là symplectic trên $\Sigma$ nếu ta lấy $\Sigma$ nhỏ. Theo nhận xét sau định nghĩa, $L$ là Lagrange trong $(\Sigma, d\beta)$. Vậy @thm:lagr-weinstein cho một vi phôi $\chi$ từ một lân cận $V$ của lát cắt không trong $T^*L$ lên một lân cận của $L$ trong $\Sigma$, với $\chi^*d\beta = -d\lambda$ và $\chi(x, 0) = x$. Ta có thể lấy $V$ sao cho cùng với $(x, p)$ nó chứa mọi điểm $(x, tp)$, $0 \le t \le 1$.

*Bước 3: tọa độ cuối cùng.* Dạng $\chi^*\beta + \lambda$ trên $V$ là đóng. Hạn chế của nó lên lát cắt không là $\alpha|_L = 0$. Theo @lem:darb-relative-poincare, với các ánh xạ $(x, p) \mapsto (x, h(t)p)$ cho hàm bậc thang trơn $h$ của @lem:pou-step, có một hàm $f$ trên $V$ với $df = \chi^*\beta + \lambda$ và $f(x, 0) = 0$. Cho $\varphi_s$ là dòng của $R$, và đặt
$$ \Phi(x, p, z) = \varphi_{z - f(x, p)}\big(\chi(x, p)\big) . $$
Nó được xác định ở gần $z = 0$, $p = 0$. Dòng của $R$ giữ nguyên $\alpha$, và $\alpha(R) = 1$. Vậy $(s, x, p) \mapsto \varphi_s(\chi(x, p))$ kéo lùi $\alpha$ thành $ds + \chi^*\beta$. Với $s = z - f$, dạng này trở thành $dz - df + \chi^*\beta = dz - \lambda$.

*Bước 4: một vi phôi.* Ánh xạ $\Phi$ kéo lùi dạng thể tích $\alpha \wedge (d\alpha)^n$ thành một dạng không có không điểm. Vậy đạo hàm của nó là một đẳng cấu tại mỗi điểm. Vì $\Phi(x, 0, 0) = x$ và $L$ compact, $\Phi$ là đơn ánh ở gần $L \times \{0\} \times \{0\}$, theo lập luận trong phần 3 của @prop:cntc-contact-type.
:::

Vậy một đa tạp con Legendre đóng không có bất biến nào ở gần nó, trừ chính hình dạng của nó như một đa tạp. Với một đường cong Legendre đóng, mô hình là $J^1S^1$, và mọi điều thú vị nằm ở cách đường cong nằm trong $N$.

## Các hình chiếu front

Bây giờ cho $N = \mathbb{R}^3$ với $\alpha_0 = dz - p \, dq$. Một đường cong $(q, p, z)$ là Legendre đúng khi $z' = pq'$. **Phép chiếu front** (front projection) là ánh xạ $(q, p, z) \mapsto (q, z)$, và ảnh của một đường cong Legendre là *hình chiếu front* của nó. Tọa độ mà ta bỏ đi trở lại dưới dạng độ dốc:
$$ p = \frac{dz}{dq} . $$ {#eq:cntc-front}
Điều này có ba hệ quả.

- Một hình chiếu front không có tiếp tuyến thẳng đứng, vì $p$ hữu hạn.
- Ở nơi mà $q' = 0$ thì cũng có $z' = 0$, và khi đó $p' \ne 0$ với một đường cong có đạo hàm không bao giờ bằng $0$. Nếu $q'' \ne 0$ ở đó thì hình chiếu front có một *điểm lùi*. Mô hình là $q = t^2$, $p = t$, $z = \frac23t^3$. Hình chiếu front quay ngược lại theo $q$, và hai nhánh của nó có một tiếp tuyến chung.
- Định hướng của $\mathbb{R}^3$ là định hướng của $\alpha_0 \wedge d\alpha_0 = dq \wedge dp \wedge dz$. Nếu ta vẽ $q$ sang phải và $z$ lên trên thì hướng về phía người đọc là $-p$. Vậy tại một điểm bắt chéo, sợi có độ dốc nhỏ hơn nằm ở phía trước.

Ta chỉ vẽ các hình chiếu front có hữu hạn điểm lùi, tại đó $q'' \ne 0$, và có hữu hạn điểm bắt chéo, tại đó hai sợi có độ dốc khác nhau gặp nhau ở cách xa các điểm lùi. @fig:cntc-fronts cho thấy bốn hình chiếu như vậy. Một hình chiếu front không có chỗ ngắt tại các điểm bắt chéo cũng không mất gì: các độ dốc nói sợi nào nằm ở phía trước. Đường cong trong (a) là
$$ q = \cos t , \qquad p = \sin 2t , \qquad z = -\tfrac23\sin^3t . $$ {#eq:cntc-unknot}

::: figure fig:cntc-fronts {fig=g16-cntc-fronts width=1.0}
Bốn hình chiếu front, với $q$ sang phải và $z$ lên trên. Tại một điểm bắt chéo, sợi có độ dốc nhỏ hơn nằm ở phía trước. (a) Một nút tầm thường với hai điểm lùi. (b) Một nút tầm thường có thêm một đoạn răng cưa, nên có bốn điểm lùi. (c) Một nút ba lá phải với bốn điểm lùi và ba điểm bắt chéo. (d) Một nút ba lá trái với bốn điểm lùi và bốn điểm bắt chéo.
:::

## Mỗi nút có một nút Legendre ở gần

Một *nút* là ảnh của một phép nhúng trơn $K \colon \mathbb{R}/\mathbb{Z} \to \mathbb{R}^3$. Hai nút là *đẳng luân* với nhau nếu một họ trơn các phép nhúng nối chúng. Điều kiện $z' = pq'$ có thể hạn chế loại của một nút không? Không: các đoạn răng cưa cho mọi độ cao mà ta cần.

::: proposition prop:cntc-legendrian-approximation (Xấp xỉ Legendre) {lean="none: Mathlib has no contact manifolds and no isotopies of knots"}
Cho $K$ là một nút trong $\mathbb{R}^3$ và $\delta > 0$. Có một nút Legendre $L$, với một tham số hóa bởi $\mathbb{R}/\mathbb{Z}$, sao cho $|L(t) - K(t)| < \delta$ với mọi $t$. Hơn nữa, $L$ và $K$ được nối bởi một phép đẳng luân các nút $K_\tau$ với $|K_\tau(t) - K(t)| < \delta$ với mọi $\tau$ và $t$.
:::

Đường cong $L$ đi theo hình chiếu của $K$ lên mặt phẳng của $q$ và $p$. Khi đó điều kiện $z' = pq'$ xác định độ cao của nó, và nói chung độ cao này sai. Các vòng nhỏ trong mặt phẳng của $q$ và $p$ sửa lại độ cao. Một lượt của một vòng có hai điểm với $q' = 0$, nên nó là một đoạn răng cưa của hình chiếu front, như trong @fig:cntc-zigzag.

::: proof
*Bước 1: một phép chiếu tốt.* Cho $c = (q, p)$ là hình chiếu của $K$ dọc theo trục $z$. Ta có thể giả sử rằng $c' \ne 0$ ở mọi nơi, và rằng $c$ có hữu hạn điểm kép, tại đó nó tự cắt một cách hoành. Để có điều này, ta xét ánh xạ $(s, t) \mapsto (K(t) - K(s))/|K(t) - K(s)|$ với $s \ne t$ và ánh xạ $K'/|K'|$, cả hai có giá trị trong $S^2$. Theo @thm:pou-sard có các hướng $u$ gần trục $z$ tùy ý sao cho $u$ và $-u$ là các giá trị chính quy của cả hai. Một ánh xạ tuyến tính $A$ gần ánh xạ đồng nhất đưa $u$ về trục $z$. Ta thay $K$ bằng $AK$, và các ánh xạ $(1 - \tau)\,\mathrm{id} + \tau A$ cho phép đẳng luân. Vì $c$ là đơn ánh ở gần mỗi tham số, các điểm kép ở cách xa $s = t$, và chỉ có hữu hạn điểm kép. Vậy có một $g > 0$ với $|z(s) - z(t)| \ge g$ nếu $c(s) = c(t)$ và $s \ne t$.

Ta dùng *khe* này nhiều lần: nếu $\hat z$ là một hàm với $|\hat z - z| < g/2$ thì $(c, \hat z)$ là một nút. Các độ cao $(1 - \tau)z + \tau\hat z$ nối nó với $K$ bằng một phép đẳng luân.

*Bước 2: đường nâng và các sai số của nó.* Chọn các điểm $s_0 < s_1 < \dots < s_m = s_0 + 1$ sao cho không có $c(s_i)$ nào là điểm kép. Ở gần mỗi $s_i$, ta thay $c$ bằng đa thức Taylor bậc nhất của nó, với một hàm cắt. Thay đổi của $c$ và của $c'$ là nhỏ tùy ý. Vậy $K$ vẫn là một nút, đẳng luân với nút cũ, và khe vẫn ít nhất là $g/2$. Bây giờ $c$ là một đoạn thẳng ở gần mỗi $s_i$. Cho
$$ e_i = \int_{s_{i-1}}^{s_i}(z' - pq') \, ds . $$
Bắt đầu tại $s_0$ với độ cao $z(s_0)$ và đi theo nghiệm của $\hat z' = pq'$ dọc theo $c$. Tại $s_1$, độ cao này khác $z(s_1)$ một lượng $-e_1$. Nếu tại đó ta có thể nâng nó lên $e_1$, và tương tự tại mỗi $s_i$ nâng lên $e_i$, thì đường cong khép kín tại $s_m$. Sai số giữa hai điểm nhiều nhất là $C\max(s_i - s_{i-1})$ với $C = 2\max|z' - pq'|$. Ta chọn các điểm gần nhau đến mức sai số này nhỏ hơn $\delta/4$ và $g/8$.

*Bước 3: các vòng.* Cố định $i$ và giả sử $e_i > 0$. Ánh xạ $(q, p, z) \mapsto (q - q_0, \, p - p_0, \, z - z_0 - p_0(q - q_0))$ giữ nguyên $\alpha_0$, nên ta dời điểm về gốc tọa độ. Với $v = z - \frac12qp$ ta được $\alpha_0 = dv + \frac12(q \, dp - p \, dq)$. Dạng này không thay đổi dưới các phép quay của mặt phẳng. Vậy có các tọa độ $(x, y)$ của mặt phẳng mà trong đó $c$ chạy dọc theo trục $x$ sang phải, và trên một đường cong Legendre
$$ v' = \tfrac12(yx' - xy') . $$ {#eq:cntc-loop}
Trên trục $x$, $v$ là hằng. Một vòng khép kín thay đổi $v$ một lượng bằng diện tích mà nó bao quanh, và một vòng theo chiều kim đồng hồ nâng nó lên.

Ta rời trục ở gần $0$, chạy $N$ lần theo chiều kim đồng hồ quanh một đường tròn có bán kính $r$ tiếp xúc với trục tại $0$, và đi tiếp dọc theo trục. Đường cong này trơn, trừ các bước nhảy của độ cong của nó giữa $0$ và $-1/r$. Ta thay độ cong bằng một hàm trơn của độ dài cung, đối xứng qua trung điểm, chỉ khác hàm cũ ở gần các bước nhảy, và có cùng tích phân $-2\pi N$. Tiếp tuyến tại trung điểm là nằm ngang. Vậy phép đối xứng qua đường thẳng đứng đi qua trung điểm biến đường cong mới thành chính nó, và đường cong trở lại trục với hướng của trục. Nó gần đường cong cũ tùy ý, cùng với vectơ tiếp tuyến đơn vị của nó. Vậy nó nâng $v$ lên gần bằng $N\pi r^2$. Một phép co giãn với một hệ số gần $1$ làm cho lượng này đúng bằng $e_i$, với $r = \sqrt{e_i/(N\pi)}$. Nếu $N$ lớn thì $r$ nhỏ. Với $e_i < 0$ ta chạy ngược chiều kim đồng hồ, và với $e_i = 0$ ta không làm gì.

*Bước 4: nhúng và đẳng luân.* Lấy $r$ nhỏ đến mức đĩa $D_i$ có bán kính $3r$ quanh $c(s_i)$ chỉ gặp $c$ theo một đoạn thẳng. Cho $L$ là đường cong Legendre với mọi vòng. Ta so sánh nó với đường cong $\hat K = (c, \hat z)$. Ở đây $\hat z$ là độ cao của $L$ ở ngoài các đĩa, và trong $D_i$ tọa độ $v$ đi đơn điệu đến giá trị mới của nó. Theo bước 2, và vì các độ cao trong các đĩa khác nhau ít, $|\hat z - z| < g/4$ với $N$ lớn. Vậy $\hat K$ là một nút, đẳng luân với $K$.

Trong $D_i$ đặt $m = \pm v + \mu x$ với dấu của $e_i$ và $\mu = r/2$. Trên các đoạn thẳng, $m' = \mu$ trên mỗi đơn vị độ dài. Trên đường tròn với góc $\phi$ tính từ điểm $0$, ta có $\pm v' = \frac12r^2(1 - \cos\phi)$ và $x' = r\cos\phi$. Vậy
$$ \frac{dm}{d\phi} = \tfrac12r^2(1 - \cos\phi) + \tfrac12r^2\cos\phi = \tfrac12r^2 > 0 . $$
Vòng trơn gần các đường tròn cùng với tiếp tuyến của nó, nên $m$ cũng tăng dọc theo nó. Nó cũng tăng dọc theo $\hat K$. Vậy ta có thể dùng $m$ làm tham số trên cả hai sợi trong $D_i$. Chúng có cùng các đầu mút. Ta nội suy tuyến tính theo $(x, y, v)$ giữa các điểm có cùng $m$. Vì $m$ là một hàm tuyến tính, mỗi đường cong của họ có $m$ làm tham số của nó, nên nó không tự cắt. Nó luôn nằm phía trên đĩa lồi $D_i$, nơi không có sợi nào khác. Vậy $L$ là một nút, đẳng luân với $\hat K$. Mọi điểm phía trên $D_i$ luôn ở gần $K(s_i)$, và với các cách chọn đủ mịn, mọi khoảng cách nhỏ hơn $\delta$.
:::

::: figure fig:cntc-zigzag {fig=g16-cntc-zigzag width=0.95}
Xấp xỉ bằng một hình chiếu front. (a) Một đoạn của một đường cong, vẽ nét đứt, trong mặt phẳng của $q$ và $z$, với $p = 0$ dọc theo nó. Hình chiếu front có nhiều đoạn răng cưa, và mọi độ dốc của nó đều nhỏ. (b) Một lượt của một vòng theo chiều kim đồng hồ trong mặt phẳng của $q$ và $p$. Nó nâng $z$ lên một lượng bằng diện tích được bao quanh. Các điểm đánh dấu $q' = 0$, tức là các điểm lùi của hình chiếu front.
:::

## Hai số của một nút Legendre

Một phép đẳng luân qua các nút Legendre là một quan hệ mạnh hơn một phép đẳng luân. Hai số nguyên cho thấy sự khác biệt. Số thứ nhất đếm xem các mặt phẳng xoay như thế nào dọc theo nút. Nó dùng *số móc nối* của hai nút rời nhau $K$ và $K'$ có định hướng. Đây là bậc (@def:drc-degree) của ánh xạ
$$ \Gamma \colon \mathbb{R}/\mathbb{Z} \times \mathbb{R}/\mathbb{Z} \to S^2 , \qquad \Gamma(s, t) = \frac{K'(t) - K(s)}{|K'(t) - K(s)|} , $$ {#eq:cntc-linking}
và ta viết nó là $\operatorname{lk}(K, K')$. Nó không thay đổi khi hai nút di chuyển và luôn rời nhau.

::: lemma lem:cntc-linking (Đếm các điểm bắt chéo) {lean="none: Mathlib has no degree of a map between manifolds"}
Vẽ $K$ và $K'$ nhìn từ hướng $u$, và giả sử $K$ và $K'$ cắt nhau một cách hoành trong hình vẽ. Gọi một điểm bắt chéo là *dương* nếu phép quay ngắn nhất từ hướng của sợi ở phía trước đến hướng của sợi ở phía sau là ngược chiều kim đồng hồ, và là *âm* nếu ngược lại. Khi đó $\operatorname{lk}(K, K')$ bằng một nửa số điểm bắt chéo dương của $K$ với $K'$ trừ đi một nửa số điểm bắt chéo âm.
:::

::: proof
Cho $u$ chỉ về phía người đọc. Các điểm với $\Gamma = u$ là các điểm bắt chéo mà tại đó $K'$ nằm trước $K$. Tại một điểm như vậy, $d\Gamma(\partial_s)$ và $d\Gamma(\partial_t)$ là các bội dương của $-\dot K$ và $\dot K'$, sai khác các bội của $u$. Vậy $u$ là một giá trị chính quy tại điểm này, và dấu của định thức Jacobi là dấu của $\det(u, -\dot K, \dot K') = \det(\dot K', \dot K, u)$. Đây là dấu của điểm bắt chéo. Theo @prop:drc-degree-count, bậc là tổng các dấu của các điểm bắt chéo này. Giá trị $-u$ cho các điểm bắt chéo mà tại đó $K$ nằm trước $K'$. Ở đó dấu là dấu của $\det(-u, -\dot K, \dot K') = \det(\dot K, \dot K', u)$, một lần nữa là dấu của điểm bắt chéo. Bậc bằng một nửa của hai tổng cộng lại.
:::

Trong một hình chiếu front của một đường cong Legendre, sợi ở phía trước có độ dốc nhỏ hơn. Vậy một điểm bắt chéo là dương nếu cả hai sợi chạy sang phải hoặc cả hai chạy sang trái, và là âm nếu ngược lại. *Số vặn* $w$ của một hình chiếu front của một nút là số các điểm bắt chéo dương của nó trừ đi số các điểm bắt chéo âm. Nó không phụ thuộc vào định hướng của nút.

::: definition def:cntc-tb (Số Thurston-Bennequin và chỉ số quay) {lean="none: Mathlib has no linking numbers"}
Cho $L$ là một nút Legendre trong $(\mathbb{R}^3, \alpha_0)$ với một định hướng.

1. **Số Thurston-Bennequin** là $\operatorname{tb}(L) = \operatorname{lk}(L, L + \varepsilon\partial_z)$ với $\varepsilon > 0$ nhỏ, trong đó $L + \varepsilon\partial_z$ là $L$ được dòng Reeb dời đi trong thời gian $\varepsilon$.
2. *Chỉ số quay* $\operatorname{rot}(L)$ là số vòng quay của vectơ $(q', p')$ dọc theo $L$, với chiều ngược chiều kim đồng hồ là dương.
:::

Với $\varepsilon$ nhỏ, hai nút rời nhau, vì $R$ hoành với $L$ và $L$ được nhúng và compact. Vậy $\operatorname{tb}$ được định nghĩa tốt, và nó giữ nguyên dưới một phép đẳng luân qua các nút Legendre. Định hướng kia của $L$ đổi chiều cả hai sợi của mỗi điểm bắt chéo, và do đó nó không thay đổi $\operatorname{tb}$. Vectơ $(q', p')$ gồm các tọa độ của $L'$ trong cơ sở $\partial_q + p\partial_z$, $\partial_p$ của $\xi$, trên đó $d\alpha_0$ bằng $1$. Nó không bao giờ bằng $0$, nên $\operatorname{rot}$ là một số nguyên có cùng tính bất biến. Định hướng kia đổi dấu của nó.

::: proposition prop:cntc-tb-front (Hai số đọc từ một hình chiếu front) {lean="none: Mathlib has no linking numbers"}
Cho hình chiếu front của $L$ có số vặn $w$ và $k$ điểm lùi. Cho $k_-$ là số các điểm lùi mà $L$ đi qua theo chiều xuống, và $k_+$ là số các điểm lùi mà nó đi qua theo chiều lên. Khi đó
$$ \operatorname{tb}(L) = w - \frac{k}{2} , \qquad \operatorname{rot}(L) = \frac{k_- - k_+}{2} . $$ {#eq:cntc-tb-front}
:::

::: proof
*Công thức thứ nhất.* Hình chiếu front của $L + \varepsilon\partial_z$ là hình chiếu front của $L$ được dời lên $\varepsilon$. Với $\varepsilon$ nhỏ, hai hình chiếu front chỉ gặp nhau ở gần các điểm bắt chéo và các điểm lùi. Ở gần một điểm bắt chéo của các sợi $A$ và $B$ có hai điểm bắt chéo, một của $A$ với bản đã dời của $B$ và một của $B$ với bản đã dời của $A$. Cả hai có dấu của điểm bắt chéo cũ.

Ở gần một điểm lùi, cho $z_1 \ge z_2$ là các độ cao của hai nhánh như các hàm của $q$. Nhánh 2 đã dời gặp nhánh 1 ở nơi mà $z_1 - z_2 = \varepsilon$. Đạo hàm của $z_1 - z_2$ là hiệu của các độ dốc $p$. Nó khác $0$, vì $p$ đơn điệu ngặt theo tham số ở gần điểm lùi. Vậy có đúng một điểm bắt chéo, và nó là hoành. Một nhánh chạy sang phải và nhánh kia chạy sang trái, nên điểm bắt chéo là âm. Theo @lem:cntc-linking, $\operatorname{tb}(L) = \frac12(2w - k)$.

*Công thức thứ hai.* Vectơ $(q', p')$ đi qua trục thẳng đứng đúng tại các điểm lùi. Một vòng quay đầy đủ có hai lần đi qua như vậy, nên $\operatorname{rot}$ bằng một nửa số lần đi qua ngược chiều kim đồng hồ trừ đi một nửa số lần đi qua theo chiều kim đồng hồ. Lấy một điểm lùi mà tại đó $q'$ đổi từ dương sang âm. Đó là một điểm lùi ở đầu bên phải của các nhánh của nó, và ở đó $(q', p')$ quay ngược chiều kim đồng hồ đúng khi $p' > 0$. Khi đó $L$ rời đi dọc theo nhánh có độ dốc lớn hơn. Ở bên trái điểm lùi, đó là nhánh dưới. Vậy $L$ chạy xuống. Với một điểm lùi ở đầu bên trái, $q'$ đổi từ âm sang dương, và ngược chiều kim đồng hồ nghĩa là $p' < 0$. Khi đó $L$ rời đi dọc theo nhánh có độ dốc nhỏ hơn, và đó lại là nhánh dưới.
:::

Hình vẽ cho các giá trị đầu tiên. Trong (a) có hai điểm lùi và không có điểm bắt chéo, một điểm lùi được đi qua theo chiều xuống và một theo chiều lên, nên $\operatorname{tb} = -1$ và $\operatorname{rot} = 0$. Trong (b) có bốn điểm lùi, ba điểm theo cùng một chiều. Vậy $\operatorname{tb} = -2$ và $\operatorname{rot} = \pm1$, với dấu tùy theo định hướng. Các nút (a) và (b) đẳng luân với nhau, nhưng không qua các nút Legendre. Trong (c) cả ba điểm bắt chéo là dương, nên $\operatorname{tb} = 3 - 2 = 1$ và $\operatorname{rot} = 0$. Trong (d) cả bốn điểm bắt chéo là âm, nên $\operatorname{tb} = -4 - 2 = -6$ và $\operatorname{rot} = \pm1$. Chương trình trong `examples/G16/contact` tính cả hai số từ một danh sách các điểm lùi và các điểm bắt chéo.

Một đoạn răng cưa làm cho $\operatorname{tb}$ nhỏ hơn. Nó có thể lớn không? Mỗi nút là biên của một mặt compact liên thông có định hướng trong $\mathbb{R}^3$. *Giống* $g$ của nút là số quai nhỏ nhất có thể của một mặt như vậy. *Bất đẳng thức Bennequin*, mà ta phát biểu không chứng minh [@bennequin1983; @etnyre2005], nói rằng
$$ \operatorname{tb}(L) + |\operatorname{rot}(L)| \le 2g - 1 . $$ {#eq:cntc-bennequin}
Với nút tầm thường $g = 0$, nên $\operatorname{tb} \le -1$, và hình chiếu front (a) là tốt nhất. Một nút ba lá có giống $1$, nên $\operatorname{tb} \le 1$, và hình chiếu front (c) là tốt nhất cho nút ba lá phải. Với nút ba lá trái, bất đẳng thức không phải là tốt nhất có thể. Giá trị lớn nhất là $-6$, như trong (d), điều này ta cũng chỉ phát biểu [@etnyre2005]. Vậy cấu trúc tiếp xúc phân biệt một nút với ảnh gương của nó.

::: check chk:cntc-legendrian
1. Kiểm tra rằng @eq:cntc-unknot là Legendre, và tìm các điểm lùi của nó.
2. Vì sao không có đường cong Legendre đóng nào mà hình chiếu front của nó không có điểm lùi?
3. Đưa hai đoạn răng cưa vào hình chiếu front (a), không tạo ra điểm bắt chéo. Tính $\operatorname{tb}$. $\operatorname{rot}$ có thể có những giá trị nào?
:::
