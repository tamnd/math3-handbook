---
title: "Lời giải"
source: content/A10-homological-algebra/06-group-cohomology/solutions.md
source_hash: "d3121037"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grco-opening
1. Với tác động tầm thường, $\{a : sa = a\} = \mathbb{Z}/3$, và $b + sb = 2b$ cho toàn bộ nhóm này. Với phép nghịch đảo, chỉ $0$ cố định. Vậy cả hai nhóm $T^2(A)$ đều bằng $0$, và có một nhóm cho mỗi tác động: $C_6$ và $S_3$.
2. Với tác động tầm thường, $T^2 = \mathbb{Z}/2\mathbb{Z}$. Lớp của $0$ cho $\mathbb{Z} \times C_2$, và lớp của $1$ cho $\mathbb{Z}$, với $A = 2\mathbb{Z}$. Với $s = -1$, chỉ $0$ cố định, và có một nhóm, là nhóm nhị diện vô hạn.
3. Tác động là phép nghịch đảo, nên $b + sb = 0$ với mọi $b$, và mọi phần tử $bu$ có cùng bình phương.
:::

::: answer chk:grco-definition
1. Một phần tử của $\mathbb{Z}[G]^G$ có cùng hệ số tại mọi $g$. Với $G$ hữu hạn, nhóm bất biến là $\mathbb{Z} \cdot \sum_g g$, và với $G$ vô hạn nó bằng $0$. Nhóm đối bất biến là $\mathbb{Z}[G]/I_G = \mathbb{Z}$ trong cả hai trường hợp.
2. Từ $0 = f(gg^{-1}) = f(g) + gf(g^{-1})$ ta được $f(g^{-1}) = -g^{-1}f(g)$. Ngoài ra $f(g^2) = f(g) + gf(g)$.
3. $(dc)(g, h) = gc - c + c = gc$.
:::

::: answer chk:grco-cyclic
1. $H_0 = \mathbb{Z}/2$. Vì $N = 0$ và $s - 1 = -2$, các nhóm bậc lẻ là $A^G/NA = 0$, và các nhóm bậc chẵn là $\mathbb{Z}/2$.
2. Ở đây $N = 1 + \zeta_3 + \zeta_3^2 = 0$ và $A^G = 0$. Vậy các nhóm bậc chẵn bằng $0$. Các nhóm bậc lẻ là $A/(\zeta_3 - 1)A$, có $3$ phần tử, vì chuẩn của $\zeta_3 - 1$ là $3$.
3. Một phần tử cấp hữu hạn $n > 1$ sinh ra một nhóm con $C_n$. Giải thức @eq:grco-free cũng gồm các môđun tự do trên $\mathbb{Z}[C_n]$, nên $H^2(C_n, \mathbb{Z})$ sẽ bằng $0$. Nhưng nó là $\mathbb{Z}/n$.
:::

::: answer chk:grco-h1
1. Nhiều bằng số đồng cấu $G \to A$. Hai phần bù trong số đó chỉ liên hợp khi chúng bằng nhau, vì các đồng cấu chéo chính bằng $0$.
2. Một đồng cấu chéo được cho bởi $a = f(s)$ với $a + sa = 0$, nên $a = (x, -x)$. Có $3$ phần bù. Theo @cor:grco-annihilate chúng tạo thành một lớp, vì $2$ khả nghịch trên $A$.
3. Nó là lớp của $f(n) = n$ với tác động tầm thường của $\mathbb{Z}$ lên $\mathbb{R}$. Mọi đồng cấu chéo chính đều bằng $0$. Nói theo ngôn ngữ kia, một phép tịnh tiến không có điểm bất động.
:::

::: answer chk:grco-h2
1. Theo @prop:grco-cyclic-extensions, nó là $A^G/NA = \mathbb{F}_2/0$. Hai mở rộng là $C_2 \times C_2$ và $C_4$.
2. Các lớp của các số nguyên $a$ nguyên tố cùng nhau với $n$. Cho $E = \mathbb{Z}$ với hạt nhân $n\mathbb{Z}$, và cho $s$ là ảnh của $k$. Khi đó một phần tử $u$ nằm trên $s$ là $k$ modulo $n$. Vậy $u^n$ là $nk$, tức là $\pm k$ lần phần tử sinh của hạt nhân. Ở đây $k$ có thể là mỗi số nguyên nguyên tố cùng nhau với $n$.
3. Tự đẳng cấu duy nhất của $\mathbb{Z}/2$ là $1$, và các cấp nguyên tố cùng nhau. Vậy $E \cong \mathbb{Z}/2 \times C_3 \cong C_6$.
:::

::: answer chk:grco-subgroups
1. $\mathbb{Z}^2$ là môđun của mọi hàm $C_2 \to \mathbb{Z}$, nên nó là $\operatorname{Coind}_1^{C_2}\mathbb{Z}$. Vậy $H^0 = \mathbb{Z}$, và mọi nhóm khác bằng $0$.
2. Phép nhân với $[G : H]$ trên $\mathbb{Z}$.
3. Một nhóm con cấp $2$, theo @cor:grco-sylow, vì $2$ triệt tiêu $A$.
:::

::: answer chk:grco-cup
1. Theo phần 4 của @prop:grco-cup-rules với $A = B = \mathbb{Z}$ và $p = q = 1$, ta có $x \cup x = -(x \cup x)$.
2. Nó là toàn ánh, nhưng nói chung không là đơn ánh. Với $A = \mathbb{Z}$ nó là $\mathbb{Z} \to \mathbb{Z}/n$. Hạt nhân là $NA$.
3. Nó là nhóm các đồng cấu liên tục $\widehat{\mathbb{Z}} \to \mathbb{Z}/n$. Mỗi đồng cấu được cho bởi giá trị của nó tại $1$, nên nhóm này là $\mathbb{Z}/n$.
:::

::: answer chk:grco-galois
1. $(3 + 4i)/5 = (2 + i)^2/((2 + i)(2 - i)) = (2 + i)/(2 - i)$. Vậy $c = 2 - i$ là một câu trả lời.
2. Tổng $b = \sum f(\tau)\tau(c)$ là một phần tử của $L^\times$, nhưng nó không nhất thiết là một căn của đơn vị, ngay cả khi $c$ là một căn của đơn vị.
3. Trong trường hợp thứ nhất, $G_k = 1$. Trong trường hợp thứ hai, $G_k$ có cấp $2$, khả nghịch trên $\mathbb{F}_p$, và @cor:grco-annihilate áp dụng được.
:::

::: answer chk:grco-brauer
1. $f(\sigma^{-1}, \sigma)^{-1} u_{\sigma^{-1}}$, vì $u_{\sigma^{-1}}u_\sigma = f(\sigma^{-1}, \sigma)$. Một nghịch đảo trái trong một đại số hữu hạn chiều cũng là một nghịch đảo phải.
2. Với $p = 5$ thì có, vì $5 = N(2 + i)$. Với $p = 3$ thì không: nếu $3$ là tổng của hai bình phương hữu tỉ, thì $3c^2 = a^2 + b^2$ với các số nguyên không có ước chung. Vì $-1$ không là bình phương modulo $3$, số nguyên tố $3$ chia hết $a$ và $b$, và khi đó nó chia hết $c$.
3. $1$, $2$, $3$ và $6$, vì $6$ triệt tiêu $H^2(G, L^\times)$. Số 6 không cho biết cấp nào trong số đó xuất hiện.
:::

## Bài tập

::: solution exr:grco-order-five
Theo @ex:grco-cyclic, $H^n(C_5, \mathbb{Z})$ là $\mathbb{Z}, 0, \mathbb{Z}/5, 0, \mathbb{Z}/5$ với $n = 0, \dots, 4$, và $H_n(C_5, \mathbb{Z})$ là $\mathbb{Z}, \mathbb{Z}/5, 0, \mathbb{Z}/5, 0$. Vì $5$ khả nghịch trên $\mathbb{Q}$, $H^0(C_5, \mathbb{Q}) = \mathbb{Q}$ và các nhóm khác bằng $0$.
:::

::: solution exr:grco-degree-one
$H^1(G, \mathbb{Z}) = \operatorname{Hom}(G, \mathbb{Z})$, và một phần tử cấp hữu hạn đi đến $0$. Cùng lập luận ấy dùng được cho mỗi nhóm được sinh bởi các phần tử cấp hữu hạn, chẳng hạn nhóm nhị diện vô hạn.
:::

::: solution exr:grco-permutation
Trong $\mathbb{Z}[X]_G$ các điểm của một quỹ đạo trở thành bằng nhau, và không có quan hệ nào khác. Vậy nó là nhóm abel tự do trên tập các quỹ đạo. Một phần tử $\sum n_x x$ là bất biến khi $n$ là hằng trên các quỹ đạo, và chỉ hữu hạn $n_x$ khác $0$. Vậy $\mathbb{Z}[X]^G$ là tự do trên các tổng của các quỹ đạo hữu hạn.
:::

::: solution exr:grco-one-value
1. Bằng quy nạp, $f(s^k) = (1 + s + \cdots + s^{k-1})a$. Với $k = n$ đây là $f(1) = 0$, nên $Na = 0$.
2. Định nghĩa $f(s^k)$ bằng công thức này với $k \geq 1$. Với $k + n$ thay cho $k$, tổng tăng thêm $s^kNa = 0$, nên $f$ được định nghĩa tốt trên $C_n$. Tổng cho $k + l$ là tổng cho $k$ cộng với $s^k$ lần tổng cho $l$, và đó là @eq:grco-crossed.
:::

::: solution exr:grco-four-group
1. Cho $u(v)$ là lát cắt của $f$ với $u(0) = 1$. Khi đó $u(v)^2 = f(v, v)$. Phần tử nâng kia là $-1$ lần $u(v)$ theo ký hiệu của @ex:grco-q8, và nó có cùng bình phương, vì $\mathbb{F}_2$ nằm trong tâm và có cấp $2$. Vậy $q$ chỉ phụ thuộc vào mở rộng.
2. Nếu $q = 0$, thì mọi phần tử của $E$ có bình phương $1$. Vậy $E$ là abel và là một không gian vectơ trên $\mathbb{F}_2$, và mở rộng chẻ ra. Ánh xạ $f \mapsto q$ là cộng tính, nên nó là đơn ánh trên các lớp. Các đối xích $xx'$, $yy'$ và $yx'$ trong các tọa độ của @ex:grco-q8 là các đối chu trình, vì chúng song tuyến tính và tác động là tầm thường. Chúng cho $q = x^2$, $y^2$ và $xy$. Các tổng của chúng là tám hàm có $q(0) = 0$: các giá trị tại $(1, 0)$, $(0, 1)$ và $(1, 1)$ là $\alpha$, $\beta$ và $\alpha + \beta + \gamma$.
3. Hàm $q$ có giá trị $1$ tại $k$ trong số ba phần tử $v \neq 0$, và khi đó $E$ có $2k$ phần tử cấp $4$. Với $k = 0$ nó là $C_2^3$ (một lớp), với $k = 1$ nó là $D_4$ (ba lớp), với $k = 2$ nó là $C_4 \times C_2$ (ba lớp), và với $k = 3$ nó là $Q_8$ (một lớp).
:::

::: solution exr:grco-automorphisms
1. Cho $g = \pi(x)$ và $h = \pi(y)$. Khi đó $\alpha_f(xy) = f(g) \cdot gf(h) \cdot xy = f(g) \cdot xf(h)x^{-1} \cdot xy = \alpha_f(x)\alpha_f(y)$. Vì $f(1) = 0$, nó là ánh xạ đồng nhất trên $A$. Nghịch đảo của nó là $\alpha_{-f}$. Ngược lại, cho $\alpha$ là một tự đẳng cấu như vậy. Khi đó $\alpha(x)x^{-1} \in A$, và $\alpha(ax)(ax)^{-1} = a\alpha(x)x^{-1}a^{-1} = \alpha(x)x^{-1}$ với $a \in A$. Vậy $\alpha(x)x^{-1} = f(\pi(x))$ với một hàm $f$, và phép tính thứ nhất cho thấy $f$ là chéo.
2. $axa^{-1} = a \cdot xa^{-1}x^{-1} \cdot x = (a - \pi(x)a)x$. Vậy đó là các $\alpha_f$ với $f$ là chính.
3. Cho $A = \mathbb{Z}/4$ là nhóm các phép quay. Mỗi $a = f(s)$ cho một đồng cấu chéo, vì $N = 0$, và nó là chính đúng khi $a$ chẵn. Vậy $r \mapsto r$, $s \mapsto rs$ là một tự đẳng cấu thuộc loại cần tìm.
:::

::: solution exr:grco-finite
Nhóm $C^n(G, A)$ là một tích của $\lvert G \rvert^n$ bản sao của $A$, nên nó hữu hạn sinh, và các nhóm con của nó cùng các nhóm thương của chúng cũng vậy. Vậy $H^n(G, A)$ là một nhóm abel hữu hạn sinh. Với $n \geq 1$ nó bị $\lvert G \rvert$ triệt tiêu (@cor:grco-annihilate), nên nó hữu hạn.
:::

::: solution exr:grco-inner
1. Cho $\Phi\colon F_n \to A$ là ánh xạ $G$-tuyến tính của $f$. Bộ $[x_1 | \cdots | x_n]$ nhân với $g^{-1}$ từ bên phải là $g^{-1}[gx_1g^{-1} | \cdots | gx_ng^{-1}]$. Vậy ánh xạ của $f^g$ là $c \mapsto \Phi(cg^{-1})$. Ánh xạ $c \mapsto cg^{-1}$ là một cấu xạ phức các $G$-môđun $F \to F$ trên ánh xạ đồng nhất của $\mathbb{Z}$. Vậy nó đồng luân với ánh xạ đồng nhất (@thm:resl-comparison).
2. Bây giờ $f^g = g^{-1}f$, nên $g^{-1}$ tác động lên $H^n(G, A)$ như ánh xạ đồng nhất, và $g$ cũng vậy. Nhưng nó cũng tác động như $m$.
3. Ma trận $-1$ nằm trong tâm và tác động bởi $m = -1$. Vậy $2$ triệt tiêu nhóm này. $3$ cũng triệt tiêu nó, vì $3$ triệt tiêu môđun. Vậy nó bằng $0$.
:::

::: solution exr:grco-normalized
1. Cho $g_i = g_{i+1}$. Trong $d(g_0, \dots, g_n)$ số hạng không có $g_i$ và số hạng không có $g_{i+1}$ bằng nhau và có dấu ngược nhau. Mọi số hạng khác vẫn có hai thành phần kề nhau bằng nhau. Vậy $dD_n \subseteq D_{n-1}$. Đồng luân $h$ trong chứng minh của @thm:grco-bar ánh xạ $D_n$ vào $D_{n+1}$, nên nó tác động lên $F/D$, và $F/D \to \mathbb{Z}$ vẫn co rút được. Môđun $F_n/D_n$ là tự do trên các $[g_1 | \cdots | g_n]$ có mọi $g_i \neq 1$.
2. Một đối xích chuẩn hóa là một đồng cấu $F_n/D_n \to A$, nên các đối xích này tính $H^n(G, A)$ theo @eq:grco-resolution. Phép chiếu thương $F \to F/D$ là một cấu xạ giữa hai giải thức tự do trên ánh xạ đồng nhất của $\mathbb{Z}$, nên nó là một tương đương đồng luân. Vậy phép nhúng của các đối xích chuẩn hóa là một đẳng cấu trên đối đồng điều.
:::

::: solution exr:grco-rational
1. Khẳng định thứ nhất là @cor:grco-annihilate, và khẳng định thứ hai là dãy khớp dài của $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$.
2. $H^2(G, \mathbb{Z}) \cong \operatorname{Hom}(G, \mathbb{Q}/\mathbb{Z}) = \operatorname{Hom}(G^{\mathrm{ab}}, \mathbb{Q}/\mathbb{Z})$. Với một nhóm cyclic cấp $n$, nhóm này có $n$ phần tử, và một nhóm abel hữu hạn là một tích các nhóm cyclic. Với $S_3$, nhóm thương abel lớn nhất là $C_2$, nên $H^2(S_3, \mathbb{Z}) = \mathbb{Z}/2$.
:::

::: solution exr:grco-coprime
Cho $m = [E : N]$. Một nhóm con cấp $m$ chỉ giao $N$ tại $1$, nên nó là một phần bù.

1. Cho $M = N_E(P) \neq E$. Vì $E = NM$, ta có $M/(M \cap N) \cong E/N$, có cấp $m$. Theo giả thiết quy nạp, $M \cap N$ có một phần bù trong $M$. Nó có cấp $m$.
2. Nếu $N = 1$, lấy $E$. Nếu không, cho $P \neq 1$ là một nhóm con Sylow của $N$, và cho $Z$ là tâm của nó. Khi đó $Z \neq 1$, vì $P$ là một $p$-nhóm. Nó chuẩn tắc trong $E$, vì phép liên hợp bởi $x \in E$ ánh xạ $P$ lên $P$ và do đó $Z$ lên $Z$. Theo giả thiết quy nạp, $N/Z$ có một phần bù $K/Z$ trong $E/Z$, và $K$ có cấp $\lvert Z \rvert m$. Theo @thm:grco-schur-zassenhaus, nhóm abel $Z$ có một phần bù trong $K$. Nó có cấp $m$.
3. Cho $N \neq 1$, và cho $A$ là nhóm con $\neq 1$ cuối cùng trong dãy dẫn xuất của $N$. Nó abel và chuẩn tắc trong $E$. Cho $H$ và $H'$ là các phần bù của $N$. Khi đó $HA/A$ và $H'A/A$ là các phần bù của $N/A$ trong $E/A$. Theo giả thiết quy nạp chúng liên hợp, nên sau một phép liên hợp $HA = H'A$. Trong nhóm này, $H$ và $H'$ là các phần bù của $A$, nên chúng liên hợp theo @thm:grco-schur-zassenhaus.

Nếu $N$ không giải được, thì $\lvert N \rvert$ chẵn theo định lý Feit-Thompson. Vậy $m$ lẻ, và $E/N$ giải được. Các phần bù cũng liên hợp trong trường hợp này, với một phép quy nạp khác.
:::

::: solution exr:grco-periodic
1. Theo @thm:grco-shapiro, $H^n(H, B) \cong H^n(G, \operatorname{Coind}_H^GB) \cong H^{n+d}(G, \operatorname{Coind}_H^GB) \cong H^{n+d}(H, B)$.
2. Cho $P$ và $P'$ là giải thức @eq:grco-periodic cho hai nhân tử. Phức $P \otimes P'$ trên $\mathbb{Z}$ gồm các môđun tự do trên $\mathbb{Z}[C_p] \otimes \mathbb{Z}[C_p] = \mathbb{Z}[C_p \times C_p]$, và nó là một giải thức của $\mathbb{Z} \otimes \mathbb{Z} = \mathbb{Z}$, như trong phần 4 của @prop:grco-cup-rules. Ở bậc $n$ nó là tổng của các $P_i \otimes P'_{n-i}$, nên nó tự do với hạng $n + 1$. Trên các đồng cấu đến $\mathbb{F}_p$, các phần tử $s - 1$ và $N$ tác động như $0$ và $p = 0$. Vậy mọi vi phân đều bằng $0$, và số chiều là $n + 1$.
3. Với một nhóm có đối đồng điều tuần hoàn, các số $\dim H^n(G, \mathbb{F}_p)$ nhận hữu hạn giá trị. Chúng hữu hạn theo @exr:grco-finite. Theo phần 1 điều này cũng đúng với các nhóm con của nó, nên $C_p \times C_p$ không nằm trong số đó. Trong các nhóm cấp $8$, chỉ $C_8$ và $Q_8$ không có nhóm con $C_2 \times C_2$.
:::

::: solution exr:grco-gaussian
1. Theo @cor:grco-cyclic-algebra, nhóm này là $\mathbb{Q}^\times/N(\mathbb{Q}(i)^\times)$, và $N(a + bi) = a^2 + b^2$. Mọi bình phương đều là chuẩn. Vậy nhóm này là một không gian vectơ trên $\mathbb{F}_2$, và $-1$ cùng các số nguyên tố sinh ra nó. Số nguyên tố $2 = 1 + 1$ là một chuẩn, và mỗi $p \equiv 1 \pmod 4$ cũng vậy (@thm:ufd-two-squares). Bây giờ cho $x = \pm p_1 \cdots p_r$ với các số nguyên tố khác nhau $p_j \equiv 3 \pmod 4$ là một chuẩn. Khi đó $x > 0$. Giả sử $r \geq 1$ và viết $xc^2 = a^2 + b^2$ với các số nguyên. Theo @thm:ufd-gaussian-primes, $p_1$ là một phần tử nguyên tố của $\mathbb{Z}[i]$, và nó chia hết $a + bi$ và $a - bi$ với cùng một lũy thừa. Vậy $p_1$ chia hết $a^2 + b^2$ với một lũy thừa chẵn, nhưng nó chia hết $xc^2$ với một lũy thừa lẻ. Đây là một mâu thuẫn. Vậy các lớp độc lập.
2. Đại số cyclic của $3$, với $i^2 = -1$, $u^2 = 3$ và $iu = -ui$. Lớp của nó khác $0$, và một đại số bậc $2$ không phải là đại số ma trận thì là một đại số chia, theo định lý Wedderburn. Đại số kia có lớp của $-1$, là một lớp khác.
:::

::: solution exr:grco-koszul
1. Với $\mathbb{Z} = \langle s \rangle$, cho $P$ là giải thức $0 \to \mathbb{Z}[s^{\pm 1}] \xrightarrow{s - 1} \mathbb{Z}[s^{\pm 1}]$ của @thm:grco-free, và cho $P'$ là giải thức cho $t$. Như trong @exr:grco-periodic, $P \otimes P'$ là một giải thức tự do của $\mathbb{Z}$ trên $\mathbb{Z}[G]$, với các hạng $1$, $2$, $1$. Với các dấu của một tích tensor, các ánh xạ là các ánh xạ đã cho: $e_s \otimes e_t$ đi đến $(s - 1)e_t - (t - 1)e_s$.
2. Trên $\operatorname{Hom}_G(-, \mathbb{Z})$ mọi ánh xạ đều bằng $0$. Vậy các nhóm là $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ ở các bậc $0$, $1$, $2$, và $0$ ở trên đó.
3. Hàm $f$ là song tuyến tính, nên nó là một đối chu trình. Cho $K$ là phức của phần 1. Các ánh xạ $e_s \mapsto [s]$, $e_t \mapsto [t]$ và $e_s \otimes e_t \mapsto [s | t] - [t | s]$ là một phần của một cấu xạ $K \to F$ trên ánh xạ đồng nhất của $\mathbb{Z}$, vì $d([s | t] - [t | s]) = (s - 1)[t] - (t - 1)[s]$ theo @eq:grco-bar. Nó là một tương đương đồng luân, nên đẳng cấu $H^2(G, \mathbb{Z}) \to \mathbb{Z}$ là $f \mapsto f(s, t) - f(t, s)$. Với $f$ của ta, nó là $1 - 0 = 1$. Trong $E_{mf}$ cho $x$ và $y$ là các phần tử nâng $(0, s)$ và $(0, t)$, và cho $z = (1, 1)$. Khi đó $z$ nằm trong tâm và $xy = z^myx$. Với $m = 0$ nhóm là $\mathbb{Z}^3$, và với $m = \pm 1$ nó là nhóm các ma trận nguyên cỡ $3$ có $1$ trên đường chéo và $0$ ở dưới đường chéo.
:::

::: solution exr:grco-dimension-one
1. Dịch chuyển bậc theo biến thứ nhất bằng $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$: $H^{n+1}(G, A) = \operatorname{Ext}^{n+1}(\mathbb{Z}, A) \cong \operatorname{Ext}^n(I_G, A)$ với $n \geq 1$. Vậy điều kiện nói rằng $\operatorname{Ext}^n(I_G, A) = 0$ với mọi $n \geq 1$ và mọi $A$, tức là $I_G$ là xạ ảnh.
2. Với một nhóm con $H$, dùng @thm:grco-shapiro. Một nhóm con cyclic hữu hạn $C_n$ với $n > 1$ có $H^2(C_n, \mathbb{Z}) \neq 0$.
3. Bước chính của Stallings là một định lý về các đầu. Cho một nhóm hữu hạn sinh có nhiều hơn một đầu và không có phần tử cấp hữu hạn nào ngoài $1$. Khi đó nó là cyclic vô hạn hoặc là một tích tự do của hai nhóm $\neq 1$. Báo cáo của bạn nên nói đối đồng điều với giá trị trong $\mathbb{F}_2[G]$ đếm các đầu như thế nào, và vì sao điều kiện về chiều cho nhiều hơn một đầu. Số phần tử sinh giảm đi trong cả hai nhân tử, và điều này kết thúc một phép quy nạp.
:::

::: solution exr:grco-quillen
1. Mọi nhóm có số chiều $1$ theo @ex:grco-cyclic. Cho $x$ là đối chu trình với $x(s) = 1$. Đối chu trình $x \cup x$ có giá trị $1$ tại $(s, s)$, nên nó là $c_1$ của @eq:grco-carry, và lớp của nó khác $0$. Thật ra $x \cup x$ là ảnh $\bar t$ của $t$ trong $H^2(C_2, \mathbb{F}_2)$: theo @prop:grco-cyclic-ring, $\bar t$ sinh ra nhóm này, nhóm có hai phần tử. Vậy phép nhân với $x^2$ là một đẳng cấu ở các bậc $\geq 1$, và cả ở bậc $0$. Vậy mọi $x^n$ khác $0$.
2. Tích tensor của $r$ bản sao của @eq:grco-periodic có ở bậc $n$ một môđun tự do hạng $1$ cho mỗi $(i_1, \dots, i_r)$ có tổng $n$, và mọi vi phân trở thành $0$, như trong @exr:grco-periodic. Số các dãy này là $\binom{n + r - 1}{r - 1}$.
3. Số $r$ lớn nhất là $1$ với $Q_8$ và $2$ với $D_4$. Điều này phù hợp với @exr:grco-compute-eight: các số chiều của $D_4$ tăng như một đa thức bậc $1$, và các số chiều của $Q_8$ vẫn bị chặn. Báo cáo của bạn nên nói theo nghĩa nào mà mỗi lớp của họ các $H^\ast(C_p^r, \mathbb{F}_p)$ tương thích với phép liên hợp và phép nhúng đều đến từ $G$, sau khi lấy một lũy thừa $p^k$.
:::

::: solution exr:grco-compute-eight
Phép kiểm thử `TestOrderEight` in ra các số chiều này.

| $G$ | $n = 0$ | $n = 1$ | $n = 2$ | $n = 3$ |
| --- | --- | --- | --- | --- |
| $C_8$ | 1 | 1 | 1 | 1 |
| $C_4 \times C_2$ | 1 | 2 | 3 | 4 |
| $C_2^3$ | 1 | 3 | 6 | 10 |
| $D_4$ | 1 | 2 | 3 | 4 |
| $Q_8$ | 1 | 2 | 2 | 1 |

Ở bậc $1$ nhóm này là $\operatorname{Hom}(G, \mathbb{F}_2)$, và số chiều của nó là số các nhân tử cấp chẵn trong $G^{\mathrm{ab}}$: $C_8$, $C_4 \times C_2$, $C_2^3$, $C_2^2$ và $C_2^2$. Các nhóm $C_4 \times C_2$ và $D_4$ có cùng các số chiều, nên những số này không tách được mọi nhóm.
:::

::: solution exr:grco-lean-hilbert
Giả thiết và khẳng định là các định nghĩa của `IsMulCocycle₁` và `IsMulCoboundary₁`.

```lean
import Mathlib

example {K L : Type*} [Field K] [Field L] [Algebra K L]
    [FiniteDimensional K L] (f : Gal(L/K) → Lˣ)
    (hf : ∀ g h, f (g * h) = g • f h * f g) :
    ∃ b : Lˣ, ∀ g, g • b / b = f g :=
  groupCohomology.isMulCoboundary₁_of_isMulCocycle₁_of_aut_to_units f hf
```
:::
