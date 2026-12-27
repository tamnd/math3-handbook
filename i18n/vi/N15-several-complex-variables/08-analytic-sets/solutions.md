---
title: "Lời giải"
source: content/N15-several-complex-variables/08-analytic-sets/solutions.md
source_hash: "e42b05f7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:aset-opening
1. Mọi $m \ge 0$ trừ $m = 1$. Một lũy thừa chẵn là $t^{2i} = z^i$, và một lũy thừa lẻ từ $t^3$ trở đi là $t^{2i + 3} = z^iw$. Với $m = 1$, xem @eq:aset-cusp-pullback. Với $t^7$, lấy $g = z^2w$.
2. Câu trả lời là “có”. Chuỗi $\sin t - t = -\frac{t^3}{6} + \frac{t^5}{120} - \cdots$ chỉ có các lũy thừa lẻ, từ $t^3$ trở đi. Vậy $g = w \sum_{j \ge 1} \frac{(-1)^j}{(2j + 1)!} \, z^{j - 1}$ là một hàm như vậy.
:::

::: answer chk:aset-definition
1. Cho $a = (a_1, a_2)$ với $a_1 \ne 0$. Một hình cầu nhỏ quanh $a$ chứa nhiều nhất một điểm của $A$. Ở đó $A$ được cho bởi $1 = 0$, hoặc bởi $z - \frac1m = w = 0$. Tập $A \cup \{0\}$ không giải tích. Cho $f$ là một trong các phương trình của tập này ở gần $0$. Khi đó $f(z, 0)$ có các không điểm $\frac1m$, nên bằng $0$ với mọi $z$ gần $0$. Vậy tập các không điểm chung chứa một phần của trục $z$ quanh $0$, nhưng $A \cup \{0\}$ thì không.
2. Các thành phần là $w = 0$ và $z^2 = w^3$. Thành phần thứ hai là một đường cong có điểm lùi, và bất khả quy như trong @ex:aset-germs. Thành phần chính quy là $w = 0$.
:::

::: answer chk:aset-hypersurface
1. Các nhân tử là $z$ và $w$, nên iđêan là $(zw)$. Mọi điểm của hình chữ thập trừ $0$ đều chính quy.
2. Ta có $F' = \begin{pmatrix} 1 & 0 \\ w & z \end{pmatrix}$ với định thức $z$. Với $z = 0$, hạng là 1. Theo Bước 1, hạng lẽ ra phải là $0$ hoặc $2$. Không có mâu thuẫn nào, vì $F$ không đơn ánh: $F(0, w) = 0$ với mọi $w$.
:::

::: answer chk:aset-parametrization
1. Ta có $W = x^2 - y^2z$, nên $k = 2$ và $\delta = 4y^2z$. Chỉ có một điểm trên $(y, z)$ nếu $yz = 0$.
2. Với $z \ne 0$, có hai căn $w$ của $z^3$, nên có hai tờ. Với $w \ne 0$, có ba căn $z$ của $w^2$, nên có ba tờ.
:::

::: answer chk:aset-nullstellensatz
1. Mầm $\mathcal{V}(I)$ là đường thẳng $z = 0$, và $\sqrt{I} = (z)$. Không có $N$ nào như vậy: mỗi phần tử của $I$ là một bội của $z$, còn $w^N$ thì không.
2. Số $N = 1$ là đủ. Theo @thm:aset-hypersurface, iđêan của tập các không điểm là $(p)$, nên $f$ là một bội của $p$.
:::

::: answer chk:aset-dimension
1. Tập $A \cap B$ là đường thẳng $z = w = 0$, có số chiều 1. Cả $A$ và $B$ đều có số chiều 2 tại $0$, và $2 + 2 - 3 = 1$. Vậy cận này đạt được.
2. Không thể có một đường cong: theo phần 2 của @cor:aset-cut, số chiều tại mỗi không điểm chung ít nhất là $4 - 2 = 2$. Có thể có một mặt phẳng với ba hàm, chẳng hạn $z_1$, $z_2$ và $z_1 + z_2$. Hệ quả này chỉ cho một cận dưới.
:::

::: answer chk:aset-global
1. Ta có $z^3 - zw^2 = z(z - w)(z + w)$. Trong $\mathbb{C}^2$ có ba đường thẳng $z = 0$, $z = w$ và $z = -w$. Với $z \ne 0$, đường thẳng thứ nhất là rỗng. Hai đường thẳng còn lại bỏ đi điểm $0$ là các đa tạp con liên thông, và chúng không gặp nhau, nên có hai thành phần.
2. Tập $K$ compact và vô hạn, nên theo @prop:aset-compact, nó không phải là một tập giải tích. Chứng minh trực tiếp: một phương trình $f$ của $K$ ở gần một điểm $a \in K$ có các không điểm hội tụ về $a$, nên $f = 0$ ở gần $a$. Khi đó $K$ sẽ chứa một đĩa.
:::

::: answer chk:aset-chow
1. Các tọa độ trong $z'$ không có không điểm chung nào trên nón. Trên nón, $z_0 = z_2 = 0$ cho $s = t = 0$, nên có thể lấy $z' = (z_0, z_2)$. Cặp $(z_0, z_1)$ bằng $0$ với $s = 0$, và cặp $(z_1, z_2)$ bằng $0$ với $t = 0$. Với $\ell = z_1$, ta có $z_1^3 = s^3t^6 = z_0z_2^2$. Vậy $H = t^3 - z_0z_2^2$, và $V$ là tập $z_1^3 = z_0z_2^2$.
2. Tập này không đóng. Khi $z \to \infty$, các điểm $[1 : z : \frac1z] = [\frac1z : 1 : \frac{1}{z^2}]$ tiến về $[0 : 1 : 0]$, và khi $z \to 0$, chúng tiến về $[0 : 0 : 1]$. Hai điểm này là các điểm còn thiếu.
:::

::: answer chk:aset-remmert
1. Câu trả lời là “có”. Lấy $p = 0$ trong @thm:aset-remmert-stein: $\dim B = 0$, và $\dim_x A = 1 > 0$ với mọi $x \in A$.
2. Tập $A = \{\frac1m : m = 1, 2, \dots\}$ giải tích trong $\mathbb{C} \setminus \{0\}$, nhưng $\bar A = A \cup \{0\}$ không giải tích trong $\mathbb{C}$. Ở đây $B = \{0\}$ và $A$ có cùng số chiều $0$, nên không có $p$ nào với $0 \le p$ và $0 > p$.
:::

## Bài tập

::: solution exr:aset-regular-points
Cho $f$ là hiệu của hai vế. Một điểm với $f = 0$ và $f' \ne 0$ là chính quy (@prop:hsev-equations). Gọi $S$ là tập $f = 0$, $f' = 0$. Nếu mầm của $f$ tại $a \in S$ không có nhân tử bội, thì $a$ là điểm kỳ dị theo @thm:aset-hypersurface. Nếu $p^2$ chia hết $f$ ở gần $a$ với $p(a) = 0$, thì $f'$ bằng $0$ trên $\{p = 0\}$, và $S$ có số chiều $n - 1$ tại $a$. Trong năm ví dụ này, $S$ nhỏ hơn thế. Vậy $S$ là tập các điểm kỳ dị.

1. Đạo hàm $f' = (2z, 2w)$ chỉ bằng $0$ tại $0$, và $0 \notin A$. Không có điểm kỳ dị nào.
2. Ta có $f' = (2zw - w^2, z^2 - 2zw)$. Trên mỗi đường thẳng trong ba đường thẳng, đạo hàm này chỉ bằng $0$ tại $0$. Vậy $0$ là điểm kỳ dị.
3. Ta có $f' = (2z, -5w^4)$. Điểm kỳ dị là $0$.
4. Đạo hàm $f' = (yz, xz, xy)$ bằng $0$ nếu hai trong các tọa độ bằng $0$. Các điểm kỳ dị là các điểm của ba trục, và $1 < 2$.
5. Ta có $f' = (y, x, -3z^2)$. Điểm kỳ dị là $0$.
:::

::: solution exr:aset-dimension-point
Tập $A$ là hợp của $H = \{z = 0\}$, có số chiều 3, và $L = \{w = v = 0\}$, có số chiều 2. Cả hai đều là không gian tuyến tính, nên bất khả quy, và không tập nào chứa tập kia. Với $x \in H$, số chiều là 3, kể cả đối với các điểm thuộc $L$. Đối với các điểm của $L$ với $z \ne 0$, số chiều là 2. Hai tập gặp nhau trên trục $u$, tức là $z = w = v = 0$. Tại các điểm đó, mầm có hai thành phần, nên các điểm đó là kỳ dị. Mọi điểm khác đều chính quy. Hai phương trình trong $\mathbb{C}^4$ để lại số chiều ít nhất là 2, và cận này đạt được tại các điểm của $L$ với $z \ne 0$.
:::

::: solution exr:aset-three-lines
Ta có $z^2w - w^3 = w(z - w)(z + w)$. Vậy $A$ là hợp của các đường thẳng $w = 0$, $w = z$ và $w = -z$. Các điểm chính quy là các điểm khác $0$. Chúng tạo thành ba phần liên thông, là các đường thẳng bỏ đi điểm $0$. Theo @thm:aset-global-components, các bao đóng là các thành phần, nên $A$ có ba thành phần. Mầm tại $0$ có cùng ba thành phần đó. Mầm tại $(1, 1)$ là đường thẳng $w = z$, và bất khả quy. Trong $\mathbb{C}^2 \setminus \{0\}$, các thành phần là ba đường thẳng bỏ đi điểm $0$.
:::

::: solution exr:aset-conjugate
Câu trả lời là “không”. Cho $f = \sum f_{jk}z^jw^k$ bằng $0$ trên tập này ở gần $0$. Với $z = re^{i\theta}$, ta được
$$ 0 = f(z, \bar z) = \sum_m r^m \sum_{j + k = m} f_{jk} e^{i(j - k)\theta} \text{ với } r \text{ nhỏ và mọi } \theta . $$
Vậy với mỗi $m$, tổng bên trong bằng $0$ với mọi $\theta$. Các số $j - k = 2j - m$ khác nhau đối với các số hạng có $j + k = m$, nên mọi $f_{jk}$ đều bằng $0$. Chỉ có $f = 0$ bằng $0$ trên tập này ở gần $0$. Nếu tập này giải tích, thì nó sẽ chứa một lân cận của $0$, nhưng điều đó không đúng.
:::

::: solution exr:aset-axis-ideal
Theo @eq:aset-regular-ideal, $\mathcal{I}(Z_0) = (w, v)$. Iđêan thứ nhất bằng iđêan này, vì $w = (w + zv) - z \cdot v$. Iđêan thứ hai có tập không điểm $w = 0$, $zv = 0$. Đây là hợp của trục $z$ và trục $v$, nên không phải là $Z_0$. Iđêan thứ ba có tập không điểm $Z_0$, nhưng không chứa $w$. Căn của iđêan này là $(w, v)$.
:::

::: solution exr:aset-intersection
1. Ở gần một điểm, giả sử $A_1$ được cho bởi các $f_i$ và $A_2$ được cho bởi các $g_j$. Các tích $f_ig_j$ cho $A_1 \cup A_2$, và phép quy nạp cho mọi hợp hữu hạn. Tập $\{\frac1m : m \ge 1\} \cup \{0\}$ trong $\mathbb{C}$ là đóng, và là một hợp các điểm. Tập này không giải tích, vì một hàm có các không điểm này bằng $0$ ở gần $0$.

2. Cho $a \in \Omega$. Với một tập hữu hạn $F \subseteq J$, đặt $A_F = \bigcap_{j \in F} A_j$. Tập này giải tích. Vành $\mathcal{O}_{n, a}$ là Noether, nên họ các iđêan $\mathcal{I}((A_F)_a)$ có một phần tử tối đại. Giả sử phần tử này ứng với $F$, và đặt $B = A_F$. Với mỗi $j \in J$, mầm của $B \cap A_j$ tại $a$ có cùng iđêan với $B_a$, nên $B_a \subseteq (A_j)_a$.

   Nếu $a \notin B$, thì giao của mọi $A_j$ là rỗng ở gần $a$. Cho $a \in B$, và cho $B^1, \dots, B^s$ là các thành phần của $B_a$ với các đa đĩa $P_i$ quanh $a$ như trong @thm:aset-parametrization. Cho $V \subseteq \bigcap_i P_i$ là một lân cận của $a$ mà trong đó $B$ là hợp của các $B^i$. Ta chỉ ra $B \cap V \subseteq A_j$ với mọi $j \in J$. Có một lân cận $U$ của $a$ mà trong đó $B^i$ là tập con của $A_j$. Do tính trù mật, $U$ chứa một phần mở khác rỗng của đa tạp con liên thông $B^i_\delta$. Theo @lem:aset-identity, $B^i_\delta \subseteq A_j$. Tập $A_j$ đóng, nên $B^i \cap P_i \subseteq A_j$. Do đó $\bigcap_j A_j \cap V = B \cap V$. Lân cận $V$ không phụ thuộc vào $j$.
:::

::: solution exr:aset-nonseparation
Theo @lem:aset-identity với $M = \Omega$, tập $A$ không chứa hình cầu nào. Vậy $\Omega \setminus A$ trù mật. Giả sử $\Omega \setminus A = U_1 \cup U_2$ với các tập mở, khác rỗng và không giao nhau. Các bao đóng của chúng trong $\Omega$ phủ $\Omega$, và $\Omega$ liên thông. Vậy có một điểm $a$ thuộc cả hai bao đóng. Cho $Q$ là một đa đĩa quanh $a$ mà trong đó $A$ được cho bởi các phương trình, và cho $g \ne 0$ là một trong các phương trình đó. Theo @cor:hart-connected, tập $Q \setminus \{g = 0\}$ liên thông. Tập này là tập con của $U_1 \cup U_2$, nên là tập con của một trong hai tập, chẳng hạn của $U_1$. Tập này trù mật trong $Q$, nên cắt tập mở khác rỗng $U_2 \cap Q$. Ta gặp mâu thuẫn.

Các ma trận với $\det = 0$ tạo thành một tập giải tích trong miền $\mathbb{C}^{m^2}$, và tập này khác toàn bộ miền đó. Vậy $GL_m(\mathbb{C})$ liên thông.
:::

::: solution exr:aset-two-generators
1. Cho $f \in \mathfrak{p}$ có phần tuyến tính $\alpha z_1 + \beta z_2 + \gamma z_3$. Khi đó $0 = f(t^3, t^4, t^5) = \alpha t^3 + \beta t^4 + \gamma t^5 + \cdots$, trong đó các số hạng khác có bậc ít nhất là 6. Vậy phần tuyến tính bằng $0$, và mỗi phần tử của $\mathfrak{p}$ có cấp ít nhất là 2. Giả sử $\mathfrak{p} = (g_1, g_2)$. Phần bậc 2 của $a_1g_1 + a_2g_2$ là $a_1(0)$ lần phần bậc 2 của $g_1$ cộng với $a_2(0)$ lần phần bậc 2 của $g_2$. Vậy các phần bậc 2 của các phần tử của $\mathfrak{p}$ tạo thành một không gian có số chiều nhiều nhất là 2. Nhưng @eq:aset-space-curve cho $z_2^2 - z_1z_3$, $z_2z_3$ và $z_3^2$, và chúng độc lập tuyến tính.

2. Trên đường cong này, $h$ là $t^{15} - 2t^{15} + t^{15} = 0$. Ngược lại, cho $z_2^2 = z_1z_3$ và $h(z) = 0$. Chọn $a$ với $a^2 = z_1$ và $b$ với $b^2 = z_3$. Khi đó $z_2 = \pm ab$, và khi chọn đúng dấu của $b$, ta có $z = (a^2, ab, b^2)$. Bây giờ
$$ h(z) = b^6 - 2a^5b^3 + a^{10} = (b^3 - a^5)^2 . $$
Vậy $b^3 = a^5$. Nếu $a = 0$, thì $z = 0$. Nếu $a \ne 0$, đặt $t = b/a$. Khi đó $t^3 = a^5/a^3 = z_1$, $t^4 = t \cdot a^2 = ab = z_2$ và $t^5 = t \cdot ab = b^2 = z_3$. Vậy hai hàm là đủ đối với tập này, còn iđêan cần ba phần tử sinh.
:::

::: solution exr:aset-polynomial-map
1. Theo @thm:aset-injective, $d = \det F'$ không có không điểm nào trong $\mathbb{C}^2$. Đây là một đa thức. Giả sử $d$ không phải là hằng số. Nếu $z$ có mặt trong $d$, viết $d = \sum_{i \le m} d_i(w)z^i$ với $m \ge 1$ và $d_m \ne 0$, và cố định $w$ với $d_m(w) \ne 0$. Đa thức $d(\cdot, w)$ có bậc $m \ge 1$, nên có một không điểm. Nếu chỉ có $w$ có mặt, thì $d$ cũng có một không điểm. Ta gặp mâu thuẫn.
2. Ánh xạ $F(z, w) = (z, we^z)$ có ánh xạ ngược $(z, we^{-z})$, và $\det F' = e^z$.
3. Ánh xạ $F(z, w) = (e^z, w)$ có định thức $e^z$, và $F(z + 2\pi i, w) = F(z, w)$.
:::

::: solution exr:aset-plane-curves
Phần 1 là trường hợp $n = 2$ của phần 2, vì $1 + 1 \ge 2$. Để chứng minh phần 2, cho $\dim V = d$ và $\dim W = e$ với $d + e \ge n$. Cả hai tập đều khác rỗng. Tại những nơi mà $z_i \ne 0$, các hàm $z_i$ và $z_j/z_i$ là các tọa độ trên $\mathbb{C}^{n + 1}$, và trong các tọa độ này $C(V)$ là tích của $\mathbb{C}^*$ và một phần của $V$. Vậy $C(V)$ có số chiều $d + 1$ tại một điểm $z$ nào đó, và tại mọi điểm $\lambda z$. Theo @thm:aset-chow, các đa thức thuần nhất xác định $V$. Chúng xác định một tập giải tích $\hat V = C(V) \cup \{0\}$ trong $\mathbb{C}^{n + 1}$. Các điểm $\lambda z$ tiến về $0$ khi $\lambda \to 0$, nên $\dim_0 \hat V \ge d + 1$ theo @cor:aset-dimension. Tương tự, $\dim_0 \hat W \ge e + 1$. Theo @cor:aset-cut,
$$ \dim_0(\hat V \cap \hat W) \ge (d + 1) + (e + 1) - (n + 1) \ge 1 . $$
Vậy $\hat V \cap \hat W$ chứa một điểm $z \ne 0$, và $[z] \in V \cap W$. Trong $\mathbb{C}^n$, điều này sai với $n \ge 2$, chẳng hạn đối với các đường thẳng $w = 0$ và $w = 1$ trong $\mathbb{C}^2$.
:::

::: solution exr:aset-balls
Ở đây một ánh xạ riêng có các thớ hữu hạn, theo @prop:aset-compact. Vậy $F$ là một ánh xạ hữu hạn, và theo @thm:aset-finite, $F(B_n)$ là một tập giải tích trong $B_m$ có số chiều $n$ tại mỗi điểm của nó. Do đó $n \le m$. Cho $n = m$. Theo phần 4 của @cor:aset-dimension, $F(B_n)$ là một lân cận của mỗi điểm của nó, nên là tập mở. Một tập giải tích là đóng. Hình cầu liên thông, nên $F(B_n) = B_n$.

Ánh xạ $z \mapsto (z, 0)$ từ $B_n$ vào $B_{n + 1}$ là riêng và không phải là toàn ánh. Ánh xạ $z \mapsto z^2$ từ $B_1$ vào $B_1$ là riêng và không phải là đơn ánh.
:::

::: solution exr:aset-milnor
1. Cho $A$ là tập các không điểm chung của các $\partial_jf$ ở gần $0$. Khi đó $0 \in A$. Cho $A^1, \dots, A^s$ là các thành phần của $A_0$, với các đa đĩa $P_i$ như trong @thm:aset-parametrization. Trên đa tạp con liên thông $A^i_\delta$, đạo hàm của $f$ bằng $0$, nên $f$ là hằng ở đó. Đa tạp con này trù mật trong $A^i \cap P_i$, và $0 \in A^i$, nên $f = f(0) = 0$ trên $A^i \cap P_i$. Vậy mọi điểm của $A^i$ ở gần $0$ là không điểm chung của $f$ và các $\partial_jf$. Theo giả thiết, $A^i = \{0\}$. Do đó $\mathcal{V}(J) = \{0\}$, và phần 3 của @cor:aset-primes cho khẳng định cần chứng minh.

2. Với $z^2 + w^3$, ta có $J = (z, w^2)$, với cơ sở $1, w$ của $\mathcal{O}_2/J$ và số chiều 2. Với $z^3 + w^4$, ta có $J = (z^2, w^3)$. Các đơn thức $z^iw^j$ với $i < 2$ và $j < 3$ là một cơ sở, nên số chiều là 6. Đối với cái ô, $J = (x, yz, y^2)$. Các không điểm chung tạo thành trục $z$, nên số chiều là vô hạn theo phần 3 của @cor:aset-primes.
:::

::: solution exr:aset-weakly-holomorphic
1. Theo @sec:aset-opening, $F : \mathbb{C} \to A$ là một phép đồng phôi, và ở gần $t \ne 0$, nó là một tham số hóa chỉnh hình của $A \setminus \{0\}$. Vậy $h$ liên tục trên $\mathbb{C}$ và chỉnh hình với $t \ne 0$. Theo @thm:laur-riemann-removable, $h$ là hàm nguyên. Ngược lại, với một hàm nguyên $h$, hàm $g = h \circ F^{-1}$ có các tính chất cần tìm, và là hàm duy nhất với $g \circ F = h$.
2. Nếu $g$ là hạn chế của một hàm chỉnh hình, thì $h$ không có số hạng bậc 1 theo @eq:aset-cusp-pullback, nên $h'(0) = 0$. Ngược lại, cho $h = \sum c_mt^m$ với $c_1 = 0$. Các chuỗi $u(z) = \sum_{i \ge 0} c_{2i}z^i$ và $v(z) = \sum_{i \ge 0} c_{2i + 3}z^i$ hội tụ với mọi $z$. Hàm $u(z) + wv(z)$ có các giá trị $h(t)$ tại $(t^2, t^3)$, nên là một thác triển của $g$.
3. Ở đây $h(t) = t$ và $g^2 = z$ trên $A$. Vậy $g$ là một không điểm của $X^2 - z$. Phần tử $g$ nguyên trên $\mathcal{O}_1$, nhưng không thuộc vành $\mathcal{O}_2/\mathcal{I}(A_0)$.
:::

::: solution exr:aset-sheets-program
*Phần 1.* Chọn các tọa độ tuyến tính $(x, y)$ của $\mathbb{C}^2$ sao cho $(u, v)$ là điểm $x = 0$, $y = 1$. Khi đó phép chiếu là $(x, y) \mapsto x$. Gọi $k$ là cấp của $s \mapsto f(su, sv)$. Mầm $f$ chính quy cấp $k$ theo $y$. Theo @thm:wprp-preparation, các không điểm của nó là các không điểm của một đa thức Weierstrass bậc $k$ theo $y$. Đa thức này không có nhân tử bội, nên biệt thức của nó không đồng nhất bằng $0$ theo @prop:wprp-discriminant. Các không điểm của biệt thức là cô lập trên đường thẳng tọa độ $x$. Vậy trên mỗi $x \ne 0$ nhỏ có đúng $k$ điểm ở gần $0$.

*Phần 2.* Chương trình cộng các số hạng cùng bậc:

```go file=examples/N15/analytic-sets/curve.go region=sheets
// Sheets returns the number of sheets near 0 of the curve f = 0 in C^2 over a
// line, for the projection along the direction (u, v). It is the order of
// f(su, sv) at s = 0. The result is 0 if the direction lies in the curve.
func Sheets(f []Term, u, v int64) int {
    sum := map[int]*big.Int{}
    top := 0
    for _, t := range f {
        d := t.I + t.J
        top = max(top, d)
        if sum[d] == nil {
            sum[d] = new(big.Int)
        }
        x := new(big.Int).Exp(big.NewInt(u), big.NewInt(int64(t.I)), nil)
        y := new(big.Int).Exp(big.NewInt(v), big.NewInt(int64(t.J)), nil)
        x.Mul(x, y).Mul(x, big.NewInt(t.C))
        sum[d].Add(sum[d], x)
    }
    for d := 1; d <= top; d++ {
        if sum[d] != nil && sum[d].Sign() != 0 {
            return d
        }
    }
    return 0
}
```

Với $w^2 = z^3$, chương trình tìm được 2, 3 và 2 tờ. Với $w^2 = z^2 + z^3$, chương trình tìm được 2, 2 và 3 tờ. Trong trường hợp cuối, $f(s, s) = s^2 - s^2 - s^3$.

*Phần 3.* Gọi $m$ là cấp của $f$ và $f_m$ là phần bậc $m$ của $f$. Khi đó $f(su, sv) = s^mf_m(u, v) + \cdots$. Vậy số tờ là $m$, ngoại trừ đối với các phương có $f_m(u, v) = 0$. Đối với đường cong có điểm lùi, $f_2 = w^2$, và phương ngoại lệ là $(1, 0)$. Đối với đường cong thứ hai, $f_2 = w^2 - z^2$, và các phương ngoại lệ là $(1, 1)$ và $(1, -1)$. Đây là các phương của các tiếp tuyến tại $0$.
:::

::: solution exr:aset-meromorphic
*Bước 1.* Cho $a \in \mathbb{P}^n$ và $a \in U_i$. Vành các mầm là một miền phân tích duy nhất, nên ở gần $a$ ta có thể chia $p_i$ và $q_i$ cho một nhân tử chung. Ta được $p$ và $q$ sao cho các mầm của chúng tại $a$ không có nhân tử chung nào ngoài các phần tử khả nghịch. Theo @prop:wprp-coprime, điều này đúng tại mọi điểm $c$ gần $a$. Nếu $q(c) \ne 0$, thì hàm đã cho chỉnh hình ở gần $c$. Cho $q(c) = 0$. Nếu hàm đã cho bằng một hàm chỉnh hình $h$ ở gần $c$, thì $p = hq$, và $q$ sẽ là một nhân tử chung tại $c$ không khả nghịch. Vậy ở gần $a$, tập $P$ là $\{q = 0\}$. Do đó $P$ là một tập giải tích trong $\mathbb{P}^n$, và không chứa tập mở khác rỗng nào.

*Bước 2.* Với $P = \emptyset$, đặt $Q = 1$. Trong trường hợp còn lại, @thm:aset-chow cho một đa thức thuần nhất $Q \ne 0$ bằng $0$ trên $P$. Cho $h$ là hàm trên $\mathbb{C}^{n + 1} \setminus \{0\}$ ở ngoài nón của $P$ với $h(z) = p_i([z])/q_i([z])$. Ở gần một điểm $b \ne 0$, ta có $h(z) = p([z])/q([z])$ với $p$ và $q$ như trong Bước 1 ứng với $a = [b]$. Đa thức $Q$ bằng $0$ tại những nơi mà $q([z]) = 0$. Vậy $Q^N$ là một bội của $q([z])$ ở gần $b$ với một $N$ nào đó: nếu $q(a) \ne 0$, lấy $N = 0$, còn nếu $q(a) = 0$, dùng phần 2 của @cor:aset-primes. Vậy $Q^Nh$ chỉnh hình ở gần $b$. Mặt cầu $|b| = 1$ compact, nên có một $N$ chung dùng được cho mọi điểm của mặt cầu. Vì $h(\lambda z) = h(z)$, hàm $g = Q^Nh$ chỉnh hình trên $\mathbb{C}^{n + 1} \setminus \{0\}$, và $g(\lambda z) = \lambda^mg(z)$ với $m = N \deg Q$.

*Kết thúc.* Với $n = 0$, không có gì phải chứng minh. Với $n \ge 1$, điểm $0$ có số chiều $0 \le (n + 1) - 2$. Theo phần 2 của @thm:aset-riemann, $g$ thác triển tới $\mathbb{C}^{n + 1}$. Như trong Bước 4 của chứng minh của @thm:aset-chow, $g$ là một đa thức thuần nhất bậc $m$ hoặc bằng $0$. Vậy hàm đã cho là $g/Q^N$.
:::

::: solution exr:aset-rank
1. Hạng của $B$ nhiều nhất là $r$ khi và chỉ khi mọi định thức con cỡ $r + 1$ đều bằng $0$. Vậy $M_r$ giải tích. Cho $B$ có hạng $r$. Ta đổi thứ tự các hàng và các cột sao cho khối $a$ gồm $r$ hàng đầu và $r$ cột đầu khả nghịch tại $B$. Khối này cũng khả nghịch ở gần $B$. Ở đó
$$ \begin{pmatrix} 1 & 0 \\ -ca^{-1} & 1 \end{pmatrix} \begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} a & b \\ 0 & d - ca^{-1}b \end{pmatrix} , $$
nên hạng là $r$ khi và chỉ khi $d = ca^{-1}b$. Do đó ở gần $B$, $M_r$ là đồ thị của một hàm chỉnh hình của $(a, b, c)$. Số chiều của $M_r$ ở đó là $pq - (p - r)(q - r) = r(p + q - r)$. Cho $E_r$ là ma trận có $r$ phần tử $1$ ở đầu đường chéo và $0$ ở các chỗ khác. Các ma trận có hạng $r$ là các ma trận $gE_rh$ với $g \in GL_p(\mathbb{C})$ và $h \in GL_q(\mathbb{C})$. Theo @exr:aset-nonseparation, tập các ma trận này là ảnh liên tục của một tập liên thông.

2. Cho $B = gE_sh$ với $s < r$. Với $\varepsilon \ne 0$ nhỏ, ma trận $g(E_s + \varepsilon(E_r - E_s))h$ có hạng $r$. Vậy $M_r \setminus M_{r - 1}$ trù mật trong $M_r$. Tập này mở trong $M_r$, nên là một tập con của $\operatorname{Reg} M_r$. Tập này liên thông và trù mật trong $\operatorname{Reg} M_r$, nên $\operatorname{Reg} M_r$ liên thông. Theo @thm:aset-global-components, $M_r$ bất khả quy, có số chiều như trong phần 1.

3. Theo phần 1, các điểm ở ngoài $M_{r - 1}$ là chính quy. Cho $B \in M_{r - 1}$, và giả sử $M_r$ là một đa tạp con ở gần $B$, với các phương trình $g_1 = \dots = g_m = 0$ như trong @prop:hsev-equations. Cho $E$ có hạng 1. Hạng của $B + \lambda E$ nhiều nhất là $r$ với mọi $\lambda$, nên $g_i(B + \lambda E) = 0$ với $\lambda$ nhỏ, và $g_i'(B)E = 0$. Các ma trận có hạng 1 sinh ra $\mathbb{C}^{pq}$, nên $g_i'(B) = 0$. Nhưng các đạo hàm này độc lập tuyến tính, nên không có phương trình nào, và $M_r$ là một lân cận của $B$. Điều này sai, vì số chiều của $M_r$ là $pq - (p - r)(q - r) < pq$.
:::

::: solution exr:aset-growth
1. Nghịch ảnh trong $A$ của một tập compact trong $\mathbb{C}^d$ là đóng, vì $A$ đóng trong $\mathbb{C}^n$. Nghịch ảnh này cũng bị chặn. Vậy phép chiếu là riêng, và theo @prop:aset-compact, nó có các thớ hữu hạn. Theo @thm:aset-finite, ảnh của phép chiếu này là một tập giải tích trong $\mathbb{C}^d$ có số chiều $d$. Ảnh này chứa một hình cầu, nên là $\mathbb{C}^d$ theo @lem:aset-identity.

2. Ánh xạ $A \to \mathbb{C}^d \times \mathbb{C}$, $z \mapsto (z', \ell(z''))$, cũng là riêng. Ảnh $A_\ell$ của ánh xạ này là một tập giải tích có số chiều thuần $d$. Với $z \in A$, ta có $|\ell(z'')| \le |\ell| \, C(1 + |z'|)^N$, nên phép chiếu $A_\ell \to \mathbb{C}^d$ là riêng. Bây giờ @lem:aset-monic cho $H_\ell = t^k + a_1t^{k - 1} + \dots + a_k$ với tập không điểm $A_\ell$.

3. Sai khác dấu, $a_j(z')$ là hàm đối xứng sơ cấp bậc $j$ của $k$ không điểm. Vậy
$$ |a_j(z')| \le \binom{k}{j} \, |\ell|^j \, C^j (1 + |z'|)^{jN} . $$
Gọi $p_m$ là phần bậc $m$ của chuỗi Taylor của $a_j$ tại $0$. Với mỗi $r > 0$,
$$ p_m(z') = \frac{1}{2\pi r^m} \int_0^{2\pi} a_j(re^{i\theta}z') \, e^{-im\theta} \, d\theta . $$
Với $m > jN$, vế phải tiến về $0$ khi $r \to \infty$. Vậy $p_m = 0$, và $a_j$ là một đa thức.

4. Cho $q \notin A$, và cho $(q', x_1), \dots, (q', x_s)$ là các điểm của $A$ trên $q'$. Khi đó $q'' \ne x_i$ với mọi $i$. Chọn $\ell$ với $\ell(q'' - x_i) \ne 0$ với mọi $i$. Khi đó $\ell(q'')$ không phải là một không điểm của $H_\ell(q', \cdot)$. Vậy $A$ là tập các không điểm chung của các đa thức $H_\ell(z', \ell(z''))$. Theo @thm:noeth-hilbert-basis, chỉ cần hữu hạn đa thức trong số đó.

*Các đồ thị.* Nếu $g$ là một đa thức, thì đồ thị là tập không điểm của $w - g(z)$. Ngược lại, cho đồ thị là tập không điểm chung của các đa thức, và cho $p \ne 0$ là một trong các đa thức đó. Khi đó $p(z, g(z)) = 0$. Ta viết $p = \sum_{i \le m} b_i(z)w^i$ với $b_m \ne 0$. Ở đây $m \ge 1$, vì trường hợp $b_0(z) = 0$ với mọi $z$ bị loại trừ. Giá trị tuyệt đối của một không điểm của một đa thức nhiều nhất bằng $1$ cộng với tổng các giá trị tuyệt đối của các thương của mỗi hệ số còn lại và hệ số bậc cao nhất. Vậy $|g(z)| \le 1 + \sum_{i < m} |b_i(z)/b_m(z)|$ với $|z|$ lớn, và vế phải nhiều nhất là $C|z|^N$. Theo lập luận của bước 3, $g$ là một đa thức.

Trường hợp $N = 1$ là Bài tập 11.7 trong Chương II của [@demailly2012].
:::

::: solution exr:aset-lean
Giả sử $K \ne \emptyset$, và lấy một tọa độ $j$. Hàm liên tục $|z_j|$ đạt cực đại trên tập compact $K$ tại một điểm $x$. Đặt $S = \{y \in K : y_j = x_j\}$. Tập này đóng trong $K$ và chứa $x$. Tập này cũng mở trong $K$: tại mỗi $y \in S$, hàm $|z_j|$ có cùng giá trị cực đại đó, nên giả thiết nói rằng $z_j$ là hằng ở gần $y$. Vì $K$ liên thông, $S = K$. Vậy mỗi tọa độ là hằng trên $K$, và $K$ là một điểm.

```lean
import Mathlib.Topology.Connected.Clopen
import Mathlib.Topology.Order.Compact
import Mathlib.Analysis.Complex.Basic

open Topology in
theorem subsingleton_of_max {n : ℕ} {K : Set (Fin n → ℂ)}
    (hK : IsCompact K) (hc : IsPreconnected K)
    (h : ∀ j, ∀ x ∈ K, (∀ y ∈ K, ‖y j‖ ≤ ‖x j‖) →
      ∀ᶠ y in 𝓝[K] x, y j = x j) :
    K.Subsingleton := by
  rcases K.eq_empty_or_nonempty with rfl | hne
  · exact Set.subsingleton_empty
  have key : ∀ j, ∃ c, ∀ y ∈ K, y j = c := by
    intro j
    obtain ⟨x, hx, hmax⟩ := hK.exists_isMaxOn hne
      (f := fun y : Fin n → ℂ => ‖y j‖) (by fun_prop)
    have : PreconnectedSpace K := isPreconnected_iff_preconnectedSpace.mp hc
    let S : Set K := {y | y.1 j = x j}
    have hclosed : IsClosed S := isClosed_eq
      ((continuous_apply j).comp continuous_subtype_val) continuous_const
    have hopen : IsOpen S := by
      rw [isOpen_iff_mem_nhds]
      intro y (hy : y.1 j = x j)
      have hev := h j y.1 y.2 (fun z hz => by rw [hy]; exact hmax hz)
      rw [nhdsWithin_eq_map_subtype_coe y.2] at hev
      filter_upwards [hev] with z hz
      exact hz.trans hy
    have hS : S = Set.univ :=
      IsClopen.eq_univ ⟨hclosed, hopen⟩ ⟨⟨x, hx⟩, rfl⟩
    refine ⟨x j, fun y hy => ?_⟩
    have hyS : (⟨y, hy⟩ : K) ∈ S := hS ▸ Set.mem_univ _
    exact hyS
  intro a ha b hb
  funext j
  obtain ⟨c, hj⟩ := key j
  rw [hj a ha, hj b hb]
```

Chứng minh này biên dịch được với Mathlib. Định lý này có thể thay thế các bước dùng @lem:aset-identity trong chứng minh của @prop:aset-compact. Ở đó $K$ là một thành phần bất khả quy $A_l$ của tập compact đã cho. Thành phần này đóng trong một tập compact, nên compact. Nó liên thông, vì là bao đóng của tập liên thông $M_l$. Giả thiết về các cực đại là @prop:aset-maximum.
:::
