---
title: "Lời giải"
source: content/T5-local-fields/10-positive-characteristic/solutions.md
source_hash: "94dba9c0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lpos-opening
1. Có $3^3 = 27$ phần tử. Ta có $t^3 + t = t(t^2 + 1)$, và $t^2 + 1$ bất khả quy. Theo định lý phần dư Trung Hoa, có $(3 - 1)(9 - 1) = 16$ phần tử khả nghịch.
2. Theo sự phân tích duy nhất thành nhân tử, $f = ct^n$ với $c \in \mathbb{F}_5^\times$ và $n \in \mathbb{Z}$. Các phần tử tương ứng là $\pm5^n$.
3. Chẳng hạn $a = t^p$. Đạo hàm của $\sum a_it^i$ là $\sum ia_it^{i - 1}$. Nó bằng $0$ khi và chỉ khi $a_i = 0$ với mọi $i$ thỏa mãn $p \nmid i$. Vậy đó là các đa thức theo $t^p$.
:::

::: answer chk:lpos-places
1. Trên $\mathbb{F}_5$, ta có $t^3 + t = t(t^2 + 1) = t(t + 2)(t + 3)$. Vậy $t$, $t + 2$, $t + 3$ và $\infty$ phân nhánh.
2. Nhân tử nguyên tố duy nhất của $g$ phải là $t$, và bậc của đa thức này phải lẻ. Vậy $g = ct$. Sai khác các bình phương, có hai cách chọn $c$, và ta được $F(\sqrt t)$ và $F(\sqrt{ct})$ với $c$ không phải là bình phương.
3. @thm:lext-tensor đòi hỏi $x^2 - g$ tách được. Bổ đề Hensel cho $x^2 - u$ đòi hỏi $2$ khác $0$ trong trường thặng dư. Với $q$ chẵn, cả hai điều này đều sai.
:::

::: answer chk:lpos-artin-schreier
1. Số hạng $t^{-9}$ chuyển tới $t^{-3}$ và cho $2t^{-3}$. Số hạng này chuyển tới $2t^{-1}$. Dạng rút gọn là $2t^{-1} + 2$. Điểm nhảy là $1$ và số mũ là $2 \cdot 2 = 4$.
2. Các phần tử rút gọn với $m \leq 2$ là $j + a_1t^{-1} + a_2t^{-2}$, và có $27$ phần tử như vậy. Ta bỏ $0$. Hai phần tử $a$ và $-a$ cho cùng một trường. Vậy có $\frac{26}2 = 13$ mở rộng.
3. Có. Phần tử $t$ chỉ có các lũy thừa dương của $t$, nên nó thuộc $\wp(K)$, và hai vế phải nằm trong cùng một lớp.
:::

::: answer chk:lpos-reciprocity
1. Khi đó $\frac{q - 1}2$ chẵn, và $\left(\frac PQ\right) = \left(\frac QP\right)$ với mọi $P$ và $Q$.
2. Modulo $t$, đa thức này bằng $1$, nên ký hiệu thứ nhất bằng $1$. Với $q = 5$, luật thuận nghịch có dấu $+$, nên ký hiệu thứ hai cũng bằng $1$. Biệt thức là $1 - 4 = -3 = 2$, và $2$ không phải là bình phương modulo $5$. Vậy $t^2 + t + 1$ bất khả quy.
3. Với $P \neq t$, ta có $\left(\frac tP\right) = (-1)^{\deg P}\left(\frac Pt\right) = (-1)^{\deg P}\chi(P(0))$. Trong $\mathbb{F}_3$, số này bằng $1$ khi và chỉ khi $P(0) = (-1)^{\deg P}$. Với $P = t$, lớp của $t$ là $0$, và đó là một bình phương.
:::

::: answer chk:lpos-zeta
1. Ta có $N_1 = 2$, $N_2 = 1$. Từ $8 = 2 + 3N_3$, ta được $N_3 = 2$, với các đa thức $t^3 + t + 1$ và $t^3 + t^2 + 1$. Từ $16 = 2 + 2 + 4N_4$, ta được $N_4 = 3$.
2. Theo @eq:lpos-count, $nN_n = q^n - \sum dN_d$, trong đó tổng được lấy trên các ước $d < n$. Ở đây $0 \leq dN_d \leq q^d$ và $d \leq \frac n2$. Tổng các lũy thừa $q^j$ với $j \leq \frac n2$ không vượt quá $2q^{n/2}$, vì $q \geq 2$. Với $q^{n/2} > 2$, vế trái dương. Các trường hợp còn lại là $n = 1$ và $q^n = 4$ với $n = 2$, và ở đó $N_1 = q$ và $N_2 = 1$.
3. Với $g = t$, bậc của $L$ không vượt quá $0$, nên $L(u, t) = 1$. Với $g = c$, ký hiệu bằng $(-1)^{\deg a}$ theo @eq:lpos-constant, và $L(u, c) = \sum q^n(-u)^n = \frac1{1 + qu}$. Đây không phải là một đa thức.
:::

::: answer chk:lpos-carlitz
1. Ta có $C_{t^2}(x) = t(tx + x^3) + (tx + x^3)^3 = t^2x + (t + t^3)x^3 + x^9$. Vậy $C_{t^2 + 1}(x) = (t^2 + 1)x + t(t^2 + 1)x^3 + x^9 \equiv x^9$ modulo $t^2 + 1$.
2. Ta có $C_P(x) = (t - c)x + x^q$. Vậy $\Lambda_P$ gồm $0$ và $q - 1$ nghiệm của $x^{q - 1} = -(t - c)$. Trường $F(\Lambda_P) = F(\sqrt[q - 1]{-(t - c)})$ là một mở rộng Kummer, vì $\mathbb{F}_q$ chứa các căn của đơn vị cấp $q - 1$.
3. Tích là $\lambda^3(t + \lambda)(t + 1 + \lambda) = \lambda^3(\lambda^2 + \lambda + t^2 + t) = \lambda^3(\lambda^2 + \lambda + P + 1)$. Vì $\lambda^3 = P(\lambda + 1)$, tích này bằng $P$ nhân với
$$ (\lambda + 1)(\lambda^2 + \lambda + P + 1) = \lambda^3 + P\lambda + P + 1 = 1 . $$
Vậy tích bằng $P$.
:::

::: answer chk:lpos-c2
1. Bình phương của một phần tử khác không là $1$. Vậy tổng bằng $0$ nếu không có thành phần nào khác không, hoặc nếu cả ba thành phần đều khác không. Từ đó có $1 + 8 = 9$ nghiệm, và $9$ chia hết cho $3$.
2. Điều kiện là $3(3N + 5) < 10(N + 1)$, tức là $N > 5$, và $N = 6$ là đủ.
3. Dạng $N_{\ell/k}(x) - ay^d$ có $d + 1 > d$ biến, nên nó có một nghiệm không tầm thường $(x, y)$. Nếu $y = 0$ thì $N_{\ell/k}(x) = 0$ và $x = 0$, mâu thuẫn. Vậy $y \neq 0$, và $a$ là chuẩn của $\frac xy$.
:::

::: answer chk:lpos-terjanian
1. Các giá trị là $-1$, $1 - 2 = -1$, $3 + 3 - 3 = 3$ và $-1 + 3 - 3 = -1$. Tất cả đều bằng $3$ modulo $4$.
2. Trên $\mathbb{Q}_2$, dạng này không có nghiệm không tầm thường nào. Ta đã chứng tỏ rằng $f \not\equiv 0 \pmod 4$ tại mỗi điểm có một thành phần lẻ. Trong $\mathbb{R}$ thì có: $f$ nhận giá trị $-1$ và giá trị $3$ tại các điểm khác không. Ta nối hai điểm này bằng một đường không đi qua $0$, và dùng định lý giá trị trung gian.
3. Không. Dạng $x_1^2 + \dots + x_n^2$ bậc $2$ chỉ có nghiệm tầm thường với mỗi $n$.
:::

::: answer chk:lpos-computing
1. Số hạng $t^{-8}$ chuyển tới $t^{-4}$ và triệt tiêu ở đó. Số hạng $t^{-6}$ chuyển tới $t^{-3}$. Kết quả là $t^{-5} + t^{-3}$, với điểm nhảy $5$ và số mũ $6$.
2. Các bậc $2$ và $3$ cho dấu $+$. Modulo $t^2 + t + 2$, ta có $t^2 = 2t + 1$ và $t^3 = 2t^2 + t = 2t + 2$, nên đa thức kia trở thành $4t + 3 = t$. Các bậc $1$ và $2$ lại cho dấu $+$. Modulo $t$, đa thức $t^2 + t + 2$ là $2$, và $\chi(2) = -1$. Vậy ký hiệu bằng $-1$.
3. Số nghiệm là $5 + a_1$. Vậy số lớn nhất là $9$ và số nhỏ nhất là $1$.
:::

## Bài tập

::: solution exr:lpos-reduce
Số hạng $t^{-4}$ chuyển tới $t^{-2}$ và triệt tiêu ở đó. Số hạng $t$ thuộc $\wp(K)$. Vậy dạng rút gọn là $0$, và phương trình có các nghiệm trong $K$.

Với $z = \sum_{n \geq 0} t^{2^n}$, ta có $z^2 = z - t$, nên $z^2 + z = t$. Ngoài ra $\wp(t^{-2}) = t^{-4} + t^{-2}$. Vậy các nghiệm là $y = t^{-2} + t + t^2 + t^4 + t^8 + \cdots$ và $y + 1$.
:::

::: solution exr:lpos-splitting
Các giá trị của $t^2 + 2$ tại $0, 1, 2, 3, 4$ là $2, 3, 1, 1, 3$. Các bình phương trong $\mathbb{F}_5^\times$ là $1$ và $4$. Vậy các chỗ $t - 2$ và $t - 3$ phân rã, còn $t$, $t - 1$ và $t - 4$ trơ. Bậc là số chẵn và hệ số cao nhất là $1$, nên $\infty$ phân rã. Không có chỗ bậc $1$ nào phân nhánh, vì đa thức không có nghiệm nào trong trường hằng số.

Hệ số $a_1$ là tổng các ký hiệu, $2 - 3 = -1$. Bậc của $L$ không vượt quá $1$. Vậy $L(u, t^2 + 2) = 1 - u$, phù hợp với phần 2 của @prop:lpos-zeta.
:::

::: solution exr:lpos-symbol
*Luật thuận nghịch.* Modulo $t^2 + t + 2$, ta có $t^2 + 1 \equiv -t - 1 = -(t + 1)$. Hằng số $-1$ là một bình phương modulo một đa thức bậc chẵn. Các bậc $1$ và $2$ cho dấu $+$. Tại $t = -1$, giá trị của $t^2 + t + 2$ là $2$, và $\chi(2) = -1$. Vậy ký hiệu bằng $-1$.

*Trường có chín phần tử.* Trong trường này, ta có $t^2 = 2t + 1$. Khi đó $t^2 + 1 = 2t + 2$. Bình phương của phần tử này là $t^2 + 2t + 1 = t + 2$, và bình phương của kết quả là $t^2 + 4t + 4 = 3t + 2 = -1$. Vậy lũy thừa bậc bốn là $-1$, và theo tiêu chuẩn Euler, ký hiệu bằng $-1$.
:::

::: solution exr:lpos-ct2
Từ $C_{t^{n + 1}}(x) = t\,C_{t^n}(x) + C_{t^n}(x)^q$, ta được
$$ \begin{aligned} C_{t^2}(x) &= t^2x + (t + t^q)x^q + x^{q^2} , \\ C_{t^3}(x) &= t^3x + (t^2 + t^{q + 1} + t^{2q})x^q + (t + t^q + t^{q^2})x^{q^2} + x^{q^3} . \end{aligned} $$
Với $q = 2$, ta cộng thêm $C_t(x) = tx + x^2$ và $x$. Với $P = t^3 + t + 1$, kết quả là
$$ C_P(x) = Px + (t^4 + t^3 + t^2 + 1)x^2 + (t^4 + t^2 + t)x^4 + x^8 . $$
Các hệ số ở giữa là $(t + 1)P$ và $tP$.
:::

::: solution exr:lpos-count
1. Một mở rộng tách được bậc $2$ là mở rộng cyclic. Với $p = 2$, phần tử duy nhất $i \in \mathbb{F}_2^\times$ là $1$. Vậy theo @thm:lpos-artin-schreier, các mở rộng ứng với các phần tử rút gọn $a \neq 0$. Với điểm nhảy không vượt quá $m$, có hai cách chọn hằng số và hai cách chọn cho mỗi cấp lẻ không vượt quá $m$. Số các cấp này là $\lceil \frac m2 \rceil$. Vậy có $2^{1 + \lceil m/2 \rceil} - 1$ mở rộng.
2. Với $m$ chẵn, không có mở rộng nào. Với $m$ lẻ, hệ số của $t^{-m}$ là $1$, còn hằng số và $\frac{m - 1}2$ hệ số khác được chọn tự do. Từ đó có $2^{(m + 1)/2}$ mở rộng.
3. Số mũ là $d(L) = m + 1$ theo @eq:lpos-different, nên số hạng là $2^{-(d(L) - 1)} = 2^{-m}$. Tổng trên mọi $m$ lẻ là
$$ \sum_{m \text{ lẻ}} 2^{\frac{m + 1}2} \cdot 2^{-m} = \sum_{m \text{ lẻ}} 2^{\frac{1 - m}2} = 1 + \frac12 + \frac14 + \dots = 2 . $$
:::

::: solution exr:lpos-two-types
Đa thức $x^p - t$ là đa thức Eisenstein, nên $K(\Pi)$ phân nhánh hoàn toàn và có bậc $p$, còn $\Pi$ là một phần tử đơn trị hóa. Phần tử $t^{-1}$ là phần tử rút gọn, nên $K(y)$ phân nhánh hoàn toàn và có bậc $p$ với điểm nhảy $1$. Ở đó $v_L(y) = -1$, và $\Pi' = \frac1y$ là một phần tử đơn trị hóa.

- *Tự đẳng cấu.* Trong $K(\Pi)$, đa thức $x^p - t = (x - \Pi)^p$ chỉ có một nghiệm. Vậy chỉ có phép đồng nhất là một tự đẳng cấu trên $K$. Trường $K(y)$ là mở rộng cyclic, và nó có $p$ tự đẳng cấu.
- *Vết.* Mở rộng $K(\Pi)/K$ không tách được, nên vết là ánh xạ $0$. Mở rộng $K(y)/K$ tách được, nên vết là ánh xạ tuyến tính trên $K$ và khác $0$. Ảnh của nó là $K$.
- *Chuỗi lũy thừa.* Trong trường thứ nhất, $t = \Pi^p$. Trong trường thứ hai, $t = \frac1{y^p - y} = \frac{\Pi'^p}{1 - \Pi'^{p - 1}} = \Pi'^p(1 + \Pi'^{p - 1} + \Pi'^{2(p - 1)} + \cdots)$.

Nếu chỉ xét như các trường thì cả hai đều đẳng cấu với $\mathbb{F}_p((X))$. Chúng không đẳng cấu trên $K$, vì một trường tách được trên $K$ còn trường kia thì không. Sự khác biệt chỉ nằm ở chuỗi dùng để nhúng $K$. Đạo hàm của $\Pi^p$ bằng $0$, còn đạo hàm của chuỗi thứ hai thì khác không.
:::

::: solution exr:lpos-minus-one
1. Ta có $-1 = 1 = 1^2$, nên $s = 1$.
2. Theo bổ đề Hensel, $-1$ là một bình phương trong $K$ khi và chỉ khi nó là một bình phương trong $\mathbb{F}_q$. Điều này đúng khi $q \equiv 1 \pmod 4$, và khi đó $s = 1$. Cho $q \equiv 3 \pmod 4$. Theo @cor:lpos-common-zero, có $x, y, z \in \mathbb{F}_q$, không đồng thời bằng $0$, với $x^2 + y^2 + z^2 = 0$. Vì $-1$ không phải là bình phương nên $z \neq 0$. Vậy $a^2 + b^2 = -1$ với các phần tử $a, b \in \mathbb{F}_q$ nào đó, và một trong hai phần tử này khác $0$, chẳng hạn $a$. Ta chọn tùy ý một phần tử $b' \in \mathcal{O}_K$ có lớp là $b$, và theo bổ đề Hensel, $-1 - b'^2$ là một bình phương trong $K$. Vậy $s = 2$.
3. Nếu một tổng ba bình phương có giá trị $-1$ thì $x^2 + y^2 + z^2 + w^2$ có một nghiệm không tầm thường trong $\mathbb{Q}_2$, và do đó có một nghiệm nguyên thủy trong $\mathbb{Z}_2^4$. Các bình phương modulo $8$ là $0$, $1$ và $4$. Số các thành phần lẻ phải là số chẵn. Với hai thành phần lẻ, tổng bằng $2$ hoặc $6$ modulo $8$, và với bốn thành phần lẻ, tổng bằng $4$. Vậy không có nghiệm nguyên thủy nào modulo $8$, và $s \geq 4$. Số $-7$ bằng $1$ modulo $8$, nên $-7 = w^2$ với $w \in \mathbb{Z}_2$. Khi đó $-1 = 4 + 1 + 1 + w^2$, và $s = 4$.
4. Đặt $\zeta = \zeta_3$. Khi đó $-1 = \zeta + \zeta^2 = (\zeta^2)^2 + \zeta^2$, vì $\zeta^4 = \zeta$. Nếu $-1$ là một bình phương thì trường đã cho là $\mathbb{Q}_2(i)$. Nhưng trường này phân nhánh trên $\mathbb{Q}_2$, còn $\mathbb{Q}_2(\zeta_3)$ thì không. Vậy $s = 2$.
:::

::: solution exr:lpos-l-small
Theo phần 1 của @prop:lpos-zeta, bậc của $L$ không vượt quá $\deg g - 1$, và số hạng hằng số là $1$. Với bậc $1$, ta được $L(u, g) = 1$. Với bậc $2$, đa thức có dạng $1 + a_1u$, và nó chia hết cho $1 - \chi(c)u$. Vậy $L(u, g) = 1 - \chi(c)u$.

Số nghiệm là tổng của $1 + \chi(g(x))$, và tổng này là $q + a_1 = q - \chi(c)$.
:::

::: solution exr:lpos-carlitz-infinity
Ta có $C_t(x) = tx + x^q$, nên $\lambda^{q - 1} = -t$. Do đó $F(\lambda) = F(\sqrt[q - 1]{-t})$, và trường này cũng là $\mathbb{F}_q(\lambda)$. Với $q = 2$, nó là $F$. Tổng quát, đa thức $x^{q - 1} + t$ là đa thức Eisenstein tại $t$, nên $t$ phân nhánh hoàn toàn.

Tại $\infty$, phần tử $\frac1t$ là một phần tử đơn trị hóa, và $\frac1\lambda$ là một nghiệm của $x^{q - 1} + \frac1t$. Đây là một đa thức Eisenstein trên $F_\infty$. Vậy $\infty$ phân nhánh hoàn toàn với $e = q - 1$. Số này nguyên tố cùng nhau với $p$, nên sự phân nhánh là hiền. Toàn bộ nhóm Galois $\mathbb{F}_q^\times$ với $\lambda \mapsto c\lambda$ thuộc về chỗ $\infty$.

Đối với $\mathbb{Q}(\zeta_p)$ với $p$ lẻ, nhóm tại chỗ thực gồm phép đồng nhất và phép liên hợp phức $\zeta \mapsto \zeta^{-1}$. Trong $(\mathbb{Z}/p)^\times$, đó là $\{\pm1\}$. Trong cả hai trường hợp, ta được các phần tử khả nghịch của vành, $\mathbb{Z}^\times$ và $A^\times$.
:::

::: solution exr:lpos-warning
1. Chuẩn của $z$ là tích của các phần tử liên hợp $z^{q^i} = \sum x_j\omega_j^{q^i}$ với $0 \leq i < d$. Đây là tích của $d$ dạng tuyến tính theo các $x_j$, nên nó là một dạng bậc $d$. Các hệ số của nó không thay đổi qua ánh xạ $a \mapsto a^q$, nên chúng thuộc $\mathbb{F}_q$. Chuẩn của $z \neq 0$ khác $0$, nên chỉ có nghiệm tầm thường.
2. Chuẩn $\mathbb{F}_{q^d}^\times \to \mathbb{F}_q^\times$ là $z \mapsto z^{(q^d - 1)/(q - 1)}$, và nó là toàn ánh, vì $\mathbb{F}_{q^d}^\times$ là nhóm cyclic cấp $q^d - 1$. Vậy có $\frac{q^d - 1}{q - 1} = 1 + q + \dots + q^{d - 1}$ nghiệm. Số này bằng $1$ modulo $p$. Ở đây bậc $d$ bằng số biến, nên giả thiết trong @thm:lpos-chevalley-warning không thể làm yếu đi.
3. Ta chia các biến thành các khối có lần lượt $d_1, \dots, d_m$ biến, và lấy $f_i$ là dạng chuẩn của $\mathbb{F}_{q^{d_i}}$ theo các biến của khối $i$. Nếu mọi $f_i$ đều bằng $0$ thì mọi khối đều bằng $0$.
:::

::: solution exr:lpos-frobenius
1. Modulo $Q$, đa thức $C_P(x)$ có đạo hàm $P \not\equiv 0$. Vậy nó có $q^d$ nghiệm khác nhau, với $d = \deg P$, trong một bao đóng đại số của $\ell$. Trong $M$, ta có $C_P(x) = \prod (x - \lambda)$, với tích lấy trên $\lambda \in \Lambda_P$. Ta rút gọn đẳng thức này tại $w$, và các lớp của các $\lambda$ là các nghiệm. Vậy chúng khác nhau.
2. Theo phần 3 của @lem:lpos-carlitz cho $Q$, ta có $C_Q(\lambda) \equiv \lambda^{\lvert Q \rvert}$ tại $w$. Theo cách chọn $\varphi$, ta cũng có $\varphi(\lambda) \equiv \lambda^{\lvert Q \rvert}$. Cả $\varphi(\lambda)$ và $C_Q(\lambda)$ đều thuộc $\Lambda_P$ và có cùng một lớp. Theo phần 1, chúng bằng nhau. Vậy $\varphi = \sigma_Q$.
3. Chỗ $Q$ không phân nhánh, nên nhóm các tự đẳng cấu biến $w$ thành chính nó đẳng cấu với $\operatorname{Gal}(\ell/(A/Q))$ (@thm:lext-decomposition). Nhóm này sinh bởi $\varphi$ và có cấp $f$. Theo @thm:lpos-carlitz, cấp của $\sigma_Q$ là cấp của $Q$ trong $(A/P)^\times$. Vậy mọi chỗ nằm trên $Q$ đều có $f = 1$ khi và chỉ khi $Q \equiv 1 \pmod P$. Điều này tương tự với các số nguyên tố $\ell \equiv 1 \pmod p$ đối với $\mathbb{Q}(\zeta_p)$.
:::

::: solution exr:lpos-reciprocity-again
1. Mỗi lớp khác không modulo $P$ có dạng $cb$ với đúng một $c \in \mathbb{F}_q^\times$ và đúng một đa thức monic $b$ có bậc nhỏ hơn $d$. Gọi $s = \frac{q^d - 1}{q - 1}$ là số các $b$ này. Các nghiệm khác không của $C_P(x)$ là các $c\,C_b(\lambda)$. Theo @eq:lpos-carlitz-eisenstein, tích của chúng là $P$, vì bậc $q^d - 1$ là số chẵn. Tích của mọi $c \in \mathbb{F}_q^\times$ là $-1$. Vậy
$$ P = \prod_{c, b} c\,C_b(\lambda) = (-1)^sw^{q - 1} . $$
Tổng $s = 1 + q + \dots + q^{d - 1}$ có $d$ số hạng lẻ, nên $(-1)^s = (-1)^d$. Do đó $w^{q - 1} = (-1)^dP = P^*$, và $w^{(q - 1)/2}$ là một căn bậc hai của $P^*$.
2. Đa thức $P^*$ không phải là một bình phương trong $F$. Vậy $\sigma \mapsto \frac{\sigma(\sqrt{P^*})}{\sqrt{P^*}}$ là một đồng cấu toàn ánh từ $\operatorname{Gal}(M/F)$ lên $\{\pm1\}$. Nhóm này đẳng cấu với $(A/P)^\times$, một nhóm cyclic cấp chẵn. Ánh xạ $b \mapsto \left(\frac bP\right)$ cũng là một đồng cấu toàn ánh lên $\{\pm1\}$, và chỉ có một đồng cấu như vậy.
3. Cho $\varphi = \sigma_Q$ và trường thặng dư $\ell$ của một chỗ nằm trên $Q$ như trong @exr:lpos-frobenius. Trong $\ell$, ta có
$$ \varphi(\sqrt{P^*}) \equiv (\sqrt{P^*})^{\lvert Q \rvert} = (P^*)^{\frac{\lvert Q \rvert - 1}2}\sqrt{P^*} \equiv \left(\frac{P^*}Q\right)\sqrt{P^*} . $$
Lớp của $\sqrt{P^*}$ khác $0$, và $1 \neq -1$ trong $\ell$. Kết hợp với phần 2, ta có $\left(\frac QP\right) = \left(\frac{P^*}Q\right)$. Theo @eq:lpos-constant, $\left(\frac{(-1)^d}Q\right) = \chi(-1)^{d\deg Q}$, và $\chi(-1) = (-1)^{\frac{q - 1}2}$. Vậy $\left(\frac QP\right) = (-1)^{\frac{q - 1}2\deg P\deg Q}\left(\frac PQ\right)$, và đây là luật thuận nghịch.
:::

::: solution exr:lpos-power-classes
1. Cho $m < n$ là hai số nguyên không chia hết cho $p$, và giả sử $\frac{1 + t^m}{1 + t^n} = z^p$. Vế trái là $1 + t^m + \cdots$. Vậy $z$ là một phần tử khả nghịch có số hạng hằng số $1$, và $z = 1 + at^k + \cdots$ với $a \neq 0$ và $k \geq 1$. Khi đó $z^p = 1 + a^pt^{pk} + \cdots$, và $m = pk$. Đây là một mâu thuẫn. Vậy các phần tử $1 + t^m$ với $p \nmid m$ nằm trong các lớp khác nhau.
2. Cho $m < n$. Các điểm nhảy ít nhất là $1$, nên cả hai mở rộng đều phân nhánh hoàn toàn. Theo @thm:lrmg-norm-index, nhóm $N_{L/K}(L^\times)$ chứa $U_K^{(m + 1)}$, nên nó chứa $U_K^{(n)}$. Nhóm $N_{M/K}(M^\times)$ không chứa $U_K^{(n)}$.
3. Theo @cor:lpos-infinitely-many, với mỗi $m \geq 1$ thỏa mãn $p \nmid m$, có một mở rộng với điểm nhảy $m$. Các nhóm chuẩn có chỉ số $p$, và theo phần 2 chúng khác nhau. Một nhóm con chỉ số $p$ của $\mathbb{Q}_p^\times$ chứa $\mathbb{Q}_p^{\times p}$. Theo @cor:lcdv-units-qp, nhóm thương là một không gian vectơ trên $\mathbb{F}_p$ có số chiều $2$ với $p$ lẻ và $3$ với $p = 2$. Vậy có $p + 1$ nhóm con chỉ số $p$ khi $p$ lẻ, và $7$ khi $p = 2$.
:::

::: solution exr:lpos-global-lang
1. Cho $f$ là một dạng bậc $d$ có $n > d^2$ biến. Ta nhân nó với một mẫu số chung. Khi đó các hệ số là các đa thức có bậc không vượt quá một số $r$ nào đó. Nếu các $x_i$ là các đa thức có bậc không vượt quá $N$ thì $f(x)$ là một đa thức theo $t$ có bậc không vượt quá $dN + r$. Vậy $f(x) = 0$ gồm $dN + r + 1$ phương trình bậc $d$ theo $n(N + 1)$ hệ số. Với $N$ lớn, ta có $d(dN + r + 1) < n(N + 1)$, và @cor:lpos-common-zero cho một nghiệm không tầm thường.
2. Cho $f$ có các hệ số trong $\mathbb{F}_q[[t]]$. Với $m \geq 1$, cho $f_m$ là dạng có được khi cắt các hệ số của $f$ sau $t^{m - 1}$. Theo phần 1, nó có một nghiệm không tầm thường trong $F$, và khi $f_m = 0$ thì điều này tầm thường. Ta nhân nghiệm này với một lũy thừa của $t$ để nó nguyên thủy trong $\mathbb{F}_q[[t]]^n$. Đó là một nghiệm nguyên thủy của $f$ modulo $t^m$. Bây giờ @prop:lhen-compactness cho một nghiệm không tầm thường của $f$.
3. Chẳng hạn $(x^2 + y^2) + t(z^2 + w^2)$. Ở đây $-1$ không phải là bình phương trong $\mathbb{F}_3$. Theo @ex:lpos-sharp với $u = -1$, dạng này chỉ có nghiệm tầm thường trong $\mathbb{F}_3((t))$, và do đó cũng chỉ có nghiệm tầm thường trong $\mathbb{F}_3(t)$.
:::

::: solution exr:lpos-nine
1. Mở rộng này không phân nhánh và có bậc $3$, nên $v_p(N(z)) = 3v_L(z)$ với $z \in L^\times$, và số này chia hết cho $3$. Đặt
$$ f = N(x_1, x_2, x_3) + pN(x_4, x_5, x_6) + p^2N(x_7, x_8, x_9) . $$
Định giá của ba số hạng là $\infty$ hoặc lần lượt nằm trong các lớp $0$, $1$ và $2$ modulo $3$. Vậy các định giá hữu hạn đôi một khác nhau, và định giá của tổng là số nhỏ nhất trong đó. Tổng bằng $0$ chỉ khi cả ba chuẩn đều bằng $0$, tức là chỉ với nghiệm tầm thường. Vậy $9 = 3^2$ biến là không đủ cho các dạng bậc ba.
2. Ta có $\theta^3 = -\theta - 1$. Chuẩn của $a + b\theta + c\theta^2$ là định thức của phép nhân với phần tử này. Trong cơ sở $1, \theta, \theta^2$, ảnh của các phần tử cơ sở là
$$ a + b\theta + c\theta^2 , \qquad -c + (a - c)\theta + b\theta^2 , \qquad -b - (b + c)\theta + (a - c)\theta^2 . $$
Định thức là $a^3 - b^3 + c^3 + ab^2 + ac^2 - 2a^2c - bc^2 + 3abc$.
3. Cho $L/K$ là mở rộng không phân nhánh bậc $d$, và cho $N$ là dạng chuẩn của một cơ sở của $L$ trên $K$. Khi đó $\sum_{i = 0}^{d - 1} \pi^iN(x_{i1}, \dots, x_{id})$ có bậc $d$ và có $d^2$ biến. Định giá của các số hạng nằm trong các lớp khác nhau $i$ modulo $d$, hoặc bằng $\infty$. Vậy chỉ có nghiệm tầm thường.
:::

::: solution exr:lpos-weil-cubic
1. Các đa thức monic bậc $1$ là $t - x$, và $\left(\frac g{t - x}\right) = \chi(g(x))$.
2. Ta viết $\psi(b) = \left(\frac bg\right)$, và $G(r) = \sum_b \psi(b)e(c_2(rb))$ với một lớp $r$, nên $G = G(1)$. Với một phần tử khả nghịch $r$, ta thay $b$ bằng $r^{-1}b$ và được $G(r) = \psi(r)G$. Cho $r$ chia hết cho một nhân tử nguyên tố $P$ của $g$. Như trong chứng minh của @prop:lpos-zeta, có một phần tử khả nghịch $h$ với $h \equiv 1$ modulo $\frac gP$ và $\psi(h) = -1$. Khi đó $rh \equiv r$ modulo $g$. Ta thay $b$ bằng $hb$ và được $G(r) = -G(r) = 0$.

Gọi $E$ là số các phần tử khả nghịch modulo $g$. Vậy $\sum_r \lvert G(r) \rvert^2 = E\lvert G \rvert^2$. Mặt khác, tổng này là
$$ \sum_{b, b'} \psi(b)\psi(b')\sum_r e(c_2(r(b - b'))) . $$
Với $b \neq b'$, ánh xạ $r \mapsto c_2(r(b - b'))$ là tuyến tính và khác $0$: nếu phần dư của $b - b'$ có bậc $j \leq 2$ thì $r = t^{2 - j}$ cho một giá trị khác không. Vậy tổng bên trong bằng $0$. Với $b = b'$, nó bằng $q^3$. Do đó $E\lvert G \rvert^2 = Eq^3$, và $\lvert G \rvert = q^{3/2}$.

Bây giờ ta sắp xếp các lớp $b$ theo $c = c_2(b)$. Với $c = 0$, tổng của $\psi(b)$ trên $\deg b \leq 1$ bằng $0$: ta thay $b$ bằng $c'b$ với một hằng số $c'$ không phải là bình phương, và $\psi(c') = \chi(c')^3 = -1$. Với $c \neq 0$, ta có $b = ca$ với một đa thức monic $a$ bậc $2$, và $\psi(b) = \chi(c)\psi(a)$. Vậy
$$ G = \Bigl( \sum_{c \in \mathbb{F}_q^\times} \chi(c)e(c) \Bigr) \cdot \sum_{\substack{a \text{ monic} \\ \deg a = 2}} \left(\frac ag\right) . $$
Theo luật thuận nghịch với các bậc $3$ và $2$, thừa số thứ hai là $a_2$. Thừa số thứ nhất là một tổng Gauss trên $\mathbb{F}_q$. Cùng phép tính đó, với $\mathbb{F}_q$ thay cho $A/(g)$, cho thấy giá trị tuyệt đối của nó là $\sqrt q$. Vậy $\lvert a_2 \rvert = q$, và $\alpha\beta = a_2$.

3. Đặt $A_k = \mathbb{F}_{q^k}[t]$, và cho $P \in A$ là một đa thức bất khả quy monic bậc $n$. Đặt $m = \gcd(n, k)$. Trong $A_k$, đa thức $P$ là tích của $m$ đa thức bất khả quy khác nhau $P'$ bậc $\frac nm$. Trường thặng dư của $P'$ có bậc $\frac km$ trên $A/(P)$. Một phần tử của $A/(P)$ không phải là bình phương trở thành một bình phương khi và chỉ khi bậc này chẵn. Vậy $\left(\frac g{P'}\right) = z^{k/m}$ với $z = \left(\frac gP\right)$. Các nhân tử ứng với các $P'$ trong tích Euler tại $u^k$ có tích bằng
$$ \bigl( 1 - z^{k/m}u^{kn/m} \bigr)^{-m} = \prod_{\omega^k = 1} \bigl( 1 - z(\omega u)^n \bigr)^{-1} , $$
vì $\omega^n$ chạy $m$ lần qua các căn của đơn vị thỏa mãn $x^{k/m} = 1$. Tích trên mọi $P$ cho thấy hàm L trên $\mathbb{F}_{q^k}$ tại $u^k$ là
$$ \prod_{\omega^k = 1} L(\omega u, g) = \prod_{\omega^k = 1} (1 - \alpha\omega u)(1 - \beta\omega u) = (1 - \alpha^ku^k)(1 - \beta^ku^k) . $$
4. Theo phần 1 và phần 3, số nghiệm trong $\mathbb{F}_{q^k}$ là $q^k - (\alpha^k + \beta^k)$. Vậy $\lvert \alpha^k + \beta^k \rvert \leq Cq^{k/2}$ với mọi $k$. Cho $\lvert \alpha \rvert \geq \lvert \beta \rvert$, và giả sử $\lvert \alpha \rvert > \sqrt q$. Vì $\lvert \alpha\beta \rvert = q$, ta có $\lvert \beta \rvert < \sqrt q$. Khi đó $\lvert \alpha \rvert^k \leq Cq^{k/2} + \lvert \beta \rvert^k \leq (C + 1)q^{k/2}$ với mọi $k$. Với $k$ lớn, điều này sai. Vậy $\lvert \alpha \rvert \leq \sqrt q$, và $\lvert \alpha\beta \rvert = q$ cho $\lvert \alpha \rvert = \lvert \beta \rvert = \sqrt q$. Khi đó $\lvert \alpha^k + \beta^k \rvert \leq 2q^{k/2}$, nên có thể lấy $C = 2$. Một cận thô với một hằng số bất kỳ là đủ để có kết quả chính xác, vì nó đúng trên mọi trường $\mathbb{F}_{q^k}$.
:::

::: solution exr:lpos-compute-l
1. Có $7^3 - 7^2 = 294$ đa thức, và luôn có $a_2 = 7$.

| Giá trị $a_1$ | $0$ | $\pm1$ | $\pm2$ | $\pm3$ | $\pm4$ | $\pm5$ |
| --- | --- | --- | --- | --- | --- | --- |
| số đa thức $g$ với mỗi dấu | $42$ | $28$ | $42$ | $21$ | $28$ | $7$ |

Cận Weil là $\lvert a_1 \rvert \leq 2\sqrt7 = 5.29\dots$, và số nguyên lớn nhất có thể có, là $5$, thật sự xuất hiện.

2. Có $3^5 - 3^4 = 162$ đa thức với $32$ hàm L khác nhau. Luôn có $a_3 = 3a_1$ và $a_4 = 9$. Hệ số $a_1$ đi từ $-3$ đến $3$, và $a_2$ đi từ $-2$ đến $7$. Các hệ thức này nói rằng
$$ L(u, g) = 9u^4 L\Bigl( \frac1{3u}, g \Bigr) . $$
Vậy nếu $u$ là một nghiệm thì $\frac1{3u}$ cũng là một nghiệm. Ánh xạ này biến đường tròn $\lvert u \rvert = 3^{-1/2}$ thành chính nó, và trên đường tròn này nó là phép liên hợp phức. Các hệ thức không chứng tỏ được rằng các nghiệm nằm trên đường tròn. Một chương trình có thể kiểm tra điều này cho từng hàm L trong $32$ hàm L này.
:::

::: solution exr:lpos-lean
```lean
import Mathlib.FieldTheory.ChevalleyWarning
import Mathlib.RingTheory.MvPolynomial.Homogeneous

open MvPolynomial

theorem exists_nontrivial_zero {K σ : Type*} [Field K] [Fintype K]
    [Fintype σ] {d : ℕ} (f : MvPolynomial σ K)
    (hf : f.IsHomogeneous d) (hd : d ≠ 0) (h : d < Fintype.card σ) :
    ∃ x : σ → K, x ≠ 0 ∧ eval x f = 0 := by
  classical
  obtain ⟨p, hp⟩ := CharP.exists K
  have h0 : eval (0 : σ → K) f = 0 := by
    rw [MvPolynomial.eval_zero]
    exact hf.coeff_eq_zero (by simpa using hd.symm)
  have hdvd : p ∣ Fintype.card { x : σ → K // eval x f = 0 } :=
    char_dvd_card_solutions p (lt_of_le_of_lt hf.totalDegree_le h)
  have hprime : p.Prime :=
    (CharP.char_is_prime_or_zero K p).resolve_right (CharP.char_ne_zero_of_finite K p)
  by_contra hne
  have hone : Fintype.card { x : σ → K // eval x f = 0 } = 1 := by
    rw [Fintype.card_eq_one_iff]
    refine ⟨⟨0, h0⟩, fun y => Subtype.ext ?_⟩
    by_contra hy
    exact hne ⟨y.1, hy, y.2⟩
  rw [hone] at hdvd
  exact hprime.one_lt.ne' (Nat.dvd_one.mp hdvd)
```
Nếu $0$ là nghiệm duy nhất thì số nghiệm bằng $1$. Theo định lý Chevalley-Warning, số này chia hết cho số nguyên tố $p$.
:::
