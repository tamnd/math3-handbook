---
title: "Lời giải"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/solutions.md
source_hash: "8a9a326e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dzet-opening
1. Đĩa $x^2 + y^2 \leq 10$ có $37$ điểm, nên $I(10) = 36/4 = 9$. Phép đếm kia là $10 - 3 + 2 - 1 + 1 = 9$, từ $d = 1, 3, 5, 7, 9$.
2. $\frac{2\pi}{2\sqrt8} = 1.11\ldots$. Đặc trưng là $1, 1, -1, -1$ tại $1, 3, 5, 7$, nên chuỗi là $1 + \frac13 - \frac15 - \frac17 + \frac19 + \frac1{11} - \cdots$.
3. Các giá trị khác $0$ lần lượt là $1$ và $-1$ xen kẽ nhau. Vậy mọi tổng của các giá trị liên tiếp là $-1$, $0$ hoặc $1$.
:::

::: answer chk:dzet-series
1. Nó hội tụ với $s > 0$, vì các tổng của các hệ số bị chặn. Với $s \leq 0$, các số hạng không dần tới $0$. Nó hội tụ tuyệt đối với $s > 1$.
2. $A(m) = 2\lfloor m/2\rfloor$ khác $m$ nhiều nhất là $1$. Vậy $c = 1$ và $b = 0$. Hàm là $\sum 2(2k)^{-s} = 2^{1-s}\zeta(s)$.
3. Hệ số của $m^{-s}$ là số các ước dương của $m$.
:::

::: answer chk:dzet-counting
1. Có $(\lfloor t\rfloor + 1)^2$ điểm. Số này nằm giữa $t^2$ và $(t + 1)^2 = t^2 + 2t + 1 \leq t^2 + 3t$. Vậy $C = 3$ là đủ.
2. Đối thể tích của $\Lambda$ là $2$, và số hạng chính là $\frac{\pi}{2}t^2$.
3. Trong $k = \lfloor t\rfloor \geq 1$ và $t/k \leq 2$. Với $t$ nhỏ, chỉ một ô cũng có thể đã là quá nhiều.
:::

::: answer chk:dzet-ideals
1. Ở đây $d_K = -20$ và $w_K = 2$, nên $\kappa_K = \pi/\sqrt{20} = 0.702\ldots$. Với $h_K = 2$, ta chờ đợi khoảng $1405$ iđêan, và khoảng một nửa trong số đó là iđêan chính.
2. Với $\varepsilon = (1 + \sqrt5)/2$, tập $F$ được cho bởi $1 \leq \lvert x_1/x_2\rvert < \varepsilon^2 = (3 + \sqrt5)/2$ và $x_2 \neq 0$.
3. Mỗi iđêan chính có đúng $w_K$ phần tử sinh trong $F$, nên các điểm dàn đếm mỗi iđêan $w_K$ lần.
:::

::: answer chk:dzet-formula
1. Với $\mathbb{Q}(i)$, nó là $\frac{2\pi}{4 \cdot 2} = \frac{\pi}{4}$. Với $\mathbb{Q}(\sqrt2)$, nó là $\frac{2\log(1 + \sqrt2)}{\sqrt8} = 0.623\ldots$.
2. Các nhân tử là $(1 - 2^{-s})^{-1}$, $(1 - 9^{-s})^{-1}$ và $(1 - 5^{-s})^{-2}$.
3. Thặng dư là $\frac{8 \cdot 0.525\ldots}{2 \cdot 7} = 0.300\ldots$. Cả ba phép nhúng của $K$ là thực. Nhân tử $(2\pi)^{r_2}$ đến từ các góc của các tọa độ phức, và ở đây không có tọa độ phức nào.
:::

::: answer chk:dzet-l-functions
1. Số $2$ sinh ra $(\mathbb{Z}/5\mathbb{Z})^\times$, nên $\chi(2)$ là một trong $1, i, -1, -i$. Đặc trưng thứ nhất có dẫn tử $1$, các đặc trưng khác có dẫn tử $5$.
2. Từ $3$ có đặc trưng $1$ và đặc trưng mà đứng sau nó là $\chi_{-3}$. Từ $5$ có bốn đặc trưng, một cho mỗi đặc trưng modulo $5$.
3. $\zeta_K(s) = \zeta(s)L(s, \chi_{-4})L(s, \chi_8)L(s, \chi_{-8})$. Cấp của $3$ modulo $8$ là $2$, nên nhân tử của nó là $(1 - 9^{-s})^{-2}$. Với $17 \equiv 1$, nhân tử là $(1 - 17^{-s})^{-4}$.
:::

::: answer chk:dzet-quadratic
1. Đặc trưng là $1$ tại $1, 2, 4, 8$ với tổng $15$, và là $-1$ tại $7, 11, 13, 14$ với tổng $45$. Vậy $h = 30/15 = 2$.
2. Với $\omega = e(1/3)$ ta có $G(1) = \omega - \omega^2 = i\sqrt3$, $G(2) = \omega^2 - \omega = -i\sqrt3$ và $G(3) = 1 - 1 = 0$.
3. $L(1, \chi_8) = \frac{2\log(1 + \sqrt2)}{\sqrt8} = 0.623\ldots$, và chuỗi là $1 - \frac13 - \frac15 + \frac17 + \cdots$.
:::

::: answer chk:dzet-density
1. Đây là các lớp $1$ và $9$ trong bốn lớp modulo $10$ nguyên tố cùng nhau với $10$. Mật độ là $\frac12$, và các số nguyên tố này phân rã trong $\mathbb{Q}(\sqrt5)$.
2. Trường này có bậc $4$ và là Galois, nên mật độ là $\frac14$. Các điều kiện là $p \equiv \pm1 \pmod 8$ và $p \equiv \pm1 \pmod{12}$, tức là $p \equiv \pm1 \pmod{24}$.
3. Đó là các số nguyên tố phân rã hoàn toàn trong bao đóng Galois, có bậc $6$. Mật độ là $\frac16$.
:::

::: answer chk:dzet-functional-equation
1. Khi $r_1 + r_2 = 1$. Đó là $\mathbb{Q}$ và các trường bậc hai ảo. Với $\mathbb{Q}(i)$, giá trị là $-\frac14$.
2. Các số $\frac{a^2}{25} - \frac a5$ với $a = 1, 2, 3, 4$ là $-\frac{4}{25}, -\frac{6}{25}, -\frac{6}{25}, -\frac{4}{25}$, và $\chi_5(a)$ là $1, -1, -1, 1$. Tổng là $\frac{12 - 8}{25}$. Hằng số $\frac16$ bị khử.
3. Nó nói về $h\log\varepsilon$. Tích này có thể lớn với $h = 1$, khi $\varepsilon$ lớn.
:::

## Bài tập

::: solution exr:dzet-gauss-ten
Theo @eq:dzet-gauss-coefficients, chúng là $1, 1, 0, 1, 2, 0, 0, 1, 1, 2$. Các iđêan là $(1)$, $(1 + i)$, $(2)$, $(2 \pm i)$, $(2 + 2i)$, $(3)$ và $(3 \pm i)$ cho các chuẩn $1, 2, 4, 5, 8, 9, 10$.
:::

::: solution exr:dzet-eisenstein
Ở đây $r_1 = 0$, $r_2 = 1$, $h_K = R_K = 1$, $w_K = 6$ và $d_K = -3$. Thặng dư là $\frac{2\pi}{6\sqrt3} = \frac{\pi}{3\sqrt3} = 0.604\ldots$.
:::

::: solution exr:dzet-minus-seven
Các bình phương modulo $7$ là $1, 2, 4$ với tổng $7$, và các lớp khác $3, 5, 6$ có tổng $14$. Vậy $h(-7) = -\frac{7 - 14}{7} = 1$.
:::

::: solution exr:dzet-euler-five
Vành các số nguyên là $\mathbb{Z}[\sqrt[3]2]$. Modulo $5$ ta có $x^3 - 2 = (x - 3)(x^2 + 3x + 4)$, và nhân tử thứ hai có biệt thức $-7 \equiv 3$, không phải là một bình phương. Vậy có hai nguyên tố, với các chuẩn $5$ và $25$, và nhân tử là $(1 - 5^{-s})^{-1}(1 - 25^{-s})^{-1}$. Số nguyên tố $2$ phân nhánh hoàn toàn, với nhân tử $(1 - 2^{-s})^{-1}$. Các lập phương modulo $7$ là $0, 1, -1$, nên $x^3 - 2$ không có nghiệm ở đó và là bất khả quy. Nhân tử là $(1 - 343^{-s})^{-1}$.
:::

::: solution exr:dzet-half-plane
1. Hiệu là $s\int_m^{m+1}x^{-s-1}\,dx$, và $\lvert x^{-s-1}\rvert = x^{-\sigma-1}$.
2. Với $a_m = A(m) - A(m-1)$ ta được
$$ \sum_{m=M+1}^{N}\frac{a_m}{m^s} = \frac{A(N)}{N^s} - \frac{A(M)}{(M+1)^s} + \sum_{m=M+1}^{N-1}A(m)\bigl(m^{-s} - (m+1)^{-s}\bigr) . $$
Cho $\sigma > b$. Hai số hạng đầu nhiều nhất là $2CM^{b-\sigma}$. Với $m \leq x$ ta có $\lvert A(m)\rvert \leq Cm^b \leq Cx^b$, nên tổng cuối nhiều nhất là $C\lvert s\rvert\int_M^\infty x^{b-\sigma-1}\,dx = C\lvert s\rvert\frac{M^{b-\sigma}}{\sigma - b}$. Trên một tập con compact của nửa mặt phẳng, có các số $\delta > 0$ và $R$ với $\sigma \geq b + \delta$ và $\lvert s\rvert \leq R$. Ở đó tổng nhiều nhất là $(2C + CR/\delta)M^{-\delta}$, và số này dần tới $0$ khi $M \to \infty$. Vậy chuỗi hội tụ đều ở đó, và theo định lý Weierstrass thì tổng là chỉnh hình.
3. Các tổng riêng của $\sum a_mm^{-s_0}$ hội tụ, nên chúng bị chặn, và ta được phép lấy $b = 0$. Theo phần 1, chuỗi $\sum(a_mm^{-s_0})m^{-(s-s_0)}$ hội tụ với $\operatorname{Re}(s - s_0) > 0$, đều trên các tập con compact.
:::

::: solution exr:dzet-euler
Cho $\sigma = \operatorname{Re} s > 1$. Tổng của $(\operatorname{N}\mathfrak{p})^{-\sigma}$ theo mọi iđêan nguyên tố nhiều nhất là $\zeta_K(\sigma)$, nên nó hữu hạn, và tích hội tụ tuyệt đối. Không nhân tử nào là $0$, nên tích khác $0$. Với $X \geq 1$, có hữu hạn $\mathfrak{p}$ với $\operatorname{N}\mathfrak{p} \leq X$. Ta nhân các chuỗi hình học $\sum_k(\operatorname{N}\mathfrak{p})^{-ks}$ của chúng. Chuẩn có tính nhân, nên tích này là tổng của $(\operatorname{N}\mathfrak{a})^{-s}$ theo mọi iđêan $\mathfrak{a}$ là tích của các $\mathfrak{p}$ này, và mỗi iđêan xuất hiện một lần theo sự phân tích duy nhất. Mọi iđêan có chuẩn nhiều nhất là $X$ nằm trong số đó. Vậy tích này khác $\zeta_K(s)$ nhiều nhất là tổng của $(\operatorname{N}\mathfrak{a})^{-\sigma}$ theo $\operatorname{N}\mathfrak{a} > X$. Tổng này dần tới $0$.
:::

::: solution exr:dzet-minus-163
Ta có $\chi(p) = -1$ với $p \leq 37$, nên với $m \leq 40$, giá trị $\chi(m)$ là $1$ hoặc $-1$ tùy theo $m$ có một số chẵn hay một số lẻ các ước nguyên tố, kể cả bội. Chuỗi là
$$ 1 - \tfrac12 - \tfrac13 + \tfrac14 - \tfrac15 + \tfrac16 - \tfrac17 - \tfrac18 + \tfrac19 + \tfrac1{10} - \tfrac1{11} - \tfrac1{12} - \cdots = \frac{\pi}{\sqrt{163}} = 0.246\ldots . $$
Thặng dư nhỏ vì biệt thức lớn và $h_K = 1$. Nói theo các iđêan: mọi số nguyên tố nhỏ trơ, nên các iđêan duy nhất có chuẩn nhỏ hơn $41$ là $(1), (2), \dots, (6)$.
:::

::: solution exr:dzet-quadratic
Cả hai vế là các tích Euler hội tụ tuyệt đối với $\operatorname{Re} s > 1$, nên ta so sánh các nhân tử tại $p$. Ở vế phải, nó là $(1 - p^{-s})^{-1}(1 - \chi_d(p)p^{-s})^{-1}$. Nếu $p$ phân rã thì có hai nguyên tố có chuẩn $p$, và $\chi_d(p) = 1$. Cả hai vế là $(1 - p^{-s})^{-2}$. Nếu $p$ trơ thì có một nguyên tố có chuẩn $p^2$, và $\chi_d(p) = -1$. Cả hai vế là $(1 - p^{-2s})^{-1}$. Nếu $p$ phân nhánh thì có một nguyên tố có chuẩn $p$, và $\chi_d(p) = 0$. Cả hai vế là $(1 - p^{-s})^{-1}$.
:::

::: solution exr:dzet-disc
$N(t)$ hình vuông có tổng diện tích là $N(t)$. Một điểm của một hình vuông cách tâm của nó nhiều nhất là $\frac{\sqrt2}{2}$. Vậy các hình vuông nằm trong đĩa có bán kính $t + \frac{\sqrt2}{2}$. Chúng phủ đĩa có bán kính $t - \frac{\sqrt2}{2}$, vì mỗi điểm của mặt phẳng nằm trong một hình vuông nào đó có tâm nguyên. Do đó
$$ \lvert N(t) - \pi t^2\rvert \leq \pi\left(\sqrt2\,t + \tfrac12\right) \leq \pi\left(\sqrt2 + \tfrac12\right)t < 7t . $$
:::

::: solution exr:dzet-zeta-eight
Theo @prop:cyfd-splitting, đó là các số nguyên tố lẻ có cấp $1$ modulo $8$, tức là $p \equiv 1 \pmod 8$. Năm số đầu tiên là $17, 41, 73, 89, 97$. Mật độ là $\frac14$. Ba trường bậc hai có các đặc trưng $\chi_{-4}$, $\chi_8$, $\chi_{-8}$, và tích của ba đặc trưng này là $1$ tại mỗi số nguyên tố lẻ. Với $p \not\equiv 1 \pmod 8$, không phải cả ba giá trị đều là $1$, nên hai giá trị là $-1$ và một giá trị là $1$. Cụ thể, $5$ cho $\mathbb{Q}(i)$, $7$ cho $\mathbb{Q}(\sqrt2)$ và $3$ cho $\mathbb{Q}(\sqrt{-2})$.
:::

::: solution exr:dzet-half-sum
Cho $D = \lvert d\rvert$, $S = \sum_{0<a<D}a\chi_d(a) = -hD$, và cho $H$ và $T$ là các tổng của $\chi_d(a)$ và của $a\chi_d(a)$ theo $0 < a < D/2$.

*$d$ lẻ.* Với $\chi_d(D - a) = -\chi_d(a)$, các cặp $a, D - a$ cho $S = 2T - DH$. Mỗi số chẵn nhỏ hơn $D$ là $2a$ và mỗi số lẻ là $D - 2a$ với $0 < a < D/2$. Vậy
$$ S = \chi_d(2)\sum_{0<a<D/2}\bigl(2a - (D - 2a)\bigr)\chi_d(a) = \chi_d(2)(4T - DH) . $$
Vì $\chi_d(2) = \pm1$ nên ta được $\chi_d(2)S = 4T - DH$ và $2S = 4T - 2DH$. Hiệu là $(\chi_d(2) - 2)S = DH$, và với $S = -hD$, đây là $(2 - \chi_d(2))h = H$.

*$d$ chẵn.* Ở đây $d = d_1d_2$ với $d_1 \in \{-4, 8, -8\}$ và $d_2$ lẻ. Ta có $D/2 = \frac{\lvert d_1\rvert}{2}\lvert d_2\rvert$. Vậy $a + D/2$ là $a$ modulo $\lvert d_2\rvert$ và là $a + \frac{\lvert d_1\rvert}{2}$ modulo $\lvert d_1\rvert$. Với $a$ lẻ, điều này đổi dấu của $\chi_{d_1}$, như trong chứng minh của @thm:dzet-gauss-sum. Do đó
$$ S = \sum_{0<a<D/2}\bigl(a - (a + D/2)\bigr)\chi_d(a) = -\frac D2H , $$
vì các số chẵn và $D/2$ có giá trị $0$. Vậy $h = \frac H2$, và $\chi_d(2) = 0$.
:::

::: solution exr:dzet-residues
Cho $d = -p$. Đây là một biệt thức cơ bản với $\chi_d(a) = \left(\frac ap\right)$, và $d < -4$. Tổng trong @eq:dzet-half-sum là số các thặng dư bậc hai trừ đi số các phi thặng dư bậc hai nhỏ hơn $p/2$. Nó là $(2 - \chi_d(2))h$ với $h \geq 1$ và $\chi_d(2) = \pm1$, nên nó dương. Với $p \equiv 3 \pmod 8$ ta có $d \equiv 5 \pmod 8$, nên $\chi_d(2) = -1$, và tổng là $3h$.
:::

::: solution exr:dzet-bauer
Trường hợp thành $M = KL$ là Galois trên $\mathbb{Q}$. Cho $H_K$ và $H_L$ là các nhóm của $M$ trên $K$ và trên $L$. Khi đó $H_K \cap H_L = 1$. Theo @prop:ramk-split-subfield, $p$ phân rã hoàn toàn trong $K$ và trong $L$ khi và chỉ khi mỗi nhóm phân rã $D(\mathfrak{P})$ nằm trong $H_K$ và trong $H_L$. Điều này nghĩa là $D(\mathfrak{P}) = 1$, tức là $p$ phân rã hoàn toàn trong $M$.

Bây giờ giả sử các số nguyên tố phân rã hoàn toàn trong $K$ cũng phân rã hoàn toàn trong $L$, trừ hữu hạn số. Khi đó chúng phân rã hoàn toàn trong $M$, trừ hữu hạn số. Theo @thm:dzet-split-density, $\frac{1}{[K:\mathbb{Q}]} \leq \frac{1}{[M:\mathbb{Q}]}$. Vậy $[M : \mathbb{Q}] \leq [K : \mathbb{Q}]$, và $K \subseteq M$ cho $M = K$ và $L \subseteq K$. Nếu các số nguyên tố phân rã hoàn toàn trong hai trường là như nhau thì $L \subseteq K$ và $K \subseteq L$.
:::

::: solution exr:dzet-no-root
Cho $a$ là một nghiệm của $f$, $K = \mathbb{Q}(a)$, $n = [K : \mathbb{Q}] \geq 2$, và cho $L$ là bao đóng Galois của $K$, có bậc $N$. Với mọi $p$ trừ hữu hạn số, số nguyên tố $p$ không chia hết chỉ số của $\mathbb{Z}[a]$, và $f$ không có nghiệm bội modulo $p$. Với các $p$ này, số các nghiệm của $f$ modulo $p$ là $n_1(p)$ theo @thm:ramk-kummer-dedekind. Giả sử $n_1(p) \geq 1$ với mọi $p$ nằm ngoài một tập hữu hạn. Các số nguyên tố phân rã hoàn toàn trong $K$ là các số phân rã hoàn toàn trong $L$, và chúng có $n_1(p) = n$. Vậy theo @thm:dzet-split-density
$$ \sum_p\frac{n_1(p)}{p^s} \geq \sum_p\frac{1}{p^s} + (n - 1)\sum_{p \text{ phân rã}}\frac{1}{p^s} + O(1) = \left(1 + \frac{n-1}{N} + o(1)\right)\log\frac{1}{s-1} $$
khi $s \to 1$. Theo @lem:dzet-degree-one, vế trái là $\log\frac{1}{s-1} + O(1)$. Đây là một mâu thuẫn.
:::

::: solution exr:dzet-cube-coefficients
Số $a_{p^k}$ là số cách viết $k$ thành một tổng các bậc thặng dư trên $p$, với một số hạng $f_ik_i$ có $k_i \geq 0$ cho mỗi nguyên tố.

- Với $p = 2$ và $p = 3$ có một nguyên tố có bậc $1$, và $a_{p^k} = 1$.
- Với $p \equiv 2 \pmod 3$, $p \neq 2$, ánh xạ $x \mapsto x^3$ là một song ánh modulo $p$. Vậy có một nghiệm, và các bậc là $1$ và $2$. Khi đó $a_{p^k} = \lfloor k/2\rfloor + 1$.
- Với $p \equiv 1 \pmod 3$ có ba nghiệm hoặc không có nghiệm nào. Nếu $2$ là một lập phương modulo $p$ thì $a_{p^k} = \binom{k+2}{2}$. Nếu không thì có một nguyên tố có bậc $3$, và $a_{p^k}$ là $1$ với $3 \mid k$ và là $0$ trong các trường hợp khác.

Các hệ số có tính nhân. Vì $2$ không phải là một lập phương modulo $7$ nên ta có $a_7 = 0$, và mọi số khác trong $a_1, \dots, a_{12}$ là $1$. Vậy $I_K(10) = 9$. Ta có $775 = 25 \cdot 31$ với $a_{25} = 2$, và $4^3 = 64 \equiv 2 \pmod{31}$ cho $a_{31} = 3$. Vậy $a_{775} = 6$.
:::

::: solution exr:dzet-perlis
1. Vì $\left(\frac{-1}{p}\right)\left(\frac2p\right) = \left(\frac{-2}{p}\right)$ nên một trong $2, -2, -1$ là một bình phương modulo $p$. Nếu $\pm2 = u^2$ thì $u^8 = 16$. Nếu $-1 = i^2$ thì $(1 + i)^2 = 2i$ và $(1 + i)^8 = 16$. Vậy $16 = t^8$ modulo $p$. Với $p \nmid 6$, các biệt thức của $x^8 - 3$ và $x^8 - 48$ nguyên tố cùng nhau với $p$, nên @thm:ramk-kummer-dedekind áp dụng được cho $\mathbb{Z}[\alpha]$ và cho $\mathbb{Z}[\beta]$. Modulo $p$ ta có $x^8 - 48 = t^8\bigl((x/t)^8 - 3\bigr)$. Vậy các nhân tử bất khả quy của hai đa thức tương ứng với nhau, với cùng các bậc.

2. *Số nguyên tố $3$.* Cả hai đa thức đều là đa thức Eisenstein tại $3$. Vậy $3$ phân nhánh hoàn toàn trong $K$ và trong $L$.

*Số nguyên tố $2$ trong $K$.* Đa thức $(x + 1)^8 - 3$ có hệ số tự do $-2$, và mọi hệ số nằm giữa hệ số đầu và hệ số cuối là chẵn. Nó là một đa thức Eisenstein tại $2$, nên $2$ phân nhánh hoàn toàn trong $K$.

*Số nguyên tố $2$ trong $L$.* Theo cùng cách đó, $(x + 1)^4 - 3$ cho thấy $2$ phân nhánh hoàn toàn trong $M$. Cho $\mathfrak{q}$ là nguyên tố trên $2$. Số $\pi = b - 1$ là một nghiệm của đa thức này, chuẩn của nó là $\pm2$, và $(\pi) = \mathfrak{q}$. Từ $3 = (1 + \pi)^4$ ta được
$$ \pi^4 = 2(1 - 2\pi - 3\pi^2 - 2\pi^3) , $$
và $2$ là $\pi^4$ nhân một phần tử khả nghịch tại $\mathfrak{q}$, nên $2/\pi^4 \equiv 1 \pmod{\pi^2}$. Do đó $u = 2b/\pi^4 \equiv b = 1 + \pi \pmod{\pi^2}$. Vì $\beta^2 = 2\alpha^2 = 2b$ nên trường $M$ nằm trong $L$, và $L = M(\beta) = M(\sqrt u)$ với $\sqrt u = \beta/\pi^2$. Bậc là $[L : M] = 2$. Cho $\mathfrak{Q}$ là một nguyên tố của $L$ trên $\mathfrak{q}$, với chỉ số phân nhánh $e$ trên $\mathfrak{q}$. Số $u - 1 = (\sqrt u - 1)(\sqrt u + 1)$ có định giá $1$ tại $\mathfrak{q}$, nên nó có định giá $e$ tại $\mathfrak{Q}$. Một trong hai nhân tử nằm trong $\mathfrak{Q}$, và nhân tử kia cũng vậy, vì chúng hơn kém nhau $2$. Vậy $e \geq 2$. Khi đó $\mathfrak{Q}$ là nguyên tố duy nhất trên $\mathfrak{q}$, và bậc thặng dư của nó là $1$.

3. Theo phần 1 và phần 2, các nhân tử Euler của $\zeta_K$ và $\zeta_L$ bằng nhau tại mỗi số nguyên tố. Vậy $\zeta_K = \zeta_L$. Giả sử $K$ và $L$ đẳng cấu. Khi đó $K$ chứa một nghiệm của $x^8 - 48$. Nghiệm này là thực, vì $K \subset \mathbb{R}$, nên nó là $\pm\beta$. Khi đó $\sqrt2 = \beta/\alpha$ nằm trong $K$. Trường $M$ không chứa $\sqrt2$. Nếu có thì $M = \mathbb{Q}(\sqrt2, \sqrt3)$ sẽ là Galois trên $\mathbb{Q}$, nhưng nghiệm $ib$ của $x^4 - 3$ không nằm trong $M \subset \mathbb{R}$. Vậy $M(\sqrt2) = K = M(\sqrt b)$, vì $[K : M] = 2$ và $\alpha = \sqrt b$. Hai mở rộng bậc hai $M(\sqrt2)$ và $M(\sqrt b)$ chỉ bằng nhau nếu $2b$ là một bình phương trong $M$. Nhưng khi đó $\beta \in M$ và $L = M$. Đây là một mâu thuẫn.
:::

::: solution exr:dzet-compute-hr
Chương trình của @alg:dzet-ideal-count cho $I_K(10^5)$, và @eq:dzet-hr với $X = 10^5$ thay cho giới hạn cho

| đa thức | $x^3 - 2$ | $x^3 - x - 1$ | $x^3 + x^2 - 2x - 1$ | $x^3 - x^2 - 3x - 3$ |
| --- | --- | --- | --- | --- |
| $I_K(10^5)$ | $81471$ | $36820$ | $30037$ | $114204$ |
| $h_KR_K \approx$ | $1.3475$ | $0.2810$ | $0.5256$ | $3.1482$ |

Các số điều chỉnh là $1.347\ldots$ và $0.281\ldots$ với hai trường đầu và $0.525\ldots$ với trường thứ ba. Với trường thứ tư, là $\mathbb{Q}(\sqrt[3]{10})$, nó là $3.148\ldots$ (@ex:unth-pure-cubics, @exr:unth-minus-23, @prop:unth-real-cubic). Vậy các số lớp hẳn là $1$.
:::

::: solution exr:dzet-lean
Lũy thừa của một giới hạn là giới hạn của các lũy thừa, và $(s - 1)^2\zeta(s)^2 = \bigl((s - 1)\zeta(s)\bigr)^2$.

```lean
import Mathlib.NumberTheory.LSeries.RiemannZeta

open Filter Topology in
example : Tendsto (fun s : ℂ => (s - 1) ^ 2 * riemannZeta s ^ 2)
    (𝓝[≠] 1) (𝓝 1) := by
  have h := riemannZeta_residue_one.pow 2
  simpa [mul_pow] using h
```
:::
