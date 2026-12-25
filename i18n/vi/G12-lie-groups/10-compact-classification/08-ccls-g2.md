---
title: "Các số octonion và nhóm G2"
source: content/G12-lie-groups/10-compact-classification/08-ccls-g2.md
source_hash: "d9a7ddab"
translator: agent
reviewed_by: ""
---

Nhóm ngoại lệ nhỏ nhất có số chiều $14$. Ta có thể xây dựng nó mà không cần đại số Lie: nó là nhóm các phép đối xứng của một phép nhân trên $\mathbb{R}^8$. Các số phức là các cặp số thực, và các quaternion là các cặp số phức. Ta nhân đôi một lần nữa.

::: definition def:ccls-octonions (Các số octonion)
**Các số octonion** là không gian vectơ thực $\mathbb{O} = \mathbb{H} \times \mathbb{H}$ với tích
$$ (a, b)(c, d) = (ac - \bar db, \; da + b\bar c) . $$ {#eq:ccls-octonion-product}
Liên hợp của $x = (a, b)$ là $\bar x = (\bar a, -b)$, và chuẩn của nó là $N(x) = |a|^2 + |b|^2$.
:::

::: lean def:ccls-octonions
:::

Ta viết $a$ thay cho $(a, 0)$, và đặt $\ell = (0, 1)$. Khi đó $(a, b) = a + b\ell$, và @eq:ccls-octonion-product nói rằng với $a, b \in \mathbb{H}$ ta có
$$ a(b\ell) = (ba)\ell , \qquad (a\ell)b = (a\bar b)\ell , \qquad (a\ell)(b\ell) = -\bar ba . $$ {#eq:ccls-octonion-rules}
Cho $e_1, e_2, e_3$ là các quaternion $i, j, k$, và đặt $e_4 = \ell$, $e_5 = i\ell$, $e_6 = j\ell$, $e_7 = k\ell$. Mỗi $e_i$ có bình phương $-1$, và các đơn vị khác nhau phản giao hoán. Các tích khác nằm trong @fig:ccls-fano.

::: figure fig:ccls-fano {fig=g12-ccls-fano width=0.6}
Các tích của bảy đơn vị. Bảy đường thẳng, trong đó một đường được vẽ thành đường tròn, là các bộ ba $(1,2,3)$, $(1,4,5)$, $(1,7,6)$, $(2,4,6)$, $(2,5,7)$, $(3,4,7)$ và $(3,6,5)$. Với hai điểm $i$, $j$ nối tiếp nhau theo chiều các mũi tên, $e_ie_j$ là đơn vị thứ ba của đường thẳng. Ngược chiều các mũi tên, nó là số đối của đơn vị ấy.
:::

::: pitfall pit:ccls-not-associative (Phép nhân không có tính kết hợp)
Từ hình vẽ, $(e_1e_2)e_4 = e_3e_4 = e_7$, nhưng $e_1(e_2e_4) = e_1e_6 = -e_7$. Vậy vị trí của các dấu ngoặc là quan trọng.
:::

Một quy tắc yếu hơn vẫn còn đúng. Cho $\langle\ , \ \rangle$ là tích vô hướng thông thường trên $\mathbb{O} = \mathbb{R}^8$, nên $N(x) = \langle x, x\rangle$. Một số octonion là ảo nếu nó trực giao với $1$, tức là nếu $\bar x = -x$.

::: lemma lem:ccls-octonion-rules (Các quy tắc cho các số octonion) {lean="none: thư viện này mới chỉ phát biểu phần 1, về chuẩn và liên hợp của một tích"}
Với mọi $x, y, z \in \mathbb{O}$:

1. ta có $N(xy) = N(x)N(y)$ và $\overline{xy} = \bar y\bar x$;
2. ta có $\langle xy, z\rangle = \langle y, \bar xz\rangle$, và $\bar x(xy) = N(x)y = (yx)\bar x$;
3. nếu $x$ và $y$ là ảo và trực giao với nhau, thì $xy = -yx$ là ảo và trực giao với $x$ và $y$, và $x(yz) = -y(xz)$.
:::

::: proof
*Phần 1.* Với $x = (a, b)$ và $y = (c, d)$, các số hạng hỗn hợp trong $N(xy)$ là $-2\operatorname{Re}(ac\,\bar bd)$ và $2\operatorname{Re}(da\,c\bar b)$. Phần thực của một tích các quaternion không đổi nếu ta chuyển thừa số cuối lên đầu. Vậy hai số hạng triệt tiêu nhau, và phần còn lại là $(|a|^2 + |b|^2)(|c|^2 + |d|^2)$. Và $\bar y\bar x = (\bar c, -d)(\bar a, -b) = (\bar c\bar a - \bar bd, -b\bar c - da) = \overline{xy}$.

*Phần 2.* Nếu ta thay $x$ và $y$ trong $N(xy) = N(x)N(y)$ bằng các tổng và so sánh các số hạng hỗn hợp, ta được $\langle xy, x'y'\rangle + \langle x'y, xy'\rangle = 2\langle x, x'\rangle\langle y, y'\rangle$. Với $x' = 1$, đây là $\langle xy, y'\rangle = \langle y, (2\langle x, 1\rangle - x)y'\rangle$, và $2\langle x, 1\rangle - x = \bar x$. Với $x' = x$, ta được $\langle\bar x(xy), y'\rangle = \langle xy, xy'\rangle = N(x)\langle y, y'\rangle$ với mọi $y'$. Phương trình kia được suy ra bằng cách lấy liên hợp.

*Phần 3.* Nếu ta thay $x$ bằng $x + y$ trong $\bar x(xz) = N(x)z$, thì các số hạng hỗn hợp cho
$$ \bar x(yz) + \bar y(xz) = 2\langle x, y\rangle z . $$ {#eq:ccls-polar}
Với $x$ và $y$ ảo và trực giao với nhau, đây là $x(yz) = -y(xz)$, và $z = 1$ cho $xy = -yx$. Theo phần 2, ta có $\langle xy, 1\rangle = \langle y, \bar x\rangle = 0$ và $\langle xy, x\rangle = \langle y, N(x)\rangle = 0$, và điều tương tự đúng cho $y$ vì $xy = -yx$.
:::

## Các phép đối xứng

Một tự đẳng cấu của $\mathbb{O}$ là một song ánh tuyến tính thực $g$ với $g(xy) = g(x)g(y)$. Có bao nhiêu tự đẳng cấu? Các số octonion ảo trực chuẩn $u$, $v$, $w$ tạo thành một bộ ba cơ bản nếu $w$ cũng trực giao với $uv$. Chẳng hạn, $(e_1, e_2, e_4)$ là một bộ ba như vậy.

::: lemma lem:ccls-basic-triples (Các bộ ba cơ bản) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với mỗi bộ ba cơ bản $(u, v, w)$, có đúng một tự đẳng cấu $g$ của $\mathbb{O}$ với $g(e_1) = u$, $g(e_2) = v$ và $g(e_4) = w$.
:::

::: proof
Các tích của $e_1, e_2, e_4$ cho mọi đơn vị, nên có nhiều nhất một $g$. Cho $B$ là không gian con sinh bởi $1, u, v, uv$. Theo @lem:ccls-octonion-rules, ta có $u^2 = v^2 = (uv)^2 = -1$, $uv = -vu$, $u(uv) = -v$ và $(uv)v = -u$. Đây là các quy tắc của $i, j, k$. Vậy có một đẳng cấu $a \mapsto a'$ từ $\mathbb{H}$ đến $B$ với $i' = u$ và $j' = v$. Với $b, c \in B$, ta có $\langle bw, c\rangle = \langle w, \bar bc\rangle = 0$, nên $Bw$ trực giao với $B$. Do đó $g(a + b\ell) = a' + b'w$ là một song ánh tuyến tính. Nó bảo toàn các tích nếu @eq:ccls-octonion-rules đúng với $w$ ở vị trí của $\ell$, và với $a, b \in B$.

Trước hết, $wb = \bar bw$ với $b \in B$, vì $w$ giao hoán với $1$ và phản giao hoán với $u, v, uv$. Với quy tắc thứ nhất, cho $a$ là ảo, vì quy tắc này đúng với $a$ thực. Theo phần 3 của bổ đề, $a(bw) = a(w\bar b) = -w(a\bar b) = -(b\bar a)w = (ba)w$. Liên hợp của $bw$ là $-bw$. Vậy phép lấy liên hợp biến quy tắc thứ nhất thành $(bw)\bar a = (ba)w$, và đây là quy tắc thứ hai. Với quy tắc thứ ba, ta dùng @eq:ccls-polar với $x = -aw$, $y = w$ và $z = b$. Nó cho $(aw)(wb) = -w((aw)b) - 2\operatorname{Re}(a)b$. Theo quy tắc thứ hai, $(aw)b = (a\bar b)w = w(b\bar a)$, và $w(w(b\bar a)) = -b\bar a$. Vậy $(aw)(wb) = b(\bar a - 2\operatorname{Re}a) = -ba$. Với $\bar b$ thay cho $b$, ta được $(aw)(bw) = -\bar ba$.
:::

Vậy nhóm này lớn bằng tập các bộ ba cơ bản. Ta có thể tính số chiều của tập ấy: $u$ nằm trong một mặt cầu $S^6$, rồi $v$ nằm trong một mặt cầu $S^5$, và $w$ nằm trong một mặt cầu $S^3$. Điều này cho $6 + 5 + 3 = 14$.

::: theorem thm:ccls-g2 (Nhóm $G_2$) {lean="none: phát biểu dùng cấu trúc nhóm Lie của nhóm tự đẳng cấu của các số octonion, mà thư viện này chưa định nghĩa"}
Nhóm $\operatorname{Aut}(\mathbb{O})$ là một nhóm Lie compact, liên thông và đơn liên có số chiều $14$ với tâm tầm thường. Hệ nghiệm của nó thuộc kiểu $G_2$. Nhóm này tác động bắc cầu trên mặt cầu đơn vị $S^6$ của các số octonion ảo, và nhóm con giữ cố định một điểm của $S^6$ đẳng cấu với $SU(3)$.
:::

::: proof
Kế hoạch như sau. Ta chứng tỏ rằng nhóm này đóng trong $O(7)$, tìm nhóm con của một điểm, và đọc mọi điều khác từ mặt cầu $S^6$.

*Một nhóm con đóng của $O(7)$.* Cho $x = r + y$ với $r$ thực và $y$ ảo. Khi đó $x^2 = r^2 - N(y) + 2ry$. Vậy $x$ là ảo khi và chỉ khi $x^2$ là một số thực $\le 0$. Một tự đẳng cấu $g$ giữ cố định $1$, nên nó bảo toàn không gian các số octonion ảo, và ở đó $N(y) = -y^2$. Vậy $g$ tác động trên $\mathbb{R}^7$ bởi một ánh xạ trực giao. Các phương trình $g(xy) = g(x)g(y)$ là các điều kiện đóng. Vậy $G = \operatorname{Aut}(\mathbb{O})$ là một nhóm Lie compact (@thm:gsub-closed-subgroup). Mỗi vectơ đơn vị $u \in S^6$ thuộc một bộ ba cơ bản, nên $G$ tác động bắc cầu trên $S^6$.

*Nhóm con $G_u$ giữ cố định $u$.* Cho $E$ là không gian trực giao với $1$ và $u$, có số chiều $6$. Theo @lem:ccls-octonion-rules, ánh xạ $x \mapsto ux$ bảo toàn độ dài, biến $E$ thành chính nó, và có bình phương $-1$. Vậy $E$ là một không gian vectơ phức có số chiều $3$, trong đó $i$ tác động bởi $u$. Nó có tích trong Hermite $h(x, y) = \langle x, y\rangle + i\langle x, uy\rangle$, tuyến tính theo $x$. Một phần tử của $G_u$ bảo toàn $h$. Ta khẳng định rằng định thức của nó là $1$. Với $v, w \in E$, cho $v \times w$ là hình chiếu trực giao của $vw$ lên $E$. Khi đó $v \times w = -w \times v$, và $u(vw) = -v(uw)$ cho thấy rằng tích này phản tuyến tính theo $w$, và do đó cũng theo $v$. Vậy $\omega(z, v, w) = h(z, v \times w)$ là tuyến tính phức theo cả ba biến. Nó bằng $0$ khi $v = w$. Với $z = v$ nó cũng bằng $0$, vì $\langle v, vw\rangle = N(v)\langle 1, w\rangle = 0$ và $\langle v, u(vw)\rangle = -N(v)\langle 1, uw\rangle = 0$. Vậy $\omega$ là một dạng thay phiên bậc $3$ trên $E \cong \mathbb{C}^3$. Nó khác $0$: với một bộ ba cơ bản $(u, v, w)$, tích $vw$ nằm trong $E$, và $\omega(vw, v, w) = N(vw) = 1$. Một phần tử $g \in G_u$ bảo toàn $\omega$ và nhân nó với $\det g$. Vậy $\det g = 1$, và $G_u$ là một nhóm con của $SU(E)$.

Một cặp $v, w$ các vectơ đơn vị trong $E$ có $h(v, w) = 0$ khi và chỉ khi $(u, v, w)$ là một bộ ba cơ bản. Theo @lem:ccls-basic-triples, có đúng một phần tử của $G_u$ đưa một cặp như vậy đến một cặp khác như vậy. Điều tương tự đúng cho $SU(E)$, vì định thức xác định ảnh của vectơ thứ ba. Vì $G_u \subseteq SU(E)$, hai nhóm này bằng nhau.

*Tôpô.* Theo @prop:gsub-orbit, $G/G_u$ vi phôi với $S^6$. Vậy $\dim G = 8 + 6 = 14$. Các quỹ đạo của thành phần đơn vị của $G$ trên $S^6$ là mở, nên thành phần này cũng tác động bắc cầu. Vì $G_u$ liên thông, $G$ liên thông. Dãy khớp $\pi_1(SU(3)) \to \pi_1(G) \to \pi_1(S^6)$ của @thm:gsub-exact-sequence cho thấy rằng $\pi_1(G) = 0$.

*Các nghiệm.* Cho $T$ là một xuyến tối đại của $G_u \cong SU(3)$, với các trọng $\theta_1, \theta_2, \theta_3$ trên $E$, trong đó $\theta_1 + \theta_2 + \theta_3 = 0$. Trên $\mathbb{R}^7$, chỉ các bội của $u$ được $T$ giữ cố định. Vậy một phần tử của $G$ giao hoán với $T$ đưa $u$ đến $\pm u$. Vì $Z_G(T)$ liên thông (@thm:mtor-centralizer), nó giữ cố định $u$. Vậy $Z_G(T)$ là tâm hóa tử của $T$ trong $SU(3)$, tức là $T$, và $T$ là một xuyến tối đại của $G$. Hạng là $2$, và có $14 - 2 = 12$ nghiệm. Nhóm $G$ nửa đơn theo @cor:ccls-semisimple. Theo @thm:rsys-rank-two, hệ nghiệm duy nhất có hạng $2$ với $12$ nghiệm là $G_2$. Tâm của nhóm này tầm thường theo @prop:ccls-centers.
:::

Rất dễ viết ra các nghiệm. Sáu nghiệm là các nghiệm $\theta_j - \theta_k$ của $SU(3)$. Các nghiệm khác là các trọng của $T$ trên không gian tiếp xúc $E$ của $S^6$ tại $u$, và đó là $\pm\theta_1, \pm\theta_2, \pm\theta_3$ (@fig:ccls-g2).

::: figure fig:ccls-g2 {fig=g12-ccls-g2 width=1.0}
Bên trái: $12$ nghiệm của $G_2$. Sáu nghiệm dài là các nghiệm của nhóm con $SU(3)$ giữ cố định $u$. Sáu nghiệm ngắn là các trọng trên không gian tiếp xúc của $S^6$. Bên phải: bảy trọng $0, \pm\theta_j$ trên các số octonion ảo.
:::

Điều này chứng minh, không cần định lý Serre, rằng có một đại số Lie phức đơn thuộc kiểu $G_2$: đó là $\mathfrak{g}_{\mathbb{C}}$. Đại số Lie $\mathfrak{g}$ của $\operatorname{Aut}(\mathbb{O})$ gồm các phép suy dẫn của $\mathbb{O}$, tức là các ánh xạ tuyến tính $D$ với $D(xy) = D(x)y + xD(y)$. Các nhóm ngoại lệ khác cũng có liên hệ với các số octonion, nhưng theo một cách ít trực tiếp hơn [@baez2002].

::: check chk:ccls-g2
1. Tính $(e_2e_5)e_3$ và $e_2(e_5e_3)$.
2. Vì sao $\operatorname{Aut}(\mathbb{H}) \cong SO(3)$ liên thông? Cái gì thay cho các bộ ba cơ bản?
3. Nhóm con nào của $G_2$ giữ cố định cả $e_1$ và $e_2$?
4. Xuyến tối đại $T$ của $G_u$ giữ cố định bao nhiêu phần tử của $S^6$?
:::
