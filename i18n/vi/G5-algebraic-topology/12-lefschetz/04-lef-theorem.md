---
title: "Định lý điểm bất động"
source: content/G5-algebraic-topology/12-lefschetz/04-lef-theorem.md
source_hash: "0de83635"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng một ánh xạ có $L(f) \neq 0$ thì có một điểm bất động. Ý tưởng giống ý tưởng của công thức vết Hopf: một ánh xạ dịch mọi điểm đi xa sẽ dịch mọi ô nhỏ ra khỏi chính nó, nên mọi phần tử đường chéo của các ma trận tế bào của nó bằng $0$.

## Định lý

Các phức đơn hình hữu hạn là các phức CW. Các ô của $|\mathcal{L}|$ là các đơn hình mở của nó, và ánh xạ đặc trưng của một đơn hình $s$ là ánh xạ afin từ một đơn hình chuẩn lên $|s|$, một hình đĩa có cùng số chiều. Định lý đúng cho các co rút của những không gian này: một không gian $X$ là một co rút như vậy nếu có các ánh xạ $i \colon X \to |\mathcal{K}|$ và $r \colon |\mathcal{K}| \to X$ với $r i = \mathrm{id}_X$ cho một phức đơn hình hữu hạn $\mathcal{K}$ (@def:htpy-retraction).

::: theorem thm:lef-lefschetz (Định lý điểm bất động Lefschetz) {lean="none: Mathlib không có định lý điểm bất động Lefschetz"}
Cho $X$ là một co rút của một phức đơn hình hữu hạn, và cho $f \colon X \to X$ là một ánh xạ có $L(f) \neq 0$. Khi đó $f$ có một điểm bất động.
:::

Ta gọi đây là **định lý điểm bất động Lefschetz**. Chứng minh trước hết giả sử $X = |\mathcal{K}|$.

1. Nếu $f$ dịch mỗi điểm đi một khoảng lớn hơn $\varepsilon$, ta chia nhỏ cho đến khi các đơn hình có đường kính nhỏ hơn $\frac{\varepsilon}{2}$.
2. Một xấp xỉ đơn hình $g$ ở trong khoảng $\frac{\varepsilon}{2}$ quanh $f$, nên $g$ dịch mỗi đơn hình ra khỏi chính nó.
3. Khi đó công thức vết Hopf cho $L(g) = 0$, và $L(f) = L(g)$.
4. Trường hợp một co rút quy về $|\mathcal{K}|$ nhờ quy tắc 4 của @prop:lef-homotopy-invariance.

::: proof
Các bước 1 đến 3. Đặt $X = |\mathcal{K}|$, và giả sử $f(x) \neq x$ với mọi $x$. Hàm $x \mapsto |x - f(x)|$ liên tục và dương trên không gian compact $X$, nên nó có một giá trị nhỏ nhất $\varepsilon > 0$. Chọn $s$ với $\operatorname{mesh} \operatorname{Sd}^s \mathcal{K} < \frac{\varepsilon}{2}$, và đặt $\mathcal{K}' = \operatorname{Sd}^s \mathcal{K}$, một phép tam giác phân của $X$. Theo @thm:lef-simplicial-approximation, có một xấp xỉ đơn hình $g \colon \operatorname{Sd}^r \mathcal{K}' \to \mathcal{K}'$ của $f$, đồng luân với $f$. Theo nhận xét sau chứng minh của định lý đó, $|f(x) - g(x)| < \frac{\varepsilon}{2}$, nên $|x - g(x)| > \frac{\varepsilon}{2}$ với mọi $x$.

Cho $X$ cấu trúc CW có các ô là các đơn hình mở của $\mathcal{K}'$. Khung $k$ chiều của nó là một hợp các đơn hình có số chiều không vượt quá $k$ của $\operatorname{Sd}^r \mathcal{K}'$, và $g$ ánh xạ chúng vào khung $k$ chiều. Vậy $g$ là ánh xạ tế bào. Cho $\sigma$ là một đơn hình $k$ chiều của $\mathcal{K}'$. Với $x \in |\sigma|$ ta có $|x - g(x)| > \frac{\varepsilon}{2} > \operatorname{diam} |\sigma|$, nên $g(x) \notin |\sigma|$. Phần tử đường chéo của $g_k$ tại $\sigma$ là bậc của hợp thành của $g$ trên $|\sigma|$ với ánh xạ thương lên mặt cầu $|\sigma| / \partial |\sigma|$ của $X^k / X^{k-1}$. Hợp thành đó là ánh xạ hằng, vì $g(|\sigma|)$ không gặp đơn hình mở. Vậy mọi phần tử đường chéo bằng $0$, và @thm:lef-hopf-trace cho $L(g) = 0$. Theo @prop:lef-homotopy-invariance, $L(f) = L(g) = 0$.

Bước 4. Giả sử $r i = \mathrm{id}_X$ với $i \colon X \to |\mathcal{K}|$, và đặt $F = i f r \colon |\mathcal{K}| \to |\mathcal{K}|$. Theo quy tắc 4 của @prop:lef-homotopy-invariance, $L(F) = L((i f) r) = L(r (i f)) = L(f) \neq 0$. Theo các bước 1 đến 3, $F(y) = y$ với một $y$ nào đó. Khi đó $y \in i(X)$, chẳng hạn $y = i(x)$ với $x = r(y)$, và $i(f(x)) = i f r (y) = y = i(x)$. Vì $r i = \mathrm{id}$ nên ánh xạ $i$ là đơn ánh, do đó $f(x) = x$.
:::

Định lý chỉ cần đồng điều hữu tỉ, nhưng nó không nói gì khi $L(f) = 0$. Phép phản xạ của $S^2$ trong Mục 12.1 có $L = 0$ và có cả một đường tròn các điểm bất động.

Mỗi đa tạp compact, và mỗi phức CW hữu hạn, là một co rút của một phức đơn hình hữu hạn [@hatcher2002, Section 2.C]. Ta dùng sự kiện này mà không chứng minh. Nó bao gồm các mặt cầu, các không gian xạ ảnh và các mặt.

## Các không gian có tính chất điểm bất động

Ta nói một không gian $X$ có **tính chất điểm bất động** nếu mỗi ánh xạ $X \to X$ đều có một điểm bất động.

::: proposition prop:lef-brouwer (Lại là định lý Brouwer) {lean="none: chứng minh cần định lý điểm bất động Lefschetz, mà Mathlib không có"}
Cho $X$ là một co rút của một phức đơn hình hữu hạn với $H_0(X; \mathbb{Q}) \cong \mathbb{Q}$ và $H_k(X; \mathbb{Q}) = 0$ với $k > 0$. Khi đó $X$ có tính chất điểm bất động. Nói riêng, điều này đúng khi $X$ co rút được, như hình đĩa $D^n$.
:::

::: proof
Không gian $X$ liên thông đường, nên $f_*$ gửi lớp của một điểm tới lớp của một điểm, cùng một phần tử sinh của $H_0(X; \mathbb{Q})$. Vậy $L(f) = 1$, và @thm:lef-lefschetz áp dụng được. Một không gian co rút được có đồng điều của một điểm (@def:htpy-contractible, @thm:shom-homotopy-invariance). Hình đĩa $D^n$ đồng phôi với một đơn hình đóng, vốn là một phức đơn hình hữu hạn.
:::

Đây là chứng minh thứ ba của định lý Brouwer trong cuốn sách này, sau @thm:fgrp-brouwer và @cor:exc-brouwer. Nó cũng áp dụng cho các không gian như nón trên một phức đơn hình hữu hạn, hay một cây hữu hạn.

Không thể bỏ tính compact. Đường thẳng $\mathbb{R}$ và khoảng mở $(0, 1)$ co rút được, nhưng $x \mapsto x + 1$ và $x \mapsto x^2$ dịch mọi điểm của chúng. Một co rút của một phức đơn hình hữu hạn là compact, vì nó là ảnh của một không gian compact qua phép co rút, nên @prop:lef-brouwer không áp dụng cho chúng.

Tính chất điểm bất động truyền sang các co rút. Cho $r \colon X \to A$ là một phép co rút lên một không gian con $A$ (@def:htpy-retraction), và cho $f \colon A \to A$ là một ánh xạ. Nếu $X$ có tính chất điểm bất động thì $f r \colon X \to X$ giữ cố định một điểm $x$ nào đó. Điểm $x = f(r(x))$ này nằm trong $A$, nên $r(x) = x$ và $f(x) = x$. Đường tròn không có tính chất này, vì $z \mapsto -z$ dịch mọi điểm. Vậy $S^1$ không phải là một co rút của $D^2$, và ta thu được @cor:fgrp-no-retraction một lần nữa.

::: proposition prop:lef-even-projective (Các không gian xạ ảnh chẵn chiều) {lean="none: chứng minh cần định lý điểm bất động Lefschetz, mà Mathlib không có"}
Cho $n \ge 1$. Các không gian $\mathbb{R}P^{2n}$ và $\mathbb{C}P^{2n}$ có tính chất điểm bất động. Các không gian $\mathbb{R}P^{2n-1}$ và $\mathbb{C}P^{2n-1}$ thì không.
:::

::: proof
Theo @prop:cell-rpn, các nhóm $H_k(\mathbb{R}P^{2n})$ với $k > 0$ là hữu hạn. Vậy $H_k(\mathbb{R}P^{2n}; \mathbb{Q}) = 0$ với $k > 0$, và @prop:lef-brouwer áp dụng được.

Cho $f$ là một ánh xạ của $\mathbb{C}P^{2n}$, và $\alpha$ là một phần tử sinh của $H^2(\mathbb{C}P^{2n})$. Khi đó $f^* \alpha = d \alpha$ với một số nguyên $d$, và $f^*(\alpha^k) = d^k \alpha^k$, vì $f^*$ là một đồng cấu vành. Theo @thm:cup-projective, $\alpha^k$ sinh ra $H^{2k}$. Theo @prop:coh-free-case, $H^{2k} \cong \operatorname{Hom}(H_{2k}, \mathbb{Z})$, và $f^*$ là đối ngẫu của $f_*$. Vậy $f_*$ cũng nhân $H_{2k} \cong \mathbb{Z}$ với $d^k$, và
$$ L(f) = 1 + d + d^2 + \cdots + d^{2n} . $$
Với $d = 1$, giá trị này là $2n + 1$. Trong trường hợp còn lại, nó bằng $(d^{2n+1} - 1)/(d - 1)$, và $d^{2n+1} \neq 1$ với một số nguyên $d \neq 1$. Vậy $L(f) \neq 0$.

Với các không gian lẻ chiều, ánh xạ tuyến tính $(x_1, x_2, \ldots, x_{2n-1}, x_{2n}) \mapsto (-x_2, x_1, \ldots, -x_{2n}, x_{2n-1})$ của $\mathbb{R}^{2n}$ không có vectơ riêng thực nào, nên ánh xạ mà nó cảm sinh trên $\mathbb{R}P^{2n-1}$ không giữ cố định đường thẳng nào. Trên $\mathbb{C}P^{2n-1}$, dùng $[z_1 : z_2 : \cdots] \mapsto [-\bar{z}_2 : \bar{z}_1 : \cdots]$, với cùng quy tắc trên mỗi cặp. Một điểm bất động sẽ cho $-\bar{z}_2 = \lambda z_1$ và $\bar{z}_1 = \lambda z_2$ với một $\lambda \in \mathbb{C}$ nào đó. Khi đó $-\bar{z}_2 = \lambda \bar{\lambda} \bar{z}_2$, nên $z_2 = 0$ và $z_1 = 0$, với mỗi cặp.
:::

Trên $\mathbb{R}P^2$, một ánh xạ tuyến tính khả nghịch của $\mathbb{R}^3$ có đúng một đường thẳng riêng thực cảm sinh một ánh xạ có đúng một điểm bất động (@fig:lef-rp2). Với một ánh xạ không đến từ một ma trận, điểm bất động vẫn có đó, nhưng không có công thức nào cho nó.

::: figure fig:lef-rp2 {fig=g5-lef-rp2 width=0.55}
Mặt phẳng xạ ảnh như hình đĩa $x^2 + y^2 \le 1$, trong đó một điểm $(x, y)$ đại diện cho đường thẳng qua $(x, y, \sqrt{1 - x^2 - y^2})$, với các điểm biên đối diện được đồng nhất. Các mũi tên cho thấy ánh xạ cảm sinh bởi $M = \begin{pmatrix} \cos \theta & -\sin \theta & 0 \\ \sin \theta & \cos \theta & 0 \\ 0 & 0 & 2 \end{pmatrix}$ với $\theta = \frac{\pi}{6}$. Điểm bất động duy nhất của nó là tâm, tức là đường thẳng của vectơ riêng $e_3$.
:::

## Ánh xạ của các mặt cầu

::: proposition prop:lef-sphere-degree (Ánh xạ của các mặt cầu) {lean="none: chứng minh cần định lý điểm bất động Lefschetz, mà Mathlib không có"}
Cho $n \ge 1$, và cho $f \colon S^n \to S^n$ là một ánh xạ có $\deg f \neq (-1)^{n+1}$. Khi đó $f$ có một điểm bất động. Nếu $n$ chẵn thì mỗi ánh xạ $f$ của $S^n$ có một điểm $x$ với $f(x) = x$ hoặc $f(x) = -x$.
:::

::: proof
Theo @eq:lef-sphere, $L(f) = 1 + (-1)^n \deg f$, và số này bằng $0$ chỉ khi $\deg f = (-1)^{n+1}$. Mặt cầu là biên của một đơn hình, nên @thm:lef-lefschetz áp dụng được. Với $n$ chẵn, điều kiện là $\deg f \neq -1$. Nếu $\deg f = -1$ thì $a f$ có bậc $(-1)(-1) = 1$ theo @prop:cell-antipodal và @thm:cell-degree-properties. Vậy $a f$ có một điểm bất động $x$, và $f(x) = -x$.
:::

Phần 2 của @prop:cell-antipodal đã chứng minh khẳng định thứ nhất theo một cách khác: một ánh xạ không có điểm bất động thì đồng luân với ánh xạ xuyên tâm. Khẳng định thứ hai nói rằng một trường tiếp xúc trên $S^{2n}$ phải triệt tiêu tại đâu đó. Thật vậy, nếu $v(x) \perp x$ và $v(x) \neq 0$ ở mọi nơi, thì $f(x) = v(x) / |v(x)|$ thỏa mãn $f(x) \neq \pm x$. Đây là @prop:cell-hairy-ball một lần nữa.

::: check chk:lef-theorem
1. Hãy chứng tỏ rằng đường tròn không có tính chất điểm bất động, và tính $L$ của một phép quay.
2. Cho $X$ là hình số tám. Hãy tìm một ánh xạ $X \to X$ không có điểm bất động, và tính số Lefschetz của nó.
3. Những ánh xạ $f \colon S^3 \to S^3$ nào không được @prop:lef-sphere-degree bao quát? Hãy cho một ánh xạ như vậy không có điểm bất động.
:::
