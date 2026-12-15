---
title: Lời giải
source: content/A3-groups/03-homomorphisms-quotients/solutions.md
source_hash: "b4806c19"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hom-homomorphisms
1. Có, vì $2(a + b) = 2a + 2b$. Hạt nhân là $\{0\}$ và ảnh là $2\mathbb{Z}$.
2. Không. $(AB)^{\mathsf T} = B^{\mathsf T}A^{\mathsf T}$, và nói chung ma trận này khác $A^{\mathsf T}B^{\mathsf T}$. Với $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $B = A^{\mathsf T}$, ta có $(AB)^{\mathsf T} = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ nhưng $A^{\mathsf T}B^{\mathsf T} = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$.
3. Hạt nhân là $\{0, 6, 12\}$, và ảnh là toàn bộ $\mathbb{Z}/6$. Khi đó $18 = 3 \cdot 6$.
4. Theo @eq:hom-count, ảnh có cấp là ước của 6. Một toàn ánh sẽ có ảnh cấp 4, mà 4 không chia hết 6.
:::

::: answer chk:hom-automorphisms
1. $U(6) = \{1, 5\}$, nên $\operatorname{Aut}(\mathbb{Z}/6) = \{\mu_1, \mu_5\}$: ánh xạ đồng nhất và $a \mapsto -a$.
2. Thay mỗi $i$ trong $(1\ 3)$ bởi $\sigma(i)$ với $\sigma = (1\ 2\ 3\ 4)$: kết quả là $(2\ 4)$.
3. Theo phần 3 của @prop:hom-basic, cấp của $\varphi(g)$ chia hết cấp của $g$, và áp dụng điều này cho $\varphi^{-1}$ thì cấp của $g$ chia hết cấp của $\varphi(g)$.
4. $gxg^{-1} = x$ với mọi $g$ và $x$, nên mỗi $c_g$ là ánh xạ đồng nhất, và $\operatorname{Inn}(G) = \{\mathrm{id}\}$.
:::

::: answer chk:hom-normal
1. $\langle r^2 \rangle$ là tâm, nên nó là nhóm con chuẩn tắc. $\langle s \rangle$ thì không: $rsr^{-1} = r^2 s$.
2. Nó có chỉ số 2 trong $Q_8$, nên nó chuẩn tắc theo @prop:hom-index-two.
3. $gNg^{-1}$ là ảnh của $N$ qua tự đẳng cấu $c_g$, nên nó là một nhóm con có $|N|$ phần tử. Nó phải là $N$.
:::

::: answer chk:hom-quotients
1. Viết $N = \{0, 4, 8\}$. Các lớp kề $N$, $1 + N$, $2 + N$ và $3 + N$ cộng với nhau giống như $0, 1, 2, 3$ trong $\mathbb{Z}/4$: chẳng hạn $(3 + N) + (2 + N) = 5 + N = 1 + N$.
2. $k \cdot 0.75$ là số nguyên lần đầu tiên khi $k = 4$, nên cấp là 4. Với $x$ vô tỉ, $kx$ không bao giờ là số nguyên khi $k \neq 0$, nên $x + \mathbb{Z}$ có cấp vô hạn.
3. Với $N = \{1, -1\}$, $(iN)(jN) = ijN = kN$, và bình phương của mỗi lớp kề bằng $N$, vì $i^2 = j^2 = k^2 = -1$. Vậy $Q_8/N$ là nhóm bốn Klein.
:::

::: answer chk:hom-first-isomorphism
1. Ánh xạ $z \mapsto \lvert z \rvert$ là một đồng cấu toàn ánh từ $\mathbb{C}^{\times}$ lên các số thực dương, vì $\lvert zw \rvert = \lvert z \rvert \lvert w \rvert$ và $\lvert r \rvert = r$ với $r > 0$. Hạt nhân của nó là đường tròn $\{z : \lvert z \rvert = 1\}$.
2. Không. Ảnh của một nhóm abel là nhóm abel, vì $\varphi(a)\varphi(b) = \varphi(ab) = \varphi(ba) = \varphi(b)\varphi(a)$, và $S_3$ không phải là nhóm abel.
3. Hạt nhân là $\{(a, -a)\} = \langle (1, -1) \rangle$, và ánh xạ là toàn ánh. Vậy $(\mathbb{Z} \times \mathbb{Z})/\langle (1, -1) \rangle \cong \mathbb{Z}$.
:::

::: answer chk:hom-correspondence
1. Các nhóm con $d\mathbb{Z}$ với $d \mid 12$: $\mathbb{Z}$, $2\mathbb{Z}$, $3\mathbb{Z}$, $4\mathbb{Z}$, $6\mathbb{Z}$ và $12\mathbb{Z}$. Chúng tương ứng với các nhóm con $\langle d \rangle$ của $\mathbb{Z}/12$.
2. $H + N = 6\mathbb{Z} + 4\mathbb{Z} = 2\mathbb{Z}$ và $H \cap N = 12\mathbb{Z}$. Định lý cho $2\mathbb{Z}/4\mathbb{Z} \cong 6\mathbb{Z}/12\mathbb{Z}$, hai nhóm cấp 2.
3. $G/N$ có cấp nguyên tố 5, nên các nhóm con duy nhất của nó là nhóm con tầm thường và chính nó (@thm:cos-lagrange). Vậy có hai nhóm con chứa $N$: $N$ và $G$.
:::

::: answer chk:hom-abelianization
1. $[a, b] = aba^{-1}b^{-1} = aa^{-1}bb^{-1} = e$.
2. $(1\ 2\ 3)$ là hoán tử $[(1\ 2), (1\ 3)]$, và một đồng cấu vào một nhóm abel biến mọi hoán tử thành phần tử đơn vị.
3. $Q_8/Q_8'$ là nhóm bốn Klein $\{N, iN, jN, kN\}$. Theo phần 3 của @prop:hom-abelianization, các đồng cấu $Q_8 \to \mathbb{Z}/2$ tương ứng với các đồng cấu từ $V_4$. Một đồng cấu từ $V_4$ vào $\mathbb{Z}/2$ được xác định bởi ảnh của $iN$ và $jN$, và các ảnh này có thể là phần tử bất kỳ, nên có 4 đồng cấu. Các đồng cấu không tầm thường có hạt nhân là $\langle i \rangle$, $\langle j \rangle$ và $\langle k \rangle$.
:::

::: answer chk:hom-linear
1. Hạt nhân là mặt phẳng $x + y + z = 0$, và các lớp kề của nó là các mặt phẳng song song $x + y + z = c$. Theo định lý đẳng cấu thứ nhất, $\mathbb{R}^3/\ker T \cong \mathbb{R}$, với mặt phẳng $x + y + z = c$ được biến thành $c$.
2. $8/2 = 4$ phần tử. Nó là một không gian vectơ trên $\mathbb{Z}/2$, có số chiều 2.
:::

## Bài tập

::: solution exr:hom-test-maps
1. Có: $3(a + b) = 3a + 3b$.
2. Có: $\lvert xy \rvert = \lvert x \rvert \lvert y \rvert$.
3. Không: $(1 + 1)^2 = 4$, nhưng $1^2 + 1^2 = 2$.
4. Không: $(AB)^{-1} = B^{-1}A^{-1}$, và nó khác $A^{-1}B^{-1}$ khi $A$ và $B$ không giao hoán, chẳng hạn với các ma trận của @chk:hom-homomorphisms.
5. Có: 3 chia hết 6, nên $a \bmod 3$ chỉ phụ thuộc vào $a \bmod 6$, và phép rút gọn bảo toàn tổng.
6. Không: nó biến $e$ thành $(1\ 2)$, điều này vi phạm @prop:hom-basic.
:::

::: solution exr:hom-kernels-images
1. $4x \equiv 0 \pmod 6$ khi và chỉ khi $3 \mid x$, nên hạt nhân là $3\mathbb{Z}$. Ảnh là $\{0, 2, 4\}$.
2. Hạt nhân là đường tròn $\lvert z \rvert = 1$, và ảnh là tập các số thực dương.
3. Ánh xạ này là ánh xạ thương $D_4 \to D_4/\langle r \rangle$ với hai lớp kề được đặt tên là $1$ và $-1$, nên nó là một đồng cấu. Hạt nhân là $\langle r \rangle$ và ảnh là $\{1, -1\}$.
4. $3x \equiv 0 \pmod{12}$ khi và chỉ khi $4 \mid x$, nên hạt nhân là $\{0, 4, 8\}$. Ảnh là $\{0, 3, 6, 9\}$, và $12 = 3 \cdot 4$.
:::

::: solution exr:hom-normal-d4
Các nhóm con chuẩn tắc: $\{e\}$ và $D_4$; tâm $\{e, r^2\}$; và ba nhóm con cấp 4, $\langle r \rangle$, $\{e, r^2, s, r^2 s\}$ và $\{e, r^2, rs, r^3 s\}$, vì chúng có chỉ số 2. Tổng cộng là sáu. Bốn nhóm con $\langle r^k s \rangle$ cấp 2 không chuẩn tắc, vì $r(r^k s)r^{-1} = r^{k+2}s$ là một phép phản xạ khác.
:::

::: solution exr:hom-aut-z8
$U(8) = \{1, 3, 5, 7\}$, nên các tự đẳng cấu là $\mu_1, \mu_3, \mu_5, \mu_7$, và $\mu_a \mu_b = \mu_{ab}$. Vì $3^2 = 9$, $5^2 = 25$ và $7^2 = 49$ đều bằng $1$ modulo 8, mỗi $\mu_k$ bằng nghịch đảo của chính nó. Tích của hai phần tử khác nhau của $\{\mu_3, \mu_5, \mu_7\}$ là phần tử thứ ba: $3 \cdot 5 = 15 \equiv 7$, $3 \cdot 7 = 21 \equiv 5$, $5 \cdot 7 = 35 \equiv 3$. Đây là bảng của $V_4$. $\mathbb{Z}/4$ có một phần tử cấp 4 còn nhóm này thì không, nên chúng không đẳng cấu.
:::

::: solution exr:hom-center-dn
Một phần tử nằm trong tâm khi và chỉ khi nó giao hoán với các phần tử sinh $r$ và $s$. Một phép quay $r^k$ giao hoán với $r$, và $sr^k = r^{-k}s$, nên $r^k$ giao hoán với $s$ khi và chỉ khi $r^{2k} = e$, tức là khi $n \mid 2k$. Với $n$ lẻ, điều này có nghĩa là $r^k = e$. Với $n$ chẵn, nó có nghĩa là $k \equiv 0$ hoặc $k \equiv n/2 \pmod n$. Một phép phản xạ $r^k s$ không giao hoán với $r$, vì $r(r^k s)r^{-1} = r^{k+2}s \neq r^k s$ với $n \geq 3$.
:::

::: solution exr:hom-z2-mod-diagonal
Ánh xạ $(a, b) \mapsto a - b$ là một đồng cấu toàn ánh từ $\mathbb{Z} \times \mathbb{Z}$ lên $\mathbb{Z}$, với hạt nhân $\{(a, a)\} = \langle (1, 1) \rangle$. Định lý đẳng cấu thứ nhất cho ta khẳng định. Với câu hỏi thứ hai, $(a, b) \mapsto (a \bmod 2, b)$ là một đồng cấu toàn ánh lên $\mathbb{Z}/2 \times \mathbb{Z}$ với hạt nhân $\langle (2, 0) \rangle$, nên nhóm thương là $\mathbb{Z}/2 \times \mathbb{Z}$.
:::

::: solution exr:hom-center-cyclic-quotient
Đặt $Z = Z(G)$ và giả sử $gZ$ sinh ra $G/Z$. Mỗi phần tử của $G$ nằm trong một lớp kề $g^k Z$ nào đó, nên nó có dạng $g^k z$ với $z$ thuộc $Z$. Hai phần tử như vậy giao hoán với nhau: $g^k z \, g^l w = g^{k+l} zw = g^l w \, g^k z$, vì $z$ và $w$ giao hoán với mọi phần tử. Nếu $|G| = 8$ và $|Z| = 4$ thì $G/Z$ có cấp 2 và là nhóm cyclic, nên $G$ là nhóm abel và $Z = G$ có cấp 8, điều này mâu thuẫn.
:::

::: solution exr:hom-commutator-dn
Theo @ex:hom-commutators, $D_n'$ chứa $r^2$, nên nó chứa $\langle r^2 \rangle$. Ngược lại, $\langle r^2 \rangle$ là nhóm con chuẩn tắc: nó là một nhóm con của nhóm cyclic $\langle r \rangle$, và $s r^{2} s^{-1} = r^{-2}$. Trong nhóm thương, các lớp kề của $r$ và $s$ giao hoán với nhau, vì $rs = sr^{-1} = sr \cdot r^{-2}$. Chúng sinh ra nhóm thương, nên nhóm thương là nhóm abel, và $D_n' \subseteq \langle r^2 \rangle$ theo @prop:hom-abelianization. Với $n$ lẻ, $r^2$ sinh ra $\langle r \rangle$, nên $D_n/D_n'$ có cấp 2. Với $n$ chẵn, $\langle r^2 \rangle$ có cấp $n/2$, và $D_n/D_n'$ có cấp 4.
:::

::: solution exr:hom-homs-z6-z4
1. Một đồng cấu $\varphi$ được xác định bởi $x = \varphi(1)$, và $6x = \varphi(6 \cdot 1) = 0$ trong $\mathbb{Z}/4$. Vậy $x$ là $0$ hoặc $2$. Cả hai giá trị đều cho một đồng cấu, theo phần 2.
2. Một đồng cấu được xác định bởi $x = \varphi(1)$, và $x$ phải thỏa mãn $mx \equiv 0 \pmod n$. Ngược lại, một $x$ như vậy cho ánh xạ xác định tốt $a \mapsto ax$, vì $a \equiv a' \pmod m$ kéo theo $ax \equiv a'x \pmod n$. Đặt $d = \gcd(m, n)$. Khi đó $n \mid mx$ khi và chỉ khi $n/d$ chia hết $(m/d)x$, tức là khi $n/d$ chia hết $x$, vì $m/d$ và $n/d$ nguyên tố cùng nhau. Có $d$ bội của $n/d$ trong $\mathbb{Z}/n$.
:::

::: solution exr:hom-quotient-table
1. Dựng bảng bằng `cayley.Closure`, dựng nhóm con bằng `subgroups.Generated`, và gọi `quotient.Table`. Hàm này trả về 6 lớp kề, mỗi lớp kề có 4 phần tử. Bảng không đối xứng, nên $S_4/V$ không phải là nhóm abel; các phép thử của gói kiểm tra điều này.
2. Theo @ex:hom-s4-mod-v, mỗi lớp kề chứa đúng một hoán vị giữ cố định 4, và lớp kề của $\sigma$ có cấp bằng cấp của $\sigma$ trong $S_3$. Vậy các cấp là $1, 2, 2, 2, 3, 3$. Một nhóm không abel cấp 6 với các cấp này là $S_3$, và @ex:hom-s4-mod-v chứng minh điều đó.
3. $\langle r \rangle$ có chỉ số 2, nên nhóm thương có hai lớp kề, các phép quay và các phép phản xạ, với bảng của $\mathbb{Z}/2$.
:::

::: solution exr:hom-correspondence-proof
Cho $H \supseteq N$ là một nhóm con. Khi đó $\pi(H)$ là một nhóm con, vì nó là ảnh của một đồng cấu thu hẹp trên $H$ (@prop:hom-kernel-image). Cho $\bar H \le G/N$. Nếu $\pi(a)$ và $\pi(b)$ nằm trong $\bar H$ thì $\pi(ab^{-1}) = \pi(a)\pi(b)^{-1}$ cũng vậy. Vậy $\pi^{-1}(\bar H)$ là một nhóm con, và nó chứa $N = \pi^{-1}(\{N\})$.

Hai ánh xạ là nghịch đảo của nhau. Vì $\pi$ là toàn ánh, $\pi(\pi^{-1}(\bar H)) = \bar H$. Theo thứ tự ngược lại, $\pi^{-1}(\pi(H))$ là tập các $a$ với $aN = hN$ với một $h$ nào đó thuộc $H$, tức là $HN = H$, vì $N \subseteq H$. Cả hai ánh xạ đều bảo toàn quan hệ bao hàm, theo định nghĩa của chúng.

Về chỉ số, cho lớp kề $aH$ ứng với lớp kề $\pi(a)\pi(H)$ của $H/N$ trong $G/N$. Khi đó $aH = bH$ khi và chỉ khi $a^{-1}b \in H$, khi và chỉ khi $\pi(a^{-1}b) \in \pi(H)$, vì $H = \pi^{-1}(\pi(H))$. Vậy ánh xạ này xác định tốt và là đơn ánh, và nó là toàn ánh vì $\pi$ là toàn ánh.

Về tính chuẩn tắc: nếu $H$ chuẩn tắc thì $\pi(g)\pi(h)\pi(g)^{-1} = \pi(ghg^{-1}) \in \pi(H)$. Ngược lại, nếu $\pi(H)$ chuẩn tắc thì $\pi(ghg^{-1}) \in \pi(H)$, nên $ghg^{-1} \in \pi^{-1}(\pi(H)) = H$.
:::

::: solution exr:hom-second-proof
$HN$ là một nhóm con: nó chứa $e$; một tích có dạng $hn \cdot h'n' = hh' \cdot (h'^{-1}nh')n'$, nằm trong $HN$ vì $N$ chuẩn tắc; và một nghịch đảo có dạng $(hn)^{-1} = h^{-1} \cdot (hn^{-1}h^{-1})$, nằm trong $HN$. $N$ chuẩn tắc trong $HN$ vì nó chuẩn tắc trong $G$. Đặt $\psi : H \to HN/N$, $\psi(h) = hN$. Nó là một đồng cấu, chính là ánh xạ thương thu hẹp trên $H$. Nó là toàn ánh, vì $hnN = hN$. Hạt nhân của nó là $\{h \in H : h \in N\} = H \cap N$, do đó nhóm con này chuẩn tắc trong $H$. Định lý đẳng cấu thứ nhất cho $H/(H \cap N) \cong HN/N$.
:::

::: solution exr:hom-inner-center
Ánh xạ $g \mapsto c_g$ là một đồng cấu toàn ánh từ $G$ lên $\operatorname{Inn}(G)$, và hạt nhân của nó là $Z(G)$ theo @sec:hom-automorphisms. Định lý đẳng cấu thứ nhất cho $G/Z(G) \cong \operatorname{Inn}(G)$. Vậy $\operatorname{Inn}(D_4) \cong D_4/\{e, r^2\}$, tức là nhóm bốn Klein, theo @ex:hom-quotients, và $\operatorname{Inn}(S_3) \cong S_3/\{e\} \cong S_3$.
:::

::: solution exr:hom-aut-cyclic-proof
Mỗi $\mu_k$ là một đồng cấu, vì $k(a + b) = ka + kb$. Nếu $k$ là một phần tử khả nghịch với nghịch đảo $l$ thì $\mu_l$ là nghịch đảo của $\mu_k$, nên $\mu_k$ là một tự đẳng cấu. Hơn nữa $\mu_k \mu_l = \mu_{kl}$, nên $k \mapsto \mu_k$ là một đồng cấu từ $U(n)$ vào $\operatorname{Aut}(\mathbb{Z}/n)$. Nó là đơn ánh, vì $\mu_k(1) = k$. Nó là toàn ánh: cho $\varphi$ là một tự đẳng cấu và $k = \varphi(1)$. Khi đó $\varphi(a) = \varphi(a \cdot 1) = ak$ theo @prop:hom-basic, nên $\varphi = \mu_k$. Vì $\varphi$ là toàn ánh, $k$ sinh ra $\mathbb{Z}/n$, nên $\gcd(k, n) = 1$ theo @cor:cos-generators, và $k$ là một phần tử khả nghịch.
:::

::: solution exr:hom-no-onto-q8-z4
Giả sử $\varphi : Q_8 \to \mathbb{Z}/4$ là toàn ánh. Theo @eq:hom-count, hạt nhân có cấp 2. Phần tử cấp 2 duy nhất trong $Q_8$ là $-1$, nên hạt nhân là $\{1, -1\}$. Khi đó $\mathbb{Z}/4 \cong Q_8/\{1, -1\}$ theo định lý đẳng cấu thứ nhất. Nhưng bình phương của mọi phần tử của $Q_8/\{1, -1\}$ đều bằng phần tử đơn vị (@chk:hom-quotients), còn bình phương của $1$ trong $\mathbb{Z}/4$ thì không. Điều này mâu thuẫn.
:::

::: solution exr:hom-squares
Một phần tử liên hợp với một bình phương cũng là một bình phương: $gx^2g^{-1} = (gxg^{-1})^2$. Vậy phép liên hợp bởi $g$ biến các phần tử sinh của $G^2$ vào $G^2$, và $G^2$ chuẩn tắc, như trong chứng minh của @prop:hom-abelianization. Trong $G/G^2$, $(aG^2)^2 = a^2G^2 = G^2$, nên mọi phần tử đều bằng nghịch đảo của chính nó. Một nhóm mà mọi phần tử đều bằng nghịch đảo của chính nó là nhóm abel: $ab = (ab)^{-1} = b^{-1}a^{-1} = ba$. Vậy $G/G^2$ là nhóm abel, và $G' \subseteq G^2$ theo @prop:hom-abelianization.
:::

::: solution exr:hom-noether-operators
1. Nếu $x + N = x' + N$ thì $x - x' \in N$, nên $\omega x - \omega x' = \omega(x - x') \in \omega N \subseteq N$.
2. Nếu $\varphi(x) = 0$ thì $\varphi(\omega x) = \omega\varphi(x) = \omega 0 = 0$. Nếu $y = \varphi(x)$ thì $\omega y = \varphi(\omega x)$ nằm trong ảnh. Đẳng cấu $\bar\varphi$ thỏa mãn $\bar\varphi(\omega(x + K)) = \bar\varphi(\omega x + K) = \varphi(\omega x) = \omega\varphi(x)$, ở đây $K = \ker \varphi$.
3. Với các $\Omega$-nhóm con $H$ và $N$, tổng $H + N$ và giao $H \cap N$ là các $\Omega$-nhóm con, và ánh xạ $H \to (H + N)/N$ của @exr:hom-second-proof là một $\Omega$-ánh xạ. Với $K \subseteq N$, ánh xạ $M/K \to M/N$ của @thm:hom-third-isomorphism là một $\Omega$-ánh xạ. Trong mỗi trường hợp, phần 2 làm cho đẳng cấu là một $\Omega$-ánh xạ.
4. Với $\Omega$ rỗng: mọi nhóm con. Với một trường $F$ tác động lên $V$: các không gian con, và các định lý trở thành các định lý của A2, Chương 2. Với $\Omega = \{T\}$: các không gian con $W$ với $T(W) \subseteq W$, tức là các không gian con bất biến của A2, Chương 4.
:::
