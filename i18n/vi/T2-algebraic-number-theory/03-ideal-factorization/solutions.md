---
title: "Lời giải"
source: content/T2-algebraic-number-theory/03-ideal-factorization/solutions.md
source_hash: "e6b07c83"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:idfn-opening
1. $2 - \sqrt{-26} = 3 - (1 + \sqrt{-26})$. Vậy mỗi cặp trong hai cặp $3, 1 + \sqrt{-26}$ và $3, 2 - \sqrt{-26}$ gồm các tổ hợp của cặp kia.
2. Không. $\mathfrak{q}^2\mathfrak{q}' = \mathfrak{q} \cdot (3) = 3\mathfrak{q}$. Nếu $3\mathfrak{q} = (\gamma)$, thì $\gamma \in (3)$ và $\mathfrak{q} = (\gamma/3)$, nhưng $\mathfrak{q}$ không phải là iđêan chính.
3. Cho $\delta = 4 + \sqrt{-5}$, nên $\delta\delta' = 21$. Tích là $(21, 3\delta, 7\delta, \delta^2)$. Mọi phần tử sinh đều là bội của $\delta$, và $7\delta - 2 \cdot 3\delta = \delta$. Vậy tích là $(4 + \sqrt{-5})$.
:::

::: answer chk:idfn-dedekind
1. Các iđêan chứa $2$ chia hết $(2) = \mathfrak{p}_2^2$. Chúng là $(1)$, $\mathfrak{p}_2$ và $(2)$. Các iđêan chứa $1 + \sqrt{-5}$ chia hết $\mathfrak{p}_2\mathfrak{p}_3$. Chúng là $(1)$, $\mathfrak{p}_2$, $\mathfrak{p}_3$ và $(1 + \sqrt{-5})$.
2. Tổng có các số mũ nhỏ hơn và giao có các số mũ lớn hơn. Vậy tổng là $\mathfrak{p}_2$ và giao là $\mathfrak{p}_2^2\mathfrak{p}_3 = 2\mathfrak{p}_3$. Không iđêan nào trong hai iđêan này là iđêan chính. Các chuẩn $2$ và $3$ không phải là giá trị của $a^2 + 5b^2$, nên $\mathfrak{p}_2$ và $\mathfrak{p}_3$ không có phần tử sinh. Một phần tử sinh $\gamma$ của $2\mathfrak{p}_3$ sẽ cho phần tử sinh $\gamma/2$ của $\mathfrak{p}_3$.
3. Trở ngại thứ hai, các phần tử khả nghịch. Chẳng hạn $(-1)(-4) = 2^2$. Trong $\mathbb{Z}$ mọi iđêan là iđêan chính, nên không có trở ngại thứ nhất, và $a$ là một số chính phương hoặc số đối của một số chính phương.
:::

::: answer chk:idfn-norm
1. $\operatorname{N}\mathfrak{p}_2 = 2$ và $\operatorname{N}\mathfrak{p}_3 = 3$ theo A7, @prop:dede-quadratic-primes. Chuẩn có tính nhân, nên $\operatorname{N}(\mathfrak{p}_2^3\mathfrak{p}_3) = 8 \cdot 3 = 24$.
2. Thương theo $(2)$ là $\mathbb{Z}/2 \oplus \mathbb{Z}/2$, nên $d_1 = d_2 = 2$. Chuẩn của $(1 + \sqrt{-5})$ là $6 = d_1d_2$ với $d_1 \mid d_2$, nên $d_1^2 \mid 6$ và $d_1 = 1$, $d_2 = 6$.
3. Không. Chuẩn chia hết $\operatorname{N}(1 + 2i) = 5$. Vì $5 = (1 + 2i)(1 - 2i)$, iđêan này là $(1 + 2i)$, có chuẩn $5$.
:::

::: answer chk:idfn-computing
1. Trong các tọa độ của $\sqrt{-5}, 1$ iđêan $(3)$ có các hàng $(3, 0)$ và $(0, 3)$. Với $\mathfrak{p}_7$ ta có $7 \mid 3^2 + 5$, nên $\mathfrak{p}_7 = \mathbb{Z}7 + \mathbb{Z}(3 + \sqrt{-5})$ với các hàng $(1, 3)$ và $(0, 7)$.
2. $ac^2 = 4$ cho $c = 2, a = 1, b = 0$, đó là iđêan $(2)$, hoặc $c = 1, a = 4$ với $4 \mid b^2 + 5$. Với $b = 0, 1, 2, 3$ các giá trị của $b^2 + 5$ là $5, 6, 9, 14$, và $4$ không chia hết số nào trong đó. Vậy $(2)$ là iđêan duy nhất.
3. Các phần tử $\theta, \theta^2, \theta^3 = 2$ là một cơ sở của $(\theta)$. Trong các tọa độ của $\theta^2, \theta, 1$ ma trận có đường chéo $1, 1, 2$ và các số không ở những chỗ khác. Nó ở dạng chuẩn Hermite, và chuẩn là $2$.
:::

::: answer chk:idfn-classes
1. Lớp $[\mathfrak{q}]$ có cấp $3$ và $[\mathfrak{t}]$ có cấp $2$ trong một nhóm abel, nên $[\mathfrak{q}\mathfrak{t}]$ có cấp $6$. Nó sinh ra nhóm.
2. Có. Các chuẩn $3$ và $7$ không phải là giá trị của $a^2 + 5b^2$, nên không nguyên tố nào trong hai nguyên tố này là iđêan chính. Trong một nhóm cấp $2$ tích của hai phần tử khác $1$ là $1$.
3. Ở đây $t = 0$, $m = 26$ và $\operatorname{N}\mathfrak{t} = 2$. Vòng lặp chạy khi $104v^2 \leq 8$, nên chỉ có $v = 0$. Khi đó $s = 2$ là phần nguyên của $\sqrt 8$, và các ứng viên là $u = 1$ và $u = -1$. Chuẩn của chúng là $1$ chứ không phải $2$, nên không có phần tử sinh.
:::

::: answer chk:idfn-elements
1. $(30) = (2)(3)(5) = \mathfrak{p}_2^2\,\mathfrak{p}_3\,\mathfrak{p}_3'\,(\sqrt{-5})^2$. Nguyên tố $(\sqrt{-5})$ có chuẩn $5$ là iđêan chính, còn bốn nguyên tố kia thì không. Vậy mọi độ dài là $2 + 4/2 = 4$.
2. $(2) = \mathfrak{t}^2$ không phải là iđêan nguyên tố, nên $2$ không phải là phần tử nguyên tố. Nó bất khả quy, vì $\mathfrak{t}$ không phải là iđêan chính.
3. Môđun thứ nhất đẳng cấu với $\mathcal{O}_K \oplus \mathfrak{p}_2\mathfrak{p}_3$, và $\mathfrak{p}_2\mathfrak{p}_3 = (1 + \sqrt{-5})$ là iđêan chính. Vậy nó tự do. Môđun thứ hai có dạng @eq:idfn-steinitz với lớp $[\mathfrak{p}_2] \neq 1$, nên nó không tự do.
:::

::: answer chk:idfn-ideal-numbers
1. $(2, \sqrt{-6})^2 = (4, 2\sqrt{-6}, -6)$ chứa $6 - 4 = 2$, và mọi phần tử sinh của nó là bội của $2$. Vậy nó là $(2)$, và $\sqrt 2$ là một số lý tưởng của iđêan đó.
2. Bình phương của $(7 + 3\sqrt{-5})/\sqrt 2$ là $(49 - 45 + 42\sqrt{-5})/2 = 2 + 21\sqrt{-5}$. Đây là một số nguyên đại số, nên thương cũng vậy, và $7 + 3\sqrt{-5} \in \mathfrak{p}_2$. Thật ra $7 + 3\sqrt{-5} = 4 + 3(1 + \sqrt{-5})$.
3. Có, sai khác một phần tử khả nghịch. Nếu $\beta\mathcal{O}_L = \beta_1\mathcal{O}_L$, thì $\beta_1/\beta$ là một phần tử khả nghịch của $\mathcal{O}_L$, và mọi tích của $\beta$ với một phần tử khả nghịch cũng là một số lý tưởng của $\mathfrak{a}$.
:::

::: answer chk:idfn-equations
1. Ở chỗ dùng @lem:idfn-power-principal: nhóm lớp có cấp $2$, và $2$ nguyên tố cùng nhau với số mũ $3$. Với các bình phương bước này thất bại. Phương trình $y^2 + 5 = x^2$ có nghiệm $(3, 2)$, và $(2 + \sqrt{-5}) = \mathfrak{p}_3'^2$, trong đó $\mathfrak{p}_3'$ không phải là iđêan chính.
2. Với $d = 7$ số $x$ có thể chẵn, vì $y^2 \equiv -7 \equiv 1 \pmod 4$ có nghiệm. Với $y = 1$ các số $1 + \sqrt{-7}$ và $1 - \sqrt{-7}$ đều chia hết cho $2$ trong vành các số nguyên, vì $(1 \pm \sqrt{-7})/2$ là các số nguyên. Vậy hai iđêan không nguyên tố cùng nhau.
3. $\varepsilon = -3 + \sqrt{-26}$. Chuẩn của nó là $9 + 26 = 35 = x$, và $a^3 - 78a = -27 + 234 = 207$ với $a = -3$.
:::

## Bài tập

::: solution exr:idfn-norm-three
Vì $3 \mid 1^2 + 5$, @prop:idfn-quadratic-ideals chỉ ra rằng $\mathbb{Z}3 + \mathbb{Z}(1 + \sqrt{-5})$ là một iđêan có chuẩn $3$. Nó chứa cả hai phần tử sinh và nằm trong $\mathfrak{p}_3$, nên nó là $\mathfrak{p}_3$.

Chuẩn của $\mathfrak{p}_3^2$ là $9$. Cho $\alpha = 1 + \sqrt{-5}$. Iđêan này chứa $9$, $3\alpha$ và $\alpha^2 = -4 + 2\sqrt{-5}$, nên nó chứa $3\alpha - \alpha^2 = 7 + \sqrt{-5}$. Bây giờ $9 \mid 7^2 + 5 = 54$, nên $\mathbb{Z}9 + \mathbb{Z}(7 + \sqrt{-5})$ là một iđêan có chuẩn $9$ nằm trong $\mathfrak{p}_3^2$, và hai iđêan này bằng nhau. Ma trận có các hàng $(1, 7)$ và $(0, 9)$. Phần tử $2 - \sqrt{-5} = 9 - (7 + \sqrt{-5})$ của iđêan có chuẩn $4 + 5 = 9$, nên nó là một phần tử sinh.
:::

::: solution exr:idfn-minus-six
1. $\mathfrak{a}^2 = (4, 2\sqrt{-6}, -6)$ chứa $6 - 4 = 2$, và mọi phần tử sinh là bội của $2$. Vậy $\mathfrak{a}^2 = (2)$ và $(\operatorname{N}\mathfrak{a})^2 = 4$, nên $\operatorname{N}\mathfrak{a} = 2$. Một phần tử sinh sẽ có chuẩn $a^2 + 6b^2 = 2$, điều không thể xảy ra.
2. $\mathfrak{b}^2 = (9, 3\sqrt{-6}, -6)$ chứa $9 - 6 = 3$, nên $\mathfrak{b}^2 = (3)$. Iđêan $\mathfrak{a}\mathfrak{b} = (6, 2\sqrt{-6}, 3\sqrt{-6}, -6)$ chứa $\sqrt{-6}$, số này chia hết cả bốn phần tử sinh, nên $\mathfrak{a}\mathfrak{b} = (\sqrt{-6})$. Do đó $(6) = \mathfrak{a}\mathfrak{a}\mathfrak{b}\mathfrak{b}$. Cách gom nhóm $\mathfrak{a}^2 \cdot \mathfrak{b}^2$ là $2 \cdot 3$, và cách gom nhóm $\mathfrak{a}\mathfrak{b} \cdot \mathfrak{a}\mathfrak{b}$ là $(\sqrt{-6})^2$, sai khác phần tử khả nghịch $-1$.
:::

::: solution exr:idfn-prime-norm
Cho $\operatorname{N}\mathfrak{a}$ là một số nguyên tố. Khi đó $\mathfrak{a} \neq \mathcal{O}_K$, nên $\mathfrak{a}$ có ít nhất một nhân tử nguyên tố. Chuẩn là tích của các chuẩn của các nhân tử nguyên tố, và mỗi chuẩn này lớn hơn $1$. Vậy có đúng một nhân tử, và $\mathfrak{a}$ là iđêan nguyên tố.

Điều ngược lại là sai. Trong $\mathbb{Z}[i]$ iđêan $(3)$ là iđêan nguyên tố có chuẩn $9$ theo A7, @prop:dede-quadratic-primes, vì $-1$ không phải là một bình phương modulo $3$.
:::

::: solution exr:idfn-gauss-four
Ta dùng @prop:idfn-quadratic-ideals với $\omega = i$. Các iđêan được cho bởi $ac^2$ và $a \mid b^2 + 1$. Với chuẩn $4$, $c = 2$ và $a = 1$ cho $(2)$. Với $c = 1$ và $a = 4$ ta cần $4 \mid b^2 + 1$, điều không bao giờ đúng. Vậy $(2) = (1 + i)^2$ là iđêan duy nhất có chuẩn $4$. Với chuẩn $5$, $c = 1$ và $5 \mid b^2 + 1$ cho $b = 2$ và $b = 3$. Đó là các iđêan $(2 + i)$ và $\mathbb{Z}5 + \mathbb{Z}(3 + i) = (2 - i)$, vì $2 - i = 5 - (3 + i)$ có chuẩn $5$.
:::

::: solution exr:idfn-primes
1. Theo @exr:nfld-infinitely-many-primes, $\mathfrak{p}$ chứa đúng một số nguyên tố $p$. Iđêan $\mathfrak{p} \cap \mathbb{Z}$ của $\mathbb{Z}$ chứa $p\mathbb{Z}$ và không chứa $1$. Vì $p\mathbb{Z}$ là một iđêan tối đại, hai iđêan này bằng nhau.
2. Cũng theo bài tập đó $\mathfrak{p}$ là tối đại, nên $\mathcal{O}_K/\mathfrak{p}$ là một trường. Nó hữu hạn theo @cor:nfld-ideal-rank. Hạt nhân của $\mathbb{Z} \to \mathcal{O}_K/\mathfrak{p}$ là $p\mathbb{Z}$, nên trường này chứa $\mathbb{F}_p$ và có $p^f$ phần tử với $f \geq 1$. Vì $p\mathcal{O}_K \subseteq \mathfrak{p}$, trường này là một thương của $\mathcal{O}_K/p\mathcal{O}_K$. Nhóm này có $p^n$ phần tử, vì $\mathcal{O}_K \cong \mathbb{Z}^n$. Vậy $f \leq n$.
3. Một nguyên tố $\mathfrak{p}$ chứa $p$ khi và chỉ khi $\mathfrak{p} \supseteq p\mathcal{O}_K$, và theo @prop:idfn-divides điều này đúng khi và chỉ khi $\mathfrak{p}$ chia hết $p\mathcal{O}_K$. Iđêan $p\mathcal{O}_K$ có hữu hạn nhân tử nguyên tố. Nó có ít nhất một nhân tử, vì $p\mathcal{O}_K \neq \mathcal{O}_K$: thương có $p^n > 1$ phần tử.
:::

::: solution exr:idfn-norm-inside
Cho $m = \operatorname{N}\mathfrak{a}$. Nhóm cộng $\mathcal{O}_K/\mathfrak{a}$ có $m$ phần tử, nên $m$ lần mỗi phần tử của nó là $0$. Với lớp kề của $1$ điều này nói rằng $m \in \mathfrak{a}$.

Chuẩn không nhất thiết là số nguyên dương nhỏ nhất trong $\mathfrak{a}$. Iđêan $(2)$ của $\mathbb{Z}[i]$ có chuẩn $4$ và chứa $2$.
:::

::: solution exr:idfn-finite
Cho $m \leq X$ là một số nguyên dương. Một iđêan $\mathfrak{a}$ có chuẩn $m$ chứa $m$, nên $m\mathcal{O}_K \subseteq \mathfrak{a} \subseteq \mathcal{O}_K$. Thương $\mathcal{O}_K/m\mathcal{O}_K$ hữu hạn, nên nó có hữu hạn nhóm con, và $\mathfrak{a}$ là nghịch ảnh của một trong số đó. Vậy có hữu hạn iđêan có chuẩn $m$. Có hữu hạn số $m \leq X$.
:::

::: solution exr:idfn-pid-gcd
1. Vì $g \in (a, b)$, ta có $g = ra + sb$. Vì $a, b \in (g)$, $g$ chia hết $a$ và $b$. Nếu $d$ chia hết $a$ và $b$, thì $d$ chia hết $ra + sb = g$. Vậy $g$ là một ước chung lớn nhất.
2. Các chuẩn là $4$ và $6$. Chuẩn của một ước chung chia hết cả hai, nên nó là $1$ hoặc $2$. Giá trị $2$ không có dạng $a^2 + 5b^2$, nên mọi ước chung đều khả nghịch, và $1$ là một ước chung lớn nhất. Các số $2r + (1 + \sqrt{-5})s$ tạo thành iđêan $\mathfrak{p}_2$ có chuẩn $2$, và iđêan này không chứa $1$.
:::

::: solution exr:idfn-prime-to-six
Lấy $\mathfrak{p}_7 = (7, 3 + \sqrt{-5})$, có chuẩn $7$. Nó là một nguyên tố nằm trên $7$ theo A7, @prop:dede-quadratic-primes, vì $3^2 \equiv -5 \pmod 7$. Số $7$ không có dạng $a^2 + 5b^2$, nên $\mathfrak{p}_7$ không phải là iđêan chính. Nhóm lớp có cấp $2$, nên $\mathfrak{p}_7 \sim \mathfrak{p}_2$.

Để tìm $\lambda$, ta để ý rằng $3 + \sqrt{-5} = 2 + (1 + \sqrt{-5})$ thuộc $\mathfrak{p}_2$ và thuộc $\mathfrak{p}_7$, và chuẩn của nó là $14$. Hai nguyên tố này khác nhau, nên $(3 + \sqrt{-5}) \subseteq \mathfrak{p}_2\mathfrak{p}_7$, và cả hai có chuẩn $14$. Vậy $\mathfrak{p}_2\mathfrak{p}_7 = (3 + \sqrt{-5})$. Với $\mathfrak{p}_2^2 = (2)$ ta được $2\mathfrak{p}_7 = \mathfrak{p}_2^2\mathfrak{p}_7 = (3 + \sqrt{-5})\mathfrak{p}_2$. Vậy $\mathfrak{p}_7 = \lambda\mathfrak{p}_2$ với $\lambda = (3 + \sqrt{-5})/2$. Lời giải còn lại là tích của nó với $-1$.
:::

::: solution exr:idfn-minus-13
Vì $-13 \equiv 3 \pmod 4$, vành các số nguyên là $R = \mathbb{Z}[\sqrt{-13}]$. Cho $y^2 + 13 = x^3$, và đặt $\delta = y + \sqrt{-13}$ và $\delta' = y - \sqrt{-13}$.

Một nguyên tố $\mathfrak{p}$ chia hết $(\delta)$ và $(\delta')$ thì chứa $x$ và $2\sqrt{-13}$. Vậy số nguyên tố $p \in \mathfrak{p}$ chia hết $x$ và $52$. Nếu $p = 2$, thì $y^2 \equiv -13 \equiv 3 \pmod 4$, điều không thể xảy ra. Nếu $p = 13$, thì $13 \mid y$ và $13^2 \mid x^3 - y^2 = 13$, điều này sai. Vậy các iđêan nguyên tố cùng nhau, và $(\delta) = \mathfrak{a}^3$ theo @prop:idfn-product-power.

Nhóm lớp có cấp $2$, nguyên tố cùng nhau với $3$, nên $\mathfrak{a}$ là iđêan chính theo @lem:idfn-power-principal. Các phần tử khả nghịch của $R$ là $\pm 1$, và cả hai đều là lập phương. Vậy $\delta = (a + b\sqrt{-13})^3$ với các số nguyên $a, b$, và
$$ y = a^3 - 39ab^2, \qquad 1 = b(3a^2 - 13b^2) . $$
Vậy $b = \pm 1$ và $3a^2 = 13 \pm 1$ với cùng dấu. Với $b = 1$, $3a^2 = 14$ không thể xảy ra. Với $b = -1$, $3a^2 = 12$ cho $a = \pm 2$. Khi đó $x = a^2 + 13b^2 = 17$ và $y = a^3 - 39a = \mp 70$. Ngược lại $70^2 + 13 = 4913 = 17^3$.
:::

::: solution exr:idfn-units-modulo
1. Cho $\mathfrak{a} = \prod \mathfrak{p}_i^{k_i}$. Theo A7, @prop:dede-crt, ánh xạ từ $\mathcal{O}_K/\mathfrak{a}$ đến tích của các vành $\mathcal{O}_K/\mathfrak{p}_i^{k_i}$ là toàn ánh. Nó là đơn ánh, vì một phần tử thuộc mọi $\mathfrak{p}_i^{k_i}$ thì thuộc $\mathfrak{a}$ theo @prop:idfn-divides. Vậy nó là một đẳng cấu vành, và số các phần tử khả nghịch nhân với nhau. Xét $\mathcal{O}_K/\mathfrak{p}^k$. Nếu $x \notin \mathfrak{p}$, thì $x\mathcal{O}_K + \mathfrak{p}^k$ không chia hết cho nguyên tố nào, vì một nguyên tố như vậy sẽ chứa $\mathfrak{p}^k$ và do đó là $\mathfrak{p}$. Vậy $x\mathcal{O}_K + \mathfrak{p}^k = \mathcal{O}_K$, và $x$ khả nghịch modulo $\mathfrak{p}^k$. Nếu $x \in \mathfrak{p}$, thì $x$ không khả nghịch modulo $\mathfrak{p}^k$. Vậy số các phần tử khả nghịch là $\operatorname{N}\mathfrak{p}^k$ trừ đi số phần tử của $\mathfrak{p}/\mathfrak{p}^k$, số này là $\operatorname{N}\mathfrak{p}^{k-1}$ theo @thm:idfn-norm-multiplicative. Kết quả là $\operatorname{N}\mathfrak{p}^k\bigl(1 - \frac{1}{\operatorname{N}\mathfrak{p}}\bigr)$, và tích theo $i$ là khẳng định cần chứng minh.
2. Cho $\varphi(\mathfrak{a})$ là số này. Nếu $x\mathcal{O}_K$ và $\mathfrak{a}$ nguyên tố cùng nhau, thì $x^{\varphi(\mathfrak{a})} \equiv 1 \pmod{\mathfrak{a}}$. Lớp kề của $x$ khả nghịch, và cấp của nó chia hết cấp của nhóm các phần tử khả nghịch.
3. $(6) = \mathfrak{p}_2^2\,\mathfrak{p}_3\,\mathfrak{p}_3'$ có chuẩn $36$, và $36 \cdot \frac12 \cdot \frac23 \cdot \frac23 = 8$.
:::

::: solution exr:idfn-class-prime-to
Cho $c$ là một lớp, và cho $\mathfrak{a}$ là một iđêan của $\mathcal{O}_K$ trong lớp $c^{-1}$. Cho $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ là các nguyên tố chia hết $\mathfrak{b}$. Theo phần thứ hai của A7, @prop:dede-crt, có một phần tử khác không $\alpha \in \mathfrak{a}$ với $v_{\mathfrak{p}_i}(\alpha) = v_{\mathfrak{p}_i}(\mathfrak{a})$ với mọi $i$. (Nếu $r = 0$, lấy một phần tử khác không $\alpha \in \mathfrak{a}$ bất kỳ.) Khi đó $\alpha\mathfrak{a}^{-1}$ là một iđêan của $\mathcal{O}_K$, vì $\alpha \in \mathfrak{a}$. Nó thuộc lớp $c$, và số mũ của nó tại mỗi $\mathfrak{p}_i$ là $0$. Vậy nó nguyên tố cùng nhau với $\mathfrak{b}$.
:::

::: solution exr:idfn-minus-14
Vành $\mathbb{Z}[\sqrt{-14}]$ là vành các số nguyên, vì $-14 \equiv 2 \pmod 4$. Chuẩn là $a^2 + 14b^2$, và các giá trị của nó đến $27$ là $0, 1, 4, 9, 14, 15, 16, 18, 23, 25$. Phương trình $5^2 + 14 \cdot 2^2 = 81$ cho cách phân tích thứ hai.

1. Một nhân tử của $3$ không khả nghịch và không liên kết với $3$ có chuẩn $3$, số này không phải là một giá trị. Vậy $3$ bất khả quy. Nếu $5 \pm 2\sqrt{-14}$ là một tích của hai phần tử không khả nghịch, thì các chuẩn của chúng là $3$ và $27$, hoặc $9$ và $9$. Giá trị $3$ không xuất hiện, và $9$ chỉ xuất hiện với $\pm 3$. Nhưng $3$ không chia hết $5 \pm 2\sqrt{-14}$. Vậy hai số này bất khả quy.
2. Ta có $1^2 \equiv -14 \pmod 3$. Theo A7, @prop:dede-quadratic-primes, $\mathfrak{p}$ và liên hợp $\mathfrak{p}'$ của nó là các nguyên tố nằm trên $3$, chúng khác nhau, và $\mathfrak{p}\mathfrak{p}' = (3)$. Iđêan $(5 + 2\sqrt{-14})$ có chuẩn $3^4$, nên nó là $\mathfrak{p}^i\mathfrak{p}'^{4-i}$ với một $i$ nào đó. Nó không nằm trong $(3) = \mathfrak{p}\mathfrak{p}'$, nên nó là $\mathfrak{p}^4$ hoặc $\mathfrak{p}'^4$. Bây giờ $5 + 2\sqrt{-14} = 3 + 2(1 + \sqrt{-14})$ thuộc $\mathfrak{p}$, nên nó là $\mathfrak{p}^4$. Cấp của $[\mathfrak{p}]$ chia hết $4$. Nếu $\mathfrak{p}^2$ là iđêan chính, thì phần tử sinh của nó sẽ có chuẩn $9$, nên $\mathfrak{p}^2 = (3) = \mathfrak{p}\mathfrak{p}'$ và $\mathfrak{p} = \mathfrak{p}'$, điều này sai. Vậy cấp là $4$.
:::

::: solution exr:idfn-extension
Bao hàm $\mathfrak{a} \subseteq \mathfrak{a}\mathcal{O}_L \cap K$ suy ra từ định nghĩa. Cho $x \in \mathfrak{a}\mathcal{O}_L \cap K$. Với mỗi $y \in \mathfrak{a}^{-1}$ tích $xy$ thuộc $K$, và
$$ xy \in \mathfrak{a}^{-1}\mathfrak{a}\mathcal{O}_L = \mathcal{O}_L . $$
Vậy $xy$ là một số nguyên đại số trong $K$, tức là $xy \in \mathcal{O}_K$. Do đó $x\mathfrak{a}^{-1} \subseteq \mathcal{O}_K$. Phép nhân với $\mathfrak{a}$ cho $x\mathcal{O}_K \subseteq \mathfrak{a}$, nên $x \in \mathfrak{a}$.

Nếu $\mathfrak{a}\mathcal{O}_L = \mathfrak{b}\mathcal{O}_L$, thì các giao với $K$ bằng nhau, nên $\mathfrak{a} = \mathfrak{b}$.
:::

::: solution exr:idfn-gcd
1. Cho $\mathfrak{g} = (a, b)$, một iđêan khác không với $\mathfrak{g}^m$ là iđêan chính với một $m \geq 1$. Theo @thm:idfn-ideal-numbers có một trường số $L \supseteq K$ và $g \in \mathcal{O}_L$ với $\mathfrak{g}\mathcal{O}_L = g\mathcal{O}_L$. Vì $a, b \in g\mathcal{O}_L$, $g$ chia hết cả hai. Iđêan $\mathfrak{g}\mathcal{O}_L$ là tập hợp mọi $ra + sb$ với $r, s \in \mathcal{O}_L$, và nó chứa $g$.
2. Một ước chung của $a$ và $b$ trong $\mathcal{O}_L$ chia hết mọi $ra + sb$, nên chia hết $g$.
3. Cho $\alpha = 1 + \sqrt{-5}$ và $\gamma = \alpha/\sqrt 2$, là một số nguyên theo @ex:idfn-sqrt-2. Ta viết $2$ theo các phần tử sinh $4$, $2\alpha$, $\alpha^2$ của $\mathfrak{p}_2^2 = (2)$. Vì $\alpha^2 = -4 + 2\sqrt{-5}$,
$$ 2 = 2\alpha - \alpha^2 - 4 . $$
Phép chia cho $\sqrt 2$ cho $\sqrt 2 = \sqrt 2\,\alpha - \gamma\alpha - 2\sqrt 2$. Vậy $r = -\sqrt 2$ và $s = \sqrt 2 - \gamma$ dùng được.
:::

::: solution exr:idfn-carlitz-converse
1. Cho $\mathfrak{p} \in c$ và $\mathfrak{r} \in c^{-1}$ là các nguyên tố. Các iđêan $\mathfrak{p}^m$, $\mathfrak{r}^m$ và $\mathfrak{p}\mathfrak{r}$ là iđêan chính. Cho $\pi$, $\rho$ và $\sigma$ là các phần tử sinh. Tích của $i$ nhân tử $\mathfrak{p}$ có lớp $c^i$, khác $1$ với $0 < i < m$. Vậy $\pi$ bất khả quy, và $\rho$ cũng vậy. Các iđêan $\mathfrak{p}$ và $\mathfrak{r}$ không phải là iđêan chính, nên $\sigma$ bất khả quy. Bây giờ $(\pi)(\rho) = \mathfrak{p}^m\mathfrak{r}^m = (\sigma)^m$. Vậy $\pi\rho$ là một phần tử khả nghịch nhân với $\sigma^m$. Có thể ghép phần tử khả nghịch này vào một nhân tử $\sigma$. Vậy $\pi\rho$ có các cách phân tích có độ dài $2$ và $m$, và $m \geq 3$.
2. Cho $c_1 \neq c_2$ là hai lớp khác $1$. Khi đó $c_3 = c_1c_2$ khác $1$, vì $c_1c_2 = 1$ sẽ cho $c_2 = c_1^{-1} = c_1$. Cho $\mathfrak{p}_i$ là một nguyên tố trong $c_i$. Tích $\mathfrak{p}_1\mathfrak{p}_2\mathfrak{p}_3$ có lớp $c_3^2 = 1$, nên nó có một phần tử sinh $\tau$. Không $\mathfrak{p}_i$ riêng lẻ nào là iđêan chính. Tích của hai trong số chúng có lớp của nguyên tố thứ ba, vì $c_3^{-1} = c_3$ và tương tự cho các lớp khác, nên nó không phải là iđêan chính. Vậy $\tau$ bất khả quy. Mỗi $\mathfrak{p}_i^2$ có một phần tử sinh $\pi_i$, và nó bất khả quy. Khi đó $\tau^2$ là một phần tử khả nghịch nhân với $\pi_1\pi_2\pi_3$, với các cách phân tích có độ dài $2$ và $3$.
3. Giả sử $\operatorname{Cl}(K)$ hữu hạn và có nhiều hơn hai phần tử. Mỗi lớp có cấp hữu hạn. Nếu một cấp ít nhất bằng $3$, ta áp dụng phần 1. Nếu không, mọi $c^2 = 1$ và ta áp dụng phần 2. Trong cả hai trường hợp một số nguyên có các cách phân tích với hai độ dài, nên $\mathcal{O}_K$ không phải là nửa giai thừa.
4. Không phần tử nào của $\mathbb{Z}[\sqrt{-26}]$ có chuẩn $5$, nên $5$ bất khả quy, và $(5) = \mathfrak{r}\mathfrak{r}'$ với $\mathfrak{r} = (5, 2 + \sqrt{-26})$, theo A7, @prop:dede-quadratic-primes. Ta có $109^2 + 26 \cdot 12^2 = 11881 + 3744 = 15625 = 5^6$, nên
$$ 5^6 = (109 + 12\sqrt{-26})(109 - 12\sqrt{-26}) . $$
Vế trái có độ dài $6$. Iđêan $(109 + 12\sqrt{-26})$ có chuẩn $5^6$ và không nằm trong $(5)$, nên nó là $\mathfrak{r}^6$ hoặc $\mathfrak{r}'^6$. Lớp của $\mathfrak{r}$ có cấp $6$: các lũy thừa $\mathfrak{r}^2$ và $\mathfrak{r}^3$ không phải là iđêan chính. Một phần tử sinh của $\mathfrak{r}^2$ sẽ có chuẩn $25$, nên nó sẽ là $\pm 5$, nhưng $\mathfrak{r}^2 \neq \mathfrak{r}\mathfrak{r}'$. Một phần tử sinh của $\mathfrak{r}^3$ sẽ có chuẩn $125$, nhưng $a^2 + 26b^2 = 125$ không có nghiệm, vì $125$, $99$ và $21$ không phải là số chính phương. Như trong phần 1, cả hai nhân tử ở vế phải đều bất khả quy. Vậy $15625$ có các độ dài $2$ và $6$.
:::

::: solution exr:idfn-compute
Cho $\omega = (1 + \sqrt{-23})/2$, nên $\omega^2 = \omega - 6$ và $\operatorname{N}(b + \omega) = b^2 + b + 6$. Theo @prop:idfn-quadratic-ideals các iđêan có chuẩn nhiều nhất $50$ đến từ các bộ ba với $ac^2 \leq 50$, $0 \leq b < a$ và $a \mid b^2 + b + 6$. Hai iđêan $\mathfrak{a}$ và $\mathfrak{b}$ thuộc cùng một lớp khi và chỉ khi $\mathfrak{a}\mathfrak{b}'$ là iđêan chính (@lem:idfn-conjugate), và @alg:idfn-generator quyết định điều này. Gói chương trình `examples/T2/ideals` có hàm `Classes`. Nó tìm được $98$ iđêan trong $3$ lớp. Lớp của $(1)$ có $32$ iđêan, và các lớp của $\mathfrak{c} = (2, \omega)$ và $\mathfrak{c}' = (2, 1 + \omega)$ có $33$ iđêan mỗi lớp.

@prop:idfn-class-bound cho số các lớp mà không cần danh sách dài. Chặn trên là $\sqrt{23/3} < 3$, và các iđêan có chuẩn nhiều nhất $2$ là $(1)$, $\mathfrak{c}$ và $\mathfrak{c}'$. Chuẩn của $u + v\omega$ là $u^2 + uv + 6v^2$, và $4$ lần số đó là $(2u + v)^2 + 23v^2$. Số này không bao giờ là $8$, nên $\mathfrak{c}$ không phải là iđêan chính. Số $-2 + \omega \in \mathfrak{c}$ có chuẩn $4 - 2 + 6 = 8$, và nó không phải là một bội của $2$. Vì $\mathfrak{c}\mathfrak{c}' = (2)$, nó sinh ra $\mathfrak{c}^3$. Vậy $[\mathfrak{c}]$ có cấp $3$.

Các số $m \leq 50$ là chuẩn của các iđêan mà không là chuẩn của các phần tử là $2, 3, 13, 29, 31, 41, 46, 47, 50$.
:::

::: solution exr:idfn-lean
```lean
import Mathlib.RingTheory.Ideal.Norm.AbsNorm
import Mathlib.NumberTheory.Zsqrtd.GaussianInt
import Mathlib.RingTheory.DedekindDomain.PID

/-- The basis `1, i` of the Gaussian integers. -/
noncomputable def basisOneI : Module.Basis (Fin 2) ℤ GaussianInt :=
  .ofEquivFun
    { toFun := fun z => ![z.re, z.im]
      invFun := fun v => ⟨v 0, v 1⟩
      map_add' := fun x y => by ext i; fin_cases i <;> simp
      map_smul' := fun c x => by ext i; fin_cases i <;> simp
      left_inv := fun x => by simp
      right_inv := fun v => by ext i; fin_cases i <;> simp }

example (a : GaussianInt) :
    Ideal.absNorm (Ideal.span {a}) = (a.re ^ 2 + a.im ^ 2).natAbs := by
  have : Module.Free ℤ GaussianInt := .of_basis basisOneI
  have : Module.Finite ℤ GaussianInt := .of_basis basisOneI
  rw [Ideal.absNorm_span_singleton, Algebra.norm_eq_matrix_det basisOneI, Matrix.det_fin_two]
  simp [Algebra.leftMulMatrix_eq_repr_mul, basisOneI]
  ring_nf
```

Hai dòng `have` cho Lean biết rằng $\mathbb{Z}[i]$ là một nhóm abel tự do với một cơ sở hữu hạn. Phép viết lại biến chuẩn của iđêan thành định thức của ma trận của $z \mapsto az$ trong cơ sở $1, i$. Ma trận có các hàng $x, -y$ và $y, x$, và định thức của nó là $x^2 + y^2$.
:::
