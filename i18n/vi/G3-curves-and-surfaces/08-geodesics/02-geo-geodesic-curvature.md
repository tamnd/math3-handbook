---
title: Độ cong trắc địa
source: content/G3-curves-and-surfaces/08-geodesics/02-geo-geodesic-curvature.md
source_hash: "e3f5bed6"
translator: agent
reviewed_by: ""
---

Chương 5 lấy phần gia tốc của một đường cong theo pháp tuyến của mặt và gọi nó là độ cong pháp tuyến. Ở đây ta lấy phần còn lại, phần nằm trong mặt phẳng tiếp xúc. Nó đo đường cong rẽ như thế nào bên trong mặt, và nó là đạo hàm hiệp biến của vận tốc.

Trong mục này $S$ được định hướng bởi một trường pháp tuyến đơn vị $\mathbf{N}$, hoặc ta làm việc trong một phần của $S$ mà ở đó ta đã chọn một trường như vậy. Như ở Chương 5, ta viết $\mathbf{n}$ cho pháp tuyến chính của một đường cong. Cho $\boldsymbol{\alpha}$ là một đường cong trên $S$ có tốc độ đơn vị, và cho $\mathbf{T} = \boldsymbol{\alpha}'$. Tại mỗi điểm, ba vectơ $\mathbf{T}$, $\mathbf{N} \times \mathbf{T}$, $\mathbf{N}$ là một cơ sở trực chuẩn của $\mathbb{R}^3$ có hướng dương. Vectơ $\mathbf{N} \times \mathbf{T}$ tiếp xúc với $S$. Nó là $\mathbf{T}$ quay một góc vuông trong mặt phẳng tiếp xúc, theo chiều mà hướng của mặt cho. Cơ sở này là [hệ khung Darboux]{.idx} của đường cong.

## Hai phần của độ cong

::: definition def:geo-geodesic-curvature (Độ cong trắc địa)
**Độ cong trắc địa** của đường cong tốc độ đơn vị $\boldsymbol{\alpha}$ trên mặt định hướng $S$ là hàm
$$ \kappa_g = \langle \boldsymbol{\alpha}'', \mathbf{N} \times \mathbf{T} \rangle . $$ {#eq:geo-kg}
Với một đường cong chính quy có tham số bất kỳ, $\kappa_g$ tại một điểm là độ cong trắc địa tại điểm đó của phép tham số hóa lại theo độ dài cung cùng chiều.
:::

::: lean def:geo-geodesic-curvature
:::

Trên một mặt phẳng với pháp tuyến $\mathbf{N} = (0, 0, 1)$, vectơ $\mathbf{N} \times \mathbf{T}$ là $J\mathbf{T}$, và $\kappa_g$ là độ cong có dấu $\kappa_s$ của @def:gpc-signed-curvature. Vậy độ cong trắc địa có dấu, giống như $\kappa_s$. Nó đổi dấu khi ta đổi $\mathbf{N}$ hoặc đổi chiều của đường cong.

::: theorem thm:geo-curvature-split (Độ cong tách thành hai phần)
Cho $\boldsymbol{\alpha}$ là một đường cong tốc độ đơn vị trên mặt định hướng $S$, với độ cong $\kappa$, độ cong pháp tuyến $k_n$ và độ cong trắc địa $\kappa_g$. Khi đó
$$ \boldsymbol{\alpha}'' = k_n\,\mathbf{N} + \kappa_g\,\mathbf{N} \times \mathbf{T} , \qquad \frac{D\boldsymbol{\alpha}'}{ds} = \kappa_g\,\mathbf{N} \times \mathbf{T} , \qquad \kappa^2 = k_n^2 + \kappa_g^2 . $$ {#eq:geo-split}
Độ cong trắc địa chỉ phụ thuộc vào dạng cơ bản thứ nhất và hướng: một phép đẳng cự địa phương giữ nguyên hướng thì giữ nguyên $\kappa_g$.
:::

::: proof
Vì $\langle \mathbf{T}, \mathbf{T} \rangle = 1$, lấy đạo hàm ta được $\langle \boldsymbol{\alpha}'', \mathbf{T} \rangle = 0$. Vậy $\boldsymbol{\alpha}''$ là một tổ hợp của hai vectơ còn lại của cơ sở trực chuẩn, với các hệ số $\langle \boldsymbol{\alpha}'', \mathbf{N} \rangle = k_n$ (@eq:gmap-kn) và $\langle \boldsymbol{\alpha}'', \mathbf{N} \times \mathbf{T} \rangle = \kappa_g$. Phép chiếu lên mặt phẳng tiếp xúc bỏ đi số hạng chứa $\mathbf{N}$, và ta được công thức thứ hai. Công thức thứ ba là định lý Pythagoras, vì $\kappa = \lVert \boldsymbol{\alpha}'' \rVert$.

Với khẳng định cuối, công thức thứ hai cho $\kappa_g = \langle D\boldsymbol{\alpha}'/ds, \mathbf{N} \times \mathbf{T} \rangle$. Trong một bản đồ $\mathbf{x}$ cùng hướng với $\mathbf{N}$, vectơ $\mathbf{N} \times \mathbf{T}$ là vectơ tiếp xúc đơn vị $\mathbf{w}$ với $\langle \mathbf{w}, \mathbf{T} \rangle = 0$ mà $(\mathbf{T}, \mathbf{w})$ có định thức dương trong cơ sở $\mathbf{x}_u$, $\mathbf{x}_v$. Vậy các hệ số của nó trong cơ sở này chỉ phụ thuộc vào $E$, $F$, $G$ và các hệ số của $\mathbf{T}$. Các hệ số của $D\boldsymbol{\alpha}'/ds$ chỉ phụ thuộc vào $E$, $F$, $G$ theo @thm:geo-covariant-intrinsic. Một phép đẳng cự địa phương $\boldsymbol{\varphi}$ giữ nguyên hướng biến $\mathbf{x}$ thành một bản đồ $\boldsymbol{\varphi} \circ \mathbf{x}$ có cùng $E$, $F$, $G$ và có hướng của ảnh. Vậy nó không làm thay đổi các hệ số.
:::

::: lean thm:geo-curvature-split
:::

Vậy vectơ độ cong $\kappa\,\mathbf{n}$ của một đường cong trên $S$ có một phần cắt ngang mặt và một phần nằm dọc theo mặt. Phần thứ nhất như nhau cho mọi đường cong có cùng tiếp tuyến, theo @thm:gmap-meusnier. Phần thứ hai là sự rẽ mà một con bọ trên mặt cảm nhận được, và chỉ phần thứ hai là nội tại.

Trên mặt cầu đơn vị với pháp tuyến hướng ra ngoài $\mathbf{N}(\mathbf{p}) = \mathbf{p}$, mọi đường cong có $k_n = -1$ theo @eq:gmap-kn-second, vì $d\mathbf{N}_{\mathbf{p}}$ là ánh xạ đồng nhất. Vĩ tuyến $v = v_0$ có bán kính $\cos v_0$ và do đó $\kappa = 1/\cos v_0$. Theo @eq:geo-split, $\kappa_g^2 = \kappa^2 - 1 = \tan^2 v_0$. Độ cong trắc địa bằng $0$ trên xích đạo và lớn ở gần cực, nơi đường tròn nhỏ và rẽ nhanh khi nhìn từ mặt cầu.

## Công thức Liouville

Trong một bản đồ trực giao có một công thức cho $\kappa_g$, trong đó xuất hiện góc của đường cong với các đường tọa độ. Đây là dạng trên mặt của @prop:gpc-angle-derivative, mệnh đề nói rằng $\theta' = \kappa_s$ với một đường cong phẳng.

Cho $\mathbf{x}$ là một bản đồ với $F = 0$ có hướng của $\mathbf{N}$. Các vectơ
$$ \mathbf{e}_1 = \frac{\mathbf{x}_u}{\sqrt{E}} , \qquad \mathbf{e}_2 = \frac{\mathbf{x}_v}{\sqrt{G}} $$
là một cơ sở trực chuẩn của mặt phẳng tiếp xúc, và $\mathbf{N} = \mathbf{e}_1 \times \mathbf{e}_2$. Cho $\boldsymbol{\alpha}(s) = \mathbf{x}(u(s), v(s))$ có tốc độ đơn vị. Các hệ số của $\mathbf{T}$ trong cơ sở $\mathbf{e}_1$, $\mathbf{e}_2$ cho một ánh xạ trơn vào đường tròn đơn vị. Theo @thm:gpc-lifting nó có một hàm góc $\theta$, sao cho
$$ \mathbf{T} = \cos\theta\,\mathbf{e}_1 + \sin\theta\,\mathbf{e}_2 , $$ {#eq:geo-angle}
và $\theta$ trơn theo lập luận của @prop:gpc-angle-derivative. Đó là góc từ đường $u$ đến đường cong.

::: theorem thm:geo-liouville (Công thức Liouville)
Trong tình huống này,
$$ \kappa_g = \theta' + \frac{G_u\,v' - E_v\,u'}{2\sqrt{EG}} . $$ {#eq:geo-liouville}
:::

::: proof
Vì $\mathbf{N} \times \mathbf{e}_1 = \mathbf{e}_2$ và $\mathbf{N} \times \mathbf{e}_2 = -\mathbf{e}_1$, ta có $\mathbf{N} \times \mathbf{T} = -\sin\theta\,\mathbf{e}_1 + \cos\theta\,\mathbf{e}_2$. Đạo hàm của @eq:geo-angle là
$$ \mathbf{T}' = \theta'\,(-\sin\theta\,\mathbf{e}_1 + \cos\theta\,\mathbf{e}_2) + \cos\theta\,\mathbf{e}_1' + \sin\theta\,\mathbf{e}_2' , $$
trong đó $\mathbf{e}_i'$ là đạo hàm của $\mathbf{e}_i \circ \boldsymbol{\alpha}$. Các trường $\mathbf{e}_1$ và $\mathbf{e}_2$ có độ dài $1$ và trực giao, nên $\langle \mathbf{e}_1', \mathbf{e}_1 \rangle = \langle \mathbf{e}_2', \mathbf{e}_2 \rangle = 0$ và $\langle \mathbf{e}_2', \mathbf{e}_1 \rangle = -\langle \mathbf{e}_1', \mathbf{e}_2 \rangle$. Vậy
$$ \kappa_g = \langle \mathbf{T}', \mathbf{N} \times \mathbf{T} \rangle = \theta' + \cos^2\theta\,\langle \mathbf{e}_1', \mathbf{e}_2 \rangle + \sin^2\theta\,\langle \mathbf{e}_1', \mathbf{e}_2 \rangle = \theta' + \langle \mathbf{e}_1', \mathbf{e}_2 \rangle . $$
Đạo hàm của $\mathbf{e}_1 = \mathbf{x}_u/\sqrt{E}$ là một bội của $\mathbf{x}_u$ cộng với $(u'\,\mathbf{x}_{uu} + v'\,\mathbf{x}_{uv})/\sqrt{E}$, và $\mathbf{x}_u$ trực giao với $\mathbf{e}_2$. Với $F = 0$, các đạo hàm của $E$ và $F$ cho $\langle \mathbf{x}_{uu}, \mathbf{x}_v \rangle = F_u - \tfrac{1}{2}E_v = -\tfrac{1}{2}E_v$, và đạo hàm của $G$ cho $\langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle = \tfrac{1}{2}G_u$. Vậy
$$ \langle \mathbf{e}_1', \mathbf{e}_2 \rangle = \frac{-E_v\,u' + G_u\,v'}{2\sqrt{EG}} . $$
:::

Chương 9 chứng minh cùng công thức này trong mọi bản đồ dương, kể cả khi $F \ne 0$. Ở đó bổ đề khung (@lem:lgb-frame) cho @eq:lgb-kappa-g, với $\mathbf{e}_2 = \mathbf{N} \times \mathbf{e}_1$ thay cho $\mathbf{x}_v/\sqrt{G}$. Khi $F = 0$ hai hệ khung trùng nhau, và số hạng $a\,u' + b\,v'$ của Chương 9 chính là phân thức trong @eq:geo-liouville.

Công thức một lần nữa cho thấy $\kappa_g$ là nội tại. Trên các đường tọa độ của bản đồ nó có dạng ngắn gọn. Một đường $u$, với $v$ không đổi và tốc độ $u' = 1/\sqrt{E}$, có $\theta = 0$, và một đường $v$ có $\theta = \pi/2$ và $v' = 1/\sqrt{G}$. Vậy
$$ \kappa_g(u\text{-đường}) = -\frac{E_v}{2E\sqrt{G}} , \qquad \kappa_g(v\text{-đường}) = \frac{G_u}{2G\sqrt{E}} . $$ {#eq:geo-kg-lines}
Trên một [[surface-of-revolution|mặt tròn xoay]] $\mathbf{x}(u, v) = (\varphi(v)\cos u, \varphi(v)\sin u, \psi(v))$ với $\varphi > 0$, ta có $E = \varphi^2$, $F = 0$ và $G = \varphi'^2 + \psi'^2$. Các kinh tuyến, tức là các đường $v$, có $\kappa_g = 0$ vì $G_u = 0$. Các vĩ tuyến, tức là các đường $u$, có $\kappa_g = -\varphi'/(\varphi\sqrt{G})$. Trên mặt cầu của @ex:geo-transport-latitude, $\varphi = \cos v$ và $G = 1$, nên $\kappa_g = \tan v$ với pháp tuyến bản đồ, ở đây là pháp tuyến hướng ra ngoài. Một vĩ tuyến có $\kappa_g = 0$ đúng tại nơi $\varphi' = 0$, ở chỗ rộng nhất hoặc hẹp nhất của mặt.

::: check chk:geo-geodesic-curvature
1. Tìm $k_n$ và $\kappa_g$ của một đường tròn bán kính $r$ trong mặt phẳng $z = 0$, với pháp tuyến $(0, 0, 1)$.
2. Một đường cong trên mặt cầu đơn vị có $\kappa = 2$ tại một điểm. Tại đó $\lvert \kappa_g \rvert$ có thể bằng bao nhiêu?
3. Dùng @eq:geo-kg-lines để tìm $\kappa_g$ của các tia $\theta = \text{hằng số}$ và các đường tròn $r = \text{hằng số}$ trong bản đồ cực của @ex:egr-polar, với pháp tuyến $(0, 0, 1)$.
:::
