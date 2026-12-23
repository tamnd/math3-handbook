---
title: "Mặt và trường hàm"
source: content/G6-riemann-surfaces/08-algebraic-curves/05-acrv-equivalence.md
source_hash: "fea8ffbc"
translator: agent
reviewed_by: ""
---

Một ánh xạ chỉnh hình giữa hai mặt kéo lui các hàm. Điều này biến các câu hỏi về mặt thành các câu hỏi về trường. Trong mục này, các đồng cấu giữa các trường hàm là đồng cấu *trên $\mathbb{C}$*: chúng giữ cố định mỗi hằng số. Chúng là đơn ánh, như mọi đồng cấu trường.

::: proposition prop:acrv-field-maps (Ánh xạ giữa các mặt và ánh xạ giữa các trường) {lean="none: chứng minh dùng sự kiện trường hàm là một mở rộng hữu hạn, điều này dựa trên bậc của một ánh xạ chỉnh hình mà Mathlib không có"}
Cho $X$ và $Y$ là các mặt Riemann compact.

1. Một ánh xạ chỉnh hình $F \colon X \to Y$ không là hằng cho một đồng cấu $F^* \colon \mathcal{M}(Y) \to \mathcal{M}(X)$, $F^* h = h \circ F$, trên $\mathbb{C}$. Nếu $E \colon Y \to Z$ là một ánh xạ khác như vậy thì $(E \circ F)^* = F^* E^*$.
2. Bậc của mở rộng $\mathcal{M}(X)$ của $F^* \mathcal{M}(Y)$ là $\deg F$.
3. Mỗi đồng cấu $\alpha \colon \mathcal{M}(Y) \to \mathcal{M}(X)$ trên $\mathbb{C}$ là $F^*$ với đúng một ánh xạ chỉnh hình $F$ không là hằng.
:::

::: proof
*Phần 1.* Ánh xạ $F$ là toàn ánh, nên $h \circ F$ không là hằng $\infty$, và nó phân hình. Các quy tắc cho tổng, tích và hợp thành là hiển nhiên.

*Phần 2.* Cho $f \in \mathcal{M}(Y)$ có bậc $m \geq 1$. Khi đó $F^* f = f \circ F$ có bậc $m \deg F$. Theo @thm:acrv-finite-extension, $\mathcal{M}(X)$ có bậc $m \deg F$ trên $\mathbb{C}(F^* f)$, và $F^* \mathcal{M}(Y)$ có bậc $m$ trên trường đó. Công thức tháp (@thm:fld-tower) cho thương $\deg F$.

*Phần 3, sự tồn tại.* Gọi $g$ là giống của $Y$, và đặt $D = (2g + 1) q$ với một điểm $q \in Y$. Vì $1 \in L(D)$, có một cơ sở $f_0 = 1, f_1, \dots, f_n$ của $L(D)$, với $n \geq 1$. Theo @thm:acrv-very-ample, $\varphi_D = (1 : f_1 : \dots : f_n)$ nhúng $Y$ vào $\mathbb{P}^n$ với ảnh $C$. Đặt $u_j = \alpha(f_j)$. Đây là các hàm phân hình trên $X$, và $\psi = (1 : u_1 : \dots : u_n)$ mở rộng thành một ánh xạ chỉnh hình $X \to \mathbb{P}^n$, như trong phần 1 của @thm:divl-linear-system-map. Nếu một đa thức thuần nhất $G$ triệt tiêu trên $C$ thì $G(1, f_1, \dots, f_n) = 0$ trong $\mathcal{M}(Y)$. Áp dụng $\alpha$, ta được $G(1, u_1, \dots, u_n) = 0$ trong $\mathcal{M}(X)$, nên $G$ triệt tiêu trên $\psi(X)$. Theo phần 1 của @thm:acrv-algebraic, $\psi(X) \subseteq C$. Vậy $F = \varphi_D^{-1} \circ \psi$ là một ánh xạ chỉnh hình $X \to Y$, với $f_j \circ F = u_j$ với mỗi $j$. Ở đây $f_1$ không là hằng, nên $u_1$ không là hằng, vì $\alpha$ đơn ánh và giữ cố định các hằng số. Do đó $F$ không là hằng. Theo @cor:acrv-rational-functions, mỗi $h \in \mathcal{M}(Y)$ là một biểu thức hữu tỉ của $f_1, \dots, f_n$. Các đồng cấu $F^*$ và $\alpha$ trùng nhau trên các $f_j$ và trên $\mathbb{C}$, nên chúng bằng nhau.

*Phần 3, tính duy nhất.* Cho $F^* = E^*$ và giả sử $F(p) \neq E(p)$ với một $p \in X$ nào đó. Theo @lem:acrv-values, có một $h \in \mathcal{M}(Y)$ có các giá trị hữu hạn khác nhau tại hai điểm này. Khi đó $h \circ F \neq h \circ E$, mâu thuẫn.
:::

::: example ex:acrv-subfield (Một ánh xạ bậc 2)
Trên $X$: $y^2 = x^6 - 1$, có giống $2$, và $Y$: $v^2 = u^3 - 1$, có giống $1$, lấy $\alpha(u) = x^2$ và $\alpha(v) = y$. Phương trình của $Y$ được đưa về phương trình của $X$, nên $\alpha$ là một đồng cấu trường. Nó ứng với ánh xạ $F(x, y) = (x^2, y)$. Các phần tử $1, x$ lập thành một cơ sở của $\mathcal{M}(X)$ trên $\mathbb{C}(x^2, y)$, nên $\deg F = 2$. Theo @eq:brc-riemann-hurwitz, $F$ có $2$ điểm phân nhánh, vì $2 = 2 \cdot 0 + 2$. Đó là các điểm $(0, \pm i)$.
:::

::: theorem thm:acrv-equivalence (Các mặt và trường của chúng) {lean="none: chứng minh dùng các ánh xạ giữa các mặt và giữa các trường, cùng cách dựng một mặt từ một trường có bậc siêu việt 1, mà Mathlib không có"}
1. Hai mặt Riemann compact $X$ và $Y$ song chỉnh hình với nhau khi và chỉ khi $\mathcal{M}(X)$ và $\mathcal{M}(Y)$ đẳng cấu trên $\mathbb{C}$. Ánh xạ $F \mapsto F^*$ là một song ánh từ tập các ánh xạ song chỉnh hình $X \to Y$ lên tập các đẳng cấu $\mathcal{M}(Y) \to \mathcal{M}(X)$ trên $\mathbb{C}$.
2. Cho $P \in \mathbb{C}[x, y]$ bất khả quy, có bậc $n \geq 1$ theo $y$, và cho $X_P$ là mặt của nó từ @thm:brc-algebraic-function. Khi đó $\mathcal{M}(X_P) \cong \mathbb{C}(x)[y]/(P)$.
3. Mỗi mặt Riemann compact song chỉnh hình với một mặt $X_P$.
:::

::: proof
*Phần 1.* Nếu $F$ song chỉnh hình với ánh xạ ngược $E$ thì $F^* E^* = (E \circ F)^*$ và $E^* F^*$ là các ánh xạ đồng nhất. Ngược lại, cho $\alpha \colon \mathcal{M}(Y) \to \mathcal{M}(X)$ là một đẳng cấu. Theo @prop:acrv-field-maps, $\alpha = F^*$ và $\alpha^{-1} = E^*$. Khi đó $(E \circ F)^* = F^* E^*$ là ánh xạ đồng nhất, và $(F \circ E)^*$ cũng vậy. Theo tính duy nhất, $E \circ F$ và $F \circ E$ là các ánh xạ đồng nhất. Vậy $F$ song chỉnh hình, và nó là ánh xạ duy nhất với $F^* = \alpha$.

*Phần 2.* Trên $X_P$, hàm $x$ có bậc $n$. Với mọi $t$ trừ hữu hạn giá trị, thớ của nó trên $t$ gồm các điểm $(t, y_i)$ với $n$ nghiệm khác nhau $y_i$ của $P(t, y)$. Vậy $y$ có $n$ giá trị khác nhau tại đó, và @thm:acrv-primitive áp dụng được với $f = x$ và $w = y$. Đa thức bất khả quy triệt tiêu tại $(x, y)$ là $P$, sai khác một nhân tử hằng, và @eq:acrv-field-quotient chính là khẳng định.

*Phần 3.* Lấy $f$, $w$ và $P$ như trong @thm:acrv-primitive cho $X$. Một hàm không là hằng tồn tại theo @thm:hodg-functions-exist. Khi đó $\mathcal{M}(X) \cong \mathbb{C}(x)[y]/(P) \cong \mathcal{M}(X_P)$. Dùng phần 1.
:::

Đây là dạng đại số của định lý tồn tại mà Mục 2.6 đã để ngỏ: mỗi mặt Riemann compact là mặt của một hàm đại số. Sự tương ứng đảo chiều các ánh xạ (@fig:acrv-dictionary). Chẳng hạn, cho $x, y$ là các tọa độ afin trên đường bậc bốn Klein với $z = 1$, và $\zeta = e^{2 \pi i/7}$. Tự đẳng cấu $\alpha$ của @prop:brc-klein-automorphisms cho tự đẳng cấu $\alpha^*$ của trường hàm, với $x \mapsto \zeta^{-1} x$ và $y \mapsto \zeta^2 y$.

::: figure fig:acrv-dictionary {fig=g6-acrv-dictionary width=0.95}
Các mặt ở bên trái và các trường hàm của chúng ở bên phải. Một ánh xạ $F$ bậc $n$ từ $X$ vào $Y$ tương ứng với một đồng cấu $F^*$ theo chiều ngược lại, và $\mathcal{M}(X)$ là một mở rộng bậc $n$ của ảnh của đồng cấu đó. Một hàm bậc $n$ trên $X$ là một ánh xạ vào $\mathbb{P}^1$, và nó tương ứng với phép bao hàm của trường $\mathbb{C}(f)$.
:::

Chương 2 cũng đã hứa rằng mỗi mặt siêu eliptic có một phương trình thuộc dạng quen thuộc.

::: proposition prop:acrv-hyperelliptic-equation (Các mặt có một hàm bậc 2) {lean="none: chứng minh dùng trường hàm của một mặt compact và giống, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $g$ có một hàm $f$ bậc $2$. Khi đó $X$ song chỉnh hình với mặt $y^2 = h(x)$ của @prop:brc-hyperelliptic-genus, với một đa thức $h$ có các nghiệm phân biệt và có bậc $2g + 1$ hoặc $2g + 2$. Ánh xạ song chỉnh hình đưa $f$ thành $x$.
:::

::: proof
Theo @thm:acrv-finite-extension, $1, w$ là một cơ sở của $\mathcal{M}(X)$ trên $\mathbb{C}(f)$ với một $w$ nào đó, và $w^2 + b(f) w + c(f) = 0$. Thay $w$ bởi $w + \frac{1}{2} b(f)$. Khi đó $w^2 = r(f)$ với $r \in \mathbb{C}(t)$. Nhân $w$ với một hàm hữu tỉ của $f$: như vậy có thể bỏ mẫu số của $r$ và mọi bình phương của các nhân tử tuyến tính. Vậy $w^2 = h(f)$, trong đó $h$ là một đa thức có các nghiệm phân biệt. Đa thức này không là hằng, vì $w \notin \mathbb{C}(f)$. Đa thức $y^2 - h(x)$ bất khả quy, vì $h$ không là một bình phương trong $\mathbb{C}(x)$. Vậy $\mathcal{M}(X) \cong \mathbb{C}(x)[y]/(y^2 - h(x))$. Trên mặt $X_h$ của $y^2 = h(x)$, hàm $x$ có bậc $2$ và $y$ nhận hai giá trị $\pm \sqrt{h(t)}$ trên một thớ tổng quát, nên $\mathcal{M}(X_h)$ là cùng trường đó. Đẳng cấu đưa $f$ thành $x$, và nó đến từ một ánh xạ song chỉnh hình $X_h \to X$. Theo @prop:brc-hyperelliptic-genus, giống của $X_h$ là $\lceil \deg h/2 \rceil - 1$, và số này bằng $g$.
:::

::: check chk:acrv-equivalence
1. Ánh xạ chỉnh hình $\mathbb{P}^1 \to \mathbb{P}^1$ nào ứng với đồng cấu $\mathbb{C}(z) \to \mathbb{C}(z)$ trên $\mathbb{C}$ với $z \mapsto z^3 + 1$, và bậc của nó bằng bao nhiêu?
2. Cho $Y$ compact, và cho $\mathcal{M}(Y) \cong \mathbb{C}(z)$ trên $\mathbb{C}$. Mặt $Y$ là gì?
3. Phép liên hợp phức các hệ số là một đồng cấu $\mathbb{C}(z) \to \mathbb{C}(z)$. Vì sao nó không đến từ một ánh xạ chỉnh hình?
:::
