---
title: "Giải kỳ dị của đường cong phẳng"
source: content/G7-algebraic-varieties/09-blowing-up/04-blw-resolution.md
source_hash: "81c61414"
translator: agent
reviewed_by: ""
---

## Một phép nổ làm gì với vành địa phương

Điểm tự tiếp xúc $y^2 = x^4$ trở thành một điểm nút, và điểm nút trở thành hai điểm trơn. Để chứng tỏ rằng một quá trình như vậy luôn dừng lại, ta cần một số giảm đi ở mỗi bước. Bội thì không giảm: nó là $2$ với cả điểm tự tiếp xúc lẫn điểm nút. Ta tìm số cần thiết trong vành địa phương.

Cho $f \in k[x, y]$ có bội $m \ge 1$ tại gốc tọa độ, và cho $x = 0$ không phải là tiếp tuyến của $f$ ở đó. Ta có thể đạt được điều này bằng một phép đổi tọa độ tuyến tính, và phép nổ không phụ thuộc vào tọa độ (@prop:blw-local). Đặt
$$ R = k[x, y]_{(x, y)} , \qquad \mathcal{O} = R/(f) , \qquad \mathcal{O}_1 = \mathcal{O}[y_1] \subseteq \mathcal{O}[1/x] , \quad y_1 = y/x . $$
Ở đây $x$ không chia hết $f$, nên $x$ không phải là ước của không trong $\mathcal{O}$, và $\mathcal{O} \subseteq \mathcal{O}[1/x]$. Gọi $\mathfrak{m}$ là iđêan tối đại của $\mathcal{O}$. Với một điểm $q$ có tọa độ $(0, c)$ trong bản đồ thứ nhất, gọi
$$ \mathcal{O}_q = k[x, y_1]_{(x, y_1 - c)}/(f_1) $$
là vành địa phương của biến đổi ngặt $f_1$ tại $q$.

::: lemma lem:blw-ring (Vành của biến đổi ngặt) {lean="none: Mathlib has no local ring of a plane curve at a point with the ring of its strict transform, so these dimensions have no statement there"}
1. Môđun $\mathcal{O}_1$ trên $\mathcal{O}$ được sinh bởi $1, y_1, \dots, y_1^{m - 1}$.
2. Mọi điểm của biến đổi ngặt nằm trên gốc tọa độ đều thuộc bản đồ thứ nhất. Các địa phương hóa của $\mathcal{O}_1$ tại các iđêan tối đại của nó là các vành $\mathcal{O}_q$ của các điểm $q$ này.
3. Ta có $\dim_k \mathcal{O}_1/\mathcal{O} = m(m - 1)/2$ và $\dim_k \mathcal{O}_1/x\mathcal{O}_1 = m$.
4. Cho $t \in \mathcal{O}$ không phải là ước của không. Khi đó $\dim_k \mathcal{O}/t\mathcal{O} = \dim_k \mathcal{O}_1/t\mathcal{O}_1 = \sum_q \dim_k \mathcal{O}_q/t\mathcal{O}_q$.
:::

::: proof
*Phần 1.* Mọi số hạng của $f$ có bậc ít nhất $m$. Vậy $f = \sum_{j = 0}^m a_jx^{m - j}y^j$ với $a_j \in k[x, y]$, và $a_m(0, 0)$ là hệ số của $y^m$ trong $f_m$. Hệ số này khác $0$, vì $x$ không chia hết $f_m$. Vậy $a_m$ là một phần tử khả nghịch của $R$. Ta chia cho $x^m$ và được $\sum_j a_jy_1^j = 0$ trong $\mathcal{O}[1/x]$. Do đó $y_1^m$ là một tổ hợp của các lũy thừa thấp hơn của $y_1$, và theo quy nạp mọi lũy thừa cao hơn cũng vậy.

*Phần 2.* Điểm của $E$ nằm ngoài bản đồ thứ nhất ứng với $x = 0$, đường thẳng này không phải là tiếp tuyến. Đặt $A = k[x, y_1]/(f_1)$. Phần tử nguyên tố $x$ không chia hết $f_1$, nên $A \subseteq A[1/x]$, và $A[1/x] = (k[x, y]/(f))[1/x]$. Gọi $S \subseteq k[x, y]$ là tập các đa thức có $s(0, 0) \ne 0$. Suy ra $\mathcal{O}_1 = S^{-1}A$. Theo phần 1 vành $\mathcal{O}_1$ là hữu hạn trên $\mathcal{O}$, nên mỗi iđêan tối đại $M$ của $\mathcal{O}_1$ chứa $\mathfrak{m}$. Do đó iđêan nguyên tố $M \cap A$ chứa $x$, và cũng chứa $f_1(0, y_1) = f_m(1, y_1)$. Vậy nó là iđêan tối đại của một điểm $q = (0, c)$ của biến đổi ngặt. Đảo lại, các phần tử của $S$ không triệt tiêu tại các điểm $q$ như vậy. Vậy mỗi $q$ cho một iđêan tối đại của $\mathcal{O}_1$, và địa phương hóa tại đó là $\mathcal{O}_q$.

*Phần 3.* Iđêan $\mathfrak{m}^{m - 1}$ được sinh bởi các phần tử $x^{m - 1 - j}y^j = x^{m - 1}y_1^j$ với $j \le m - 1$. Theo phần 1,
$$ \mathfrak{m}^{m - 1} = x^{m - 1}\mathcal{O}_1 . $$ {#eq:blw-conductor}
Vì $f$ không có số hạng nào có bậc nhỏ hơn $m$, vành $\mathcal{O}/\mathfrak{m}^{m - 1}$ có cơ sở gồm các đơn thức có bậc nhiều nhất $m - 2$, nên số chiều của nó là $m(m - 1)/2$. Thương $\mathcal{O}_1/x\mathcal{O}_1 = k[y_1]/(f_m(1, y_1))$ có số chiều $m$. Phép nhân với $x$ là đơn ánh trên $\mathcal{O}_1$, nên $\dim \mathcal{O}_1/x^{m - 1}\mathcal{O}_1 = m(m - 1)$. Ta trừ hai số chiều cho nhau và được $\dim \mathcal{O}_1/\mathcal{O} = m(m - 1)/2$.

*Phần 4.* Cả hai môđun con $t\mathcal{O}_1 \subseteq \mathcal{O}_1$ và $\mathcal{O} \subseteq \mathcal{O}_1$ đều chứa $t\mathcal{O}$. Phép nhân với $t$ cho $\mathcal{O}_1/\mathcal{O} \cong t\mathcal{O}_1/t\mathcal{O}$. Vậy hai thương này có cùng số chiều hữu hạn. Vành $\mathcal{O}/t\mathcal{O}$ có số chiều hữu hạn (@prop:bzt-finite), và ta tính $\dim \mathcal{O}_1/t\mathcal{O}$ theo hai cách:
$$ \dim \mathcal{O}_1/t\mathcal{O}_1 + \dim t\mathcal{O}_1/t\mathcal{O} = \dim \mathcal{O}_1/\mathcal{O} + \dim \mathcal{O}/t\mathcal{O} . $$
Điều này cho đẳng thức thứ nhất. Đẳng thức thứ hai là phân tích của một đại số hữu hạn thành các vành địa phương của nó (A7, @thm:nart-structure).
:::

## Con số giảm dần

Bây giờ cho $f$ không có nhân tử bội. Gọi $g_1, \dots, g_s$ là các nhân tử bất khả quy của nó triệt tiêu tại gốc tọa độ, và gọi $C_1, \dots, C_s$ là các đường cong có các phương trình này. Vành thương toàn phần của $\mathcal{O}$ là $Q = k(C_1) \times \cdots \times k(C_s)$. Gọi $\mathcal{O}'$ là [[integral-closure|bao đóng nguyên]] của $\mathcal{O}$ trong $Q$.

::: definition def:blw-delta (Số $\delta$)
Cho $\mathcal{O}$ là vành địa phương tại $p$ của một đường cong phẳng không có nhân tử bội. Ta đặt $\delta(p) = \dim_k \mathcal{O}'/\mathcal{O}$.
:::

::: lean def:blw-delta
:::

Số này chỉ phụ thuộc vào vành $\mathcal{O}$. Nếu $p$ là một điểm trơn thì $\mathcal{O}$ là một vành định giá rời rạc (@thm:pcrv-dvr), và $\delta(p) = 0$.

::: lemma lem:blw-delta-finite (Số này hữu hạn) {lean="none: Mathlib has the finiteness of the integral closure only for some classes of rings, not for the local ring of a plane curve at a point"}
Môđun $\mathcal{O}'$ trên $\mathcal{O}$ là hữu hạn sinh, và $\delta(p)$ hữu hạn.
:::

::: proof
Vành $\mathcal{O}'$ là tích các bao đóng nguyên của các vành $R/(g_i)$ trong các trường $k(C_i)$. Vậy với khẳng định thứ nhất ta có thể lấy $f$ bất khả quy. Hai đạo hàm $f_x$ và $f_y$ không cùng bằng $0$. Thật vậy, nếu không thì $f$ là một đa thức theo $x^\ell$ và $y^\ell$ với $\ell = \operatorname{char} k > 0$, và khi đó nó là một lũy thừa bậc $\ell$. Đặt $x' = x + ty$ với $t \in k$. Với mọi $t$ trừ hữu hạn giá trị, đa thức $g(x', y) = f(x' - ty, y)$ có hệ số cao nhất theo $y$ là hằng số, và đạo hàm $f_y - tf_x$ của nó theo $y$ khác $0$. Với một $t$ như vậy phần tử $y$ là nguyên trên $k[x']$, và $k(C)$ là một mở rộng hữu hạn tách được của $k(x')$. Vậy bao đóng nguyên $B$ của $k[x']$ trong $k(C)$ là một $k[x']$-môđun hữu hạn (A7, @thm:intx-finite-closure). Nó chứa $k[C]$ và là bao đóng nguyên của vành này. Địa phương hóa cho khẳng định (A7, @prop:intx-normal-local).

Bây giờ lại cho $f$ có $s$ nhân tử. Hữu hạn phần tử sinh ra $\mathcal{O}'$, nên chúng có một mẫu chung: có $h \in \mathcal{O}$, không phải là ước của không, với $h\mathcal{O}' \subseteq \mathcal{O}$. Khi đó $\mathcal{O}' \cong h\mathcal{O}'$, và
$$ \dim \mathcal{O}'/\mathcal{O} = \dim h\mathcal{O}'/h\mathcal{O} \le \dim \mathcal{O}/h\mathcal{O} < \infty . $$
:::

::: proposition prop:blw-delta (Một phép nổ làm giảm $\delta$) {lean="none: Mathlib has no strict transform of a plane curve with the delta invariants of its points, so this formula has no statement there"}
Cho $p$ là một điểm bội $m$ trên một đường cong phẳng không có nhân tử bội. Khi đó
$$ \delta(p) = \frac{m(m - 1)}{2} + \sum_q \delta(q) , $$ {#eq:blw-delta}
trong đó $q$ chạy qua các điểm nằm trên $p$ của biến đổi ngặt. Nói riêng, $\delta(p) = 0$ khi và chỉ khi $p$ là một điểm trơn.
:::

::: proof
Ta dùng các tọa độ của @lem:blw-ring. Phần tử $y_1$ của $Q$ là nguyên trên $\mathcal{O}$, nên $\mathcal{O} \subseteq \mathcal{O}_1 \subseteq \mathcal{O}'$. Bước thứ nhất có số chiều $m(m - 1)/2$. Thương $\mathcal{O}'/\mathcal{O}_1$ là một $\mathcal{O}_1$-môđun có số chiều hữu hạn, nên nó là tổng trực tiếp các địa phương hóa của nó tại các iđêan tối đại của $\mathcal{O}_1$. Cho $q$ là một trong các điểm này. Địa phương hóa của $Q$ tại $q$ giữ lại các nhân tử $k(C_i)$ của những đường cong có biến đổi ngặt chứa $q$, còn các nhân tử khác trở thành $0$. Vậy nó là vành thương toàn phần của $\mathcal{O}_q$. Địa phương hóa của $\mathcal{O}'$ là bao đóng nguyên của $\mathcal{O}_q$ trong vành đó (A7, @prop:intx-normal-local). Do đó số hạng tại $q$ của tổng trực tiếp có số chiều $\delta(q)$. Nếu $m \ge 2$ thì $\delta(p) \ge 1$.
:::

## Quá trình dừng lại

::: definition def:blw-resolution (Giải kỳ dị) {lean="none: Mathlib has no finite morphisms of projective curves and no smooth points of curves as varieties, so resolutions have no statement there"}
Cho $C$ và $C'$ là các đa tạp xạ ảnh có số chiều thuần $1$, với $C'$ trơn. Một cấu xạ hữu hạn $\nu : C' \to C$ là một **phép giải kỳ dị của đường cong** $C$ nếu nó là một đẳng cấu trên tập các điểm trơn của $C$.
:::

Cho $F$ là một đường cong trong $\mathbb{P}^2$ không có nhân tử bội. Đặt $S_0 = \mathbb{P}^2$ và $C^{(0)} = V(F)$. Chừng nào $C^{(i)} \subseteq S_i$ còn có một điểm kỳ dị $p_i$, gọi $S_{i + 1}$ là phép nổ $S_i$ tại $p_i$, và gọi $C^{(i + 1)}$ là biến đổi ngặt của $C^{(i)}$. Theo @cor:blw-smooth-surface mọi điểm của $S_i$ có một lân cận là một tập con mở của một mặt phẳng. Vậy bội và $\delta$ của một điểm của $C^{(i)}$ có nghĩa. Cả hai chỉ phụ thuộc vào vành địa phương của $C^{(i)}$ tại điểm đó (@prop:pcrv-local-ring).

::: theorem thm:blw-resolution (Giải kỳ dị của đường cong phẳng) {lean="none: Mathlib has no blow-ups of plane curves and no delta invariant of their points, so the resolution of plane curves has no statement there"}
Cho $F$ là một đường cong trong $\mathbb{P}^2$ không có nhân tử bội, trên một trường đóng đại số có đặc số bất kỳ.

1. Quá trình dừng lại: với một $N$ nào đó đường cong $C^{(N)}$ là trơn.
2. Ánh xạ $C^{(N)} \to V(F)$ là một phép giải kỳ dị.
3. Với mỗi điểm kỳ dị $p$ của $F$ ta có $\delta(p) = \sum_q m_q(m_q - 1)/2$. Ở đây $q$ chạy qua $p$ và các điểm nằm trên $p$ được nổ, và $m_q$ là bội của đường cong tại $q$ trong bước đó.
:::

::: proof
*Phần 1.* Đường cong $V(F)$ chỉ có hữu hạn điểm kỳ dị (@prop:pcrv-finite-singular). Một phép nổ chỉ làm thay đổi đường cong trên $p_i$, và ở đó đường cong mới có hữu hạn điểm. Vậy mỗi $C^{(i)}$ có hữu hạn điểm kỳ dị. Gọi $\delta(C^{(i)})$ là tổng các $\delta$ trên các điểm này. Theo @prop:blw-delta,
$$ \delta(C^{(i + 1)}) = \delta(C^{(i)}) - \frac{m(m - 1)}{2} , \qquad m = m_{p_i}(C^{(i)}) \ge 2 . $$
Vậy tổng này giảm ít nhất $1$, và quá trình dừng lại sau nhiều nhất $\delta(V(F))$ bước.

*Phần 2.* Đa tạp $C^{(N)}$ đóng trong đa tạp xạ ảnh $S_N$, và nó trơn có số chiều thuần $1$. Mỗi bước có các thớ hữu hạn trên đường cong, nên ánh xạ đến $V(F)$ có các thớ hữu hạn. Do đó nó là một cấu xạ hữu hạn (@prop:vdim-finite-fibres). Ta chỉ nổ các điểm nằm trên các điểm kỳ dị của $F$, và phần còn lại là @eq:blw-outside.

*Phần 3.* Áp dụng @eq:blw-delta lặp đi lặp lại. Cuối cùng mọi $\delta(q)$ đều bằng $0$.
:::

Nếu $F$ bất khả quy thì $C^{(N)}$ là một đường cong xạ ảnh trơn bất khả quy có cùng trường hàm với $V(F)$. Vậy nó là mô hình xạ ảnh trơn của @thm:cdiv-model, và ta đã tìm được nó bằng hình học. Với một đường cong có nhiều thành phần, phép giải kỳ dị gồm các mô hình của các thành phần. Các mô hình này không cắt nhau, vì một điểm chung là điểm kỳ dị.

## Điểm kép

::: proposition prop:blw-double (Kiểu $A_n$ trở thành $A_{n - 2}$) {lean="none: Mathlib has no strict transforms of plane curves and no types A_n of double points, so this statement is not there"}
Cho $\operatorname{char} k \ne 2$, và cho $p$ là một điểm kiểu $A_n$ của một đường cong phẳng. Trên $p$, biến đổi ngặt có hai điểm nếu $n = 1$, và có một điểm nếu $n \ge 2$. Các điểm này trơn nếu $n \le 2$. Nếu $n \ge 3$ thì điểm đó có kiểu $A_{n - 2}$. Số $\delta(p)$ là phần nguyên của $(n + 1)/2$, và đây cũng là số phép nổ trên $p$.
:::

::: proof
Cho $p$ là gốc tọa độ. Sau một phép đổi tuyến tính $f$ có một số hạng $cy^2$ với $c \ne 0$. Theo @lem:pcrv-square có một chuỗi lũy thừa $a$ với $a(0) = 0$ và $f_y(x, a) = 0$, và
$$ f(x, a + u) = g(x) + e(x, u)u^2 , \qquad \operatorname{ord} g = n + 1 , $$
với một phần tử khả nghịch $e$. Viết $a = xa_1$ và $u = xu_1$ rồi chia cho $x^2$:
$$ f_1(x, a_1 + u_1) = \frac{g(x)}{x^2} + e(x, xu_1)u_1^2 . $$ {#eq:blw-double}
Với $x = 0$ vế phải là $g_2 + e(0, 0)u_1^2$, trong đó $g_2$ là hệ số của $x^2$ trong $g$. Nếu $n = 1$ thì $g_2 \ne 0$. Có hai không điểm khác nhau, và theo @prop:blw-strict chúng cho hai điểm trơn. Nếu $n \ge 2$ thì chỉ có điểm $q$ với $u_1 = 0$. Nếu $n = 2$ thì $g/x^2$ có cấp $1$, và $q$ trơn. Nếu $n \ge 3$ thì $q$ có bội $2$. Ta lấy đạo hàm của $x^2f_1(x, y_1) = f(x, xy_1)$ và thấy rằng $a_1$ là một không điểm của đạo hàm của $f_1$ theo $y_1$. Vậy @eq:blw-double là kết quả bổ sung thành bình phương của $f_1$ tại $q$, và chuỗi $g/x^2$ của nó có cấp $n - 1$. Kiểu của một điểm kép là cấp này trừ $1$, nên đó là $A_{n - 2}$. Mọi điểm mà ta nổ đều có bội $2$, và điều này cho $\delta(p)$.
:::

Vậy $y^2 = x^{2r}$ cần $r$ phép nổ, như trong @fig:blw-a-series.

::: figure fig:blw-a-series {fig=g7-blw-a-series width=0.95}
Đường cong $y^2 = x^6$ với một điểm kiểu $A_5$, biến đổi ngặt $y_1^2 = x^4$ của nó với kiểu $A_3$, đường cong tiếp theo $y_2^2 = x^2$ với kiểu $A_1$, và đường cong cuối cùng với hai điểm trơn. Ở mỗi bước, cấp tiếp xúc của hai nhánh giảm đi một.
:::

::: example ex:blw-e8 (Một điểm bội ba)
Đường cong $y^3 = x^5$ có một điểm bội ba tại gốc tọa độ với tiếp tuyến duy nhất $y = 0$. Ta được $f_1 = y_1^3 - x^2$, một điểm lùi có tiếp tuyến $x = 0$ chính là $E$. Ta nổ một lần nữa, lần này với $x = x_1y_1$. Kết quả là $y_1 = x_1^2$, và đường cong này trơn. Vậy $\delta = 3 + 1 = 4$. Bao đóng nguyên cho cùng một số. Với $x = t^3$ và $y = t^5$ vành được sinh bởi $t^3$ và $t^5$. Các số mũ không xuất hiện là $1, 2, 4, 7$, tất cả có bốn số.
:::

::: check chk:blw-resolution
1. Tìm $\delta$ của gốc tọa độ trên $y^2 = x^3$ từ @eq:blw-delta, và so sánh với vành $k[t^2, t^3]$.
2. Số $\delta$ của một điểm bội $m$ thường là bao nhiêu?
3. Trong @lem:blw-ring, vì sao $x = 0$ phải không là tiếp tuyến? Hãy xét $f = x$.
:::
