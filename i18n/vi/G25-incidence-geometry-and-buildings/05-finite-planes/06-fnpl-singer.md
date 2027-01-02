---
title: "Mặt phẳng cyclic và tập hiệu"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/06-fnpl-singer.md
source_hash: "3d6d093a"
translator: agent
reviewed_by: ""
---

Trong @ex:fnpl-seven, các đường thẳng của mặt phẳng cấp $2$ là các tập $\{i, i + 1, i + 3\}$ modulo $7$. Vậy ánh xạ $i \mapsto i + 1$ là một phép cộng tuyến, và phép cộng tuyến này chuyển cả bảy điểm theo một chu trình. Trong mục này, ta chỉ ra rằng mỗi mặt phẳng $\mathbf{P}^2(\mathbb{F}_q)$ có một phép cộng tuyến như vậy. Sau đó ta đảo ngược câu hỏi: những tập số nguyên modulo $n^2 + n + 1$ nào cho các mặt phẳng theo cách này? Một định lý của Marshall Hall cho một điều kiện mạnh, và định lý này loại trừ một mặt phẳng cyclic cấp $10$ bằng một phép tính ngắn.

## Chu trình Singer

Cho $q$ là một lũy thừa của số nguyên tố và $d \ge 1$. Theo @thm:ffld-existence, có một trường $K$ có $q^{d + 1}$ phần tử, và theo @thm:ffld-subfields, trường này có đúng một trường con $F$ có $q$ phần tử. Khi đó $K$ là một không gian vectơ số chiều $d + 1$ trên $F$, vì $|K| = q^{d + 1}$. Vậy ta có thể lấy $K$ làm không gian $F^{d + 1}$, và các điểm của nó là các tập $F^\times x$ với $x \in K^\times$. Một siêu phẳng là một không gian con của $K$ có số chiều $d$ trên $F$. Với $a \in K^\times$, ánh xạ $m_a(x) = a x$ là $F$-tuyến tính và khả nghịch, nên ánh xạ này cho một phép biến đổi xạ ảnh của $\mathbf{P}(K) = \mathbf{P}^d(\mathbb{F}_q)$.

::: theorem thm:fnpl-singer (Định lý Singer) {lean="none: this library has not stated it yet"}
Cho $q$ là một lũy thừa của số nguyên tố, $d \ge 1$, và $v = (q^{d + 1} - 1)/(q - 1)$. Các ánh xạ $m_a$ cho một tác động của nhóm $K^\times / F^\times$ trên $\mathbf{P}^d(\mathbb{F}_q)$. Nhóm này là nhóm cyclic cấp $v$. Nhóm này tác động chính quy trên các điểm, và tác động chính quy trên các siêu phẳng.
:::

Một phần tử sinh của $K^\times / F^\times$, xem như một phép cộng tuyến của $\mathbf{P}^d(\mathbb{F}_q)$, là một **chu trình Singer**. Với $d = 2$, định lý và chứng minh dưới đây là Định lý 15.5 trong các bài giảng của Moorhouse [@moorhouse2007], và cách dựng là của James Singer. "Chính quy" nghĩa là với hai điểm $X, Y$, có đúng một phần tử của nhóm biến $X$ thành $Y$, và điều tương tự đúng cho các siêu phẳng.

::: proof
Ta có $m_a m_b = m_{ab}$. Ánh xạ $m_a$ cố định mỗi điểm nếu $a \in F^\times$. Vậy $F^\times x \mapsto F^\times a x$ là một tác động của nhóm thương $K^\times / F^\times$. Theo @prop:ffld-generators, nhóm $K^\times$ là nhóm cyclic, nên nhóm thương của nó cũng là nhóm cyclic. Cấp của nhóm thương là $(q^{d + 1} - 1)/(q - 1) = v$.

*Các điểm.* Cho $X = F^\times x$ và $Y = F^\times y$ là các điểm. Lớp của $a$ biến $X$ thành $Y$ khi và chỉ khi $a x \in F^\times y$, tức là $a \in F^\times y x^{-1}$. Vậy có đúng một phần tử của $K^\times / F^\times$ biến $X$ thành $Y$.

*Các siêu phẳng.* Cho $H$ là một siêu phẳng, và giả sử $a H = H$. Đặt $L = \{c \in K : c H \subseteq H\}$. Tập này chứa $F$ và $a$, và đóng với phép cộng và phép nhân. Với $c \in L$ và $c \ne 0$, ánh xạ $m_c$ là đơn ánh, nên $c H$ có số phần tử bằng số phần tử của $H$, và $c H = H$. Khi đó $c^{-1} H = H$ và $c^{-1} \in L$. Vậy $L$ là một trường con của $K$ chứa $F$. Cho $m$ là số chiều của $L$ trên $F$, nên $|L| = q^m$. Bây giờ $H$ là một không gian vectơ trên $L$, nên $q^d = |H|$ là một lũy thừa của $q^m$, và $m$ chia hết $d$. Tương tự, $K$ là một không gian vectơ trên $L$, và $m$ chia hết $d + 1$. Vậy $m = 1$, $L = F$ và $a \in F^\times$. Vậy chỉ có phần tử đơn vị của $K^\times / F^\times$ cố định $H$, và quỹ đạo của $H$ có $v$ phần tử. Một siêu phẳng là hạt nhân của một dạng tuyến tính khác $0$, và hai dạng có cùng hạt nhân khi và chỉ khi dạng này là một bội khác $0$ của dạng kia. Vậy có $(q^{d + 1} - 1)/(q - 1) = v$ siêu phẳng. Quỹ đạo của $H$ chứa tất cả các siêu phẳng đó, và tác động là chính quy.
:::

Bây giờ cho $d = 2$. Khi đó $v = q^2 + q + 1$, và các siêu phẳng là các đường thẳng. Cho $\alpha$ là một phần tử sinh của $K^\times$. Cấp của $\alpha$ là $q^3 - 1 = v (q - 1)$, nên $\alpha^k \in F^\times$ khi và chỉ khi $v$ chia hết $k$. Vậy các điểm $P_i = F^\times \alpha^i$ với $i \in \mathbb{Z}/v$ là mọi điểm, mỗi điểm đúng một lần. Chu trình Singer $m_\alpha$ biến $P_i$ thành $P_{i + 1}$. Cố định một đường thẳng $L_0$, và đặt $D = \{i : P_i \in L_0\}$. Đường thẳng $m_\alpha^j(L_0)$ gồm các điểm $P_{i + j}$ với $i \in D$. Vậy khi các điểm được đánh số bởi $\mathbb{Z}/v$, các đường thẳng là các tập
$$ D + j = \{ i + j : i \in D \} , \qquad j \in \mathbb{Z}/v . $$
Chương trình tính $D$ theo cách này. Với $q = 2$, chương trình tìm được $\{1, 2, 4\}$ modulo $7$, và với $q = 3$, chương trình tìm được $\{0, 1, 3, 9\}$ modulo $13$.

## Tập hiệu phẳng

Tập $D$ có một tính chất mà ta có thể kiểm tra mà không cần trường. Hai điểm $0$ và $r \ne 0$ nằm trên đúng một đường thẳng $D + j$. Vậy có đúng một cặp phần tử của $D$ có hiệu $r$. Tính chất này dẫn tới định nghĩa sau.

::: definition def:fnpl-difference-set (Tập hiệu phẳng) {lean="none: this library has not stated it yet"}
Cho $n \ge 2$ và $v = n^2 + n + 1$. Một tập $D \subseteq \mathbb{Z}/v$ có $n + 1$ phần tử là một **tập hiệu phẳng** cấp $n$ nếu mỗi $r \ne 0$ trong $\mathbb{Z}/v$ bằng $d_1 - d_2$ với đúng một cặp $(d_1, d_2)$ gồm các phần tử của $D$. Với $j \in \mathbb{Z}/v$, tập $D + j$ là một *bản tịnh tiến* của $D$, và với một số nguyên $t$, tập $t D = \{t d : d \in D\}$ là một *bội* của $D$.
:::

Có $(n + 1) n$ cặp $(d_1, d_2)$ với $d_1 \ne d_2$, và có $v - 1 = n^2 + n$ phần tử khác $0$. Vậy chỉ cần đòi hỏi rằng mỗi $r \ne 0$ là một hiệu ít nhất một lần, hoặc rằng mỗi $r \ne 0$ là một hiệu nhiều nhất một lần.

::: example ex:fnpl-difference-sets (Ba tập hiệu phẳng)
Tập $\{0, 1, 3\}$ modulo $7$ có các hiệu $1, 3, 2$ và các số đối của chúng $6, 4, 5$. Đó là sáu phần tử khác $0$, nên tập này là một tập hiệu phẳng cấp $2$. Tập $\{0, 1, 3, 9\}$ modulo $13$ có các hiệu
$$ 1 - 0 = 1, \ 3 - 0 = 3, \ 9 - 0 = 9, \ 3 - 1 = 2, \ 9 - 1 = 8, \ 9 - 3 = 6 , $$
và các số đối của chúng $12, 10, 4, 11, 5, 7$. Vậy tập này có cấp $3$. Với $\{0, 1, 4, 14, 16\}$ modulo $21$, mười hiệu $d_1 - d_2$ với $d_1 > d_2$ là
$$ 1, \ 4, \ 14, \ 16, \ 3, \ 13, \ 15, \ 10, \ 12, \ 2 , $$
và các số đối của chúng là $20, 17, 7, 5, 18, 8, 6, 11, 9, 19$. Đó là hai mươi phần tử khác $0$, nên tập này có cấp $4$.
:::

@fig:fnpl-singer cho thấy tập thứ hai. Trong hình, một hiệu là độ dài của một dây cung, đếm theo số bước quanh đường tròn.

::: figure fig:fnpl-singer {fig=g25-fnpl-singer width=0.55}
Tập hiệu phẳng $\{0, 1, 3, 9\}$ modulo $13$. Mười ba lớp dư nằm trên một đường tròn. Sáu dây cung giữa bốn điểm được đánh dấu có các độ dài $1, 2, 3, 4, 5, 6$ theo số bước quanh đường tròn, mỗi độ dài đúng một lần. Vậy mỗi lớp dư khác $0$ là một hiệu đúng một lần.
:::

Một mặt phẳng xạ ảnh là *cyclic* nếu nó có một phép cộng tuyến chuyển mọi điểm theo một chu trình.

::: proposition prop:fnpl-cyclic-plane (Tập hiệu và mặt phẳng cyclic) {lean="none: this library has not stated it yet"}
Cho $n \ge 2$ và $v = n^2 + n + 1$.

1. Cho $D$ là một tập hiệu phẳng cấp $n$. Khi đó các điểm $\mathbb{Z}/v$ và các đường thẳng $D + j$, $j \in \mathbb{Z}/v$, là một mặt phẳng xạ ảnh cấp $n$, và $i \mapsto i + 1$ là một phép cộng tuyến chuyển mọi điểm theo một chu trình.
2. Cho $\Pi$ là một mặt phẳng cyclic cấp $n$, và cho $\sigma$ là một phép cộng tuyến chuyển mọi điểm theo một chu trình. Cố định một điểm $P_0$ và một đường thẳng $L_0$, và đặt $D = \{i \in \mathbb{Z}/v : \sigma^i(P_0) \in L_0\}$. Khi đó $D$ là một tập hiệu phẳng cấp $n$, và $i \mapsto \sigma^i(P_0)$ là một đẳng cấu từ mặt phẳng của phần 1 lên $\Pi$.
:::

::: proof
*Phần 1.* Trước hết, các bản tịnh tiến đôi một khác nhau. Giả sử $D + u = D$ với $u \ne 0$. Khi đó $d + u \in D$ với mỗi $d \in D$, nên $u$ là hiệu $(d + u) - d$ với $n + 1 \ge 3$ cặp. Điều này sai, nên $v$ tập $D + j$ đôi một khác nhau.

Hai bản tịnh tiến khác nhau $D + i$ và $D + j$ có đúng một phần tử chung. Thật vậy, $x$ thuộc cả hai khi và chỉ khi $x - i$ và $x - j$ thuộc $D$. Hiệu của chúng là $j - i \ne 0$. Có đúng một cặp $(d_1, d_2)$ trong $D$ với $d_1 - d_2 = j - i$, và khi đó $x = d_1 + i$ là phần tử chung duy nhất. Ngoài ra, không phần tử $x$ nào thuộc mọi bản tịnh tiến: $x \in D + j$ nghĩa là $j \in x - D$, và điều này chỉ đúng với $n + 1 < v$ giá trị của $j$.

Bây giờ dùng @prop:plax-deck với các bản tịnh tiến là các lá bài và các phần tử của $\mathbb{Z}/v$ là các hình. Mỗi lá bài có $k = n + 1 \ge 3$ hình, hai lá bài bất kỳ có chung đúng một hình, và không hình nào nằm trên mọi lá bài. Có $v = k^2 - k + 1$ lá bài. Vậy các hình có xuất hiện, gồm $k^2 - k + 1 = v$ hình và do đó là toàn bộ $\mathbb{Z}/v$, làm các điểm, và các lá bài làm các đường thẳng, là một mặt phẳng xạ ảnh cấp $k - 1 = n$. Ánh xạ $i \mapsto i + 1$ biến $D + j$ lên $D + j + 1$, nên ánh xạ này là một phép cộng tuyến. Phép cộng tuyến này chuyển cả $v$ điểm theo một chu trình.

*Phần 2.* Đặt $P_i = \sigma^i(P_0)$. Vì chu trình có độ dài $v$, các điểm $P_i$ với $i \in \mathbb{Z}/v$ là mọi điểm, mỗi điểm đúng một lần, và $\sigma^v$ cố định mọi điểm. Một đường thẳng được xác định bởi các điểm của nó, nên $\sigma^v$ cũng cố định mọi đường thẳng. Nhóm $\langle \sigma \rangle$ có một quỹ đạo trên các điểm. Theo @cor:fnpl-orbits, nhóm này có một quỹ đạo trên các đường thẳng. Một quỹ đạo của $\langle \sigma \rangle$ có nhiều nhất $v$ phần tử, và có $v$ đường thẳng. Vậy các đường thẳng $L_j = \sigma^j(L_0)$, $j \in \mathbb{Z}/v$, đôi một khác nhau, và đó là mọi đường thẳng.

Đường thẳng $L_j$ gồm các điểm $\sigma^j(P_i) = P_{i + j}$ với $i \in D$. Vậy trong cách đánh số $i \mapsto P_i$, các đường thẳng là các bản tịnh tiến $D + j$. Tập $D$ có $n + 1$ phần tử. Cho $r \ne 0$. Một cặp $(d_1, d_2)$ trong $D$ với $d_1 - d_2 = r$ cho đường thẳng $D - d_2$, đường thẳng này chứa $d_2 - d_2 = 0$ và $d_1 - d_2 = r$. Ngược lại, đường thẳng $D + j$ đi qua $0$ và $r$ cho cặp $(r - j, -j)$. Hai ánh xạ này là ánh xạ ngược của nhau. Có đúng một đường thẳng đi qua $P_0$ và $P_r$, nên có đúng một cặp. Vậy $D$ là một tập hiệu phẳng, và $i \mapsto P_i$ biến các đường thẳng $D + j$ lên các đường thẳng $L_j$.
:::

Theo @thm:fnpl-singer và phần 2, mỗi mặt phẳng $\mathbf{P}^2(\mathbb{F}_q)$ là cyclic và cho một tập hiệu phẳng cấp $q$. Chương trình tìm các tập hiệu phẳng bằng một phép tìm kiếm cho mỗi cấp $n \le 9$. Chương trình tìm được một số tập với $n = 2, 3, 4, 5, 7, 8, 9$, và không tìm được tập nào với $n = 6$. Với $n = 6$, ta đã biết lý do từ @ex:fnpl-br-six: hoàn toàn không có mặt phẳng nào cấp $6$.

## Định lý số nhân của Hall

Định lý sau là của Marshall Hall. Chứng minh dưới đây đi theo chứng minh của Định lý 15.7 trong các bài giảng của Moorhouse [@moorhouse2007], được viết bằng đa thức thay cho đại số nhóm. Đặt $R = \mathbb{Z}[x]/(x^v - 1)$. Vì $x^v = 1$ trong $R$, lũy thừa $x^i$ chỉ phụ thuộc vào $i$ modulo $v$, và $x^{-1} = x^{v - 1}$. Các phần tử $1, x, \dots, x^{v - 1}$ là một cơ sở của $R$ như một $\mathbb{Z}$-môđun tự do. Với một tập $S \subseteq \mathbb{Z}/v$, đặt $S(x) = \sum_{s \in S} x^s$, và đặt $T(x) = \sum_{i = 0}^{v - 1} x^i$.

Trước chứng minh, đây là kế hoạch của chứng minh.

1. Viết $D$ thành đa thức $D(x)$ trong $R$. Khi đó tính chất của các hiệu trở thành $D(x) D(x^{-1}) = n + T(x)$.
2. Modulo $p$, lũy thừa bậc $p$ của một tổng là tổng các lũy thừa bậc $p$. Vậy $S = D(x^p) D(x^{-1})$ bằng $T$ cộng với $p$ nhân một đa thức $U$ có các hệ số $u_i \ge 0$.
3. Tích $S(x) S(x^{-1})$ cho thấy $U$ chỉ có một hệ số khác $0$, nên $S = T + n x^s$.
4. Một phép nhân với $D(x)$ cho $D(x^p) = x^s D(x)$, tức là $p D = D + s$. Bản tịnh tiến của $D$ có tổng các phần tử bằng $0$ có $s = 0$.

::: theorem thm:fnpl-multiplier (Định lý số nhân của Hall) {lean="none: this library has not stated it yet"}
Cho $D$ là một tập hiệu phẳng cấp $n$ modulo $v = n^2 + n + 1$, và cho $p$ là một số nguyên tố chia hết $n$.

1. Khi đó $p D = D + s$ với một $s \in \mathbb{Z}/v$ nào đó.
2. Có một bản tịnh tiến $E$ của $D$ thỏa $p E = E$. Vậy $E$ là một hợp của các quỹ đạo của ánh xạ $i \mapsto p i$ trên $\mathbb{Z}/v$.
:::

::: proof
Ta dùng ba sự kiện.

(a) $D(x) D(x^{-1}) = n + T(x)$. Thật vậy, $D(x) D(x^{-1}) = \sum_{d_1, d_2 \in D} x^{d_1 - d_2}$. $n + 1$ cặp với $d_1 = d_2$ cho $n + 1$, và mỗi $r \ne 0$ xuất hiện một lần. Vậy tổng là $(n + 1) + (T - 1) = n + T$.

(b) Với mỗi $U(x) = \sum u_i x^i$ trong $R$, ta có $U(x) T(x) = U(1) T(x)$, trong đó $U(1) = \sum u_i$. Điều này đúng vì $x^i T = T$ với mỗi $i$.

(c) $U(x)^p - U(x^p)$ có mọi hệ số chia hết cho $p$. Thật vậy, $R / p R = \mathbb{F}_p[x]/(x^v - 1)$ là một vành giao hoán trong đó $p = 0$, nên $(a + b)^p = a^p + b^p$ trong vành đó. Vậy $U(x)^p \equiv \sum u_i^p x^{i p}$, và $u_i^p \equiv u_i \pmod p$ theo định lý nhỏ Fermat.

*Phần 1.* Số nguyên tố $p$ chia hết $n$, nên $v = n(n + 1) + 1 \equiv 1 \pmod p$, và $p$ không chia hết $v$. Do đó $i \mapsto p i$ là một song ánh của $\mathbb{Z}/v$, nên $D(x^p) = (p D)(x)$ và $T(x^p) = T(x)$. Đặt
$$ S(x) = D(x^p) \, D(x^{-1}) . $$ {#eq:fnpl-multiplier-s}
Modulo $p$, theo (c), (a) và (b),
$$ S \equiv D(x)^{p - 1} D(x) D(x^{-1}) = D(x)^{p - 1} (n + T) \equiv D(x)^{p - 1} T = (n + 1)^{p - 1} T \equiv T , $$
vì $p \mid n$ và $n + 1 \equiv 1 \pmod p$. Vậy $S = T + p U$ với một $U \in R$ nào đó. Các hệ số của $S$ là các số nguyên $s_i \ge 0$, vì $S$ là một tổng các lũy thừa của $x$. Các hệ số của $T$ bằng $1$. Vậy $p u_i = s_i - 1 \ge -1$, và $u_i \ge 0$. Ngoài ra $S(1) = (n + 1)^2$ và $T(1) = v$, nên $p U(1) = (n + 1)^2 - v = n$, và $U(1) = n / p$.

Ánh xạ $x \mapsto x^p$ là một đồng cấu vành của $R$, vì ánh xạ này biến $x^v - 1$ thành $x^{p v} - 1$, một bội của $x^v - 1$. Tương tự, $x \mapsto x^{-1}$ là một đồng cấu vành của $R$, và $T(x^{-1}) = T(x)$. Áp dụng $x \mapsto x^p$ cho (a). Điều này cho $D(x^p) D(x^{-p}) = n + T(x^p) = n + T$. Vậy
$$ S(x) S(x^{-1}) = D(x^p) D(x^{-p}) \, D(x) D(x^{-1}) = (n + T)^2 = n^2 + (2 n + v) T , $$
theo (b) với $T(1) = v$. Mặt khác, theo (b),
$$ S(x) S(x^{-1}) = (T + p U(x)) (T + p U(x^{-1})) = v T + 2 p \frac{n}{p} T + p^2 U(x) U(x^{-1}) . $$
So sánh: $p^2 U(x) U(x^{-1}) = n^2$, nên $U(x) U(x^{-1}) = (n/p)^2$. Hệ số của $x^0$ ở vế trái là $\sum_i u_i^2$. Vậy $\sum_i u_i^2 = (\sum_i u_i)^2$. Mọi $u_i \ge 0$, nên các tích $u_i u_j$ với $i \ne j$ bằng $0$, và có nhiều nhất một $u_i$ khác $0$. Vậy $U = (n/p) x^s$ với một $s$ nào đó, và $S = T + n x^s$.

Bây giờ nhân @eq:fnpl-multiplier-s với $D(x)$ và dùng (a) và (b):
$$ D(x^p) (n + T) = (T + n x^s) D(x) , \quad \text{nên} \quad n D(x^p) + (n + 1) T = (n + 1) T + n x^s D(x) . $$
Ở đây $D(x^p)(1) = n + 1$. Vậy $n D(x^p) = n x^s D(x)$. Môđun $R$ là tự do trên $\mathbb{Z}$, nên $D(x^p) = x^s D(x)$. Cả hai vế có các hệ số $0$ và $1$, và chúng là các tập $p D$ và $D + s$. Vậy $p D = D + s$.

*Phần 2.* Với một tập $E \subseteq \mathbb{Z}/v$, cho $\Sigma(E)$ là tổng các phần tử của nó trong $\mathbb{Z}/v$. Khi đó $\Sigma(D + j) = \Sigma(D) + (n + 1) j$. Vì $v = n (n + 1) + 1$, số $n + 1$ khả nghịch modulo $v$. Vậy có đúng một $j$ với $\Sigma(D + j) = 0$. Đặt $E = D + j$. Tập này lại là một tập hiệu phẳng, vì phép tịnh tiến không làm thay đổi các hiệu. Theo phần 1, $p E = E + s'$ với một $s'$ nào đó. Khi đó $0 = p \Sigma(E) = \Sigma(p E) = \Sigma(E) + (n + 1) s' = (n + 1) s'$, nên $s' = 0$ và $p E = E$. Khi đó cùng với mỗi phần tử $i$, $E$ chứa các phần tử $p i, p^2 i, \dots$, nên $E$ là một hợp của các quỹ đạo của $i \mapsto p i$.
:::

Định lý không đòi hỏi gì về độ lớn của $p$. Với $\{0, 1, 3, 9\}$ modulo $13$ và $p = 3$, ta được $3 D = \{0, 3, 9, 27\} = \{0, 3, 9, 1\} = D$. Với $\{0, 1, 4, 14, 16\}$ modulo $21$ và $p = 2$, ta được $2 D = \{0, 2, 8, 28, 32\} = \{0, 2, 8, 7, 11\}$, và đây là $D + 7 = \{7, 8, 11, 0, 2\}$. Ở đây tổng các phần tử của $D$ là $35 \equiv 14$, và $D + 7$ có tổng $14 + 5 \cdot 7 = 49 \equiv 7$. Bản tịnh tiến có tổng $0$ là $D + 14 = \{14, 15, 18, 7, 9\}$, và thật vậy $2 \cdot \{7, 9, 14, 15, 18\} = \{14, 18, 28, 30, 36\} = \{14, 18, 7, 9, 15\}$.

::: corollary cor:fnpl-cyclic-ten (Không có mặt phẳng cyclic cấp 10) {lean="none: this library has not stated it yet"}
Không có tập hiệu phẳng nào cấp $10$. Vậy không có mặt phẳng cyclic nào cấp $10$.
:::

::: proof
Ở đây $v = 111 = 3 \cdot 37$ và $p = 2$. Giả sử $D$ là một tập hiệu phẳng cấp $10$. Theo phần 2 của @thm:fnpl-multiplier, có một bản tịnh tiến $E$ của $D$ có $11$ phần tử là một hợp của các quỹ đạo của $i \mapsto 2 i$ trên $\mathbb{Z}/111$. Ta tìm các quỹ đạo này. Theo định lý số dư Trung Hoa, $\mathbb{Z}/111 = \mathbb{Z}/3 \times \mathbb{Z}/37$, và ánh xạ là $(a, b) \mapsto (2 a, 2 b)$. Cấp của $2$ modulo $3$ là $2$. Modulo $37$, ta có $2^{12} = 4096 = 110 \cdot 37 + 26$ và $2^{18} = 2^{12} \cdot 2^6 \equiv 26 \cdot 64 = 1664 = 44 \cdot 37 + 36 \equiv -1$. Vậy cấp của $2$ modulo $37$ chia hết $36$ nhưng không chia hết $12$ và không chia hết $18$, và cấp đó là $36$. Các quỹ đạo là:

- $(0, 0)$, một phần tử;
- $(a, 0)$ với $a \ne 0$, một quỹ đạo có $2$ phần tử;
- $(0, b)$ với $b \ne 0$, một quỹ đạo có $36$ phần tử;
- $(a, b)$ với $a \ne 0$ và $b \ne 0$, $72$ phần tử trong các quỹ đạo có kích thước $\mathrm{lcm}(2, 36) = 36$, nên có hai quỹ đạo.

Vậy các kích thước quỹ đạo là $1, 2, 36, 36, 36$. Không hợp nào của các quỹ đạo có $11$ phần tử. Theo phần 2 của @prop:fnpl-cyclic-plane, một mặt phẳng cyclic cấp $10$ cho một tập hiệu phẳng cấp $10$. Vậy không có mặt phẳng nào như vậy.
:::

Chương trình tính được cùng các quỹ đạo này. Chương trình cũng kiểm tra các cấp $6$, $12$, $14$ và $15$ theo cùng cách: với mỗi số nguyên tố $p$ chia hết $n$, không hợp nào của các quỹ đạo của $i \mapsto p i$ là một tập hiệu phẳng. Vậy không có mặt phẳng cyclic nào có các cấp này. Với $6$ và $14$, định lý của Bruck và Ryser loại trừ mọi mặt phẳng. Với $12$ và $15$, định lý đó không nói gì, vì $12 \equiv 0$ và $15 \equiv 3 \pmod 4$. Vậy ở đây định lý số nhân cho thông tin mới: một mặt phẳng cấp $12$ hoặc cấp $15$, nếu tồn tại, thì không phải là cyclic. @exr:fnpl-cyclic-twelve yêu cầu bạn kiểm tra các cấp này.

::: check chk:fnpl-singer
1. Kiểm tra rằng $\{0, 1, 3, 8, 12, 18\}$ là một tập hiệu phẳng modulo $31$. Bạn có thể dùng các dây cung của @fig:fnpl-singer làm mẫu.
2. Với tập $\{0, 1, 3\}$ modulo $7$, tính $2 D$ và tìm $s$ với $2 D = D + s$.
3. Các kích thước quỹ đạo của $i \mapsto 3 i$ trên $\mathbb{Z}/13$ là gì?
:::
