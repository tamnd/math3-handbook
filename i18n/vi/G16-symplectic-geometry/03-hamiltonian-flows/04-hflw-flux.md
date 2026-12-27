---
title: "Thông lượng"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/04-hflw-flux.md
source_hash: "80d8150d"
translator: agent
reviewed_by: ""
---

Trong mục này $(M, \omega)$ là một đa tạp symplectic đóng. Một phép đẳng luân qua các vi phôi symplectic có một dạng đóng $i_{X_t}\omega$ tại mỗi thời điểm. Ta cộng dồn các lớp của các dạng này.

::: definition def:hflw-flux (Thông lượng) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Cho $\varphi_t$, $0 \le t \le 1$, là một phép đẳng luân của $M$ qua các vi phôi symplectic với trường $X_t$. Thông lượng (flux) của nó là lớp
$$ \operatorname{Flux}(\varphi_t) = \Bigl[ \int_0^1 i_{X_t}\omega\,dt \Bigr] \in H^1(M) . $$ {#eq:hflw-flux}
Ánh xạ $\varphi_t \mapsto \operatorname{Flux}(\varphi_t)$ được gọi là **đồng cấu thông lượng**.
:::

Dạng trong dấu ngoặc là đóng, vì $d$ và tích phân theo $t$ giao hoán. Tên gọi *đồng cấu* cần một chứng minh, đó là @prop:hflw-flux-sum. Một dòng Hamilton có thông lượng $0$, vì $\int_0^1 dH_t\,dt$ là vi phân của $\int_0^1 H_t\,dt$. Với một trường symplectic $X$ không phụ thuộc vào $t$, thông lượng của dòng của nó là $[i_X\omega]$. Vậy theo @prop:hflw-exact-sequence mỗi lớp trong $H^1(M)$ là một thông lượng.

::: example ex:hflw-torus-flux (Thông lượng của một phép tịnh tiến)
Trên $T^2$ với $\omega = dx \wedge dy$ cho $\varphi_t(x, y) = (x + ta, y)$ với $0 < a < 1$. Trường là $a\,\partial_x$, và thông lượng là $a\,[dy]$. Trên vòng $s \mapsto (0, s)$ nó có giá trị $a$. Trong chuyển động, vòng này quét dải $0 \le x \le a$, và diện tích của dải là $a$. Vòng $s \mapsto (s, 0)$ trượt dọc theo chính nó, không quét diện tích nào, và có giá trị $0$.
:::

## Thông lượng là diện tích quét được

::: proposition prop:hflw-flux-area (Thông lượng như một diện tích) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Cho $\varphi_t$ là một phép đẳng luân của $M$ qua các vi phôi symplectic.

1. Cho $\gamma \colon \mathbb{R}/\mathbb{Z} \to M$ là một vòng trơn và $S(t, s) = \varphi_t(\gamma(s))$. Khi đó
$$ \int_\gamma \operatorname{Flux}(\varphi_t) = \int_{[0, 1] \times \mathbb{R}/\mathbb{Z}} S^*\omega , $$ {#eq:hflw-flux-area}
trong đó hình trụ có định hướng $dt \wedge ds$.
2. Cho $\varphi_{r, t}$ trơn theo $(r, t, x)$ với $r, t \in [0, 1]$, cho mỗi $\varphi_{r, t}$ là một vi phôi symplectic, và cho $\varphi_{r, 0} = \mathrm{id}$ và $\varphi_{r, 1} = \varphi$ với mọi $r$. Khi đó các phép đẳng luân $\varphi_{0, t}$ và $\varphi_{1, t}$ có cùng thông lượng.
:::

::: proof
*Phần 1.* Ta có $\partial_tS = X_t(\varphi_t(\gamma(s)))$ và $\partial_sS = d\varphi_t(\gamma'(s))$. Vậy
$$ (S^*\omega)(\partial_t, \partial_s) = \omega\bigl( X_t, d\varphi_t(\gamma'(s)) \bigr) = \bigl( \varphi_t^*(i_{X_t}\omega) \bigr)(\gamma'(s)) . $$
Tích phân theo $s$ là tích phân của dạng đóng $\varphi_t^*(i_{X_t}\omega)$ trên $\gamma$. Ánh xạ $\varphi_t$ đồng luân trơn với ánh xạ đồng nhất, nên dạng này và $i_{X_t}\omega$ thuộc cùng một lớp (@thm:drc-homotopy-invariance), và các tích phân của chúng trên $\gamma$ bằng nhau. Bây giờ lấy tích phân theo $t$.

*Phần 2.* Theo @lem:hflw-primitive, một $1$-dạng đóng trên $M$ có tích phân trên mỗi đường cong đóng bằng $0$ là khớp. Một dạng đóng có tích phân bằng $0$ trên các vòng trơn cũng có tích phân bằng $0$ trên các vòng trơn từng khúc, vì một phép đổi tham số bằng hàm bậc thang $h$ làm cho chúng trơn. Vậy chỉ cần so sánh các tích phân trên các vòng trơn $\gamma$. Cho $F(r, t, s) = \varphi_{r, t}(\gamma(s))$, và viết $F^*\omega = a\,dr \wedge dt + b\,dr \wedge ds + c\,dt \wedge ds$. Dạng này đóng, nên $\partial_rc = \partial_tb - \partial_sa$. Tích phân của $\partial_sa$ trên chu kỳ của $s$ là $0$. Do đó
$$ \frac{d}{dr}\int_0^1\!\!\int_0^1 c\,dt\,ds = \int_0^1 \bigl( b(r, 1, s) - b(r, 0, s) \bigr)\,ds . $$
Tại $t = 0$ và tại $t = 1$ ánh xạ $F$ không phụ thuộc vào $r$, nên ở đó $b = \omega(\partial_rF, \partial_sF) = 0$. Vậy tích phân của $c$ là như nhau với $r = 0$ và $r = 1$. Theo phần 1, nó là giá trị của thông lượng trên $\gamma$.
:::

Dấu trong @eq:hflw-flux-area được cố định bởi thứ tự: trước là hướng của chuyển động, sau là hướng của vòng. @fig:hflw-swept cho thấy điều này với một chuyển động nhỏ.

::: figure fig:hflw-swept {fig=g16-hflw-swept width=0.85}
Một vòng $\gamma$ trên một cái ống, ảnh $\varphi_1(\gamma)$ của nó, và hình trụ nằm giữa chúng mà phép đẳng luân quét qua. Cơ sở $(\partial_t, \partial_s)$ cho định hướng. Diện tích có hướng của cả hình trụ là giá trị của thông lượng trên $\gamma$. Nửa trước của hình trụ được tô nền.
:::

::: proposition prop:hflw-flux-sum (Thông lượng là một đồng cấu) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Cho $\varphi_t$ và $\psi_t$ là các phép đẳng luân của $M$ qua các vi phôi symplectic. Khi đó $\operatorname{Flux}(\varphi_t \circ \psi_t) = \operatorname{Flux}(\varphi_t) + \operatorname{Flux}(\psi_t)$.
:::

::: proof
Cho $X_t$ và $Y_t$ là các trường của chúng. Theo quy tắc dây chuyền, $\varphi_t \circ \psi_t$ có trường $X_t + (\varphi_t)_*Y_t$. Như trong chứng minh của @eq:hflw-transport, dạng kéo lùi của $i_{(\varphi_t)_*Y_t}\omega$ qua $\varphi_t$ là $i_{Y_t}\omega$. Ánh xạ $\varphi_t$ đồng luân trơn với ánh xạ đồng nhất, nên hai dạng có cùng lớp.
:::

Các phép đẳng luân qua các vi phôi symplectic tạo thành một nhóm với tích $\varphi_t \circ \psi_t$. Theo phần 2 của @prop:hflw-flux-area, ta cũng có thể coi hai phép đẳng luân là bằng nhau khi chúng đồng luân với các đầu mút cố định. Vậy thông lượng là một đồng cấu từ nhóm các lớp đồng luân này lên $H^1(M)$. Nó phụ thuộc vào đường chứ không chỉ vào ánh xạ cuối. Cho $\Gamma \subseteq H^1(M)$ là nhóm các thông lượng của mọi phép đẳng luân với $\varphi_1 = \mathrm{id}$, tức là các vòng của các ánh xạ. Nếu hai phép đẳng luân có cùng ánh xạ cuối, thì các thông lượng của chúng sai khác một phần tử của $\Gamma$.

## Các phép tịnh tiến của xuyến

::: lemma lem:hflw-integral-area (Diện tích của các mặt xuyến là số nguyên) {lean="none: Mathlib has no integration of differential forms on manifolds"}
Cho $S \colon [0, 1] \times \mathbb{R}/\mathbb{Z} \to T^{2n}$ trơn với $S(1, s) = S(0, s)$ với mọi $s$. Khi đó tích phân của $S^*\omega_0$ là một số nguyên.
:::

::: proof
Dải $[0, 1] \times \mathbb{R}$ đơn liên. Vậy theo @cor:covr-simply-connected-lift có một phép nâng $\tilde S \colon [0, 1] \times \mathbb{R} \to \mathbb{R}^{2n}$, và nó trơn. Các hiệu $\tilde S(t, s + 1) - \tilde S(t, s)$ và $\tilde S(1, s) - \tilde S(0, s)$ liên tục với các giá trị trong $\mathbb{Z}^{2n}$. Vậy chúng là các vectơ hằng $a$ và $b$ trong $\mathbb{Z}^{2n}$. Cho $\alpha_z(v) = \frac12\omega_0(z, v)$. Khi đó $d\alpha = \omega_0$, nên tích phân của $\tilde S^*\omega_0$ trên hình vuông đơn vị là tích phân của $\tilde S^*\alpha$ quanh biên của hình vuông. Ta gộp các cạnh đối diện với nhau. Các cạnh $s = 0$ và $s = 1$ cho
$$ -\tfrac12\int_0^1 \omega_0(a, \partial_t\tilde S(t, 0))\,dt = -\tfrac12\omega_0(a, b) . $$
Các cạnh $t = 1$ và $t = 0$ cho $\frac12\omega_0(b, a)$ theo cùng cách. Tổng là $\omega_0(b, a)$, một số nguyên vì $a$ và $b$ thuộc $\mathbb{Z}^{2n}$.
:::

::: theorem thm:hflw-torus-translation (Các phép tịnh tiến của xuyến) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $v \in \mathbb{R}^{2n}$. Phép tịnh tiến $\tau_v(z) = z + v$ của $T^{2n}$ là một vi phôi Hamilton đối với $\omega_0$ khi và chỉ khi $v \in \mathbb{Z}^{2n}$, tức là khi và chỉ khi nó là ánh xạ đồng nhất.
:::

::: proof
Ánh xạ đồng nhất là Hamilton. Giả sử $\tau_v = \varphi_H$. Cho $\psi_t = \tau_{-tv} \circ \varphi_H^t$. Đây là một phép đẳng luân qua các vi phôi symplectic với $\psi_0 = \psi_1 = \mathrm{id}$. Đường $\tau_{-tv}$ có trường hằng $-v$. Theo @prop:hflw-flux-sum
$$ \operatorname{Flux}(\psi_t) = -[i_v\omega_0] + 0 . $$
Với $m \in \mathbb{Z}^{2n}$ cho $\gamma(s) = sm$. Đây là một vòng trong $T^{2n}$. Giá trị của thông lượng trên $\gamma$ là $-\omega_0(v, m)$. Theo @eq:hflw-flux-area, nó là tích phân của $S^*\omega_0$ với $S(t, s) = \psi_t(\gamma(s))$, và $S(1, s) = S(0, s)$. Vậy theo @lem:hflw-integral-area nó là một số nguyên. Các vectơ đơn vị $m$ cho $\pm$ các tọa độ của $v$, nên mọi tọa độ đều là số nguyên.
:::

Điều này trả lời câu hỏi của @sec:hflw-opening. Phép tịnh tiến theo $(\frac13, 0)$ không phải là dòng của một hàm, dù ta thử hàm nào của $(t, x)$ đi nữa. Lý do là diện tích $\frac13$ đi qua vòng $x = 0$. Trong một dòng Hamilton, diện tích mà vòng này quét có tổng cộng là $0$, và một đường khác đến cùng ánh xạ đó chỉ làm giá trị này thay đổi một số nguyên.

Chứng minh cũng tìm ra $\Gamma$ cho xuyến. Các lớp $[i_v\omega_0]$ với $v \in \mathbb{Z}^{2n}$ ứng với các vòng $\tau_{tv}$, nên chúng thuộc $\Gamma$. Để thấy rằng không có lớp nào khác, trước hết ta chỉ ra rằng mỗi lớp trong $H^1(T^{2n})$ là $[i_v\omega_0]$ với đúng một $v \in \mathbb{R}^{2n}$. Lấy một dạng đóng trừ đi dạng hằng có cùng các tích phân trên $2n$ vòng tọa độ. Mỗi đường cong đóng đồng luân với một tích của các vòng tọa độ, nên hiệu có tích phân $0$ trên đường cong đó. Theo @lem:hflw-primitive hiệu này khớp. Bây giờ cho $[i_v\omega_0]$ thuộc $\Gamma$. Theo @eq:hflw-flux-area và @lem:hflw-integral-area, các giá trị $\omega_0(v, m)$ của nó trên các vòng $s \mapsto sm$ là số nguyên, nên $v \in \mathbb{Z}^{2n}$. Do đó $\Gamma$ là một dàn trong $H^1(T^{2n})$.

## Những gì đã biết trong trường hợp tổng quát

Thông lượng $0$ là điều kiện cần để có một dòng Hamilton. Với ánh xạ cuối $\varphi_1$ có một điều ngược lại, một định lý của Banyaga [@banyaga1978], được phát biểu ở đây mà không chứng minh. Cho $M$ đóng và liên thông. Khi đó $\varphi_1$ là Hamilton khi và chỉ khi thông lượng của phép đẳng luân nằm trong $\Gamma$. Cho $\operatorname{Symp}_0(M)$ là nhóm các ánh xạ cuối $\varphi_1$ của mọi phép đẳng luân qua các vi phôi symplectic. Nói cách khác, thông lượng cho một đẳng cấu
$$ \operatorname{Symp}_0(M)/\operatorname{Ham}(M) \cong H^1(M)/\Gamma . $$ {#eq:hflw-flux-quotient}
Trên xuyến $T^{2n}$ nhóm thương lại là một xuyến có số chiều $2n$, và các phép tịnh tiến đại diện cho mọi phần tử của nó.

Banyaga cũng chứng minh rằng $\operatorname{Ham}(M)$ là một [[simple-group|nhóm đơn]] với $M$ đóng và liên thông (được phát biểu ở đây mà không chứng minh). Vậy các nhóm con chuẩn tắc duy nhất của nó là $\{ \mathrm{id} \}$ và cả nhóm. $\Gamma$ có luôn là một nhóm con rời rạc của $H^1(M)$ không? Đó từng là giả thuyết thông lượng. Ono đã chứng minh nó vào năm 2006 cho mọi đa tạp symplectic đóng [@ono2006] (được phát biểu ở đây mà không chứng minh). Chứng minh của ông dùng đối đồng điều của Floer và Novikov, nằm ngoài cuốn sách này. Một hệ quả là một dạng mạnh hơn của tiêu chuẩn trong @sec:hflw-time. Cho mọi ánh xạ $\varphi_t$ của một phép đẳng luân thuộc $\operatorname{Ham}(M)$. Khi đó thông lượng của phần từ $0$ đến $t$ là một hàm liên tục của $t$ với các giá trị trong tập rời rạc $\Gamma$. Vậy nó bằng $0$ với mọi $t$, mỗi $i_{X_t}\omega$ là khớp, và phép đẳng luân là một dòng Hamilton.

::: check chk:hflw-flux
1. Tìm thông lượng của phép đẳng luân $(x, y) \mapsto (x + ta, y + tb)$ trên $T^2$, và các giá trị của nó trên hai vòng của @ex:hflw-torus-flux.
2. Tìm thông lượng của $(x, y) \mapsto (x + t\sin 2\pi y, y)$ trên $T^2$. Ánh xạ cuối có là Hamilton không?
3. Vì sao $\operatorname{Symp}_0(S^2) = \operatorname{Ham}(S^2)$? Dùng @lem:hflw-primitive.
:::
