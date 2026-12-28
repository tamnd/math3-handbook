---
title: "Định lý về phép đổi cơ sở"
source: content/G14-cohomology-of-schemes/08-base-change/04-cohb-base-change.md
source_hash: "371958e6"
translator: agent
reviewed_by: ""
---

## Ánh xạ tại một điểm

Định lý Grauert cần một cơ sở rút gọn và các số $h^i(y)$ tại mọi điểm. Định lý của mục này không cần điều nào trong hai điều đó. Nó chỉ xét một điểm $y$ và một ánh xạ.

::: definition def:cohb-map (Ánh xạ đổi cơ sở tại một điểm) {lean="none: định nghĩa dùng các ảnh trực tiếp bậc cao của các bó mạch lạc, mà thư viện này chưa phát biểu"}
Cho $f : X \to Y$ là một cấu xạ riêng, $Y$ là Noether địa phương, và $\mathcal{F}$ là một bó mạch lạc trên $X$. Với $y \in Y$ và $i \in \mathbb{Z}$, gọi
$$ \varphi^i(y) : R^if_\ast\mathcal{F} \otimes \kappa(y) \to H^i(X_y, \mathcal{F}_y) $$ {#eq:cohb-map}
là ánh xạ đổi cơ sở @eq:cech-base-change ứng với $\operatorname{Spec}\kappa(y) \to Y$. Với $i < 0$, cả hai vế bằng $0$.
:::

Cho $\mathcal{F}$ là phẳng trên $Y = \operatorname{Spec} A$, và cho $K^\bullet$ như trong @thm:cohb-complex. Khi đó $\varphi^i(y)$ là ánh xạ tự nhiên $H^i(K^\bullet) \otimes_A \kappa(y) \to H^i(K^\bullet \otimes_A \kappa(y))$. Các đối chu trình modulo $y$ không nhất thiết đến từ các đối chu trình, và vì thế ánh xạ này có thể không là toàn ánh. @fig:cohb-ranks cho thấy lý do: một hạng giảm tại $y$, và hạt nhân tại $y$ trở nên quá lớn.

Ta nói rằng $R^if_\ast\mathcal{F}$ *giao hoán với phép đổi cơ sở* trên một tập mở $V \subseteq Y$ nếu với mỗi cấu xạ $g : Y' \to V$, ánh xạ $g^\ast R^if_\ast\mathcal{F} \to R^if'_\ast\mathcal{F}'$ là một đẳng cấu. Ở đây cấu xạ $g$ là tùy ý. Với $g$ phẳng, điều này luôn đúng (@thm:cech-flat-base-change).

::: theorem thm:cohb-base-change (Đối đồng điều và phép đổi cơ sở) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao của các bó mạch lạc, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương, $f : X \to Y$ là một cấu xạ riêng và $\mathcal{F}$ là một bó mạch lạc trên $X$ phẳng trên $Y$. Cho $y \in Y$ và $i \in \mathbb{Z}$, và giả sử $\varphi^i(y)$ là toàn ánh.

1. Có một lân cận mở $V$ của $y$ sao cho $R^if_\ast\mathcal{F}$ giao hoán với phép đổi cơ sở trên $V$. Nói riêng, $\varphi^i(y')$ là một đẳng cấu với mọi $y' \in V$.
2. Ánh xạ $\varphi^{i-1}(y)$ là toàn ánh khi và chỉ khi $R^if_\ast\mathcal{F}$ là tự do địa phương trong một lân cận của $y$.
:::

Đây là định lý về **đối đồng điều và phép đổi cơ sở**. Dàn ý của chứng minh có bốn bước.

1. Ở gần $y$, chọn các cơ sở sao cho $d^i$ gồm một ma trận đơn vị và một khối $D$ triệt tiêu tại $y$.
2. Chỉ ra rằng $\varphi^i(y)$ là toàn ánh khi và chỉ khi $D = 0$ ở gần $y$.
3. Nếu $D = 0$ thì các đối chu trình lập thành một hạng tử trực tiếp, và khẳng định 1 là đại số tuyến tính.
4. Áp dụng các bước 1 và 2 cho $d^{i-1}$, và đọc ra tính tự do của $H^i$ từ khối của nó.

::: proof
Các khẳng định là địa phương trên $Y$. Vậy cho $Y = \operatorname{Spec} A$, và cho $K^\bullet$ như trong @thm:cohb-complex với mọi $K^j$ tự do. Gọi $\mathfrak{p}$ là iđêan nguyên tố của $y$ và đặt $\kappa = \kappa(y)$. Trong chứng minh, ta thu nhỏ $Y$ hữu hạn lần. Với $i < 0$, mọi nhóm bằng $0$. Ta đặt $K^j = 0$ với $j < 0$.

*Bước 1.* Gọi $r$ là hạng của $d^i \otimes \kappa$. Ma trận của $d^i$ có một định thức con cỡ $r$ không triệt tiêu tại $y$. Ta thu nhỏ $Y$ để định thức con này là một phần tử khả nghịch trong $A$. Nhờ các phép biến đổi hàng và cột, có các cơ sở của $K^i$ và $K^{i+1}$ với
$$ d^i = \begin{pmatrix} I_r & 0 \\ 0 & D \end{pmatrix} , $$ {#eq:cohb-block}
trong đó $I_r$ là ma trận đơn vị. Mọi phần tử của $D$ triệt tiêu tại $y$, vì $d^i \otimes \kappa$ chỉ có hạng $r$. Gọi $s = k_i - r$ là số cột của $D$. Khi đó $\ker(d^i \otimes \kappa) = 0 \oplus \kappa^s$, và hạt nhân $Z^i$ của $d^i$ là $0 \oplus \ker D$.

*Bước 2.* Nhóm $H^i(K^\bullet \otimes \kappa)$ là thương của $\ker(d^i \otimes \kappa)$ theo ảnh của $d^{i-1} \otimes \kappa$. Mỗi phần tử của ảnh này là một tổ hợp của các giá trị của các phần tử của $Z^i$. Vậy $\varphi^i(y)$ là toàn ánh khi và chỉ khi các giá trị của $Z^i$ tại $y$ sinh ra $\ker(d^i \otimes \kappa) = \kappa^s$. Nếu $D = 0$ trong một lân cận của $y$ thì điều này đúng. Ngược lại, giả sử điều này đúng. Khi đó có các phần tử $v_1, \dots, v_s \in \ker D$ mà các giá trị tại $y$ là một cơ sở của $\kappa^s$. Theo bổ đề Nakayama (@thm:jrad-nakayama), chúng sinh ra môđun $A_\mathfrak{p}^s$. Vậy $D = 0$ trên $A_\mathfrak{p}$, và khi đó cũng bằng $0$ trên một lân cận của $y$.

*Bước 3.* Cho $\varphi^i(y)$ là toàn ánh. Ta thu nhỏ $Y$ để $D = 0$. Khi đó $K^i = P \oplus Z^i$, trong đó $P$ và $Z^i$ là tự do với các hạng lần lượt là $r$ và $s$, và $d^i$ ánh xạ $P$ đẳng cấu lên một hạng tử trực tiếp của $K^{i+1}$. Vậy với mọi $A$-môđun $M$, hạt nhân của $d^i \otimes M$ là $Z^i \otimes_A M$. Hàm tử $- \otimes_A M$ là khớp phải. Do đó đối hạt nhân của $K^{i-1} \otimes M \to Z^i \otimes M$ là
$$ H^i(K^\bullet \otimes_A M) = H^i(K^\bullet) \otimes_A M . $$ {#eq:cohb-right-exact}
Ta lấy $M = B$ ứng với các đồng cấu $A \to B$. Theo @thm:cohb-complex và @thm:cech-direct-image, đây là khẳng định 1, như trong chứng minh của @thm:cohb-grauert. Câu cuối của khẳng định đó là trường hợp $M = \kappa(y')$.

*Bước 4.* Ta giữ $Y$ của Bước 3. Vi phân $d^{i-1}$ là một ánh xạ $K^{i-1} \to Z^i$ giữa các môđun tự do. Vì $Z^i$ là một hạng tử trực tiếp của $K^i$ nên hạng của $d^{i-1} \otimes \kappa$ là như nhau với cả hai đích. Vậy ta có thể áp dụng Bước 1 cho $d^{i-1} : K^{i-1} \to Z^i$. Ta được một khối $D'$ với $s'$ hàng, có các phần tử triệt tiêu tại $y$, và
$$ H^i(K^\bullet) = \operatorname{coker}(d^{i-1} : K^{i-1} \to Z^i) \cong \operatorname{coker} D' . $$ {#eq:cohb-coker}
Theo Bước 2, ánh xạ $\varphi^{i-1}(y)$ là toàn ánh khi và chỉ khi $D' = 0$ ở gần $y$. Nếu $D' = 0$ thì $H^i(K^\bullet)$ là tự do hạng $s'$. Ngược lại, cho $H^i(K^\bullet)$ là tự do địa phương ở gần $y$. Hạng của nó tại $y$ là $s'$, vì $D'$ triệt tiêu tại $y$. Vậy $A_\mathfrak{p}^{s'} \to H^i(K^\bullet)_\mathfrak{p}$ là một toàn ánh từ một môđun tự do lên một môđun tự do cùng hạng. Ánh xạ này chẻ ra, và hạt nhân $N$ của nó là hữu hạn sinh với $N \otimes \kappa = 0$. Theo bổ đề Nakayama, $N = 0$. Vậy $D' = 0$ trên $A_\mathfrak{p}$, và cũng bằng $0$ ở gần $y$.
:::

Họ mở đầu minh họa khẳng định 2. Trong @ex:cohb-line-complex, cho $y = 0$. Ánh xạ $\varphi^1(0)$ là một đẳng cấu $k \to k$, còn $\varphi^0(0) : 0 \to k$ không là toàn ánh. Vậy $R^1f_\ast\mathcal{E}$ không thể là tự do địa phương ở gần $0$. Thật vậy, đó là $k[t]/(t)$.

## Hai hệ quả

Dễ kiểm tra giả thiết trong hai trường hợp: khi đích của $\varphi^i(y)$ bằng $0$, hoặc khi đích này được sinh bởi hàm hằng $1$.

::: corollary cor:cohb-vanishing (Sự triệt tiêu trên một thớ) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao của các bó mạch lạc, mà thư viện này chưa phát biểu"}
Trong tình huống của định lý, giả sử $H^{i+1}(X_y, \mathcal{F}_y) = 0$ với một điểm $y$ và một $i \geq 0$. Khi đó có một lân cận mở $V$ của $y$ sao cho $R^{i+1}f_\ast\mathcal{F}|_V = 0$ và $R^if_\ast\mathcal{F}$ giao hoán với phép đổi cơ sở trên $V$. Hơn nữa, nếu $i = 0$ thì $f_\ast\mathcal{F}|_V$ là tự do địa phương.
:::

::: proof
Ánh xạ $\varphi^{i+1}(y)$ là toàn ánh, nên theo định lý nó là một đẳng cấu, và $R^{i+1}f_\ast\mathcal{F} \otimes \kappa(y) = 0$. Bó $R^{i+1}f_\ast\mathcal{F}$ là mạch lạc (@thm:sfin-proper), nên nó bằng $0$ ở gần $y$ (@prop:qcoh-nakayama). Nói riêng, bó này là tự do địa phương ở đó. Theo khẳng định 2, ánh xạ $\varphi^i(y)$ là toàn ánh, và khẳng định 1 áp dụng được cho $i$. Với $i = 0$, ánh xạ $\varphi^{-1}(y)$ giữa hai không gian bằng không là toàn ánh. Vậy theo khẳng định 2, bó $f_\ast\mathcal{F}$ là tự do địa phương ở gần $y$.
:::

::: corollary cor:cohb-constants (Chỉ có hằng số trên các thớ) {lean="none: phát biểu dùng đối đồng điều mạch lạc trong một họ riêng phẳng, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương và $f : X \to Y$ là một cấu xạ riêng phẳng sao cho $\kappa(y) \to H^0(X_y, \mathcal{O}_{X_y})$ là một đẳng cấu với mọi $y \in Y$. Khi đó $\mathcal{O}_Y \to f_\ast\mathcal{O}_X$ là một đẳng cấu. Với mỗi cấu xạ $Y' \to Y$, ánh xạ $\mathcal{O}_{Y'} \to f'_\ast\mathcal{O}_{X'}$ cũng là một đẳng cấu, trong đó $X' = X \times_Y Y'$.
:::

::: proof
Với mỗi $y$, không gian $H^0(X_y, \mathcal{O}_{X_y})$ được sinh bởi ảnh của $1$, nên $\varphi^0(y)$ là toàn ánh. Do đó $f_\ast\mathcal{O}_X$ giao hoán với phép đổi cơ sở trên $Y$, và $\varphi^0(y)$ là một đẳng cấu. Như trước, $\varphi^{-1}(y)$ là toàn ánh, nên $f_\ast\mathcal{O}_X$ là tự do địa phương. Hạng của nó là $1$, và lát cắt $1$ sinh ra mỗi thớ thặng dư. Theo @prop:qcoh-nakayama, ánh xạ $\mathcal{O}_Y \to f_\ast\mathcal{O}_X$ là toàn ánh. Một toàn ánh từ một bó khả nghịch lên một bó khả nghịch là một đẳng cấu. Kéo lùi của đẳng cấu này lên $Y'$ là $\mathcal{O}_{Y'} \to f'_\ast\mathcal{O}_{X'}$.
:::

Theo @prop:vlc-constants, giả thiết này đúng nếu mọi thớ đều khác rỗng, liên thông hình học và rút gọn hình học. Nếu các thớ chỉ là liên thông và rút gọn thì chưa đủ: một ví dụ là cấu xạ phẳng và riêng $\operatorname{Spec}\mathbb{C} \to \operatorname{Spec}\mathbb{R}$.

::: example ex:cohb-all-cubics (Mọi đường bậc ba phẳng)
Cho $Y$ là một lược đồ Noether địa phương và $X \subset \mathbb{P}^2_Y$ là một lược đồ con đóng phẳng trên $Y$, sao cho mỗi thớ $X_y$ là một đường bậc ba phẳng trên $\kappa(y)$. Các đường bậc ba này có thể kỳ dị, khả quy hoặc không rút gọn. Ta luôn có $H^0(X_y, \mathcal{O}_{X_y}) = \kappa(y)$, $h^1(\mathcal{O}_{X_y}) = 1$ và $H^2(X_y, \mathcal{O}_{X_y}) = 0$ (@prop:cpsp-hypersurface). Vậy $f_\ast\mathcal{O}_X = \mathcal{O}_Y$ theo @cor:cohb-constants. Theo @cor:cohb-vanishing với $i = 1$, bó $R^1f_\ast\mathcal{O}_X$ giao hoán với phép đổi cơ sở. Vì $\varphi^0(y)$ là toàn ánh nên bó này cũng là tự do địa phương, và do đó là một phân thớ đường. Ở đây $Y$ không nhất thiết là rút gọn. Với các đường bậc ba trơn của @ex:cohb-cubics, bây giờ ta có hai phân thớ đường trên $Y$, đó là $f_\ast\omega$ và $R^1f_\ast\mathcal{O}_X$. Theo tính đối ngẫu của Chương 5, các thớ thặng dư của chúng tại mỗi điểm đối ngẫu với nhau (@cor:sdua-smooth).
:::

So sánh hai định lý thì thấy gì? Định lý Grauert xuất phát từ các con số tại mọi điểm và cần một cơ sở rút gọn. @thm:cohb-base-change xuất phát từ một ánh xạ tại một điểm và dùng được trên mọi cơ sở Noether địa phương. Trên một cơ sở rút gọn, nếu $h^i$ là hằng thì mọi $\varphi^i(y)$ là đẳng cấu. Điều ngược lại sai: trong ví dụ mở đầu, $\varphi^1(y)$ là một đẳng cấu với mọi $y$, nhưng $h^1$ nhảy.

::: check chk:cohb-base-change

1. Giả sử mọi thớ của cấu xạ riêng $f$ đều có $H^2(X_y, \mathcal{F}_y) = 0$, với $\mathcal{F}$ phẳng trên $Y$. Với những $i$ nào thì $R^if_\ast\mathcal{F}$ giao hoán với phép đổi cơ sở?
2. Tìm $\varphi^0(O)$ và $\varphi^1(O)$ của họ $\mathcal{L}$ trong @ex:cohb-elliptic-complex.
3. Cho $K^\bullet$ là $k[t]^2 \to k[t]$ với $(a, b) \mapsto ta + t^2b$, ở các bậc $0$ và $1$. Với những điểm $t = c$ nào thì $H^0(K^\bullet) \otimes \kappa(c) \to H^0(K^\bullet \otimes \kappa(c))$ là toàn ánh?
:::
