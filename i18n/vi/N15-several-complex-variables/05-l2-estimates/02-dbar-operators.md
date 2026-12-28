---
title: "Toán tử đóng và một bổ đề"
source: content/N15-several-complex-variables/05-l2-estimates/02-dbar-operators.md
source_hash: "c5d3d161"
translator: agent
reviewed_by: ""
---

Toán tử $\bar\partial$ không xác định trên toàn bộ $L^2$, và toán tử này không bị chặn. Trong mục này ta tập hợp những điều cần biết về các toán tử như vậy giữa các không gian Hilbert. Sau đó ta chứng minh bổ đề biến một bất đẳng thức thành một nghiệm.

## Miền xác định và toán tử liên hợp

Mọi không gian Hilbert trong chương này đều là không gian phức. Ta viết $(g, f)$ cho tích trong của một không gian Hilbert gồm các hàm hoặc các dạng. Tích trong này tuyến tính ở vị trí thứ hai $f$ và tuyến tính liên hợp theo $g$, như trong N7. Tích $\langle z, w \rangle$ của các điểm của $\mathbb{C}^n$ thì tuyến tính ở vị trí thứ nhất, như trong Chương 1.

Cho $H_1$ và $H_2$ là các không gian Hilbert. Từ đây một toán tử $T \colon H_1 \to H_2$ có nghĩa là một ánh xạ tuyến tính $T \colon \operatorname{dom} T \to H_2$ trên một không gian con $\operatorname{dom} T \subseteq H_1$. Toán tử này là *xác định trù mật* nếu $\operatorname{dom} T$ trù mật trong $H_1$. Ta viết $\ker T$ và $\operatorname{ran} T$ cho hạt nhân và ảnh của $T$. Theo @def:omap-closed-operator, $T$ là một toán tử đóng nếu đồ thị của $T$ đóng trong $H_1 \times H_2$. Vậy nếu $u_k \in \operatorname{dom} T$, $u_k \to u$ và $T u_k \to g$, thì $u \in \operatorname{dom} T$ và $T u = g$. Hạt nhân của một toán tử đóng là một không gian con đóng: lấy $T u_k = 0$.

::: definition def:dbar-adjoint (Toán tử liên hợp của một toán tử xác định trù mật) {lean="none: thư viện có định nghĩa này cho các toán tử có miền xác định"}
Cho $T \colon H_1 \to H_2$ là một toán tử xác định trù mật. *Miền xác định của toán tử liên hợp*, ký hiệu $\operatorname{dom} T^*$, là tập tất cả các $f \in H_2$ sao cho tồn tại một số $C$ thỏa mãn
$$ \lvert (f, T u) \rvert \le C \, \lVert u \rVert \qquad \text{với mọi } u \in \operatorname{dom} T . $$ {#eq:dbar-adjoint-domain}
Với $f \in \operatorname{dom} T^*$, *toán tử liên hợp* cho ta $T^* f$, là vectơ của $H_1$ thỏa mãn
$$ (T^* f, u) = (f, T u) \qquad \text{với mọi } u \in \operatorname{dom} T . $$ {#eq:dbar-adjoint}
:::

Có đúng một vectơ như vậy. Theo @eq:dbar-adjoint-domain, phiếm hàm $u \mapsto (f, T u)$ mở rộng được từ tập trù mật $\operatorname{dom} T$ thành một phiếm hàm tuyến tính bị chặn trên $H_1$, và @thm:hilb-riesz-frechet cho ta vectơ của phiếm hàm này. Ánh xạ $T^* \colon \operatorname{dom} T^* \to H_1$ là tuyến tính. Đối với một toán tử bị chặn trên toàn bộ $H_1$, đó là toán tử liên hợp của N7.

Nếu ta mở rộng $\operatorname{dom} T$ thì có thêm điều kiện trong @eq:dbar-adjoint-domain, và $\operatorname{dom} T^*$ nhỏ đi (@exr:dbar-derivative-domains).

Trên $H_1 \times H_2$ và $H_2 \times H_1$ ta dùng các tích trong $(u, u') + (g, g')$, nên cả hai đều là không gian Hilbert. Đặt
$$ W_T = \{ (- T u, u) : u \in \operatorname{dom} T \} \subseteq H_2 \times H_1 . $$
Đây là đồ thị của $T$ sau khi đổi chỗ hai thành phần và đổi một dấu. Vậy $W_T$ đóng khi và chỉ khi $T$ là một toán tử đóng. Phương trình @eq:dbar-adjoint nói rằng $(f, T^* f)$ trực giao với $W_T$. Do đó
$$ \{ (f, T^* f) : f \in \operatorname{dom} T^* \} = W_T^\perp . $$ {#eq:dbar-graphs}

::: lemma lem:dbar-double-adjoint (Từ toán tử liên hợp trở lại) {lean="none: thư viện chỉ có phần 1"}
Cho $T \colon H_1 \to H_2$ là một toán tử xác định trù mật.

1. Toán tử $T^*$ là một toán tử đóng.
2. Giả sử $T$ đóng, và giả sử $u \in H_1$ và $g \in H_2$ thỏa mãn $(T^* f, u) = (f, g)$ với mọi $f \in \operatorname{dom} T^*$. Khi đó $u \in \operatorname{dom} T$ và $T u = g$.
3. Nếu $T$ đóng thì $\ker T$ là phần bù trực giao của $\operatorname{ran} T^*$.
:::

::: proof
Phần 1. Phần bù trực giao luôn đóng, nên khẳng định suy ra từ @eq:dbar-graphs.

Phần 2. Giả thiết nói rằng $(-g, u)$ trực giao với mọi cặp $(f, T^* f)$. Vậy cặp này thuộc $(W_T^\perp)^\perp$, và theo @prop:hilb-perp-perp tập này chính là $W_T$, vì $W_T$ đóng. Do đó $(-g, u) = (- T u', u')$ với một $u' \in \operatorname{dom} T$ nào đó, tức là $u = u'$ và $g = T u$.

Phần 3. Nếu $T u = 0$ thì $(T^* f, u) = (f, T u) = 0$ với mọi $f$. Chiều ngược lại là phần 2 với $g = 0$.
:::

Vậy một toán tử đóng được xác định bởi toán tử liên hợp của nó. @exr:dbar-double-adjoint bổ sung cho kết quả này: $\operatorname{dom} T^*$ trù mật, và toán tử liên hợp của $T^*$ là $T$.

## Từ một bất đẳng thức đến một nghiệm

Bây giờ cho $S \colon H_2 \to H_3$ là một toán tử thứ hai thỏa mãn $S T = 0$. Khi đó phương trình $T u = g$ có điều kiện cần là $S g = 0$. @fig:dbar-spaces cho thấy ba không gian. Trong trường hợp của ta, $T$ và $S$ là $\bar\partial$ trên các hàm và trên các dạng kiểu $(0, 1)$.

::: figure fig:dbar-spaces {fig=n15-dbar-spaces width=0.9}
Các không gian $H_1$, $H_2$ và $H_3$ cùng các toán tử $T$ và $S$. Hạt nhân của $S$ chứa ảnh của $T$. Trên phần bù trực giao của $\ker S$, toán tử liên hợp $T^*$ bằng 0.
:::

::: lemma lem:dbar-functional (Một bất đẳng thức cho ta một nghiệm) {lean="none: chỉ trường hợp các toán tử bị chặn được hình thức hóa, trong phần bài tập"}
Cho $H_1, H_2, H_3$ là các không gian Hilbert, và cho $T \colon H_1 \to H_2$ và $S \colon H_2 \to H_3$ là các toán tử đóng, xác định trù mật thỏa mãn $\operatorname{ran} T \subseteq \ker S$. Cho $g \in \ker S$, và cho $C \ge 0$ là một số thỏa mãn
$$ \lvert (g, f) \rvert \le C \, \lVert T^* f \rVert \qquad \text{với mọi } f \in \operatorname{dom} T^* \cap \ker S . $$ {#eq:dbar-dual-bound}
Khi đó tồn tại $u \in \operatorname{dom} T$ sao cho $T u = g$ và $\lVert u \rVert \le C$, và ta có thể chọn $u$ trực giao với $\ker T$.
:::

::: proof
*Cận đúng trên toàn bộ $\operatorname{dom} T^*$.* Cho $f \in \operatorname{dom} T^*$. Hạt nhân của $S$ đóng, nên $f = f_1 + f_2$ với $f_1 \in \ker S$ và $f_2$ trực giao với $\ker S$, theo @thm:hilb-decomposition. Với $u \in \operatorname{dom} T$ ta có $T u \in \ker S$ và $(f_2, T u) = 0$. Vậy $f_2 \in \operatorname{dom} T^*$ và $T^* f_2 = 0$. Khi đó $f_1 = f - f_2$ thuộc $\operatorname{dom} T^* \cap \ker S$, và $T^* f_1 = T^* f$. Vì $g \in \ker S$ nên ta cũng có $(g, f_2) = 0$. Do đó
$$ \lvert (g, f) \rvert = \lvert (g, f_1) \rvert \le C \, \lVert T^* f_1 \rVert = C \, \lVert T^* f \rVert . $$

*Một phiếm hàm.* Ta đặt $\ell(T^* f) = (g, f)$ trên $\operatorname{ran} T^*$. Nếu $T^* f = T^* f'$ thì áp dụng cận với $f - f'$, ta được $(g, f) = (g, f')$. Vậy $\ell$ được xác định đúng đắn và tuyến tính, và $\lvert \ell(h) \rvert \le C \, \lVert h \rVert$. Phiếm hàm này mở rộng được lên bao đóng $M$ của $\operatorname{ran} T^*$ với cùng cận đó. Áp dụng @thm:hilb-riesz-frechet trên $M$, ta được $u \in M$ sao cho $\lVert u \rVert \le C$ và
$$ (u, T^* f) = (g, f) \qquad \text{với mọi } f \in \operatorname{dom} T^* . $$

*Phương trình.* Ta lấy liên hợp phức hai vế: $(T^* f, u) = (f, g)$. Theo phần 2 của @lem:dbar-double-adjoint, ta có $u \in \operatorname{dom} T$ và $T u = g$. Theo phần 3, mỗi vectơ của $\operatorname{ran} T^*$ trực giao với $\ker T$, nên $u \in M$ cũng vậy.
:::

Bất đẳng thức cũng là điều kiện cần. Nếu $T u = g$ thì $\lvert (g, f) \rvert = \lvert (T u, f) \rvert = \lvert (u, T^* f) \rvert \le \lVert u \rVert \, \lVert T^* f \rVert$ với mọi $f \in \operatorname{dom} T^*$. Vậy số $C$ nhỏ nhất trong @eq:dbar-dual-bound là chuẩn nhỏ nhất của một nghiệm.

Bổ đề nói về từng $g$ một. Ảnh của $T$ không nhất thiết đóng (@exr:dbar-range-not-closed).

::: check chk:dbar-operators
1. Chứng minh của @lem:dbar-functional dùng giả thiết $T$ là toán tử đóng ở chỗ nào, và dùng giả thiết $S$ là toán tử đóng ở chỗ nào?
2. Cho $T$ là một toán tử bị chặn trên toàn bộ $H_1$. Tập $\operatorname{dom} T^*$ là gì?
3. Giả sử $T$ đóng và $u$ là một nghiệm của $T u = g$, và gọi $P$ là phép chiếu trực giao từ $H_1$ lên $\ker T$. Chỉ ra rằng $u - P u$ là nghiệm có chuẩn nhỏ nhất.
:::
