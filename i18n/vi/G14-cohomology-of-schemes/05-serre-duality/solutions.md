---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/05-serre-duality/solutions.md
source_hash: "b65830c9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sdua-opening

1. Với $m = -2, \dots, 2$ ta có $h^0 = 0, 0, 1, 3, 6$ và $h^1 = 6, 3, 1, 0, 0$. Các số $h^1(\mathcal{O}_C(m))$ và $h^0(\mathcal{O}_C(-m))$ trùng nhau, nên $m' = -m$.
2. Lược đồ $X$ là một mặt bậc $2$ trong $\mathbb{P}^3$. Vậy $h^1(\mathcal{O}_X(-q)) = 0$ với mọi $q$ theo @thm:cpsp-intersection.
3. Đường thẳng không có lát cắt nào của $\mathcal{O}(-q)$, còn điểm thì có một lát cắt. Vậy $h^0(\mathcal{O}_X(-q)) = 1$ với mọi $q \geq 1$. Không có $\omega$ nào như vậy, vì $h^1(\omega(q)) = 0$ với mọi $q$ đủ lớn theo @thm:sfin-serre.
:::

::: answer chk:sdua-ext

1. Từ $0 \to \mathcal{O}(-1) \to \mathcal{O} \to k(Q) \to 0$ ta được phức $\mathcal{O} \to \mathcal{O}(1)$. Cấu xạ này là đơn ánh với đối hạt nhân $k(Q)$. Vậy $\mathcal{E}xt^1(k(Q), \mathcal{O}) \cong k(Q)$, và các bó khác bằng $0$. Theo @eq:sdua-local-global, $\operatorname{Ext}^1(k(Q), \mathcal{O}(m))$ có số chiều $1$ với mọi $m$, và các nhóm khác bằng $0$. Phép xoắn không làm thay đổi gì, vì $\mathcal{O}(m)$ đẳng cấu với $\mathcal{O}$ ở gần $Q$.
2. Phương trình của $L$ cho ta phức $\mathcal{O}_{L'} \to \mathcal{O}_{L'}(1)$. Cấu xạ này là đơn ánh, và đối hạt nhân của nó là $k(Q)$ với điểm $Q$ của $L \cap L'$. Vậy chỉ có $\mathcal{E}xt^1$ khác $0$, và các số chiều là $0, 1, 0$.
3. Vế trái là $H^1(\mathcal{O}(m))$, và vế phải là $0$. Vậy $m_0 = -1$.
:::

::: answer chk:sdua-projective-space

1. Bó $\mathcal{O}_Z(m) \cong \mathcal{O}_Z$ có $h^0 = s$ và không có đối đồng điều nào khác. Vậy $\operatorname{Ext}^n$ có số chiều $s$, và các nhóm khác bằng $0$. Với $n = 2$, dòng cuối của bảng trong @ex:sdua-ext-point cho ta $\mathcal{E}xt^2(k(P), \omega) \cong k(P)$ tại mỗi điểm trong $s$ điểm này, và các bó khác bằng $0$.
2. Chứng minh cần $H^{n-i}(P, \mathcal{E}) = 0$ với một tổng $\mathcal{E}$ gồm các bó $\mathcal{O}(-m)$. Với $m = 0$ và $i = n$, nhóm này là $H^0(\mathcal{O}^r) \neq 0$.
3. Chỉ có $i = 2$. Cấu xạ cuối cùng của đối ngẫu của phức Koszul là $\omega(1)^2 \to \omega(2)$, và đối hạt nhân của nó là $\omega(2)|_L = \mathcal{O}_L(-2)$.
:::

::: answer chk:sdua-dualizing

1. Theo @eq:sdua-hypersurface, $\omega^\circ_X \cong \mathcal{O}_X(-2)$, nên $h^0(\omega^\circ_X(2)) = h^0(\mathcal{O}_X) = 1$. Nhưng $\omega_{Y_i}(2) \cong \mathcal{O}_{Y_i}(-1)$ không có lát cắt nào khác $0$. Vậy hai bó này không đẳng cấu.
2. Nhóm này đối ngẫu với $H^n(X, \mathcal{F})$. Nhóm sau bằng $0$, vì $\mathcal{F}$ là một bó trên giá của nó, và giá này có số chiều nhỏ hơn $n$ (@prop:drvf-closed, @thm:shfc-vanishing).
3. Ở đây $N = 1$ và $d = 2$. Vậy $\omega^\circ_X \cong \mathcal{O}_X(0) = \mathcal{O}_X$, và $H^0(X, \mathcal{O}_X)$ có số chiều $2$.
:::

::: answer chk:sdua-cohen-macaulay

1. Phần 2. Vành này có số chiều $1$, và $(x, y)$ là linh hóa tử của $x \neq 0$. Vậy đó là một iđêan nguyên tố liên kết với $\dim B/(x, y) = 0$.
2. Phần tử $x + y + z$ không bằng $0$ trên trục nào, và vành này là rút gọn, nên phần tử đó không là ước của không. Trong vành thương ta có $z = -x - y$, và các hệ thức trở thành $xy = 0$, $y^2 = 0$, $x^2 = 0$. Vậy $1, x, y$ là một cơ sở, và số chiều là $3$.
3. Có. Hợp này được cho bởi một phương trình, tích của hai phương trình tuyến tính. Vậy phần 3 của @prop:sdua-cm-rules áp dụng được.
:::

::: answer chk:sdua-duality

1. Các thành phần có số chiều $1$ và $0$. Nhóm $H^0(X, \mathcal{O}_X(-q))$ khác $0$, do có điểm đó.
2. Các nhóm này lần lượt đối ngẫu với $H^2(X, \mathcal{L}^\vee \otimes \omega^\circ_X)$, $H^1(X, \mathcal{L}^\vee \otimes \omega^\circ_X)$ và $H^0(X, \mathcal{L}^\vee \otimes \omega^\circ_X)$.
3. Hợp $D$ là một ước hữu hiệu với $\mathcal{O}(D) \cong \mathcal{O}(2)$, và bó này là dồi dào. Vậy $D$ là liên thông. Hai đường thẳng rời nhau sẽ là hợp của hai tập con đóng khác rỗng.
:::

::: answer chk:sdua-computed

1. Ta cần $r = 3$ và $d_1 + d_2 + d_3 = 5$. Vậy các kiểu là $(1, 1, 3)$ và $(1, 2, 2)$, không kể thứ tự.
2. Ta có $\omega_X \cong \mathcal{O}_X(4 - 4) = \mathcal{O}_X$. Vậy $h^2(\mathcal{O}_X) = h^0(\omega_X) = 1$, và $h^1(\mathcal{O}_X) = 0$ theo @prop:cpsp-hypersurface.
3. Bó $f_\ast\mathcal{O}(-2)$ có hạng $2$, không có lát cắt nào khác $0$, và có $h^1 = 1$. Vậy bó này là $\mathcal{O}(-2) \oplus \mathcal{O}(-1)$. Vế kia là $\mathcal{H}om(\mathcal{O} \oplus \mathcal{O}(-1), \mathcal{O}(-2)) = \mathcal{O}(-2) \oplus \mathcal{O}(-1)$.
:::

::: answer chk:sdua-residues

1. Lấy $\frac{dz}{z} + \frac{dz}{z - 1}$. Mỗi hạng tử có thặng dư $-1$ tại $\infty$.
2. Ta có $\frac{dz}{z} = \frac{du}{2z^2} = \frac{du}{2u}$, nên vết là $2 \cdot \frac{du}{2u} = \frac{du}{u}$. Thặng dư của $\frac{dz}{z}$ tại điểm duy nhất nằm trên $0$ là $1$, và thặng dư của $\frac{du}{u}$ là $1$.
3. Mọi đồng cấu toàn cục $\mathcal{O}_C \to \Omega_C$ đều là bội của $\omega$. Viết $\omega = (c + \cdots)dt$ tại $P$ với $c \neq 0$. Điều kiện là $-2 + ac = 0$. Vậy có đúng một $a$ như vậy, đó là $a = 2/c$.
:::

::: answer chk:sdua-grothendieck

1. Ở đây $f^!k = \omega_X[n]$, và công thức có dạng $R\Gamma(X, \mathcal{E}^\vee \otimes \omega_X)[n] \cong \operatorname{Hom}_k(R\Gamma(X, \mathcal{E}), k)$. Ở bậc $-i$, đó là $H^{n-i}(X, \mathcal{E}^\vee \otimes \omega_X) \cong H^i(X, \mathcal{E})^\vee$.
2. Ta có $g^!k = \omega_P[N]$, và $i_\ast i^!$ là $R\mathcal{H}om(\mathcal{O}_X, -)$. Vậy bó đối đồng điều ở bậc $j$ là $\mathcal{E}xt^{N+j}_P(\mathcal{O}_X, \omega_P)$. Bó này chỉ có thể khác $0$ với $-n \leq j \leq 0$, và ở bậc $-n$, đó là $\omega^\circ_X$.
:::

## Bài tập

::: solution exr:sdua-quintic
*Phần 1.* Theo @eq:sdua-hypersurface, $\omega^\circ_C \cong \mathcal{O}_C(5 - 3) = \mathcal{O}_C(2)$. Vậy $H^1(\mathcal{O}_C(m))$ đối ngẫu với $H^0(\mathcal{O}_C(2 - m))$, và $m' = 2 - m$.

*Phần 2.* Theo @thm:cpsp-intersection, $h^0(\mathcal{O}_C(m))$ bằng số chiều của không gian các dạng bậc $m$ trừ đi số chiều của không gian các dạng bậc $m - 5$. Với $m = 0, 1, 2, 3, 4$, hiệu này là $1, 3, 6, 10, 15$. Với $m \geq 3$, hiệu này là $\binom{m+2}{2} - \binom{m-3}{2} = 5m - 5$, trong đó số hạng thứ hai bằng $0$ với $m = 3$ và $m = 4$. Với $m < 0$, hiệu này bằng $0$. Theo phần 1, $h^1(\mathcal{O}_C(m)) = h^0(\mathcal{O}_C(2 - m))$. Số này bằng $0$ với $m \geq 3$, sau đó là $1, 3, 6$ với $m = 2, 1, 0$, và là $5(2 - m) - 5 = 5 - 5m$ với $m \leq -1$.
:::

::: solution exr:sdua-point-extension
*Phần 1.* Nhóm $\operatorname{Ext}^i(k(P), \omega_C)$ đối ngẫu với $H^{1-i}(k(P))$. Vậy các số chiều là $0$ với $i = 0$ và $1$ với $i = 1$.

*Phần 2.* Bó $\mathcal{O}_C(-P)$ là khả nghịch. Vậy ta được phức $\mathcal{O}_C \to \mathcal{O}_C(P)$, tức là phép nhúng. Do đó $\mathcal{E}xt^1(k(P), \mathcal{O}_C) = \mathcal{O}_C(P)/\mathcal{O}_C$, bó này đẳng cấu với $k(P)$, và các bó khác bằng $0$. Các nhóm $\operatorname{Ext}^i$ có số chiều $0$ và $1$ với $i = 0, 1$. Điều này phù hợp với phần 1, vì $\omega_C \cong \mathcal{O}_C$ ở gần $P$.

*Phần 3.* Đó là mở rộng $0 \to \mathcal{O}_C \to \mathcal{O}_C(P) \to k(P) \to 0$. Dãy này không chẻ ra, vì $\mathcal{O}_C(P)$ là không xoắn còn $k(P)$ thì không.
:::

::: solution exr:sdua-quadric
*Phần 1.* Ta có $\omega^\circ_Q \cong \mathcal{O}_Q(-2)$. Với $m \geq 0$ ta có $h^0(\mathcal{O}_Q(m)) = \binom{m+3}{3} - \binom{m+1}{3} = (m + 1)^2$, và với $m < 0$ số này bằng $0$. Mọi $h^1$ đều bằng $0$. Theo đối ngẫu, $h^2(\mathcal{O}_Q(m)) = h^0(\mathcal{O}_Q(-2 - m))$. Số này là $(m + 1)^2$ với $m \leq -2$ và bằng $0$ với $m \geq -1$.

*Phần 2.* Theo @exr:smo-products, $\Omega_Q$ là tổng của hai kéo lùi của $\mathcal{O}(-2)$, nên $\omega_Q \cong \mathcal{O}(-2, -2)$. Đó là $\mathcal{O}_Q(-2)$. Theo @thm:cech-kunneth, $h^0(\mathcal{O}(m, m)) = h^0(\mathcal{O}(m))^2 = (m + 1)^2$ với $m \geq 0$, và $h^2(\mathcal{O}(m, m)) = h^1(\mathcal{O}(m))^2 = (-m - 1)^2$ với $m \leq -2$. Còn $h^1(\mathcal{O}(m, m)) = 2h^0(\mathcal{O}(m))h^1(\mathcal{O}(m)) = 0$, vì một trong hai thừa số luôn bằng $0$.

*Phần 3.* Không có kết quả nào thay đổi. Phần 1 chỉ dùng bậc của phương trình.
:::

::: solution exr:sdua-dimension-zero
*Phần 1.* Lược đồ $X$ hữu hạn trên $k$, nên nó là xạ ảnh, và $n = 0$. Một bó mạch lạc trên $X$ là một $B$-môđun $M$ có số chiều hữu hạn trên $k$. Ánh xạ $\operatorname{Hom}_B(M, B^\vee) \to \operatorname{Hom}_k(M, k)$, $\varphi \mapsto (m \mapsto \varphi(m)(1))$, là ánh xạ trong định nghĩa. Ánh xạ ngược của nó biến $\mu$ thành đồng cấu $m \mapsto (b \mapsto \mu(bm))$. Vậy phép ghép cặp là hoàn hảo.

*Phần 2.* Đặt $\lambda(x^{e-1}) = 1$ và $\lambda(x^j) = 0$ với $j < e - 1$. Khi đó $(x^i\lambda)(x^j)$ là $1$ với $i + j = e - 1$ và bằng $0$ trong trường hợp ngược lại. Vậy các $x^i\lambda$ là cơ sở đối ngẫu theo thứ tự ngược, và $b \mapsto b\lambda$ là một đẳng cấu $B \to B^\vee$.

*Phần 3.* Đặt $\mathfrak{n} = (x, y)$. Chuyển vị của ánh xạ $B \to B^2$, $b \mapsto (xb, yb)$, là ánh xạ $(\lambda, \mu) \mapsto x\lambda + y\mu$ với ảnh $\mathfrak{n}B^\vee$. Vậy $B^\vee/\mathfrak{n}B^\vee$ đối ngẫu với hạt nhân của $B \to B^2$. Hạt nhân này được sinh bởi $x$ và $y$ như một không gian vectơ. Vậy $B^\vee/\mathfrak{n}B^\vee$ có số chiều $2$, còn $B/\mathfrak{n}B$ có số chiều $1$.
:::

::: solution exr:sdua-simple-poles
*Phần 1.* Dạng $\frac{dz}{z}$ có các thặng dư $1$ tại $0$ và $-1$ tại $\infty$. Dạng $\frac{dz}{z^2 + 1}$ có các thặng dư $\frac{1}{2i}$ tại $i$ và $-\frac{1}{2i}$ tại $-i$. Tại $\infty$, dạng này là $-\frac{du}{1 + u^2}$ với $u = 1/z$, nên ở đó không có cực điểm.

*Phần 2.* Tổng phải bằng $0$ theo @thm:sdua-residues. Đối với chiều đảo, lấy $\sum \frac{c_i\,dz}{z - P_i}$ trên mọi $P_i \neq \infty$. Dạng này có các thặng dư đúng tại các điểm đó. Tại $\infty$, nó có nhiều nhất là một cực điểm đơn với thặng dư $-\sum c_i$, tổng lấy trên cùng các $i$ đó. Đây là số đúng nếu $\infty$ là một trong các điểm đã cho, và số này bằng $0$ nếu không phải như vậy. Khi đó không có cực điểm tại $\infty$. Hiệu của hai dạng như vậy chỉ có các cực điểm đơn với thặng dư $0$, nên hiệu đó không có cực điểm. Mà $H^0(\mathbb{P}^1, \Omega) = H^0(\mathcal{O}(-2)) = 0$.
:::

::: solution exr:sdua-splitting
*Phần 1.* Cả hai vế đều cộng tính đối với các tổng trực tiếp, nên ta lấy $\mathcal{E} = \mathcal{O}(a)$. Khi đó $\mathcal{E}^\vee(-2) = \mathcal{O}(-a - 2)$. Theo @cor:cpsp-numbers, $h^1(\mathcal{O}(a)) = -a - 1$ với $a \leq -2$, và bằng $0$ trong trường hợp ngược lại. Còn $h^0(\mathcal{O}(-a - 2)) = -a - 1$ với $a \leq -2$, và bằng $0$ trong trường hợp ngược lại.

*Phần 2.* Đặt $\mathcal{E} = \Omega(-D)$. Khi đó $\mathcal{E}^\vee \otimes \Omega = \mathcal{O}(D)$. Các lát cắt của bó này là các đa thức theo $z$ có bậc không quá $a$, với cơ sở $1, z, \dots, z^a$. Phép ghép cặp của $z^i$ và lớp của $z^{-j-1}dz$ là $\operatorname{Res}_0(z^{i-j-1}dz)$. Số này là $1$ với $i = j$ và bằng $0$ trong trường hợp ngược lại. Vậy $a + 1$ lớp này độc lập tuyến tính. Theo phần 1, $h^1(\Omega(-D)) = h^0(\mathcal{O}(D)) = a + 1$. Vậy các lớp này lập thành một cơ sở, và $1, z, \dots, z^a$ là cơ sở đối ngẫu.
:::

::: solution exr:sdua-embedded-point
*Phần 1.* Hạt nhân của $\mathcal{O}_X \to \mathcal{O}_L$ được sinh bởi $x_0$. Trên mảnh $x_1 \neq 0$, iđêan của $X$ chứa $x_0/x_1$, nên hạt nhân bằng $0$ ở đó. Trên mảnh $x_0 \neq 0$, lược đồ $X$ là rỗng. Trên mảnh $x_2 = 1$, vành là $A/(x_0^2, x_0x_1)$ với $A = k[x_0, x_1]$. Ở đó $ax_0 \in (x_0^2, x_0x_1)$ khi và chỉ khi $a \in (x_0, x_1)$. Vậy hạt nhân là $A/(x_0, x_1)$, tức là bó $k(P)$.

*Phần 2.* Việc xoắn $-q$ lần không làm thay đổi $k(P)$. Vì $H^0(\mathcal{O}_L(-q)) = 0$, ta được $h^0(\mathcal{O}_X(-q)) = h^0(k(P)) = 1$. Ở đây $n = 1$. Vậy điều kiện 2 của @thm:sdua-duality không đúng, và $X$ không là Cohen-Macaulay. Ở ngoài $P$, lược đồ này là đường thẳng $L$. Vậy vành địa phương tại $P$, tức là $k[x, y]/(x^2, xy)$ tại gốc tọa độ, không là Cohen-Macaulay.

*Phần 3.* Với $L$, bó $\mathcal{E}xt^1(\mathcal{O}_L, \omega) = \mathcal{O}_L(1 - 3) = \mathcal{O}_L(-2)$ là bó duy nhất khác $0$, và với $P$, bó duy nhất khác $0$ là $\mathcal{E}xt^2(k(P), \omega) \cong k(P)$. Dãy khớp dài @eq:sdua-ext-long cho ta $\mathcal{E}xt^1(\mathcal{O}_X, \omega) \cong \mathcal{O}_L(-2)$ và $\mathcal{E}xt^2(\mathcal{O}_X, \omega) \cong k(P)$. Vậy $\omega^\circ_X \cong \mathcal{O}_L(-2)$, và một hàm tác động như $0$ khi và chỉ khi nó là một bội của $x_0$.
:::

::: solution exr:sdua-quartic-cone
*Phần 1.* Đặt $p = s^3t$ và $r = st^3$. Khi đó $pr = s^4t^4$, $p^4 = (s^4)^3t^4$ và $r^4 = s^4(t^4)^3$. Vậy $B/(s^4, t^4)$ được sinh bởi các lớp của $1, p, p^2, p^3, r, r^2, r^3$ trên $k$.

*Phần 2.* Ta có $t^4 \cdot (s^3t)^2 = s^6t^6 = s^4 \cdot (st^3)^2 \in s^4B$. Nhưng $(s^3t)^2 = s^4 \cdot s^2t^2$ và $s^2t^2 \notin B$. Theo các phương trình của phần 1, $B$ là hữu hạn trên vành đa thức $k[s^4, t^4]$, nên $\dim B = 2$. Vì $B$ là một miền afin và $\mathfrak{n}$ là tối đại, $\dim B_\mathfrak{n} = 2$ (@prop:nlst-catenary). Theo phần 1, $B_\mathfrak{n}/(s^4, t^4)$ có số chiều $0$. Nếu $B_\mathfrak{n}$ là Cohen-Macaulay thì $s^4, t^4$ sẽ là một dãy chính quy theo @prop:sdua-cm-rules. Khi đó $(s^3t)^2$ sẽ thuộc $s^4B_\mathfrak{n}$. Vậy $g \cdot (s^3t)^2 \in s^4B$ với một $g$ nào đó có số hạng tự do $c \neq 0$. Iđêan $s^4B$ được sinh bởi các đơn thức như một không gian vectơ. Phần bậc $8$ của $g \cdot (s^3t)^2$ là $c\,s^6t^2$, nên $s^6t^2 \in s^4B$, một mâu thuẫn.

*Phần 3.* Một iđêan $\mathfrak{p}$ chứa $s^4$ và $t^4$ thì chứa $p$ và $r$ theo các phương trình của phần 1, nên nó là $\mathfrak{n}$. Trong $B[1/s^4]$ ta có $t/s = s^3t/s^4$. Vậy $B[1/s^4] = k[s^4, s^{-4}, t/s]$, đó là một địa phương hóa của một vành đa thức hai biến. Điều tương tự đúng với $t^4$. Vậy mọi vành địa phương khác đều chính quy, và các vành địa phương chính quy là Cohen-Macaulay.
:::

::: solution exr:sdua-product
*Phần 1.* Theo @exr:smo-products, $\Omega_Z \cong p^\ast\Omega_X \oplus q^\ast\Omega_Y$. Lũy thừa ngoài cao nhất của một tổng trực tiếp là tích tenxơ của các lũy thừa ngoài cao nhất.

*Phần 2.* Theo @thm:shfc-vanishing, hạng tử duy nhất của công thức Künneth ở bậc $m + n$ là $H^m(X, \omega_X) \otimes H^n(Y, \omega_Y) \cong H^{m+n}(Z, \omega_Z)$. Vậy dạng tuyến tính này được xác định. Cho $\mathcal{F} = p^\ast\mathcal{E} \otimes q^\ast\mathcal{E}'$. Khi đó $\operatorname{Hom}(\mathcal{F}, \omega_Z)$ là không gian $H^0$ của $p^\ast(\mathcal{E}^\vee \otimes \omega_X) \otimes q^\ast(\mathcal{E}'^\vee \otimes \omega_Y)$, tức là $\operatorname{Hom}(\mathcal{E}, \omega_X) \otimes \operatorname{Hom}(\mathcal{E}', \omega_Y)$. Còn $H^{m+n}(Z, \mathcal{F}) = H^m(X, \mathcal{E}) \otimes H^n(Y, \mathcal{E}')$. Phép ghép cặp biến $(\varphi \otimes \varphi', \alpha \otimes \beta)$ thành $\operatorname{tr}_X(\varphi_\ast\alpha)\operatorname{tr}_Y(\varphi'_\ast\beta)$. Tích tenxơ của hai phép ghép cặp hoàn hảo giữa các không gian có số chiều hữu hạn là hoàn hảo, như ta thấy khi dùng các cơ sở đối ngẫu.

*Phần 3.* Bó $\mathcal{O}_Z$ có $h^0 = 1$ và không có đối đồng điều nào khác. Theo @cor:sdua-hodge-symmetry, $\omega_Z$ chỉ có $h^2 = 1$. Còn $\Omega_Z = \mathcal{O}(-2, 0) \oplus \mathcal{O}(0, -2)$ chỉ có $h^1 = 1 + 1 = 2$.
:::

::: solution exr:sdua-omega-endomorphisms
*Phần 1.* Theo @def:sdua-dualizing với $\mathcal{F} = \omega^\circ_X$, không gian $\operatorname{Hom}(\omega^\circ_X, \omega^\circ_X)$ đối ngẫu với $H^n(X, \omega^\circ_X)$. Theo @thm:sdua-duality với $\mathcal{F} = \mathcal{O}_X$ và $i = n$, không gian $\operatorname{Ext}^n(\mathcal{O}_X, \omega^\circ_X) = H^n(X, \omega^\circ_X)$ đối ngẫu với $H^0(X, \mathcal{O}_X)$.

*Phần 2.* Theo phần 1, chỉ cần chỉ ra rằng ánh xạ này là đơn ánh. Cho $a \in H^0(X, \mathcal{O}_X)$ tác động như $0$ trên $\omega^\circ_X$. Khi đó $a$ tác động như $0$ trên $H^n(X, \omega^\circ_X)$. Đối ngẫu với $H^0(X, \mathcal{O}_X)$ tự nhiên theo $\mathcal{F} = \mathcal{O}_X$, nên phép nhân với $a$ trên $H^0(X, \mathcal{O}_X)$ bằng $0$. Phép nhân này biến $1$ thành $a$, nên $a = 0$.

*Phần 3.* Ở đó $\omega^\circ_X \cong \mathcal{O}_L(-2)$, và $\operatorname{Hom}(\omega^\circ_X, \omega^\circ_X) = H^0(L, \mathcal{O}_L)$ có số chiều $1$. Nhưng $H^0(X, \mathcal{O}_X)$ có số chiều $2$, theo dãy của @exr:sdua-embedded-point và vì $H^1(k(P)) = 0$.
:::

::: solution exr:sdua-torsion-free
*Phần 1.* Gọi $\eta$ là điểm tổng quát, và gọi $\mathcal{T}$ là hạt nhân của cấu xạ từ $\omega^\circ_X$ đến bó hằng của thớ của nó tại $\eta$. Đó là một bó mạch lạc, và nếu $as = 0$ với $a \neq 0$ thì $s \in \mathcal{T}(U)$, vì $a$ khả nghịch tại $\eta$. Thớ $\mathcal{T}_\eta$ bằng $0$, nên giá của $\mathcal{T}$ là một tập đóng có số chiều nhỏ hơn $n$. Theo câu hỏi thứ hai của @chk:sdua-dualizing, $\operatorname{Hom}(\mathcal{T}, \omega^\circ_X) = 0$. Vậy phép nhúng $\mathcal{T} \to \omega^\circ_X$ bằng $0$, và $\mathcal{T} = 0$.

*Phần 2.* Ảnh của $f$ là đóng và có số chiều $n$, nên $f$ là toàn ánh. Gọi $\xi$ là điểm tổng quát của $\mathbb{P}^n_k$ và đặt $F = k(\mathbb{P}^n_k)$. Thớ trên $\xi$ chỉ gồm điểm tổng quát của $X$, vì ảnh của một tập con đóng nhỏ hơn có số chiều nhỏ hơn $n$. Vậy $(f_\ast\mathcal{O}_X)_\xi = K$, một mở rộng hữu hạn của $F$. Theo @prop:sdua-finite, thớ của $\omega^\circ_X$ tại điểm tổng quát là $\operatorname{Hom}_F(K, \omega_\xi) \cong \operatorname{Hom}_F(K, F)$. Thớ này có số chiều $[K : F]$ trên $F$, nên nó có số chiều $1$ trên $K$.
:::

::: solution exr:sdua-divisors-quadric
*Phần 1.* Ta dùng $0 \to \mathcal{O}(-a, -b) \to \mathcal{O}_X \to \mathcal{O}_D \to 0$. Vì $D \neq \varnothing$, ta có $(a, b) \neq (0, 0)$ và $h^0(\mathcal{O}(-a, -b)) = 0$. Theo @thm:cech-kunneth, $h^0(\mathcal{O}_X) = 1$ và $h^1(\mathcal{O}_X) = 0$. Vậy $h^0(\mathcal{O}_D) = 1 + h^1(\mathcal{O}(-a, -b))$. Với $a, b \geq 1$, công thức Künneth cho ta $h^1 = 0$, và $h^0(\mathcal{O}_D) = 1$. Với $b = 0$, công thức này cho ta $h^1 = h^1(\mathcal{O}(-a)) = a - 1$, và $h^0(\mathcal{O}_D) = a$. Với $a = 0$ ta được $h^0(\mathcal{O}_D) = b$.

*Phần 2.* Nếu $D$ và $D'$ không gặp nhau thì $D + D'$ là hợp rời của chúng, nên $h^0(\mathcal{O}_{D+D'}) \geq 2$. Theo phần 1, $a + a' = 0$ hoặc $b + b' = 0$. Vậy các kiểu là $(a, 0), (a', 0)$ hoặc $(0, b), (0, b')$. Mọi trường hợp này đều xảy ra: lấy các bội của hai thớ khác nhau.

*Phần 3.* Hệ quả này áp dụng được cho các ước với $a, b \geq 1$, vì các bó $\mathcal{O}(a, b)$ này là dồi dào. Điều kiện của hệ quả không phải là điều kiện cần. Một thớ có kiểu $(1, 0)$, và thớ đó là liên thông.
:::

::: solution exr:sdua-monomial-ideals
*Phần 1.* Trước hết ta xem vì sao phức Taylor là một giải thức. Phần bậc $c \in \mathbb{Z}^n$, $c \geq 0$, của phức này có một vectơ cơ sở cho mỗi $T$ sao cho $m_T$ là ước của $x^c$. Đó là mọi tập con của tập các $i$ với $m_i \mid x^c$. Nếu tập các $i$ này khác rỗng, ta có phức của một đơn hình đầy đủ, và phức đó là khớp. Nếu tập này rỗng thì chỉ còn lại $e_\varnothing$, và $x^c \notin I$.

Phức đối ngẫu có vectơ cơ sở $e_T^\vee$ ở bậc $-m_T$. Vậy phần bậc $a$ của nó có một vectơ cơ sở $x^{a + m_T}e_T^\vee$ cho mỗi $T$ sao cho $a + m_T$ không có thành phần âm nào. Ở đây $m_T$ cũng chỉ số mũ. Vi phân đi từ $T$ đến các tập $T \cup \{i\}$ với các dấu của một phức đơn hình. Nếu $a \geq 0$ thì mọi $T$ đều xuất hiện, và phức là khớp với $r \geq 1$.

*Phần 2.* Chương trình tính phức này với mỗi $a$ rồi cộng lại. Hàm `cech.Cohomology` là hàm của Chương 2.

```go file=examples/G14/duality/duality.go region=ext
// Ext returns the dimensions over F_p of the parts of degree d of Ext^i_A(A/I, A) for i = 0, 1, ..., where I is
// generated by the monomials with the given exponents.
func Ext(p, d int, ideal [][]int) []int {
    h := make([]int, len(ideal)+1)
    low, high := lowest(ideal), make([]int, len(ideal[0]))
    for j := range high {
        high[j] = d - sum(low) + low[j]
    }
    walk(low, high, func(a []int) {
        if sum(a) == d {
            for i, dim := range part(p, a, ideal) {
                h[i] += dim
            }
        }
    })
    return h
}

// part returns the part of the exponent a. The Taylor resolution of A/I has a generator e_T for each set T of monomials,
// in the degree of their least common multiple. The part a of its dual has a basis vector for each T such that a plus
// the exponent of the least common multiple has no negative entry.
func part(p int, a []int, ideal [][]int) []int {
    if slices.Min(a) >= 0 {
        return nil // each set T occurs, also the empty one, and the complex is exact
    }
    return append([]int{0}, cech.Cohomology(p, len(ideal), func(set int) bool {
        for j := range a {
            lcm := 0
            for i, g := range ideal {
                if set&(1<<i) != 0 {
                    lcm = max(lcm, g[j])
                }
            }
            if a[j]+lcm < 0 {
                return false
            }
        }
        return true
    })...)
}
```

Các bậc $-6 \leq d \leq 0$ cho thấy những môđun nào bằng $0$. Theo phần 1, phần bậc $a$ chỉ phụ thuộc vào các số $\min(a_i, 0)$, và nó bằng $0$ nếu có một $-a_i$ lớn hơn mọi số mũ của $x_i$ trong các $m_T$. Với các iđêan của ta, các số $a_i$ ít nhất là $-2$ đối với hai iđêan đầu, và ít nhất là $-1$ đối với các iđêan còn lại. Vậy một môđun khác $0$ có một phần khác $0$ trong khoảng bậc này. Chương trình đã chạy với $-6 \leq d \leq 3$ trên $\mathbb{F}_2$ và $\mathbb{F}_5$, với cùng các kết quả.

| iđêan | $\dim B$ | $\operatorname{Ext}^i_A(B, A) \neq 0$ | số chiều ở bậc $d$ |
| --- | --- | --- | --- |
| $(x^2, xy)$ | $1$ | $i = 1$ | $1$ với $d \geq -1$ |
| | | $i = 2$ | $1$ với $d = -3$ |
| $(x^2, xy, y^2)$ | $0$ | $i = 2$ | $2$ với $d = -3$, $1$ với $d = -2$ |
| $(xy, yz, zx)$ | $1$ | $i = 2$ | $2$ với $d = -3$, $3$ với $d \geq -2$ |
| $(xz, xw, yz, yw)$ | $2$ | $i = 2$ | $2(d + 3)$ với $d \geq -2$ |
| | | $i = 3$ | $1$ với $d = -4$ |
| $(ab, bc, cd, de, ea)$ | $2$ | $i = 3$ | $1$ với $d = -5$, $5(d + 5)$ với $d \geq -4$ |

Các dòng này phù hợp với bài viết. Dòng thứ nhất là tình huống địa phương của @exr:sdua-embedded-point. Dòng thứ hai có trong @exr:sdua-dimension-zero, dòng thứ ba có trong @ex:sdua-three-axes, và dòng thứ tư có trong @eq:sdua-planes-omega.

*Phần 3.* Gọi $N$ là số các biến. Tại gốc tọa độ, $B$ là Cohen-Macaulay khi và chỉ khi $\operatorname{Ext}^i_A(B, A) = 0$ ở đó với $i > N - \dim B$ (@thm:sdua-cm-ext). Một môđun phân bậc khác $0$ thì khác $0$ tại gốc tọa độ. Vậy các vành thứ hai, thứ ba và thứ năm là Cohen-Macaulay, còn các vành thứ nhất và thứ tư thì không.
:::

::: solution exr:sdua-finite-free
*Phần 1.* Giả sử $M \neq 0$. Trong chứng minh của @thm:sdua-cm-ext, ta đã tìm được một giải thức tự do $0 \to F_p \to \cdots \to F_0 \to M \to 0$ có độ dài hữu hạn với các ma trận có phần tử thuộc iđêan tối đại $\mathfrak{m}$. Giả sử $F_p \neq 0$. Nếu $p > 0$ thì $\operatorname{Ext}^p_A(M, A)$ là đối hạt nhân của $F_{p-1}^\vee \to F_p^\vee$. Ảnh của ánh xạ này là tập con của $\mathfrak{m}F_p^\vee \neq F_p^\vee$. Vậy $\operatorname{Ext}^p_A(M, A) \neq 0$, trái với giả thiết. Vậy $p = 0$, và $M \cong F_0$.

*Phần 2.* Theo @prop:sfin-ample-finite, $\mathcal{L} = \pi^\ast\mathcal{O}(1)$ là dồi dào, và theo @thm:lbd-ample, $\mathcal{L}^m$ là rất dồi dào với một $m \geq 1$ nào đó. Vậy $X$ là một lược đồ con đóng của một $\mathbb{P}^N_k$ với $\mathcal{O}_X(1) = \mathcal{L}^m$. Đặt $\mathcal{E} = \pi_\ast\mathcal{O}_X$. Theo @cor:cech-affine-morphism và công thức chiếu (@prop:cech-projection)
$$ H^i(X, \mathcal{L}^{-mq}) \cong H^i(P, \mathcal{E}(-mq)) . $$
Theo @thm:sdua-projective-space, nhóm này đối ngẫu với $\operatorname{Ext}^{n-i}_P(\mathcal{E}(-mq), \omega_P)$. Theo @prop:sdua-ext-twist, nhóm sau là $H^0(P, \mathcal{E}xt^{n-i}(\mathcal{E}, \omega_P)(mq))$ với mọi $q$ đủ lớn. Bó được xoắn này sinh bởi các lát cắt toàn cục với $q$ đủ lớn. Vậy nhóm này bằng $0$ với mọi $q$ đủ lớn khi và chỉ khi $\mathcal{E}xt^{n-i}(\mathcal{E}, \omega_P) = 0$. Với $j > n$, bó $\mathcal{E}xt^j(\mathcal{E}, \omega_P)$ luôn bằng $0$, vì $\operatorname{Ext}^{j}_P(\mathcal{E}(-mq), \omega_P) = 0$, theo cùng cách đó.

Theo @thm:sdua-duality, $X$ là Cohen-Macaulay khi và chỉ khi điều này đúng với mọi $i < n$, tức là khi và chỉ khi $\mathcal{E}xt^j(\mathcal{E}, \omega_P) = 0$ với mọi $j > 0$. Các thớ là các nhóm $\operatorname{Ext}^j_A(\mathcal{E}_y, A)$ với các vành địa phương chính quy $A = \mathcal{O}_{P, y}$. Theo phần 1, chúng bằng $0$ với mọi $j > 0$ và mọi $y$ khi và chỉ khi mọi $\mathcal{E}_y$ là tự do. Với một bó mạch lạc, điều này có nghĩa là $\mathcal{E}$ là tự do địa phương.

*Phần 3.* Phương trình của $X$ là $cx_{n+1}^d + \cdots$ với $c \neq 0$, vì điểm đã cho không nằm trên $X$. Trên mảnh $x_i \neq 0$ của $\mathbb{P}^n_k$, lược đồ $X$ là $\operatorname{Spec} R[w]/(g)$ với $w = x_{n+1}/x_i$, trong đó $R$ là vành của mảnh này và $g$ là $c$ nhân với một đa thức monic bậc $d$. Vậy $1, w, \dots, w^{d-1}$ là một cơ sở trên $R$. Phép nhân với $x_{n+1}^j$ là một cấu xạ toàn cục $\mathcal{O}(-j) \to \pi_\ast\mathcal{O}_X$, và trên mảnh này, nó biến phần tử sinh $x_i^{-j}$ thành $w^j$. Vậy tổng của các cấu xạ này với $0 \leq j < d$ là một đẳng cấu.
:::

::: solution exr:sdua-normal-surface
*Phần 1.* Theo @thm:lbd-ample, $\mathcal{L}^m$ là rất dồi dào với một $m \geq 1$ nào đó. Vậy $X$ là một lược đồ con đóng của một $\mathbb{P}^N_k$ với $\mathcal{O}_X(1) = \mathcal{L}^m$. Viết $q = ma + b$ với $0 \leq b < m$. Khi đó $\mathcal{L}^{-q} = \mathcal{L}^{-b} \otimes \mathcal{O}_X(-a)$. Ta áp dụng @cor:sdua-enriques-severi cho $m$ bó $\mathcal{E} = \mathcal{L}^{-b}$. Với $q$ đủ lớn, số $a$ đủ lớn đối với mỗi $b$.

*Phần 2.* Dãy $0 \to \mathcal{L}^{-q} \to \mathcal{O}_X \to \mathcal{O}_{D_q} \to 0$ cho thấy hạt nhân là một thương của $H^1(X, \mathcal{L}^{-q})$. Nhóm này bằng $0$ với $q$ đủ lớn.

*Phần 3.* Theo @eq:sdua-planes-numbers, $h^1(\mathcal{O}_X(-q)) = 1$ với mọi $q \geq 1$. Mặt này không chuẩn tắc, vì vành địa phương tại điểm chung không là một miền nguyên.
:::

::: solution exr:sdua-double-cover
*Phần 1.* Cho $u$ là một tham số tại $Q$. Nếu có hai điểm nằm trên $Q$ thì $e_P = 1$ đối với cả hai, và $u$ là một tham số tại cả hai điểm. Vậy cả hai thặng dư đều là $\operatorname{Res}_Q\theta$. Nếu chỉ có một điểm $P$ thì $u = t^2v$ với một tham số $t$ và $v(0) \neq 0$. Vì $\operatorname{char} k \neq 2$, $v$ có một căn bậc hai trong $k[[t]]$. Vậy ta có thể chọn $t$ sao cho $u = t^2$. Khi đó $u^jdu = 2t^{2j+1}dt$. Thặng dư của dạng này là $2$ với $j = -1$ và bằng $0$ với mọi $j$ khác.

*Phần 2.* Trường $K$ có cơ sở $1, y$ trên $k(x)$, và $dx$ sinh ra $\Omega_K$. Vậy $\omega = (a + by)dx$ với $a, b \in k(x)$. Khi đó $\omega + \sigma^\ast\omega = 2a\,dx = \pi^\ast\theta$ với $\theta = 2a\,dx$ trên $\mathbb{P}^1_k$. Ta có $\operatorname{Res}_P(\sigma^\ast\omega) = \operatorname{Res}_{\sigma(P)}\omega$, nên $\omega$ và $\sigma^\ast\omega$ có cùng tổng các thặng dư. Theo phần 1
$$ 2\sum_P\operatorname{Res}_P\omega = \sum_P\operatorname{Res}_P\pi^\ast\theta = 2\sum_Q\operatorname{Res}_Q\theta = 0 , $$
và $2$ khả nghịch trong $k$.

*Phần 3.* Có hai điểm nằm trên $a$, với $y = b$ và $y = -b$, và $x - a$ là một tham số tại cả hai điểm. Các thặng dư là các giá trị của $1/y$, tức là $\frac{1}{b}$ và $-\frac{1}{b}$.
:::

::: solution exr:sdua-gap-surface
*Phần 1.* Lược đồ $\mathbb{P}^1_k \times \mathbb{P}^1_k$ là trơn trên $k$ theo @prop:smo-permanence, nên $X$ là Cohen-Macaulay theo @cor:sdua-smooth. Phép nhúng Segre kéo lùi $\mathcal{O}(1)$ thành $\mathcal{O}(1, 1)$, và $i^\ast\mathcal{O}(1) = \mathcal{O}(4)$. Vậy $\mathcal{O}_X(m) \cong \mathcal{O}(4m, m)$. Theo công thức Künneth
$$ h^1(\mathcal{O}(4m, m)) = h^0(\mathcal{O}(4m))h^1(\mathcal{O}(m)) + h^1(\mathcal{O}(4m))h^0(\mathcal{O}(m)) . $$
Với $m \geq 0$, cả hai $h^1$ ở vế phải bằng $0$, và với $m < 0$, cả hai $h^0$ bằng $0$.

*Phần 2.* Theo @eq:sfin-gap, $h^1(\mathcal{I}(m))$ là đối chiều của không gian các thu hẹp của các dạng bậc $m$ trong $H^0(\mathcal{O}(4m, m))$. Phép thu hẹp đi qua $\mathbb{P}^3_k \times \mathbb{P}^1_k$. Ở đó, các tích của $m$ tọa độ $z_{ij} = x_iy_j$ cho ta mọi tích của một đơn thức bậc $m$ theo các $x_i$ và một đơn thức bậc $m$ theo các $y_j$. Vậy ảnh là $V_m \otimes H^0(\mathcal{O}(m))$, trong đó $V_m \subseteq H^0(\mathbb{P}^1, \mathcal{O}(4m))$ là ảnh của các dạng bậc $m$ trên $\mathbb{P}^3_k$. Đối chiều là $h^1(\mathcal{I}_{C_4}(m)) \cdot h^0(\mathcal{O}(m))$. Với $C_4$, thừa số thứ nhất là $1$ với $m = 1$ và bằng $0$ với mọi $m$ khác (Mục 4.1). Vậy $h^1(\mathcal{I}(1)) = 2$, và $h^1(\mathcal{I}(m)) = 0$ với $m \neq 1$.

*Phần 3.* Vành $T$ là một vành con của $\bigoplus_m H^0(\mathcal{O}(4m, m))$, nên nó là một miền nguyên. Nó có xích iđêan nguyên tố gồm $0$, iđêan của một điểm hữu tỉ của $X$, và $\mathfrak{n}$, nên $\dim T_\mathfrak{n} \geq 2$. Cho $s \in H^0(X, \mathcal{O}_X(1))$ là một lát cắt không thuộc $T_1$. Theo phần 2, $T_2 = H^0(X, \mathcal{O}_X(2))$, nên $z s \in T$ với mỗi tọa độ $z$. Cố định một tọa độ $x$ có lớp trong $T$ khác $0$. Phần tử $xs \in T$ không thuộc $xT$, và $z \cdot xs = x \cdot zs \in xT$ với mọi $z$. Vậy $\mathfrak{n}$ triệt tiêu một phần tử khác $0$ của $T/xT$. Điều này vẫn đúng tại $\mathfrak{n}$. Vậy không thể kéo dài dãy chính quy $x$ của $T_\mathfrak{n}$. Theo phần 2 của @lem:sdua-depth, không có dãy chính quy nào có độ dài $2$, và $T_\mathfrak{n}$ không là Cohen-Macaulay.
:::

::: solution exr:sdua-linkage
Mọi phép xoắn đều là xoắn với $\mathcal{O}_P(1)$, được thu hẹp lên $X$, $C$ và $C'$. Theo @eq:sdua-complete-intersection, $\omega^\circ_X \cong \mathcal{O}_X(e)$. Mọi lược đồ ở đây có số chiều $1$. Với một lược đồ Cohen-Macaulay $D$ mà mọi thành phần có số chiều $1$, @thm:sdua-duality cho ta $h^i(\omega^\circ_D(m)) = h^{1-i}(\mathcal{O}_D(-m))$, nên $\chi(\omega^\circ_D(m)) = -\chi(\mathcal{O}_D(-m))$.

*Phần 1.* Theo @prop:sdua-finite cho phép nhúng $C \to X$, ta có $\omega^\circ_C = \mathcal{H}om_X(\mathcal{O}_C, \omega^\circ_X) \cong \mathcal{J}'(e)$.

*Phần 2.* Vì $X \neq C$ nên $\mathcal{J} \neq 0$, do đó $\mathcal{J}' \neq \mathcal{O}_X$ và $C' \neq \varnothing$. Cho $x \in C'$ là một điểm đóng, $A = \mathcal{O}_{X, x}$ và $J, J' \subseteq A$ là các thớ của các bó iđêan. Vành $A$ là Cohen-Macaulay có số chiều $1$, nên iđêan tối đại của nó chứa một phần tử $u$ không là ước của không. Ánh xạ $A/J' \to \operatorname{Hom}_A(J, A)$, $a \mapsto (c \mapsto ac)$, là đơn ánh, vì $J'$ là linh hóa tử của $J$. Mà $u$ không là ước của không trên $\operatorname{Hom}_A(J, A)$, nên cũng không là ước của không trên $A/J'$. Vậy $\mathcal{O}_{C', x} = A/J'$ là Cohen-Macaulay có số chiều $1$.

Theo phần 1, $\mathcal{J}' \neq 0$, nên $C' \neq X$. Dãy $0 \to \mathcal{J}' \to \mathcal{O}_X \to \mathcal{O}_{C'} \to 0$ và phần 1 cho ta
$$ \chi(\mathcal{O}_{C'}(m)) = \chi(\mathcal{O}_X(m)) - \chi(\omega^\circ_C(m - e)) = \chi(\mathcal{O}_X(m)) + \chi(\mathcal{O}_C(e - m)) . $$
Gọi $C''$ là lược đồ liên kết với $C'$ qua $X$. Iđêan của nó là linh hóa tử của $\mathcal{J}'$, nên iđêan này chứa $\mathcal{J}$, và $C'' \subseteq C$. Ta áp dụng công thức hai lần:
$$ \chi(\mathcal{O}_{C''}(m)) = \chi(\mathcal{O}_X(m)) + \chi(\mathcal{O}_X(e - m)) + \chi(\mathcal{O}_C(m)) = \chi(\mathcal{O}_C(m)) . $$
Ở đây hai số hạng đầu triệt tiêu nhau do tính đối ngẫu trên $X$. Vậy hạt nhân $\mathcal{K}$ của $\mathcal{O}_C \to \mathcal{O}_{C''}$ có $\chi(\mathcal{K}(m)) = 0$ với mọi $m$. Với $m$ đủ lớn, số này là $h^0(\mathcal{K}(m))$, và $\mathcal{K}(m)$ sinh bởi các lát cắt toàn cục. Vậy $\mathcal{K} = 0$ và $C'' = C$.

*Phần 3.* Trong @thm:cpsp-intersection, đa thức $\chi(\mathcal{O}_X(m)) = \binom{m+3}{3} - \binom{m-a+3}{3} - \binom{m-b+3}{3} + \binom{m-a-b+3}{3}$ có số hạng bậc nhất $abm$. Do đối ngẫu, đa thức này đổi dấu khi thay $m \mapsto e - m$. Vậy $\chi(\mathcal{O}_X(m)) = ab\bigl(m - \frac{e}{2}\bigr)$. Ta thay kết quả này vào công thức cho $\chi(\mathcal{O}_{C'}(m))$ và so sánh các hệ số. Các số hạng bậc nhất cho ta $\deg C' = ab - \deg C$. Các số hạng tự do cho ta $1 - p_a(C') = -\frac{abe}{2} + e\deg C + 1 - p_a(C)$. Vậy $p_a(C) - p_a(C') = \frac{e}{2}(2\deg C - ab) = \frac{e}{2}(\deg C - \deg C')$.

*Phần 4.* Mọi dạng bậc $m$ trên $X$ đến từ $P$, theo @thm:cpsp-intersection. Vậy theo @eq:sfin-gap, $H^1(\mathcal{I}_C(m))$ là đối hạt nhân của phép thu hẹp $\rho : H^0(\mathcal{O}_X(m)) \to H^0(\mathcal{O}_C(m))$. Tương tự, $H^1(\mathcal{I}_{C'}(e - m))$ là đối hạt nhân của $H^0(\mathcal{O}_X(e - m)) \to H^0(\mathcal{O}_{C'}(e - m))$. Theo dãy khớp dài, đó là hạt nhân của $H^1(\mathcal{J}'(e - m)) \to H^1(\mathcal{O}_X(e - m))$. Theo phần 1, ánh xạ này là ánh xạ
$$ \epsilon : H^1(\omega^\circ_C(-m)) \to H^1(\omega^\circ_X(-m)) $$
đến từ $\varphi \mapsto \varphi(1)$. Theo @prop:sdua-finite, $\operatorname{tr}_C$ là $\operatorname{tr}_X$ lấy sau ánh xạ này. Vậy $\operatorname{tr}_C(\rho(s)\alpha) = \operatorname{tr}_X(s\,\epsilon(\alpha))$ với $s \in H^0(\mathcal{O}_X(m))$ và $\alpha \in H^1(\omega^\circ_C(-m))$. Điều này nói rằng $\epsilon$ là chuyển vị của $\rho$ qua các đối ngẫu của $C$ và $X$. Vậy hạt nhân của $\epsilon$ đối ngẫu với đối hạt nhân của $\rho$.

*Phần 5.* Ở đây $e = 1$, $\deg C = 4$ và $p_a(C) = 0$. Vậy $\deg C' = 2$, và $0 - p_a(C') = \frac{1}{2}(4 - 2)$ cho ta $p_a(C') = -1$. Theo phần 4, $h^1(\mathcal{I}_{C'}(m)) = h^1(\mathcal{I}_{C_4}(1 - m))$. Số này là $1$ với $m = 0$ và bằng $0$ với mọi $m$ khác. Hai đường thẳng rời nhau có các số này. Để có một ví dụ, lấy $X$ với các phương trình $x_0x_3 = x_1x_2$ và $x_0x_2^2 = x_1^2x_3$. Trên mặt bậc hai này ta có $x_0 = pr$, $x_1 = ps$, $x_2 = qr$, $x_3 = qs$ với $(p : q), (r : s) \in \mathbb{P}^1$. Phương trình thứ hai trở thành $pq(qr^3 - ps^3) = 0$. Vậy $X$ là hợp của $C_4$ và hai đường thẳng $x_0 = x_1 = 0$ và $x_2 = x_3 = 0$.

Bài tập này theo Mục 5 trong các ghi chép của Migliore và Nagel [@migliorenagel2002]. Công thức của phần 3 là Nhận xét 5.14 của họ, và ví dụ là Ví dụ 5.15 ở đó. Họ làm việc với các vành phân bậc. Chứng minh qua bó đối ngẫu hóa là của ta.
:::

::: solution exr:sdua-lean
Trên giấy: nếu $fa = 0$ kéo theo $a = 0$ thì $c \mapsto (-gc, fc)$ là đơn ánh. Giả sử $fa + gb = 0$. Khi đó $gb = f \cdot (-a)$, nên $b = fc$ với một $c$ nào đó. Bây giờ $f(a + gc) = 0$, nên $a = -gc$. Với vành đa thức, giả sử $x_1a = x_0b$. Phần tử $x_0$ là nguyên tố và không là ước của $x_1$, nên nó là ước của $a$. Chứng minh trong Lean có cùng các bước đó.

```lean
import Mathlib.RingTheory.Regular.RegularSequence
import Mathlib.Algebra.MvPolynomial.Division
import Mathlib.Algebra.Exact.Basic
import Mathlib.Tactic.LinearCombination

open RingTheory.Sequence MvPolynomial

theorem weaklyRegular_pair {R : Type*} [CommRing R] {f g : R} :
    IsWeaklyRegular R [f, g] ↔
      (∀ a, f * a = 0 → a = 0) ∧ ∀ a b, g * a = f * b → ∃ c, a = f * c := by
  rw [isWeaklyRegular_cons_iff, isWeaklyRegular_cons_iff]
  simp only [IsWeaklyRegular.nil, and_true]
  refine and_congr (by rw [isSMulRegular_iff_right_eq_zero_of_smul]; rfl) ?_
  rw [isSMulRegular_quotient_iff_mem_of_smul_mem]
  simp only [Submodule.mem_smul_pointwise_iff_exists, Submodule.mem_top, true_and,
    smul_eq_mul]
  constructor
  · intro h a b hab
    obtain ⟨c, hc⟩ := h a ⟨b, hab.symm⟩
    exact ⟨c, hc.symm⟩
  · rintro h a ⟨b, hb⟩
    obtain ⟨c, hc⟩ := h a b hb.symm
    exact ⟨c, hc.symm⟩

theorem koszul_exact {R : Type*} [CommRing R] {f g : R}
    (h : IsWeaklyRegular R [f, g]) :
    Function.Injective (fun c : R => (-(g * c), f * c)) ∧
      Function.Exact (fun c : R => (-(g * c), f * c))
        (fun p : R × R => f * p.1 + g * p.2) := by
  obtain ⟨hf, hg⟩ := weaklyRegular_pair.mp h
  constructor
  · intro c c' hc
    have h2 : f * c = f * c' := congrArg Prod.snd hc
    exact sub_eq_zero.mp (hf _ (by rw [mul_sub, h2, sub_self]))
  · rintro ⟨a, b⟩
    constructor
    · intro hab
      change f * a + g * b = 0 at hab
      obtain ⟨c, rfl⟩ := hg b (-a) (by linear_combination hab)
      have ha : a + g * c = 0 := hf _ (by linear_combination hab)
      exact ⟨c, Prod.ext (by linear_combination -ha) rfl⟩
    · rintro ⟨c, hc⟩
      obtain ⟨rfl, rfl⟩ := Prod.ext_iff.mp hc
      change f * -(g * c) + g * (f * c) = 0
      ring

theorem X_X_weaklyRegular (K : Type*) [Field K] :
    IsWeaklyRegular (MvPolynomial (Fin 2) K) [(X 0 : MvPolynomial (Fin 2) K), X 1] := by
  refine weaklyRegular_pair.mpr ⟨fun a ha => ?_, fun a b hab => ?_⟩
  · exact (mul_eq_zero.mp ha).resolve_left (X_ne_zero (R := K) (0 : Fin 2))
  · have hp : Prime (X 0 : MvPolynomial (Fin 2) K) := prime_X
    refine (hp.dvd_or_dvd ⟨b, hab⟩).resolve_left fun hd => ?_
    have h1 := (X_dvd_X (R := K) (i := (0 : Fin 2)) (j := 1)).mp hd
    exact absurd h1 (by decide)
```

Ba định lý này qua được phép kiểm tra ở phiên bản được cố định của Mathlib mà không dùng `sorry`.
:::
