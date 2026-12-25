---
title: "Các cấu xạ xạ ảnh"
source: content/G13-schemes/07-proj/06-prj-projective.md
source_hash: "13a01019"
translator: agent
reviewed_by: ""
---

## Định nghĩa và cột mốc

::: definition def:prj-projective (Cấu xạ xạ ảnh) {lean="none: định nghĩa dùng không gian xạ ảnh trên một vành như một lược đồ, mà Mathlib không có"}
Một cấu xạ $f : X \to S$ là một **cấu xạ xạ ảnh** nếu với một $n \ge 0$ nào đó, nó là một hợp thành
$$ X \xrightarrow{\ i\ } \mathbb{P}^n_S \xrightarrow{\ \pi\ } S $$ {#eq:prj-factor}
với một phép nhúng đóng $i$ và phép chiếu $\pi$. Khi đó ta nói rằng $X$ là *xạ ảnh trên* $S$. Với $S = \operatorname{Spec} A$ ta nói “xạ ảnh trên $A$”.
:::

Như @fig:prj-factor cho thấy, $i$ cho các tọa độ trên $X$. Định nghĩa chỉ đòi hỏi rằng có một $i$ như vậy. Nó không phải là một phần của dữ liệu.

::: figure fig:prj-factor {fig=g13-prj-factor width=0.95}
Một cấu xạ xạ ảnh. Lược đồ $X$ là một phần đóng của $\mathbb{P}^n_S$, và $f$ là phép chiếu. Thớ của $X$ trên một điểm $s$ là một lược đồ con đóng của không gian xạ ảnh trên $\kappa(s)$.
:::

::: theorem thm:prj-projective-proper (Các cấu xạ xạ ảnh là riêng) {lean="none: phát biểu dùng các cấu xạ xạ ảnh, mà thư viện này chưa phát biểu"}
Mọi cấu xạ xạ ảnh đều là riêng.
:::

::: proof
Phép nhúng đóng $i$ là riêng (@prop:vlc-finite-proper), và $\pi$ là riêng (@thm:prj-space-proper). Hợp thành của các cấu xạ riêng là riêng (@prop:vlc-proper-rules).
:::

Đây là kết quả chính của nửa đầu cuốn sách này. Nó cho nhiều cấu xạ riêng, và phép thử là tìm các phương trình thuần nhất. Theo @prop:vlc-image, mỗi cấu xạ từ một lược đồ xạ ảnh trên $S$ đến một lược đồ tách trên $S$ có ảnh đóng.

::: corollary cor:prj-projective-affine (Các lược đồ xạ ảnh trên một vành) {lean="none: phát biểu dùng các cấu xạ xạ ảnh, mà thư viện này chưa phát biểu"}
Xét các $A$-đại số phân bậc $S_\bullet$ được sinh trên $S_0$ bởi hữu hạn phần tử bậc $1$ và có $A \to S_0$ là toàn ánh. Một lược đồ $X$ trên $A$ là xạ ảnh trên $A$ khi và chỉ khi $X \cong \operatorname{Proj} S_\bullet$ với một trong các đại số đó.
:::

::: proof
Theo @thm:prj-saturation, mỗi lược đồ con đóng của $\mathbb{P}^n_A$ là $\operatorname{Proj} A[x_0, \dots, x_n]/I$ với một iđêan thuần nhất $I$. Ngược lại, cho $s_0, \dots, s_n$ sinh ra $S_\bullet$ trên $S_0$, với bậc $1$. Đồng cấu $A[x_0, \dots, x_n] \to S_\bullet$ với $x_i \mapsto s_i$ là toàn ánh, và @prop:prj-maps cho một phép nhúng đóng vào $\mathbb{P}^n_A$.
:::

::: remark rem:prj-wider (Một định nghĩa rộng hơn)
Thay cho $\mathbb{P}^n_S$, Grothendieck cho phép các phân thớ xạ ảnh của các bó tựa mạch lạc kiểu hữu hạn trên $S$ [@grothendieck1961a, Definition 5.5.2]. Với $S$ afin, hai định nghĩa trùng nhau [@grothendieck1961a, Remark 5.5.4]. Nói chung, lớp của ông lớn hơn. Hãy xem định nghĩa khi bạn dùng một định lý từ một cuốn sách khác.
:::

## Phép nhúng Segre

Một tích của hai không gian xạ ảnh nói chung không phải là một không gian xạ ảnh. Nhưng nó là một lược đồ con đóng của một không gian xạ ảnh lớn hơn. Đặt $N = (m + 1)(n + 1) - 1$, và gọi $z_{ij}$ với $0 \le i \le m$ và $0 \le j \le n$ là các tọa độ trên $\mathbb{P}^N$.

::: proposition prop:prj-segre (Phép nhúng Segre và các quy tắc cho cấu xạ xạ ảnh) {lean="none: phát biểu dùng các cấu xạ xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $S$ là một lược đồ.

1. Quy tắc $\big( (x_i), (y_j) \big) \mapsto (x_iy_j)$ xác định một phép nhúng đóng $\sigma : \mathbb{P}^m_S \times_S \mathbb{P}^n_S \to \mathbb{P}^N_S$. Ảnh của nó là lược đồ con đóng với các phương trình
$$ z_{ij}z_{kl} = z_{il}z_{kj} \qquad (0 \le i, k \le m, \ 0 \le j, l \le n) . $$ {#eq:prj-segre}
2. Một phép đổi cơ sở của một cấu xạ xạ ảnh là xạ ảnh.
3. Một hợp thành của hai cấu xạ xạ ảnh là xạ ảnh.
:::

::: proof
1. Các phép nhúng đóng được bảo toàn qua phép đổi cơ sở, và các phương trình cũng vậy. Vậy cho $S = \operatorname{Spec}\mathbb{Z}$. Gọi $U_i$, $V_j$ và $W_{ij}$ là các mảnh $x_i \ne 0$, $y_j \ne 0$ và $z_{ij} \ne 0$. Tích $U_i \times V_j$ là afin, và vành $B_{ij}$ của nó là vành đa thức theo các $x_k/x_i$ với $k \ne i$ và các $y_l/y_j$ với $l \ne j$. Trên mảnh này, vectơ gồm tất cả các $(x_k/x_i)(y_l/y_j)$ có một thành phần là $1$, nên nó cho một cấu xạ đến $\mathbb{P}^N$ (@lem:schm-vector-map). Trên giao của hai mảnh, hai vectơ sai khác nhau một phần tử khả nghịch. Vậy các cấu xạ dán thành $\sigma$.

Trên $U_k \times V_l$, nghịch ảnh của $W_{ij}$ là tập mà trên đó $(x_i/x_k)(y_j/y_l)$ khả nghịch, và đây là phần nằm trong $U_i \times V_j$. Do đó $\sigma^{-1}(W_{ij}) = U_i \times V_j$, và ở đó $\sigma$ được cho bởi
$$ \mathbb{Z}\Big[ \frac{z_{kl}}{z_{ij}} \Big] \to B_{ij} , \qquad \frac{z_{kl}}{z_{ij}} \mapsto \frac{x_k}{x_i} \cdot \frac{y_l}{y_j} . $$ {#eq:prj-segre-pieces}
Đồng cấu này là toàn ánh: lấy $l = j$ hoặc $k = i$. Vậy $\sigma$ là một phép nhúng đóng trên mỗi $W_{ij}$, và do đó là một phép nhúng đóng. Các phương trình @eq:prj-segre đúng với $z_{ij} = x_iy_j$. Trên $W_{ij}$ chúng cho $z_{kl}/z_{ij} = (z_{kj}/z_{ij})(z_{il}/z_{ij})$. Modulo các hệ thức này, vành ở bên trái được sinh bởi các $z_{kj}/z_{ij}$ và các $z_{il}/z_{ij}$, và chúng được gửi đến các biến độc lập của $B_{ij}$. Vậy các phương trình sinh ra hạt nhân.

2. Với $S' \to S$, phép đổi cơ sở của @eq:prj-factor là $X \times_S S' \to \mathbb{P}^n_{S'} \to S'$, với một phép nhúng đóng ở bên trái (@prop:fpr-immersions).

3. Cho $X \to Y$ phân tích qua một phép nhúng đóng $X \to \mathbb{P}^m_Y$, và $Y \to S$ phân tích qua một phép nhúng đóng $Y \to \mathbb{P}^n_S$. Ta có $\mathbb{P}^m_Y = \mathbb{P}^m_S \times_S Y$. Điều này cho các phép nhúng đóng
$$ X \to \mathbb{P}^m_S \times_S Y \to \mathbb{P}^m_S \times_S \mathbb{P}^n_S \xrightarrow{\ \sigma\ } \mathbb{P}^N_S . $$ {#eq:prj-composition}
Hợp thành của chúng là một phép nhúng đóng trên $S$.
:::

Với các đa tạp, phần 1 là @prop:mrat-segre. Phần mới là các phương trình đúng trên mọi cơ sở, chẳng hạn modulo mọi số nguyên tố. @exr:prj-product dùng cũng phép nhúng này cho một tích $X \times_S Y$.

::: example ex:prj-diagonal (Đường chéo của đường thẳng)
Cho $m = n = 1$. Phép nhúng Segre biến $\mathbb{P}^1_S \times_S \mathbb{P}^1_S$ thành mặt bậc hai $z_{00}z_{11} = z_{01}z_{10}$ trong $\mathbb{P}^3_S$. Đường chéo có phương trình $x_0y_1 = x_1y_0$. Trên $U_0 \times V_0$ điều này có nghĩa là $x_1/x_0 = y_1/y_0$, và trên $U_0 \times V_1$ nó có nghĩa là $(x_1/x_0)(y_0/y_1) = 1$. Theo các tọa độ $z_{ij}$, phương trình là $z_{01} = z_{10}$. Vậy đường chéo là một thiết diện phẳng của mặt bậc hai. Nó là đường cônic $z_{00}z_{11} = z_{01}^2$, và $(x_0 : x_1)$ được gửi đến $(x_0^2 : x_0x_1 : x_1^2)$.
:::

::: check chk:prj-projective
1. Vì sao $\mathbb{A}^1_S \to S$ không xạ ảnh khi $S \ne \emptyset$? Hãy dùng một kết quả, không dùng định nghĩa.
2. Có bao nhiêu phương trình @eq:prj-segre với $m = 1$ và $n = 2$, nếu ta bỏ đi các phương trình lặp lại và $0 = 0$?
3. Cho $X$ là xạ ảnh trên $S$ và cho $Z$ là một lược đồ con đóng của $X$. Lược đồ $Z$ có xạ ảnh trên $S$ không?
4. Vành $S_\bullet = k[x][y]$ với $\deg x = 0$ và $\deg y = 1$ được sinh trên $S_0$ bởi các phần tử bậc $1$. Lược đồ $\operatorname{Proj} S_\bullet$ có xạ ảnh trên $k$ không?
:::
