---
title: Hàm zeta và các điểm trên các mở rộng
source: content/T4-elliptic-curves/06-curves-finite-fields/06-ecff-zeta.md
source_hash: "c65344ad"
translator: agent
reviewed_by: ""
---

Một đường cong trên $\mathbb{F}_q$ cũng là một đường cong trên mọi mở rộng $\mathbb{F}_{q^n}$. Các số điểm $N_n = \#E(\mathbb{F}_{q^n})$ tạo thành một dãy, và mục này cho thấy một con số duy nhất $a$ xác định toàn bộ dãy đó.

## Các điểm trên các mở rộng

Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$ với vết $a$. Theo chặn Hasse, đa thức $T^2 - aT + q$ có biệt thức $a^2 - 4q \le 0$. Vậy các nghiệm của nó là hai số phức liên hợp $\alpha$ và $\bar{\alpha}$, bằng nhau khi $a^2 = 4q$, với
$$ \alpha + \bar{\alpha} = a , \qquad \alpha\bar{\alpha} = q , \qquad |\alpha| = \sqrt{q} . $$

::: theorem thm:ecff-extension-count (Các điểm trên các mở rộng)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$ với vết $a$, và cho $\alpha$, $\bar{\alpha}$ là các nghiệm của $T^2 - aT + q$. Khi đó với mọi $n \ge 1$,
$$ \#E(\mathbb{F}_{q^n}) = q^n + 1 - \alpha^n - \bar{\alpha}^n . $$ {#eq:ecff-extension-count}
:::

::: proof
Theo @prop:ecff-frobenius-hom (c), $E(\mathbb{F}_{q^n})$ là hạt nhân của $\varphi^n - 1$. Lũy thừa $\varphi^n$ là $(x, y) \mapsto (x^{q^n}, y^{q^n})$, tức tự đồng cấu Frobenius của $E$ xem như một đường cong trên $\mathbb{F}_{q^n}$. Theo @prop:ecff-degree (b) trên $\mathbb{F}_{q^n}$, với $r = -1$ và $s = 1$, tự đồng cấu $\varphi^n - 1$ là tách được. Vậy $\#E(\mathbb{F}_{q^n}) = \deg(\varphi^n - 1)$.

Đa thức $T^2 - aT + q$ là monic với hệ số nguyên, nên phép chia trong $\mathbb{Z}[T]$ cho
$$ T^n - 1 = (T^2 - aT + q)\,g(T) + vT + u $$
với $g \in \mathbb{Z}[T]$ và $u, v \in \mathbb{Z}$. Thay $\varphi$ vào. Các lũy thừa của $\varphi$ giao hoán với nhau, và $\varphi^2 - a\varphi + q = 0$ theo @eq:ecff-char-poly, nên $\varphi^n - 1 = u + v\varphi$. Thay $\alpha$ và $\bar{\alpha}$ vào thì được $\alpha^n - 1 = u + v\alpha$ và $\bar{\alpha}^n - 1 = u + v\bar{\alpha}$. Theo @lem:ecff-char-poly,
$$ \deg(\varphi^n - 1) = u^2 + auv + qv^2 = (u + v\alpha)(u + v\bar{\alpha}) = (\alpha^n - 1)(\bar{\alpha}^n - 1) , $$
vì $(u + v\alpha)(u + v\bar{\alpha}) = u^2 + uv(\alpha + \bar{\alpha}) + v^2\alpha\bar{\alpha}$. Khai triển, với $\alpha^n\bar{\alpha}^n = q^n$, ta được @eq:ecff-extension-count.
:::

Các tổng $t_n = \alpha^n + \bar{\alpha}^n$ là số nguyên. Chúng bắt đầu với $t_0 = 2$ và $t_1 = a$, và thỏa mãn $t_n = a t_{n-1} - q t_{n-2}$, vì $\alpha^2 = a\alpha - q$. Vậy $t_2 = a^2 - 2q$ và $t_3 = a^3 - 3qa$.

Với $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, ta có $a = -3$ và $\alpha = (-3 + i\sqrt{11})/2$. Khi đó $t_2 = 9 - 10 = -1$ và $t_3 = -27 + 45 = 18$. Vậy $\#E(\mathbb{F}_{25}) = 26 + 1 = 27$, như đã đếm ở @sec:ecff-frobenius, và $\#E(\mathbb{F}_{125}) = 126 - 18 = 108$. Đếm trực tiếp trên $\mathbb{F}_{125}$ cũng cho 108. Với $y^2 = x^3 - x$ trên $\mathbb{F}_7$, vết bằng 0, nên $\alpha = i\sqrt{7}$, $t_2 = -14$, và $\#E(\mathbb{F}_{49}) = 50 + 14 = 64$.

## Hàm zeta

Cho $\mathbb{Q}[[T]]$ là vành các chuỗi lũy thừa hình thức với hệ số hữu tỉ. Với một chuỗi $f$ có hệ số tự do bằng 0, đặt $\exp(f) = \sum_{k \ge 0} f^k/k!$. Mỗi hệ số của $\exp(f)$ là một tổng hữu hạn, và $\exp(f + g) = \exp(f)\exp(g)$.

::: definition def:ecff-zeta (Hàm zeta của một đường cong)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$ và $N_n = \#E(\mathbb{F}_{q^n})$. **Hàm zeta của một đường cong** $E$ trên $\mathbb{F}_q$ là chuỗi
$$ Z(E/\mathbb{F}_q, T) = \exp\Big( \sum_{n \ge 1} \frac{N_n}{n} T^n \Big) \in \mathbb{Q}[[T]] . $$
:::

Cùng định nghĩa này dùng được cho mọi đường cong trên $\mathbb{F}_q$. Đường thẳng xạ ảnh có $q^n + 1$ điểm trên $\mathbb{F}_{q^n}$, và chứng minh dưới đây cho thấy hàm zeta của nó là $1/((1 - T)(1 - qT))$.

::: theorem thm:ecff-zeta-rational (Hàm zeta là hữu tỉ)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$ với vết $a$. Khi đó
$$ Z(E/\mathbb{F}_q, T) = \frac{1 - aT + qT^2}{(1 - T)(1 - qT)} . $$ {#eq:ecff-zeta-rational}
Nó thỏa mãn $Z(E/\mathbb{F}_q, 1/(qT)) = Z(E/\mathbb{F}_q, T)$ như các hàm hữu tỉ.
:::

::: proof
Làm việc trong $\mathbb{C}[[T]]$. Với một số phức $c$, đặt $L_c = \sum_{n \ge 1} c^n T^n/n$ và $g = \exp(L_c)$. Đạo hàm của $\exp(f)$ là $f'\exp(f)$, nên $g' = g \sum_{n \ge 1} c^n T^{n-1} = cg/(1 - cT)$. Khi đó $h = (1 - cT)g$ có $h' = -cg + (1 - cT)g' = 0$ và hệ số tự do bằng 1, nên $h = 1$ và $\exp(L_c) = 1/(1 - cT)$.

Theo @thm:ecff-extension-count, $\sum_n N_n T^n/n = L_q + L_1 - L_\alpha - L_{\bar{\alpha}}$. Vì $\exp$ biến tổng thành tích,
$$ Z(E/\mathbb{F}_q, T) = \frac{(1 - \alpha T)(1 - \bar{\alpha}T)}{(1 - T)(1 - qT)} , $$
và $(1 - \alpha T)(1 - \bar{\alpha}T) = 1 - aT + qT^2$. Với khẳng định cuối, nhân cả tử số lẫn mẫu số của $Z(E/\mathbb{F}_q, 1/(qT))$ với $qT^2$. Tử số trở thành $qT^2 - aT + 1$, và mẫu số trở thành $(qT - 1)(T - 1)$.
:::

Vậy toàn bộ dãy $N_1, N_2, \dots$ được mã hóa bởi $N_1$. Với $y^2 = x^3 - x$ trên $\mathbb{F}_7$, hàm zeta là $(1 + 7T^2)/((1 - T)(1 - 7T))$.

## Giả thuyết Riemann cho E

Cho $s$ phức và $T = q^{-s}$, để $\zeta_E(s) = Z(E/\mathbb{F}_q, q^{-s})$ là một hàm của $s$. Nó đóng vai trò của [[riemann-zeta-function|hàm zeta Riemann]]. Phương trình hàm của @thm:ecff-zeta-rational liên hệ $s$ với $1 - s$, vì $1/(q \cdot q^{-s}) = q^{-(1 - s)}$.

Các không điểm của $\zeta_E$ là các $s$ với $1 - \alpha q^{-s} = 0$ hoặc $1 - \bar{\alpha}q^{-s} = 0$, tức là $q^s = \alpha$ hoặc $q^s = \bar{\alpha}$. Vì $|q^s| = q^{\operatorname{Re} s}$ và $|\alpha| = |\bar{\alpha}| = \sqrt{q}$, mọi không điểm đều có $\operatorname{Re} s = \tfrac12$. Đây là bản tương tự của [[riemann-hypothesis|giả thuyết Riemann]]. Nó tương đương với chặn Hasse. Nếu $a^2 > 4q$ thì các nghiệm của $T^2 - aT + q$ sẽ là hai số thực phân biệt có tích bằng $q$, nên một trong hai nghiệm sẽ có giá trị tuyệt đối lớn hơn $\sqrt{q}$. @fig:ecff-roots cho thấy các nghiệm ứng với các vết xuất hiện trên $\mathbb{F}_5$.

::: figure fig:ecff-roots {fig=t4-ecff-roots width=0.7}
18 nghiệm $\alpha$, $\bar{\alpha}$ của $T^2 - aT + 5$ ứng với chín vết $a = -4, \dots, 4$ được phép trên $\mathbb{F}_5$, trong mặt phẳng phức. Tất cả nằm trên đường tròn bán kính $\sqrt{5}$, và cặp nghiệm ứng với $a$ có phần thực $a/2$. Cặp $(-3 \pm i\sqrt{11})/2$ của $y^2 = x^3 + x + 1$ được đánh dấu.
:::

Weil đã chứng minh các khẳng định tương tự cho mọi đường cong xạ ảnh trơn $C$ giống $g$ trên $\mathbb{F}_q$. Hàm zeta có dạng $P(T)/((1 - T)(1 - qT))$, trong đó $P \in \mathbb{Z}[T]$ có bậc $2g$ và các nghiệm của nó có giá trị tuyệt đối $1/\sqrt{q}$. Với $g = 1$, đây là @thm:ecff-zeta-rational cùng với chặn Hasse. Năm 1949, Weil phỏng đoán các khẳng định tương tự cho các đa tạp ở mọi số chiều [@weil1949]. Bernard Dwork chứng minh tính hữu tỉ vào năm 1960, và Pierre Deligne chứng minh bản tương tự của giả thuyết Riemann vào năm 1974.

::: check chk:ecff-zeta
1. Hãy tìm $\#E(\mathbb{F}_{125})$ của $y^2 = x^3 - x$, đường cong có 8 điểm trên $\mathbb{F}_5$.
2. Một đường cong trên $\mathbb{F}_5$ có $\alpha = 2 + i$. Nó có bao nhiêu điểm trên $\mathbb{F}_5$ và trên $\mathbb{F}_{25}$?
3. Hãy viết $Z(E/\mathbb{F}_5, T)$ của $y^2 = x^3 + x + 1$.
:::
