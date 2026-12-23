---
title: "Vi phân"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/08-cdiv-differentials.md
source_hash: "b7092e9f"
translator: agent
reviewed_by: ""
---

## Vi phân của trường hàm

Ta muốn tìm lớp chính tắc trên một đường cong cho trước. Trên $\mathbb{P}^1$ dạng của @ex:cdiv-line-form đọc ra một hệ số của một khai triển tại $\infty$. Đó là thặng dư của một vi phân.

Một *phép đạo hàm* của $k(C)$ là một ánh xạ $k$-tuyến tính $\delta : k(C) \to k(C)$ với $\delta(fg) = f\delta(g) + g\delta(f)$. Một ví dụ trên đường thẳng là $d/dt$. Các phép đạo hàm lập thành một không gian vectơ trên $k(C)$.

::: lemma lem:cdiv-derivations (Các phép đạo hàm của trường hàm) {lean="none: Mathlib has derivations, but not that the derivations of a function field of transcendence degree 1 form a space of dimension 1, which needs a separating transcendental element"}
Không gian các phép đạo hàm của $k(C)$ có số chiều $1$ trên $k(C)$.
:::

::: proof
Theo @lem:vdim-separating có $x$ sao cho $k(C)$ hữu hạn và tách được trên $k(x)$. Khi đó $k(C) = k(x)(y)$ với một $y$ nào đó (A5, @thm:sepn-primitive-element). Cho $G(x, Y)$ là đa thức tối tiểu của $y$ trên $k(x)$. Khi đó $G_Y(x, y) \ne 0$. Với một phép đạo hàm $\delta$ ta có $0 = \delta(G(x, y)) = G_x(x, y)\delta(x) + G_Y(x, y)\delta(y)$. Vậy $\delta(x)$ xác định $\delta(y)$, và do đó xác định $\delta$. Số chiều nhiều nhất là $1$.

Ngược lại, với $a \in k(x)[Y]$ đặt $\delta(a(x, y)) = a_x(x, y) - a_Y(x, y) \, G_x(x, y)/G_Y(x, y)$. Nếu $a(x, y) = 0$ thì $a = bG$. Trong trường hợp này $a_x(x, y) = b(x, y)G_x(x, y)$ và $a_Y(x, y) = b(x, y)G_Y(x, y)$, và vế phải là $0$. Vậy $\delta$ được xác định tốt. Nó là một phép đạo hàm với $\delta(x) = 1$.
:::

::: definition def:cdiv-differential (Vi phân hữu tỉ)
Một **vi phân hữu tỉ** trên $C$ là một ánh xạ $k(C)$-tuyến tính từ không gian các phép đạo hàm của $k(C)$ vào $k(C)$. Với $f \in k(C)$ vi phân $df$ là ánh xạ $\delta \mapsto \delta(f)$.
:::

::: lean def:cdiv-differential
:::

Theo bổ đề, các vi phân hữu tỉ lập thành một không gian vectơ có số chiều $1$ trên $k(C)$. Ta có $d(fg) = f \, dg + g \, df$, và $dc = 0$ với $c \in k$. Nếu $dx \ne 0$ thì mọi vi phân hữu tỉ là $f \, dx$ với đúng một $f \in k(C)$. Trong đặc số $0$ ta có $dx \ne 0$ với mọi $x$ khác hằng, vì $k(C)$ tách được trên $k(x)$. Trong đặc số $p > 0$ ta có $d(x^p) = px^{p - 1}dx = 0$.

::: lemma lem:cdiv-uniformizer-differential (Vi phân tại một điểm) {lean="none: Mathlib has no Taylor series in a uniformizer at a point of a curve, so the differential of f in terms of dt has no statement there"}
Cho $t$ là một phần tử đơn trị hóa tại $p \in C$.

1. Ta có $dt \ne 0$.
2. Cho $f$ chính quy tại $p$ với chuỗi Taylor $\sum_n c_nt^n$. Khi đó $df = h \, dt$, trong đó $h$ chính quy tại $p$ với chuỗi Taylor $\sum_n nc_nt^{n - 1}$.
:::

::: proof
Cho $\delta$ là một phép đạo hàm khác không. Vành $\mathcal{O}_{C,p}$ là một địa phương hóa của một vành $k[y_1, \dots, y_m]$. Có $N \ge 0$ sao cho hữu hạn hàm $\delta(y_i)$ có cấp ít nhất $-N$ tại $p$. Theo các quy tắc cho tích và thương, $\operatorname{ord}_p\delta(f) \ge -N$ với mọi $f \in \mathcal{O}_{C,p}$. Theo @prop:tspc-power-series ta có $f = \sum_{n < M}c_nt^n + t^Mh_M$ với $h_M \in \mathcal{O}_{C,p}$ cho mỗi $M \ge 1$. Vậy
$$ \delta(f) = \Bigl( \sum_{n < M}nc_nt^{n - 1} + Mt^{M - 1}h_M \Bigr) \delta(t) + t^M\delta(h_M) . $$ {#eq:cdiv-derivation-series}
Nếu $\delta(t) = 0$ thì $\operatorname{ord}_p\delta(f) \ge M - N$ với mọi $M$. Vậy $\delta(f) = 0$ với mọi $f \in \mathcal{O}_{C,p}$, và $\delta = 0$, điều này sai. Phần 1 được chứng minh. Bây giờ ta thay $\delta$ bởi $\delta/\delta(t)$, nên $\delta(t) = 1$ và $df = \delta(f)dt$. Theo @eq:cdiv-derivation-series, hiệu $\delta(f) - \sum_{n < M}nc_nt^{n - 1}$ có cấp ít nhất $M - 1 - N$ với mọi $M$. Với $M$ lớn điều này cho thấy $\delta(f)$ chính quy và có chuỗi như đã phát biểu.
:::

Cho $\omega \ne 0$ là một vi phân hữu tỉ và $\omega = h \, dt$ với một phần tử đơn trị hóa $t$ tại $p$. Ta đặt $\operatorname{ord}_p\omega = \operatorname{ord}_ph$. Nếu $s$ là một phần tử đơn trị hóa khác thì $s = c_1t + \dots$ với $c_1 \ne 0$. Theo phần 2, $ds = h'dt$ với $h'(p) = c_1 \ne 0$. Vậy cấp không phụ thuộc vào $t$. Ta nói rằng $\omega$ *chính quy* tại $p$ nếu $\operatorname{ord}_p\omega \ge 0$.

Chỉ có hữu hạn cấp trong số này khác $0$. Thật vậy, cho $\omega = f \, dx$, và cho $\delta$ là phép đạo hàm với $\delta(x) = 1$. Cho $k[y_1, \dots, y_m]$ là vành của một tập con mở afin $U$ của $C$ mà trên đó $x$ chính quy. Ở ngoài một tập con hữu hạn của $U$ mọi $\delta(y_i)$ đều chính quy. Với một điểm $p$ như thế, $\delta$ đưa $\mathcal{O}_{C,p}$ vào chính nó. Cho $s$ là một phần tử đơn trị hóa tại $p$ và $dx = a \, ds$. Khi đó $a$ chính quy tại $p$ theo bổ đề. Hàm $1/a = \delta(s)$ cũng chính quy tại $p$, nên $\operatorname{ord}_p dx = 0$. Vậy ta có một ước
$$ \operatorname{div}\omega = \sum_{p \in C}(\operatorname{ord}_p\omega) \, p , \qquad \operatorname{div}(f\omega) = \operatorname{div} f + \operatorname{div}\omega . $$ {#eq:cdiv-differential-divisor}
Các ước của các vi phân khác không lập thành một lớp.

::: example ex:cdiv-cubic-differential (Một vi phân không có không điểm và cực điểm)
Trên $y^2 = x^3 - x$ với $\operatorname{char} k \ne 2$ ta có $2y \, dy = (3x^2 - 1)dx$. Đặt $\omega = dx/y$. Tại một điểm $(a, b)$ với $b \ne 0$ hàm $x - a$ là một phần tử đơn trị hóa và $y$ khác $0$. Vậy cấp của $\omega$ là $0$. Tại một điểm với $y = 0$ hàm $y$ là một phần tử đơn trị hóa. Ở đó $\omega = 2 \, dy/(3x^2 - 1)$ có cấp $0$, vì nghiệm $x$ của $x^3 - x$ là nghiệm đơn. Tại $O$ ta có $x = w^{-2}(1 + wv)$, và $wv$ có cấp $4$. Vậy $dx = (-2w^{-3} + \dots)dw$ có cấp $-3$, giống như $y$. Cấp của $\omega$ lại là $0$. Do đó $\operatorname{div}(dx/y) = 0$.
:::

## Thặng dư

Cho $\omega = h \, dt$ tại $p$. Nếu $h$ có một cực điểm cấp $N$ tại $p$ thì $t^Nh$ có một chuỗi Taylor. Vậy $h$ có một chuỗi Laurent $\sum_{n \ge -N}a_nt^n$ với các hệ số trong $k$. Với mọi $n \ne -1$ số hạng $t^ndt$ là một bội của $d(t^{n + 1})$, nếu $\operatorname{char} k = 0$. Hệ số $a_{-1}$ còn lại.

::: definition def:cdiv-residue (Thặng dư)
Cho $\operatorname{char} k = 0$. **Thặng dư của vi phân hữu tỉ** $\omega = h \, dt$ tại $p$ là $\operatorname{Res}_p\omega = a_{-1}$, hệ số của $t^{-1}$ trong chuỗi Laurent của $h$ theo một phần tử đơn trị hóa $t$ tại $p$.
:::

::: lean def:cdiv-residue
:::

::: lemma lem:cdiv-residue (Thặng dư không phụ thuộc vào $t$) {lean="none: Mathlib has Laurent series, but not the invariance of the residue under a change of the variable s = c_1 t + c_2 t^2 + ..."}
Cho $\operatorname{char} k = 0$. Cho $s = c_1t + c_2t^2 + \dots \in k[[t]]$ với $c_1 \ne 0$, và cho $s'$ là đạo hàm của nó. Nếu các chuỗi Laurent $h = \sum a_nt^n$ và $\sum b_ns^n$ thỏa mãn $h = s' \sum b_ns^n$ thì $a_{-1} = b_{-1}$.
:::

::: proof
Đạo hàm của một chuỗi Laurent theo $t$ không có số hạng $t^{-1}$. Với $n \ne -1$ ta có $s^ns' = (s^{n + 1}/(n + 1))'$, nên chuỗi này không có số hạng $t^{-1}$. Với $n = -1$ viết $s = tv$, trong đó $v$ là một chuỗi lũy thừa với $v(0) = c_1$. Khi đó $s'/s = 1/t + v'/v$, và $v'/v$ là một chuỗi lũy thừa. Vậy hệ số là $1$. Các số hạng với $n \ge 0$ gộp lại là một chuỗi lũy thừa. Do đó $a_{-1} = b_{-1}$.
:::

Cho $s$ là một phần tử đơn trị hóa khác trong $\mathcal{O}_{C,p}$. Theo @lem:cdiv-uniformizer-differential, $ds = s'dt$, nên bổ đề cho thấy $\operatorname{Res}_p\omega$ được xác định tốt. Nó bằng $0$ nếu $\omega$ chính quy tại $p$. Bổ đề cũng cho phép một chuỗi $s$ không phải là một hàm trên $C$. Ta cần điều này trong chứng minh tiếp theo.

::: proposition prop:cdiv-residues (Định lý thặng dư) {lean="none: Mathlib has no residues of rational differentials at the points of a curve, so the residue theorem has no statement there"}
Cho $\operatorname{char} k = 0$. Với mọi vi phân hữu tỉ $\omega$ trên một đường cong xạ ảnh trơn $C$ ta có $\sum_{p \in C}\operatorname{Res}_p\omega = 0$.
:::

::: proof
*Đường thẳng.* Một hàm $f \in k(t)$ là một tổ hợp tuyến tính của các hàm $t^j$ với $j \ge 0$ và $(t - a)^{-j}$ với $j \ge 1$. Trừ trường hợp $j = 1$ trong họ thứ hai, $f \, dt = dF$ với một hàm $F$, và mọi thặng dư là $0$. Vi phân $dt/(t - a)$ có thặng dư $1$ tại $a$. Tại $\infty$ đặt $u = 1/t$. Khi đó $dt = -u^{-2}du$, và $dt/(t - a) = -u^{-1}(1 - au)^{-1}du$ có thặng dư $-1$. Nó chính quy tại mọi điểm khác.

*Đưa về đường thẳng.* Cho $x \in k(C)$ khác hằng, và xét nó như một cấu xạ $x : C \to \mathbb{P}^1$. Cho $\omega = f \, dx$ và cho $\operatorname{Tr}$ là [[field-trace|vết]] của $k(C)$ trên $k(x)$. Với mỗi $q \in \mathbb{P}^1$ ta chứng minh
$$ \sum_{p \in x^{-1}(q)}\operatorname{Res}_p(f \, dx) = \operatorname{Res}_q(\operatorname{Tr}(f) \, dx) . $$ {#eq:cdiv-trace-residue}
Khi đó tổng trên mọi $q$ là $0$ theo phần thứ nhất. Cho $s \in k(x)$ là một phần tử đơn trị hóa tại $q$. Vi phân $dx$ là tích của $ds$ và một hàm trong $k(x)$, và $\operatorname{Tr}$ tuyến tính trên $k(x)$. Vậy ta có thể thay $f \, dx$ bởi $h \, ds$ trong @eq:cdiv-trace-residue.

*Dạng địa phương của vết.* Cho $p \in x^{-1}(q)$ và $e = e_p$. Một phần tử đơn trị hóa $t$ tại $p$ cho $s = t^ev$, trong đó $v$ là một chuỗi lũy thừa theo $t$ với $v(0) \ne 0$. Trong đặc số $0$ một chuỗi như thế có một căn bậc $e$. Thật vậy, $k$ đóng đại số, và ta tìm lần lượt từng hệ số của căn, mỗi lần chia cho $e$. Vậy có một chuỗi lũy thừa $\tau = \tau_p$ theo $t$ với cấp $1$ và $\tau^e = s$. Cho $h = \sum_jb_j\tau^j$ là chuỗi Laurent của $h$ theo $\tau$ tại $p$. Ta khẳng định rằng
$$ \operatorname{Tr}(h) = \sum_{p \in x^{-1}(q)} \ \sum_i e_p \, b_{ie_p}^{(p)}s^i $$ {#eq:cdiv-trace-series}
như các chuỗi Laurent theo $s$. Cả hai vế tương thích với phép nhân với các lũy thừa của $s$, nên ta có thể giả sử $h$ chính quy tại mọi điểm nằm trên $q$. Ta dùng vành $B_q$ trong chứng minh của @thm:cdiv-degree. Nó tự do trên $\mathcal{O}_{\mathbb{P}^1,q}$, và $h \in B_q$. Vậy $\operatorname{Tr}(h)$ modulo $s^M$ là vết của phép nhân với $h$ trên môđun tự do $B_q/s^MB_q$ trên $k[s]/(s^M)$. Theo định lý phần dư Trung Hoa môđun này là tích của các vành $\mathcal{O}_{C,p}/(t^{Me_p}) = k[\tau]/(\tau^{Me_p})$. Các lũy thừa $1, \tau, \dots, \tau^{e_p - 1}$ là một cơ sở trên $k[s]/(s^M)$. Nếu $e_p$ không chia hết $j$ thì phép nhân với $\tau^j$ chuyển các phần tử cơ sở này thành các bội của những phần tử cơ sở khác, và vết của nó là $0$. Nếu $j = ie_p$ thì đó là phép nhân với $s^i$, có vết $e_ps^i$. Điều này chứng minh @eq:cdiv-trace-series modulo $s^M$ với mọi $M$.

*Kết thúc.* Vế phải của @eq:cdiv-trace-residue là hệ số của $s^{-1}$ trong @eq:cdiv-trace-series, tức là tổng của các số $e_pb_{-e_p}^{(p)}$. Ở vế trái, $ds = e\tau^{e - 1}\tau'dt$. Vậy $h \, ds$ ứng với chuỗi $\sum_jeb_j\tau^{j + e - 1}$ theo $\tau$, và theo @lem:cdiv-residue thặng dư của nó là hệ số ứng với $j = -e$. Đó là $eb_{-e}$.
:::

::: proposition prop:cdiv-canonical (Vi phân cho lớp chính tắc) {lean="none: Mathlib has no residues of rational differentials at the points of a curve and no duality of repartitions, so this statement is not there"}
Cho $\operatorname{char} k = 0$, và cho $\omega \ne 0$ là một vi phân hữu tỉ trên $C$. Ánh xạ
$$ r \mapsto \sum_{p \in C}\operatorname{Res}_p(r_p \, \omega) $$ {#eq:cdiv-residue-pairing}
là một phần tử khác không của $\Omega$, và ước của nó theo nghĩa của @lem:cdiv-form-divisor là $\operatorname{div}\omega$. Vậy $\operatorname{div}\omega$ là một ước chính tắc, và mọi ước chính tắc đều có dạng này.
:::

::: proof
Với mọi $p$ trừ hữu hạn điểm, cả $r_p$ và $\omega$ đều chính quy tại $p$, nên tổng là hữu hạn. Nó $k$-tuyến tính theo $r$. Với $r = f \in k(C)$ nó bằng $0$ theo định lý thặng dư cho $f\omega$. Nếu $r \in \mathcal{R}(\operatorname{div}\omega)$ thì mọi $r_p\omega$ chính quy tại $p$, và tổng là $0$. Vậy ánh xạ nằm trong $\Omega(\operatorname{div}\omega)$.

Giả sử ước $D$ không $\le \operatorname{div}\omega$. Khi đó $n_p(D) \ge m + 1$ tại một điểm $p$ nào đó, trong đó $m = \operatorname{ord}_p\omega$. Cho $t$ là một phần tử đơn trị hóa tại $p$ và $\omega = (ct^m + \dots)dt$ với $c \ne 0$. Phân bố $r$ với $r_p = t^{-m - 1}$ và bằng $0$ tại các điểm khác nằm trong $\mathcal{R}(D)$, và ánh xạ có giá trị $c \ne 0$ tại $r$. Vậy nó không nằm trong $\Omega(D)$. Do đó $\operatorname{div}\omega$ là ước lớn nhất ứng với ánh xạ này, và nó là một ước chính tắc. Các ước chính tắc lập thành một lớp, và các ước $\operatorname{div}(f\omega)$ tạo thành chính lớp này.
:::

Vậy trong đặc số $0$ không gian $L(\operatorname{div}\omega)$ tương ứng với không gian các vi phân không có cực điểm, qua $f \mapsto f\omega$. Số chiều của nó là giống. Trên đường bậc ba không gian này là $k \cdot dx/y$. Các thặng dư của $r_O \, dx/y$ và $r_p \, dx/y$ cho điều kiện $a + b = 0$ của @ex:cdiv-cubic-condition.

Điều gì không còn đúng nếu $\operatorname{char} k = p > 0$? Trong @lem:cdiv-residue ta đã chia cho $n + 1$, số này có thể bằng $0$ trong $k$. Và một chuỗi $s = t^ev$ không nhất thiết có căn bậc $e$ nếu $p$ chia hết $e$. Cả hai mệnh đề vẫn đúng. Trong @exr:cdiv-tate bạn sẽ chứng minh bằng một phương pháp khác rằng $a_{-1}$ không phụ thuộc vào $t$ và tổng các thặng dư là $0$ trong mọi đặc số. Khi đó chứng minh của @prop:cdiv-canonical áp dụng được mà không cần thay đổi.

## Đường cong phẳng

Định lý tiếp theo đúng trong mọi đặc số, và chứng minh của nó không dùng vi phân.

::: theorem thm:cdiv-plane-genus (Giống của một đường cong phẳng trơn) {lean="none: Mathlib has no Riemann-Roch theorem and no differentials on plane curves with their divisors, so the genus formula has no statement there"}
Cho $F$ là một dạng trơn bậc $d \ge 1$ theo ba biến, đặt $C = V(F) \subseteq \mathbb{P}^2$, và cho $H$ là một thiết diện đường thẳng của $C$. Giống của $C$ là
$$ g = \frac{(d - 1)(d - 2)}{2} , $$ {#eq:cdiv-plane-genus}
và $(d - 3)H$ là một ước chính tắc.
:::

::: proof
Theo @cor:bzt-smooth-irreducible, $C$ bất khả quy, và $I(C) = (F)$ (@prop:tspc-smooth-form). Cho $L$ là một dạng tuyến tính không bằng $0$ trên toàn bộ $C$. Ta có thể lấy $H = \operatorname{div} L$. Khi đó $\deg H = d$.

*Bước 1. Các không gian $L(mH)$ với $m \ge 0$.* Một dạng $G \in S_m$ cho hàm $G/L^m \in L(mH)$. Hàm này bằng $0$ khi và chỉ khi $F$ chia hết $G$. Ta chứng minh rằng mọi hàm khác không $f \in L(mH)$ đều có dạng này. Viết $f = A/B$ với các dạng $A$ và $B$ có cùng bậc $b$, trong đó $B$ không bằng $0$ trên toàn bộ $C$ (@prop:mrat-function-field). Nếu $b = 0$ thì ta nhân cả hai với $L$, nên có thể coi $b \ge 1$. Theo giả thiết $\operatorname{div}(AL^m) - \operatorname{div} B = \operatorname{div} f + mH \ge 0$. Điều này có nghĩa là $i_p(F, AL^m) \ge i_p(F, B)$ tại mọi $p \in C$. Dạng $F$ bất khả quy và không chia hết $B$, nên $F$ và $B$ không có nhân tử chung. Mọi điểm của $C$ đều trơn trên $F$. Theo @cor:bzt-noether-smooth
$$ AL^m = PF + QB $$ {#eq:cdiv-noether}
với các dạng $P$ và $Q$, và $\deg Q = m$. Trên $C$ điều này cho $f = A/B = Q/L^m$.

*Bước 2. Giống.* Theo bước 1, $l(mH) = \dim S_m - \dim S_{m - d}$, trong đó $S_j = 0$ với $j < 0$. Với $m \ge d - 2$ công thức $\dim S_{m - d} = (m - d + 1)(m - d + 2)/2$ đúng, kể cả với $m = d - 1$ và $m = d - 2$, khi cả hai vế là $0$. Vậy
$$ l(mH) = \frac{(m + 1)(m + 2) - (m - d + 1)(m - d + 2)}{2} = dm + 1 - \frac{(d - 1)(d - 2)}{2} . $$ {#eq:cdiv-plane-count}
Vì $\deg mH = dm$, phần 2 của định lý Riemann với $m$ lớn cho giống.

*Bước 3. Lớp chính tắc.* Bậc của $(d - 3)H$ là $d(d - 3) = (d - 1)(d - 2) - 2 = 2g - 2$. Nếu $d \ge 3$ thì $l((d - 3)H) = \dim S_{d - 3} = (d - 2)(d - 1)/2 = g$ theo bước 1. Nếu $d \le 2$ thì $g = 0$. Trong cả hai trường hợp $l((d - 3)H) \ge g$, và @lem:cdiv-canonical-test áp dụng được.
:::

Số $g$ là số các đơn thức trong @fig:cdiv-genus-table. Theo @prop:cdiv-plane-differentials dưới đây, tích của các đơn thức này với một vi phân là một cơ sở của không gian các vi phân không có cực điểm.

::: figure fig:cdiv-genus-table {fig=g7-cdiv-genus-table width=0.95}
Giống của một đường cong phẳng trơn bậc $d$ là số các đơn thức $x^iy^j$ với $i + j \le d - 3$. Với $d = 1, \dots, 7$ nó là $0, 0, 1, 3, 6, 10, 15$. Các số $2, 4, 5, 7, 8, 9$ không xuất hiện.
:::

Đường cong $y^2 = x^5 - 1$ với $\operatorname{char} k \ne 2, 5$ có giống $2$. Vậy nó không đẳng cấu với một đường cong phẳng trơn nào.

::: proposition prop:cdiv-plane-differentials (Vi phân trên một đường cong phẳng) {lean="none: Mathlib has no differentials on plane curves with their divisors, so the differential dx/f_y has no statement there"}
Cho $C = V(F)$ như trong @thm:cdiv-plane-genus, và giả sử $z$ không chia hết $F$. Đặt $f(x, y) = F(x, y, 1)$ và $H_\infty = \operatorname{div} z$. Khi đó $f_x \, dx = -f_y \, dy$ trên $C$, và vi phân
$$ \omega = \frac{dx}{f_y} = -\frac{dy}{f_x} $$ {#eq:cdiv-plane-differential}
có ước $(d - 3)H_\infty$. Các vi phân không có cực điểm là các $h\omega$, trong đó $h$ là một đa thức theo $x$ và $y$ có bậc nhiều nhất $d - 3$.
:::

::: proof
Đẳng thức thứ nhất là $df = 0$. Các hàm $f_x$ và $f_y$ không cùng bằng $0$ trên $C$, nên ít nhất một trong hai biểu thức trong @eq:cdiv-plane-differential có nghĩa, và chúng bằng nhau nếu cả hai có nghĩa. Cho $p = (a, b)$ là một điểm của đường cong afin. Nếu $f_y(p) \ne 0$ thì tiếp tuyến tại $p$ không phải là $x = a$, và $x - a$ là một phần tử đơn trị hóa (@thm:pcrv-dvr). Vậy $\operatorname{ord}_p\omega = 0$. Nếu $f_y(p) = 0$ thì $f_x(p) \ne 0$, và $y - b$ là một phần tử đơn trị hóa. Ta lại có $\operatorname{ord}_p\omega = 0$.

Cho $p \in C$ là một điểm với $z = 0$ và $x \ne 0$. Ở đó đặt $u = z/x$ và $v = y/x$, nên theo các tọa độ afin ta có $x = 1/u$ và $y = v/u$. Ở đó đường cong có phương trình $\tilde f(u, v) = F(1, v, u) = u^df(1/u, v/u)$. Do đó $\tilde f_v = u^{d - 1}f_y$, và
$$ \omega = \frac{dx}{f_y} = \frac{-u^{-2} \, du}{u^{1 - d}\tilde f_v} = -u^{d - 3} \, \frac{du}{\tilde f_v} . $$ {#eq:cdiv-differential-infinity}
Theo phần đầu của chứng minh, $du/\tilde f_v$ có cấp $0$ tại $p$. Vậy $\operatorname{ord}_p\omega = (d - 3)\operatorname{ord}_pu$, và $\operatorname{ord}_pu$ là hệ số của $p$ trong $H_\infty$. Nếu $\tilde f_v = 0$ trên $C$ thì ta dùng $-dv/\tilde f_u$ thay cho $du/\tilde f_v$; phép tính với $dy$ và $f_x$ là tương tự. Nếu $x = 0$ tại $p$ thì $y \ne 0$, và ta đổi chỗ $x$ và $y$.

Một vi phân $h\omega$ không có cực điểm khi và chỉ khi $h \in L((d - 3)H_\infty)$. Nếu $d \ge 3$ thì ta dùng bước 1 của chứng minh trước với $L = z$. Khi đó các phần tử của không gian này là các $G/z^{d - 3}$ với các dạng $G$ bậc $d - 3$, tức là các đa thức $h(x, y)$ có bậc nhiều nhất $d - 3$. Nếu $d \le 2$ thì cả hai tập là $\{ 0 \}$.
:::

::: example ex:cdiv-fermat-quartic (Đường bậc bốn Fermat)
Cho $F = x^4 + y^4 + z^4$ và $\operatorname{char} k \ne 2, 3$. Các đạo hàm riêng $4x^3, 4y^3, 4z^3$ không có không điểm chung, nên $F$ là một dạng trơn. Giống là $3$, và $K = H$: các ước chính tắc $\ge 0$ là các thiết diện đường thẳng. Vậy $\varphi_K$ là phép nhúng $C \subseteq \mathbb{P}^2$, sai khác một phép đổi tọa độ (@fig:cdiv-canonical). Điều này đúng với mọi đường bậc bốn phẳng trơn.

Các điểm của $C$ với $xyz = 0$ là đặc biệt. Có $4$ điểm với $x = 0$, và tất cả có $12$ điểm. Cho $p = [0 : b : c]$ với $b^4 = -c^4$. Tiếp tuyến tại $p$ là $b^3y + c^3z = 0$, tức là $cy = bz$. Trên đường thẳng này $y^4 + z^4 = 0$, nên thu hẹp của $F$ là $x^4$. Tiếp tuyến chỉ cắt $C$ tại $p$, và $4p$ là một ước chính tắc. Định thức của các đạo hàm cấp hai của $F$ là $12^3x^2y^2z^2$, và ước của nó trên $C$ là
$$ \operatorname{div}(x^2y^2z^2) = 2 \sum_{xyz(p) = 0}p , \qquad \deg = 6 \cdot 4 = 24 = 2 \cdot 12 . $$ {#eq:cdiv-fermat-flexes}
Vậy mỗi điểm trong $12$ điểm uốn được tính hai lần trong số $24$.
:::

::: figure fig:cdiv-canonical {fig=g7-cdiv-canonical width=0.62}
Các điểm thực của một đường bậc bốn phẳng trơn và một đường thẳng. Bốn điểm của đường thẳng lập thành một ước chính tắc, và ánh xạ $\varphi_K$ là phép nhúng của đường cong vào mặt phẳng. Với các đường bậc bốn khác hoặc các đường thẳng khác, một số trong bốn điểm không phải là điểm thực.
:::

::: check chk:cdiv-differentials
1. Tìm ước của $dy$ trên $y^2 = x^3 - x$, với $\operatorname{char} k \ne 2, 3$.
2. Tìm mọi thặng dư của $\omega = \frac{dt}{t^2 - 1}$ trên $\mathbb{P}^1$ trong đặc số $0$.
3. Cho $p$ là một trong $12$ điểm đặc biệt của đường bậc bốn Fermat. Tìm $l(4p)$ và $l(3p)$.
:::
