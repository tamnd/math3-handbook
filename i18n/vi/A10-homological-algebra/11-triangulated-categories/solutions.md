---
title: "Lời giải"
source: content/A10-homological-algebra/11-triangulated-categories/solutions.md
source_hash: "cc6a7968"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tria-opening
1. Có. Có một $r$ tuyến tính với $rf = 1$, và phương trình này cũng đúng trong $\mathsf{K}(\mathsf{Vect}_k)$. Nếu $fe = 0$ ở đó, thì $e = rfe = 0$.
2. Cho $p\colon \mathbb{Z} \to \mathbb{Z}/2$, và cho $\iota\colon \mathbb{Z}/2 \to \operatorname{cone}(p)$. Khi đó $\iota p = 0$ trong $\mathsf{K}(\mathsf{Ab})$. Một đồng luân từ $0$ đến $\iota$ là một $s\colon \mathbb{Z}/2 \to \mathbb{Z}$ với $ps = 1$. Nhưng $s = 0$, nên $\iota \neq 0$.
3. Với các số nguyên chẵn. Điều kiện là $n = 2s$.
:::

::: answer chk:tria-axioms
1. $X \xrightarrow{-1} X \to 0 \to X[1]$, vì $-u[1] = 1$.
2. $Q = 0$ theo @prop:tria-five. Vậy $f$ là một đẳng cấu, và $g = 0$.
3. $\operatorname{Hom}(W, Y[n]) \cong \operatorname{Hom}(W, Z[n])$ với mọi $n$, qua phép hợp thành với $v[n]$.
:::

::: answer chk:tria-homotopy-category
1. $c(x, y) = (ax, by)$. Mọi $s$ khác thỏa $ds + sd = 0$, nên nó là một cấu xạ phức $A[1] \to B'$. Nó thay đổi $c$ một lượng $\iota' s \pi$.
2. Ở đây $f(x, y) = (x, vy)$, $g(x, z) = (x, z)$ và $h(y, z) = (0, y)$. Vậy $R = Q$ và $g = 1$. Vì $P = \operatorname{cone}(1)$ là co rút được, $f = 0$ và $h = 0$ trong $\mathsf{K}(\mathcal{A})$.
3. Với $u = m$ và $v = n$, điều kiện là $1 = ns^0 - ms^{-1}$. Nó có nghiệm đúng khi $m$ và $n$ không có ước chung nào ngoài $\pm 1$.
:::

::: answer chk:tria-homological
1. $F$ gửi tam giác đến một tam giác phân biệt. Nếu hai trong các vật của nó là $0$, thì vật còn lại cũng vậy, theo TR2 và phần 3 của @prop:tria-five.
2. Có, vì $\operatorname{Hom}(\mathbb{Z}^r, X) = H^0(X)^r$. Nhóm $\mathbb{Z}^{(\mathbb{N})}$ không là một vật compact: cấu xạ đồng nhất của nó là một cấu xạ đến một tổng trực tiếp các bản sao của $\mathbb{Z}$, và nó không nằm trong tổng trực tiếp của các nhóm $\operatorname{Hom}(\mathbb{Z}^{(\mathbb{N})}, \mathbb{Z})$.
3. Lớp là $1 - 1 = 0$. Nhưng $P_6 \not\cong 0$, vì $H^0(P_6) = \mathbb{Z}/6$.
:::

::: answer chk:tria-fractions
1. Phạm trù có một vật và vành tự đồng cấu $\mathbb{Q}$.
2. $Q(0)$ là một đẳng cấu và nó là $0$ (trong một phạm trù cộng tính). Vậy $Q(X) = 0$.
3. Chúng thay cho $3/2$ và $5/6$. Một cách bổ sung là $x = 2$, $f' = 1$, vì $3 \cdot 2 = 6 \cdot 1$. Hợp thành là mái $(4, 5)$, tức là $5/4$.
:::

::: answer chk:tria-verdier
1. Với $\mathcal{N} = 0$, lớp $S_{\mathcal{N}}$ chỉ có các đẳng cấu, nên $\mathcal{T}/\mathcal{N} = \mathcal{T}$. Với $\mathcal{N} = \mathcal{T}$, mọi vật của thương là $0$.
2. Phép chiếu $X \oplus N \to X$ có vật thứ ba $N[1]$, nên nó nằm trong $S_{\mathcal{N}}$.
3. Vành tự đồng cấu của $\mathbb{Z}$ trở thành $\mathbb{Q}$, nên $\mathbb{Z}$ khác $0$. Vật $P_6$ nằm trong $\mathcal{N}$ và trở thành $0$.
:::

::: answer chk:tria-limits
1. Ống lồng thứ nhất là $X$. Trong ống lồng thứ hai, $1 - j$ là một đẳng cấu, nên ống lồng là $0$.
2. Bước $\operatorname{Hom}(C, \bigoplus X_n) = \bigoplus \operatorname{Hom}(C, X_n)$.
3. Giới hạn là giới hạn của $\operatorname{Hom}(\mathbb{Z}, \mathbb{Z}[1]) = 0$. Vậy $\operatorname{Hom}(T, \mathbb{Z}[1])$ là $R^1\lim$ của $\cdots \xrightarrow{2} \mathbb{Z} \xrightarrow{2} \mathbb{Z}$, tức là $\mathbb{Z}_2/\mathbb{Z}$, với các số nguyên $2$-adic $\mathbb{Z}_2$.
:::

## Lời giải

::: solution exr:tria-rotate
Bước thứ ba cho $(-u[1], -v[1], -w[1])$, bước thứ tư cho $(-v[1], -w[1], u[2])$, và bước thứ năm cho
$$ Z[1] \xrightarrow{\ -w[1]\ } X[2] \xrightarrow{\ u[2]\ } Y[2] \xrightarrow{\ v[2]\ } Z[2] . $$
:::

::: solution exr:tria-iso
Bộ ba $(1_X, u, 0)$ là một đẳng cấu từ tam giác $X \xrightarrow{1} X \to 0 \to X[1]$ đến tam giác này. Vậy TR1 áp dụng được.
:::

::: solution exr:tria-k0-shift
Ta biết $[X[1]] = -[X]$. Với $X[-1]$ thay cho $X$, đây là $[X[-1]] = -[X]$, và quy nạp cho công thức. Tam giác $X \to X \oplus Y \to Y \xrightarrow{0} X[1]$ là tổng của $X \xrightarrow{1} X \to 0 \to X[1]$ và $0 \to Y \xrightarrow{1} Y \to 0$, nên nó là phân biệt theo @exr:tria-sum. Điều này cho công thức thứ hai. Một phần tử của nhóm là một tổng hữu hạn các số hạng $\pm[X_i]$. Nó là lớp của tổng trực tiếp của các vật $X_i$ và $X_i[1]$, ứng với các dấu $+$ và $-$.
:::

::: solution exr:tria-sum
Cho $(u, v, w)$ và $(u', v', w')$ là phân biệt, và lấy một tam giác phân biệt $X \oplus X' \xrightarrow{u \oplus u'} Y \oplus Y' \to C \to (X \oplus X')[1]$. TR3 với các phép chiếu cho $C \to Z$ và $C \to Z'$. Cùng nhau, chúng là một cấu xạ $c\colon C \to Z \oplus Z'$, và $(1, 1, c)$ là một cấu xạ đến tổng của hai tam giác. Hàm tử $\operatorname{Hom}(W, -)$ tạo ra các dãy khớp từ cả hai hàng. Theo bổ đề năm, $\operatorname{Hom}(W, c)$ là song ánh với mỗi $W$, nên $c$ là một đẳng cấu, và TR1 áp dụng được.

Cấu xạ $0\colon X' \to X$ là tổng của $X' \to 0$ và $0 \to X$. Các vật thứ ba của chúng là $X'[1]$ và $X$. Vậy câu trả lời là $X \oplus X'[1]$.
:::

::: solution exr:tria-composites
Hình vuông với $1_X$, $u$ trên hai vật đầu tiên đi từ $X \xrightarrow{1} X \to 0 \to X[1]$ đến $(u, v, w)$, và nó giao hoán. Theo TR3, có một $c\colon 0 \to Z$ với $vu = c \circ 0 = 0$. Với $(v, w, -u[1])$, điều này nói rằng $wv = 0$, và với phép xoay tiếp theo, nó nói rằng $-u[1]w = 0$.
:::

::: solution exr:tria-mono-splits
Cho $u$ là đơn cấu. Theo @prop:tria-composites, dịch chuyển đi $-1$, ta có $u \circ w[-1] = 0$. Vậy $w[-1] = 0$ và $w = 0$.

Cho $w = 0$. Trong @eq:tria-hom-into với $W = X$, phần tử $1_X$ đi đến $\pm w[-1] = 0$. Vậy nó đến từ một $r\colon Y \to X$, và $ru = 1$. Trong @eq:tria-hom-out với $W = Z$, phần tử $1_Z$ đi đến $w = 0$. Vậy nó đến từ một $s\colon Z \to Y$, và $vs = 1$.

Nếu $ru = 1$, thì $u$ là đơn cấu. Nếu $vs = 1$, thì $w = wvs = 0$.
:::

::: solution exr:tria-two-of-three
Phần 1 của @prop:tria-five xử lý $a$ và $b$. Bộ ba $(b, c, a[1])$ là một cấu xạ của các tam giác đã xoay. Vậy nếu $b$ và $c$ là các đẳng cấu, thì $a[1]$ cũng vậy, và $a$ cũng vậy. Một phép xoay nữa xử lý $c$ và $a$.

Với câu hỏi thứ hai, câu trả lời là không. Cho $V$ là tổng của đếm được bản sao của $k[n]$ với mỗi $n$, trong $\mathsf{K}(\mathsf{Vect}_k)$. Khi đó $V \cong V \oplus V \cong V \oplus V[1]$. Vật thứ ba của $0\colon V \to V$ là $V \oplus V[1] \cong V$. Vật thứ ba của phép nhúng thứ nhất $V \to V \oplus V \cong V$ cũng là $V$. Vậy mọi vật của hai tam giác đẳng cấu với $V$, nhưng cấu xạ thứ nhất chỉ là $0$ trong một tam giác.
:::

::: solution exr:tria-split
Theo @prop:tria-mono-splits, có một $r$ với $ru = 1$. Bộ ba $(1_X, (r, v), 1_Z)$ là một cấu xạ đến tam giác chẻ: $(r, v)u = (1, 0)$, phép chiếu của $(r, v)$ lên $Z$ là $v$, và cả hai cấu xạ thứ ba là $0$. Tam giác chẻ là phân biệt (@exr:tria-k0-shift). Theo @exr:tria-two-of-three, cấu xạ ở giữa là một đẳng cấu.
:::

::: solution exr:tria-graded
Trên một trường, mỗi phức $C$ là tổng của $H(C)$, với vi phân $0$, và một phức co rút được. Các cấu xạ đồng luân của các phức với vi phân $0$ là bằng nhau. Vậy $H$ là một tương đương từ $\mathsf{K}(\mathsf{Vect}_k)$ đến $\mathcal{T}$, và nó phù hợp với các phép dịch chuyển.

Nó gửi các tam giác phân biệt đến các tam giác khớp, theo @prop:lexh-cone-sequence. Ngược lại, cho $(u, v, w)$ là khớp. Khi đó $Z$ là một mở rộng của $(\ker u)[1]$ bởi $\operatorname{coker} u$. Ta chọn một cách chẻ, và tam giác đẳng cấu với $X \to Y \to \operatorname{coker} u \oplus (\ker u)[1] \to X[1]$ với phép chiếu lên $\operatorname{coker} u$ và phép nhúng của $\ker u$. Vậy hai tam giác khớp có cùng $u$ là đẳng cấu với nhau, và một trong số chúng đến từ $\operatorname{cone}(u)$. Vậy các tam giác khớp là ảnh của các tam giác phân biệt, và các tiên đề chuyển từ $\mathsf{K}(\mathsf{Vect}_k)$ sang $\mathcal{T}$.
:::

::: solution exr:tria-kernel
Theo @eq:tria-homological, nếu $H$ là $0$ trên mọi phép dịch chuyển của $X$ và $Y$, nó là $0$ trên mọi phép dịch chuyển của $Z$. Lớp này đóng dưới các phép dịch chuyển và các đẳng cấu, và $H(X \oplus Y) = H(X) \oplus H(Y)$ cho thấy nó là dày. Theo cùng dãy đó, một cấu xạ $s$ nằm trong $S_{\mathcal{N}}$ đúng khi $H(s[n])$ là một đẳng cấu với mọi $n$.
:::

::: solution exr:tria-semisimple
Cho $0 \to A \xrightarrow{i} B \to C \to 0$ là khớp trong $\mathcal{T}$. Khi đó $i$ là đơn cấu. Theo @prop:tria-mono-splits, có một $r$ với $ri = 1$, nên dãy chẻ ra.

Cho $f$ là một cấu xạ trong $\mathcal{T}$. Nó là $f = ip$ với $p$ là toàn cấu và $i$ là đơn cấu. Theo phần thứ nhất, có $r$ và $s$ với $ri = 1$ và $ps = 1$. Vậy $f(sr)f = i(ps)(ri)p = f$. Trong $\mathsf{K}(\mathsf{Ab})$, lấy $f = 2\colon \mathbb{Z} \to \mathbb{Z}$. Mọi tự đồng cấu $h$ của $\mathbb{Z}$ là các số nguyên, và $2h2 = 2$ không có nghiệm. Vậy $\mathsf{K}(\mathsf{Ab})$ không là phạm trù abel.
:::

::: solution exr:tria-cone-not-functor
Ta viết $C(a, b)$ cho cấu xạ được chọn của hình vuông với $a$ và $b$. Cho $(u, v, w)$ là tam giác được chọn của $u$, với $C = C(u)$. Tam giác được chọn của $0 \to C$ có một đẳng cấu $v_0\colon C \to C(0 \to C)$. Tam giác được chọn của $C[-1] \to 0$ có một đẳng cấu $w_0\colon C(C[-1] \to 0) \to C$. Đặt
$$ e = v_0^{-1}C(0, v), \qquad c = C(w[-1], 0)\,w_0^{-1} . $$
Các hình vuông giao hoán, vì $vu = 0$ và $u \circ w[-1] = 0$. Các phương trình trong TR3 nói rằng $ev = v$ và $wc = w$. Hợp thành $C(0, v)C(w[-1], 0)$ thuộc về hình vuông các cấu xạ không từ $C[-1] \to 0$ đến $0 \to C$. Hình vuông này đi qua $0 \to 0$, vốn có vật thứ ba là $0$. Vậy $ec = 0$.

Từ $w(c - 1) = 0$, ta được $c = 1 + vk$ với một $k\colon C \to Y$ nào đó. Từ $(e - 1)v = 0$, ta được $e = 1 + lw$ với một $l\colon X[1] \to C$ nào đó. Vậy
$$ 0 = ec = c + lwc = 1 + vk + lw . $$
Ta hợp thành với $w$ ở bên trái và dùng $wv = 0$. Vậy $w = -wlw$.

Cho $g\colon A \to B$ là một cấu xạ bất kỳ. Theo TR1 và TR2, nó là cấu xạ thứ ba của một tam giác phân biệt $(u, v', g)$ với $B = X[1]$. Theo @prop:tria-five, có một đẳng cấu $a\colon A \to C(u)$ với $g = wa$. Với $h = -a^{-1}l$, ta được $ghg = -wlwa = wa = g$.
:::

::: solution exr:tria-nine
Đặt $d = bu = u'a$. Chọn các tam giác phân biệt $(u, v, w)$, $(u', v', w')$, $(a, a_1, a_2)$, $(b, b_1, b_2)$ và $(d, d_1, d_2)$ với các vật thứ ba $Z$, $Z'$, $X''$, $Y''$ và $D$.

Hình bát diện của $d = bu$ cho $f_1\colon Z \to D$ và $g_1\colon D \to Y''$ với
$$ f_1v = d_1b, \qquad d_2f_1 = w, \qquad g_1d_1 = b_1, \qquad b_2g_1 = u[1]d_2 , $$
và $(f_1, g_1, v[1]b_2)$ là phân biệt. Hình bát diện của $d = u'a$ cho $f_2\colon X'' \to D$ và $g_2\colon D \to Z'$ với
$$ f_2a_1 = d_1u', \qquad d_2f_2 = a_2, \qquad g_2d_1 = v', \qquad w'g_2 = a[1]d_2 , $$
và $(f_2, g_2, a_1[1]w')$ là phân biệt. Đặt $u'' = g_1f_2\colon X'' \to Y''$ và $c = g_2f_1\colon Z \to Z'$, và cho $(u'', v'', w'')$ là phân biệt với vật thứ ba $Z''$. Theo TR2, $(g_1, v[1]b_2, -f_1[1])$ là phân biệt. Hình bát diện của $u'' = g_1f_2$ cho $f_3\colon Z' \to Z''$ và $g_3\colon Z'' \to Z[1]$ với
$$ f_3g_2 = v''g_1, \qquad w''f_3 = a_1[1]w', \qquad g_3v'' = v[1]b_2, \qquad -f_1[1]g_3 = f_2[1]w'' , $$
và $(f_3, g_3, -g_2[1]f_1[1]) = (f_3, g_3, -c[1])$ là phân biệt. Vậy $(c, f_3, g_3)$ là phân biệt theo TR2. Đây là cột thứ ba, và $(u'', v'', w'')$ là hàng thứ ba.

Các hình vuông giao hoán:
$$ \begin{aligned} cv &= g_2d_1b = v'b, & w'c &= a[1]d_2f_1 = a[1]w, & b_1u' &= g_1f_2a_1 = u''a_1, \\ v''b_1 &= f_3g_2d_1 = f_3v', & w''f_3 &= a_1[1]w', & b_2u'' &= u[1]d_2f_2 = u[1]a_2, \\ g_3v'' &= v[1]b_2 . \end{aligned} $$
Với hình vuông cuối cùng, $w[1]g_3 = d_2[1]f_1[1]g_3 = -d_2[1]f_2[1]w'' = -a_2[1]w''$.
:::

::: solution exr:tria-idempotent
Cho $X_1$ là ống lồng của $X \xrightarrow{e} X \xrightarrow{e} \cdots$ và $X_2$ là ống lồng của $X \xrightarrow{1-e} X \to \cdots$. Ma trận
$$ \varphi = \begin{pmatrix} e & 1 - e \\ 1 - e & e \end{pmatrix} $$
thỏa $\varphi^2 = 1$ và $\varphi \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \varphi = \begin{pmatrix} e & 0 \\ 0 & 1 - e \end{pmatrix}$. Vậy $\varphi$ ở mỗi bậc là một đẳng cấu từ dãy các $X \oplus X$ với các ánh xạ $1 \oplus 0$ đến dãy với các ánh xạ $e \oplus (1 - e)$. Một tổng của các ống lồng là một ống lồng của tổng (@exr:tria-sum). Vậy $X \cong X \oplus 0 \cong X_1 \oplus X_2$.

Ta xét đẳng cấu này. Cho $q_n\colon X \to X_1$ đến từ hạng tử $n$, nên $q_{n+1}e = q_n$. Khi đó $q_ne = q_{n+1}e^2 = q_n$, và mọi $q_n$ bằng cùng một $q$ với $qe = q$. Tương tự, ta được $q'\colon X \to X_2$ với $q'(1 - e) = q'$. Đẳng cấu là hợp thành của $x \mapsto \varphi(x, 0)$ và $(q, q')$, nên nó là $\theta = (qe, q'(1 - e)) = (q, q')$. Các ánh xạ $e\colon X \to X$ trên mọi hạng tử phù hợp với dãy, nên có một $p\colon X_1 \to X$ với $pq = e$. Tương tự, có một $p'$ với $p'q' = 1 - e$. Vậy $(p, p')\theta = 1$ và $(p, p') = \theta^{-1}$. Vậy $e = pq$ là phép chiếu lên $X_1$, nhìn qua $\theta$.
:::

::: solution exr:tria-no-model
Tam giác tiếp theo là $(2, 2, -2)$, và $-2 = 2$ trong $\mathbb{Z}/4$. Vậy TR2 lại cho cùng tam giác đó.

Nón của $2\colon X \to X$ trong $\mathsf{K}(\mathcal{A})$ có các phần tử $(x, y)$ với $d(x, y) = (-dx, 2x + dy)$. Đặt $H(x, y) = (y, 0)$. Khi đó
$$ (dH + Hd)(x, y) = (-dy, 2y) + (2x + dy, 0) = (2x, 2y) . $$
Vậy $2 = 0$ trên nón.

Cho $\Phi$ là một tương đương của các phạm trù tam giác từ $\mathcal{T}$ đến một phạm trù con tam giác của $\mathsf{K}(\mathcal{A})$. Theo tam giác đã cho, $\Phi(\mathbb{Z}/4)$ là một vật thứ ba của $2$ trên $\Phi(\mathbb{Z}/4)$. Vậy nó đẳng cấu với nón, và $2 = 0$ trên nó. Nhưng $2 \neq 0$ trong $\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}/4) = \mathbb{Z}/4$. Đây là một mâu thuẫn. Bài báo chứng minh nhiều hơn: phạm trù này cũng không là một phạm trù con tam giác của phạm trù đồng luân của một phạm trù mô hình ổn định.
:::

::: solution exr:tria-k-theory
Cho $\pi = p$ hoặc $\pi = x$. Khi đó $\pi^2 = 0$ và $R/\pi R = \mathbb{F}_p$. Vành $R$ là một thương của một miền iđêan chính, nên mỗi môđun hữu hạn sinh là một tổng các bản sao của $R$ và của $\mathbb{F}_p$. Các hạng tử tự do là $0$ trong $\mathcal{T}_R$.

Một ánh xạ $R$-tuyến tính $\mathbb{F}_p \to \mathbb{F}_p$ là một số trong $\mathbb{F}_p$. Nếu một ánh xạ đi từ $\mathbb{F}_p$ qua $R^n$ đến $\mathbb{F}_p$, phần thứ nhất của nó rơi vào $\pi R^n$, vì $\pi$ triệt tiêu nguồn. Phần thứ hai của nó triệt tiêu $\pi R^n$. Vậy hợp thành là $0$. Vậy các cấu xạ $\mathbb{F}_p^a \to \mathbb{F}_p^b$ trong $\mathcal{T}_R$ là các ma trận trên $\mathbb{F}_p$, và $\mathcal{T}_R$ tương đương với phạm trù các không gian vectơ hữu hạn chiều.

$\mathcal{T}_R$ chỉ biết trường thặng dư. Nó quên đặc số, là $p^2$ với một vành và $p$ với vành kia, và quên nhóm cộng của $R$.
:::

::: solution exr:tria-search
Hàm `TestSearch` trong `examples/A10/tria/tria_test.go` lấy $2000$ cặp. Các hạng của các ánh xạ trong đối đồng điều thỏa các điều kiện của một dãy khớp ở mỗi bậc. Ánh xạ $h$ khác $0$ trong đối đồng điều với $1126$ cặp. Nó là ánh xạ $H^i(Q) \to H^{i+1}(Y) \to H^{i+1}(P)$, nên nó là $0$ chẳng hạn khi $v$ là đơn ánh trong đối đồng điều.
:::

::: solution exr:tria-lean
```lean
import Mathlib

open CategoryTheory Limits Pretriangulated

variable {C : Type*} [Category C] [Preadditive C] [HasZeroObject C] [HasShift C ℤ]
  [∀ n : ℤ, (shiftFunctor C n).Additive] [Pretriangulated C]

theorem comp_first_two (T : Triangle C) (hT : T ∈ distinguishedTriangles) :
    T.mor₁ ≫ T.mor₂ = 0 := by
  have h := contractible_distinguished T.obj₁
  obtain ⟨c, hc, _⟩ := complete_distinguished_triangle_morphism _ _ h hT (𝟙 _) T.mor₁ rfl
  exact hc.symm.trans zero_comp
```
Chứng minh này là chứng minh của @exr:tria-composites. Mathlib có khẳng định này dưới tên `comp_distTriang_mor_zero₁₂`.
:::
