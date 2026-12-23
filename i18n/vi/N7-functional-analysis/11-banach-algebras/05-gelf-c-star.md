---
title: "$C^*$-đại số"
source: content/N7-functional-analysis/11-banach-algebras/05-gelf-c-star.md
source_hash: "d4db8398"
translator: agent
reviewed_by: ""
---

Biến đổi Gelfand của $\ell^1(\mathbb{Z})$ không là toàn ánh lên $C(\mathbb{T})$, vì một hàm liên tục không nhất thiết có chuỗi Fourier hội tụ tuyệt đối. Với hầu hết các phần tử, chuẩn của nó cũng nhỏ hơn chuẩn của $\ell^1(\mathbb{Z})$. Mục này thêm vào một phép đối hợp và tìm các đại số mà với chúng biến đổi này là một phép đẳng cự lên toàn bộ $C(\Delta(A))$.

::: definition def:gelf-c-star (C*-đại số)
Một phép đối hợp trên một đại số Banach có đơn vị $A$ là một ánh xạ $a \mapsto a^*$ từ $A$ vào chính nó sao cho
$$ (a + b)^* = a^* + b^* , \quad (z a)^* = \overline{z} \, a^* , \quad (a b)^* = b^* a^* , \quad a^{**} = a $$
với mọi $a, b \in A$ và $z \in \mathbb{C}$. Một đại số Banach có đơn vị cùng một phép đối hợp thỏa mãn $\lVert a^* \rVert = \lVert a \rVert$ với mỗi $a$ được gọi là một **đại số Banach có phép đối hợp**. Một đại số Banach có phép đối hợp được gọi là một **C*-đại số** nếu trong nó
$$ \lVert a^* a \rVert = \lVert a \rVert^2 \qquad (a \in A) . $$ {#eq:gelf-c-star}
:::

::: lean def:gelf-c-star
:::

Một phần tử $a$ được gọi là tự liên hợp nếu $a^* = a$, chuẩn tắc nếu $a^* a = a a^*$, và unita nếu $a^* a = a a^* = 1$. Phần tử đơn vị là tự liên hợp, vì $1^*$ cũng là một phần tử đơn vị: $1^* a = (a^* 1)^* = a$, và theo cùng cách đó $a 1^* = a$. Mỗi $a$ có dạng $a = h + i k$ với các phần tử tự liên hợp
$$ h = \tfrac12 (a + a^*) , \qquad k = \tfrac{1}{2 i} (a - a^*) . $$
Nếu $a$ khả nghịch, thì $a^*$ khả nghịch, với $(a^*)^{-1} = (a^{-1})^*$. Vậy $\sigma(a^*) = \{ \overline{z} : z \in \sigma(a) \}$.

## Các ví dụ

1. Với một không gian Hilbert $H \ne \{0\}$, $B(H)$ cùng với toán tử liên hợp Hilbert $T \mapsto T^*$ của Chương 8 là một C*-đại số. Các đẳng thức của một phép đối hợp đúng theo @thm:sptr-adjoint, định lý này cũng cho $\lVert T^* \rVert = \lVert T \rVert$ và $\lVert T^* T \rVert = \lVert T \rVert^2$.
2. Một đại số con đóng của $B(H)$ chứa $I$ và chứa $T^*$ cùng với mỗi $T$ là một C*-đại số, với cùng chuẩn và cùng phép đối hợp. Chẳng hạn, với $T \in B(H)$, cho $C^*(T)$ là đại số con đóng nhỏ nhất của $B(H)$ chứa $I$, $T$ và $T^*$. Nó là bao đóng của tập các đa thức theo $T$ và $T^*$.
3. Với một không gian Hausdorff compact $K$, $C(K)$ với $f^* = \overline{f}$ là một C*-đại số giao hoán (@exr:gelf-c-star-ck).
4. Trên $\ell^1(\mathbb{Z})$, công thức $(x^*)_n = \overline{x_{-n}}$ xác định một phép đối hợp với $\lVert x^* \rVert_1 = \lVert x \rVert_1$. Theo ngôn ngữ của $W$, nó biến $f$ thành $\overline{f}$. Vậy $\ell^1(\mathbb{Z})$ là một đại số Banach có phép đối hợp. Nó không là một C*-đại số (@exr:gelf-c-star-ck).

Trong ví dụ 2, nếu $T$ chuẩn tắc, thì mỗi đa thức theo $T$ và $T^*$ giao hoán với mọi đa thức khác như vậy, nên $C^*(T)$ giao hoán. Các phần tử tự liên hợp, chuẩn tắc và unita của $B(H)$ lần lượt là các toán tử [[self-adjoint-operator|tự liên hợp]], các [[normal-operator|toán tử chuẩn tắc]] và các [[unitary-operator|toán tử unita]].

## Phổ trong một $C^*$-đại số

Với các toán tử tự liên hợp, @thm:sptr-self-adjoint đã chỉ ra rằng phổ là thực, và @thm:sptr-normal-radius chỉ ra rằng $r(T) = \lVert T \rVert$ với $T$ chuẩn tắc. Cả hai sự kiện đều đúng trong mỗi C*-đại số. Các chứng minh chỉ dùng @eq:gelf-c-star.

::: proposition prop:gelf-self-adjoint-real (Các phần tử tự liên hợp và chuẩn tắc)
Cho $A$ là một C*-đại số.

1. Nếu $h \in A$ tự liên hợp, thì $\sigma(h) \subseteq \mathbb{R}$.
2. Nếu $a \in A$ chuẩn tắc, thì $r(a) = \lVert a \rVert$.
:::

::: proof
Với phần 1, cho $z = \alpha + i \beta \in \sigma(h)$ với $\alpha, \beta$ thực, và cho $t \in \mathbb{R}$. Vì $(z + i t) - (h + i t) = z - h$, số $z + i t$ nằm trong $\sigma(h + i t)$. Vậy theo @prop:gelf-spectrum và @eq:gelf-c-star,
$$ |z + i t|^2 \le \lVert h + i t \rVert^2 = \lVert (h - i t)(h + i t) \rVert = \lVert h^2 + t^2 \rVert \le \lVert h \rVert^2 + t^2 . $$
Vế trái bằng $\alpha^2 + \beta^2 + 2 \beta t + t^2$. Vậy $\alpha^2 + \beta^2 + 2 \beta t \le \lVert h \rVert^2$ với mỗi $t$ thực, và điều này buộc $\beta = 0$.

Với phần 2, trước hết cho $h$ tự liên hợp. Khi đó $\lVert h^2 \rVert = \lVert h^* h \rVert = \lVert h \rVert^2$. Các lũy thừa của $h$ đều tự liên hợp, nên $\lVert h^{2^k} \rVert = \lVert h \rVert^{2^k}$ theo quy nạp. Cho $a$ chuẩn tắc, và đặt $b = a^{2^k}$. Khi đó $b^* b = (a^* a)^{2^k}$, vì $a$ và $a^*$ giao hoán, và $a^* a$ tự liên hợp. Vậy
$$ \lVert a^{2^k} \rVert^2 = \lVert (a^* a)^{2^k} \rVert = \lVert a^* a \rVert^{2^k} = \lVert a \rVert^{2^{k+1}} . $$
Dọc theo $n = 2^k$, @prop:gelf-radius cho $r(a) = \lVert a \rVert$.
:::

::: lean prop:gelf-self-adjoint-real
:::

Phần 2 cho thấy chuẩn của một C*-đại số được xác định bởi cấu trúc đại số của nó: $\lVert a \rVert^2 = \lVert a^* a \rVert = r(a^* a)$, và bán kính phổ chỉ dùng các tích và các nghịch đảo.

## Định lý Stone-Weierstrass cho hàm phức

Định lý của Gelfand và Naimark cần định lý Stone-Weierstrass cho một không gian Hausdorff compact không nhất thiết khả mêtric. N3 đã chứng minh nó cho các không gian mêtric compact (@thm:sw-stone-weierstrass). Chương 7 đã chứng minh nó cho mỗi không gian Hausdorff compact $K$ với vô hướng thực (@thm:wtop-de-branges). Ta chuyển sang vô hướng phức. Một đại số con $\mathcal{B}$ của $C(K)$ được gọi là tự liên hợp nếu $\overline{f} \in \mathcal{B}$ với mỗi $f \in \mathcal{B}$.

::: lemma lem:gelf-complex-sw (Định lý Stone-Weierstrass phức)
Cho $K$ là một không gian Hausdorff compact, và cho $\mathcal{B}$ là một đại số con tự liên hợp của $C(K)$ phức, chứa các hàm hằng và tách các điểm của $K$. Khi đó $\mathcal{B}$ trù mật trong $C(K)$.
:::

::: proof
Cho $\mathcal{B}_{\mathbb{R}}$ là tập các hàm thực trong $\mathcal{B}$. Nó là một đại số con thực của $C(K)$ thực, và nó chứa các hằng số thực. Với $f \in \mathcal{B}$, các hàm $\operatorname{Re} f = \frac12 (f + \overline{f})$ và $\operatorname{Im} f = \operatorname{Re}(- i f)$ nằm trong $\mathcal{B}_{\mathbb{R}}$. Nếu $f(s) \ne f(t)$, thì $\operatorname{Re} f$ hoặc $\operatorname{Im} f$ nhận các giá trị khác nhau tại $s$ và $t$. Vậy $\mathcal{B}_{\mathbb{R}}$ tách điểm, và nó trù mật trong $C(K)$ thực theo @thm:wtop-de-branges. Cho $g \in C(K)$ và $\varepsilon > 0$. Lấy $u, v \in \mathcal{B}_{\mathbb{R}}$ với $\lVert \operatorname{Re} g - u \rVert_\infty < \varepsilon$ và $\lVert \operatorname{Im} g - v \rVert_\infty < \varepsilon$. Khi đó $u + i v \in \mathcal{B}$ và $\lVert g - (u + i v) \rVert_\infty < 2 \varepsilon$.
:::

::: lean lem:gelf-complex-sw
:::

Bổ đề sai nếu bỏ tính tự liên hợp. Đại số đĩa chứa các hàm hằng và tách các điểm của $\overline{\mathbb{D}}$, vì nó chứa $u(z) = z$. Nó đóng, và nó không phải là toàn bộ $C(\overline{\mathbb{D}})$ (theo cùng phương pháp như trong @exr:gelf-not-dense).

## Định lý Gelfand-Naimark giao hoán

Kết quả sau được gọi là **định lý Gelfand-Naimark giao hoán**: các C*-đại số giao hoán có đơn vị đúng là các đại số $C(K)$.

::: theorem thm:gelf-naimark (Định lý Gelfand-Naimark giao hoán)
Cho $A$ là một C*-đại số giao hoán có đơn vị. Khi đó biến đổi Gelfand $a \mapsto \hat{a}$ là một song ánh từ $A$ lên $C(\Delta(A))$, bảo toàn chuẩn, biến tích thành tích, và thỏa mãn $\widehat{a^*} = \overline{\hat{a}}$.
:::

::: proof
Trước hết, $\varphi(a^*) = \overline{\varphi(a)}$ với mỗi đặc trưng $\varphi$. Viết $a = h + i k$ với $h, k$ tự liên hợp. Theo @lem:gelf-character-norm và phần 1 của @prop:gelf-self-adjoint-real, $\varphi(h) \in \sigma(h) \subseteq \mathbb{R}$, và $\varphi(k)$ cũng thực. Vậy $\varphi(a^*) = \varphi(h - i k) = \varphi(h) - i \varphi(k) = \overline{\varphi(a)}$. Đây chính là $\widehat{a^*} = \overline{\hat{a}}$.

Mỗi phần tử của $A$ đều chuẩn tắc, vì $A$ giao hoán. Theo phần 3 của @thm:gelf-transform và phần 2 của @prop:gelf-self-adjoint-real, $\lVert \hat{a} \rVert_\infty = r(a) = \lVert a \rVert$. Vậy biến đổi bảo toàn chuẩn, và nó là đơn ánh. Ảnh $\mathcal{B}$ của nó đầy đủ, nên nó đóng trong $C(\Delta(A))$. Theo phần 1 của @thm:gelf-transform và bước thứ nhất, $\mathcal{B}$ là một đại số con tự liên hợp chứa các hàm hằng. Nó tách điểm: nếu $\varphi \ne \psi$, thì $\hat{a}(\varphi) = \varphi(a) \ne \psi(a) = \hat{a}(\psi)$ với một $a$ nào đó. Theo @lem:gelf-complex-sw, $\mathcal{B}$ trù mật, nên $\mathcal{B} = C(\Delta(A))$.
:::

::: lean thm:gelf-naimark
:::

Định lý cho chiều ngược lại của ví dụ 3. Mỗi C*-đại số giao hoán có đơn vị là $C(K)$ với một không gian Hausdorff compact $K$, và $K = \Delta(A)$ được xác định bởi đại số, theo @prop:gelf-ck-characters.

::: check chk:gelf-c-star
1. Cho $u$ là một phần tử unita của một C*-đại số. Chứng minh rằng $\lVert u \rVert = 1$ và $\sigma(u) \subseteq \mathbb{T}$.
2. Chứng minh rằng $\lVert a^* \rVert = \lVert a \rVert$ suy ra từ @eq:gelf-c-star, với $a \ne 0$.
3. Trong $B(\mathbb{C}^2)$, cho $h$ là ma trận tự liên hợp với các hàng $(0, 1)$ và $(1, 0)$. Tìm $\sigma(h)$ và kiểm tra phần 2 của @prop:gelf-self-adjoint-real.
:::
