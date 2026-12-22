---
title: "Lời giải"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/solutions.md
source_hash: "535381e5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grss-opening
1. Một nhóm hữu hạn không có đối đồng điều ở các bậc dương với giá trị trong $\mathbb{Q}$. Vậy chỉ còn lại $p = q = 0$, với nhóm $\mathbb{Q}$. Ta trông đợi $H^n(G, \mathbb{Q}) = 0$ với $n > 0$, và điều này đúng vì cùng lý do.
2. Ở đây $Q = 1$. Vậy chỉ các nhóm với $p = 0$ có thể khác không, và chúng là $H^q(G, A)$. Với $p + q = n$ ta được $H^n(G, A)$.
3. Hai phần tử của lớp kề là $g$ và $gn$ với $n \in N$, và $gna = ga$.
:::

::: answer chk:grss-cartan-eilenberg
1. Lấy một giải thức nội xạ $I^{p,\bullet}$ của mỗi $C^p$ và $d_I = 0$. Khi đó $R^nF(C) \cong \bigoplus_p R^{n-p}F(C^p)$.
2. Dãy thứ hai, vì mọi $H^q(C)$ bằng $0$.
3. Chỉ có hàng $q = 0$, với $R^0F(C^p) = F(C^p)$. Vậy $R^nF(C) \cong H^n(F(C))$.
:::

::: answer chk:grss-theorem
1. Trang có các hàng $0$ và $1$. Vậy @prop:spsq-two-rows cho $\cdots \to (R^nG)(FA) \to R^n(GF)(A) \to (R^{n-1}G)(R^1F(A)) \to (R^{n+1}G)(FA) \to \cdots$.
2. Chỉ có hàng $q = 0$.
3. Mọi dãy khớp các không gian vectơ đều chẻ ra, nên mọi hàm tử cộng tính $G$ trên $\mathcal{B}$ là khớp. Mọi vị trí với $p > 0$ bằng $0$, và ta chỉ biết được rằng $R^n(GF)(A) \cong G(R^nF(A))$.
:::

::: answer chk:grss-lhs
1. $H^n(G, A) \cong H^n(Q, A^N)$, vì chỉ có hàng $q = 0$.
2. Các hàng $0$ và $1$ (@thm:grco-free).
3. Cho $\pi\colon G \to N$ là phép chiếu. Hợp thành của $\pi^\ast\colon H^n(N, A) \to H^n(G, A)$ và ánh xạ hạn chế là ánh xạ đồng nhất. Vậy ánh xạ hạn chế là ánh xạ lên. Nó là một cấu xạ cạnh, nên toàn bộ $E_2^{0,n}$ sống sót, và mọi vi phân đi ra từ cạnh trái bằng $0$. Đặc biệt, mọi ánh xạ vượt bằng $0$.
:::

::: answer chk:grss-tables
1. Các cấp $\ell$ và $2$ nguyên tố cùng nhau, và $H^n(C_2, \mathbb{F}_\ell) = 0$ với $n > 0$. Vậy $H^n(D_\ell, \mathbb{F}_\ell)$ là nhóm các phần tử bất biến của $H^n(C_\ell, \mathbb{F}_\ell)$. Nó là $\mathbb{F}_\ell, 0, 0, \mathbb{F}_\ell, \mathbb{F}_\ell$ với $n = 0, 1, 2, 3, 4$.
2. Lớp $c$ của một mở rộng chẻ ra bằng $0$.
3. Với $n \geq 1$, nhóm $H^{n+2}(C_m, \mathbb{Z})$ đẳng cấu với $H^n(C_m, \mathbb{Z})$. Vậy nó bằng $0$ với $n$ lẻ. Với $n \geq 2$ chẵn, nó là $H^2(C_m, \mathbb{Z}) \cong \operatorname{Hom}(C_m, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/m$.
:::

::: answer chk:grss-hopf
1. $H_2(G, \mathbb{Z}) = 0$, như trong @thm:grco-free.
2. Nhóm $R/[F, R]$ được sinh bởi ảnh của $r$, vì phép liên hợp tác động ở đó như ánh xạ đồng nhất. Ảnh của $r$ trong nhóm không xoắn $F/[F, F]$ khác $0$, nên không lũy thừa $r^k$ nào với $k \neq 0$ nằm trong $[F, F]$. Vậy $(R \cap [F, F])/[F, R] = 0$.
3. $H_2(C_4 \times C_6, \mathbb{Z}) \cong \mathbb{Z}/2$. Với $\mathbb{Z}^2$ ta có $R = [F, F]$. Như trong @ex:grss-hopf-product, nhóm $R/[F, R]$ được sinh bởi $z$. Các ma trận $X$ và $Y$ trên $\mathbb{Z}$ cho thấy $z$ có cấp vô hạn. Vậy $H_2(\mathbb{Z}^2, \mathbb{Z}) \cong \mathbb{Z}$.
:::

::: answer chk:grss-leray
1. Chỉ có cột $p = 0$. Bó $R^qf_\ast\mathcal{F}$ là nhóm $H^q(X, \mathcal{F})$, và phát biểu là $H^q(X, \mathcal{F}) \cong H^q(X, \mathcal{F})$.
2. Cho $x \in Z$. Thớ tại $x$ là giới hạn thuận của các nhóm $H^q(V \cap Z, \mathcal{F})$, và mỗi lớp trở thành $0$ trên một lân cận nhỏ hơn của $x$ (@prop:drvf-locally-zero). Với $x \notin Z$ có một $V$ với $V \cap Z = \emptyset$. Vậy các thớ bằng $0$. Khi đó @eq:grss-leray cho $H^n(X, i_\ast\mathcal{F}) \cong H^n(Z, \mathcal{F})$, tức là @prop:drvf-closed.
3. Phức Čech là $\mathcal{F}(X)$ ở bậc $0$. Dãy phổ chỉ có cột $p = 0$, với $E_2^{0,q} = H^q(X, \mathcal{F})$. Nó không nói điều gì mới.
:::

::: answer chk:grss-fields
1. Mọi nhóm Brauer tương đối bằng $0$, nên @eq:grss-brauer nói rằng $H^3(Q, L^\times) \to H^3(G, M^\times)$ là đơn ánh. Ở đây cả hai nhóm bằng $0$, theo chu kỳ $2$ và Định lý 90 của Hilbert.
2. Các cấp của $N$ và $Q$ nguyên tố cùng nhau, nên ánh xạ hạn chế $H^2(G, M^\times) \to H^2(N, M^\times)^Q$ là ánh xạ lên. Vậy ánh xạ tiếp theo $d_3$ bằng $0$.
:::

## Lời giải

::: solution exr:grss-four
1. $H^q(N, \mathbb{Z})$ là $\mathbb{Z}, 0, \mathbb{F}_2, 0, \mathbb{F}_2$ với $q = 0, \dots, 4$, và $Q$ tác động như ánh xạ đồng nhất. Vậy $E_2^{p,0} = \mathbb{Z}, 0, \mathbb{F}_2, 0, \mathbb{F}_2$ với $p = 0, \dots, 4$. Các hàng $q = 1$ và $q = 3$ bằng $0$. Trong hàng $q = 2$, các vị trí $p = 0, 1, 2$ có $\mathbb{F}_2$, và $E_2^{0,4} = \mathbb{F}_2$.
2. Tích các cấp là $1, 4, 2, 8$ với $n = 1, 2, 3, 4$. Theo định lý Künneth, $H^2(G, \mathbb{Z})$ là tổng của $\mathbb{Z} \otimes \mathbb{F}_2$ và $\mathbb{F}_2 \otimes \mathbb{Z}$, có cấp $4$. Các tích tensor không đóng góp vào $H^3$, và tích xoắn là $\operatorname{Tor}_1(\mathbb{F}_2, \mathbb{F}_2) = \mathbb{F}_2$ từ các bậc $2 + 2 = 4 = 3 + 1$. Vậy cấp là $2$.
:::

::: solution exr:grss-inflation
Cho $f\colon Q \to A^N$ là một đồng cấu chéo sao cho ảnh của nó qua ánh xạ nâng là $g \mapsto ga - a$ với một $a \in A$ nào đó. Với $g \in N$, ảnh này bằng $0$, nên $a \in A^N$. Vậy $f$ là chính, và ánh xạ nâng là đơn ánh.

Một đồng cấu chéo của $Q$, xem trên $G$, bằng $0$ trên $N$. Vậy hợp thành với ánh xạ hạn chế bằng $0$. Ngược lại, cho $f\colon G \to A$ là một đồng cấu chéo với $f(n) = na - a$ trên $N$. Trừ đi $g \mapsto ga - a$. Ta có thể giả sử $f = 0$ trên $N$. Khi đó $f(gn) = f(g) + gf(n) = f(g)$, nên $f$ là một hàm trên $Q$. Ngoài ra $f(g) = f(ng') = nf(g')$ với $g = ng'$ trong cùng lớp kề với $g'$, nên $nf(g') = f(g')$ và các giá trị nằm trong $A^N$. Vậy $f$ được nâng từ nhóm thương.
:::

::: solution exr:grss-hopf-cyclic
Cho $F = \mathbb{Z}$ và $R = n\mathbb{Z}$. Khi đó $[F, F] = 0$, nên $H_2(C_n, \mathbb{Z}) = 0$.

Trong trường hợp thứ hai $F/[F, F] = \mathbb{Z}^2$, và $R/[F, R]$ được sinh bởi ảnh của $y$. Ảnh này có cấp vô hạn trong $\mathbb{Z}^2$, nên $R \cap [F, F] = [F, R]$ và $H_2(\mathbb{Z}, \mathbb{Z}) = 0$.
:::

::: solution exr:grss-two-sets
Phức là $\mathcal{F}(U) \oplus \mathcal{F}(V) \to \mathcal{F}(U \cap V)$ với $(s, t) \mapsto t|_{U \cap V} - s|_{U \cap V}$. Trang có hai cột. Ở đây $E_2^{0,q}$ và $E_2^{1,q}$ là hạt nhân và đối hạt nhân của $H^q(U, \mathcal{F}) \oplus H^q(V, \mathcal{F}) \to H^q(U \cap V, \mathcal{F})$. Theo @prop:spsq-two-columns có các dãy khớp $0 \to E_2^{1,n-1} \to H^n(X, \mathcal{F}) \to E_2^{0,n} \to 0$. Nếu nối chúng lại, ta được dãy của Mayer và Vietoris. Ánh xạ thứ hai ở đó có dấu ngược lại, và điều này không thay đổi các hạt nhân và các ảnh.
:::

::: solution exr:grss-twenty
Cho $N \cong C_5$ là nhóm các phép tịnh tiến, và $Q = \mathbb{F}_5^\times \cong C_4$. Các cấp nguyên tố cùng nhau. Phép liên hợp bởi ánh xạ $x \mapsto ax$ đưa phép tịnh tiến theo $b$ đến phép tịnh tiến theo $ab$. Vậy nó tác động lên $H^2(N, \mathbb{Z}) \cong \operatorname{Hom}(N, \mathbb{Q}/\mathbb{Z})$ như $a^{-1}$, và lên $H^{2k}(N, \mathbb{Z}) = \mathbb{Z}/5$ như $a^{-k}$. Có các phần tử bất biến khác không đúng khi $4$ là ước của $k$. Ngoài ra $H^n(C_4, \mathbb{Z}) = \mathbb{Z}/4$ với $n \geq 2$ chẵn và $0$ với $n$ lẻ. Theo @prop:grss-coprime, $H^n(G, \mathbb{Z})$ bằng $0$ với $n$ lẻ, nó là $\mathbb{Z}/4$ với $n = 2, 4, 6$, và nó là $\mathbb{Z}/4 \oplus \mathbb{Z}/5 \cong \mathbb{Z}/20$ với $n = 8$. Chu kỳ là $8$.
:::

::: solution exr:grss-coprime
Cho $p, q \geq 1$. Nhóm $H^q(N, A)$ bị $\lvert N \rvert$ triệt tiêu (@cor:grco-annihilate), và $E_2^{p,q}$ cũng vậy. Nó cũng bị $\lvert Q \rvert$ triệt tiêu. Hai số này nguyên tố cùng nhau, nên $E_2^{p,q} = 0$. Chỉ còn lại hai cạnh. Một vi phân giữa chúng là $d_{q+1}\colon E_{q+1}^{0,q} \to E_{q+1}^{q+1,0}$. Nguồn của nó bị $\lvert N \rvert$ triệt tiêu và đích của nó bị $\lvert Q \rvert$ triệt tiêu, nên nó bằng $0$. Vậy $E_\infty = E_2$, và đường chéo $n \geq 1$ có hai vị trí $(n, 0)$ và $(0, n)$. Đây là dãy khớp.

Cho $a\lvert N \rvert + b\lvert Q \rvert = 1$ với các số nguyên $a$ và $b$. Trên $H^n(G, A)$, phép nhân với $a\lvert N \rvert$ bằng $0$ trên các lớp mà $\lvert N \rvert$ triệt tiêu, và nó là ánh xạ đồng nhất trên các lớp mà $\lvert Q \rvert$ triệt tiêu. Nhóm $H^n(G, A)$ bị $\lvert N \rvert\lvert Q \rvert$ triệt tiêu. Vậy nó là tổng trực tiếp của phần mà $\lvert Q \rvert$ triệt tiêu, tức là ảnh của ánh xạ nâng, và của phần mà $\lvert N \rvert$ triệt tiêu, phần này ánh xạ lên $H^n(N, A)^Q$.
:::

::: solution exr:grss-free-factor
1. Cho $N = \mathbb{Z}$ và $Q = H$. Các hàng $q \geq 2$ bằng $0$. Các hàng $0$ và $1$ là $H^p(H, A)$, vì $N$ nằm trong tâm và tác động lên $A$ như ánh xạ đồng nhất. Trong @eq:spsq-two-rows với $s = 1$, ánh xạ $H^n(H, A) \to H^n(G, A)$ là ánh xạ nâng. Hợp thành với ánh xạ hạn chế về $H \subseteq G$ là ánh xạ đồng nhất. Vậy ánh xạ nâng là đơn ánh và có một nghịch đảo trái, và mọi $d_2$ bằng $0$.
2. Theo quy nạp theo $r$, nhóm này là abel tự do, và hạng $b(r, n)$ của nó thỏa $b(r, n) = b(r - 1, n) + b(r - 1, n - 1)$ với $b(0, 0) = 1$. Vậy $H^n(\mathbb{Z}^r, \mathbb{Z}) \cong \mathbb{Z}^{\binom{r}{n}}$.
:::

::: solution exr:grss-leray-cover
1. Các nhóm của $\check{C}^p(\mathcal{U}, \mathcal{H}^q(\mathcal{F}))$ bằng $0$ với $q > 0$. Vậy chỉ có hàng $q = 0$ của @eq:grss-cech-spectral. Vì $\mathcal{H}^0(\mathcal{F}) = \mathcal{F}$, hàng này là $\check{H}^p(\mathcal{U}, \mathcal{F})$.
2. Các hàng $0 < q < m$ bằng $0$. Với $n < m$, đường chéo $p + q = n$ chỉ có vị trí $(n, 0)$. Một vi phân $d_r$ đi đến $(n, 0)$ xuất phát từ hàng $r - 1$ và cột $n - r$. Nếu nó khác $0$, thì $r - 1 \geq m$ và $n \geq r \geq m + 1$. Vậy $\check{H}^n(\mathcal{U}, \mathcal{F}) \to H^n(X, \mathcal{F})$ là một đẳng cấu với $n < m$, và nó là đơn ánh với $n = m$.
:::

::: solution exr:grss-rank-three
Cho $F$ là tự do trên $x_1, x_2, x_3$ và $R = [F, F]$, nên $H_2(\mathbb{Z}^3, \mathbb{Z}) \cong R/[F, R]$. Như một nhóm con chuẩn tắc, $R$ được sinh bởi $z_{ij} = [x_i, x_j]$ với $i < j$, vì thương theo các phần tử này là abel. Trong $F/[F, R]$, ảnh của $R$ nằm trong tâm. Vậy $R/[F, R]$ là một nhóm abel với ba phần tử sinh $z_{12}$, $z_{13}$, $z_{23}$.

Bây giờ cho $U$ là nhóm các ma trận tam giác trên $3 \times 3$ trên $\mathbb{Z}$ với các số $1$ trên đường chéo. Cố định $i < j$. Gửi $x_i$ đến $1 + e_{12}$, $x_j$ đến $1 + e_{23}$ và phần tử sinh thứ ba đến $1$. Các hoán tử của $U$ nằm trong tâm, nên $[F, R]$ đi đến $1$. Phần tử $z_{ij}$ đi đến $1 + e_{13}$, phần tử này có cấp vô hạn, và hai phần tử kia đi đến $1$. Vậy một hệ thức $\prod z_{ij}^{m_{ij}} = 1$ trong $R/[F, R]$ có $m_{ij} = 0$ với mọi cặp. Nhóm này là abel tự do với một cơ sở gồm các $z_{ij}$. Với $r$ phần tử sinh, cùng chứng minh đó dùng được với $r(r-1)/2$ cặp.
:::

::: solution exr:grss-finite-fibers
Cho $q > 0$, $y \in Y$, và cho $\alpha \in H^q(f^{-1}(V), \mathcal{F})$ với một tập mở $V$ có $y \in V$. Cho $x_1, \dots, x_m$ là các điểm của thớ trên $y$. Chúng có các lân cận mở rời nhau $W_i \subseteq f^{-1}(V)$, và theo @prop:drvf-locally-zero ta có thể lấy chúng sao cho $\alpha|_{W_i} = 0$. Đặt $W = W_1 \cup \dots \cup W_m$. Các tập này rời nhau, nên $H^q(W, \mathcal{F})$ là tích của các $H^q(W_i, \mathcal{F})$, và $\alpha|_W = 0$. Tập $f(X \setminus W)$ là đóng và không chứa $y$. Đặt $V' = V \setminus f(X \setminus W)$. Khi đó $y \in V'$ và $f^{-1}(V') \subseteq W$. Vậy $\alpha$ bằng $0$ trong $H^q(f^{-1}(V'), \mathcal{F})$. Vậy thớ của bó $R^qf_\ast\mathcal{F}$ tại $y$ bằng $0$. Một thớ rỗng là trường hợp $m = 0$. Bây giờ chỉ có hàng $q = 0$ của @eq:grss-leray.
:::

::: solution exr:grss-transgression
1. Môđun $I$ là nội xạ khi xem như $N$-môđun, nên $H^1(N, I) = 0$. Nhóm $N$ tác động lên $A$ như ánh xạ đồng nhất, nên $\varphi$ là một đồng cấu chéo $N \to A \subseteq I$. Vậy nó là chính trong $I$: $\varphi(n) = ni - i$. Vì $\varphi$ là $Q$-tuyến tính, với $n \in N$ và $g \in G$
$$ n(gi) = g(g^{-1}ng)i = g(i + \varphi(g^{-1}ng)) = gi + \varphi(n) . $$
Vậy $n(gi - i) = gi - i$. Đặc biệt, điều này đúng với $g = u(x)$.
2. Lấy $I$ làm vật đầu tiên của một giải thức nội xạ của $A$. Các đối chu trình $Z^1$ của phức các phần tử bất biến dưới $N$ là $(I/A)^N$, và $B^1 = I^N/A$. Cấu xạ nối $(I/A)^N \to H^1(N, A)$ của $0 \to A \to I \to I/A \to 0$ gửi lớp $\bar i$ của $i$ đến lớp của $n \mapsto ni - i$, tức là $\varphi$. Theo giải thức, nó là đối của phép chiếu $Z^1 \to Z^1/B^1$. Vậy $-\bar i$ là một phần tử trong $Z^1$ có ảnh $\varphi$. Cấu xạ nối thứ nhất gửi $\varphi$ đến lớp đối của lớp của $x \mapsto x\bar i - \bar i$, tức là $u(x)i - i$ modulo $A$.
3. Các phần tử $b(x) = u(x)i - i \in I^N$ là các nghịch ảnh trong $I^N$. Vậy cấu xạ nối thứ hai gửi lớp của $x \mapsto u(x)i - i$ modulo $A$ đến lớp của
$$ (db)(x, y) = x\,b(y) - b(xy) + b(x) = u(x)u(y)i - u(xy)i = f(x, y)\,u(xy)i - u(xy)i = \varphi(f(x, y)) . $$
Bước cuối là công thức của Phần 1 với $g = u(xy)$. Hàm $f$ là hệ nhân tử của mở rộng ứng với lát cắt $u$, nên lớp của nó là $c$. Với dấu của Phần 2, ta được $-\varphi(f(x, y))$. Theo @prop:grss-edges, $d_2\varphi = -\varphi_\ast c$.
:::

::: solution exr:grss-dihedral-eight
1. Ta có $rsr^{-1} = sr^2$, vì $rs = sr^{-1}$ và $r^{-2} = r^2$. Vậy phép liên hợp bởi $r$ đổi chỗ $s$ và $sr^2$, và nó đổi chỗ $a$ và $b$. Trong hàng $q$, các đơn thức $a^ib^{q-i}$ với $i \neq q - i$ tạo thành từng cặp các $\mathbb{F}_2[Q]$-môđun tự do hạng $1$. Nếu $q$ chẵn, $(ab)^{q/2}$ là thêm một hạng tử nữa với tác động tầm thường. Vậy với $p > 0$, số chiều của $E_2^{p,q}$ là $1$ với $q$ chẵn và $0$ với $q$ lẻ. Với $p = 0$ nó là $(q + 1)/2$ với $q$ lẻ và $q/2 + 1$ với $q$ chẵn. Tổng trên $p + q = n$ là $\lfloor n/2 \rfloor + 1$ cộng với số các $q$ chẵn có $0 \leq q < n$, tức là $\lceil n/2 \rceil$. Tổng này là $n + 1$.
2. Cho $D_8$ được sinh bởi $\rho$ có cấp $8$ và một phép phản xạ $\sigma$, nằm trên $r$ và $s$. Viết $\operatorname{res}(e) = \alpha a^2 + \beta b^2 + \gamma ab$. Hạn chế về nhóm con $\langle s \rangle$, trong đó $a = 1$ và $b = 0$. Phần tử $\sigma$ có cấp $2$, nên mở rộng chẻ ra ở đó và $\alpha = 0$. Phần tử nâng $\sigma\rho^2$ của $sr^2$ cũng là một phép phản xạ, nên $\beta = 0$. Trên $\langle r^2 \rangle$ cả $a$ và $b$ đều khác không. Các phần tử nâng của $r^2$ là $\rho^2$ và $\rho^6$, có cấp $4$. Vậy mở rộng không chẻ ra ở đó, và $\alpha + \beta + \gamma = 1$. Vậy $\gamma = 1$.
3. Với nhóm con chuẩn tắc $N$ có chỉ số $2$, @eq:grco-transfer cho thấy hạn chế của $\operatorname{cor}(y)$ về $N$ là $y + ry$. Với $y = a^ib^j$, đây là $a^ib^j + a^jb^i$. Hạn chế của $e^k$ là $(ab)^k$. Các phần tử này sinh ra không gian các phần tử bất biến $E_2^{0,q}$, nên cấu xạ cạnh là ánh xạ lên, và mọi vi phân bằng $0$ trên cạnh trái. Chúng cũng bằng $0$ trên hàng $q = 0$. Với $p > 0$ và $q = 2k$, vị trí $E_2^{p,q}$ được sinh bởi tích của phần tử sinh của $E_2^{p,0} = H^p(C_2, \mathbb{F}_2)$ và $(ab)^k \in E_2^{0,q}$. Theo quy tắc dấu @eq:spsq-leibniz và quy nạp theo $r$, mọi $d_r$ bằng $0$. Vậy $\dim H^n(D_4, \mathbb{F}_2)$ là tổng trong Phần 1.
:::

::: solution exr:grss-brauer-maps
1. Cho $z = \sum y_\sigma u_\sigma$. Với $x \in L$ ta có $zx = \sum y_\sigma\sigma(x)u_\sigma$ và $xz = \sum xy_\sigma u_\sigma$. Vậy $z$ giao hoán với $L$ đúng khi $\sigma(x) = x$ với mọi $x \in L$ và mọi $\sigma$ có $y_\sigma \neq 0$. Điều này có nghĩa là $\sigma \in N$. Các tích của các phần tử $u_\sigma$ với $\sigma \in N$ chỉ dùng các giá trị của $f$ trên $N$.
2. Trong chứng minh đó, đặt $B = L$ và $E = \operatorname{End}_k(L) \cong M_m(k)$. Phép liên hợp bởi một phần tử khả nghịch là một đẳng cấu $C \otimes_k E \cong A_f \otimes_k L$. Nó gửi $x \otimes 1$ đến $1 \otimes x$ với $x \in L$, nên nó là một đẳng cấu của các $L$-đại số. Vậy $M_m(C) \cong A_f \otimes_k L$, và $[C] = [A_f \otimes_k L]$ trong $\operatorname{Br}(L)$. Vậy ánh xạ hạn chế ứng với $[B] \mapsto [B \otimes_k L]$.
3. Theo @eq:grss-brauer, nó là thương của $\operatorname{Br}(M/L)^Q$ theo các lớp của các đại số $B \otimes_k L$ với $[B] \in \operatorname{Br}(M/k)$.
:::

::: solution exr:grss-cech-h1
*Phép làm mịn.* Cho $\mathcal{V} = (V_j)$ và chọn $\tau$ với $V_j \subseteq U_{\tau(j)}$. Ta mở rộng các đối xích lên mọi dãy chỉ số như các hàm thay phiên. Ánh xạ $c \mapsto (c_{\tau(j)\tau(k)}|_{V_j \cap V_k})$ gửi các đối chu trình đến các đối chu trình và các đối bờ đến các đối bờ. Nếu $\tau'$ là một cách chọn thứ hai, điều kiện đối chu trình cho $c_{\tau'(j)\tau'(k)} - c_{\tau(j)\tau(k)} = b_k - b_j$ với $b_j = c_{\tau(j)\tau'(j)}$ trên $V_j$. Vậy ánh xạ trên $\check{H}^1$ không phụ thuộc vào $\tau$.

*Tính đơn ánh.* Cho $c_{\tau(j)\tau(k)} = b_k - b_j$ với $b_j \in \mathcal{F}(V_j)$. Trên $U_i \cap V_j$ đặt $e_i = b_j + c_{\tau(j)i}$. Trên $U_i \cap V_j \cap V_k$ ta có $c_{\tau(j)i} - c_{\tau(k)i} = c_{\tau(j)\tau(k)} = b_k - b_j$, nên hai định nghĩa trùng nhau, và $e_i \in \mathcal{F}(U_i)$ nhờ phép dán. Khi đó $e_{i'} - e_i = c_{\tau(j)i'} - c_{\tau(j)i} = c_{ii'}$ trên $V_j$ với mỗi $j$. Vậy $c$ là một đối bờ.

*Hợp.* Ánh xạ $\tau$ cũng cho một cấu xạ của các phức kép $\check{C}(\mathcal{U}, \mathcal{I}^\bullet) \to \check{C}(\mathcal{V}, \mathcal{I}^\bullet)$, là ánh xạ đồng nhất trên $\mathcal{I}(X)$. Vậy các đơn ánh $\check{H}^1(\mathcal{U}, \mathcal{F}) \to H^1(X, \mathcal{F})$ của @eq:grss-cech-h1 tương thích với phép làm mịn. Hai phủ có một phủ chung mịn hơn, nên các nhóm con này tạo thành một hệ định hướng. Cho $\alpha \in H^1(X, \mathcal{F})$. Theo @prop:drvf-locally-zero có một phủ mở $\mathcal{U}$ với $\alpha|_{U_i} = 0$ với mọi $i$. Theo @eq:grss-cech-h1, $\alpha$ nằm trong ảnh của $\check{H}^1(\mathcal{U}, \mathcal{F})$.
:::

::: solution exr:grss-evens
1. Chỉ số $[G : P]$ không chia hết cho $\ell$. Vậy $\operatorname{cor} \circ \operatorname{res}$ là một đẳng cấu, và ánh xạ hạn chế nhúng $H^\ast(G, \mathbb{F}_\ell)$ vào $H^\ast(P, \mathbb{F}_\ell)$. Nó là tuyến tính trên $R$. Vành $R$ là giao hoán và hữu hạn sinh, nên nó là vành Noether, và các môđun con của các môđun hữu hạn sinh là hữu hạn sinh. Vậy $H^\ast(G, \mathbb{F}_\ell)$ là một môđun hữu hạn sinh trên $R$, và là một vành hữu hạn sinh.
2. Đặt $S = H^\ast(P/N, \mathbb{F}_\ell)[\zeta]$. Nhóm $N$ nằm trong tâm, nên $E_2 = H^\ast(P/N, \mathbb{F}_\ell) \otimes H^\ast(N, \mathbb{F}_\ell)$. Vành $H^\ast(N, \mathbb{F}_\ell)$ là một môđun hữu hạn sinh trên $\mathbb{F}_\ell[t^m]$. Vậy $E_2$ là một môđun hữu hạn sinh trên $S$, trong đó $\zeta$ tác động như $t^m \in E_2^{0,2m}$. Hàng $q = 0$ và $t^m$ gồm các lớp mà trên đó mọi vi phân bằng $0$. Vậy mọi $d_r$ là $S$-tuyến tính sai khác dấu, và mọi trang là thương của các môđun con của $E_2$. Vành $S$ là một vành hữu hạn sinh giao hoán phân bậc, nên nó là vành Noether. Vậy dãy tăng các đối bờ $B_r \subseteq E_2$ trở nên không đổi, và khi đó $d_r = 0$ từ một $r$ nào đó trở đi. Trang $E_\infty = E_r$ là hữu hạn sinh trên $S$. Ở mỗi bậc, bộ lọc của $H^\ast(P, \mathbb{F}_\ell)$ là hữu hạn, nên các nghịch ảnh của các phần tử sinh của $E_\infty$ sinh ra $H^\ast(P, \mathbb{F}_\ell)$ trên vành sinh bởi các lớp được nâng từ nhóm thương và $\zeta$.
3. Phần này là một dự án. Một cách là phép chuyển cho các tích: từ một lớp trên một nhóm con có chỉ số hữu hạn, ta được một lớp trên cả nhóm, và hạn chế của lớp này là một tích các liên hợp. Áp dụng vào một lớp bậc $2$ khác không trên $N$, cách này cho $\zeta$.
:::

::: solution exr:grss-totaro
1. Phép nhúng $Q \subseteq G$ là một lát cắt của $G \to Q$. Vì $A^N = A$, hợp thành $H^n(Q, A) \to H^n(G, A) \to H^n(Q, A)$ của ánh xạ nâng và ánh xạ hạn chế là ánh xạ đồng nhất. Vậy ánh xạ nâng là đơn ánh. Nó là cấu xạ cạnh của hàng $q = 0$, và hạt nhân của nó gồm các ảnh của các vi phân đi đến đó.
2. Giữa các hàng $0$, $1$ và $2$ có ba loại vi phân. $d_2$ đi từ hàng $1$ đến hàng $0$ và từ hàng $2$ đến hàng $1$, và $d_3$ đi từ hàng $2$ đến hàng $0$. Theo Phần 1, chỉ loại đến hàng $1$, $d_2\colon E_2^{p,2} \to E_2^{p+2,1}$, có thể khác không.
3. Phần này là một dự án. Với một tích bện, $Q$ hoán vị các nhân tử của $N = H^m$. Phương pháp của @exr:grss-dihedral-eight cho thấy ý tưởng: các lớp bất biến là hạn chế của các phép chuyển và của các tích các liên hợp.
:::

::: solution exr:grss-compute-six
Phức có $6^n$ hàm ở bậc $n$. Vi phân từ bậc $4$ đến bậc $5$ có một ma trận với $7776$ hàng và $1296$ cột. Các kết quả là $H^n(S_3, \mathbb{Z}) = \mathbb{Z}, 0, \mathbb{Z}/2, 0$ với $n \leq 3$. Các số chiều là $1, 1, 1, 1, 1$ trên $\mathbb{F}_2$ và $1, 0, 0, 1, 1$ trên $\mathbb{F}_3$. Dãy của $0 \to \mathbb{Z} \xrightarrow{\ell} \mathbb{Z} \to \mathbb{F}_\ell \to 0$ và $H^3(S_3, \mathbb{Z}) = 0$ cho thấy $H^3(S_3, \mathbb{F}_\ell)$ là nhóm con của $H^4(S_3, \mathbb{Z})$ mà $\ell$ triệt tiêu. Nó có cấp $\ell$ với $\ell = 2$ và $\ell = 3$. Số $6$ triệt tiêu $H^4(S_3, \mathbb{Z})$, nên nhóm này là $\mathbb{Z}/6$, như trong @ex:grss-opening.
:::

::: solution exr:grss-lean-restriction
Bổ đề `H1InfRes_exact` nói rằng phức ngắn này là khớp. Một cấu xạ từ một vật không bằng $0$, và một phức ngắn khớp có ánh xạ thứ nhất bằng $0$ thì có ánh xạ thứ hai là một đơn cấu.

```lean
import Mathlib

open CategoryTheory Limits groupCohomology

universe u

example {k G : Type u} [CommRing k] [Group G] (A : Rep k G)
    (S : Subgroup G) [S.Normal]
    (h : IsZero (H1InfRes A S).X₁) : Mono (H1InfRes A S).g :=
  (H1InfRes_exact A S).mono_g (h.eq_of_src _ _)
```
:::
