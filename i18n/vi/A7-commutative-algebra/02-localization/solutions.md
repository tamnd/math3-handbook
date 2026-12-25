---
title: "Lời giải"
source: content/A7-commutative-algebra/02-localization/solutions.md
source_hash: "177de722"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lclz-opening
1. Một phần tử $a$ nằm trong hạt nhân khi $3a = 0$ hoặc $9a = 0$, tức là khi $4 \mid a$. Vậy hạt nhân là $(4) = \{0, 4, 8\}$, và $S^{-1}(\mathbb{Z}/12) \cong \mathbb{Z}/4$.
2. Có. Vành $\mathbb{Z}$ là miền nguyên và $0 \notin S$, nên $sa = 0$ với $s \in S$ kéo theo $a = 0$.
3. Ta cần $u(1 \cdot 1 - 2 \cdot 2) = -3u = 0$ với một $u \in S$ nào đó. Chọn $u = 2$ là được, vì $6 = 0$.
:::

::: answer chk:lclz-examples
1. Ta có $\mathbb{Z}_6 = \{a/6^n : a \in \mathbb{Z}, n \ge 0\} \subseteq \mathbb{Q}$, tập các phân số mà mẫu số không có ước nguyên tố nào ngoài $2$ và $3$.
2. Ở đây $S = \{1, 4\}$, vì $4^2 = 4$. Hạt nhân là tập các $a$ với $4a = 0$, tức là $(3)$. Ánh xạ $\mathbb{Z}/12 \to \mathbb{Z}/3$ gửi $4$ thành phần tử khả nghịch $1$, nên @thm:lclz-universal cho một toàn ánh $(\mathbb{Z}/12)_4 \to \mathbb{Z}/3$. Một phân số $a/4^n$ đi tới $0$ chỉ khi $a \in (3)$, và khi đó $a/4^n = 0$, nên $(\mathbb{Z}/12)_4 \cong \mathbb{Z}/3$.
3. Một đa thức $f$ là phần tử khả nghịch của $k[x, y]_{(x, y)}$ đúng khi $f \notin (x, y)$, tức là khi $f(0, 0) \neq 0$.
:::

::: answer chk:lclz-ideals
1. Vành $\mathbb{Z}_{(3)}$ có các iđêan nguyên tố $(0)$ và $3\mathbb{Z}_{(3)}$. Vành $\mathbb{Z}_6$ có $(0)$ và các $p\mathbb{Z}_6$ với các số nguyên tố $p \ge 5$, vì các iđêan nguyên tố này của $\mathbb{Z}$ không giao với tập các lũy thừa của $6$.
2. Các iđêan nguyên tố nằm trong $(x)$ còn lại. Một iđêan nguyên tố khác không $\mathfrak{p} \subseteq (x)$ chứa một phần tử $x^n g$ nào đó với $x \nmid g$. Khi đó $g \notin \mathfrak{p}$, nên $x \in \mathfrak{p}$ và $\mathfrak{p} = (x)$. Vậy các iđêan nguyên tố là $(0)$ và $(x)$, và số chiều là $1$.
3. Vì $3$ là phần tử khả nghịch của $\mathbb{Z}[\tfrac13]$, mở rộng là toàn bộ vành, theo @lem:lclz-ideals.
:::

::: answer chk:lclz-modules
1. Ta có $(\mathbb{Z}/12)_{(2)} \cong \mathbb{Z}/4$, theo @prop:lclz-z12. Còn $\mathbb{Q} \otimes_{\mathbb{Z}} \mathbb{Z}/12$ là địa phương hóa tại $\mathbb{Z} \setminus \{0\}$, và nó bằng $0$, vì $12$ triệt tiêu mọi phần tử.
2. Ở đây $x^2 - x = x(x - 1)$, và $x - 1$ là phần tử khả nghịch của $k[x]_{(x)}$. Vậy iđêan trở thành $(x)$, và thương là $k[x]_{(x)}/(x) \cong k$.
3. Ta có $N \cap P = (12)$, và $(12)\mathbb{Z}_{(2)} = 4\mathbb{Z}_{(2)}$. Mặt khác, $N_{(2)} = 4\mathbb{Z}_{(2)}$ và $P_{(2)} = 2\mathbb{Z}_{(2)}$, và giao của chúng là $4\mathbb{Z}_{(2)}$.
:::

::: answer chk:lclz-local
1. Ánh xạ $f_{(p)}$ là phép nhân với $10$ trên $\mathbb{Z}_{(p)}$. Nó là toàn ánh đúng khi $10$ khả nghịch ở đó, tức là khi $p \nmid 10$. Vậy nó không là toàn ánh tại $2$ và $5$.
2. Không, vì $2^2 = 0$. Iđêan nguyên tố duy nhất là $(2)$, và $(\mathbb{Z}/4)_{(2)} = \mathbb{Z}/4$, vì các lớp lẻ đã khả nghịch sẵn.
3. Các iđêan nguyên tố là $(2)$ và $(3)$, với các vành địa phương $\mathbb{F}_2$ và $\mathbb{F}_3$ theo @exr:lclz-z12. Cả hai đều là trường, nên $\mathbb{Z}/6$ là vành rút gọn theo @prop:lclz-reduced-local.
:::

::: answer chk:lclz-support
1. Ta có $\operatorname{Supp}\mathbb{Z}/60 = V(60) = \{(2), (3), (5)\}$. Giá của $\mathbb{Z} \oplus \mathbb{Z}/2$ là $\operatorname{Spec}\mathbb{Z} \cup \{(2)\} = \operatorname{Spec}\mathbb{Z}$.
2. Linh hóa tử là $\operatorname{Ann} = (4) \cap (6) = (12)$, và giá là $V(12) = \{(2), (3)\}$.
3. Đó là hợp $V(x) \cup V(y - 1)$ của trục $y$ và đường thẳng $y = 1$.
:::

::: answer chk:lclz-fibres
1. Ánh xạ $k[x, y] \to k[x]$, $y \mapsto x^2$, cho $A/\mathfrak{p} \cong k[x]$. Vậy $k(\mathfrak{p}) \cong k(x)$.
2. Vành thớ là $\mathbb{F}_3[x]/(x^2 + 5) = \mathbb{F}_3[x]/((x - 1)(x + 1)) \cong \mathbb{F}_3 \times \mathbb{F}_3$. Thớ có hai điểm, $(3, \sqrt{-5} - 1)$ và $(3, \sqrt{-5} + 1)$.
3. Trên $(x - 1)$, vành thớ là $k[y]/(y^2 - 1) \cong k \times k$, gồm hai điểm $y = \pm 1$, vì $1 \neq -1$. Trên $(x)$, vành thớ là $k[y]/(y^2)$, một điểm với phần tử lũy linh $y$.
:::

::: answer chk:lclz-nakayama
1. Môđun $M_{(2)} = \mathbb{Z}/4 \oplus \mathbb{Z}/2$ cần $2$ phần tử sinh, vì $M_{(2)}/2M_{(2)} \cong \mathbb{F}_2^2$. Môđun $M_{(3)} = \mathbb{Z}/3$ cần $1$, và $M_{(5)} = 0$ không cần phần tử sinh nào.
2. Ma trận đường chéo với các phần tử $4$ và $6$ là một ma trận trình bày của $M$. Vậy $\operatorname{Fitt}_0 = (24)$ và $\operatorname{Fitt}_1 = (4, 6) = (2)$. Tại $2$, cả hai đều nằm trong $(2)$ còn $\operatorname{Fitt}_2 = \mathbb{Z}$ thì không, nên cần $2$ phần tử sinh. Tại $3$, chỉ có $\operatorname{Fitt}_0$ nằm trong iđêan đó, nên cần $1$. Tại $5$, không iđêan nào như vậy, nên cần $0$.
3. Theo @prop:lclz-generators, số đó là $\dim_k \mathfrak{m}/\mathfrak{m}^2 = 2$, với cơ sở gồm các lớp của $x$ và $y$.
:::

## Bài tập

::: solution exr:lclz-z6
Ở đây $2 \cdot 4 = 2$ và $4^2 = 4$ trong $\mathbb{Z}/6$, nên $S$ đóng với phép nhân. Theo môđun $3$, các phần tử $2 \equiv -1$ và $4 \equiv 1$ khả nghịch, nên @thm:lclz-universal cho $\psi(a/s) = a s^{-1} \bmod 3$. Ánh xạ này là toàn ánh, vì $\psi(a/1) = a \bmod 3$. Nếu $a s^{-1} \equiv 0 \pmod 3$ thì $3 \mid a$, nên $2a = 0$ trong $\mathbb{Z}/6$, và $a/s = 0$ vì $2 \in S$. Vậy $\psi$ là một đẳng cấu. Nó gửi $1/2$ thành $2^{-1} = 2$ và $5/4$ thành $5 \cdot 1 = 2$.
:::

::: solution exr:lclz-odd
Các số nguyên lẻ là phần bù của iđêan nguyên tố $(2)$, nên $S^{-1}\mathbb{Z} = \mathbb{Z}_{(2)}$ theo @def:lclz-at-prime. Các iđêan nguyên tố của $\mathbb{Z}$ không giao với $S$ là các iđêan nguyên tố nằm trong $(2)$, cụ thể là $(0)$ và $(2)$. Vậy các iđêan nguyên tố của $\mathbb{Z}_{(2)}$ là $(0)$ và $2\mathbb{Z}_{(2)}$.
:::

::: solution exr:lclz-nilpotent
Ta có $A_f = 0$ đúng khi $1/1 = 0/1$. Theo @eq:lclz-equivalence, điều này nghĩa là $u \cdot 1 = 0$ với một $u = f^n$ nào đó, tức là $f^n = 0$ với một $n$ nào đó.
:::

::: solution exr:lclz-residue
Theo @sec:lclz-fibres, $k(\mathfrak{p})$ là trường các thương của $\mathbb{Z}[x]/\mathfrak{p}$. Các thương là $\mathbb{Z}[x]$, $\mathbb{F}_3[x]$, $\mathbb{Z}$ và $\mathbb{F}_3$. Vậy các trường thặng dư là $\mathbb{Q}(x)$, $\mathbb{F}_3(x)$, $\mathbb{Q}$ và $\mathbb{F}_3$.
:::

::: solution exr:lclz-away-quotient
Đặt $B = A[x]/(fx - 1)$ và $\varphi : A \to B$. Lớp của $f$ là phần tử khả nghịch của $B$ với nghịch đảo $x$, nên @thm:lclz-universal cho $\psi : A_f \to B$ với $\psi(a/f^n) = a x^n$. Ánh xạ $A[x] \to A_f$ bằng $\iota$ trên $A$ và gửi $x$ thành $1/f$ triệt tiêu $fx - 1$, nên nó cho $\chi : B \to A_f$. Khi đó $\chi\psi\iota = \chi\varphi = \iota$, nên $\chi\psi$ là ánh xạ đồng nhất theo tính duy nhất trong @thm:lclz-universal. Còn $\psi\chi$ cố định các lớp của $A$ và lớp $x$, mà các lớp này sinh ra $B$, nên $\psi\chi$ cũng là ánh xạ đồng nhất.
:::

::: solution exr:lclz-z12
Viết $n = p^e m$ với $p \nmid m$, và gọi $S$ là tập các lớp nguyên tố cùng nhau với $p$. Mỗi $s \in S$ khả nghịch theo môđun $p^e$, nên @thm:lclz-universal cho $\psi(a/s) = a s^{-1} \bmod p^e$, và đây là một toàn ánh. Nếu $p^e \mid a$ thì $ma = 0$ trong $\mathbb{Z}/n$, và $m \in S$, nên $a/s = 0$. Vậy $\psi$ là đơn ánh. Với $\mathbb{Z}/12$, các iđêan nguyên tố là $(2)$ và $(3)$, với các vành địa phương $\mathbb{Z}/4$ và $\mathbb{Z}/3$.
:::

::: solution exr:lclz-radical
Nếu $a^n \in I$ thì $(a/s)^n = a^n/s^n \in S^{-1}I$. Ngược lại, giả sử $(a/s)^n = b/t$ với $b \in I$. Khi đó $u(ta^n - s^n b) = 0$ với một $u \in S$ nào đó, nên $uta^n = us^n b \in I$. Do đó $(uta)^n = (ut)^{n - 1} \cdot uta^n \in I$, nên $uta \in \operatorname{rad}(I)$. Và $a/s = uta/(uts)$ nằm trong $S^{-1}\operatorname{rad}(I)$.
:::

::: solution exr:lclz-support-qz
Tại $(0)$, địa phương hóa là $\mathbb{Q} \otimes \mathbb{Q}/\mathbb{Z} = 0$, vì $b$ triệt tiêu $a/b + \mathbb{Z}$. Tại một số nguyên tố $p$, nếu $s \notin (p)$ triệt tiêu $1/p + \mathbb{Z}$ thì $s/p \in \mathbb{Z}$ và $p \mid s$, điều này sai. Vậy $1/p + \mathbb{Z}$ khác không trong $(\mathbb{Q}/\mathbb{Z})_{(p)}$, và giá là tập các iđêan nguyên tố khác không. Các tập đóng của $\operatorname{Spec}\mathbb{Z}$ là $V(0)$, tức là toàn bộ không gian, và các tập hữu hạn $V(n)$ với $n \neq 0$. Vậy một tập con thực sự vô hạn thì không đóng. Vì $n$ không triệt tiêu $1/(2n) + \mathbb{Z}$, ta có $\operatorname{Ann}(\mathbb{Q}/\mathbb{Z}) = 0$, và $V(0) \neq \operatorname{Supp}$.
:::

::: solution exr:lclz-ann-local
Nếu $a \in \operatorname{Ann}(M)$ thì $(a/s)(m/t) = am/(st) = 0$. Ngược lại, giả sử $m_1, \dots, m_n$ sinh ra $M$ và $a/s$ triệt tiêu $S^{-1}M$. Khi đó $am_i/s = 0$, nên $u_i a m_i = 0$ với một $u_i \in S$ nào đó. Với $u = u_1 \cdots u_n$, ta có $ua \in \operatorname{Ann}(M)$, và $a/s = ua/(us) \in S^{-1}\operatorname{Ann}(M)$. Với $M = \mathbb{Q}/\mathbb{Z}$ và $S = \mathbb{Z} \setminus \{0\}$, @exr:lclz-support-qz cho $S^{-1}M = 0$. Vậy $\operatorname{Ann}(S^{-1}M) = \mathbb{Q}$, trong khi $S^{-1}\operatorname{Ann}(M) = S^{-1}0 = 0$.
:::

::: solution exr:lclz-domain-not-local
Theo @eq:prsp-spec-product, các iđêan nguyên tố là $\mathfrak{p}_1 = k \times 0$ và $\mathfrak{p}_2 = 0 \times k$. Phần bù của $\mathfrak{p}_1$ là tập các $(a, b)$ với $b \neq 0$. Nó chứa $(0, 1)$, phần tử triệt tiêu $(a, 0)$. Phép chiếu $(a, b) \mapsto b$ gửi tập này vào các phần tử khả nghịch của $k$, nên @thm:lclz-universal cho $\psi((a, b)/(c, d)) = b/d$, và đây là một toàn ánh. Nếu $b = 0$ thì $(0, 1)$ triệt tiêu $(a, b)$, nên $\psi$ là đơn ánh, và địa phương hóa là $k$. Iđêan nguyên tố $\mathfrak{p}_2$ cũng tương tự. Nhưng $(1, 0)(0, 1) = 0$, nên $k \times k$ không là miền nguyên.
:::

::: solution exr:lclz-prime-correspondence
Gọi $\mathfrak{p}$ là một iđêan nguyên tố với $\mathfrak{p} \cap S = \emptyset$. Nếu $a/s = b/t$ với $b \in \mathfrak{p}$ thì $u(at - bs) = 0$ với một $u \in S$ nào đó. Vậy $uta = usb \in \mathfrak{p}$ và $ut \notin \mathfrak{p}$, do đó $a \in \mathfrak{p}$. Vậy $\iota^{-1}(S^{-1}\mathfrak{p}) = \mathfrak{p}$, và $1 \notin S^{-1}\mathfrak{p}$. Nếu $(a/s)(b/t) \in S^{-1}\mathfrak{p}$ thì $ab \in \mathfrak{p}$ theo cùng lập luận đó, nên $a$ hoặc $b$ nằm trong $\mathfrak{p}$. Vậy $S^{-1}\mathfrak{p}$ là iđêan nguyên tố.

Ngược lại, với một iđêan nguyên tố $\mathfrak{q}$ của $S^{-1}A$, iđêan $\iota^{-1}(\mathfrak{q})$ là nguyên tố vì nó là nghịch ảnh của một iđêan nguyên tố. Nó không giao với $S$, vì mỗi $\iota(s)$ là phần tử khả nghịch và $\mathfrak{q}$ là iđêan thực sự. Và $S^{-1}\iota^{-1}(\mathfrak{q}) = \mathfrak{q}$ theo @lem:lclz-ideals. Vậy hai ánh xạ là các song ánh ngược nhau. Cả hai đều bảo toàn quan hệ bao hàm, vì phép mở rộng và phép lấy nghịch ảnh đều bảo toàn quan hệ này.
:::

::: solution exr:lclz-fitting-generators
Gọi $m_1, \dots, m_n$ là các phần tử sinh của $M$, và gọi $K \subseteq A^n$ là môđun các quan hệ của chúng. Phép địa phương hóa là khớp (A6, @prop:injf-localization-exact), nên các quan hệ của ảnh của các $m_i$ trong $M_{\mathfrak{p}}$ lập thành $K_{\mathfrak{p}}$. Mỗi cột trong $K_{\mathfrak{p}}$ là ảnh của một cột trong $K$ nhân với một phần tử khả nghịch $1/s$. Vậy các định thức con của các ma trận có cột trong $K_{\mathfrak{p}}$ và ảnh của các định thức con của các ma trận có cột trong $K$ sinh ra cùng một iđêan. Theo A6, @def:talg-fitting-ideal, ta có $\operatorname{Fitt}_j(M_{\mathfrak{p}}) = \operatorname{Fitt}_j(M)A_{\mathfrak{p}}$ với $j < n$, và cả hai đều là toàn bộ vành khi $j \ge n$. Theo @lem:lclz-ideals, $\operatorname{Fitt}_j(M)A_{\mathfrak{p}} = A_{\mathfrak{p}}$ đúng khi $\operatorname{Fitt}_j(M) \not\subseteq \mathfrak{p}$.

Vậy chỉ cần chứng minh điều sau. Với một vành địa phương $R$ có iđêan tối đại $\mathfrak{m}$ và $d = \dim M/\mathfrak{m}M$, ta có $\operatorname{Fitt}_j(M) = R$ đúng khi $j \ge d$. Theo A6, @prop:jrad-minimal-generators, $M$ có một hệ sinh $m_1, \dots, m_d$ mà các ảnh của nó lập thành một cơ sở của $M/\mathfrak{m}M$. Một quan hệ $\sum r_i m_i = 0$ rút gọn thành một quan hệ giữa các phần tử của cơ sở này, nên mọi $r_i \in \mathfrak{m}$. Khi đó mọi định thức con của một ma trận quan hệ đều nằm trong $\mathfrak{m}$, và $\operatorname{Fitt}_j(M) \subseteq \mathfrak{m}$ với $j < d$. Với $j \ge d$, ta có $\operatorname{Fitt}_j(M) = R$ theo @def:talg-fitting-ideal. Các iđêan này không phụ thuộc vào hệ sinh (A6, @thm:talg-fitting-invariant). Cuối cùng, $M$ sinh bởi $j$ phần tử đúng khi $j \ge d$, cũng theo A6, @prop:jrad-minimal-generators.
:::

::: solution exr:lclz-product-fields
1. Mỗi tọa độ là $0$ hoặc $1$, và $0^2 = 0$, $1^2 = 1$, nên $a^2 = a$. Gọi $I_n$ là iđêan gồm các dãy bằng không sau vị trí $n$. Khi đó $I_1 \subsetneq I_2 \subsetneq \cdots$, nên $A$ không là vành Noether.
2. Gọi $\mathfrak{p}$ là một iđêan nguyên tố. Với mỗi $a$, ta có $a(1 - a) = 0 \in \mathfrak{p}$, nên $a \in \mathfrak{p}$ hoặc $1 - a \in \mathfrak{p}$. Vậy mọi lớp của $A/\mathfrak{p}$ là $0$ hoặc $1$, và $A/\mathfrak{p} \cong \mathbb{F}_2$ là một trường. Do đó $\mathfrak{p}$ là iđêan tối đại. Với $a \in \mathfrak{p}$, phần tử $1 - a$ không nằm trong $\mathfrak{p}$ và triệt tiêu $a$, nên $a/1 = 0$ trong $A_{\mathfrak{p}}$. Ánh xạ $A \to A/\mathfrak{p}$ gửi $A \setminus \mathfrak{p}$ thành $1$, nên @thm:lclz-universal cho một toàn ánh $A_{\mathfrak{p}} \to \mathbb{F}_2$. Hạt nhân của nó là tập các $a/s$ với $a \in \mathfrak{p}$, tức là $0$. Vậy $A_{\mathfrak{p}} \cong \mathbb{F}_2$.
:::

::: solution exr:lclz-sqrt-5
Theo @thm:lclz-fibre, vành thớ trên $p$ là $\mathbb{F}_p[x]/(x^2 + 5)$.

1. Tại $2$, ta có $x^2 + 5 \equiv (x + 1)^2$. Thớ là một điểm, nghịch ảnh $(2, 1 + \sqrt{-5})$ của $(x + 1)$, và $x + 1$ là lũy linh.
2. Tại $3$, ta có $x^2 + 5 \equiv (x - 1)(x + 1)$, nên vành thớ là $\mathbb{F}_3 \times \mathbb{F}_3$, với hai điểm $(3, \sqrt{-5} \mp 1)$.
3. Tại $5$, ta có $x^2 + 5 \equiv x^2$. Thớ là một điểm $(5, \sqrt{-5}) = (\sqrt{-5})$, vì $5 = -(\sqrt{-5})^2$, và $x$ là lũy linh.

Vậy các thớ trên $2$ và $5$ chứa phần tử lũy linh khác không. Các phép thử của @alg:lclz-fibre-quadratic xác nhận ba trường hợp này.
:::

::: solution exr:lclz-krull
1. Mọi xích iđêan nguyên tố đều kết thúc tại một iđêan nguyên tố $\mathfrak{p}$ nào đó, nên nó có độ dài nhiều nhất là $\operatorname{ht}\mathfrak{p}$. Iđêan nguyên tố $\mathfrak{p}$ nằm trong một iđêan tối đại $\mathfrak{m}$, và một xích kết thúc tại $\mathfrak{p}$ được kéo dài thêm bởi $\mathfrak{m}$ khi $\mathfrak{p} \neq \mathfrak{m}$. Vậy $\operatorname{ht}\mathfrak{p} \le \operatorname{ht}\mathfrak{m}$, và $\dim A = \sup_{\mathfrak{m}} \operatorname{ht}\mathfrak{m} = \sup_{\mathfrak{m}} \dim A_{\mathfrak{m}}$ theo @prop:lclz-height.
2. Các phần tử của $A_{\mathfrak{m}}$ là các $g/h$ với $h(a) \neq 0$. Mỗi phần tử là một hàm trên tập mở $D(h)$, tập này chứa $a$. Vậy $A_{\mathfrak{m}}$ chỉ giữ lại những gì xảy ra gần điểm $a$, tức là Stelle. Theo phần 1, số chiều của $A$ được đọc ra từ các vành này, từng điểm một. Đây là quan điểm trong bài báo của Krull.
:::

::: solution exr:lclz-chevalley
1. Iđêan $\mathfrak{m}$ là tập các $g \in A$ với $g(P) = 0$. Vậy $h \notin \mathfrak{m}$ đúng khi $h(P) \neq 0$. Vì $A$ là miền nguyên, $A_{\mathfrak{m}}$ là vành con gồm các $g/h \in K$ với $h \notin \mathfrak{m}$, tức là vành các hàm xác định tại $P$.
2. Mỗi $A_{\mathfrak{m}}$ chứa $A$. Giả sử $f$ nằm trong mọi $A_{\mathfrak{m}}$, và gọi $J$ là iđêan gồm các $a \in A$ với $af \in A$. Với mỗi $\mathfrak{m}$, viết $f = g/h$ với $h \notin \mathfrak{m}$. Khi đó $hf = g \in A$, nên $h \in J$ và $J \not\subseteq \mathfrak{m}$. Vậy $J$ không nằm trong iđêan tối đại nào, $J = A$, và $f = 1 \cdot f \in A$. Theo định lý không điểm (Chương 6), các iđêan tối đại của $A$ là các iđêan của các điểm, nên $A$ là vành các hàm xác định tại mọi điểm.
:::

::: solution exr:lclz-compute-360
Vì $360 = 2^3 \cdot 3^2 \cdot 5$, chương trình `Locals(360)` của @alg:lclz-zn-local trả về $\mathbb{Z}/8$, $\mathbb{Z}/9$ và $\mathbb{Z}/5$. Chương trình `AtPrime` của @alg:lclz-fraction dựng các vành các thương tại $2$, $3$ và $5$, và chúng có $8$, $9$ và $5$ phần tử. Hàm `Image` gửi $a$ thành $(a \bmod 8, a \bmod 9, a \bmod 5)$, và phép thử `TestLocals` kiểm tra rằng nó là đơn ánh trên $\mathbb{Z}/360$. Cả hai phía đều có $360$ phần tử, nên ánh xạ là một song ánh, đúng như định lý phần dư Trung Hoa khẳng định. Ảnh của $100$ là $(4, 1, 0)$.
:::

::: solution exr:lclz-lean
```lean
import Mathlib

example (R : Type*) [CommRing R] (P : Ideal R) [P.IsPrime] :
    IsLocalRing (Localization.AtPrime P) := by
  infer_instance
```

Thể hiện mà `infer_instance` tìm được là `Localization.AtPrime.isLocalRing`, chính là @prop:lclz-local trong Mathlib.
:::
