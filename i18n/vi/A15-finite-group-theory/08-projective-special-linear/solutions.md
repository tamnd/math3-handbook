---
title: "Lời giải"
source: content/A15-finite-group-theory/08-projective-special-linear/solutions.md
source_hash: "c92c20d6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pslq-opening
1. Có $(25 - 1)(25 - 5)/4 = 120$ ma trận. Vì $M$ và $-M$ cho cùng một ánh xạ, có 60 ánh xạ.
2. Sáu phần tử, là mọi lũy thừa khác 1. Mỗi 7-nhóm con Sylow chứa sáu phần tử cấp 7, và hai nhóm con khác nhau không có chung phần tử nào như thế. Vậy số 7-nhóm con Sylow là $48/6 = 8$.
3. Ba vectơ khác không trong hạt nhân của $f$.
:::

::: answer chk:pslq-orders
1. Với $q = 2, 3, 5, 8, 9$. Số ma trận vô hướng là $\gcd(3, q - 1)$, và số này bằng 3 với $q = 4$ và $q = 7$.
2. Các bình phương khác 0 modulo 7 là 1, 2, 4. Ánh xạ $x \mapsto 3x$ có định thức 3, nên nó không thuộc $\mathrm{PSL}_2(7)$. Ánh xạ $x \mapsto -1/x$ có một ma trận với các hàng $(0, -1)$ và $(1, 0)$ và định thức 1, nên nó thuộc nhóm này.
3. Trường này có 6 tự đẳng cấu, vì $64 = 2^6$. Ánh xạ $\varphi^2$ là $x \mapsto x^4$. Các nghiệm của $x^4 - x$ là bốn phần tử của một trường con $\mathbb{F}_4$. Chúng nằm trong $\mathbb{F}_{64}$, vì $x^3 = 1$ có ba nghiệm trong một nhóm cyclic cấp 63.
:::

::: answer chk:pslq-transvections
1. Có. Đa thức đặc trưng là $x^2 - 2x + 1 = (x - 1)^2$. Vậy $N = M - 1 \ne 0$ thỏa mãn $N^2 = 0$. Ảnh của nó là một đường thẳng $\langle a \rangle$ nằm trong hạt nhân của nó, nên $Nv = f(v)a$ với $f(a) = 0$.
2. Chẳng hạn $u_{21}(4)\,u_{12}(3)\,u_{21}(2)\,u_{12}(1)$. Tích của hai ma trận đầu có các hàng $(1, 3)$, $(4, 3)$. Tích của hai ma trận cuối có các hàng $(1, 1)$, $(2, 3)$. Nhân hai tích này, ta được các hàng $(7, 10)$ và $(10, 13)$, tức là $(2, 0)$ và $(0, 3)$ modulo 5.
3. Không có $s$ nào với $s^2 \ne 1$, vì $1^2 = 2^2 = 1$ trong $\mathbb{F}_3$.
:::

::: answer chk:pslq-iwasawa
1. Nhóm con ổn định là $S_3$, và nhóm con chuẩn tắc abel duy nhất khác 1 của nó là $A_3$. Các nhóm con liên hợp của $A_3$ chỉ sinh ra $A_4$, nên điều kiện 2 không đúng. Điều kiện 3 cũng không đúng, vì các hoán tử của $S_4$ là hoán vị chẵn.
2. Các dạng tuyến tính $f$ với $f(a) = 0$ tạo thành một không gian có số chiều 2. Vậy $|A_x| = 3^2 = 9$.
3. Theo @thm:pslq-simple, một nhóm con chuẩn tắc là cả nhóm hoặc là một nhóm các ma trận vô hướng. Trong $\mathrm{SL}_2(5)$, các ma trận vô hướng là $1$ và $-1$. Vậy có ba nhóm con chuẩn tắc, có cấp 1, 2 và 120. Trong $\mathrm{SL}_3(4)$, các ma trận vô hướng tạo thành một nhóm cấp 3. Vậy cũng có ba nhóm con chuẩn tắc, có cấp 1, 3 và 60480.
:::

::: answer chk:pslq-flags
1. Có $1 \cdot 4 \cdot 13 = 52$ cờ. Trong $B$ chỉ có một 3-nhóm con Sylow, vì $U$ chuẩn tắc trong $B$.
2. Trong cột 1, phần tử khác 0 thấp nhất nằm ở hàng 2, nên $w(1) = 2$. Cộng cột 1 vào cột 2, ta được cột $(1, 0, 0)$, nên $w(2) = 1$ và $w(3) = 3$. Đây là một ô có 16 phần tử.
3. Chỉ với $w = 1$. Một nhóm con chứa ma trận đơn vị, là một phần tử của $B$, và các ô rời nhau.
:::

::: answer chk:pslq-isomorphisms
1. Nhóm con ổn định có cấp $360/6 = 60$. Trong $A_6$, nó là nhóm các hoán vị chẵn của năm chữ cái còn lại, nên nó đẳng cấu với $A_5$.
2. Trong Bước 1, tính đơn loại trừ ba khả năng: một 7-nhóm con Sylow chuẩn tắc, một hạt nhân khác 1 của tác động, và một nhóm con $G \cap A_8$ chỉ số 2. Trong Bước 3, nó loại trừ một nhóm con chuẩn tắc chỉ số 3.
3. Với một phép co dịch $g$, ánh xạ $g - 1$ có hạng 1. Ở đây hạng là 2.
:::

::: answer chk:pslq-subgroups
1. Ở đây $q = 9$ và $d = 2$, nên $5 = (q + 1)/d$. Các nhóm này thuộc loại thứ ba, và có $9 \cdot 8/2 = 36$ nhóm.
2. Có. $\mathrm{PSL}_2(2) \cong S_3$ chứa $A_3$ với chỉ số 2, và $\mathrm{PSL}_2(3) \cong A_4$ chứa $V_4$ với chỉ số 3.
3. Nó cho cấp $N = (p^2 - 1)/2$ của $H$. Số này lớn hơn $(p + 1)/2$, cận trên cho cấp của các nhóm con ổn định, và nó không chia hết cho $p$.
:::

::: answer chk:pslq-automorphisms
1. Với $q = 8$, ta có $d = 1$ và $f = 3$, nên cấp là $3 \cdot 504 = 1512$. Mỗi tự đẳng cấu đều là tự đẳng cấu trong đúng khi $d = f = 1$. Điều này chỉ xảy ra với $q = 2$.
2. Cho $a$ là một cột và $f$ là một hàng. Khi đó $g = 1 + af$, và $(g^T)^{-1} = 1 - f^Ta^T$. Vậy tâm là $\langle f^T \rangle$, và trục gồm các vectơ $v$ với $a^Tv = 0$. Điểm và siêu phẳng đã đổi vai trò cho nhau.
3. Nó không bảo toàn tổng. Chẳng hạn $\tau(1 + 1) = 32 = 4$, nhưng $\tau(1) + \tau(1) = 2$. Vậy $\tau$ không chuẩn hóa nhóm các phép tịnh tiến.
:::

::: answer chk:pslq-computing
1. Có $(3^4 - 1)/2 = 40$ điểm và $80$ vectơ khác không. Thương là số ma trận vô hướng trong $\mathrm{SL}_4(3)$, tức là $\gcd(4, 2) = 2$.
2. Chia cho tọa độ khác 0 cuối cùng. Ta được $(1, 2, 0) \cdot 3 = (3, 1, 0)$, còn $(3, 1, 0)$ giữ nguyên. Vậy hai vectơ thuộc cùng một điểm.
3. $(1 - 0.907)^2 \approx 0.0086$.
:::

## Bài tập

::: solution exr:pslq-psl33
Theo @thm:pslq-orders, cấp là $3^3(3^2 - 1)(3^3 - 1) = 27 \cdot 8 \cdot 26 = 5616$, vì $\gcd(3, 2) = 1$. Với các nhóm thay phiên, ta có $7!/2 = 2520$ và $8!/2 = 20160$, nên 5616 không phải là cấp của nhóm nào trong đó. Với $\mathrm{PSL}_2(q)$ và $q$ lẻ, cấp là $q(q^2 - 1)/2$. Số này tăng theo $q$, và nó là $3420$ với $q = 19$ và $6072$ với $q = 23$. Không có lũy thừa nguyên tố lẻ nào nằm giữa 19 và 23. Với $q$ chẵn, cấp là $4080$ với $q = 16$ và $32736$ với $q = 32$.
:::

::: solution exr:pslq-center-sl45
Theo @lem:pslq-points, tâm gồm các ma trận $\lambda 1$ với $\lambda^4 = 1$. Trong $\mathbb{F}_5$, cả bốn phần tử khác 0 đều thỏa mãn điều này. Vậy tâm là $\{\lambda 1 : \lambda = 1, 2, 3, 4\}$, và nó là nhóm cyclic cấp 4, sinh bởi $2 \cdot 1$. Do đó $|\mathrm{SL}_4(5)| = 4\,|\mathrm{PSL}_4(5)|$.
:::

::: solution exr:pslq-transvection-inverse
1. Theo @eq:pslq-rules, $t_{a,f}\,t_{a,-f} = t_{a,0} = 1$. Theo cùng cách ấy, $t_{a,f}^k = t_{a,kf}$. Ánh xạ này bằng 1 khi và chỉ khi $kf = 0$, tức là khi và chỉ khi $p$ chia hết $k$.
2. Giả sử $f(v)a = g(v)b$ với mọi $v$. Vì $f \ne 0$, có một $v$ với $f(v) \ne 0$, và khi đó $a$ là một bội của $b$. Vậy $b = ca$ với $c \ne 0$, và $f(v) = cg(v)$ với mọi $v$. Do đó điều kiện là $b = ca$ và $g = c^{-1}f$ với một $c \in \mathbb{F}_q^\times$ nào đó. Ngược lại, các cặp như thế cho cùng một ánh xạ.
:::

::: solution exr:pslq-lines
Có $(q^3 - 1)/(q - 1) = q^2 + q + 1$ không gian con $L$ có số chiều 1. Mỗi không gian con này có $q^3/q = q^2$ lớp kề $v + L$ khác nhau. Vậy có $q^2 + q + 1$ đường thẳng đi qua 0 và tất cả $q^2(q^2 + q + 1)$ đường thẳng. Với $q = 2$, ta được 7 và 28. Với $q = 3$, ta được 13 và 117.
:::

::: solution exr:pslq-sl23
1. Nếu $M^2 = 1$, thì $(M - 1)(M + 1) = 0$. Vì $1 \ne -1$ trong $\mathbb{F}_3$, không gian là tổng trực tiếp của các không gian riêng ứng với $1$ và $-1$. Định thức bằng 1, nên cả hai số chiều không thể cùng bằng 1. Do đó $M = 1$ hoặc $M = -1$.
2. Nghịch ảnh $Q$ có cấp 8 và chứa $-1$. Cho $M \in Q$ với $M \ne 1, -1$. Ảnh của nó có cấp 2, nên $M^2 = 1$ hoặc $M^2 = -1$, và theo phần 1, $M^2 = -1$. Các ma trận
$$
I = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad J = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}
$$
có định thức 1, và $I^2 = J^2 = -1$. Vậy ảnh của chúng là hai phần tử cấp 2 khác nhau trong $A_4$, và chúng nằm trong nhóm con chuẩn tắc cấp 4. Do đó $I, J \in Q$. Ta tính được $IJ = \begin{pmatrix} -1 & 1 \\ 1 & 1 \end{pmatrix}$ và $JI = -IJ$. Đây là các hệ thức của $Q_8$, và $Q = \{1, -1, I, -I, J, -J, IJ, -IJ\}$.
3. Nhóm $G/Q$ có cấp 3, nên nó là abel, và $G' \le Q$. Hoán tử của $I$ và $J$ là $-1$, nên $-1 \in G'$. Ảnh của $G'$ trong $A_4$ là nhóm con hoán tử của $A_4$, có cấp 4. Vậy $|G'| = 8$, và $G' = Q$.
:::

::: solution exr:pslq-transvection-classes
Với $n = 2$, trục của một phép co dịch chứa tâm của nó, và cả hai có số chiều 1. Vậy chúng bằng nhau. Theo @eq:pslq-rules, các phép co dịch có tâm $\langle a \rangle$ cùng với 1 tạo thành một nhóm. Các phần tử của nhóm này được cho bởi các dạng tuyến tính $f$ với $f(a) = 0$, nên cấp của nó là $q$. Có $q + 1$ tâm, nên có $(q + 1)(q - 1) = q^2 - 1$ phép co dịch.

Nhóm $\mathrm{SL}_2(q)$ bắc cầu trên các điểm, nên mỗi phép co dịch liên hợp với một $u_{12}(c)$ nào đó có $c \ne 0$. Giả sử $hu_{12}(c)h^{-1} = u_{12}(c')$. Khi đó $h$ giữ cố định tâm $\langle e_1 \rangle$, nên $h$ là ma trận tam giác trên có các phần tử $s, s^{-1}$ trên đường chéo. Như trong @eq:pslq-commutator-two, ta được $c' = s^2c$. Ngược lại, phép liên hợp bởi $h(s)$ gửi $u_{12}(c)$ tới $u_{12}(s^2c)$. Vậy $u_{12}(c)$ và $u_{12}(c')$ liên hợp với nhau khi và chỉ khi $c'/c$ là một bình phương.

Nếu $q$ chẵn, mỗi phần tử là một bình phương, và có một lớp. Nếu $q$ lẻ, có hai lớp. Với mỗi tâm trong $q + 1$ tâm, mỗi lớp chứa $(q - 1)/2$ phần tử.
:::

::: solution exr:pslq-two-transitive
1. Cho $\langle a \rangle \ne \langle b \rangle$. Mở rộng $a, b$ thành một cơ sở. Ma trận có các cột này gửi $\langle e_1 \rangle, \langle e_2 \rangle$ tới $\langle a \rangle, \langle b \rangle$. Bây giờ cho $n = 2$ và cho $\langle c \rangle$ là một điểm thứ ba. Khi đó $c = \alpha a + \beta b$ với $\alpha, \beta \ne 0$. Ma trận có các cột $\alpha a$ và $\beta b$ gửi $\langle e_1 \rangle, \langle e_2 \rangle, \langle e_1 + e_2 \rangle$ tới ba điểm cho trước.
2. Không gian con sinh bởi ba điểm khác nhau có số chiều 2 hoặc 3, và mỗi phần tử của nhóm bảo toàn số chiều này. Nếu nó bằng 3, thì các vectơ $a, b, c$ của ba điểm mở rộng được thành một cơ sở. Vậy mọi bộ ba như thế nằm trong cùng một quỹ đạo. Nếu nó bằng 2, thì ta lại có $c = \alpha a + \beta b$ với $\alpha, \beta \ne 0$. Mở rộng $\alpha a, \beta b$ thành một cơ sở của $\mathbb{F}_q^n$. Ma trận có các cột này gửi bộ ba $\langle e_1 \rangle, \langle e_2 \rangle, \langle e_1 + e_2 \rangle$ tới bộ ba cho trước. Vậy các bộ ba này cũng tạo thành một quỹ đạo. Loại thứ nhất tồn tại vì $n \ge 3$. Hai quỹ đạo khác nhau ở chỗ các điểm có nằm trên cùng một đường thẳng của không gian xạ ảnh hay không.
:::

::: solution exr:pslq-two-point
1. Vì $G$ là 2-bắc cầu, mỗi nhóm con ổn định của hai điểm liên hợp với $G_{0,\infty}$. Theo @eq:pslq-stabilizers, đây là nhóm các ánh xạ $x \mapsto sx$ với $s \in S$. Nó đẳng cấu với $S$. Các bình phương tạo thành ảnh của ánh xạ $s \mapsto s^2$ của nhóm cyclic $\mathbb{F}_q^\times$, và hạt nhân của ánh xạ này có $d$ phần tử. Vậy $S$ là nhóm cyclic cấp $(q - 1)/d$.
2. Mỗi bộ ba có thể được đưa tới một bộ ba $(\infty, 0, x)$ với $x \in \mathbb{F}_q^\times$. Hai bộ ba như thế nằm trong cùng một quỹ đạo khi và chỉ khi một phần tử của $G_{0,\infty}$ biến bộ này thành bộ kia. Điều này có nghĩa là các số $x$ của chúng nằm trong cùng một lớp kề của $S$ trong $\mathbb{F}_q^\times$. Có $d$ lớp kề. Vậy $G$ là 3-bắc cầu khi và chỉ khi $d = 1$, tức là khi $q$ chẵn.
:::

::: solution exr:pslq-sylow-count
1. Ta dùng quy nạp theo $n$. Với $n = 1$, chỉ có cờ rỗng. Cho $W_1$ là không gian thứ nhất của một cờ đầy đủ được $U$ giữ cố định. Nhóm $U$ tác động lên $q - 1$ vectơ khác không của $W_1$ bằng các vô hướng. Các vô hướng này tạo thành một nhóm có cấp chia hết $q - 1$, nhưng $|U|$ là một lũy thừa của $p$. Vậy $U$ giữ cố định mỗi vectơ $v \in W_1$. Nếu $v$ có một tọa độ $v_j \ne 0$ với $j \ge 2$, thì $u_{1j}(1)v = v + v_je_1 \ne v$. Vậy $W_1 = \langle e_1 \rangle = V_1$. Trên $V/V_1$, nhóm $U$ tác động như toàn bộ nhóm các ma trận tam giác đơn vị trên cỡ $n - 1$. Vậy theo quy nạp, các không gian khác là $V_2, \dots, V_{n-1}$.
2. Nhóm $U$ chuẩn tắc trong $B$, vì nó là hạt nhân của đồng cấu từ $B$ đến $T$ chỉ giữ lại đường chéo. Ngược lại, cho $gUg^{-1} = U$, và cho $F$ là cờ chính tắc. Khi đó $gF$ được $gUg^{-1} = U$ giữ cố định. Theo phần 1, $gF = F$, nên $g \in B$. Do đó số $p$-nhóm con Sylow là $|\mathrm{GL}_n(q) : B|$. Đây là số cờ đầy đủ trong @eq:pslq-flag-count.
:::

::: solution exr:pslq-unipotent
1. Nếu $g - 1$ lũy linh, thì $(g - 1)^4 = g^4 - 1 = 0$, nên cấp của $g$ chia hết 4. Ngược lại, nếu $g^4 = 1$, thì $(g - 1)^4 = 0$. Vậy các phần tử lũy đơn là các phần tử cấp 1, 2 và 4. Theo @ex:pslq-gl3, có $1 + 21 + 42 = 64$ phần tử như thế.
2. Các 2-nhóm con Sylow là các nhóm con liên hợp của $U = B$. Theo @exr:pslq-sylow-count, chúng tương ứng với 21 cờ, và $g$ nằm trong nhóm của một cờ khi và chỉ khi $g$ giữ cố định cờ này. Đặt $N = g - 1$. Một cờ là một cặp $V_1 \subset W$ gồm một điểm và một mặt phẳng.

    *Cấp 4.* Lúc này $N^2 \ne 0$, nên $N$ có hạng 2, và hạt nhân của nó có số chiều 1. Vectơ khác không của một điểm bất động nằm trong $\ker N$, nên có đúng một điểm bất động. Nếu $W$ là một mặt phẳng được $g$ giữ cố định, thì $g$ tác động như phép đồng nhất lên $\mathbb{F}_2^3/W$, một không gian chỉ có một vectơ khác không. Vậy ảnh của $N$ nằm trong $W$, và vì cả hai có số chiều 2 nên chúng bằng nhau. Vậy $g$ giữ cố định nhiều nhất một cờ. Nó giữ cố định ít nhất một cờ, vì nó nằm trong một 2-nhóm con Sylow nào đó.

    *Cấp 2.* Lúc này $g(v) = v + f(v)a$. Các điểm bất động là ba vectơ trong $\ker f$. Các mặt phẳng được $g$ giữ cố định là các mặt phẳng chứa $a$, và có ba mặt phẳng như thế. Điểm $\langle a \rangle$ nằm trong cả ba mặt phẳng. Một điểm bất động khác $\langle b \rangle$ chỉ nằm trong một mặt phẳng trong số đó, là $\langle a, b \rangle = \ker f$. Vậy có $3 + 1 + 1 = 5$ cờ.

    *Các cặp.* Có 21 nhóm $P$, và mỗi nhóm có 8 phần tử, nên có $21 \cdot 8 = 168$ cặp. Đếm theo cách kia, ta được $1 \cdot 21 + 21 \cdot 5 + 42 \cdot 1 = 168$.
:::

::: solution exr:pslq-a5-iwasawa
Nhóm $A_5$ là 2-bắc cầu trên năm điểm, nên nó nguyên thủy theo @prop:prim-two-transitive, và tác động là trung thành. Nhóm con ổn định của một điểm là $A_4$, với nhóm con chuẩn tắc abel $V_4$.

*Điều kiện 2.* Các nhóm con liên hợp của $V_4$ chứa mọi tích của hai chuyển vị rời nhau. Ta có $(1\,2)(3\,4) \cdot (1\,2)(3\,5) = (3\,4)(3\,5)$, và đây là một 3-chu trình. Theo cùng cách ấy, ta được mọi 3-chu trình, và chúng sinh ra $A_5$.

*Điều kiện 3.* Cho $x = (1\,2\,3)$ và $y = (1\,2)(3\,4)$. Khi đó $xyx^{-1} = (2\,3)(1\,4) \ne y$. Vậy hoán tử $[x, y] = xyx^{-1}y^{-1}$ là một phần tử khác 1 của $V_4$. Nhóm con hoán tử là chuẩn tắc, nên nó chứa mọi liên hợp của phần tử này. Đó là mọi tích của hai chuyển vị rời nhau, vì các tích này liên hợp với nhau trong $A_5$. Theo điều kiện 2, chúng sinh ra $A_5$.

Theo @lem:pslq-iwasawa, $A_5$ là nhóm đơn.

Với $A_4$, nhóm con ổn định của một điểm là $A_3$, một nhóm abel, và các nhóm con liên hợp của nó sinh ra $A_4$. Nhưng $A_4$ không hoàn hảo, nên điều kiện 3 không đúng. Với $A_6$, nhóm con ổn định của một điểm là $A_5$. Nó là nhóm đơn, nên nó không có nhóm con chuẩn tắc abel nào khác 1. Bổ đề không áp dụng được cho tác động này. Với tác động lên mười điểm trong chứng minh của @thm:pslq-isomorphisms, bổ đề áp dụng được.
:::

::: solution exr:pslq-involutions
*q chẵn.* Các nhóm cyclic trong @thm:pslq-partition có cấp lẻ $q - 1$ và $q + 1$. Vậy các phần tử cấp 2 là các phần tử khác 1 của các nhóm $U_x$. Do đó có $(q + 1)(q - 1) = q^2 - 1$ phép đối hợp. Chúng là ảnh của các phép co dịch, và các phép co dịch liên hợp với nhau theo @exr:pslq-transvection-classes.

*q lẻ, một lớp.* Cho $M \in \mathrm{SL}_2(q)$ có ảnh là một phép đối hợp. Khi đó $M^2 = 1$ hoặc $M^2 = -1$. Trong trường hợp thứ nhất, $M$ sẽ là $1$ hoặc $-1$, như trong @exr:pslq-sl23. Vậy $M^2 = -1$. Vì $M$ không phải là ma trận vô hướng, có một vectơ $v$ sao cho $v, Mv$ là một cơ sở. Cho $\beta(v)$ là định thức của ma trận có các cột $v, Mv$. Với $v' = av + bMv$, ta có $Mv' = aMv - bv$, nên
$$
\beta(v') = (a^2 + b^2)\beta(v) .
$$
Ta chọn $a, b$ với $a^2 + b^2 = \beta(v)^{-1} = c$. Việc này làm được: mỗi tập trong hai tập $\{a^2\}$ và $\{c - b^2\}$ có $(q + 1)/2$ phần tử, và tổng của hai số này lớn hơn $q$. Vậy hai tập có phần tử chung. Khi đó $h = (v', Mv')$ có định thức 1, và $h^{-1}Mh$ là ma trận có các cột $e_2, -e_1$. Vậy mọi ma trận $M$ như thế liên hợp với nhau trong $\mathrm{SL}_2(q)$.

*q lẻ, số phép đối hợp.* Một nhóm cyclic cấp chẵn có đúng một phần tử cấp 2. Nếu $q \equiv 1 \pmod 4$, thì $(q - 1)/2$ chẵn và $(q + 1)/2$ lẻ. Vậy có một phép đối hợp cho mỗi nhóm trong $q(q + 1)/2$ nhóm con ổn định của hai điểm. Nếu $q \equiv 3 \pmod 4$, thì $(q + 1)/2$ chẵn và $(q - 1)/2$ lẻ. Vậy có $q(q - 1)/2$ phép đối hợp. Với $q = 7$, số này là 21.
:::

::: solution exr:pslq-sylow-dihedral
Cho $G = \mathrm{PSL}_2(q)$, và cho $\varepsilon = \pm 1$ với $q \equiv \varepsilon \pmod 4$. Đặt $m = (q - \varepsilon)/2$, là một số chẵn. Khi đó $|G| = q \cdot (q + \varepsilon)/2 \cdot 2m$, và các nhân tử $q$ và $(q + \varepsilon)/2$ lẻ. Vậy chỉ cần tìm một nhóm con nhị diện $D$ cấp $2m$ trong $G$. Thật vậy, khi đó một 2-nhóm con Sylow của $D$ cũng là một 2-nhóm con Sylow của $G$. Nếu $D = \langle r, s \rangle$ với $r^m = s^2 = 1$ và $srs^{-1} = r^{-1}$, và $2^k$ là lũy thừa lớn nhất của 2 chia hết $m$, thì $\langle r^{m/2^k}, s \rangle$ là nhóm nhị diện cấp $2 \cdot 2^k \ge 4$. Mọi 2-nhóm con Sylow đều liên hợp với nhau.

*Trường hợp* $\varepsilon = 1$. Nhóm cyclic $G_{0,\infty}$ có cấp $m = (q - 1)/2$ và gồm các ánh xạ $r(x) = ax$ với $a \in S$. Cho $s(x) = -1/x$, một phần tử cấp 2 của $G$. Khi đó $srs^{-1}(x) = s(-a/x) = x/a$. Vậy phép liên hợp bởi $s$ biến mỗi phần tử của $G_{0,\infty}$ thành nghịch đảo của nó, và cùng nhau chúng sinh ra một nhóm nhị diện cấp $2m$.

*Trường hợp* $\varepsilon = -1$. Cho $K$ là một trong các trường có $q^2$ phần tử trong chứng minh của @thm:pslq-partition. Các phần tử của nó tác động lên $\mathbb{F}_q^2$. Chọn một vectơ khác không $v$. Ánh xạ $k \mapsto kv$ tuyến tính trên $\mathbb{F}_q$ và đơn ánh, nên nó là song ánh. Vậy ta có thể lấy chính $K$ làm không gian của ta, và $k \in K$ tác động bằng phép nhân. Cho $\sigma(x) = x^q$. Đây là một ánh xạ tuyến tính trên $\mathbb{F}_q$ với $\sigma^2 = 1$, và $\sigma k\sigma^{-1} = k^q$. Nó giữ cố định các phần tử của $\mathbb{F}_q$, và $\sigma \ne 1$. Vậy nó có các giá trị riêng $1$ và $-1$, và $\det \sigma = -1$.

Cũng theo chứng minh ấy, $\det k = k^{q+1}$. Đồng cấu $k \mapsto k^{q+1}$ từ $K^\times$ đến $\mathbb{F}_q^\times$ có hạt nhân cấp $q + 1$, nên ảnh của nó có cấp $q - 1$. Vậy nó là toàn ánh. Chọn $k_0 \in K$ với $k_0^{q+1} = -1$, và cho $s = k_0\sigma$. Khi đó $\det s = (-1)(-1) = 1$. Với $k \in K$ có $k^{q+1} = 1$, ta được $sks^{-1} = k^q = k^{-1}$, vì các phần tử của $K$ giao hoán với nhau. Hơn nữa $s^2 = k_0\sigma k_0\sigma = k_0k_0^q = -1$. Vậy trong $G$, ảnh của $s$ có cấp 2, và phép liên hợp bởi nó biến mỗi phần tử của nhóm cyclic $C_K$ cấp $m = (q + 1)/2$ thành nghịch đảo của phần tử ấy. Ảnh này không nằm trong $C_K$, vì $\sigma \notin K$. Cùng nhau chúng sinh ra một nhóm nhị diện cấp $2m$.
:::

::: solution exr:pslq-inverse-transpose
1. Cho $g$ có các hàng $(a, b)$ và $(c, d)$ với $ad - bc = 1$. Khi đó $g^{-1}$ có các hàng $(d, -b)$ và $(-c, a)$, nên $(g^T)^{-1}$ có các hàng $(d, -c)$ và $(-b, a)$. Ở phía bên kia, $Jg$ có các hàng $(c, d)$ và $(-a, -b)$. Ma trận $J^{-1}$ có các hàng $(0, -1)$ và $(1, 0)$. Vậy $JgJ^{-1}$ có các hàng $(d, -c)$ và $(-b, a)$.
2. Giả sử có một $\tau$ như thế. Cho $P$ là nhóm con ổn định của điểm $\langle e_1 \rangle$ trong $\mathrm{PSL}_n(q)$. Khi đó $\alpha(P) = \tau P\tau^{-1}$ giữ cố định điểm $\tau\langle e_1 \rangle$. Ta chứng minh rằng $\alpha(P)$ không giữ cố định điểm nào. Các phần tử của $P$ đến từ các ma trận có định thức 1 mà cột thứ nhất là một bội của $e_1$. Vậy các phần tử của $\alpha(P)$ đến từ mọi ma trận có định thức 1 mà hàng thứ nhất là một bội của $(1, 0, \dots, 0)$.

    Trong các ma trận này có $u_{j1}(1)$ với $j \ge 2$. Nếu $v$ là một vectơ có $v_1 \ne 0$, thì $u_{j1}(1)v = v + v_1e_j$ có cùng tọa độ thứ nhất với $v$, và nó khác $v$. Vậy nó không phải là một bội của $v$, và $\langle v \rangle$ không được giữ cố định. Trong các ma trận này cũng có các ma trận với một khối thuộc $\mathrm{SL}_{n-1}(q)$ ở các hàng và các cột $2, \dots, n$. Vì $n - 1 \ge 2$, nhóm này bắc cầu trên các điểm của $\langle e_2, \dots, e_n \rangle$ theo @lem:pslq-points, và có ít nhất ba điểm như thế. Vậy các điểm có $v_1 = 0$ cũng không được giữ cố định.

    Các tự đẳng cấu trong, tự đẳng cấu chéo và tự đẳng cấu trường đến từ các hoán vị của các điểm. Một tích của chúng cũng có dạng này, nên $\alpha$ không phải là một tích như thế.
:::

::: solution exr:pslq-m10
Cho $G = \mathrm{PSL}_2(9)$.

1. Cho $K$ là một trường có 81 phần tử nằm trong vành các ma trận $2 \times 2$ trên $\mathbb{F}_9$, như trong chứng minh của @thm:pslq-partition. Nhóm $K^\times$ là nhóm cyclic cấp 80, và nó chứa 8 vô hướng khác 0. Vậy ảnh của nó trong $\mathrm{PGL}_2(9)$ là nhóm cyclic cấp 10.
2. Một phần tử của $M_{10}$ nằm ngoài $G$ có dạng $h = g\varphi$, trong đó $g$ đến từ một ma trận $M$ có định thức $\Delta$ không phải là một bình phương. Cho $\bar{M}$ là ma trận gồm lũy thừa bậc ba của các phần tử của $M$. Khi đó $h^2$ đến từ $M\bar{M}$. Giả sử $h^2 = 1$, tức là $M\bar{M} = \lambda 1$. Lấy định thức, ta được $\Delta^4 = \lambda^2$. Vì $\Delta$ là một lũy thừa bậc lẻ của phần tử sinh $\zeta$ cấp 8, ta có $\Delta^4 = \zeta^4 = -1$. Vậy $\lambda^2 = -1$. Mặt khác, $\bar{M} = \lambda M^{-1}$, nên $\bar{M}M = \lambda 1$. Nếu ta lấy lũy thừa bậc ba của mọi phần tử trong $M\bar{M} = \lambda 1$, ta được $\bar{M}M = \lambda^3 1$. Vậy $\lambda^3 = \lambda$ và $\lambda^2 = 1$, một mâu thuẫn.
3. Nhóm $S_6$ không có phần tử cấp 10, vì một phần tử như thế cần một 5-chu trình và một 2-chu trình, tức là ít nhất 7 chữ cái. Giả sử $h \in M_{10}$ có cấp 10. Theo @thm:pslq-partition, một phần tử của $G$ có cấp 1, 2, 3, 4 hoặc 5, nên $h \notin G$. Khi đó $h^5$ là một phần tử cấp 2 nằm ngoài $G$, trái với phần 2. Vậy $\mathrm{PGL}_2(9)$ không đẳng cấu với nhóm nào trong hai nhóm kia. Cuối cùng, mọi phần tử cấp 2 của $M_{10}$ nằm trong nhóm con $G \ne M_{10}$. Nhóm $S_6$ được sinh bởi các chuyển vị của nó, tức là bởi các phần tử cấp 2. Vậy $S_6 \not\cong M_{10}$.
:::

::: solution exr:pslq-subgroups-seven
Cho $G = \mathrm{GL}_3(2)$, và cho $H$ là một nhóm con.

*Trường hợp 1: 7 chia hết $|H|$.* Nếu $H$ chỉ có một 7-nhóm con Sylow $P$, thì $P \le H \le N_G(P)$, và $N_G(P)$ có cấp 21. Vậy $H = P$ hoặc $H = N_G(P)$. Nếu không, $H$ có tám 7-nhóm con Sylow, và 8 chia hết $|H|$. Vậy $|H| = 56$ hoặc $168$. Một nhóm con chỉ số 3 sẽ cho một đồng cấu không tầm thường từ nhóm đơn $G$ đến $S_3$, và không có đồng cấu nào như thế. Vậy $H = G$. Các nhóm $P$ liên hợp với nhau, và các chuẩn hóa tử của chúng cũng vậy. Mỗi loại có 8 nhóm.

*Trường hợp 2: 7 không chia hết $|H|$.* Khi đó $|H|$ chia hết 24. Ta xét các quỹ đạo của $H$ trên bảy vectơ khác không. Độ dài của chúng chia hết 24 và khác 7. Giả sử $H$ không giữ cố định vectơ khác không nào. Tổng các độ dài là 7, nên có một độ dài lẻ, và nó bằng 3. Cho $\{a, b, c\}$ là quỹ đạo này. Khi đó $H$ giữ cố định $a + b + c$, nên $a + b + c = 0$. Do đó $\{0, a, b, c\}$ là một mặt phẳng được $H$ giữ cố định.

Vậy $H$ nằm trong nhóm con ổn định $G_W$ của một mặt phẳng hoặc trong nhóm con ổn định $G_v$ của một vectơ. Cả hai có cấp $168/7 = 24$. Nhóm $G_W$ hoán vị bốn vectơ nằm ngoài $W$. Chúng sinh ra cả không gian, nên tác động là trung thành, và $G_W \cong S_4$. Tự đẳng cấu $g \mapsto (g^T)^{-1}$ đổi chỗ hai loại nhóm con ổn định, nên $G_v \cong S_4$.

*Các lớp trong trường hợp 2.* Các nhóm con của $S_4$ có các kiểu $1$, $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/4$, $V_4$, $S_3$, $D_4$, $A_4$, $S_4$. Ta xét lần lượt từng kiểu.

1. Có một nhóm con tầm thường. Cả 21 phép đối hợp đều là các phép co dịch, và chúng liên hợp với nhau theo @thm:pslq-perfect. Vậy có một lớp gồm 21 nhóm $\mathbb{Z}/2$.
2. Các nhóm $\mathbb{Z}/3$ là các 3-nhóm con Sylow. Chúng liên hợp với nhau, và có $56/2 = 28$ nhóm. Vậy mỗi chuẩn hóa tử có cấp $168/28 = 6$. Một nhóm con $S_3$ nằm trong chuẩn hóa tử của nhóm con cấp 3 của nó, nên nó bằng chuẩn hóa tử này. Các nhóm $G_W \cong S_4$ chứa những nhóm con như thế, nên cả 28 chuẩn hóa tử đều là các nhóm $S_3$. Do đó có một lớp gồm 28 nhóm $S_3$.
3. Một phần tử $g$ cấp 4 được cho bởi một cơ sở $v, Nv, N^2v$ với $N = g - 1$, xem @ex:pslq-gl3. Với hai cơ sở bất kỳ, có một phần tử của $G$ gửi cơ sở này tới cơ sở kia. Vậy 42 phần tử cấp 4 liên hợp với nhau, và có một lớp gồm $42/2 = 21$ nhóm $\mathbb{Z}/4$.
4. Các nhóm $D_4$ là các 2-nhóm con Sylow. Có một lớp gồm 21 nhóm.
5. Mỗi nhóm $V_4$ nằm trong một 2-nhóm con Sylow, nên sai khác phép liên hợp, nó nằm trong $U$. Nhóm $U \cong D_4$ có hai nhóm con $V_4$. Một nhóm gồm 1 và các phép co dịch có tâm $V_1$, nhóm kia gồm 1 và các phép co dịch có trục $V_2$. Nhóm thứ nhất chỉ giữ cố định một vectơ khác không, còn nhóm thứ hai giữ cố định ba vectơ khác không của $V_2$. Vậy chúng không liên hợp với nhau. Loại thứ nhất ứng với 7 vectơ và loại thứ hai ứng với 7 mặt phẳng. Vậy có hai lớp, mỗi lớp gồm 7 nhóm.
6. Cho $H$ là một nhóm con $A_4$ hoặc $S_4$, và cho $V_4 \le H$ là nhóm con chuẩn tắc cấp 4 của nó. Khi đó $H$ giữ cố định vectơ hoặc mặt phẳng ứng với $V_4$. Vậy $H$ nằm trong $G_v$ hoặc $G_W$, một nhóm $S_4$. Nó là chính nhóm này hoặc là nhóm con $A_4$ duy nhất của nhóm này. Vậy có hai lớp nhóm $S_4$ và hai lớp nhóm $A_4$, mỗi lớp gồm 7 nhóm.

| kiểu | $1$ | $\mathbb{Z}/2$ | $\mathbb{Z}/3$ | $\mathbb{Z}/4$ | $V_4$ | $S_3$ | $\mathbb{Z}/7$ | $D_4$ | $A_4$ | cấp 21 | $S_4$ | $G$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| số lớp | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 2 | 1 |
| số nhóm | 1 | 21 | 28 | 21 | 14 | 28 | 8 | 21 | 14 | 8 | 14 | 1 |

Có 15 lớp và 179 nhóm con. Một chương trình của chương này tìm được đúng các con số ấy.
:::

::: solution exr:pslq-generating
1. Nếu $g' = kgk^{-1}$, thì $(g, h) \mapsto (g', khk^{-1})$ là một song ánh từ tập các cặp sinh ra nhóm mà phần tử thứ nhất là $g$ đến tập các cặp sinh ra nhóm mà phần tử thứ nhất là $g'$. Vậy ta lấy một $g$ từ mỗi lớp, đếm các $h$, rồi nhân với cỡ của lớp. Theo cùng cách ấy, tâm hóa tử của $g$ tác động lên các phần tử $h$. Vậy ta chỉ thử một $h$ từ mỗi quỹ đạo của nó, rồi nhân với độ dài của quỹ đạo.

    | $p$ | 2 | 3 | 5 | 7 | 11 | 13 |
    | --- | --- | --- | --- | --- | --- | --- |
    | $m(p)$ | 18 | 96 | 2280 | 19152 | 335280 | 1081080 |
    | $\pi(p)$ | 0.5000 | 0.6667 | 0.6333 | 0.6786 | 0.7697 | 0.9066 |

    | $p$ | 17 | 19 | 23 | 29 | 31 |
    | --- | --- | --- | --- | --- | --- |
    | $m(p)$ | 5542272 | 10738800 | 34986864 | 141897000 | 212337600 |
    | $\pi(p)$ | 0.9248 | 0.9181 | 0.9489 | 0.9565 | 0.9590 |

2. Một tự đẳng cấu giữ cố định $g$ và $h$ thì giữ cố định mỗi phần tử của nhóm mà chúng sinh ra. Vậy một tự đẳng cấu khác 1 di chuyển mỗi cặp sinh ra nhóm, và mọi quỹ đạo của $\operatorname{Aut}(G)$ trên các cặp này có $|\operatorname{Aut}(G)|$ phần tử. Theo @thm:pslq-aut-two với $f = 1$, số này là $p(p^2 - 1)$ với mỗi số nguyên tố $p$. Các thương với $p = 5, 7, 11, 13$ là $19, 57, 254, 495$.
3. Theo phần 2, số lớp là $2280/120 = 19$ với $A_5 \cong \mathrm{PSL}_2(5)$.
:::

::: solution exr:pslq-lean-card
```lean
import Mathlib.LinearAlgebra.Matrix.SpecialLinearGroup
import Mathlib.Data.ZMod.Basic

open Matrix

theorem card_sl23 :
    Fintype.card (SpecialLinearGroup (Fin 2) (ZMod 3)) = 24 := by
  decide +kernel
```

Kiểu này là một kiểu con của kiểu gồm $3^4 = 81$ ma trận, và Lean xét từng ma trận và tính định thức. Với `+kernel`, phần lõi (kernel) của Lean trực tiếp làm phép tính này. Với các trường lớn hơn, việc đếm mọi ma trận trở nên chậm, và công thức của @thm:pslq-orders là cách tốt hơn.
:::
