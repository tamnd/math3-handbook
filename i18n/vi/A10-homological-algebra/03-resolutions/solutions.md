---
title: "Lời giải"
source: content/A10-homological-algebra/03-resolutions/solutions.md
source_hash: "a719c0c4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:resl-opening
1. Mỗi số hạng trở thành $\mathbb{Z}/2$ và mỗi ánh xạ trở thành $0$. Vậy đối đồng điều là $\mathbb{Z}/2$ ở mọi bậc $n \leq 0$.
2. $d_3(a, b) = (-(1 + g)a,\ 2a + (1 - g)b)$. Thành phần thứ nhất của $d_2d_3(a, b)$ là $(1 - g)(1 + g)a = 0$. Thành phần thứ hai là $-2(1 + g)a + (1 + g)(2a + (1 - g)b) = 0$.
3. Hạt nhân của $\mathbb{Z}^3 \to \mathbb{Z}/2$ có chỉ số $2$ trong $\mathbb{Z}^3$, nên nó tự do có hạng $3$. Các hạng là $3$ và $3$.
:::

::: answer chk:resl-objects
1. Có. Các cấu xạ từ $0$ và đến $0$ bằng $0$, và chúng luôn nâng lên được và mở rộng được.
2. Chính không gian đó ở bậc $0$, có độ dài $0$.
3. Toàn cấu $f$ chẻ ra, nên $P \cong \ker f \oplus M$, và một hạng tử trực tiếp của một vật xạ ảnh là xạ ảnh.
:::

::: answer chk:resl-comparison
1. Chứng minh dùng việc $P_n$ là xạ ảnh mỗi lần nó áp dụng @lem:resl-lift, cho $\varphi_n$ và cho $s_n$. Tính khớp của hàng của $Q$ là giả thiết còn lại của bổ đề: một phần tử đi đến $0$ thì đến từ bên trái.
2. Lấy $s_n = 1$ với $n$ chẵn và $s_n = 0$ với $n$ lẻ. Khi đó $ds_n + s_{n-1}d = 2(s_n + s_{n-1}) = 2$ với mọi $n \geq 0$, với $s_{-1} = 0$.
3. Lấy $\mathbb{Z} \to \mathbb{Z}^2$, $b \mapsto (0, b)$, với $\varepsilon(a, b) = a$. Khi đó $\varepsilon$ là một tương đương đồng luân. Nghịch đảo của nó là $a \mapsto (a, 0)$, và $s_0(a, b) = b$ là đồng luân.
:::

::: answer chk:resl-horseshoe
1. Phức $P''$ là $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$. Lấy $\lambda(1) = 1$. Khi đó $\lambda d''(1) = 2 = i(1)$, nên $\mu(1) = 1$ và $\theta_1 = -1$. Kết quả là $\mathbb{Z} \to \mathbb{Z}^2$, $c \mapsto (-c, 2c)$, với $\varepsilon(a, c) = 2a + c$.
2. Lấy $\lambda c = (0, \varepsilon''c)$ và $\theta = 0$.
3. @cor:resl-unique: hai giải thức này tương đương đồng luân với nhau.
:::

::: answer chk:resl-enough-injectives
1. Một bó trên một điểm là một nhóm abel, và định lý nói rằng mỗi nhóm abel nhúng vào một nhóm chia được. Chứng minh dùng chính sự kiện này.
2. Tập $W = \{0\}$ là một lân cận của $0$ không có điểm thứ hai, nên không có $w$. Khẳng định $\pi_W = 0$ không còn đúng.
3. Nhúng $(0 \to \mathbb{Z})$ vào $1_\ast\mathbb{Q}$. Thương là $(\mathbb{Q} \to \mathbb{Q}/\mathbb{Z})$. Nhúng nó vào $0_\ast\mathbb{Q} \times 1_\ast(\mathbb{Q}/\mathbb{Z})$ bằng $q \mapsto (q, q + \mathbb{Z})$ trên $S$. Thương tiếp theo là $0_\ast(\mathbb{Q}/\mathbb{Z})$, qua $(q, r) \mapsto q + \mathbb{Z} - r$. Vậy $1_\ast\mathbb{Q} \to 0_\ast\mathbb{Q} \times 1_\ast(\mathbb{Q}/\mathbb{Z}) \to 0_\ast(\mathbb{Q}/\mathbb{Z})$ là một giải thức nội xạ.
:::

::: answer chk:resl-complexes
1. $I$ cũng acyclic, vì $u$ là một tựa đẳng cấu. Theo @lem:resl-acyclic-maps đồng nhất của $I$ đồng luân với $0$, nên $I$ co rút được.
2. Ở điểm bắt đầu của quy nạp: $s^i = 0$ dùng được với mọi $i$ đủ nhỏ.
3. Với $\eta\colon M \to I$ và $\eta'\colon M \to I'$ có đúng một lớp $g$ với $g\eta = \eta'$ trong $\mathsf{K}(\mathcal{A})$, và đúng một lớp $g'$ với $g'\eta' = \eta$. Khi đó $g'g\eta = \eta$, nên $g'g = 1$ theo tính duy nhất, và $gg' = 1$ theo cùng cách. Một đồng luân giữa các cấu xạ $M \to I'$ đi đến $I'^{-1} = 0$, nên $g\eta = \eta'$ là một đẳng thức giữa các cấu xạ.
:::

::: answer chk:resl-length
1. Trên $\mathbb{Z}$ nó là $1$: giải thức $\mathbb{Z} \xrightarrow{6} \mathbb{Z}$ có độ dài $1$, và $\mathbb{Z}/6$ không xạ ảnh. Trên $\mathbb{Z}/6$ môđun này tự do, nên nó là $0$.
2. Nó là $2$. Một giải thức của $K$ nối tiếp bởi $P$ là một giải thức của $M$, và $\Omega_n$ của $K$ là $\Omega_{n+1}$ của $M$. Vậy $\operatorname{pd} K \leq n$ đúng khi $\operatorname{pd} M \leq n + 1$, với $n \geq 0$.
3. Cho $v$ là một phần tử cơ sở của $P_n$. Khi đó $sv \neq 0$ và $d_n(sv) = s\,d_n(v) \in s\mathfrak{m}P_{n-1} = 0$. Nếu $1 \leq \operatorname{pd} M = n < \infty$, hạt nhân $\Omega_n$ hữu hạn sinh và xạ ảnh, nên nó tự do (@prop:jrad-local-free). Vậy $M$ có một giải thức có độ dài $n$ bằng các môđun tự do có hạng hữu hạn, và $P_{n+1} = 0$ theo @prop:resl-minimal-free. Khi đó $d_n$ là đơn ánh, nên $P_n = 0$. Do đó $\operatorname{pd} M \leq n - 1$, một mâu thuẫn.
:::

::: answer chk:resl-hulls
1. $\mathbb{Z}/12 \cong \mathbb{Z}/4 \oplus \mathbb{Z}/3$, và bao là $\mathbb{Z}(2^\infty) \oplus \mathbb{Z}(3^\infty)$. Nó chia được. Mỗi phần tử khác không có một bội có cấp $2$ hoặc $3$, và mọi phần tử có các cấp này đều thuộc $\mathbb{Z}/12$.
2. Có. Nó chia được, và mỗi phần tử khác không có một bội có cấp nguyên tố $p$. Các phần tử có cấp $p$ trong $\mathbb{Q}/\mathbb{Z}$ nằm trong nhóm con có cấp $p$.
3. Không. Nhóm con $\sqrt2\,\mathbb{Z}$ khác $0$, và giao của nó với $\mathbb{Z}$ là $0$.
:::

## Lời giải

::: solution exr:resl-z6-z36
Lấy $\mathbb{Z}/36$ ở mọi bậc, với mọi ánh xạ là phép nhân với $6$. Hạt nhân của $6$ trên $\mathbb{Z}/36$ là $6\mathbb{Z}/36$, và ảnh cũng vậy. Đối hạt nhân của ánh xạ đầu tiên là $\mathbb{Z}/6$. Sau $- \otimes \mathbb{Z}/6$ mọi ánh xạ là $0$ và mọi số hạng là $\mathbb{Z}/6$. Vậy đối đồng điều là $\mathbb{Z}/6 \neq 0$ ở mọi bậc $-n$, và theo @prop:resl-invariant không có giải thức xạ ảnh nào là hữu hạn.
:::

::: solution exr:resl-zn-over-z
Hạt nhân của $n$ trên $\mathbb{Q}/\mathbb{Z}$ là tập các lớp của $a/n$, tức là ảnh của $\mathbb{Z}/n$. Ánh xạ $n$ là toàn ánh, vì $\mathbb{Q}/\mathbb{Z}$ chia được. Một đồng cấu $\mathbb{Z}/m \to \mathbb{Q}/\mathbb{Z}$ là một phần tử $r$ với $mr = 0$, nên $\operatorname{Hom}(\mathbb{Z}/m, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/m$. Phức trở thành $\mathbb{Z}/m \xrightarrow{n} \mathbb{Z}/m$. Ảnh của nó sinh bởi $g = \gcd(m, n)$, nên có $m/g$ phần tử. Hạt nhân và đối hạt nhân là cyclic với $g$ phần tử. Vậy $H^0 \cong H^1 \cong \mathbb{Z}/\gcd(m, n)$.
:::

::: solution exr:resl-lift-three
Một cấu xạ nâng là một cặp số nguyên $(a, b)$, cho $P_0$ và $P_1$, với $a \equiv 3 \pmod 4$ và $4b = a \cdot 4$. Vậy các cấu xạ nâng là các cặp $(a, a)$ với $a = 3 + 4t$. Với $a = 3 + 4t$ và $a' = 3 + 4t'$, cho $s_0 = t - t'$. Khi đó $ds_0 = 4(t - t') = a - a'$ trên $P_0$, và $s_0d$ là cùng số đó trên $P_1$. Ví dụ, $3$ và $-1$ sai khác nhau đồng luân $1$.
:::

::: solution exr:resl-pd-sum
Cho $P$ và $P'$ là các giải thức xạ ảnh của $M$ và $N$. Khi đó $P \oplus P'$ là một giải thức xạ ảnh của $M \oplus N$, và $\Omega_n(P \oplus P') = \Omega_n(P) \oplus \Omega_n(P')$. Một tổng trực tiếp của hai vật là xạ ảnh đúng khi cả hai là xạ ảnh. Theo @thm:resl-syzygy, $\operatorname{pd}(M \oplus N) \leq n$ đúng khi $\operatorname{pd} M \leq n$ và $\operatorname{pd} N \leq n$.
:::

::: solution exr:resl-unique
Theo phần 1 của @thm:resl-comparison, đồng nhất của $M$ nâng lên được thành $\varphi\colon P \to P'$ và thành $\psi\colon P' \to P$, và $\varphi$ là duy nhất sai khác đồng luân. Khi đó $\psi\varphi$ và $1_P$ đều là các cấu xạ nâng của $1_M$ từ $P$ đến $P$, nên chúng đồng luân với nhau. Theo cùng cách, $\varphi\psi$ đồng luân với $1_{P'}$. Vậy $\varphi$ là một tương đương đồng luân. Với các giải thức nội xạ, dùng phần 2.
:::

::: solution exr:resl-schanuel
Cho $f\colon P \to M$ và $f'\colon P' \to M$ là hai toàn cấu, và cho $W$ là hạt nhân của $(f, -f')\colon P \oplus P' \to M$. Một cấu xạ đến $W$ là một cặp $(x, y)$ với $fx = f'y$. Phép chiếu $W \to P'$ là toàn cấu: với $y$ có đích $P'$, sau một phủ có một $x$ với $fx = f'y$, vì $f$ là toàn cấu. Khi đó $(x, y)$ là một phần tử nâng của $y$. Hạt nhân của nó gồm các cặp $(x, 0)$ với $fx = 0$, nên nó là $K$. Vì $P'$ là xạ ảnh, $0 \to K \to W \to P' \to 0$ chẻ ra và $W \cong K \oplus P'$. Theo tính đối xứng $W \cong K' \oplus P$.
:::

::: solution exr:resl-finite-groups
Cho $P \neq 0$ là xạ ảnh và cho $p$ là một số nguyên tố chia hết $\lvert P \rvert$. Khi đó $P/pP \neq 0$, nên có một ánh xạ khác không $f\colon P \to \mathbb{Z}/p$. Cho $m \geq 1$. Toàn cấu $\mathbb{Z}/p^m \to \mathbb{Z}/p$ cho một cấu xạ nâng $g\colon P \to \mathbb{Z}/p^m$ của $f$. Ảnh của $g$ không nằm trong $p\mathbb{Z}/p^m$, nên nó chứa một phần tử sinh, và $g$ là toàn ánh. Vậy $\lvert P \rvert \geq p^m$ với mọi $m$. Điều này không thể xảy ra với một nhóm hữu hạn.
:::

::: solution exr:resl-product
Cho $p_j\colon I \to I_j$ là các phép chiếu. Cho mọi $I_j$ là nội xạ, $f\colon A \to B$ là đơn cấu và $x\colon A \to I$. Chọn $y_j\colon B \to I_j$ với $y_jf = p_jx$. Các $y_j$ lập thành một cấu xạ $y\colon B \to I$, và $p_jyf = p_jx$ với mọi $j$, nên $yf = x$.

Ngược lại, cho $I$ là nội xạ. Cho $i_j\colon I_j \to I$ có các thành phần là $1$ tại $j$ và $0$ ở các chỗ khác, nên $p_ji_j = 1$. Với $x\colon A \to I_j$, mở rộng $i_jx$ thành $y\colon B \to I$. Khi đó $p_jyf = p_ji_jx = x$.
:::

::: solution exr:resl-zn-injective
Mỗi iđêan của $\mathbb{Z}/n$ sinh bởi một ước $d$ của $n$. Cho $f\colon d\mathbb{Z}/n \to \mathbb{Z}/n$ là tuyến tính, và $y = f(d)$. Khi đó $(n/d)y = f(n) = 0$, nên $n$ chia hết $(n/d)y$ và $d$ chia hết $y$. Với $y = de$ ta được $f(a) = ae$ với mọi $a$ trong iđêan, và $\mathbb{Z}/n$ là nội xạ theo @thm:injf-baer.

Trên $\mathbb{Z}/4$ môđun $\mathbb{Z}/2$ không nội xạ, vì $\mathbb{Z}/2 \cong 2\mathbb{Z}/4 \subseteq \mathbb{Z}/4$ không là một hạng tử trực tiếp của nhóm cyclic $\mathbb{Z}/4$. Trên $\mathbb{Z}/6$ nó là nội xạ, vì nó là một hạng tử trực tiếp của $\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$ (@exr:resl-product).
:::

::: solution exr:resl-finite-index
Cho $m$ là chỉ số. Với $a \in A$ với $a \neq 0$ ta có $ma \in B$, và $ma \neq 0$ vì $A$ không xoắn. Vậy $A$ là một mở rộng cốt yếu của $B$ (@lem:resl-essential). Một bao $E$ của $A$ là một mở rộng cốt yếu của $A$, nên nó là một mở rộng cốt yếu của $B$, và nó là nội xạ. Vậy $E$ là một bao của $B$.

Với $A = \mathbb{Z}/2$ và $B = 0$, bao của $A$ là $\mathbb{Z}(2^\infty)$ và bao của $B$ là $0$. Một ví dụ với $B$ vô hạn là $A = \mathbb{Z} \oplus \mathbb{Z}/2$ và $B = \mathbb{Z}$.
:::

::: solution exr:resl-minimal-summand
1. Cho $\alpha = \psi\varphi$. Cho $L^0 \subseteq I^0$ là ảnh của $M$, và $L^n \subseteq I^n$ là ảnh của $I^{n-1}$ với $n \geq 1$. Vậy $L^n$ là hạt nhân của $d^n$, và $I^n$ là một bao của $L^n$. Ta chỉ ra bằng quy nạp rằng $\alpha^n$ là song ánh trên $L^n$ và trên $I^n$. Trên $L^0$ nó là đồng nhất. Với $n \geq 1$ ta có $L^n \cong I^{n-1}/L^{n-1}$ qua $d$, và $\alpha^{n-1}$ là song ánh trên $I^{n-1}$ và trên $L^{n-1}$. Vậy $\alpha^n$ là song ánh trên $L^n$. Trong cả hai trường hợp $\alpha^n$ là đơn ánh trên $I^n$, vì $I^n$ là một mở rộng cốt yếu của $L^n$. Ảnh của nó là nội xạ, nên $I^n = \alpha^n(I^n) \oplus X$. Ảnh này chứa $L^n$, nên $X \cap L^n = 0$ và $X = 0$.
2. Cấu xạ $\varphi\alpha^{-1}\colon I \to J$ là một lát cắt của $\psi$. Vậy $J = \varphi(I) \oplus T$ với $T = \ker \psi$, và $\varphi$ là đơn ánh. Các số hạng của $T$ là các hạng tử trực tiếp của các $J^n$, nên chúng là nội xạ. Đối đồng điều của $J$ là tổng của đối đồng điều của $I$ và của $T$, và $\varphi$ là một tựa đẳng cấu, nên $T$ là acyclic. Theo @lem:resl-acyclic-maps đồng nhất của $T$ đồng luân với $0$.
3. Cho $J$ là tối tiểu. Ảnh của $M$ trong $J^0$ nằm trong $\varphi(I^0)$, nên giao của nó với $T^0$ là $0$, và $T^0 = 0$ vì $J^0$ là một mở rộng cốt yếu của ảnh đó. Nếu $T^{n-1} = 0$, ảnh của $J^{n-1}$ trong $J^n$ nằm trong $\varphi(I^n)$, và $T^n = 0$ vì cùng lý do. Vậy $J \cong I$. Với độ dài, cho $J$ có độ dài $\operatorname{id} M$. Hạng tử $I$ của nó không dài hơn.
:::

::: solution exr:resl-pid
Cho $M \subseteq I$ với $I$ nội xạ. Trên $R$, nội xạ có nghĩa là chia được (@thm:injf-pid-divisible), và một thương của một môđun chia được là chia được. Vậy $I/M$ là nội xạ, và $0 \to M \to I \to I/M \to 0$ là một giải thức nội xạ có độ dài không quá $1$.

Nếu $R$ là một trường, mọi môđun là nội xạ. Nếu $R$ không là một trường, chỉ $M = 0$ là vừa hữu hạn sinh vừa nội xạ. Thật vậy, một $M \neq 0$ hữu hạn sinh là một tổng trực tiếp các bản sao của $R$ và các môđun $R/(q)$ với $q$ khác $0$ và không khả nghịch. Một hạng tử của một môđun chia được là chia được. Nhưng $q \cdot R/(q) = 0$, và $pR \neq R$ với một phần tử nguyên tố $p$.
:::

::: solution exr:resl-truncated-hull
Các iđêan của $R$ là các $x^iR$ với $0 \leq i \leq n$. Cho $f\colon x^iR \to R$ là tuyến tính và $y = f(x^i)$. Khi đó $x^{n-i}y = 0$, nên $y = x^ie$ với $e$ nào đó, và $f(a) = ae$. Theo @thm:injf-baer $R$ là nội xạ. Một phần tử khác không là $x^iu$ với $u$ khả nghịch và $i < n$, và $x^{n-1-i}$ nhân với nó là một phần tử khác không của $x^{n-1}R$. Vậy $R$ là một mở rộng cốt yếu của $x^{n-1}R \cong k$, và nó là một bao của $k$.

Với $n = 1$ giải thức là chính $k$. Với $n \geq 2$ phép nhân với $x$ có hạt nhân $x^{n-1}R$, nên $R/x^{n-1}R \cong xR \subseteq R$. Vì $xR$ chứa $x^{n-1}R$, $R$ cũng là một bao của $xR$. Tiếp theo $R/xR = k$ lại nhúng vào thành $x^{n-1}R$. Vậy giải thức tối tiểu là
$$ 0 \to k \to R \xrightarrow{x} R \xrightarrow{x^{n-1}} R \xrightarrow{x} R \xrightarrow{x^{n-1}} \cdots , $$
và $\operatorname{id} k = \infty$ với $n \geq 2$.
:::

::: solution exr:resl-finite-space
Tập $U_x$ là giao của hữu hạn tập mở chứa $x$, nên nó mở, và $\mathcal{F}_x = \mathcal{F}(U_x)$. Cho $U = U_x$. Một lát cắt $s$ của $\mathbb{Z}_U$ trên $W$ là một hàm hằng địa phương trên $W$ bằng $0$ ở ngoài $U$. Các tập $W_m = \{s = m\}$ mở và rời nhau, và $W_m \subseteq U$ với $m \neq 0$. Với $t \in \mathcal{F}(U)$, cho $h(s)$ là lát cắt trên $W$ bằng $mt$ trên $W_m$ với $m \neq 0$ và bằng $0$ trên $W_0$. Đây là một cấu xạ $h\colon \mathbb{Z}_U \to \mathcal{F}$ với $h(1) = t$, với lát cắt $1$ trên $U$. Mỗi cấu xạ với $h(1) = t$ được cho bởi công thức này. Vậy $\operatorname{Hom}(\mathbb{Z}_U, \mathcal{F}) \cong \mathcal{F}(U)$.

Hàm tử $\mathcal{F} \mapsto \mathcal{F}(U_x) = \mathcal{F}_x$ là khớp, nên $\mathbb{Z}_{U_x}$ là xạ ảnh. Với một bó $\mathcal{F}$, lấy tổng trực tiếp với một bản sao của $\mathbb{Z}_{U_x}$ cho mỗi $x \in X$ và mỗi $t \in \mathcal{F}_x$. Nó là xạ ảnh. Cấu xạ của nó đến $\mathcal{F}$ cho bởi các phần tử $t$ là toàn ánh trên mỗi thớ, nên nó là toàn cấu.
:::

::: solution exr:resl-finitistic
1. Cho $M$ là hữu hạn sinh với $\operatorname{pd} M < \infty$, và lấy một giải thức $P$ bằng các môđun tự do có hạng hữu hạn. Một syzygy $\Omega_n$ nào đó với $n \geq 1$ là xạ ảnh, và nó hữu hạn sinh, nên nó tự do (@prop:jrad-local-free). Theo @exr:resl-truncated-hull các môđun tự do có hạng hữu hạn là nội xạ. Vậy $0 \to \Omega_n \to P_{n-1} \to \Omega_{n-1} \to 0$ chẻ ra, và $\Omega_{n-1}$ là xạ ảnh. Bằng quy nạp giảm dần, $M = \Omega_0$ là xạ ảnh.
2. Các cột của $R$ là các môđun xạ ảnh $P_1 = Re_{11}$ có số chiều $1$ và $P_2 = Re_{22}$ có số chiều $2$. Khi đó $P_1$ là đơn, $\operatorname{rad} P_2 \cong P_1$, và $S = P_2/\operatorname{rad} P_2$ là môđun đơn thứ hai. Cho $M$ là hữu hạn sinh. Khi đó $M/\operatorname{rad} M$ là một tổng các bản sao của $P_1$ và $S$. Nâng nó thành $f\colon P \to M$ với $P$ là một tổng các bản sao của $P_1$ và $P_2$. Nó là toàn ánh theo bổ đề Nakayama (@thm:jrad-nakayama), và hạt nhân của nó nằm trong $\operatorname{rad} P$. Đây là một tổng các bản sao của môđun đơn $P_1$, nên hạt nhân cũng vậy, và nó là xạ ảnh. Do đó $\operatorname{pd} M \leq 1$. Môđun $S$ không xạ ảnh: nếu không thì $P_2 \cong S \oplus P_1$, và $\operatorname{rad} P_2 = 0$. Vậy $\operatorname{pd} S = 1$.
3. Chứng minh của phần 1 dùng được cho mọi $R$ nội xạ trên chính nó, và chứng minh của phần 2 dùng được cho mọi $R$ có một cận chung cho mọi $\operatorname{pd} M$. Bạn cũng sẽ tìm thấy các đại số giao hoán, các đại số với $(\operatorname{rad} R)^3 = 0$ và các đại số đơn thức. Cummings liệt kê các lớp này, và nói rằng câu hỏi còn mở nói chung [@cummings2024]. Một bản thảo của OpenAI, đề ngày 23 tháng 9 năm 2026, tuyên bố một đại số trên $\mathbb{C}$ mà câu trả lời là không [@openai2026v]. Vào lúc viết sách, bản này chưa được bình duyệt, và lời giải này không dùng đến nó.
:::

::: solution exr:resl-perfect
1. Cho $f\colon P \to \mathbb{Z}/2$ là toàn cấu với $P$ xạ ảnh. Khi đó $P$ là một nhóm con của một nhóm abel tự do. Bây giờ $f(3P) = 3f(P) = \mathbb{Z}/2$. Nếu $3P = P$, mỗi phần tử của $P$ chia được cho mọi lũy thừa của $3$ trong một nhóm abel tự do, nên nó là $0$. Nhưng $P \neq 0$. Vậy $3P \neq P$, và $f$ không là một phủ xạ ảnh.
2. Cho $M$ là một $R$-môđun. Nếu $N \subseteq M$ và $N + xM = M$, thì $M = N + x(N + xM) = N$, vì $x^2 = 0$. Chọn các phần tử của $M$ có ảnh là một cơ sở của $M/xM$ trên $k$, và cho $f\colon F \to M$ là ánh xạ từ môđun tự do trên chúng. Theo nhận xét đầu tiên $f$ là toàn ánh. Ánh xạ $F/xF \to M/xM$ là một đẳng cấu, nên $\ker f \subseteq xF$. Nếu $f(X) = M$, thì $X + \ker f = F$, nên $X + xF = F$ và $X = F$.
3. Một đặc trưng để tìm là qua căn: $R/J(R)$ là nửa đơn, và một điều kiện đúng với các tích vô hạn các phần tử của $J(R)$. Phần 2 là trường hợp một lũy thừa của $J(R)$ bằng $0$. Chứng minh của bạn có thể theo cùng các bước đó.
:::

::: solution exr:resl-ranks
Các hạng là $1, 2, 3, 4, 5, 6, 7, 8, 9, 10$, nên số hạng bậc $-n$ có hạng $n + 1$.

Để chứng minh, cho $k = \mathbb{F}_2$, và cho $X$ là giải thức của $k$ trên $k[x]/(x^2)$ với mọi số hạng có hạng $1$ và mọi ánh xạ là $x$. Cho $Y$ là giải thức tương tự với $y$. Tích tensor trên trường $k$ là khớp. Vậy $X \otimes_k Y \to k \otimes_k Y$ là một tựa đẳng cấu (@cor:chcx-rows-qis), và $k \otimes_k Y \to k$ cũng vậy. Phức $X \otimes_k Y$ có các số hạng tự do trên $k[x]/(x^2) \otimes_k k[y]/(y^2) = R$, và số hạng bậc $-n$ của nó là tổng các $X_i \otimes_k Y_j$ với $i + j = n$, có hạng $n + 1$. Các phần tử của các ánh xạ của nó là $x$, $y$ và $0$ sai khác dấu, nên nó tối tiểu. Theo @prop:resl-minimal-free các hạng của mọi giải thức tối tiểu bằng nhau.
:::

::: solution exr:resl-lean
Tương đương của @cor:resl-unique có trong Mathlib dưới tên `ProjectiveResolution.homotopyEquiv`.

```lean
import Mathlib

open CategoryTheory

example {C : Type*} [Category C] [Abelian C] {X : C}
    (P Q : ProjectiveResolution X) :
    Nonempty (HomotopyEquiv P.complex Q.complex) :=
  ⟨ProjectiveResolution.homotopyEquiv P Q⟩
```
:::
