---
title: "Các dạng trên trường hữu hạn"
source: content/A15-finite-group-theory/09-classical-groups/02-liet-forms.md
source_hash: "842f24ef"
translator: agent
reviewed_by: ""
---

Trên một trường hữu hạn chỉ có ít dạng không suy biến, sai khác phép đẳng cự: trong mỗi số chiều có một dạng thay phiên hoặc không có dạng thay phiên nào, có một dạng Hermite, và có nhiều nhất hai dạng toàn phương.

## Ba loại dạng

::: definition def:liet-forms (Không gian có một dạng) {lean="none: Mathlib có riêng từng loại trong ba loại dạng, và liên kết chưa được tạo"}
Cho $V$ là một không gian vectơ có số chiều hữu hạn $n$, và xét ba trường hợp.

1. *Thay phiên:* $V$ là một không gian trên $\mathbb{F}_q$, và $B$ là một [[alternating-form|dạng thay phiên]] trên $V$.
2. *Hermite:* $V$ là một không gian trên $\mathbb{F}_{q^2}$. Ta viết $\bar a = a^q$. Dạng $B$ là tuyến tính theo biến thứ hai, cộng tính theo biến thứ nhất, và $B(av, w) = \bar aB(v, w)$ cùng $B(w, v) = \overline{B(v, w)}$. Đó là dạng tương tự trên $\mathbb{F}_{q^2}$ của một [[hermitian-form|dạng Hermite]] trên các số phức.
3. *Toàn phương:* $V$ là một không gian trên $\mathbb{F}_q$, và $Q$ là một [[quadratic-form-field|dạng toàn phương]] với dạng cực $B(v, w) = Q(v + w) - Q(v) - Q(w)$.

Với một tập con $W$ của $V$, đặt $W^\perp = \{v \in V : B(w, v) = 0 \text{ với mọi } w \in W\}$. Dạng được gọi là *không suy biến* nếu $V^\perp = 0$ trong các trường hợp 1 và 2, và nếu $Q(v) \ne 0$ với mọi $v \ne 0$ thuộc $V^\perp$ trong trường hợp 3.

Một vectơ $v \ne 0$ là *đẳng hướng* nếu $B(v, v) = 0$ trong các trường hợp 1 và 2, và nếu $Q(v) = 0$ trong trường hợp 3. Một không gian con là *hoàn toàn đẳng hướng* nếu $B$, và trong trường hợp 3 cả $Q$ nữa, bằng 0 trên nó. Nó là *không đẳng hướng (anisotropic)* nếu nó không chứa vectơ đẳng hướng nào. Một *cặp hyperbolic* gồm hai vectơ đẳng hướng $e, f$ với $B(e, f) = 1$. Một *phép đẳng cự* là một ánh xạ tuyến tính đơn ánh bảo toàn $B$, và trong trường hợp 3 bảo toàn cả $Q$.
:::

Không gian không được coi là không suy biến và không đẳng hướng. Ánh xạ $a \mapsto \bar a$ là tự đẳng cấu cấp 2 của $\mathbb{F}_{q^2}$, vì $a^{q^2} = a$ (@prop:pslq-finite-field). Trong trường hợp 1, mỗi vectơ $v \ne 0$ là đẳng hướng. Trong trường hợp 3, ta có $B(v, v) = Q(2v) - 2Q(v) = 2Q(v)$. Vậy với $q$ lẻ, dạng $B$ xác định $Q$. Với $q$ chẵn thì không như vậy, và $B$ là dạng thay phiên. Khi đó nhiều cuốn sách gọi các vectơ có $Q(v) = 0$ là *vectơ kỳ dị (singular vector)*.

::: pitfall pit:liet-radical (Số chiều lẻ trong đặc số 2)
Cho $q$ chẵn và cho $Q(x, y, z) = xy + z^2$ trên $\mathbb{F}_q^3$. Dạng cực là $x_1y_2 + x_2y_1$, và $(0, 0, 1)$ trực giao với mọi vectơ. Tuy vậy, dạng này vẫn không suy biến theo nghĩa của ta, vì $Q(0, 0, 1) = 1$. Với điều kiện $V^\perp = 0$, ta sẽ mất mọi không gian có số chiều lẻ trên các trường này.
:::

::: lemma lem:liet-hyperbolic (Các cặp hyperbolic) {lean="none: không có trong Mathlib ở dạng này"}
Cho $V$ là một không gian với một dạng không suy biến.

1. $V^\perp = 0$, trừ trong trường hợp 3 với $q$ chẵn và $n$ lẻ. Khi đó $\dim V^\perp = 1$.
2. Mỗi vectơ đẳng hướng $e$ thuộc một cặp hyperbolic $(e, f)$.
3. Nếu $(e, f)$ là một cặp hyperbolic, thì $V = \langle e, f \rangle \oplus \{e, f\}^\perp$, và dạng là không suy biến trên $\{e, f\}^\perp$.
4. Cho $e_1, \dots, e_k$ là một cơ sở của một không gian con hoàn toàn đẳng hướng $T$. Khi đó có $f_1, \dots, f_k$ sao cho các $(e_i, f_i)$ là cặp hyperbolic và các mặt phẳng $\langle e_i, f_i \rangle$ đôi một trực giao. Vậy $2k \le n$.
:::

::: proof
Với phần 1, xét trường hợp 3. Nếu $q$ lẻ và $v \in V^\perp$, thì $2Q(v) = B(v, v) = 0$, nên $v = 0$. Cho $q$ chẵn. Khi đó phép bình phương là một song ánh của $\mathbb{F}_q$. Với các vectơ khác không $u, v \in V^\perp$, có một $a$ với $a^2 = Q(v)/Q(u)$. Vì $B(u, v) = 0$, ta được $Q(au + v) = a^2Q(u) + Q(v) = 2Q(v) = 0$. Vậy $au + v = 0$, và $\dim V^\perp \le 1$. Dạng $B$ là thay phiên, và nó cảm sinh trên $V/V^\perp$ một dạng thay phiên có căn bằng 0. Theo @thm:form-symplectic-basis, không gian này có số chiều chẵn. Vậy $\dim V^\perp = 1$ khi và chỉ khi $n$ lẻ.

Với phần 2, vectơ $e$ không thuộc $V^\perp$. Vậy có một $w$ với $B(e, w) = 1$. Trong trường hợp 1, đặt $f = w$. Trong trường hợp 3, đặt $f = w - Q(w)e$. Khi đó $Q(f) = Q(w) - Q(w)B(e, w) = 0$. Trong trường hợp 2, đặt $f = w + ae$. Khi đó $B(f, f) = B(w, w) + a + \bar a$, vì $B(w, e) = \bar 1 = 1$. Ta cần $a + \bar a = -B(w, w)$, và ở đây $\overline{B(w, w)} = B(w, w)$ có nghĩa là $B(w, w) \in \mathbb{F}_q$. Ánh xạ $a \mapsto a + a^q$ là cộng tính với các giá trị trong $\mathbb{F}_q$, và hạt nhân của nó có nhiều nhất $q$ phần tử, là các nghiệm của $X^q + X$. Vậy ảnh của nó có ít nhất $q^2/q = q$ phần tử, và nó là toàn ánh.

Với phần 3, đặt $\delta = B(f, e)$, số này bằng $-1$ trong trường hợp 1 và bằng 1 trong các trường hợp còn lại. Với $w \in V$, vectơ $w - \delta^{-1}B(f, w)e - B(e, w)f$ trực giao với $e$ và $f$. Vậy $V = \langle e, f \rangle + U$ với $U = \{e, f\}^\perp$. Giao của chúng bằng 0, vì $B(e, ae + bf) = b$ và $B(f, ae + bf) = \delta a$. Một vectơ của $U$ trực giao với $U$ thì trực giao với $V$. Vậy nó bằng 0 trong các trường hợp 1 và 2, còn trong trường hợp 3 thì nó bằng 0 hoặc $Q$ khác 0 tại nó.

Với phần 4, không gian $T \cap V^\perp$ bằng 0, vì dạng là không suy biến. Vậy các dạng tuyến tính $B(e_i, \cdot)$ độc lập tuyến tính trên $V$: nếu $\sum_i \bar a_iB(e_i, \cdot) = 0$, thì $\sum_i a_ie_i \in V^\perp$. Do đó có một $w$ với $B(e_1, w) = 1$ và $B(e_i, w) = 0$ khi $i > 1$. Như trong phần 2, ta cộng một bội của $e_1$ vào $w$ và được một vectơ đẳng hướng $f_1$ có cùng các giá trị $B(e_i, f_1)$. Các vectơ $e_2, \dots, e_k$ nằm trong $\{e_1, f_1\}^\perp$. Theo phần 3, ta có thể làm tiếp trong không gian này.
:::

Số chiều lớn nhất của một không gian con hoàn toàn đẳng hướng được gọi là *chỉ số Witt (Witt index)* của không gian. Theo phần 4, nó không vượt quá $n/2$.

Với các dạng thay phiên, ta có @thm:form-symplectic-basis. Một dạng thay phiên không suy biến chỉ có thể có trên một không gian có số chiều chẵn $n = 2m$, và có một cơ sở gồm $m$ cặp hyperbolic đôi một trực giao. Vậy với mỗi $m$ có đúng một dạng, sai khác một phép đẳng cự, và chỉ số Witt của nó là $m$. Cơ sở này là một [[symplectic-basis|cơ sở symplectic]].

## Dạng toàn phương

::: example ex:liet-two-planes (Hai dạng trên một mặt phẳng)
Trên $\mathbb{F}_2^2$, dạng $xy$ bằng 0 tại $(0, 0)$, $(1, 0)$ và $(0, 1)$. Dạng $x^2 + xy + y^2$ chỉ bằng 0 tại $(0, 0)$, nên nó không đẳng hướng. Một dạng toàn phương $ax^2 + bxy + cy^2$ với $b = 0$ là bình phương của một dạng tuyến tính và là suy biến. Vậy có bốn dạng không suy biến. Ba dạng trong số đó, $xy$, $x^2 + xy$ và $xy + y^2$, là tích của hai dạng tuyến tính, và dạng thứ tư là $x^2 + xy + y^2$.

Trên $\mathbb{F}_3^2$, dạng $x^2 - y^2 = (x - y)(x + y)$ có năm không điểm. Dạng $x^2 + y^2$ chỉ có một không điểm, vì $-1$ không phải là một bình phương trong $\mathbb{F}_3$. @fig:liet-forms cho thấy hai loại này với $q = 5$.
:::

::: figure fig:liet-forms {fig=a15-liet-forms width=0.9}
Hai dạng toàn phương trên mặt phẳng $\mathbb{F}_5^2$. Mỗi ô chứa giá trị của dạng tại điểm $(x, y)$. Bên trái: $x^2 - y^2$ bằng 0 trên hai đường thẳng, và ta được 9 không điểm. Bên phải: $x^2 - 2y^2$ chỉ bằng 0 tại gốc tọa độ, vì 2 không phải là một bình phương modulo 5.
:::

Trên mỗi $\mathbb{F}_q$ đều có một mặt phẳng không đẳng hướng. *Chuẩn* $N(z) = z\bar z = z^{q+1}$ biến $\mathbb{F}_{q^2}$ vào $\mathbb{F}_q$. Trên không gian $\mathbb{F}_{q^2}$ có số chiều 2 trên $\mathbb{F}_q$, nó là một dạng toàn phương, với dạng cực $z\bar w + \bar zw$. Nó chỉ bằng 0 tại $z = 0$. Chuẩn biến $\mathbb{F}_{q^2}^\times$ lên toàn bộ $\mathbb{F}_q^\times$. Theo @prop:fab-field-cyclic, nhóm $\mathbb{F}_{q^2}^\times$ là cyclic cấp $(q - 1)(q + 1)$, nên hạt nhân của $z \mapsto z^{q+1}$ có $q + 1$ phần tử và ảnh có $q - 1$ phần tử.

::: theorem thm:liet-forms (Các dạng toàn phương trên một trường hữu hạn) {lean="none: Mathlib không có sự phân loại các dạng toàn phương trên trường hữu hạn"}
Cho $V$ là một không gian có số chiều $n$ trên $\mathbb{F}_q$ với một dạng toàn phương không suy biến.

1. Nếu $n = 2m$, thì $V$ đẳng cự với đúng một trong hai không gian có các dạng $Q^+ = x_1y_1 + \cdots + x_my_m$ và $Q^- = x_1y_1 + \cdots + x_{m-1}y_{m-1} + N(z)$, trong đó $z \in \mathbb{F}_{q^2}$. Ta nói rằng $V$ có *loại (type)* $+$ hoặc $-$. Chỉ số Witt bằng $m$ với loại $+$ và bằng $m - 1$ với loại $-$.
2. Nếu $n = 2m + 1$, thì $V$ đẳng cự với một không gian có dạng $Q_c = x_1y_1 + \cdots + x_my_m + cz^2$ với $c \ne 0$, và chỉ số Witt bằng $m$. Các dạng $Q_c$ và $Q_d$ đẳng cự khi và chỉ khi $c/d$ là một bình phương. Vậy với $q$ chẵn có một lớp. Với $q$ lẻ có hai lớp, và một lớp gồm tích của các dạng thuộc lớp kia với một phần tử không phải là bình phương.
:::

::: proof
*Kế hoạch chứng minh.* Ta tách ra các cặp hyperbolic chừng nào còn có vectơ đẳng hướng. Phần còn lại là không đẳng hướng và có số chiều nhiều nhất là 2, và ta tìm mọi không gian như thế. Một phép đếm các không điểm cho thấy hai loại là khác nhau.

*Bước 1: một không gian có số chiều $n \ge 3$ có một vectơ đẳng hướng.* Cho $q$ lẻ. Theo @thm:form-orthogonal-basis có một cơ sở trực giao, và với ba vectơ của nó ta được $Q(xv_1 + yv_2 + zv_3) = ax^2 + by^2 + cz^2$ với $a, b, c \ne 0$. Trong $\mathbb{F}_q$ có $(q + 1)/2$ bình phương, kể cả 0. Vậy mỗi tập trong hai tập $\{ax^2\}$ và $\{-c - by^2\}$ có $(q + 1)/2$ phần tử, và chúng có một phần tử chung. Từ đó ta có một không điểm $(x, y, 1)$. Cho $q$ chẵn và $u \ne 0$. Không gian $\{u\}^\perp$ chứa $u$ và có số chiều ít nhất là $n - 1 \ge 2$. Lấy $w \in \{u\}^\perp$ nằm ngoài $\langle u \rangle$. Nếu $Q(u) \ne 0$, chọn $a$ với $a^2 = Q(w)/Q(u)$. Khi đó $Q(au + w) = a^2Q(u) + Q(w) = 0$ và $au + w \ne 0$.

*Bước 2: tách không gian.* Theo Bước 1 và @lem:liet-hyperbolic, $V$ là tổng trực giao của các mặt phẳng $\langle e_i, f_i \rangle$ với các cặp hyperbolic và một không gian không đẳng hướng $V_0$. Số chiều của $V_0$ là 0, 1 hoặc 2. Dạng trên mặt phẳng là $Q(xe_i + yf_i) = xy$.

*Bước 3: một mặt phẳng không đẳng hướng đẳng cự với $\mathbb{F}_{q^2}$ có dạng $N$.* Trước hết ta tìm $u$ với $Q(u) = 1$. Với $q$ chẵn, ta nhân một $u \ne 0$ bất kỳ với một vô hướng. Với $q$ lẻ, các tập $\{ax^2\}$ và $\{1 - by^2\}$ có phần tử chung như trong Bước 1. Cho $w$ là một vectơ nằm ngoài $\langle u \rangle$. Khi đó $Q(xu + yw) = x^2 + sxy + ty^2$ với các $s, t \in \mathbb{F}_q$ nào đó. Vì mặt phẳng không đẳng hướng, đa thức $X^2 + sX + t$ không có nghiệm trong $\mathbb{F}_q$. Vậy nó bất khả quy, và nó có một nghiệm $-\omega$ trong trường $\mathbb{F}_{q^2}$. Nghiệm kia là $-\bar\omega$. Do đó $x^2 + sxy + ty^2 = (x + \omega y)(x + \bar\omega y) = N(x + \omega y)$. Ánh xạ $xu + yw \mapsto x + \omega y$ là tuyến tính và đơn ánh, vì $\omega \notin \mathbb{F}_q$. Vậy nó là một phép đẳng cự.

*Bước 4: danh sách.* Nếu $n = 2m$, thì $\dim V_0$ là 0 hoặc 2, và dạng là $Q^+$ hoặc $Q^-$. Nếu $n = 2m + 1$, thì $\dim V_0 = 1$, và $Q(zv) = cz^2$ trên $V_0 = \langle v \rangle$.

*Bước 5: hai loại là khác nhau.* Cho $Z(V)$ là số các $v \in V$ với $Q(v) = 0$, kể cả vectơ không. Cho $V = \langle e, f \rangle \oplus V'$ với một cặp hyperbolic trực giao với $V'$. Giá trị $xy$ bằng 0 với $2q - 1$ cặp $(x, y)$, và nó bằng $c$ với $q - 1$ cặp nếu $c \ne 0$. Vậy $Z(V) = (2q - 1)Z(V') + (q - 1)(q^{n-2} - Z(V'))$. Điều này có nghĩa là $Z(V) - q^{n-1} = q\,(Z(V') - q^{n-3})$. Với mặt phẳng có dạng $xy$, hiệu $Z - q$ bằng $q - 1$, còn với $N$ thì hiệu ấy bằng $1 - q$. Với $n = 1$, ta có $Z = 1$ và hiệu bằng 0. Bằng quy nạp theo $m$
$$
Z(V) = q^{2m-1} \pm (q^m - q^{m-1}) \ \text{ với } n = 2m \text{ và loại } \pm, \qquad Z(V) = q^{2m} \ \text{ với } n = 2m + 1 .
$$ {#eq:liet-zeros}
Vậy hai loại $+$ và $-$ không đẳng cự với nhau.

*Bước 6: chỉ số Witt.* Các vectơ $e_i$ của Bước 2 sinh ra một không gian con hoàn toàn đẳng hướng. Vậy chỉ số ít nhất là $m$ hoặc $m - 1$ như đã phát biểu. Nó không vượt quá $n/2$ theo @lem:liet-hyperbolic. Với $n = 2m$ và một không gian con hoàn toàn đẳng hướng có số chiều $m$, phần 4 của bổ đề cho một cơ sở gồm $m$ cặp hyperbolic. Khi đó loại là $+$.

*Bước 7: số chiều lẻ.* Ánh xạ $z \mapsto az$ cho thấy $cz^2$ và $ca^2z^2$ đẳng cự. Với $q$ chẵn, mỗi phần tử là một bình phương, và có một lớp. Cho $q$ lẻ. Một phép đổi cơ sở nhân định thức của ma trận $(B(v_i, v_j))$ với một bình phương khác 0. Với $Q_c$, định thức này là $(-1)^m2c$. Vậy $Q_c \cong Q_d$ chỉ khi $c/d$ là một bình phương. Cuối cùng, $aQ_c = \sum (ax_i)y_i + acz^2$ đẳng cự với $Q_{ac}$.
:::

Để tìm loại của một dạng cho trước, ta không cần tách nó. Với $q$ lẻ, chỉ cần định thức, còn với $q$ chẵn thì có bất biến Arf [@arf1941].

::: proposition prop:liet-type (Nhận ra loại) {lean="none: không có trong Mathlib"}
Cho $V$ là một không gian có số chiều $2m$ trên $\mathbb{F}_q$ với một dạng toàn phương không suy biến.

1. Cho $q$ lẻ, và cho $\Delta$ là định thức của ma trận $(B(v_i, v_j))$ trong một cơ sở nào đó. Loại là $+$ khi và chỉ khi $(-1)^m\Delta$ là một bình phương.
2. Nếu $V$ là tổng trực giao của hai không gian có số chiều chẵn, thì loại của nó là tích của hai loại của chúng. Nói riêng, $N(z) + N(w)$ có loại $+$.
3. Cho $q$ chẵn, cho $e_1, f_1, \dots, e_m, f_m$ là một cơ sở với $B(e_i, f_i) = 1$ và $B = 0$ tại mọi cặp khác, và đặt $D = \{t^2 + t : t \in \mathbb{F}_q\}$. Loại là $+$ khi và chỉ khi $\sum_i Q(e_i)Q(f_i) \in D$.
:::

::: proof
Với phần 1, một cặp hyperbolic có ma trận $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ với định thức $-1$. Vậy với loại $+$, ta được $(-1)^m\Delta = 1$ nhân với một bình phương. Một mặt phẳng không đẳng hướng có một dạng $x^2 + sxy + ty^2$ như trong Bước 3, với định thức $4t - s^2$. Với loại $-$, ta được $(-1)^m\Delta = s^2 - 4t$ nhân với một bình phương. Đó là biệt thức của một đa thức không có nghiệm trong $\mathbb{F}_q$, nên nó không phải là một bình phương.

Với phần 2, ta chứng minh rằng tổng của hai mặt phẳng có dạng $N$ có loại $+$. Chọn $c \in \mathbb{F}_{q^2}$ với $N(c) = -1$. Không gian con $\{(cw, w) : w \in \mathbb{F}_{q^2}\}$ có số chiều 2 trên $\mathbb{F}_q$, và nó hoàn toàn đẳng hướng vì $N(cw) + N(w) = 0$. Vậy chỉ số Witt bằng 2. Bây giờ tách cả hai không gian như trong Bước 2 của chứng minh vừa rồi. Nếu cả hai có loại $-$, thì hai mặt phẳng không đẳng hướng gộp lại có loại $+$. Nếu một trong hai không gian có loại $+$, thì không còn gì phải chứng minh.

Với phần 3, mặt phẳng $\langle e_i, f_i \rangle$ có dạng $ax^2 + xy + by^2$ với $a = Q(e_i)$ và $b = Q(f_i)$. Nó có loại $+$ khi và chỉ khi có một không điểm khác $(0, 0)$. Nếu $a = 0$, thì $(1, 0)$ là một không điểm, và $ab = 0 \in D$. Nếu $a \ne 0$, thì một không điểm có $y \ne 0$, và ta có thể lấy $y = 1$. Nhân $ax^2 + x + b = 0$ với $a$ và đặt $t = ax$. Phương trình trở thành $t^2 + t = ab$. Vậy loại là $+$ khi và chỉ khi $ab \in D$. Ánh xạ $t \mapsto t^2 + t$ là cộng tính với hạt nhân $\{0, 1\}$, nên $D$ là một nhóm con chỉ số 2 của $\mathbb{F}_q$. Theo phần 2, loại của $V$ là $-$ khi và chỉ khi $Q(e_i)Q(f_i) \notin D$ với một số lẻ các $i$. Điều này có nghĩa là tổng không thuộc $D$.
:::

Với $q = 2$ có một quy tắc không cần cơ sở. Theo @eq:liet-zeros, loại là $+$ nếu $Q$ nhận giá trị 0 nhiều lần hơn giá trị 1, và là $-$ nếu ngược lại.

## Dạng Hermite

::: theorem thm:liet-hermitian (Các dạng Hermite trên một trường hữu hạn) {lean="none: không có trong Mathlib"}
Cho $V$ là một không gian có số chiều $n$ trên $\mathbb{F}_{q^2}$ với một dạng Hermite không suy biến $B$.

1. Có một cơ sở trực chuẩn, tức là một cơ sở $u_1, \dots, u_n$ với $B(u_i, u_j) = 0$ khi $i \ne j$ và $B(u_i, u_i) = 1$. Vậy hai không gian như thế có cùng số chiều thì đẳng cự với nhau.
2. $V$ là tổng trực giao của $\lfloor n/2 \rfloor$ mặt phẳng với các cặp hyperbolic và, khi $n$ lẻ, một đường thẳng $\langle u \rangle$ với $B(u, u) = 1$. Chỉ số Witt bằng $\lfloor n/2 \rfloor$.
:::

::: proof
Với phần 1, trước hết ta tìm $v$ với $B(v, v) \ne 0$. Giả sử $B(v, v) = 0$ với mọi $v$. Khi đó $0 = B(v + w, v + w) = B(v, w) + \overline{B(v, w)}$ với mọi $v, w$. Chọn $v, w$ với $B(v, w) \ne 0$ và thay $w$ bằng các bội của nó. Khi đó $B(v, w)$ nhận mọi giá trị trong $\mathbb{F}_{q^2}$, nhưng theo chứng minh của @lem:liet-hyperbolic thì $a + \bar a$ không phải lúc nào cũng bằng 0. Đây là một mâu thuẫn. Số $B(v, v)$ nằm trong $\mathbb{F}_q^\times$. Vì chuẩn là toàn ánh, có một $a$ với $a\bar a = B(v, v)^{-1}$, và $u_1 = av$ có $B(u_1, u_1) = 1$. Bây giờ $V = \langle u_1 \rangle \oplus \{u_1\}^\perp$, vì $w - B(u_1, w)u_1 \in \{u_1\}^\perp$ với mỗi $w$. Dạng trên $\{u_1\}^\perp$ là không suy biến, và ta làm tiếp bằng quy nạp.

Với phần 2, cho $n \ge 2$, và chọn $c$ với $c\bar c = -1$. Khi đó $B(u_1 + cu_2, u_1 + cu_2) = 1 + \bar cc = 0$. Vậy $V$ có một vectơ đẳng hướng, và theo @lem:liet-hyperbolic ta tách ra được một cặp hyperbolic. Ta tiếp tục cho đến khi số chiều là 0 hoặc 1. Chỉ số Witt không vượt quá $n/2$ theo chính bổ đề ấy.
:::

Ta sẽ còn dùng lại hai sự kiện. Ánh xạ $a \mapsto a + \bar a$ nhận mỗi giá trị trong $\mathbb{F}_q$ đúng $q$ lần. Ánh xạ $a \mapsto a\bar a$ nhận mỗi giá trị trong $\mathbb{F}_q^\times$ đúng $q + 1$ lần.

::: check chk:liet-forms
1. Dạng $x^2 + y^2$ trên $\mathbb{F}_5$ có loại nào? Còn trên $\mathbb{F}_7$ thì sao?
2. Dạng $x_1y_1 + x_2^2 + x_2y_2 + y_2^2$ có bao nhiêu không điểm trên $\mathbb{F}_2^4$? Dạng này có chỉ số Witt bằng bao nhiêu?
3. Dạng $x_1^2 + x_2^2 + x_3^2 + x_4^2$ trên $\mathbb{F}_3$ là tổng của hai mặt phẳng không đẳng hướng. Nó có loại nào?
:::
