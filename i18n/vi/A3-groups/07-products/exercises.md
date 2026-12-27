---
title: Bài tập
source: content/A3-groups/07-products/exercises.md
source_hash: "2af1b7df"
translator: agent
reviewed_by: ""
---

::: exercise exr:sdp-orders {level=1}
1. Tìm cấp của $(1, 1)$, $(2, 3)$ và $(3, 2)$ trong $\mathbb{Z}/4 \times \mathbb{Z}/6$. Cấp lớn nhất của một phần tử là bao nhiêu?
2. $\mathbb{Z}/2 \times \mathbb{Z}/4$ có cyclic không? $\mathbb{Z}/4 \times \mathbb{Z}/9$ có cyclic không?
3. Tìm một phần tử cấp 6 trong $S_3 \times \mathbb{Z}/2$.
:::

::: exercise exr:sdp-recognise {level=1}
Quyết định xem $G$ có phải là tích trực tiếp trong của $H$ và $K$ hay không. Nếu không, hãy cho biết điều kiện nào của @def:sdp-internal-direct không được thỏa mãn.

1. $G = \mathbb{Z}/10$, $H = \langle 2 \rangle$, $K = \langle 5 \rangle$.
2. $G = \mathbb{Z}/8$, $H = \langle 2 \rangle$, $K = \langle 4 \rangle$.
3. $G = S_3$, $H = A_3$, $K = \langle (1\ 2) \rangle$.
4. $G = V_4$ xem như một nhóm các hoán vị của $\{1, 2, 3, 4\}$, $H = \langle (1\ 2)(3\ 4) \rangle$, $K = \langle (1\ 3)(2\ 4) \rangle$.
:::

::: exercise exr:sdp-small-semidirect {level=1}
Phần tử khả nghịch $2$ có cấp 4 trong $U(5)$, nên $\varphi_h = \mu_{2^h}$ là một tác động của $\mathbb{Z}/4$ lên $\mathbb{Z}/5$. Trong $G = \mathbb{Z}/5 \rtimes_\varphi \mathbb{Z}/4$:

1. tính $(1, 1)(2, 1)$ và $(2, 1)(1, 1)$;
2. tìm cấp của $(0, 1)$ và $(1, 1)$;
3. tìm nghịch đảo của $(1, 1)$.
:::

::: exercise exr:sdp-split-or-not {level=1}
Quyết định xem mở rộng có chẻ ra hay không, và đưa ra một phần bù khi nó chẻ ra.

1. $\mathbb{Z}/6$ trên $\langle 2 \rangle$.
2. $\mathbb{Z}/4 \times \mathbb{Z}/2$ trên $\langle (1, 0) \rangle$.
3. $\mathbb{Z}/4 \times \mathbb{Z}/2$ trên $\langle (2, 0) \rangle$.
4. $\mathbb{Z}/8$ trên $\langle 4 \rangle$.
:::

::: exercise exr:sdp-units-16 {level=2}
1. Chứng minh rằng $U(16) = \langle -1 \rangle \times \langle 5 \rangle$ là một tích trực tiếp trong, nên $U(16) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$.
2. Dùng @cor:sdp-units-crt để chứng minh rằng cũng có $U(20) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$.
3. Có phải $U(16) \cong U(15)$ không?
:::

::: exercise exr:sdp-dihedral-product {level=2}
Cho $n = 2m$ với $m \geq 3$ lẻ. Trong $D_n$, đặt $H = \langle r^2, s \rangle$ và $K = \{e, r^m\}$.

1. Chứng minh rằng $H$ có cấp $2m$ và đẳng cấu với $D_m$.
2. Chứng minh rằng $H$ và $K$ chuẩn tắc và $H \cap K = \{e\}$.
3. Suy ra $D_n \cong D_m \times \mathbb{Z}/2$. Vì sao lập luận không còn hiệu lực khi $m$ chẵn?
:::

::: exercise exr:sdp-compute {level=2 compute=true}
Dùng gói `products` để dựng $G = \mathbb{Z}/3 \rtimes \mathbb{Z}/4$, với phần tử sinh của $\mathbb{Z}/4$ tác động lên $\mathbb{Z}/3$ bởi $x \mapsto -x$. Tác động này là `Power(3, 4, 2)`.

1. Tìm số phần tử có mỗi cấp trong $G$, và cấp của tâm.
2. Dùng các số đếm này để chứng minh rằng $G$ không đẳng cấu với $\mathbb{Z}/12$, $\mathbb{Z}/6 \times \mathbb{Z}/2$, $D_6$ hay $A_4$.
3. Chứng minh bằng tay rằng $(0, 1)$ có cấp 4 và $(0, 2)$ nằm trong tâm.
:::

::: exercise exr:sdp-aut-v4 {level=2}
1. Chứng minh rằng mọi tự đẳng cấu của $V_4 = \{e, a, b, c\}$ đều hoán vị $a$, $b$ và $c$, và mọi hoán vị của $a$, $b$ và $c$ đều cho một tự đẳng cấu. Suy ra $\operatorname{Aut}(V_4) \cong S_3$.
2. Dùng @chk:sdp-extensions để chứng minh rằng $S_4 \cong V_4 \rtimes_\varphi S_3$, trong đó $\varphi$ là đẳng cấu này.
:::

::: exercise exr:sdp-wreath-action {level=2}
Cho $G$ tác động lên một tập $X$, và cho $H \leq S_n$. Với $(g, \sigma) \in G \wr H$ và một điểm $x$ trong bản sao thứ $i$ của $X$, đặt
$$ (g, \sigma) \cdot (i, x) = (\sigma(i), \ g_{\sigma(i)} \cdot x) . $$

1. Chứng minh rằng đây là một tác động của $G \wr H$ lên tập $\{1, \dots, n\} \times X$.
2. Chứng minh rằng tác động này trung thành khi tác động của $G$ lên $X$ trung thành.
3. Suy ra $\mathbb{Z}/2 \wr S_n$ nhúng được vào $S_{2n}$, và so sánh với bài kiểm thử `TestHyperoctahedral`.
:::

::: exercise exr:sdp-normal-sylow {level=2}
Cho $P$ là một $p$-nhóm con Sylow chuẩn tắc của một nhóm hữu hạn $G$, và giả sử $[G : P] = q^b$ với một số nguyên tố $q \neq p$. Chứng minh rằng mọi $q$-nhóm con Sylow của $G$ đều là một phần bù của $P$. Áp dụng điều này cho một nhóm cấp $p^a q$ trong đó $p$-nhóm con Sylow là chuẩn tắc.
:::

::: exercise exr:sdp-cube-rotations {level=2}
Gọi $R$ là nhóm con của $B_3$ gồm các ma trận có định thức 1, tức là các phép quay của hình lập phương.

1. Chứng minh rằng $-I$ nằm trong tâm của $B_3$ và $\det(-I) = -1$.
2. Chứng minh rằng $B_3$ là tích trực tiếp trong của $R$ và $\{I, -I\}$.
3. Nhóm các phép quay của hình lập phương đẳng cấu với $S_4$. Suy ra $B_3 \cong S_4 \times \mathbb{Z}/2$.
:::

::: exercise exr:sdp-rubik-positions {level=2}
Dùng kết quả $G = K$ của @sec:sdp-wreath để quyết định xem những vị trí nào của khối Rubik có thể đạt được từ khối đã giải. Trong mỗi trường hợp, mọi khối không được nhắc tới đều ở vị trí gốc và không bị xoay.

1. Một khối góc có độ xoắn $1$ và một khối góc khác có độ xoắn $2$.
2. Cả mười hai khối cạnh đều bị lật.
3. Hai khối góc đổi chỗ cho nhau.
4. Hai khối góc đổi chỗ cho nhau và hai khối cạnh đổi chỗ cho nhau.
:::

::: exercise exr:sdp-coprime-split {level=3}
Cho $G$ là một nhóm abel cấp $mn$ với $\gcd(m, n) = 1$. Đặt $H = \{g \in G : g^m = e\}$ và $K = \{g \in G : g^n = e\}$.

1. Chứng minh rằng $H$ và $K$ là các nhóm con và $H \cap K = \{e\}$.
2. Viết $1 = um + vn$ với các số nguyên $u$ và $v$. Chứng minh rằng $g = g^{um} g^{vn}$ với $g^{um} \in K$ và $g^{vn} \in H$, nên $G = HK$.
3. Dùng định lý Cauchy để chứng minh rằng $|H| = m$ và $|K| = n$.
:::

::: exercise exr:sdp-projection {level=3}
Cho $G = N \rtimes_\varphi H$. Chứng minh rằng các điều sau là tương đương.

1. Tác động $\varphi$ là tầm thường: $\varphi_h$ là ánh xạ đồng nhất với mọi $h$.
2. Nhóm con $\{(e, h) : h \in H\}$ chuẩn tắc trong $G$.
3. Ánh xạ $(n, h) \mapsto n$ là một đồng cấu từ $G$ vào $N$.

Suy ra $G$ là tích trực tiếp trong của các bản sao của $N$ và $H$ trong nó khi và chỉ khi $\varphi$ là tầm thường.
:::

::: exercise exr:sdp-eight-by-two {level=3}
Với $a \in U(8)$, đặt $G_a = \mathbb{Z}/8 \rtimes \mathbb{Z}/2$ với $(n, h)(n', h') = (n + a^h n', h + h')$.

1. Chứng minh rằng $(n, 1)^2 = ((1 + a) n, 0)$.
2. Đếm các phần tử cấp 2 trong $G_a$ với $a = 1, 3, 5, 7$.
3. Tìm tâm của $G_a$ với $a = 1, 3, 5, 7$.
4. Suy ra bốn nhóm này đôi một không đẳng cấu.
:::

::: exercise exr:sdp-many-factors {level=3}
Cho $H_1, \dots, H_k$ là các nhóm con chuẩn tắc của $G$ với $G = H_1 H_2 \cdots H_k$, và giả sử rằng với mỗi $i$
$$ H_i \cap H_1 \cdots H_{i-1} H_{i+1} \cdots H_k = \{e\} . $$
Chứng minh rằng $(h_1, \dots, h_k) \mapsto h_1 h_2 \cdots h_k$ là một đẳng cấu từ $H_1 \times \dots \times H_k$ vào $G$. Chứng minh bằng một ví dụ trong $V_4$ rằng điều kiện $H_i \cap H_j = \{e\}$ với mọi $i \neq j$ là chưa đủ.
:::

::: exercise exr:sdp-sylow-symmetric {level=3}
Trong $S_9$, đặt $a = (1\ 2\ 3)$, $b = (4\ 5\ 6)$, $c = (7\ 8\ 9)$ và $d = (1\ 4\ 7)(2\ 5\ 8)(3\ 6\ 9)$, và đặt $P = \langle a, b, c, d \rangle$.

1. Chứng minh rằng $d a d^{-1} = b$ và $d b d^{-1} = c$, và $P \cong \mathbb{Z}/3 \wr \mathbb{Z}/3$.
2. Chứng minh rằng $|P| = 81$ và $P$ là một 3-nhóm con Sylow của $S_9$.
3. Chứng minh rằng $ad$ là một 9-chu trình.
4. Chứng minh rằng tâm của $P$ là $\langle abc \rangle$, có cấp 3.
:::

::: exercise exr:sdp-order-eight {level=3}
Cho $G$ là một nhóm cấp 8. Chứng minh rằng $G$ đẳng cấu với một trong các nhóm $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$, $(\mathbb{Z}/2)^3$, $D_4$ và $Q_8$, theo các bước sau.

1. Nếu $G$ có một phần tử cấp 8, thì nó là nhóm cyclic. Nếu mọi phần tử khác $e$ đều có cấp 2, hãy chứng minh rằng $G$ là nhóm abel và $G \cong (\mathbb{Z}/2)^3$.
2. Trong trường hợp còn lại, cho $a$ có cấp 4 và cho $b \notin \langle a \rangle$. Chứng minh rằng $b a b^{-1} \in \{a, a^{-1}\}$ và $b^2 \in \{e, a^2\}$.
3. Nhận diện $G$ trong mỗi trường hợp của bốn trường hợp. Trong trường hợp $b a b^{-1} = a$ và $b^2 = a^2$, hãy thay $b$ bởi $ab$.
:::

::: exercise exr:sdp-schur-zassenhaus-abelian {level=4 source=rotman1995}
Chứng minh định lý Schur-Zassenhaus khi $N$ là nhóm abel. Cho $|N| = m$ và $[G : N] = k$ với $\gcd(m, k) = 1$. Một hệ đại diện là một tập $S$ có đúng một phần tử $s_Q$ trong mỗi lớp kề $Q$ của $N$. Với các hệ đại diện $S$ và $T$, đặt $d(S, T) = \prod_Q s_Q t_Q^{-1}$, một tích trong $N$.

1. Chứng minh rằng $d(S, T) \, d(T, U) = d(S, U)$, và $d(nS, S) = n^k$ với $n \in N$.
2. Gọi $S$ và $T$ là tương đương khi $d(S, T) = e$. Chứng minh rằng $G$ tác động lên các lớp tương đương bằng phép nhân trái, dùng $d(gS, gT) = g \, d(S, T) \, g^{-1}$.
3. Dùng $\gcd(m, k) = 1$ để chứng minh rằng $N$ tác động lên các lớp một cách tự do và bắc cầu.
4. Chứng minh rằng nhóm con ổn định của một lớp là một phần bù của $N$.
:::

::: exercise exr:sdp-order-twelve {level=4 source=dummitfoote2004}
Chứng minh rằng có đúng năm nhóm cấp 12, sai khác một đẳng cấu.

1. Nếu 3-nhóm con Sylow là chuẩn tắc, hãy dùng @ex:sdp-order-12 và chứng minh rằng bốn nhóm tìm được ở đó là khác nhau.
2. Nếu nó không chuẩn tắc, hãy chứng minh rằng có bốn 3-nhóm con Sylow, các phần tử nằm ngoài chúng tạo thành một 2-nhóm con Sylow chuẩn tắc $V$, $G \cong V \rtimes \mathbb{Z}/3$ với một tác động không tầm thường, và $V \cong V_4$.
3. Chứng minh rằng mọi tác động không tầm thường của $\mathbb{Z}/3$ lên $V_4$ đều cho các nhóm đẳng cấu với nhau, và $A_4$ là một trong số đó.
:::

::: exercise exr:sdp-sylow-iterated {level=4 source=kaloujnine1948}
Cho $p$ là một số nguyên tố. Đặt $P_1 = \langle (1\ 2\ \cdots\ p) \rangle \leq S_p$, và cho $P_k = P_{k-1} \wr \mathbb{Z}/p$ tác động lên $p$ khối, mỗi khối gồm $p^{k-1}$ điểm, như trong @exr:sdp-wreath-action.

1. Chứng minh rằng $|P_k| = p^{1 + p + \dots + p^{k-1}}$.
2. Chứng minh rằng lũy thừa lớn nhất của $p$ chia hết $(p^k)!$ là $p^{1 + p + \dots + p^{k-1}}$, và suy ra $P_k$ là một $p$-nhóm con Sylow của $S_{p^k}$.
3. Viết $n = a_0 + a_1 p + \dots + a_r p^r$ trong cơ số $p$. Chứng minh rằng tích của $a_i$ bản sao của $P_i$ với mỗi $i$, trên các tập điểm rời nhau, là một $p$-nhóm con Sylow của $S_n$. Ở đây $P_0$ là nhóm tầm thường trên một điểm.
:::
