---
title: Lời giải
source: content/A3-groups/11-free-groups/solutions.md
source_hash: "71bd1209"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pres-words
1. $a b b^{-1} a^{-1} b$ rút gọn về $a a^{-1} b$ rồi về $b$. Từ $a^{-1} b a b^{-1} b a^{-1}$ rút gọn về $a^{-1} b a a^{-1}$ rồi về $a^{-1} b$.
2. Một phép rút gọn sơ cấp của $w$ xóa một cặp $x x^{-1}$ nào đó. Cùng bước đó xóa một cặp $x x^{-1}$ khỏi $w^{-1}$, ở vị trí đối xứng. Vậy mỗi chuỗi phép rút gọn của $w$ cho một chuỗi phép rút gọn của $w^{-1}$, và các dạng rút gọn là nghịch đảo của nhau theo @thm:pres-reduced-unique.
3. Chữ cái đầu có 4 cách chọn và chữ cái thứ hai có 3 cách chọn, vì nó không được là nghịch đảo của chữ cái đầu. Vậy có 12 từ.
:::

::: answer chk:pres-free-group
1. $(a b^{-1})(b a^2) = a a^2 = a^3$, và $(a b)^{-1} = b^{-1} a^{-1}$.
2. $\varphi(a^3 b a^{-1} b) = 6 + 3 - 2 + 3 = 10 = 4$ trong $\mathbb{Z}/6$. Ánh xạ là toàn ánh, vì $\varphi(ab) = 5$ sinh ra $\mathbb{Z}/6$.
3. Một từ rút gọn có độ dài 2 trong $F_3$ có 6 cách chọn chữ cái đầu và 5 cách chọn chữ cái thứ hai, nên có 30 đỉnh như vậy.
:::

::: answer chk:pres-presentations
1. Trong $F_1 = \mathbb{Z}$, viết theo lối cộng, bao đóng chuẩn tắc của $\{4, 6\}$ là nhóm con $4\mathbb{Z} + 6\mathbb{Z} = 2\mathbb{Z}$. Vậy nhóm là $\mathbb{Z}/2\mathbb{Z}$.
2. Gửi $r \mapsto 0$ và $s \mapsto 1$ trong $\mathbb{Z}/2$. Các từ quan hệ được gửi tới $0$, $2 = 0$ và $2 = 0$, nên định lý von Dyck cho đồng cấu, và nó là toàn ánh. Khi $n$ chẵn, gửi $r \mapsto (1, 0)$ và $s \mapsto (0, 1)$. Khi đó $r^n \mapsto (n, 0) = 0$, và các từ quan hệ khác cũng được gửi tới $0$.
3. Cho $K$ được sinh bởi $x$ và $y$ với $x y = y x$. Ánh xạ $a \mapsto x$, $b \mapsto y$ gửi $a b a^{-1} b^{-1}$ tới $e$, nên định lý von Dyck cho một đồng cấu, và ảnh của nó chứa các phần tử sinh $x$ và $y$.
:::

::: answer chk:pres-todd-coxeter
1. Từ hàng 1, $b$ dẫn tới hàng 2, $a$ tới hàng 3, $b$ tới hàng 3 và $a$ tới hàng 2. Vậy $H b a b a = H b$, tức hàng 2, và $H b a$ là hàng 3.
2. Trong bảng, $1 \cdot b a b^{-1} = 6$. Ở mỗi hàng $i$, hàng $i \cdot b$ có $i$ trong cột $b^{-1}$ của nó, như điều kiện 1 của @def:pres-coset-table đòi hỏi.
3. Khi phương pháp dừng, bảng có một hàng cho mỗi lớp kề của $H$. Trên $H = \{e\}$, các lớp kề là các phần tử, và một nhóm vô hạn có vô hạn phần tử.
:::

::: answer chk:pres-nielsen-schreier
1. $5 (3 - 1) + 1 = 11$.
2. Một nhóm con có chỉ số $n$ trong $F_2$ có hạng $n + 1$. Vậy hạng 4 xảy ra ở chỉ số 3, và hạng 10 ở chỉ số 9. Đúng các hạng $m \geq 2$ xảy ra: hạng $m$ cần chỉ số $m - 1$, và $F_2$ có các nhóm con với mọi chỉ số hữu hạn (nhóm con ổn định của một điểm dưới $a \mapsto (1\ 2\ \cdots\ n)$, $b \mapsto e$ có chỉ số $n$).
3. Bây giờ $t_H = 1$, $t_{Ha} = a$ và $t_{Hab} = a b^{-1}$, vì đường đi trong cây từ $Ha$ tới $Hab$ đi ngược chiều một mũi tên $b$. Các mũi tên nằm ngoài cây cho $a \cdot a \cdot 1 = a^2$, $1 \cdot b \cdot 1 = b$, $a \cdot b \cdot (a b^{-1})^{-1} = a b^2 a^{-1}$ và $a b^{-1} \cdot a \cdot (a b^{-1})^{-1} = a b^{-1} a b a^{-1}$.
:::

::: answer chk:pres-word-problem
1. Từ $a b a^{-1} b^{-1} a b^{-1} a^{-1} b$ không có hai chữ cái kề nhau nào là nghịch đảo của nhau, nên nó là rút gọn. Nó khác rỗng, nên nó khác $1$ trong $F_2$. Trong $\mathbb{Z}^2$, tổng các số mũ của $a$ là $1 - 1 + 1 - 1 = 0$, và tổng các số mũ của $b$ cũng vậy. Vậy từ này bằng $e$ trong $\mathbb{Z}^2$.
2. Trong $S_3$, các ảnh là $(1\ 2)(2\ 3)$ và $(2\ 3)(1\ 2)$, và đây là hai 3-chu trình khác nhau. Vậy $\sigma_1 \sigma_2 \neq \sigma_2 \sigma_1$.
3. Trong $\mathbb{Z}$, cả hai đều có ảnh là 6. Trong $S_3$, ảnh của $\sigma_1 \sigma_2$ là một 3-chu trình, và lập phương của nó là $e$. Ảnh của $\sigma_1 \sigma_2 \sigma_1$ là $(1\ 3)$, và bình phương của nó là $e$. Thật ra hai bện này bằng nhau (@exr:pres-braid-center).
:::

## Bài tập

::: solution exr:pres-reduce-words
1. $b$.
2. $a^{-1} b a b^{-1} b a^{-1} b^{-1} a \to a^{-1} b a a^{-1} b^{-1} a \to a^{-1} b b^{-1} a \to a^{-1} a \to 1$.
3. $a b a^{-1} b^{-1} b a b^{-1} a^{-1} \to a b a^{-1} a b^{-1} a^{-1} \to a b b^{-1} a^{-1} \to a a^{-1} \to 1$.
4. Từ này là $u u^{-1}$ với $u = (ab)^3$, nên nó rút gọn về $1$, từ giữa ra ngoài.

Vậy các từ 2, 3 và 4 bằng $1$.
:::

::: solution exr:pres-small-orders
1. Nhóm cyclic $\mathbb{Z}/6$, có cấp 6.
2. Các phần tử sinh giao hoán và có cấp nhiều nhất là 2, nên mọi phần tử đều là $a^i b^j$ với $i, j \in \{0, 1\}$. Nhóm $\mathbb{Z}/2 \times \mathbb{Z}/2$ thỏa các hệ thức, nên định lý von Dyck cho thấy nhóm là $\mathbb{Z}/2 \times \mathbb{Z}/2$, có cấp 4.
3. Từ quan hệ $a$ làm cho $a = e$, nên nhóm là $\langle b \mid b^3 \rangle \cong \mathbb{Z}/3$, có cấp 3.
4. Từ quan hệ $b$ làm cho $b = e$, và khi đó $(ab)^2 = a^2$. Vậy nhóm là $\langle a \mid a^2 \rangle \cong \mathbb{Z}/2$, có cấp 2.
:::

::: solution exr:pres-dihedral-check
Một phép quay một góc $2\pi/5$ có cấp 5 và một phép phản xạ có cấp 2. Phần tử $s r$ đảo ngược hướng, nên nó là một phép phản xạ và $(s r)^2 = e$. Điều này cũng cho $s r s = r^{-1}$, nên $s r^2 s = (s r s)^2 = r^{-2}$. Do đó $r s r^2 s r = r \cdot r^{-2} \cdot r = e = r^0 s^0$.
:::

::: solution exr:pres-rank-count
Chỉ số 4 trong $F_2$ cho hạng $4 \cdot 1 + 1 = 5$. Chỉ số 2 trong $F_5$ cho hạng $2 \cdot 4 + 1 = 9$. Trong $F_3$, hạng là $2n + 1$, một số lẻ, nên nó không bao giờ bằng 4.
:::

::: solution exr:pres-torsion-free
Viết từ rút gọn $w \neq 1$ dưới dạng $u v u^{-1}$ với $u$ dài nhất có thể. Khi đó $v$ khác rỗng: nếu không thì $w = u u^{-1}$, là rút gọn chỉ khi $u$ rỗng, và khi đó $w = 1$. Chữ cái đầu của $v$ không phải là nghịch đảo của chữ cái cuối của nó, vì nếu không thì $u$ có thể dài thêm một chữ cái. Khi $v$ có một chữ cái, điều này đúng vì một chữ cái không phải là nghịch đảo của chính nó. Vậy $v^m$ là rút gọn với $m \geq 1$. Từ $u v^m u^{-1}$ cũng là rút gọn, vì $u v u^{-1}$ là rút gọn và $v^m$ bắt đầu và kết thúc bằng cùng các chữ cái như $v$. Nó khác rỗng, nên $w^m = u v^m u^{-1} \neq 1$. Vì $w^{-m} = (w^m)^{-1}$, không có lũy thừa khác 0 nào của $w$ bằng $1$.
:::

::: solution exr:pres-two-reflections
Gọi $G$ là nhóm được trình bày, và đặt $c = ab$. Vì $a^2 = b^2 = e$, ta có $a c a^{-1} = a a b a = b a = b^{-1} a^{-1} = c^{-1}$. Vậy $a c = c^{-1} a$, và mọi từ theo $a$ và $c$ đều viết được dưới dạng $c^m a^\epsilon$ với $0 \leq m < n$ và $\epsilon \in \{0, 1\}$, vì $c^n = e$. Các phần tử $a$ và $c$ sinh ra $G$, vì $b = a c$. Vậy $|G| \leq 2n$.

Trong $D_n$, các phần tử $s$ và $s r$ là các phép phản xạ, nên chúng có cấp 2. Tích của chúng $s \cdot s r = r$ có cấp $n$. Vậy $a \mapsto s$, $b \mapsto s r$ tôn trọng các hệ thức, và ảnh của nó chứa $s$ và $r$, nên nó là toàn bộ $D_n$. Theo định lý von Dyck, $|G| \geq 2n$. Do đó ánh xạ là một đẳng cấu. Với $n = 2$, $D_2$ là nhóm $\mathbb{Z}/2 \times \mathbb{Z}/2$ của @exr:pres-small-orders.
:::

::: solution exr:pres-quaternion
Gọi $G$ là nhóm được trình bày. Hệ thức $j i j^{-1} = i^{-1}$ cho $j i = i^{-1} j$, và cũng cho $j i^{-1} = i j$ sau khi bạn lấy nghịch đảo hai vế của $j i^{-1} j^{-1} = i$. Vậy bạn có thể chuyển mọi $j^{\pm 1}$ sang bên phải, và mọi phần tử đều là $i^m j^n$ với $m, n \in \mathbb{Z}$. Vì $j^2 = i^2$ và $i^4 = e$, bạn có thể lấy $0 \leq n < 2$ và $0 \leq m < 4$. Vậy $|G| \leq 8$.

Trong $Q_8$ ta có $i^4 = 1$ và $i^2 = -1 = j^2$. Ngoài ra $j i = -k$ và $j^{-1} = -j$, nên $j i j^{-1} = k j = -i = i^{-1}$. Các phần tử $i$ và $j$ sinh ra $Q_8$, vì $k = i j$. Theo định lý von Dyck, $|G| \geq 8$, và $G \cong Q_8$.
:::

::: solution exr:pres-abelianize-free
Gọi $x_1, \dots, x_n$ là các phần tử sinh tự do và $e_1, \dots, e_n$ là cơ sở chính tắc của $\mathbb{Z}^n$. Tính chất phổ dụng cho $\varphi : F_n \to \mathbb{Z}^n$ với $\varphi(x_i) = e_i$. Vì $\mathbb{Z}^n$ abel, $F_n'$ nằm trong hạt nhân, nên $\varphi$ cảm sinh $\bar\varphi : F_n / F_n' \to \mathbb{Z}^n$. Theo chiều ngược lại, $\psi(m_1, \dots, m_n) = x_1^{m_1} \cdots x_n^{m_n} F_n'$ là một đồng cấu, vì $F_n / F_n'$ abel. Khi đó $\bar\varphi \psi$ là ánh xạ đồng nhất, và $\psi \bar\varphi$ giữ cố định mỗi phần tử sinh $x_i F_n'$ của $F_n / F_n'$, nên nó cũng là ánh xạ đồng nhất.
:::

::: solution exr:pres-tc-small
Hàng 1 là $H$, và $1 \cdot a = 1$ vì $a \in H$. Định nghĩa $1 \cdot b = 2$. Từ quan hệ $b^2$ từ hàng 1 cho $2 \cdot b = 1$. Từ quan hệ $abab$ từ hàng 1 đi $1 \xrightarrow{a} 1 \xrightarrow{b} 2$, và khi đó $2 \cdot a$ phải dẫn tới một hàng $j$ với $j \cdot b = 1$, nên $j = 2$ và $2 \cdot a = 2$. Bây giờ mọi từ quan hệ đều quay về hàng xuất phát từ các hàng 1 và 2, nên bảng khép lại với hai hàng:

| hàng | $a$ | $b$ |
| --- | --- | --- |
| 1 | 1 | 2 |
| 2 | 2 | 1 |

Vậy $[G : H] = 2$, và $|G| \leq 2 \cdot 3 = 6$. Trong $S_3$, các phần tử $(1\ 2\ 3)$ và $(1\ 2)$ thỏa các hệ thức, vì tích của chúng là một chuyển vị, và chúng sinh ra $S_3$. Vậy $G \cong S_3$ và $|G| = 6$.
:::

::: solution exr:pres-braid-center
Với hệ thức bện, $\sigma_2 \Delta = \sigma_2 \sigma_1 \sigma_2 \sigma_1 = \sigma_1 \sigma_2 \sigma_1 \sigma_1 = \Delta \sigma_1$, và $\sigma_1 \Delta = \sigma_1 \sigma_1 \sigma_2 \sigma_1 = \sigma_1 \sigma_2 \sigma_1 \sigma_2 = \Delta \sigma_2$. Vậy $\Delta^2 \sigma_1 = \Delta \sigma_2 \Delta = \sigma_1 \Delta^2$, và tương tự $\Delta^2 \sigma_2 = \sigma_2 \Delta^2$. Vì $\sigma_1$ và $\sigma_2$ sinh ra $B_3$, phần tử $\Delta^2$ giao hoán với mọi phần tử. Viết ra đầy đủ, $\Delta^2 = \sigma_1 \sigma_2 \sigma_1 \sigma_2 \sigma_1 \sigma_2 = (\sigma_1 \sigma_2)^3$. Ảnh của nó dưới ánh xạ tới $\mathbb{Z}$ là 6, nên $\Delta^2 \neq e$.
:::

::: solution exr:pres-compute
1. Các cấp là $4, 6, 8, 10, 12, 14, 16$, tức là $2n$. Phép trình bày này là phép trình bày của @exr:pres-two-reflections với $a$ và $b$ đổi vai trò: $a^n = e$, $b^2 = e$ và $b a b^{-1} = a^{-1}$.
2. Cấp là 168, và $\langle b \rangle$ có chỉ số 56. Nhóm này là $\mathrm{PSL}_2(\mathbb{F}_7)$, mà Chương 12 sẽ gặp lại.
3. Hàm dừng với lỗi báo rằng cần quá nhiều hàng. Nhóm là vô hạn. Với $\omega = e^{2\pi i/3}$, các ánh xạ $z \mapsto \omega z$ và $z \mapsto \omega z + 1$ của mặt phẳng có cấp 3, và tích của chúng cũng vậy, vì nó có dạng $z \mapsto \omega^2 z + c$. Vậy chúng thỏa các hệ thức, và chúng sinh ra phép tịnh tiến $z \mapsto z + 1$, có cấp vô hạn.
:::

::: solution exr:pres-universal-unique
Tính chất phổ dụng của $F(S)$, áp dụng cho $\iota$, cho một đồng cấu $\varphi : F(S) \to G$ với $\varphi(x) = \iota(x)$ với $x \in S$. Tính chất của $G$, áp dụng cho phép nhúng $S$ vào $F(S)$, cho $\psi : G \to F(S)$ với $\psi(\iota(x)) = x$. Đồng cấu $\psi \varphi : F(S) \to F(S)$ giữ cố định mỗi $x \in S$. Ánh xạ đồng nhất cũng vậy, và theo tính duy nhất trong @thm:pres-universal, $\psi \varphi$ là ánh xạ đồng nhất. Tương tự, $\varphi \psi \circ \iota = \iota$, và tính duy nhất trong tính chất của $G$ cho $\varphi \psi = \mathrm{id}_G$. Vậy $\varphi$ là một đẳng cấu.
:::

::: solution exr:pres-rank-abelianize
Một đẳng cấu $\theta : F(S) \to F(T)$ biến hoán tử thành hoán tử, nên $\theta(F(S)') = F(T)'$, và $\theta$ cảm sinh một đẳng cấu $F(S) / F(S)' \to F(T) / F(T)'$. Theo @exr:pres-abelianize-free, các nhóm này là $\mathbb{Z}^{|S|}$ và $\mathbb{Z}^{|T|}$. Theo @thm:fab-rank-invariant, $|S| = |T|$.
:::

::: solution exr:pres-index-two
Một nhóm con có chỉ số 2 là chuẩn tắc, và nó là hạt nhân của đồng cấu toàn ánh lên nhóm thương $\mathbb{Z}/2$. Một đồng cấu $F_2 \to \mathbb{Z}/2$ được xác định bởi ảnh của $a$ và $b$, và ba trong bốn cách chọn là toàn ánh. Vậy có đúng ba nhóm con có chỉ số 2.

1. Hạt nhân của $a \mapsto 1$, $b \mapsto 0$. Đồ thị Schreier có các đỉnh $H$ và $Ha$, hai mũi tên $a$ giữa chúng, và một khuyên $b$ tại mỗi đỉnh. Với cây $H \xrightarrow{a} Ha$, cơ sở là $a^2$, $b$, $a b a^{-1}$.
2. Hạt nhân của $a \mapsto 0$, $b \mapsto 1$. Tương tự, cơ sở là $b^2$, $a$, $b a b^{-1}$.
3. Hạt nhân của $a \mapsto 1$, $b \mapsto 1$, tức các từ có độ dài chẵn. Các đỉnh là $H$ và $Ha = Hb$, và mỗi nhãn cho một mũi tên theo mỗi chiều. Với cây $H \xrightarrow{a} Ha$, cơ sở là $a^2$, $b a^{-1}$, $a b$.

Mỗi nhóm con có hạng 3, như @eq:pres-schreier-rank cho với $n = 2$ và $k = 2$.
:::

::: solution exr:pres-commutator-infinite
1. Gọi $\varphi$ là ánh xạ tới $\mathbb{Z}^2$. Vì $\mathbb{Z}^2$ abel, $F_2' \subseteq \ker \varphi$. Theo @exr:pres-abelianize-free, ánh xạ cảm sinh $F_2 / F_2' \to \mathbb{Z}^2$ là một đẳng cấu, nên $\ker \varphi = F_2'$.
2. Các lớp kề $N g$ tương ứng với các điểm $\varphi(g) \in \mathbb{Z}^2$, theo định lý đẳng cấu thứ nhất. Mũi tên $a$ đi từ $N g$ tới $N g a$, tức là từ $(i, j)$ tới $(i + 1, j)$, và mũi tên $b$ đi từ $(i, j)$ tới $(i, j + 1)$. Đây là lưới của @fig:pres-z2-cells.
3. Lấy làm cây đường nằm ngang $j = 0$ và mọi đường thẳng đứng. Nó nối mọi đỉnh và không có chu trình. Chứng minh của @prop:pres-schreier-index chỉ dùng tính hữu hạn để đếm các mũi tên, nên $N$ là tự do với một cơ sở $B$ gồm các phần tử $\gamma_e$ ứng với các mũi tên $e$ nằm ngoài cây. Đó là các mũi tên nằm ngang với $j \neq 0$, và có vô hạn mũi tên như vậy. Theo tính chất phổ dụng, một đồng cấu $N \to \mathbb{Z}/2$ là một ánh xạ bất kỳ $B \to \mathbb{Z}/2$, nên có vô hạn đồng cấu như vậy. Một nhóm sinh bởi $m$ phần tử có nhiều nhất $2^m$ đồng cấu tới $\mathbb{Z}/2$. Vậy $N$ không hữu hạn sinh.
:::

::: solution exr:pres-von-dyck
1. Phương pháp Todd-Coxeter trên $\langle b \rangle$ khép lại với $2$, $4$, $8$ và $20$ hàng với $n = 2, 3, 4, 5$. Vì $b^3 = e$, các cấp nhiều nhất là $6$, $12$, $24$ và $60$. Với các cận dưới, dùng định lý von Dyck với các phần tử sau:
   - $S_3$: $a = (1\ 2)$ và $b = (1\ 2\ 3)$, có tích là một chuyển vị.
   - $A_4$: $a = (1\ 2)(3\ 4)$ và $b = (1\ 2\ 3)$, có tích cấp 3.
   - $S_4$: $a = (1\ 2)$ và $b = (2\ 3\ 4)$, có tích là một 4-chu trình. Chúng sinh ra một nhóm con chứa các phần tử cấp 3 và cấp 4 và một hoán vị lẻ, nên nó là $S_4$.
   - $A_5$: $a = (1\ 2)(3\ 4)$ và $b = (1\ 3\ 5)$, có tích là một 5-chu trình. Chúng sinh ra một nhóm con của $A_5$ có cấp chia hết cho 2, 3 và 5. Một nhóm con cấp 30 sẽ có chỉ số 2 và là chuẩn tắc, mà $A_5$ là đơn, nên nhóm con đó là $A_5$.
2. Các ánh xạ $\alpha$ và $\beta$ là các song ánh của $\mathbb{C}$ với $\alpha^2 = \beta^3 = \mathrm{id}$. Các tích của chúng theo cả hai thứ tự đều có dạng $z \mapsto c - \omega z$, và $-\omega$ là một căn nguyên thủy bậc sáu của đơn vị. Một ánh xạ $z \mapsto \mu z + c$ với $\mu \neq 1$ giữ cố định điểm $z_0 = c/(1 - \mu)$ và tác động như $z - z_0 \mapsto \mu (z - z_0)$, nên cấp của nó là cấp của $\mu$, ở đây là 6. Vậy $a \mapsto \alpha$, $b \mapsto \beta$ tôn trọng các hệ thức của $G_6$. Ảnh chứa $\beta \alpha \beta^{-1} : z \mapsto \omega - z$, và do đó chứa $\alpha \circ \beta \alpha \beta^{-1} : z \mapsto z + 1 - \omega$. Phép tịnh tiến này có cấp vô hạn, nên $G_6$ vô hạn. Dùng ba màu để tô các đỉnh $\mathbb{Z}[\omega]$ của cách lát mặt phẳng bằng các tam giác đều, sao cho các đỉnh kề nhau có màu khác nhau. Khi đó $G_6$ tác động như nhóm các phép quay và phép tịnh tiến của cách lát mà giữ nguyên lớp màu của $-\omega$, tâm của $\alpha \circ \beta$. Ánh xạ $\alpha$ hoán đổi hai lớp còn lại.
:::

::: solution exr:pres-schreier-transversal
1. Đường đi trong cây từ $H$ tới $v$ không có lần quay đầu nào, nên $t_v$ là rút gọn, và đường đi của nó kết thúc ở $v$, nên $t_v$ nằm trong lớp kề $v$. Một phần đầu của đường đi kết thúc ở một đỉnh $u$ nào đó, và nó là đường đi trong cây tới $u$, vì một cây có một đường đi duy nhất không có lần quay đầu nào giữa hai đỉnh. Vậy mọi phần đầu của $t_v$ đều là $t_u$.
2. Cho $T$ là một hệ đại diện Schreier, và với $t \in T$ viết $v_t = H t$. Với $t \neq 1$, viết $t = t' x$ với chữ cái cuối $x$. Khi đó $t' \in T$, và $t$ cho mũi tên từ $v_{t'}$ tới $v_t$ với nhãn $x$, hoặc mũi tên từ $v_t$ tới $v_{t'}$ với nhãn $x^{-1}$ khi $x$ là một chữ cái nghịch đảo. $n - 1$ mũi tên này khác nhau, vì chúng dẫn tới các đỉnh $v_t$ khác nhau. Mọi đỉnh $v_t$ đều được nối với $H$ bởi chúng, bằng quy nạp theo độ dài của $t$. Một đồ thị liên thông có $n$ đỉnh và $n - 1$ mũi tên không có chu trình, nên các mũi tên tạo thành một cây khung, và đường đi của nó tới $v_t$ đọc ra $t$.
3. Chọn cây của phần 2. Phần tử $t x (\overline{tx})^{-1}$ là $\gamma_e$ với mũi tên $e$ đi ra từ $H t$ với nhãn $x$. Với một mũi tên trong cây, nó bằng $1$. Với một mũi tên ngoài cây, nó khác $1$, theo phần cuối của chứng minh của @prop:pres-schreier-index. Vậy các phần tử không tầm thường là các $\gamma_e$ ứng với các mũi tên ngoài cây, và chúng tạo thành một cơ sở của $H$.
:::

::: solution exr:pres-tc-octahedral
Việc liệt kê khép lại với 8 hàng, như hàm `Enumerate` cũng xác nhận. Vì $b^3 = e$, ta có $|H| \leq 3$ và $|G| \leq 24$. Trong $S_4$, các phần tử $(1\ 2)$ và $(2\ 3\ 4)$ thỏa các hệ thức và sinh ra $S_4$ (@exr:pres-von-dyck), nên $|G| = 24$ và $G \cong S_4$.

Nhóm các phép quay của hình lập phương hoán vị bốn đường chéo chính, và điều này cho một đẳng cấu với $S_4$. Một phép quay giữ cố định một đỉnh thì quay quanh đường chéo đi qua đỉnh đó, nên nhóm con ổn định của một đỉnh có cấp 3, và 8 đỉnh tạo thành một quỹ đạo. Trong $S_4$, mọi nhóm con cấp 3 đều là một 3-nhóm con Sylow, nên chúng đều liên hợp với nhau. Vậy $H$ tương ứng với nhóm con ổn định của một đỉnh $v$ nào đó, và ánh xạ $H g \mapsto v \cdot g$ cho tương ứng 8 lớp kề với 8 đỉnh.
:::
