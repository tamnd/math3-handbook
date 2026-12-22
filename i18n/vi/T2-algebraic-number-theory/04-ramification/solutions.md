---
title: "Lời giải"
source: content/T2-algebraic-number-theory/04-ramification/solutions.md
source_hash: "e074cefd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ramk-opening
1. Modulo $20$ các số nguyên tố này là $1$, $3$ và $9$. Vậy cả ba phương trình đồng dư có nghiệm.
2. $13^2 = 169 = 6 \cdot 29 - 5$. Các nguyên tố là $(29, \sqrt{-5} - 13)$ và $(29, \sqrt{-5} + 13)$.
3. Một nghiệm trong cả hai trường hợp, $x = 0$ với $p = 2$ và $x = 2$ với $p = 3$.
:::

::: answer chk:ramk-efg
1. Mọi $e_i$ là $1$, nên các $f_i$ có tổng là $4$. Các danh sách là $4$; $1, 3$; $2, 2$; $1, 1, 2$ và $1, 1, 1, 1$.
2. $e_1 + e_2 = 5$, nên các cặp là $(1, 4)$, $(2, 3)$, $(3, 2)$ và $(4, 1)$. Trong mỗi cặp có một số lớn hơn $1$, nên $\mathfrak{p}$ rẽ nhánh.
3. Cho $\mathfrak{p}$ là một nguyên tố của $K$ trên $p$, và $\mathfrak{P}$ là một nguyên tố của $L$ trên $\mathfrak{p}$. Các số $e$ và $f$ của $\mathfrak{P}$ trên $p$ là $1$, và chúng là bội của các số của $\mathfrak{p}$. Vậy mọi nguyên tố của $K$ trên $p$ có $e = f = 1$.
:::

::: answer chk:ramk-kummer-dedekind
1. Ở đây $d = -7$. Số nguyên tố $2$ phân rã hoàn toàn, vì $-7 \equiv 1 \pmod 8$. Số $11$ cũng vậy, vì $-7 \equiv 4 = 2^2$. Các số nguyên tố $3$ và $5$ quán tính, vì $-7 \equiv 2 \pmod 3$ và $-7 \equiv 3 \pmod 5$ không là bình phương. Số nguyên tố $7$ rẽ nhánh.
2. Tích là $x^3 + 11x^2 + 33x + 20 \equiv x^3 - 2$. Biệt thức của $x^2 + 7x + 5$ là $29 \equiv 7$, và các bình phương modulo $11$ là $0, 1, 3, 4, 5, 9$. Vậy nhân tử này bất khả quy. Các nguyên tố là $(11, \theta + 4)$ có chuẩn $11$ và $(11, \theta^2 + 7\theta + 5)$ có chuẩn $121$.
3. Cho $x = a + bi$ với $x\mathbb{Z}[i] \subseteq \mathbb{Z}[2i]$. Khi đó $x$ và $ix = -b + ai$ thuộc $\mathbb{Z}[2i]$, nên $b$ và $a$ là số chẵn. Ngược lại $2\mathbb{Z}[i] \subseteq \mathbb{Z}[2i]$. Vậy dẫn tử là $2\mathbb{Z}[i]$.
:::

::: answer chk:ramk-criterion
1. Biệt thức của đa thức là $-23$. Với $p \neq 23$ nó khác $0$ modulo $p$. Vậy không có nhân tử lặp lại, và $p$ không chia hết chỉ số $m$. Theo @thm:nrmd-index, $m^2$ chia hết $23$. Vậy $m = 1$.
2. $x^2 - d = (x - 1)^2 + 2u(x)$ với $u(x) = x - \frac{1 + d}{2}$. Đa thức $x - 1$ chia hết $\bar u(x)$ khi và chỉ khi $u(1) = \frac{1 - d}{2}$ là số chẵn, tức là khi $d \equiv 1 \pmod 4$. Đây là trường hợp mà chỉ số của $\sqrt d$ là $2$.
3. Không. Trong trường hợp này $\mathcal{O}_K/2\mathcal{O}_K \cong \mathbb{F}_2 \times \mathbb{F}_4 \cong \mathbb{F}_2[x]/(x(x^2 + x + 1))$. Cho $b \in \mathcal{O}_K$ ứng với lớp của $x$. Khi đó $1, b, b^2$ là một cơ sở của $\mathcal{O}_K$ modulo $2$. Vậy chúng độc lập trên $\mathbb{Q}$, và ma trận biểu diễn chúng trong một cơ sở nguyên có định thức lẻ. Giá trị tuyệt đối của định thức này là chỉ số của $b$.
:::

::: answer chk:ramk-discriminant
1. Chỉ $23$. Modulo $23$ ta có $x^3 - x - 1 \equiv (x - 10)^2(x - 3)$. Hai nguyên tố có $e = 2$ và $e = 1$, cả hai với $f = 1$.
2. $-283 = m^2d_K$ với chỉ số $m$, và $283$ là số nguyên tố. Vậy $m = 1$ và $d_K = -283$, và chỉ $283$ rẽ nhánh.
3. $21 \equiv 1 \pmod 4$, nên $d_K = 21$, và $3$ và $7$ rẽ nhánh. $15 \equiv 3 \pmod 4$, nên $d_K = 60$, và $2$, $3$ và $5$ rẽ nhánh.
:::

::: answer chk:ramk-different
1. Một cơ sở nguyên là $1, \omega$ với $\omega = (1 + \sqrt5)/2$. Cho $\alpha = x + y\sqrt5$. Khi đó $\operatorname{Tr}(\alpha) = 2x = a$ và $\operatorname{Tr}(\alpha\omega) = x + 5y = b$ phải là số nguyên. Vậy $\sqrt5\,\alpha = 5y + x\sqrt5 = \frac{(2b - a) + a\sqrt5}{2}$ là một số nguyên tùy ý của trường, vì $2b - a \equiv a \pmod 2$. Đối ngẫu là $\frac{1}{\sqrt5}\mathcal{O}_K$, và iđêan sai phân là $(\sqrt5)$ với chuẩn $5 = d_K$.
2. Ở đây $e = p - 1$ không chia hết cho $p$. Vậy số mũ là $p - 2$. Chuẩn của $(1 - \zeta_p)$ là $p$, không số nguyên tố nào khác rẽ nhánh, và $\operatorname{N}\mathfrak{D} = p^{p-2}$. Đây là giá trị tuyệt đối của biệt thức.
3. Biệt thức của đa thức cũng là $-44$, nên chỉ số là $1$. Modulo $2$ đa thức là $(x + 1)^3$. Vậy $e = 3$, và số mũ là $2$, vì $2 \nmid 3$. Modulo $11$ nó là $(x - 3)^2(x - 6)$. Vậy $e = 2$ và $e = 1$, với các số mũ $1$ và $0$. Chuẩn của iđêan sai phân là $2^2 \cdot 11 = 44$.
:::

::: answer chk:ramk-galois
1. $e > 1$ và $efg = 6$ cho $(2, 1, 3)$, $(2, 3, 1)$, $(3, 1, 2)$, $(3, 2, 1)$ và $(6, 1, 1)$.
2. Số nguyên tố $2$ rẽ nhánh trong $\mathbb{Q}(i)$ và quán tính trong $\mathbb{Q}(\sqrt5)$. Vậy $e = f = 2$ và $g = 1$. Do đó $D$ là cả nhóm, và $I = \operatorname{Gal}(L/\mathbb{Q}(\sqrt5))$. Số nguyên tố $5$ rẽ nhánh trong $\mathbb{Q}(\sqrt5)$ và phân rã trong $\mathbb{Q}(i)$. Vậy $e = g = 2$ và $f = 1$, và $D = I = \operatorname{Gal}(L/\mathbb{Q}(i))$.
3. Trường cố định của $A_3$ là $\mathbb{Q}(\omega)$. Trong đó $7 = (3 + \omega)(2 - \omega)$, vì $\omega^2 = -1 - \omega$. Hai thừa số sinh ra các nguyên tố có chuẩn $7$, và mỗi nguyên tố đó quán tính trong $L$.
:::

::: answer chk:ramk-frobenius
1. Cấp của $2$ modulo $15$ là $4$, và $\varphi(15) = 8$. Vậy $f = 4$ và $g = 2$. Cấp của $7$ modulo $20$ là $4$, vì $7^2 \equiv 9$ và $9^2 \equiv 1$. Vậy lại có $f = 4$ và $g = 2$.
2. $\sqrt2 = \zeta_8 + \zeta_8^{-1}$, sai khác cách chọn $\zeta_8$. Nó được cố định bởi $\sigma_a$ với $a \equiv \pm 1 \pmod 8$, và $\sigma_{\pm 3}$ đổi dấu của nó. Vậy các số nguyên tố $p \equiv \pm 1 \pmod 8$ phân rã hoàn toàn.
3. Các cấp là $f = 2$, $3$ và $1$. Các lớp là $3$ chuyển vị, $2$ chu trình độ dài $3$, và phần tử đơn vị.
:::

::: answer chk:ramk-shapes
1. $p$ phân rã hoàn toàn trong $K$ khi và chỉ khi nó phân rã hoàn toàn trong bao đóng Galois, tức là khi lớp Frobenius của nó là phần tử đơn vị. Mật độ là $1/n!$.
2. Trong một mở rộng Galois bậc $3$, một số nguyên tố không rẽ nhánh thì phân rã hoàn toàn hoặc quán tính. Nhóm có một phần tử cấp $1$ và hai phần tử cấp $3$. Các tỉ lệ là $\frac13$ và $\frac23$.
3. $109 = 1^2 + 27 \cdot 2^2$ và $127 = 10^2 + 27 \cdot 1^2$.
:::

## Bài tập

::: solution exr:ramk-sqrt-5
Vành là $\mathbb{Z}[a]$ với $a = \sqrt{-5}$ và $f(x) = x^2 + 5$, nên mọi $p$ đều được phép. Modulo $2$ ta có $f(x) \equiv (x + 1)^2$, nên $(2) = (2, a + 1)^2$ với $e = 2$, $f = 1$. Modulo $3$ ta có $f(x) \equiv x^2 - 1 = (x - 1)(x + 1)$, nên $(3) = (3, a - 1)(3, a + 1)$, cả hai với $e = f = 1$. Modulo $5$ ta có $f(x) \equiv x^2$, nên $(5) = (5, a)^2 = (a)^2$ với $e = 2$, $f = 1$.
:::

::: solution exr:ramk-sqrt-10
Vành là $\mathbb{Z}[\sqrt{10}]$, vì $10 \equiv 2 \pmod 4$. Các bình phương modulo $7$ là $0, 1, 2, 4$, và $10 \equiv 3$. Vậy $(7)$ là một nguyên tố có chuẩn $49$. Modulo $13$ ta có $6^2 = 36 \equiv 10$. Vậy
$$ (13) = (13, \sqrt{10} - 6)(13, \sqrt{10} + 6) . $$
Nếu một nhân tử là $(x + y\sqrt{10})$ thì chuẩn của nó sẽ cho $x^2 - 10y^2 = \pm 13$, nên $x^2 \equiv \pm 3 \pmod 5$. Các bình phương modulo $5$ là $0, 1, 4$. Vậy các nhân tử không là iđêan chính.
:::

::: solution exr:ramk-zeta-7
Các lũy thừa $2$, $4$, $8 \equiv 1$ cho thấy $2$ có cấp $3$ modulo $7$. Vậy $f = 3$ và $g = 6/3 = 2$. Modulo $2$,
$$ x^6 + x^5 + x^4 + x^3 + x^2 + x + 1 \equiv (x^3 + x + 1)(x^3 + x^2 + 1) . $$
Các nhân tử không có nghiệm trong $\mathbb{F}_2$, nên chúng bất khả quy bậc $3$. Vành các số nguyên là $\mathbb{Z}[\zeta_7]$, và @thm:ramk-kummer-dedekind cho hai nguyên tố với $f = 3$.
:::

::: solution exr:ramk-sqrt-23
$-23 \equiv 1 \pmod 4$, nên $d_K = -23$, và chỉ $23$ rẽ nhánh, $(23) = (\sqrt{-23})^2$. Vì $-23 \equiv 1 \pmod 8$, $2$ phân rã hoàn toàn. Vì $-23 \equiv 1 \pmod 3$, $3$ cũng vậy. Vì $-23 \equiv 2 \pmod 5$ không là một bình phương, $5$ quán tính.
:::

::: solution exr:ramk-cbrt7
Cho $\theta = \sqrt[3]{7}$. Biệt thức của $x^3 - 7$ là $-27 \cdot 49$, nên chỉ $3$ và $7$ có thể chia hết chỉ số. Theo @ex:ramk-criterion-pure, $3$ không chia hết, vì $7 \not\equiv 0, 1, 8 \pmod 9$. Với $p = 7$ ta có $f(x) = x^3 + 7 \cdot (-1)$, và $x$ không chia hết $u(x) = -1$. Vậy chỉ số là $1$. Bây giờ

- $x^3 - 7 \equiv (x + 1)(x^2 + x + 1) \pmod 2$, nên $(2) = (2, \theta + 1)(2, \theta^2 + \theta + 1)$ với các chuẩn $2$ và $4$;
- $x^3 - 7 \equiv (x + 2)^3 \pmod 3$, nên $(3) = (3, \theta + 2)^3$;
- $x^3 - 7 \equiv (x + 2)(x^2 + 3x + 4) \pmod 5$, và biệt thức $-7 \equiv 3$ của nhân tử thứ hai không là một bình phương, nên $(5)$ là tích của các nguyên tố có chuẩn $5$ và $25$;
- $x^3 - 7 \equiv x^3 \pmod 7$, nên $(7) = (7, \theta)^3 = (\theta)^3$.
:::

::: solution exr:ramk-cbrt10
Với $\theta^3 = 10$ ta tính được $b^2 = (7 + 4\theta + \theta^2)/3$ và $b^3 = (19 + 7\theta + 4\theta^2)/3$. Vậy $b^3 - b^2 - 3b - 3 = 0$, vì các hệ số của $\theta$ và $\theta^2$ triệt tiêu và $\frac{19 - 7}{3} - 1 - 3 = 0$. Số $b$ không hữu tỉ, nên bậc của nó là $3$, và $x^3 - x^2 - 3x - 3$ là đa thức tối tiểu của nó. Modulo $3$ nó là $x^2(x - 1)$. Vì chỉ số của $b$ là $1$,
$$ (3) = (3, b)^2(3, b - 1) . $$
Vậy $3$ rẽ nhánh, nhưng không rẽ nhánh hoàn toàn. Phân tích $x^3 - 10 \equiv (x - 1)^3$ không nói gì về điều này, vì $3$ chia hết chỉ số của $\theta$.
:::

::: solution exr:ramk-tower
Cho $\mathfrak{a}$ là một iđêan phân của $L$, và cho $T = \operatorname{Tr}_{L/K}(\mathfrak{a})$, một $\mathcal{O}_K$-môđun. Một iđêan phân nằm trong $\mathfrak{D}_{L/F}^{-1}$ khi và chỉ khi các vết của nó thuộc $\mathcal{O}_F$, vì nó đóng với phép nhân với $\mathcal{O}_L$. Điều tương tự đúng với $L/K$ và $K/F$. Vết có tính bắc cầu và tuyến tính trên $K$. Vậy các điều sau tương đương:

- $\mathfrak{a} \subseteq \mathfrak{D}_{L/F}^{-1}$;
- $\operatorname{Tr}_{K/F}(T) \subseteq \mathcal{O}_F$;
- $T \subseteq \mathfrak{D}_{K/F}^{-1}$;
- $\mathfrak{D}_{K/F}T \subseteq \mathcal{O}_K$;
- $\operatorname{Tr}_{L/K}(\mathfrak{D}_{K/F}\mathfrak{a}) \subseteq \mathcal{O}_K$;
- $\mathfrak{D}_{K/F}\mathfrak{a} \subseteq \mathfrak{D}_{L/K}^{-1}$;
- $\mathfrak{a} \subseteq (\mathfrak{D}_{L/K} \cdot \mathfrak{D}_{K/F}\mathcal{O}_L)^{-1}$.

(Nếu $T = 0$ thì tất cả đều đúng.) Vậy hai iđêan phân $\mathfrak{D}_{L/F}^{-1}$ và $(\mathfrak{D}_{L/K} \cdot \mathfrak{D}_{K/F}\mathcal{O}_L)^{-1}$ chứa cùng các iđêan phân, và chúng bằng nhau.

Với $F = \mathbb{Q}$ ta lấy chuẩn. Theo @thm:ramk-different-norm và @cor:ramk-norm-extension,
$$ \lvert d_L \rvert = \operatorname{N}\mathfrak{D}_L = \operatorname{N}\mathfrak{D}_{L/K} \cdot (\operatorname{N}\mathfrak{D}_K)^{[L : K]} = \operatorname{N}\mathfrak{D}_{L/K} \cdot \lvert d_K \rvert^{[L : K]} . $$
Chuẩn của iđêan $\mathfrak{D}_{L/K}$ là một số nguyên dương, nên $d_K^{[L : K]}$ chia hết $d_L$.
:::

::: solution exr:ramk-composite
Cho $N$ là một mở rộng Galois của $\mathbb{Q}$ chứa $KL$, với nhóm $G$, và cho $H_K$ và $H_L$ là các nhóm con cố định $K$ và $L$. Cho $\mathfrak{P}$ là một nguyên tố của $N$ trên $p$. Theo @prop:ramk-split-subfield, $D(\mathfrak{P}) \subseteq H_K$ và $D(\mathfrak{P}) \subseteq H_L$. Giao $H_K \cap H_L$ là nhóm cố định $KL$. Vậy $D(\mathfrak{P}) \subseteq \operatorname{Gal}(N/KL)$ với mọi $\mathfrak{P}$ trên $p$, và cùng mệnh đề đó nói rằng $p$ phân rã hoàn toàn trong $KL$.
:::

::: solution exr:ramk-i-sqrt5
Theo @exr:ramk-composite và @chk:ramk-efg, $p$ phân rã hoàn toàn trong $L = \mathbb{Q}(i, \sqrt5)$ khi và chỉ khi nó phân rã hoàn toàn trong $\mathbb{Q}(i)$ và trong $\mathbb{Q}(\sqrt5)$. Điều này nghĩa là $p \equiv 1 \pmod 4$ và $p \equiv \pm 1 \pmod 5$, tức là $p \equiv 1, 9 \pmod{20}$.

Với $p = 2$ ta có $e = f = 2$, $g = 1$, và với $p = 5$ ta có $e = g = 2$, $f = 1$ (@chk:ramk-galois). Mọi số nguyên tố khác không rẽ nhánh, vì $d_L = 400$. Nhóm phân rã của nó là cyclic, và nhóm của $L$ là tích của hai nhóm cấp $2$. Vậy nếu $p$ không phân rã hoàn toàn thì $f = 2$ và $g = 2$. Một số nguyên tố quán tính sẽ có nhóm phân rã cyclic cấp $4$, và không có nhóm nào như thế.
:::

::: solution exr:ramk-eisenstein
1. Cho $a^n = -(c_{n-1}a^{n-1} + \dots + c_1a + c_0)$, trong đó $p$ chia hết mọi $c_i$ và $p^2 \nmid c_0$. Cho $\mathfrak{p}$ là một nguyên tố của $K$ trên $p$, với định giá $v$ và chỉ số rẽ nhánh $e = v(p)$. Khi đó $a^n \in p\mathcal{O}_K$, nên $v(a) \geq 1$. Ta có $v(c_0) = e$, và $v(c_ia^i) \geq e + i\,v(a) > e$ với $i \geq 1$. Vậy $n\,v(a) = v(a^n) = e$. Vì $e \leq n$, ta được $e = n$ và $v(a) = 1$. Vậy $p$ rẽ nhánh hoàn toàn.
2. Chuẩn của $a\mathcal{O}_K = \mathfrak{p}\mathfrak{b}$, trong đó $\mathfrak{p} \nmid \mathfrak{b}$, là $p \cdot \operatorname{N}\mathfrak{b}$, và $p \nmid \operatorname{N}\mathfrak{b}$, vì $\mathfrak{p}$ là nguyên tố duy nhất trên $p$. Vậy $p$ chia hết $\operatorname{N}(a)$ đúng một lần. Cho $g(x)$ là đa thức đặc trưng của phép nhân với $a$ trên $K$. Rút gọn của nó là đa thức đặc trưng của phép nhân với $a$ trên $\mathcal{O}_K/p\mathcal{O}_K = \mathcal{O}_K/\mathfrak{p}^n$. Ánh xạ này là lũy linh, vì $a^n \in \mathfrak{p}^n$. Vậy $\bar g(x) = x^n$, và $p$ chia hết mọi hệ số của $g(x)$ sau hệ số đầu tiên. Hệ số tự do là $\pm\operatorname{N}(a)$. Vậy $g(x)$ là Eisenstein tại $p$. Nó bất khả quy với nghiệm $a$, nên nó là đa thức tối tiểu của $a$, và $[\mathbb{Q}(a) : \mathbb{Q}] = n$.
:::

::: solution exr:ramk-decomposition
1. Nếu $\sigma \notin D$ thì $\sigma\mathfrak{P} \neq \mathfrak{P}$. Vậy theo định lý phần dư Trung Hoa có $a \in \mathcal{O}_L$ trong lớp $\bar a$ modulo $\mathfrak{P}$ với $a \in \sigma\mathfrak{P}$ với mọi $\sigma \notin D$. Đa thức $h(x) = \prod_{\sigma \in G}(x - \sigma(a))$ có hệ số trong $\mathcal{O}_K$. Với $\sigma \notin D$ cũng có $\sigma^{-1} \notin D$, nên $a \in \sigma^{-1}\mathfrak{P}$ và $\sigma(a) \in \mathfrak{P}$. Cho $m$ là số các $\sigma$ này. Modulo $\mathfrak{P}$ ta có $\bar h(x) = x^m\prod_{\sigma \in D}(x - \bar\sigma(\bar a))$, trong đó $\bar\sigma$ là tác động của $\sigma$ trên $\ell$. Các hệ số của $\bar h(x)$ thuộc $k$, và $\bar a$ là một nghiệm. Cho $\gamma \in \operatorname{Gal}(\ell/k)$. Khi đó $\gamma(\bar a)$ cũng là một nghiệm, và nó khác $0$. Vậy $\gamma(\bar a) = \bar\sigma(\bar a)$ với một $\sigma \in D$ nào đó. Vì $\bar a$ sinh ra $\ell^\times$, $\gamma = \bar\sigma$. Vậy đồng cấu là toàn ánh.

   Quỹ đạo của $\mathfrak{P}$ có $g$ phần tử, nên $\lvert D \rvert = \lvert G \rvert/g = ef$. Nhóm $\operatorname{Gal}(\ell/k)$ là cyclic cấp $f$, và hạt nhân là $I$. Vậy $D/I$ là cyclic cấp $f$, và $\lvert I \rvert = e$.

2. Nhóm của $L/L^D$ là $D$. Nó hoán vị bắc cầu các nguyên tố của $L$ trên $\mathfrak{P} \cap L^D$, và nó cố định $\mathfrak{P}$. Vậy $\mathfrak{P}$ là nguyên tố duy nhất. Cho $e'$ và $f'$ là các số của $\mathfrak{P}$ trên $\mathfrak{P} \cap L^D$. Khi đó $e'f' = \lvert D \rvert = ef$. Theo @eq:ramk-tower-ef, $e'$ chia hết $e$ và $f'$ chia hết $f$. Vậy $e' = e$ và $f' = f$, và các số của $\mathfrak{P} \cap L^D$ trên $\mathfrak{p}$ là $1$ và $1$.

3. Cho $\ell'$ là trường thặng dư của $\mathfrak{P} \cap L^I$. Nhóm của $L/L^I$ là $I$, và nó cũng là nhóm phân rã và nhóm quán tính của $\mathfrak{P}$ trong mở rộng này. Theo phần 1, $I \to \operatorname{Gal}(\ell/\ell')$ là toàn ánh. Nhưng mọi phần tử của $I$ tác động như ánh xạ đồng nhất trên $\ell$. Vậy $\ell = \ell'$, và $\mathfrak{P}$ có bậc thặng dư $1$ trên $\mathfrak{P} \cap L^I$. Chỉ số rẽ nhánh của nó là $\lvert I \rvert = e = [L : L^I]$, nên $\mathfrak{P} \cap L^I$ rẽ nhánh hoàn toàn trong $L$. Cùng với phần 2 và @eq:ramk-tower-ef, $\mathfrak{P} \cap L^I$ có các số $1$ và $f$ trên $\mathfrak{P} \cap L^D$. Vì $[L^I : L^D] = \lvert D \rvert/\lvert I \rvert = f$, nguyên tố $\mathfrak{P} \cap L^D$ quán tính trong $L^I$.
:::

::: solution exr:ramk-unramified
1. Ta có $L = \mathbb{Q}(i, \sqrt5)$ và $d_L = 400$, nên một nguyên tố trên $p \neq 2, 5$ không rẽ nhánh trên $\mathbb{Q}$, và cũng không rẽ nhánh trên $K$. Cho $\mathfrak{P}$ là một nguyên tố của $L$ trên $2$. Vì $2$ không rẽ nhánh trong $\mathbb{Q}(\sqrt5)$, chỉ số rẽ nhánh của $\mathfrak{P}$ trên $2$ nhiều nhất là $[L : \mathbb{Q}(\sqrt5)] = 2$. Nhưng nó đã là $2$ trong $K$. Vậy nó là $1$ từ $K$ tới $L$. Với $5$ hãy dùng $\mathbb{Q}(i)$ theo cùng cách.
2. Các chuẩn trên $K$ là $x^2 + 5y^2$. Một nguyên tố có chuẩn $2$, $3$ hoặc $7$ không là iđêan chính, vì $x^2 + 5y^2$ không là số nào trong các số này. Các số nguyên tố $2$, $3$ và $7$ quán tính trong $\mathbb{Q}(\sqrt5)$, nên mọi nguyên tố của $L$ trên chúng có bậc thặng dư chẵn. Trong $K$ các nguyên tố của chúng có bậc thặng dư $1$. Vậy các nguyên tố này của $K$ quán tính trong $L$.

   Các nguyên tố khác là iđêan chính. Chúng là $(\sqrt{-5})$, $(11)$ và hai nguyên tố $(3 \pm 2\sqrt{-5})$ trên $29$. Số nguyên tố $5$ phân rã trong $\mathbb{Q}(i)$, nên $L$ có ít nhất hai nguyên tố trên nó, và $(\sqrt{-5})$ phân rã hoàn toàn. Số nguyên tố $11$ phân rã trong $\mathbb{Q}(\sqrt5)$, nên $(11)$ phân rã hoàn toàn trong $L$. Số nguyên tố $29$ là $9$ modulo $20$ và phân rã hoàn toàn trong $L$ (@exr:ramk-i-sqrt5), và các nhân tử của nó trong $K$ cũng vậy.
:::

::: solution exr:ramk-frobenius-23
1. Theo @prop:ramk-cycles ta đếm các nghiệm modulo $p$. Không có nghiệm nào với $p = 2, 3, 13, 29, 31$. Vậy đa thức bất khả quy, độ dài của chu trình là $3$, và $f = 3$, $g = 2$ trong $L$. Với $p = 5, 7, 11, 17, 19$ có đúng một nghiệm, là $2$, $5$, $6$, $5$ và $6$. Vậy một phần tử Frobenius là một chuyển vị, và $f = 2$, $g = 3$.
2. Số $f$ là số chẵn khi và chỉ khi các phần tử Frobenius là chuyển vị, tức là các hoán vị lẻ. Căn bậc hai của biệt thức là tích của các hiệu $a_i - a_j$ với $i < j$, và một hoán vị lẻ đổi dấu của nó. Vậy $f$ là số chẵn khi và chỉ khi phần tử Frobenius của $p$ trên $\mathbb{Q}(\sqrt{-23})$ khác $1$. Theo @thm:ramk-reciprocity với $q = 23$ và $q^* = -23$, điều này nghĩa là $p$ không là một bình phương modulo $23$. Điều này cũng đúng với $p = 2$, theo chứng minh của định lý. Các bình phương modulo $23$ là $1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18$, và chúng chứa $2$, $3$, $13$, $29 \equiv 6$ và $31 \equiv 8$.
3. Trong trường bậc ba $(23) = \mathfrak{p}^2\mathfrak{q}$ (@chk:ramk-discriminant). Vậy $e$ là số chẵn và $g \geq 2$. Từ $efg = 6$ ta được $e = 2$, $f = 1$ và $g = 3$.
:::

::: solution exr:ramk-three-quadratics
Không số nào trong $13$, $17$ và $221 = 13 \cdot 17$ là một bình phương trong $\mathbb{Q}$, nên không có nghiệm hữu tỉ. Với $p = 2$ lấy $x = 1$. Modulo $13$ ta có $17 \equiv 2^2$, và modulo $17$ ta có $13 \equiv 8^2$. Với một $p$ khác, nếu $13$ và $17$ không là bình phương modulo $p$ thì tích $221$ của chúng là một bình phương, vì ký hiệu Legendre có tính nhân.

Cho $L = \mathbb{Q}(\sqrt{13}, \sqrt{17})$. Nhóm của nó có cấp $4$ và không cyclic. Một số nguyên tố không rẽ nhánh có nhóm phân rã $D$ cyclic, nên $\lvert D \rvert \leq 2$. Các số nguyên tố rẽ nhánh là $13$ và $17$. Với chúng $\lvert D \rvert = ef = 2$, vì $13$ phân rã trong $\mathbb{Q}(\sqrt{17})$ và $17$ phân rã trong $\mathbb{Q}(\sqrt{13})$. Vậy trường $L^D$ chứa một trong các trường $\mathbb{Q}(\sqrt{13})$, $\mathbb{Q}(\sqrt{17})$ và $\mathbb{Q}(\sqrt{221})$, và $p$ phân rã trong đó theo @prop:ramk-split-subfield. Điều này cho một nghiệm của một trong ba nhân tử.
:::

::: solution exr:ramk-infinitely-many
Cho $L$ là bao đóng Galois của $K$, và $L = \mathbb{Q}(a)$ với một số nguyên $a$ và đa thức tối tiểu $f(x)$ của nó.

*Một số nguyên tố $p$ chia hết một giá trị $f(m)$ nào đó và không chia hết $\operatorname{disc} f$ thì phân rã hoàn toàn trong $K$.* Một $p$ như thế không chia hết chỉ số của $a$, và $p$ không rẽ nhánh. Đa thức $\bar f(x)$ có một nghiệm, nên một nguyên tố nào đó của $L$ trên $p$ có $f = 1$. Theo @thm:ramk-transitive tất cả chúng có $e = f = 1$. Vậy $p$ phân rã hoàn toàn trong $L$, và do đó trong $K$.

*Vô hạn số nguyên tố chia hết các giá trị của $f(x)$.* Nếu $f(0) = 0$ thì $f(x) = x$, và điều này rõ ràng. Nếu không, cho $c = f(0)$, và giả sử chỉ $p_1, \dots, p_s$ chia hết các giá trị. Cho $P$ là tích của chúng. Khi đó $f(cPt) = c\,(1 + P\,w(t))$, trong đó $w(t)$ là một đa thức với hệ số nguyên và không là hằng số. Với một số nguyên $t$ lớn, số $1 + P\,w(t)$ khác $\pm 1$. Nó có một ước nguyên tố, và ước này không là số nào trong các $p_i$. Đây là một mâu thuẫn. Chỉ có hữu hạn số nguyên tố chia hết $\operatorname{disc} f$, nên khẳng định được suy ra.
:::

::: solution exr:ramk-root-everywhere
1. Nếu $p = 3$ thì $1$ là một nghiệm của $x^2 + x + 1$. Nếu $p \equiv 1 \pmod 3$ thì $\mathbb{F}_p^\times$ có một phần tử cấp $3$, và đây là một nghiệm của $x^2 + x + 1$. Nếu $p \equiv 2 \pmod 3$ thì phép lập phương là một song ánh của $\mathbb{F}_p$, và $x^3 = 2$ có một nghiệm. Không có nghiệm hữu tỉ nào.
2. Trước hết ta đơn giản hóa $f$. Nếu $c$ là hệ số cao nhất và $n$ là bậc thì $c^{n-1}f(x/c)$ là monic với hệ số nguyên. Nếu $r$ là một nghiệm của $f$ modulo $p$ thì $cr$ là một nghiệm của đa thức mới, và không nghiệm nào là hữu tỉ. Ta cũng có thể bỏ các nhân tử bất khả quy lặp lại. Vậy cho $f$ là monic với các nghiệm khác nhau, với trường phân rã $L$ và nhóm $G$. Với $\sigma \in G$, theo định lý Chebotarev có một số nguyên tố $p \nmid \operatorname{disc} f$ với $\sigma$ trong lớp Frobenius của nó. Vì $f$ có một nghiệm modulo $p$, nó có một nhân tử bậc $1$. Theo @prop:ramk-cycles, $\sigma$ có một chu trình độ dài $1$.
3. Cho $f$ như trong 2. Nếu $f$ bất khả quy bậc $n \geq 2$ thì $G$ bắc cầu trên các nghiệm. Theo bổ đề Burnside (A3, @thm:act-burnside) một phần tử của $G$ có trung bình $1$ nghiệm cố định. Phần tử đơn vị có $n > 1$ nghiệm cố định, nên có phần tử không có nghiệm cố định nào. Điều này mâu thuẫn với 2. Vậy $f$ khả quy, và nó không có nhân tử bậc $1$. Với bậc $2$ và $3$ điều này không thể xảy ra, và với bậc $4$ có hai nhân tử khác nhau bậc $2$. Cho $H_1$ và $H_2$ là các nhóm con của $G$ cố định các nghiệm của nhân tử thứ nhất và của nhân tử thứ hai. Chúng là các nhóm con thực sự. Một phần tử của $G$ cố định một nghiệm của một nhân tử bậc hai thì cố định cả hai. Vậy theo 2 mọi phần tử của $G$ thuộc $H_1$ hoặc thuộc $H_2$. Một nhóm không là hợp của hai nhóm con thực sự: lấy $\sigma \notin H_1$ và $\tau \notin H_2$. Khi đó $\sigma \in H_2$ và $\tau \in H_1$, và $\sigma\tau$ không thuộc nhóm con nào trong hai nhóm con này. Vậy bậc ít nhất là $5$.
:::

::: solution exr:ramk-compute-23
Có $1229$ số nguyên tố nhỏ hơn $10000$, nên còn lại $1228$. Hàm `Frobenius` của @alg:ramk-frobenius cho

| dạng | số nguyên tố | tỉ lệ | dự đoán |
| --- | --- | --- | --- |
| phân rã hoàn toàn | 193 | 0.1572 | 0.1667 |
| các chuẩn $p$ và $p^2$ | 627 | 0.5106 | 0.5000 |
| quán tính | 408 | 0.3322 | 0.3333 |

Nhóm là $S_3$, vì biệt thức $-23$ không là một bình phương. Năm số nguyên tố đầu tiên phân rã hoàn toàn là $59$, $101$, $167$, $173$ và $211$.
:::

::: solution exr:ramk-lean
Tích của hai iđêan có một phần tử sinh được sinh bởi tích của hai phần tử sinh. Với phần thứ hai, $(2 + i) = (2 - i)$ sẽ cho $2 + i = (2 - i)c$. Phần thực và phần ảo của $c = a + bi$ thỏa $2 = 2a + b$ và $1 = 2b - a$. Vậy $5a = 3$, điều này không thể xảy ra, và `omega` tìm ra điều đó.

```lean
import Mathlib

example :
    Ideal.span {(5 : GaussianInt)} =
        Ideal.span {(⟨2, 1⟩ : GaussianInt)} *
          Ideal.span {(⟨2, -1⟩ : GaussianInt)} ∧
      Ideal.span {(⟨2, 1⟩ : GaussianInt)} ≠
        Ideal.span {(⟨2, -1⟩ : GaussianInt)} := by
  constructor
  · rw [Ideal.span_singleton_mul_span_singleton]
    congr 2
  · intro h
    have h1 : (⟨2, 1⟩ : GaussianInt) ∈
        Ideal.span {(⟨2, -1⟩ : GaussianInt)} :=
      h ▸ Ideal.mem_span_singleton_self _
    obtain ⟨c, hc⟩ := Ideal.mem_span_singleton.mp h1
    have hre := congrArg Zsqrtd.re hc
    have him := congrArg Zsqrtd.im hc
    simp only [Zsqrtd.re_mul, Zsqrtd.im_mul] at hre him
    omega
```
:::
