---
title: "Lời giải"
source: content/T5-local-fields/04-complete-dvrs/solutions.md
source_hash: "b3be7315"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lcdv-opening
1. Số $8 = 1 + 7$ có mức $1$, và hai lần nâng lên lũy thừa bậc bảy đưa nó tới mức $3$. Vậy đáp số là $3$.
2. $(1 + t^2)^{25} = 1 + t^{50}$ có mức $50$. Số $26 = 1 + 5^2$ có mức $2$, và $26^{25}$ có mức $4$.
3. $u^2 - 1 = (u - 1)(u + 1)$ là tích của hai số chẵn liên tiếp, và một trong hai số đó chia hết cho $4$.
:::

::: answer chk:lcdv-modules
1. $M$ được sinh bởi một phần tử, nên $M \cong \mathbb{Z}_p$ hoặc $M \cong \mathbb{Z}/p^n$ với $n \geq 1$.
2. Ở chỗ các tổng $\sum_j c_{ij}\pi^j$ hội tụ trong $\mathcal{O}_K$.
3. $e_K = 2$, $f = 1$ và $q = 2$, theo @ex:lcdv-gaussian.
:::

::: answer chk:lcdv-teichmuller
1. $2^7 = 128 \equiv 30$ và $3^7 = 2187 \equiv 31 \pmod{49}$. Vậy $[2] \equiv 30$ và $[3] \equiv 31$.
2. Các hằng số $a \in \mathbb{F}_9$. Chúng bảo toàn tích và nằm trong lớp của chính mình, nên $[a] = a$.
3. Phần tử $a$ phải có một căn bậc $p^n$ trong $k$ với mỗi $n$. Trong $\mathbb{F}_p(s)$, chỉ các phần tử của $\mathbb{F}_p$ có tính chất này.
:::

::: answer chk:lcdv-equal
1. Mọi trường nằm trong $\mathbb{Q}_p$ đều có đặc số $0$.
2. Trường thặng dư là $\mathbb{F}_4$, nên $K \cong \mathbb{F}_4((X))$, trong đó $P$ ứng với $X$. Lớp của $t$ có cấp $3$. Vậy $\lim t^{4^n}$ là một phần tử có cấp $3$.
3. Không. Một căn bậc hai của $2$ trong $\mathbb{Q}((X))$ sẽ nằm trong $\mathbb{Q}[[X]]$, và hạng tử tự do của nó sẽ là một căn bậc hai hữu tỉ của $2$. Bổ sung đầy đủ này thì chứa $\theta$ với $\theta^2 = 2$.
:::

::: answer chk:lcdv-filtration
1. Trong cả hai trường hợp $q = 2$, nên chỉ số là $1 \cdot 2^2 = 4$.
2. Ở đây $e = 2$ và $n = 1$ là mức tới hạn, với $c = 1$. Lớp $1$ có ảnh là $1^3 + 1 = 2 \neq 0$ trong $\mathbb{F}_3$. Vậy mức đúng bằng $3$. Tính trực tiếp, $(1 + \pi)^3 = 1 + 3\pi + 3\pi^2 + \pi^3 = 1 + 2\pi^3 + \pi^4$.
3. Lấy $e = 1$ và $n = 1 > \frac1{p - 1}$ trong phần 2 của @lem:lcdv-p-power. Với $p = 2$, ta cần $n = 2$. Vậy mỗi phần tử của $1 + 8\mathbb{Z}_2$ là một bình phương, còn các phần tử của $1 + 4\mathbb{Z}_2$ không phải đều là bình phương.
:::

::: answer chk:lcdv-logarithm
1. $\exp x$ xác định với $x \in 3\mathbb{Z}_3$, và $\log u$ xác định với $u \in 1 + 3\mathbb{Z}_3$.
2. Các số hạng $x^n/n$ với $x = 7$ có định giá $n$ khi $n < 7$ và có định giá ít nhất là $6$ khi $n \geq 7$. Vậy ba số hạng với $n \leq 3$ là đủ.
3. $\log 11 = 10 - 50 + \frac{1000}3 - \cdots \equiv 85 \pmod{125}$, vì mọi số hạng kể từ số hạng thứ ba đều chia hết cho $125$. Điều kiện là $a\log 6 \equiv \log 11 \pmod{125}$, nên $55a \equiv 85$ và $11a \equiv 17 \pmod{25}$. Từ đó ta được $a \equiv 22$. Quả thật $6^{22} \equiv 11 \pmod{125}$.
:::

::: answer chk:lcdv-units
1. Ta có $v_2(5^a - 1) = v_2(\log 5^a) = 2 + v_2(a)$. Vậy điều kiện là $16 \mid a$.
2. $d = 2$, $q = 3$ và $p^r = 3$, nên $K^\times \cong \mathbb{Z} \times \mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}_3^2$.
3. $(1 + t)^2(1 + t^3) = (1 + t^2)(1 + t^3) = 1 + t^2 + t^3 + t^5$, và modulo $t^4$ đây là phần tử đã cho.
:::

::: answer chk:lcdv-powers
1. Với $\mathbb{Q}_5$, chỉ số là $4 \cdot 4 = 16$. Với $\mathbb{Q}_2$, ta có $\lvert 4 \rvert^{-1} = 4$ và $\mu_4(\mathbb{Q}_2) = \{\pm1\}$, nên chỉ số là $4 \cdot 2 \cdot 4 = 32$.
2. Chỉ số của $U_K^3$ là $\lvert \mu_3(\mathbb{Q}_p) \rvert/\lvert 3 \rvert_p$. Nó bằng $1$ khi và chỉ khi $p \equiv 2 \pmod 3$, kể cả khi $p = 2$.
3. Vì $-1 \equiv 7 \pmod 8$, số $-1$ nằm trong lớp của $7$. Số $\frac12 = 2 \cdot \frac14$ nằm trong lớp của $2$, và $24 = 4 \cdot 6$ nằm trong lớp của $6$.
:::

::: answer chk:lcdv-classification
1. $K$ có đặc số $0$ và $p = 5$, với $f = 2$ và $e_K = 3$. Vậy $K$ là một mở rộng của $\mathbb{Q}_5$ có bậc $6$.
2. Không. Bổ sung đầy đủ này chứa $\mathbb{Q}$, nên nó có đặc số $0$.
3. Các định giá $n - v_3(n)$ nhỏ hơn $10$ khi $n \leq 9$, và chúng là $10, 11, 11$ khi $n = 10, 11, 12$. Vậy $T = 9$, và $g = 2$.
:::

## Bài tập

::: solution exr:lcdv-teichmuller-seven
Theo phần 2 của @thm:lcdv-teichmuller, $[3] \equiv 3^{49} \pmod{7^3}$. Ta có $3^7 = 2187 \equiv 129 \pmod{343}$ và $129^7 \equiv 325$. Vậy $[3] \equiv 325 = 3 + 4 \cdot 7 + 6 \cdot 7^2$. Lớp của $3$ có cấp $6$ trong $\mathbb{F}_7^\times$, và $3^3 \equiv -1$. Vậy $[3]^3 = [-1] = -1$. Ta kiểm tra: $325 \equiv -18$, $18^2 = 324 \equiv -19$ và $18 \cdot 19 = 342 \equiv -1$, nên $(-18)^3 = -18 \cdot 324 \equiv 18 \cdot 19 \equiv -1 \pmod{343}$.
:::

::: solution exr:lcdv-ten
Phần tử khả nghịch $10 = 1 + 3^2$ của $\mathbb{Z}_3$ có mức $2$. Ở đây $e = 1$ và $2 > \frac12$, nên mỗi lần lấy lập phương nâng mức thêm $1$ (@lem:lcdv-p-power). Số mũ là $n + 2$.

Vậy $3^{n + 2}$ là ước của $10^{3^n} - 1$ và không là ước của $10^{3^{n - 1}} - 1$ khi $n \geq 1$. Cấp của $10$ modulo $3^{n + 2}$ là một ước của $3^n$, nên nó bằng $3^n$. Đây là độ dài chu kỳ của số thập phân $\frac1{3^{n + 2}}$. Chẳng hạn $\frac1{27} = 0.037037\ldots$
:::

::: solution exr:lcdv-squares-five
Lớp của $2$ không phải là một bình phương trong $\mathbb{F}_5$. Vậy $1, 2, 5, 10$ là một hệ đại diện theo @cor:lcdv-square-classes. Ta có $-1 \equiv 2^2$, nên $-1$ nằm trong lớp của $1$. Phần tử khả nghịch $3$ không phải là một bình phương, nên nó nằm trong lớp của $2$. Ta có $30 = 5 \cdot 6$ với $6 \equiv 1$, nên $30$ nằm trong lớp của $5$. Số $\frac4{45} = 5^{-1}(\frac23)^2 = 5 \cdot (\frac2{15})^2$ nằm trong lớp của $5$.
:::

::: solution exr:lcdv-cubes-seven
$\mathbb{F}_7^\times$ có các phần tử có cấp $3$, nên $\mu_3(\mathbb{Q}_7)$ có ba phần tử, và $\lvert 3 \rvert_7 = 1$. Chỉ số là $3 \cdot 3 = 9$. Các lập phương trong $\mathbb{F}_7^\times$ là $\pm1$, và $1, 2, 4$ đại diện cho các lớp modulo chúng. Vậy các đại diện là $7^i \cdot \{1, 2, 4\}$ với $i = 0, 1, 2$, tức là $1, 2, 4, 7, 14, 28, 49, 98, 196$.
:::

::: solution exr:lcdv-log-two
1. Với $\mathbb{Q}_2$, ta có $\frac e{p - 1} = 1$, nên trong phần 2 của @thm:lcdv-log-exp ta được phép lấy $n = 2$. Lôgarit là một song ánh $U^{(2)} \to \mathfrak{m}^2$.
2. Ta có $1 + 2\mathbb{Z}_2 = \{\pm1\} \times (1 + 4\mathbb{Z}_2)$ và $\log(-1) = 0$. Vậy ảnh vẫn là $4\mathbb{Z}_2$, và nghịch ảnh của mỗi điểm là một cặp $u, -u$.
:::

::: solution exr:lcdv-exp-p
Số hạng $p^n/n!$ có định giá $n - \frac{n - s_p(n)}{p - 1} \geq n - \frac{n - 1}{p - 1}$. Với $p \geq 5$ và $n \geq 3$, số này ít nhất là $n - \frac{n - 1}4 \geq \frac52$, nên nó ít nhất là $3$. Chỉ còn lại các số hạng với $n \leq 2$.

Với $p = 3$, các định giá khi $n = 1, \dots, 6$ là $1, 2, 2, 3, 4, 4$. Khi $n \geq 6$, chúng ít nhất là $n - \frac{n - 1}2 \geq \frac72$. Vậy
$$ \exp(3) \equiv 1 + 3 + \frac92 + \frac{27}6 = 4 + 9 = 13 \pmod{27} . $$
Ở đây số hạng $\frac{27}6$ có đóng góp, và đó là lý do $p = 3$ là một ngoại lệ.
:::

::: solution exr:lcdv-roots-of-unity
Cho $\zeta \in \mathbb{Q}_p$ có cấp là số nguyên tố $l$. Nếu $l \neq p$ thì $\zeta$ là một trong $p - 1$ căn của đơn vị có cấp nguyên tố cùng nhau với $p$, nên $l$ là ước của $p - 1$, và với mỗi $l$ như vậy có một phần tử có cấp $l$. Nếu $l = p$ thì @cor:lcdv-p-roots nói rằng $p - 1$ là ước của $1$, nên $p = 2$ và $\zeta = -1$.

Trong $\mathbb{Q}_2$, các căn của đơn vị có cấp lẻ lập thành một nhóm có cấp $1$. Các căn của đơn vị có cấp là lũy thừa của $2$ lập thành một nhóm cyclic. Nếu nhóm này có một phần tử $i$ có cấp $4$ thì $-1$ sẽ là một bình phương trong $\mathbb{Q}_2$, nhưng $-1 \not\equiv 1 \pmod 8$. Vậy $\pm1$ là tất cả các căn của đơn vị trong $\mathbb{Q}_2$. Trong $\mathbb{Q}_3$, có hai căn của đơn vị có cấp nguyên tố cùng nhau với $3$, và không có căn nào có cấp $3$. Vậy ở đây cũng chỉ còn $\pm1$.
:::

::: solution exr:lcdv-teichmuller-sum
1. Lớp $-1$ có cấp $2$ vì $p$ lẻ. Phần tử $-1 \in K$ là một căn của đơn vị nằm trong lớp này và có cấp nguyên tố cùng nhau với $p$, nên $[-1] = -1$ và $[-a] = [-1][a] = -[a]$. Trong $\mathbb{Z}_5$, ta có $[1] + [2] \equiv 1 + 7 = 8 \pmod{25}$ và $[3] \equiv 18$.

2. Lớp của $2$ có cấp $3$ trong $\mathbb{F}_7^\times$, nên $x = [2]$ thỏa mãn $x^2 + x + 1 = 0$. Vậy $1 + x = -x^2 = [-4] = [3]$.

3. Chia cho $[a]$, và đặt $x = [b/a]$. Nếu $b/a$ có cấp $3$ thì $x$ cũng vậy. Như trong phần 2, $1 + x = -x^2 = [-(b/a)^2] = [1 + b/a]$, vì $1 + b/a + (b/a)^2 = 0$ trong $k$.

Ngược lại, giả sử $1 + x = y$ với các căn của đơn vị $x$ và $y = [1 + b/a]$. Trường $\mathbb{Q}(x)$ là một trường số, và nó có một phép nhúng vào $\mathbb{C}$. Ở đó $\lvert x \rvert = \lvert 1 + x \rvert = 1$. Vậy $1 = (1 + x)(1 + \bar x) = 2 + x + \bar x$, phần thực của $x$ là $-\frac12$, và $x$ là một căn bậc ba của đơn vị với $x \neq 1$. Vậy $x$ có cấp $3$, và lớp $b/a$ của nó cũng vậy.
:::

::: solution exr:lcdv-binomial
1. Với một số nguyên $a \geq 0$, số $\binom an$ là một số nguyên. Hàm đa thức $a \mapsto \binom an$ liên tục trên $\mathbb{Z}_p$, các số nguyên $a \geq 0$ trù mật trong $\mathbb{Z}_p$, và $\mathbb{Z}_p$ đóng trong $\mathbb{Q}_p$. Vậy $\binom an \in \mathbb{Z}_p$. Nếu $K$ có đặc số $p$, ta lấy ảnh của số này trong $\mathbb{F}_p \subset K$.

Đặt $x = u - 1$. Các số hạng của chuỗi có định giá ít nhất là $n$, nên chuỗi hội tụ. Cho $a_j \geq 0$ là các số nguyên với $a_j \to a$. Với mỗi $N$, các số $\binom{a_j}n$ với $n < N$ hội tụ tới $\binom an$. Vậy khi $j$ đủ lớn, các tổng $\sum_n \binom{a_j}nx^n = u^{a_j}$ và $\sum_n \binom anx^n$ đồng dư modulo $\pi^N$. Các tổng thứ nhất hội tụ tới $u^a$.

2. Với $a = \frac12$ và $x = 5$, ta có $\binom a2 = -\frac18$, và các số hạng từ $n = 3$ trở đi chia hết cho $125$. Vậy $6^{1/2} \equiv 1 + \frac52 - \frac{25}8 \pmod{125}$. Modulo $125$, ta có $\frac52 = 5 \cdot 63 \equiv 65$ và $\frac18 \equiv 47$, nên $-\frac{25}8 \equiv -1175 \equiv 75$. Tổng là $141 \equiv 16$. Quả thật $16^2 = 256 \equiv 6 \pmod{125}$.
:::

::: solution exr:lcdv-finite-index
Cho $H \subseteq U_K$ có chỉ số $m$. Khi đó $u^m \in H$ với mọi $u \in U_K$. Theo @prop:lhen-powers, mỗi $u$ với $\lvert u - 1 \rvert < \lvert m \rvert^2$ bằng $v^m$ với $\lvert v - 1 \rvert < \lvert m \rvert \leq 1$, nên $v$ là phần tử khả nghịch. Vậy $H$ chứa một $U_K^{(n)}$ nào đó, và nó mở. Với $H \subseteq K^\times$ có chỉ số $m$, ta có $K^{\times m} \subseteq H$, và $K^{\times m}$ là mở.
:::

::: solution exr:lcdv-finite-index-p
Gọi $V$ là thương của $U_K^{(1)}$ theo nhóm các lũy thừa bậc $p$. Theo @thm:lcdv-units-p, nó là tích của vô hạn bản sao của $\mathbb{F}_p$, nên nó là một không gian vectơ vô hạn chiều trên $\mathbb{F}_p$. Mỗi ánh xạ tuyến tính khác không $V \to \mathbb{F}_p$ có hạt nhân với chỉ số $p$. Một ánh xạ tuyến tính có thể nhận các giá trị bất kỳ trên một cơ sở, nên tập các ánh xạ tuyến tính là không đếm được. Mỗi hạt nhân chỉ ứng với $p - 1$ ánh xạ khác không, nên tập các nhóm con có chỉ số $p$ trong $U_K^{(1)}$ là không đếm được.

Một nhóm con mở chứa một $U_K^{(n)}$ nào đó. Nhóm hữu hạn $U_K^{(1)}/U_K^{(n)}$ có hữu hạn nhóm con. Vậy tập các nhóm con mở là đếm được. Do đó có một nhóm con có chỉ số $p$ mà không mở.
:::

::: solution exr:lcdv-iwasawa-log
1. Cho $x \in K^\times$ với $v_K(x) = n$, và đặt $M = e_K(q - 1)$. Phần tử $x^{e_K}p^{-n}$ là khả nghịch trong $\mathcal{O}_K$, nên $u = x^Mp^{-n(q - 1)}$ là một phần tử khả nghịch chính. Nếu $\log_\lambda$ tồn tại thì $M\log_\lambda(x) = n(q - 1)\lambda + \log u$. Vậy có nhiều nhất một ánh xạ như thế, cụ thể là
$$ \log_\lambda(x) = \frac{n(q - 1)\lambda + \log(x^Mp^{-n(q - 1)})}M . $$
Công thức này xác định một đồng cấu, vì $x \mapsto n$ là một đồng cấu và $\log$ cũng vậy. Với $x \in U_K^{(1)}$, nó cho $\frac1M\log(x^M) = \log x$. Với $x = p$, ta có $n = e_K$ và $u = p^Mp^{-M} = 1$, và giá trị là $\lambda$.

2. $\log_0(x) = 0$ có nghĩa là $u$ là một căn của đơn vị. Vậy một lũy thừa nào đó của $x$ với số mũ dương là một lũy thừa của $p$. Ngược lại, từ $x^s = p^r$ với $s \geq 1$ suy ra $s\log_0(x) = r\log_0(p) = 0$. Vậy hạt nhân gồm các $x$ có một lũy thừa với số mũ dương nằm trong $p^{\mathbb{Z}}$.

3. $\log_0(10) = \log_0(2) = \frac14\log 16$. Với $x = 15$, ta có $\log 16 \equiv 15 - \frac{225}2 \pmod{125}$, vì số hạng thứ ba $\frac{15^3}3 = 1125$ và mọi số hạng sau đó chia hết cho $125$. Modulo $25$, số này là $15$. Vậy $\log_0(10) \equiv \frac{15}4 \equiv 15 \cdot 19 = 285 \equiv 10 \pmod{25}$.
:::

::: solution exr:lcdv-degree-p
1. Chứng minh của tiêu chuẩn Eisenstein vẫn đúng trên $\mathbb{Z}_p$. Cho $g$ là một đa thức bậc $n \geq 1$ trên $\mathbb{Z}_p$ có hệ số cao nhất 1, với mọi hệ số khác chia hết cho $p$ và với hạng tử tự do không chia hết cho $p^2$. Nếu $g = g_1g_2$, trong đó hai nhân tử trên $\mathbb{Q}_p$ có hệ số cao nhất 1 và có bậc dương, thì các nhân tử này có hệ số trong $\mathbb{Z}_p$, theo tính nhân của chuẩn Gauss (@thm:labs-gauss-norm). Modulo $p$, cả hai nhân tử là lũy thừa của $x$. Vậy cả hai hạng tử tự do chia hết cho $p$, và tích của chúng chia hết cho $p^2$. Đây là một mâu thuẫn. Đa thức $x^p - p$ có dạng này. Đối với $\alpha$, ta lấy đa thức của $\alpha - 1$, tức là
$$ (y + 1)^p - 1 - p = y^p + \sum_{i = 1}^{p - 1} \binom piy^i - p . $$

2. Một đẳng cấu trên $\mathbb{Q}_p$ ánh xạ $\beta$ thành một căn bậc $p$ của $p$ trong $\mathbb{Q}_p(\alpha)$. Vì vậy ta giả sử $\beta \in \mathbb{Q}_p(\alpha)$. Lấy $\zeta$ có cấp $p$, đặt $F = \mathbb{Q}_p(\zeta)$ và $r = [F : \mathbb{Q}_p]$. Nhóm Galois của $F$ nhúng được vào $\mathbb{F}_p^\times$, nên $r$ là ước của $p - 1$. Bậc của $L = F(\alpha)$ trên $\mathbb{Q}_p$ chia hết cho $p$ và cho $r$, và nó nhiều nhất là $pr$. Vậy $[L : F] = p$, và $L$ là một mở rộng Galois của $F$ có bậc $p$ và chứa $\beta$. Gọi $\sigma$ là tự đẳng cấu với $\sigma(\alpha) = \zeta\alpha$. Khi đó $\sigma(\beta) = \zeta^j\beta$ với một $j$ nào đó, nên $c = \beta\alpha^{-j}$ bất biến dưới $\sigma$ và nằm trong $F$. Lũy thừa bậc $p$ của nó là $c^p = p(1 + p)^{-j}$. Lấy chuẩn từ $F$ xuống $\mathbb{Q}_p$, ta được
$$ N(c)^p = p^r(1 + p)^{-jr} . $$
Định giá của vế trái chia hết cho $p$, còn định giá của vế phải là $r < p$ với $r \geq 1$. Đây là một mâu thuẫn.
:::

::: solution exr:lcdv-gaussian-units
1. Theo @ex:lcdv-gaussian, ta có $e_K = 2$ và $f = 1$, nên $q = 2$, $d = 2$ và $U_K = U_K^{(1)}$. Phần tử $i$ có cấp $4$. Một phần tử có cấp $8$ sẽ là một nghiệm của $x^4 + 1$. Với $x = y + 1$, đa thức này là $y^4 + 4y^3 + 6y^2 + 4y + 2$, bất khả quy trên $\mathbb{Q}_2$ theo lập luận của Eisenstein (@exr:lcdv-degree-p). Vậy phần tử đó sẽ có bậc $4$ trên $\mathbb{Q}_2$, nhưng $K$ có bậc $2$. Bây giờ ta dùng @thm:lcdv-units-zero.

2. $\mu_2(K) = \{\pm1\}$ và $\lvert 2 \rvert_K = \frac14$. Chỉ số là $2 \cdot 4 = 8$. Theo @prop:lhen-powers, mỗi $u$ với $v_K(u - 1) > 2v_K(2) = 4$ là một bình phương.

3. Mức tới hạn là $\frac e{p - 1} = 2$. Theo @lem:lcdv-p-power, bình phương của một phần tử khả nghịch có mức $1$ có mức $2$. Bình phương của một phần tử khả nghịch có mức $2$ có mức ít nhất là $5$, vì $a^2 + ca = a^2 + a$ bằng $0$ trên $\mathbb{F}_2$. Bình phương của một phần tử khả nghịch có mức $n \geq 3$ có mức $n + 2 \geq 5$. Vậy một bình phương có mức $2$ hoặc có mức ít nhất là $5$.

Các phần tử khả nghịch $i$ và $2 + i$ có mức $1$, vì $i - 1 = i\pi$ và $2 + i - 1 = \pi$. Tích $i(2 + i) = -1 + 2i$ có mức $3$, vì $-2 + 2i = 2i(1 + i) = \pi^3$. Số $5 = 1 + 4$ có mức $4$. Một thừa số có mức $4$ không làm thay đổi một mức thấp hơn. Vậy bảy tích của một số phần tử trong các phần tử $i, 2 + i, 5$ có các mức $1, 1, 3, 4, 1, 1, 3$, và không có tích nào là một bình phương. Do đó ba phần tử này là một cơ sở của $U_K$ modulo các bình phương, một nhóm có $8$ phần tử.

$\mathbb{Z}_2$-môđun $U_K$ là tách, vì $u^{2^n} \to 1$ đều theo $u$. Theo @lem:lcdv-generators cho vành $\mathbb{Z}_2$, các phần tử $i, 2 + i, 5$ sinh ra nó. Modulo phần xoắn, $U_K$ là môđun tự do hạng $2$ và được sinh bởi $2 + i$ và $5$, nên hai phần tử này là một cơ sở ở đó. Nếu $i^a(2 + i)^b5^c = 1$ thì $b = c = 0$, và do đó $a = 0$.
:::

::: solution exr:lcdv-other-coefficient-field
1. Gọi $\varphi$ là ánh xạ biến $g(s) \in \mathbb{Q}[s]$ thành $g(s + t) \in k[[t]]$. Với $g \neq 0$, hạng tử tự do là $g(s) \neq 0$, nên $g(s + t)$ khả nghịch. Vậy $\varphi$ mở rộng thành một đồng cấu trường $k \to k[[t]]$ với ảnh $\mathbb{Q}(s + t)$. Lớp của $\varphi(a)$ là $a$. Vậy ảnh này là một trường hệ số, và nó chứa $s + t$, một chuỗi không phải là hằng.

2. Cho $k_0$ là một trường hệ số với $s: k \to k_0$, lấy $a \in k$, và gọi $g$ là đa thức tối tiểu của nó trên $\mathbb{Q}$. Đẳng cấu $s$ là ánh xạ đồng nhất trên $\mathbb{Q}$, nên $g(s(a)) = 0$. Hằng số $a$ là một nghiệm của $g$ trong cùng lớp đó. Nghiệm này là nghiệm đơn modulo $t$. Theo tính duy nhất trong @prop:lhen-newton, $s(a) = a$.
:::

::: solution exr:lcdv-leopoldt
1. Mỗi $U_{F_v}/U_v^{(1)}$ là một nhóm hữu hạn, và có nhiều nhất hai chỗ nằm trên $p$. Vậy $E_1$ là hạt nhân của một đồng cấu từ $E$ đến một nhóm hữu hạn.

2. Các căn của đơn vị trong trường thực $F$ là $\pm1$, nên $\varepsilon$ không phải là một căn của đơn vị, và ảnh của nó trong $F_v$ cũng không phải. Theo phần 3 của @thm:lcdv-log-exp, $\log\varepsilon \neq 0$. Theo định lý Dirichlet (@thm:unth-dirichlet), nhóm $E$ có hạng $1$, nên $E_1$ là tích của một nhóm con của $\{\pm1\}$ và của $\varepsilon_0^{\mathbb{Z}}$ với một $\varepsilon_0 \neq \pm1$ nào đó. Ánh xạ $a \mapsto \varepsilon_0^a$ từ $\mathbb{Z}_p$ đến tích của các $U_v^{(1)}$ là liên tục, và ảnh của nó là compact. Vậy ảnh này là bao đóng của $\varepsilon_0^{\mathbb{Z}}$. Ánh xạ là đơn ánh, vì $\log(\varepsilon_0^a) = a\log\varepsilon_0$. Vậy bao đóng của $E_1$ có hạng $1$.

3. Cho $\varepsilon_1, \varepsilon_2$ sinh ra một nhóm con có chỉ số hữu hạn trong $E_1$. Ta cần khẳng định sau: nếu $a, b \in \mathbb{Z}_p$ và $\varepsilon_1^a\varepsilon_2^b = 1$ trong $U_v^{(1)}$ với mọi $v \mid p$ thì $a = b = 0$. Với các số nguyên $a, b$, điều này đúng, vì $F$ nhúng được vào $F_v$. Với $a, b \in \mathbb{Z}_p$, phần tử $\varepsilon_1^a\varepsilon_2^b$ nói chung không thuộc $F$, và nó không cho biết gì về các phần tử khả nghịch của $F$. Ta phải chứng tỏ rằng các vectơ $(\log\varepsilon_i)_v$ độc lập tuyến tính trên $\mathbb{Q}_p$. Giả thuyết đã được chứng minh khi $F$ là một mở rộng abel của $\mathbb{Q}$, nhờ một dạng $p$-adic của định lý Baker về lôgarit [@washington1997, Chương 5]. Trong trường hợp tổng quát, tính đến tháng 12 năm 2026 chưa có chứng minh nào đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 8 tháng 12 năm 2026, tuyên bố giả thuyết cho mọi trường số và mọi số nguyên tố [@openai2026r], và lời giải này không dùng đến nó.
:::

::: solution exr:lcdv-compute-index
Ta cần biết $p$ và đặc số của $K$, và khi đặc số là $0$ thì cần thêm $d$, $q$ và cấp $p^r$ của nhóm các căn của đơn vị có cấp là lũy thừa của $p$. Khi đó $\lvert \mu_m(K) \rvert = \gcd(m, (q - 1)p^r)$, và chỉ số là $m\lvert \mu_m(K) \rvert p^{dv_p(m)}$. Với $\mathbb{Q}_2(i)$, ta có $q = 2$ và $2^r = 4$. Với $\mathbb{Q}_2(\sqrt5)$, ta có $q = 4$ và $2^r = 2$. Với $\mathbb{Q}_3(\sqrt{-3})$ và $\mathbb{Q}_3(\sqrt3)$, ta có $q = 3$, còn $3^r$ lần lượt là $3$ và $1$.

| $K$ | $m = 2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{Q}_2$ | $8$ | $3$ | $32$ | $5$ | $24$ |
| $\mathbb{Q}_3$ | $4$ | $9$ | $8$ | $5$ | $36$ |
| $\mathbb{Q}_5$ | $4$ | $3$ | $16$ | $25$ | $12$ |
| $\mathbb{Q}_7$ | $4$ | $9$ | $8$ | $5$ | $36$ |
| $\mathbb{Q}_2(i)$ | $16$ | $3$ | $256$ | $5$ | $48$ |
| $\mathbb{Q}_2(\sqrt5)$ | $16$ | $9$ | $128$ | $5$ | $144$ |
| $\mathbb{Q}_3(\sqrt{-3})$ | $4$ | $81$ | $8$ | $5$ | $324$ |
| $\mathbb{Q}_3(\sqrt3)$ | $4$ | $27$ | $8$ | $5$ | $108$ |
| $\mathbb{F}_4((t))$ | $\infty$ | $9$ | $\infty$ | $5$ | $\infty$ |
| $\mathbb{F}_9((t))$ | $4$ | $\infty$ | $16$ | $5$ | $\infty$ |

Theo @prop:lhen-powers, mọi phần tử của $1 + p^N\mathbb{Z}_p$ là lũy thừa bậc $m$ nếu $N \geq 2v_p(m) + 1$. Vậy một phép đếm modulo $p^N$ với $N$ này là một chứng minh. Hàm `CountIndex` trong `examples/T5/units` thực hiện phép đếm đó.
:::

::: solution exr:lcdv-lean-dvr
```lean
import Mathlib.NumberTheory.Padics.PadicIntegers
import Mathlib.RingTheory.DiscreteValuationRing.Basic

theorem eq_unit_mul_pow {p : ℕ} [Fact p.Prime] {x : ℤ_[p]} (hx : x ≠ 0) :
    ∃ (n : ℕ) (u : ℤ_[p]ˣ), x = u * (p : ℤ_[p]) ^ n :=
  ⟨x.valuation, PadicInt.unitCoeff hx, PadicInt.unitCoeff_spec hx⟩

theorem padicInt_isDVR (p : ℕ) [Fact p.Prime] :
    IsDiscreteValuationRing ℤ_[p] := by
  apply IsDiscreteValuationRing.ofHasUnitMulPowIrreducibleFactorization
  refine ⟨p, PadicInt.irreducible_p, fun {x} hx => ?_⟩
  obtain ⟨n, u, h⟩ := eq_unit_mul_pow hx
  exact ⟨n, u, by rw [h, mul_comm]⟩
```
Bổ đề `PadicInt.unitCoeff_spec` chia $x$ cho đúng lũy thừa cần thiết của $p$. Định lý thứ hai là định nghĩa bằng một phần tử bất khả quy: mỗi $x \neq 0$ là một lũy thừa của $p$ nhân với một phần tử khả nghịch.
:::
