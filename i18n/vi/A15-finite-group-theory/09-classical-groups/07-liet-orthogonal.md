---
title: "Các nhóm trực giao"
source: content/A15-finite-group-theory/09-classical-groups/07-liet-orthogonal.md
source_hash: "757c11a3"
translator: agent
reviewed_by: ""
---

Trước hết ta giải thích các cấp $6!$ và $8!$ của Mục 9.4. Chứng minh của định lý về các phép phản xạ cũng dùng điều này.

## Các tập con chẵn

Cho $n \ge 6$ chẵn, và cho $I$ là một tập gồm $n$ chữ cái. Các tập con chẵn của $I$ là các tập con gồm một số chẵn các chữ cái. Với tổng $Y + Z = (Y \cup Z) \setminus (Y \cap Z)$, chúng tạo thành một không gian trên $\mathbb{F}_2$ có $2^{n-1}$ phần tử. Cho $E_n$ là không gian thương của nó theo $\{\varnothing, I\}$. Vậy một phần tử của $E_n$ là một tập con chẵn, trong đó một tập con và phần bù của nó được coi là một. Số chiều của $E_n$ là $n - 2$. Quy tắc $B(Y, Z) = |Y \cap Z| \bmod 2$ không thay đổi nếu ta thay $Y$ bằng phần bù của nó, vì $|Z|$ chẵn. Nó là song tuyến tính, và $B(Y, Y) = 0$. Nếu $B(Y, \{i, j\}) = 0$ với mọi cặp chữ cái, thì với hai chữ cái bất kỳ, $Y$ chứa cả hai hoặc không chứa chữ cái nào, nên $Y$ là $\varnothing$ hoặc $I$. Do đó $B$ là một dạng thay phiên không suy biến trên $E_n$. Nhóm đối xứng $S_n$ tác động lên $E_n$ và bảo toàn $B$. Tác động này trung thành: một hoán vị giữ cố định lớp của mỗi cặp chữ cái thì giữ cố định mỗi cặp, vì phần bù có nhiều hơn hai chữ cái. Vậy nó giữ cố định mỗi chữ cái.

::: theorem thm:liet-sp42 (Nhóm symplectic trên sáu chữ cái) {lean="none: không có trong Mathlib"}
$\mathrm{Sp}_4(2) \cong S_6$. Nhóm con hoán tử của $\mathrm{Sp}_4(2)$ đẳng cấu với $A_6$. Nó là nhóm đơn và có cấp 360.
:::

::: proof
Không gian $E_6$ có số chiều 4. Vậy $S_6$ đẳng cấu với một nhóm con của $\mathrm{Sp}_4(2)$, và cả hai nhóm có cấp 720. Nhóm con hoán tử của $S_6$ là $A_6$ theo @thm:solv-sn, và nó là nhóm đơn theo @thm:alt-an-simple.
:::

Các phần tử khác không của $E_6$ là 15 cặp chữ cái. Ta hãy đưa $\{1,2\}, \{2,3\}, \{4,5\}, \{5,6\}$ tới $1000, 0100, 0010, 0001$. Khi đó $B$ trở thành dạng @eq:liet-b, và các cặp rời nhau trở thành các điểm trên một đường thẳng chung.

Với tám chữ cái còn có thêm điều khác. Khi đó $|Y|/2$ và $|I \setminus Y|/2 = 4 - |Y|/2$ có cùng tính chẵn lẻ. Vậy $Q(Y) = \frac{1}{2}|Y| \bmod 2$ xác định trên $E_8$. Từ $|Y + Z| = |Y| + |Z| - 2|Y \cap Z|$, ta thấy nó là một dạng toàn phương với dạng cực $B$.

::: example ex:liet-even-subsets (Sáu mươi tư lớp)
Trong $E_8$ có 64 phần tử, thuộc ba loại: phần tử không, $\binom{8}{2} = 28$ cặp cùng với phần bù của chúng, và $\frac{1}{2}\binom{8}{4} = 35$ cách chia các chữ cái thành hai tập, mỗi tập bốn chữ cái. Dạng $Q$ bằng 1 tại các cặp và bằng 0 tại các phần tử còn lại. Vậy nó có 36 không điểm. Vì $36 = 2^5 + 2^2$, loại của nó là $+$ theo @eq:liet-zeros. Các vectơ không đẳng hướng là 28 cặp này, và các điểm đẳng hướng là 35 cách chia, xem @fig:liet-even-subsets.
:::

::: figure fig:liet-even-subsets {fig=a15-liet-even-subsets width=0.95}
Các phần tử khác không của $E_8$. Bên trái: các đoạn thẳng là 28 cặp của tám chữ cái, với $Q = 1$. Bên phải: tất cả 35 cách chia các chữ cái thành hai tập, mỗi tập bốn chữ cái, với $Q = 0$. Các điểm đặc và các điểm rỗng cho thấy hai tập ấy.
:::

::: theorem thm:liet-a8 (Tám chữ cái) {lean="none: không có trong Mathlib"}
1. $\mathrm{O}_6^+(2) \cong S_8$. Các phép chuyển vị hai chữ cái tác động lên $E_8$ như các ánh xạ $Y \mapsto Y + B(a, Y)a$ với $Q(a) = 1$.
2. $\mathrm{SL}_4(2) \cong A_8$.
:::

::: proof
Với phần 1, nhóm $S_8$ bảo toàn $Q$ và tác động trung thành lên $E_8$. Theo ví dụ trên, $Q$ có loại $+$, và $|\mathrm{O}_6^+(2)| = 40320 = |S_8|$. Vậy hai nhóm đẳng cấu với nhau. Cho $a = \{i, j\}$. Nếu $Y$ chứa đúng một trong hai chữ cái $i, j$, thì ta được $Y + a$ từ $Y$ bằng cách đổi chỗ $i$ và $j$. Nếu không, thì $B(a, Y) = 0$, và phép đổi chỗ không làm thay đổi $Y$.

Với phần 2, @thm:liet-klein ở dưới nói rằng $\mathrm{SL}_4(2) = \mathrm{PSL}_4(2)$ đẳng cấu với nhóm con hoán tử của $\mathrm{O}_6^+(2)$. Theo phần 1, đó là nhóm con hoán tử của $S_8$, và nhóm này là $A_8$ theo @thm:solv-sn.
:::

## Các phép phản xạ

Cho $V$ là một không gian có số chiều $n$ trên $\mathbb{F}_q$ với một dạng toàn phương không suy biến $Q$, và giả sử $q$ lẻ hoặc $n$ chẵn. Khi đó $V^\perp = 0$ theo @lem:liet-hyperbolic. Với $a \in V$ có $Q(a) \ne 0$, *phép phản xạ* $s_a$ là ánh xạ
$$
s_a(v) = v - B(a, v)Q(a)^{-1}a .
$$ {#eq:liet-reflection}
Nó là một phép đẳng cự, vì $Q(v - \lambda a) = Q(v) - \lambda B(a, v) + \lambda^2Q(a)$, và với $\lambda = B(a, v)Q(a)^{-1}$ thì hai hạng tử cuối triệt tiêu nhau. Ta có $s_a(a) = -a$ và $s_a^2 = 1$. Với $q$ lẻ, đó là một phép phản xạ theo nghĩa thông thường, với gương $\{a\}^\perp$ và định thức $-1$. Với $q$ chẵn, nó là một phép co dịch symplectic đối với $B$. Các ánh xạ trong @thm:liet-a8 là các phép phản xạ.

Nếu $v$ và $w$ có cùng giá trị $Q(v) = Q(w)$, thì $B(w - v, v) = B(w, v) - 2Q(v) = -Q(w - v)$. Vậy
$$
s_{w - v}(v) = w \qquad \text{nếu } Q(w - v) \ne 0 .
$$ {#eq:liet-reflection-move}

::: theorem thm:liet-reflections (Các phép phản xạ sinh ra nhóm) {lean="none: Mathlib chỉ có định lý của Cartan và Dieudonné cho các không gian có tích vô hướng thực"}
Cho $q$ lẻ hoặc $n$ chẵn. Khi đó nhóm trực giao của $V$ được sinh ra bởi các phép phản xạ của nó, trừ $\mathrm{O}_4^+(2)$.
:::

::: proof
Cho $R$ là nhóm mà các phép phản xạ sinh ra. Một phép phản xạ của một không gian con $W$ với $V = W \oplus W^\perp$ cũng là một phép phản xạ của $V$, và nó là ánh xạ đồng nhất trên $W^\perp$.

*$q$ lẻ.* Ta dùng quy nạp theo $n$. Cho $g$ là một phép đẳng cự. Lấy $v$ với $Q(v) \ne 0$ và đặt $w = gv$. Khi đó $Q(w - v) + Q(w + v) = 2Q(v) + 2Q(w) = 4Q(v) \ne 0$. Nếu $Q(w - v) \ne 0$, thì $s_{w-v}(v) = w$. Nếu không, thì $s_{w+v}(v) = -w$ theo @eq:liet-reflection-move, và $s_ws_{w+v}(v) = w$. Vậy có một $h \in R$ với $h^{-1}gv = v$. Với $n = 1$, điều này có nghĩa là $h^{-1}g = 1$. Với $n > 1$, ánh xạ $h^{-1}g$ giữ nguyên $\{v\}^\perp$, và theo giả thiết quy nạp nó thuộc $R$.

*$q$ chẵn, $n = 2$.* Với loại $-$, cho $V = \mathbb{F}_{q^2}$ với $Q = N$. Theo chứng minh của @thm:liet-orders, các phép đẳng cự là các ánh xạ $z \mapsto cz$ và $z \mapsto c\bar z$ với $N(c) = 1$. Ta có $s_b(z) = z - (\bar bz + b\bar z)(b\bar b)^{-1}b = -(b/\bar b)\bar z$. Các phần tử $b/\bar b = b^{1-q}$ là tất cả các phần tử có chuẩn 1, như trong chứng minh của @thm:liet-su-simple. Vậy các phép phản xạ là tất cả các ánh xạ $z \mapsto c\bar z$, và tích của chúng cho các phép đẳng cự còn lại. Với loại $+$, cho $Q = xy$. Các phép đẳng cự hoán vị hai đường thẳng có $xy = 0$. Vậy chúng là các ánh xạ $(x, y) \mapsto (cx, c^{-1}y)$ và $(x, y) \mapsto (cy, c^{-1}x)$. Với $a = (1, t)$, ta được $s_a(x, y) = (-t^{-1}y, -tx)$. Vậy các phép phản xạ là tất cả các ánh xạ thuộc loại thứ hai, và một lần nữa tích của chúng cho các phép đẳng cự còn lại.

*$q$ chẵn, $n \ge 4$: các vectơ đẳng hướng.* Ta chứng minh rằng $R$ bắc cầu trên các vectơ đẳng hướng. Cho $v \ne w$ đẳng hướng. Nếu $B(v, w) \ne 0$, thì $Q(w - v) = -B(v, w) \ne 0$, và $s_{w-v}(v) = w$. Nếu $B(v, w) = 0$, ta tìm một vectơ đẳng hướng $z$ với $B(v, z) \ne 0$ và $B(w, z) \ne 0$, rồi chuyển $v$ thành $z$ và $z$ thành $w$. Nếu $w$ là một bội của $v$, cho $(v, z)$ là một cặp hyperbolic. Nếu không, thì $\langle v, w \rangle$ hoàn toàn đẳng hướng, và ta lấy $z = f_1 + f_2$ từ @lem:liet-hyperbolic với $e_1 = v$, $e_2 = w$.

*$q$ chẵn, $n \ge 4$: các cặp hyperbolic.* Cho $(e, f)$ là một cặp hyperbolic và $Y = \{e, f\}^\perp$. Các vectơ $f'$ sao cho $(e, f')$ là một cặp hyperbolic là các $f_y = f + y - Q(y)e$ với $y \in Y$, và $Q(f_z - f_y) = -B(f_y, f_z) = Q(z - y)$. Nếu $Q(z - y) \ne 0$, thì phép phản xạ ứng với $f_z - f_y$ chuyển $f_y$ thành $f_z$. Nó giữ cố định $e$, vì $B(e, f_z - f_y) = 0$. Vậy từ $f = f_0$ ta đi tới được $f_y$ nếu $y$ là một tổng các vectơ không đẳng hướng của $Y$. Cho $y \in Y$ đẳng hướng, và cho $(y, y')$ là một cặp hyperbolic trong $Y$. Nếu $q \ge 4$, chọn $c \in \mathbb{F}_q$ khác $0$ và $1$. Khi đó $y = (cy + y') + ((1 - c)y - y')$, và $Q$ có các giá trị $c$ và $c - 1$ tại hai vectơ này. Nếu $q = 2$ và $\dim Y \ge 4$, thì có một $w \in \{y, y'\}^\perp \cap Y$ với $Q(w) = 1$. Khi đó $y = (y + w) + w$, và $Q(y + w) = Q(w) = 1$. Nếu $q = 2$ và $\dim Y = 2$ với loại $-$, thì không có $y$ đẳng hướng nào. Trường hợp duy nhất còn lại là $q = 2$ và $Y$ có số chiều 2 với loại $+$. Khi đó $V$ ứng với $\mathrm{O}_4^+(2)$. Trong mọi trường hợp khác, $R$ bắc cầu trên các cặp hyperbolic.

*$q$ chẵn, $n \ge 4$: quy nạp.* Cho $g$ là một phép đẳng cự. Sau khi được hiệu chỉnh bằng một phần tử của $R$, nó giữ cố định $e$ và $f$, và nó tác động lên $Y$ như một phép đẳng cự. Không gian $Y$ có số chiều $n - 2$ và có cùng loại với $V$. Theo giả thiết quy nạp, phép đẳng cự này là một tích các phép phản xạ của $Y$. Phép quy nạp chỉ hỏng nếu $Y$ ứng với $\mathrm{O}_4^+(2)$. Khi đó $V$ ứng với $\mathrm{O}_6^+(2)$. Theo @thm:liet-a8, nhóm này đẳng cấu với $S_8$, và các phép chuyển vị ứng với các phép phản xạ. Vì các phép chuyển vị sinh ra $S_8$ (@prop:alt-transpositions-generate), định lý cũng đúng cho $\mathrm{O}_6^+(2)$.
:::

::: example ex:liet-o4plus (Ngoại lệ $\mathrm{O}_4^+(2)$)
Theo @prop:liet-type, dạng $Q(z, w) = N(z) + N(w)$ trên $\mathbb{F}_4^2$ có loại $+$. Vì $N$ bằng 0 tại 0 và bằng 1 tại mọi chỗ khác, $Q(z, w) = 1$ nếu đúng một trong hai số $z$ và $w$ bằng 0. Vậy chỉ có sáu vectơ không đẳng hướng, và mỗi mặt phẳng trong hai mặt phẳng chứa ba vectơ như vậy. Các phép phản xạ của một mặt phẳng sinh ra $\mathrm{O}_2^-(2) \cong S_3$, và chúng là ánh xạ đồng nhất trên mặt phẳng kia. Vậy $R \cong S_3 \times S_3$ có cấp 36. Nhưng $|\mathrm{O}_4^+(2)| = 72$. Ánh xạ $(z, w) \mapsto (w, z)$ đổi chỗ hai mặt phẳng, và nó không thuộc $R$.
:::

## Các nhóm $\Omega$

Để có các nhóm đơn, ta phải chuyển sang nhóm con hoán tử.

::: definition def:liet-omega (Các nhóm Omega) {lean="none: không có trong Mathlib"}
Cho $q$ lẻ hoặc $n$ chẵn. $\Omega_n^\varepsilon(q)$ là nhóm con hoán tử của $\mathrm{O}_n^\varepsilon(q)$, và $\mathrm{P}\Omega_n^\varepsilon(q)$ là nhóm thương của nó theo các vô hướng mà nó chứa. Với $n$ lẻ, ta bỏ $\varepsilon$.
:::

Nhiều cuốn sách định nghĩa $\Omega$ theo một cách khác: đó là hạt nhân của chuẩn spinor (spinor norm) trong $\mathrm{SO}_n^\varepsilon(q)$ với $q$ lẻ, hoặc hạt nhân của bất biến Dickson (Dickson invariant) với $q$ chẵn. Chuẩn spinor của một tích các phép phản xạ $s_a$ là tích các giá trị $Q(a)$ modulo các bình phương. Bất biến Dickson của $g$ là hạng của $g - 1$ modulo 2. Với $n \ge 2$, cách này cho cùng các nhóm ấy [@wilson2009], trừ $\mathrm{O}_4^+(2)$. Ở đó hạt nhân có cấp 36 còn nhóm con hoán tử có cấp 18. Với $n = 2$, nhóm trực giao là nhóm nhị diện (@exr:liet-dihedral), và $\Omega_2^\pm(q)$ là nhóm các bình phương của các phép quay của nó.

::: theorem thm:liet-omega-simple (Các nhóm trực giao đơn) {lean="none: được phát biểu mà không chứng minh, và không có trong Mathlib"}
Cho $n \ge 5$, và cho $q$ lẻ nếu $n$ lẻ. Khi đó $\mathrm{P}\Omega_n^\varepsilon(q)$ là một nhóm đơn không abel, và
$$
|\mathrm{P}\Omega_{2m}^\varepsilon(q)| = \frac{q^{m(m-1)}(q^m - \varepsilon)}{\gcd(4, q^m - \varepsilon)}\prod_{i=1}^{m-1}(q^{2i} - 1), \qquad |\mathrm{P}\Omega_{2m+1}(q)| = \frac{q^{m^2}}{2}\prod_{i=1}^m(q^{2i} - 1) .
$$
:::

Ta không chứng minh điều này ở đây. Các cuốn sách [@grove2002] và [@wilson2009] trình bày chi tiết về các nhóm này. Với $n$ nhỏ hơn, ta được các nhóm mà ta đã biết: $\Omega_3(q) \cong \mathrm{PSL}_2(q)$ (@exr:liet-so3) và $\Omega_4^-(q) \cong \mathrm{PSL}_2(q^2)$ (@exr:liet-omega4). Nhóm $\mathrm{P}\Omega_4^+(q)$ không phải là nhóm đơn. Số chiều 6 với loại $+$ cũng không cho nhóm nào mới.

## Các không gian con hai chiều của một không gian bốn chiều

::: theorem thm:liet-klein (Số chiều sáu và loại cộng) {lean="none: không có trong Mathlib"}
Với mỗi $q$, ta có $\mathrm{P}\Omega_6^+(q) \cong \mathrm{PSL}_4(q)$. Chính xác hơn, $\Omega_6^+(q)$ là ảnh của $\mathrm{SL}_4(q)$ trong tác động của nó lên [[exterior-power|lũy thừa ngoài]] bậc hai của $\mathbb{F}_q^4$.
:::

::: proof
*Kế hoạch chứng minh.* Lũy thừa ngoài bậc hai của $\mathbb{F}_q^4$ có số chiều 6 và có một dạng toàn phương loại $+$ mà $\mathrm{SL}_4(q)$ bảo toàn. Vậy ta được một đồng cấu vào $\mathrm{O}_6^+(q)$. Ta tìm hạt nhân của nó, tính chỉ số của ảnh $M$ của nó từ các cấp, và chứng minh rằng $M$ là nhóm con hoán tử.

*Bước 1: dạng.* Cho $e_1, \dots, e_4$ là cơ sở chính tắc. Theo @thm:wedge-basis, các $e_i \wedge e_j$ với $i < j$ là một cơ sở của $\Lambda^2 = \Lambda^2(\mathbb{F}_q^4)$. Với $\omega = \sum_{i<j} p_{ij}\,e_i \wedge e_j$, đặt $Q(\omega) = p_{12}p_{34} - p_{13}p_{24} + p_{14}p_{23}$. Đây là một dạng không suy biến loại $+$: các cặp $(e_1 \wedge e_2, e_3 \wedge e_4)$, $(e_1 \wedge e_3, -e_2 \wedge e_4)$, $(e_1 \wedge e_4, e_2 \wedge e_3)$ là cặp hyperbolic và đôi một trực giao. Dạng cực của nó thỏa mãn $\omega \wedge \eta = B(\omega, \eta)\,e_1 \wedge e_2 \wedge e_3 \wedge e_4$, như ta thấy trên các vectơ cơ sở.

*Bước 2: $\mathrm{SL}_4(q)$ bảo toàn $Q$.* Với $g \in \mathrm{SL}_4(q)$, đặt $\hat g = \Lambda^2g$, nên $\hat g(v \wedge w) = gv \wedge gw$ (@prop:wedge-induced). Khi đó $\hat g\omega \wedge \hat g\eta = \det(g)\,\omega \wedge \eta = \omega \wedge \eta$ theo @thm:wedge-det-top. Vậy $\hat g$ bảo toàn $B$. Đặt $D(\omega) = Q(\hat g\omega) - Q(\omega)$. Vì $\hat g$ bảo toàn $B$, ta có $D(\omega + \eta) = D(\omega) + D(\eta)$, và $D(c\omega) = c^2D(\omega)$. Các vectơ $e_i \wedge e_j$ và $ge_i \wedge ge_j$ là khả phân, và $Q$ bằng 0 tại chúng theo hệ thức Plücker (@thm:wedge-decomposable). Vậy $D = 0$ trên cơ sở, và $D = 0$. Lập luận này cũng dùng được cho $q$ chẵn, là trường hợp mà $B$ không xác định $Q$.

*Bước 3: hạt nhân.* Giả sử $\hat g = \mu$ là một vô hướng. Với $v, w$ độc lập, ta có $gv \wedge gw = \mu\,v \wedge w$, và theo @prop:wedge-subspace, $g$ biến mặt phẳng $\langle v, w \rangle$ thành chính nó. Mỗi điểm là giao của hai mặt phẳng. Vậy $g$ giữ cố định mọi điểm, và $g = \lambda$ là một vô hướng theo @lem:pslq-points, với $\lambda^2 = \mu$. Nói riêng, $\hat g = 1$ khi và chỉ khi $g = \pm 1$. Vậy ảnh $M$ của $\mathrm{SL}_4(q)$ có cấp $|\mathrm{SL}_4(q)|/\gcd(2, q - 1)$.

*Bước 4: chỉ số.* Theo @thm:pslq-orders và @thm:liet-orders, $|\mathrm{SL}_4(q)| = q^6(q^2 - 1)(q^3 - 1)(q^4 - 1)$ và $|\mathrm{O}_6^+(q)| = 2q^6(q^3 - 1)(q^2 - 1)(q^4 - 1)$. Vậy $M$ có chỉ số 4 trong $\mathrm{O}_6^+(q)$ với $q$ lẻ, và chỉ số 2 với $q$ chẵn.

*Bước 5: $M = \Omega_6^+(q)$.* Cho $G = \mathrm{O}_6^+(q)$. Nhóm $M$ hoàn hảo, vì $\mathrm{SL}_4(q)$ hoàn hảo theo @thm:pslq-perfect. Vậy $M = M' \le G'$. Với $q$ chẵn, nhóm con $M$ chỉ số 2 là chuẩn tắc với nhóm thương abel, và $G' \le M$. Với $q$ lẻ, cho $S$ là nhóm con gồm các phần tử của $G$ có định thức 1. Nó có chỉ số 2 trong $G$, vì các phép phản xạ có định thức $-1$. Định thức bằng 1 trên nhóm hoàn hảo $M$, nên $M \le S$ với chỉ số 2. Do đó $M$ chuẩn tắc trong $S$ và $S' \le M = M' \le S'$. Vậy $M = S'$. Nhóm con hoán tử của một nhóm con chuẩn tắc là chuẩn tắc, nên $M$ chuẩn tắc trong $G$. Nhóm thương $G/M$ có cấp 4 và là nhóm abel. Điều này cho $G' \le M$. Trong cả hai trường hợp, $M = G'$.

*Bước 6: các vô hướng.* Theo Bước 3, các vô hướng thuộc $M$ là ảnh của các vô hướng thuộc $\mathrm{SL}_4(q)$. Vậy $M$ modulo các vô hướng của nó là $\mathrm{PSL}_4(q)$.
:::

Các điểm đẳng hướng của $\Lambda^2$ là các điểm $\langle v \wedge w \rangle$. Vậy chúng tương ứng với các mặt phẳng của $\mathbb{F}_q^4$. Có $(q^2 + 1)(q^2 + q + 1)$ điểm như thế. Với $q = 2$, con số này là 35, bằng số cách chia tám chữ cái thành hai tập, mỗi tập bốn chữ cái. G7 nghiên cứu tương ứng này trên trường bất kỳ.

::: check chk:liet-orthogonal
1. Cho $q$ lẻ. Định thức của một tích gồm $k$ phép phản xạ bằng bao nhiêu? Một phần tử của $\Omega_n^\varepsilon(q)$ có định thức bằng bao nhiêu?
2. Những tập con chẵn nào của tám chữ cái trực giao với $\{1, 2, 3, 4\}$ trong $E_8$? Đếm các lớp có $Q = 0$ trong số đó, không kể lớp không và lớp của chính $\{1, 2, 3, 4\}$.
3. Vì sao chứng minh của @thm:liet-reflections cho $q$ lẻ không dùng được cho $q$ chẵn?
:::
