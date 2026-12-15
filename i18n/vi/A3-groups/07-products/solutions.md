---
title: Lời giải
source: content/A3-groups/07-products/solutions.md
source_hash: "67e7edee"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sdp-external
1. Trong $\mathbb{Z}/4$ phần tử $2$ có cấp 2, và trong $\mathbb{Z}/6$ phần tử $3$ có cấp 2, nên $(2, 3)$ có cấp $\operatorname{lcm}(2, 2) = 2$. Cặp $((1\ 2\ 3), (1\ 2))$ có cấp $\operatorname{lcm}(3, 2) = 6$.
2. $\gcd(6, 35) = 1$, nên $\mathbb{Z}/6 \times \mathbb{Z}/35 \cong \mathbb{Z}/210$ là nhóm cyclic. $\gcd(6, 15) = 3$, nên mọi phần tử của $\mathbb{Z}/6 \times \mathbb{Z}/15$ có cấp chia hết $\operatorname{lcm}(6, 15) = 30 < 90$, và nhóm này không cyclic.
3. Ta cần $k \equiv 2 \pmod 3$ và $k \equiv 3 \pmod 4$. Các số $3, 7, 11$ đồng dư với $3$ modulo 4, và trong số đó chỉ có $11$ đồng dư với $2$ modulo 3. Vậy $k = 11$.
:::

::: answer chk:sdp-internal
1. $\langle 4 \rangle = \{0, 4, 8\}$ và $\langle 3 \rangle = \{0, 3, 6, 9\}$ chuẩn tắc, vì $\mathbb{Z}/12$ là nhóm abel. Chúng chỉ giao nhau tại $0$, nên tổng của chúng có $3 \cdot 4 = 12$ phần tử và là toàn bộ $\mathbb{Z}/12$. Tích là $\mathbb{Z}/3 \times \mathbb{Z}/4$.
2. $U(8) = \langle 3 \rangle \times \langle 5 \rangle$, vì $\langle 3 \rangle = \{1, 3\}$ và $\langle 5 \rangle = \{1, 5\}$ chỉ giao nhau tại $1$ và $3 \cdot 5 = 15 \equiv 7$. Cặp $\langle 3 \rangle$ và $\langle 7 \rangle$ cũng thỏa mãn.
3. Một nhóm cấp 4 là nhóm abel theo @cor:act-order-p-squared, và một nhóm cấp 2 là nhóm cyclic. Vậy $H \times K$ là nhóm abel, trong khi $D_4$ thì không, vì $s r s^{-1} = r^{-1} \neq r$.
:::

::: answer chk:sdp-semidirect
1. $(1, 1)(3, 1) = (1 + 2 \cdot 3, 2) = (0, 2)$ và $(3, 1)(1, 1) = (3 + 2 \cdot 1, 2) = (5, 2)$. Hai tích khác nhau, nên nhóm không abel.
2. Từ $y = 2x + 1$ ta được $x = 3(y - 1) = 3y + 2$, vì $3 \cdot 2 = 6 \equiv 1$ modulo 5. Vậy nghịch đảo là $x \mapsto 3x + 2$.
3. Ta cần $a^3 \equiv 1$ modulo 9. Vì $4^3 = 64 = 63 + 1$ và $7^3 = 343 = 342 + 1$, còn các phần tử khả nghịch khác $2, 5, 8$ có lập phương lần lượt là $8, 8, 8$ modulo 9, nên đáp số là $a \in \{1, 4, 7\}$.
:::

::: answer chk:sdp-classify
1. $3^3 = 27 \equiv 1$ và $9^3 = 729 \equiv 1$ modulo 13, nên $a \in \{1, 3, 9\}$. Vì $9 = 3^2$, các phần tử khả nghịch $3$ và $9$ cho các tích đẳng cấu với nhau. Phần tử khả nghịch $1$ cho nhóm cyclic $\mathbb{Z}/39$.
2. Với $15 = 3 \cdot 5$, $3$ không chia hết $5 - 1 = 4$, nên chỉ có một nhóm, $\mathbb{Z}/15$. Với $57 = 3 \cdot 19$, $3$ chia hết $18$, nên có hai nhóm.
3. $(1, 1)^2 = (1 + 7 \cdot 1, 0) = (0, 0)$. Vì $(0, 1)^{-1} = (0, 1)$, ta được $(0, 1)(1, 0)(0, 1) = (7, 1)(0, 1) = (7, 0)$. Vậy phép liên hợp bởi $(0, 1)$ biến $(1, 0)$ thành nghịch đảo của nó.
:::

::: answer chk:sdp-extensions
1. Nhóm con cấp 3 duy nhất trong $\mathbb{Z}/9$ là $\langle 3 \rangle$. Một phần bù sẽ là một nhóm con cấp 3 chỉ giao $\langle 3 \rangle$ tại $0$, và không có nhóm con nào như vậy.
2. Có. $V$ chuẩn tắc trong $S_4$, và $H \cong S_3$ có cấp 6. Mọi phần tử của $V$ khác $e$ đều di chuyển 4, nên $V \cap H = \{e\}$, và $|VH| = 4 \cdot 6 = 24$. Vậy $H$ là một phần bù và $S_4 \cong V \rtimes S_3$.
3. Không có trường hợp nào. Trong mỗi trường hợp, $|N| = 4$ và $[G : N] = 2$ có ước chung 2.
:::

::: answer chk:sdp-wreath
1. $|S_3 \wr S_2| = 6^2 \cdot 2 = 72$ và $|\mathbb{Z}/3 \wr S_8| = 3^8 \cdot 8! = 6561 \cdot 40320 = 264\,539\,520$.
2. Phép quay một phần tư vòng đưa $e_1 \mapsto e_2$ và $e_2 \mapsto -e_1$, với ma trận $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Phép phản xạ qua đường thẳng $y = x$ đổi chỗ $e_1$ và $e_2$, với ma trận $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
3. Với $\sigma = (1\ 2\ 3)$, @eq:sdp-shuffle cho $\varphi_\sigma(1, 1, 0) = (0, 1, 1)$, vì vị trí $\sigma(i)$ nhận thành phần ở vị trí $i$. Vậy tích là $\big((1, 0, 0) + (0, 1, 1), \ \sigma\big) = \big((1, 1, 1), (1\ 2\ 3)\big)$.
:::

## Bài tập

::: solution exr:sdp-orders
1. Theo @prop:sdp-order-lcm, $(1, 1)$ có cấp $\operatorname{lcm}(4, 6) = 12$, $(2, 3)$ có cấp $\operatorname{lcm}(2, 2) = 2$, và $(3, 2)$ có cấp $\operatorname{lcm}(4, 3) = 12$. Cấp lớn nhất là $12$, vì mọi cấp đều chia hết $\operatorname{lcm}(4, 6)$.
2. Không: mọi phần tử của $\mathbb{Z}/2 \times \mathbb{Z}/4$ có cấp nhiều nhất là 4. Có: $\gcd(4, 9) = 1$, nên $\mathbb{Z}/4 \times \mathbb{Z}/9 \cong \mathbb{Z}/36$ theo @thm:sdp-crt.
3. $((1\ 2\ 3), 1)$ có cấp $\operatorname{lcm}(3, 2) = 6$.
:::

::: solution exr:sdp-recognise
1. Có. $\langle 2 \rangle$ có cấp 5 và $\langle 5 \rangle$ có cấp 2, cả hai đều chuẩn tắc, chúng giao nhau tại $0$, và tổng của chúng có 10 phần tử. Vậy $\mathbb{Z}/10 \cong \mathbb{Z}/5 \times \mathbb{Z}/2$.
2. Không. $K = \{0, 4\} \subseteq H$, nên $H \cap K = K$, và $H + K = H \neq G$.
3. Không. $H \cap K = \{e\}$ và $HK = S_3$, nhưng $K$ không chuẩn tắc: $(1\ 3)(1\ 2)(1\ 3) = (2\ 3) \notin K$.
4. Có. $V_4$ là nhóm abel, nên cả hai nhóm con đều chuẩn tắc, chúng chỉ giao nhau tại $e$, và $HK$ có 4 phần tử.
:::

::: solution exr:sdp-small-semidirect
1. $(1, 1)(2, 1) = (1 + 2 \cdot 2, 2) = (0, 2)$ và $(2, 1)(1, 1) = (2 + 2 \cdot 1, 2) = (4, 2)$.
2. $(0, 1)^k = (0, k)$, nên $(0, 1)$ có cấp 4. Với $(1, 1)$: $(1, 1)^2 = (1 + 2, 2) = (3, 2)$, $(1, 1)^3 = (3 + 4, 3) = (2, 3)$ và $(1, 1)^4 = (2 + 8, 0) = (0, 0)$. Vậy $(1, 1)$ có cấp 4.
3. $(1, 1)^{-1} = (1, 1)^3 = (2, 3)$. Để kiểm tra, $(1, 1)(2, 3) = (1 + 2 \cdot 2, 0) = (0, 0)$.
:::

::: solution exr:sdp-split-or-not
1. Chẻ ra, với phần bù $\langle 3 \rangle = \{0, 3\}$.
2. Chẻ ra, với phần bù $\langle (0, 1) \rangle$.
3. Không chẻ ra. Một phần bù sẽ có cấp 4. Các nhóm con cyclic cấp 4 được sinh bởi $(1, 0)$, $(3, 0)$, $(1, 1)$ hoặc $(3, 1)$, và bình phương của mỗi phần tử này đều là $(2, 0)$. Nhóm con cấp 4 duy nhất còn lại là $\{(0, 0), (2, 0), (0, 1), (2, 1)\}$. Tất cả các nhóm con này đều chứa $(2, 0)$.
4. Không chẻ ra. Nhóm con cấp 4 duy nhất là $\langle 2 \rangle$, và nó chứa $4$.
:::

::: solution exr:sdp-units-16
1. $U(16) = \{1, 3, 5, 7, 9, 11, 13, 15\}$. Các lũy thừa của 5 là $5, 9, 13, 1$, nên $\langle 5 \rangle$ có cấp 4, và $-1 = 15 \notin \langle 5 \rangle$. Nhóm này abel, nên cả hai nhóm con đều chuẩn tắc, chúng chỉ giao nhau tại $1$, và tích của chúng có $2 \cdot 4 = 8$ phần tử.
2. $U(20) \cong U(4) \times U(5) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$, vì $U(4) = \{1, 3\}$ và $U(5)$ là nhóm cyclic cấp 4, sinh bởi 2.
3. Có. $U(15) \cong U(3) \times U(5) \cong \mathbb{Z}/2 \times \mathbb{Z}/4 \cong U(16)$.
:::

::: solution exr:sdp-dihedral-product
1. $r^2$ có cấp $m$, và $H = \{r^{2i}, r^{2i} s : 0 \leq i < m\}$ có $2m$ phần tử. Nhóm con $\langle r^2 \rangle$ có chỉ số 2 trong $H$, và $s r^2 s^{-1} = r^{-2}$. Vậy $H = \langle r^2 \rangle \rtimes \langle s \rangle$ với $s$ tác động bằng phép lấy nghịch đảo, và $H \cong D_m$ theo @prop:sdp-dihedral và @thm:sdp-internal-semidirect.
2. $H$ có chỉ số 2, nên nó chuẩn tắc theo @prop:hom-index-two. Phần tử $r^m$ giao hoán với $r$, và $s r^m s^{-1} = r^{-m} = r^m$ vì $r^{2m} = e$. Vậy $K$ nằm trong tâm, do đó chuẩn tắc. Nếu $r^m = r^{2i}$, thì $2m$ chia hết $m - 2i$, một số lẻ. Vậy $r^m \notin H$ và $H \cap K = \{e\}$.
3. $|HK| = 2m \cdot 2 = |D_n|$, nên $D_n$ là tích trực tiếp trong của $H$ và $K$, và @thm:sdp-internal-direct cho $D_n \cong D_m \times \mathbb{Z}/2$. Khi $m$ chẵn, $r^m$ là một lũy thừa chẵn của $r$, nên $K \subseteq H$.
:::

::: solution exr:sdp-compute
1. Bài kiểm thử `TestTwelve` tìm được một phần tử cấp 1, một phần tử cấp 2, hai phần tử cấp 3, sáu phần tử cấp 4 và hai phần tử cấp 6. Tâm là $\{(0, 0), (0, 2)\}$, có cấp 2.
2. $\mathbb{Z}/12$ có một phần tử cấp 12. $\mathbb{Z}/6 \times \mathbb{Z}/2$ có ba phần tử cấp 2. $D_6$ có bảy phần tử cấp 2. $A_4$ có ba phần tử cấp 2 và tám phần tử cấp 3. $G$ có một phần tử cấp 2, nên nó không phải là nhóm nào trong số đó.
3. $(0, 1)^k = (0, k)$, nên $(0, 1)$ có cấp 4. Với mọi $(n, h)$, $(n, h)(0, 2) = (n, h + 2)$ và $(0, 2)(n, h) = ((-1)^2 n, h + 2) = (n, h + 2)$.
:::

::: solution exr:sdp-aut-v4
1. Một tự đẳng cấu bảo toàn cấp, nên nó biến tập ba phần tử cấp 2 thành chính nó. Nó được xác định bởi các ảnh này, nên $\operatorname{Aut}(V_4)$ nhúng vào $S_3$. Ngược lại, tích của hai phần tử khác nhau của $\{a, b, c\}$ là phần tử thứ ba. Một hoán vị $\pi$ của $\{a, b, c\}$ với $\pi(e) = e$ bảo toàn quy tắc này, nên nó là một đồng cấu. Do đó $\operatorname{Aut}(V_4) \cong S_3$.
2. Theo @chk:sdp-extensions, $S_4 \cong V \rtimes_\varphi H$ với $H$ là nhóm con ổn định của 4, tác động bằng phép liên hợp. Nếu $h \in H$ giao hoán với $(1\ 2)(3\ 4)$, thì $(h(1)\ h(2))(h(3)\ 4) = (1\ 2)(3\ 4)$, nên $h(3) = 3$. Tương tự, $h$ giữ cố định 2 và 1, nên $h = e$. Do đó $H \to \operatorname{Aut}(V)$ là đơn ánh, và nó là toàn ánh vì cả hai nhóm đều có cấp 6.
:::

::: solution exr:sdp-wreath-action
1. Phần tử đơn vị $(e, e)$ giữ cố định mọi điểm. Với hai phần tử,
$$ (g, \sigma) \cdot \big((g', \tau) \cdot (i, x)\big) = (g, \sigma) \cdot (\tau(i), g'_{\tau(i)} x) = (\sigma\tau(i), \ g_{\sigma\tau(i)} \, g'_{\tau(i)} x) . $$
Tích $(g \, \varphi_\sigma(g'), \sigma\tau)$ có thành phần $g_{\sigma\tau(i)} \, g'_{\sigma^{-1}\sigma\tau(i)} = g_{\sigma\tau(i)} \, g'_{\tau(i)}$ tại vị trí $\sigma\tau(i)$, nên nó cho cùng một điểm.
2. Nếu $(g, \sigma)$ giữ cố định mọi điểm, thì $\sigma(i) = i$ với mọi $i$, nên $\sigma = e$, và $g_i x = x$ với mọi $x$, nên $g_i = e$ khi $G$ tác động trung thành.
3. $\mathbb{Z}/2 = S_2$ tác động trung thành lên hai điểm, nên $\mathbb{Z}/2 \wr S_n$ tác động trung thành lên $2n$ điểm. Trong `TestHyperoctahedral`, bản sao thứ $i$ là cặp $\{e_i, -e_i\}$.
:::

::: solution exr:sdp-normal-sylow
Cho $Q$ là một $q$-nhóm con Sylow, có cấp $q^b$. Theo định lý Lagrange, $|P \cap Q|$ chia hết cả $|P|$ lẫn $q^b$, nên $P \cap Q = \{e\}$. Vì $P$ chuẩn tắc, $PQ$ là một nhóm con, có cấp $|P||Q| = |G|$ theo @prop:cos-product-formula. Vậy $Q$ là một phần bù. Với $|G| = p^a q$, ta có $G \cong P \rtimes \mathbb{Z}/q$.
:::

::: solution exr:sdp-cube-rotations
1. $-I$ giao hoán với mọi ma trận, và $\det(-I) = (-1)^3 = -1$.
2. $R$ là hạt nhân của $\det \colon B_3 \to \{\pm 1\}$, nên nó là nhóm con chuẩn tắc có chỉ số 2. Nhóm con $\{I, -I\}$ nằm trong tâm, nên nó chuẩn tắc. Nó chỉ giao $R$ tại $I$, vì $\det(-I) = -1$. Vậy $|R \{\pm I\}| = 24 \cdot 2 = 48 = |B_3|$, và @def:sdp-internal-direct được thỏa mãn.
3. Theo @thm:sdp-internal-direct, $B_3 \cong R \times \mathbb{Z}/2 \cong S_4 \times \mathbb{Z}/2$.
:::

::: solution exr:sdp-rubik-positions
1. Có: tổng các độ xoắn là $3 \equiv 0$, và không có gì khác thay đổi.
2. Có: tổng các độ lật là $12 \equiv 0$ modulo 2. Vị trí này được gọi là superflip.
3. Không: hoán vị của các khối góc là lẻ, còn hoán vị của các khối cạnh là chẵn.
4. Có: cả hai hoán vị đều lẻ, và các độ xoắn và độ lật đều bằng 0.
:::

::: solution exr:sdp-coprime-split
1. $G$ là nhóm abel, nên $(gh)^m = g^m h^m$, và $H$ đóng với phép nhân và phép lấy nghịch đảo; $K$ cũng vậy. Nếu $g \in H \cap K$, cấp của $g$ chia hết $\gcd(m, n) = 1$, nên $g = e$.
2. $g = g^{um + vn} = g^{um} g^{vn}$. Vì $(g^{um})^n = (g^{mn})^u = e$ và $(g^{vn})^m = e$ theo @prop:grp-order-divides, ta có $g^{um} \in K$ và $g^{vn} \in H$.
3. Nếu một số nguyên tố $p$ chia hết $|H|$, định lý Cauchy cho một phần tử $h \in H$ có cấp $p$. Khi đó $p$ chia hết $m$. Vậy $|H|$ chỉ có các ước nguyên tố của $m$, và $|K|$ chỉ có các ước nguyên tố của $n$. Vì $H \cap K = \{e\}$ và $HK = G$, ta có $|H||K| = mn$, và do đó $|H| = m$ và $|K| = n$.
:::

::: solution exr:sdp-projection
Với $n \in N$ và $h \in H$,
$$ (n, e)(e, h)(n, e)^{-1} = (n, h)(n^{-1}, e) = (n \, \varphi_h(n)^{-1}, h) . $$
Phần tử này nằm trong $\{(e, h)\}$ khi và chỉ khi $\varphi_h(n) = n$. Vậy 2 kéo theo 1. Nếu $\varphi$ tầm thường, tích được tính theo từng thành phần, và $(n, k)(e, h)(n, k)^{-1} = (e, khk^{-1})$, nên 1 kéo theo 2. Với phép chiếu, $(n_1, h_1)(n_2, h_2) = (n_1 \varphi_{h_1}(n_2), h_1 h_2)$, và ảnh $n_1 \varphi_{h_1}(n_2)$ của nó bằng $n_1 n_2$ với mọi lựa chọn khi và chỉ khi $\varphi$ tầm thường. Vậy 1 và 3 tương đương. Bản sao của $N$ luôn chuẩn tắc, hai bản sao giao nhau tại $(e, e)$, và tích của chúng là $G$. Theo @def:sdp-internal-direct, $G$ là tích trực tiếp trong của chúng khi và chỉ khi bản sao của $H$ chuẩn tắc, tức là khi $\varphi$ tầm thường.
:::

::: solution exr:sdp-eight-by-two
1. $(n, 1)(n, 1) = (n + a n, 1 + 1) = ((1 + a)n, 0)$.
2. Trong $N$ phần tử cấp 2 duy nhất là $(4, 0)$. Một phần tử $(n, 1)$ có cấp 2 khi $(1 + a)n \equiv 0$ modulo 8. Với $a = 1$ và $a = 5$ điều này có nghĩa là $2n \equiv 0$ hoặc $6n \equiv 0$, nên $n \in \{0, 4\}$. Với $a = 3$ nó có nghĩa là $4n \equiv 0$, nên $n$ chẵn. Với $a = 7$ nó đúng với cả 8 giá trị của $n$. Các số đếm là $3, 5, 3, 9$.
3. Với $a = 1$ nhóm là abel, và tâm có 16 phần tử. Cho $a \neq 1$. Khi đó $(m, 1)(1, 0) = (m + a, 1)$ và $(1, 0)(m, 1) = (1 + m, 1)$ khác nhau, nên không có $(m, 1)$ nào nằm trong tâm. Phần tử $(m, 0)$ giao hoán với $N$, và $(0, 1)(m, 0) = (am, 1)$, trong khi $(m, 0)(0, 1) = (m, 1)$. Vậy $(m, 0)$ nằm trong tâm khi $(a - 1)m \equiv 0$ modulo 8. Điều này cho 2 phần tử với $a = 3$, 4 phần tử với $a = 5$ và 2 phần tử với $a = 7$.
4. Các cặp (cấp của tâm, số phần tử cấp 2) là $(16, 3)$, $(2, 5)$, $(4, 3)$ và $(2, 9)$, tất cả đều khác nhau.
:::

::: solution exr:sdp-many-factors
Với $i \neq j$, $H_i \cap H_j$ nằm trong $H_i \cap \prod_{l \neq i} H_l = \{e\}$, nên các phần tử của $H_i$ và $H_j$ giao hoán với nhau theo @lem:sdp-commute. Do đó ánh xạ là một đồng cấu, và nó là toàn ánh vì $G = H_1 \cdots H_k$. Nếu $h_1 \cdots h_k = e$, thì $h_i^{-1} = \prod_{l \neq i} h_l$, sau khi chuyển $h_i$ lên đầu. Vậy $h_i \in H_i \cap \prod_{l \neq i} H_l$, và $h_i = e$. Hạt nhân là tầm thường. Trong $V_4 = \{e, a, b, c\}$, ba nhóm con $\langle a \rangle$, $\langle b \rangle$ và $\langle c \rangle$ đôi một giao nhau tại $e$, nhưng $\langle a \rangle \times \langle b \rangle \times \langle c \rangle$ có 8 phần tử còn $V_4$ có 4.
:::

::: solution exr:sdp-sylow-symmetric
1. Phép liên hợp đổi tên các điểm: $d a d^{-1} = (d(1)\ d(2)\ d(3)) = (4\ 5\ 6) = b$, và tương tự $d b d^{-1} = c$ và $d c d^{-1} = a$. Các 3-chu trình $a$, $b$, $c$ rời nhau, nên $N = \langle a, b, c \rangle \cong (\mathbb{Z}/3)^3$, và $d$ chuẩn hóa $N$. Các phần tử của $N$ giữ nguyên mỗi khối, trong khi $d$ và $d^2$ di chuyển các khối, nên $N \cap \langle d \rangle = \{e\}$. Phép liên hợp bởi $d$ dịch chuyển các tọa độ theo 3-chu trình của các khối, như trong @eq:sdp-shuffle. Theo @thm:sdp-internal-semidirect, $P \cong \mathbb{Z}/3 \wr \mathbb{Z}/3$.
2. $|P| = 3^3 \cdot 3 = 81$. Trong $9!$, các thừa số $3$ và $6$ mỗi số cho một thừa số 3, còn $9$ cho hai, nên $3^4$ là lũy thừa lớn nhất của 3 chia hết $9!$.
3. Áp dụng $d$ trước rồi đến $a$: $1 \mapsto 4 \mapsto 7 \mapsto 2 \mapsto 5 \mapsto 8 \mapsto 3 \mapsto 6 \mapsto 9 \mapsto 1$. Vậy $ad = (1\ 4\ 7\ 2\ 5\ 8\ 3\ 6\ 9)$.
4. Một phần tử $(t, e)$ của $N$ giao hoán với $d$ khi và chỉ khi phép xáo trộn giữ cố định $t$, tức là khi $t = (i, i, i)$; đây là các lũy thừa của $abc$. Một phần tử $(t, \sigma)$ với $\sigma \neq e$ không nằm trong tâm: $(t, \sigma)(s, e) = (t + \varphi_\sigma(s), \sigma)$ và $(s, e)(t, \sigma) = (s + t, \sigma)$ khác nhau khi $\varphi_\sigma(s) \neq s$, chẳng hạn với $s = (1, 0, 0)$.
:::

::: solution exr:sdp-order-eight
1. Nếu mọi $x$ đều có $x^2 = e$, thì $xy = (xy)^{-1} = y^{-1} x^{-1} = yx$, nên $G$ là nhóm abel. Khi đó $G$ là một không gian vectơ chiều 3 trên $\mathbb{Z}/2$, nên $G \cong (\mathbb{Z}/2)^3$.
2. $N = \langle a \rangle$ có chỉ số 2, nên nó chuẩn tắc, và $G = N \cup bN$. Phép liên hợp bởi $b$ biến $a$ thành một phần tử cấp 4 trong $N$, tức là $a$ hoặc $a^{-1}$. Vì $G/N$ có cấp 2, $b^2 \in N$. Nếu $b^2 = a^{\pm 1}$, thì $b$ có cấp 8, trường hợp đã xét. Vậy $b^2 \in \{e, a^2\}$.
3. Nếu $bab^{-1} = a$ và $b^2 = e$, thì $G = \langle a \rangle \times \langle b \rangle \cong \mathbb{Z}/4 \times \mathbb{Z}/2$. Nếu $bab^{-1} = a$ và $b^2 = a^2$, thì $G$ là nhóm abel và $(ab)^2 = a^2 b^2 = a^4 = e$, nên $ab$ là một lựa chọn mới của $b$ thuộc trường hợp thứ nhất. Nếu $bab^{-1} = a^{-1}$ và $b^2 = e$, thì $G \cong \mathbb{Z}/4 \rtimes \mathbb{Z}/2 \cong D_4$ theo @prop:sdp-dihedral. Nếu $bab^{-1} = a^{-1}$ và $b^2 = a^2$, thì $a \mapsto i$, $b \mapsto j$ cho một đẳng cấu vào $Q_8$, vì $j i j^{-1} = -i$ và $j^2 = -1 = i^2$.
:::

::: solution exr:sdp-schur-zassenhaus-abelian
1. $s_Q t_Q^{-1}$ nằm trong $N$, vì $s_Q$ và $t_Q$ nằm trong cùng một lớp kề. Vì $N$ là nhóm abel, $\prod_Q s_Q t_Q^{-1} \cdot \prod_Q t_Q u_Q^{-1} = \prod_Q s_Q u_Q^{-1}$. Tập $nS$ có phần tử $n s_Q$ trong lớp kề $n s_Q N = Q$, vì $N$ chuẩn tắc, nên $d(nS, S) = \prod_Q n = n^k$.
2. Lớp kề $gQ$ chứa $g s_Q$, nên $gS$ là một hệ đại diện. Khi đó $d(gS, gT) = \prod_Q g s_Q t_Q^{-1} g^{-1} = g \, d(S, T) \, g^{-1}$, vì phép liên hợp bởi $g$ là một tự đẳng cấu của $N$. Theo phần 1, quan hệ này là một quan hệ tương đương, và $g$ biến các hệ đại diện tương đương thành các hệ đại diện tương đương.
3. Ánh xạ $n \mapsto n^k$ là một đồng cấu của nhóm abel $N$. Nếu $n^k = e$, thì cấp của $n$ chia hết $\gcd(k, m) = 1$. Vậy nó là một song ánh của $N$. Với các hệ đại diện $S$ và $T$, $d(nS, T) = n^k d(S, T)$, và giá trị này bằng $e$ với đúng một $n$. Vậy có đúng một $n$ biến lớp của $S$ thành lớp của $T$.
4. Theo phần 3 có $|N| = m$ lớp, và $G$ tác động bắc cầu lên chúng. Nhóm con ổn định $H$ của một lớp có cấp $|G|/m = k$ theo định lý quỹ đạo-nhóm con ổn định, và $H \cap N = \{e\}$ vì $N$ tác động tự do. Vậy $|HN| = km = |G|$, và $H$ là một phần bù của $N$.
:::

::: solution exr:sdp-order-twelve
1. Bốn nhóm của @ex:sdp-order-12 khác nhau. $\mathbb{Z}/12$ là nhóm cyclic, còn $\mathbb{Z}/6 \times \mathbb{Z}/2$ là nhóm abel nhưng không cyclic. $D_6$ không abel và không có phần tử cấp 4, trong khi $\mathbb{Z}/3 \rtimes \mathbb{Z}/4$ có sáu phần tử cấp 4.
2. Theo @thm:syl-third, số 3-nhóm con Sylow là 1 hoặc 4. Nếu số đó là 4, chúng đôi một giao nhau tại $e$ và cho 8 phần tử cấp 3. Một 2-nhóm con Sylow có 4 phần tử, không phần tử nào có cấp 3, nên nó gồm đúng 4 phần tử còn lại. Vậy nó là duy nhất và chuẩn tắc; gọi nó là $V$. Một 3-nhóm con Sylow là một phần bù, nên $G \cong V \rtimes \mathbb{Z}/3$. Nếu tác động là tầm thường, $G$ sẽ là một tích trực tiếp và 3-nhóm con Sylow của nó sẽ chuẩn tắc, trái với giả thiết. Nhóm $\operatorname{Aut}(\mathbb{Z}/4) \cong U(4)$ có cấp 2, nên nó không có phần tử cấp 3. Do đó $V \cong V_4$.
3. Theo @exr:sdp-aut-v4, $\operatorname{Aut}(V_4) \cong S_3$, nhóm này có hai phần tử cấp 3, là nghịch đảo của nhau. Vậy một tác động không tầm thường gửi phần tử sinh tới một trong hai 3-chu trình, và phép lấy nghịch đảo $\alpha(h) = -h$ của $\mathbb{Z}/3$ đổi chỗ hai lựa chọn này. Theo @prop:sdp-isomorphic-twists, chúng cho các nhóm đẳng cấu với nhau. Trong $A_4$, nhóm con $V$ chuẩn tắc với phần bù $\langle (1\ 2\ 3) \rangle$, và $A_4$ không abel, nên $A_4$ là nhóm này.
:::

::: solution exr:sdp-sylow-iterated
1. $|P_k| = |P_{k-1}|^p \cdot p$. Nếu $|P_{k-1}| = p^{e}$ với $e = 1 + \dots + p^{k-2}$, thì $|P_k| = p^{pe + 1}$ và $pe + 1 = 1 + p + \dots + p^{k-1}$.
2. Trong các số $1, \dots, p^k$ có $p^{k-i}$ bội của $p^i$. Một số chia hết cho $p^j$ nhưng không chia hết cho lũy thừa cao hơn được đếm với $i = 1, \dots, j$. Vậy số mũ của $p$ trong $(p^k)!$ là $p^{k-1} + \dots + p + 1$. Theo @exr:sdp-wreath-action, $P_k$ tác động trung thành lên $p^k$ điểm, nên nó là một nhóm con của $S_{p^k}$ có cấp này.
3. Tương tự, số mũ của $p$ trong $n!$ là $\sum_{i \geq 1} \lfloor n / p^i \rfloor$, và $\lfloor n / p^i \rfloor = \sum_{j \geq i} a_j p^{j - i}$. Lấy tổng theo $i$ ta được $\sum_j a_j (1 + p + \dots + p^{j-1})$. Tích của các $P_j$ dùng $\sum_j a_j p^j = n$ điểm và có đúng cấp này.
:::
