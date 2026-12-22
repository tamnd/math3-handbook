---
title: "Lời giải"
source: content/T2-algebraic-number-theory/06-class-group/solutions.md
source_hash: "aaf2ed6e"
translator: agent
reviewed_by: ""
---


## Tự kiểm tra

::: answer chk:fcls-opening
1. Các giá trị $1$ trong các cột $-d$ nằm tại $d = 2, 3, 7, 11, 19, 43$.
2. $6 = 2 \cdot 3 = -(\sqrt{-6})^2$. Các chuẩn là $4$, $9$ và $6$. Một phần tử có chuẩn $2$ hoặc $3$ sẽ giải $x^2 + 6y^2 = 2$ hoặc $3$, một phương trình không có nghiệm. Vậy $2$, $3$ và $\sqrt{-6}$ là bất khả quy.
3. Nghiệm $1^2 + 26 = 3^3$. Ở đây $(1 + \sqrt{-26})$ là lũy thừa bậc ba của một iđêan không phải là iđêan chính, nên có một lớp có cấp $3$, và $3$ chia hết $h_K = 6$.
:::

::: answer chk:fcls-finite
1. Với $\mathbb{Q}(\sqrt{-11})$ ta có $d_K = -11$ và $M_K = \frac2\pi\sqrt{11} = 2.111\ldots$. Đa thức $t^2 - t + 3$ của $\frac12(1 + \sqrt{-11})$ không có nghiệm modulo $2$, nên $2$ là quán tính, và không có iđêan nào có chuẩn $2$. Vậy $\mathcal{O}_K$ là iđêan duy nhất dưới cận. Với $\mathbb{Q}(\sqrt{13})$ ta có $M_K = \frac12\sqrt{13} = 1.802\ldots < 2$.
2. Khi đó $\mathfrak{c}$ nằm trong lớp $c^{-1}$. Mỗi lớp là nghịch đảo của một lớp, nên khi $c$ chạy qua mọi lớp, $c^{-1}$ cũng vậy. Vậy các iđêan nhỏ vẫn gặp mọi lớp.
3. Cấp chia hết $4$ và $6$, nên nó chia hết $2$. Nó là $1$ hoặc $2$.
:::

::: answer chk:fcls-by-hand
1. Cả $2$ và $\omega$ đều nằm trong $\mathfrak{p}_2$, nên $2 + \omega \in \mathfrak{p}_2$. Chuẩn là $4 + 2 + 6 = 12$. Số này không chia hết cho $2$, nên $\mathfrak{p}_2^2$ chia hết iđêan của nó còn $\mathfrak{p}_2'$ thì không. Vì $2 + \omega = 3 - (1 - \omega)$, nó nằm trong $\mathfrak{p}_3'$. Vậy $(2 + \omega) = \mathfrak{p}_2^2\mathfrak{p}_3'$. Lớp là $c^2 \cdot c = c^3 = 1$, như nó phải thế.
2. Số này nằm trong $\mathfrak{p}_3$ và không chia hết cho $3$. Vậy $(1 + \sqrt{10}) = \mathfrak{p}_3^2$.
3. Từ $(5) = \mathfrak{p}_5\mathfrak{p}_{25}$ ta được $[\mathfrak{p}_{25}] = [\mathfrak{p}_5]^{-1} = c^{-1} = c^2$.
:::

::: answer chk:fcls-machine
1. Phần tử sinh thứ hai là $-2$ lần phần tử thứ nhất, nên phần tử thứ nhất sinh ra $G$, và $3 \cdot (-2) = -6$ cho $G \cong \mathbb{Z}/6$. Phần tử cấp $2$ là $(3, 0)$. Các phần tử cấp $3$ là $(2, 0)$ và nghịch đảo của nó. Vậy ta phải chứng tỏ rằng $\mathfrak{p}_1^3$ và $\mathfrak{p}_1^2$ không phải là iđêan chính. Vì $(2, 1)$ là một quan hệ, $\mathfrak{p}_2$ có thể thay cho $\mathfrak{p}_1^2$.
2. Số lớp chia hết $12$, nên nó là $1$, $2$, $3$, $4$, $6$ hoặc $12$. Không có thêm một chứng minh thì không số nào trong đó bị loại trừ.
3. $\operatorname{Cl}(K)$ là một nhóm thương của $G$, và nhóm thương duy nhất của nhóm tầm thường là nhóm tầm thường.
:::

::: answer chk:fcls-equations
1. Các số có dạng $3a^2 \pm 1$ đến $30$ là $2, 4, 11, 13, 26, 28$. Các số $4$ và $28$ có nhân tử bình phương, $11 \equiv 3 \pmod 4$, và $26$ có số lớp $6$. Vậy câu trả lời là $d = 2$ và $d = 13$.
2. Nó được dùng hai lần. Vành các số nguyên là $\mathbb{Z}[\sqrt{-d}]$ chỉ khi $d$ không có nhân tử bình phương. Và một số nguyên tố lẻ chia hết cả hai thừa số sẽ có bình phương chia hết $d$.
3. Vành là $\mathbb{Z}[i]$ với $h_K = 1$. Như trước, $y$ lẻ và các thừa số nguyên tố cùng nhau. Các phần tử khả nghịch giờ là $\pm1$ và $\pm i$, và tất cả đều là lập phương, vì $i = (-i)^3$. Vậy lại có $b(3a^2 - b^2) = 1$. Với $b = 1$ ta được $3a^2 = 2$, điều không thể xảy ra. Với $b = -1$ ta được $3a^2 = 0$. Vậy $a = 0$, và nghiệm duy nhất là $(0, 1)$.
:::

::: answer chk:fcls-s-integers
1. $\mathcal{O}_{K,S} = \mathbb{Z}[\frac16]$, tập các phân số mà mẫu số không có thừa số nguyên tố nào ngoài $2$ và $3$. Các phần tử khả nghịch là $\pm2^a3^b$ với $a, b \in \mathbb{Z}$.
2. $S = \{\mathfrak{p}_3\}$, vì $[\mathfrak{p}_3]$ sinh ra nhóm lớp (@ex:fcls-minus-14). Lớp của $\mathfrak{p}_2$ có cấp $2$ và không sinh ra nhóm cấp $4$. Thực ra $\mathfrak{p}_3$ không trở thành iđêan chính với $S = \{\mathfrak{p}_2\}$. Một phần tử sinh sẽ làm cho $\mathfrak{p}_3\mathfrak{p}_2^k$ là iđêan chính với một số nguyên $k$, nhưng lớp của nó là $c^{1 + 2k} \neq 1$.
3. Có. Đây là vành với $S = \{\mathfrak{p}_3, \mathfrak{p}_3'\}$, và $[\mathfrak{p}_3] = [\mathfrak{p}_2]$ sinh ra nhóm lớp, vì $\mathfrak{p}_2\mathfrak{p}_3 = (1 + \sqrt{-5})$.
:::

::: answer chk:fcls-second-proof
1. $C = 1 + 1 = 2$, nên $m = 2$ và $T = 4$. Nhưng $\mathbb{Z}[i]$ có một phép chia có dư theo chuẩn, nên có thể lấy $T = 1$.
2. Số $t$ phụ thuộc vào $a$. Ta cần một số nguyên dùng được cho mọi $a \in \mathfrak{a}$, và $T!$ là một bội của mỗi $t \leq T$.
3. Trong bước $ta - wb \in \mathfrak{a}$, thừa số $w$ là một phần tử bất kỳ của $\mathcal{O}_K$, chứ không chỉ là một số nguyên của $\mathbb{Z}$.
:::

## Bài tập

::: solution exr:fcls-minus-7
Ở đây $d_K = -7$ và $M_K = \frac2\pi\sqrt7 = 1.684\ldots < 2$. Vậy iđêan duy nhất có chuẩn nhiều nhất là $M_K$ là $\mathcal{O}_K$, và $h_K = 1$ theo @thm:fcls-finite.
:::

::: solution exr:fcls-minus-6
Ta có $\mathcal{O}_K = \mathbb{Z}[\sqrt{-6}]$, $d_K = -24$ và $M_K = \frac2\pi\sqrt{24} = 3.118\ldots$. Các số nguyên tố $2$ và $3$ chia hết $d_K$, nên chúng rẽ nhánh, và các phần tử sinh là các lớp của $\mathfrak{p}_2 = (2, \sqrt{-6})$ và $\mathfrak{p}_3 = (3, \sqrt{-6})$.

*Các quan hệ.* $\mathfrak{p}_2^2 = (2)$ và $\mathfrak{p}_3^2 = (3)$. Số $\sqrt{-6}$ có chuẩn $6$ và nằm trong cả hai iđêan nguyên tố, nên $(\sqrt{-6}) = \mathfrak{p}_2\mathfrak{p}_3$. Vậy $[\mathfrak{p}_3] = [\mathfrak{p}_2]$, và $h_K \leq 2$.

*Cấp không nhỏ hơn.* Một phần tử sinh $x + y\sqrt{-6}$ của $\mathfrak{p}_2$ có $x^2 + 6y^2 = 2$. Điều này buộc $y = 0$ và $x^2 = 2$, điều không thể xảy ra. Vậy $h_K = 2$.
:::

::: solution exr:fcls-minus-two
Số $2$ không có nhân tử bình phương và $2 \not\equiv 3 \pmod 4$. Số lớp của $\mathbb{Q}(\sqrt{-2})$ là $1$, vì $M_K < 2$. Và $2 = 3 \cdot 1^2 - 1$, nên $a = 1$. Khi đó $y = 1 + 2 = 3$ và $x = \pm1(1 - 6) = \mp5$. Không có nghiệm nào khác.

Chứng minh trong T1 là cùng chứng minh đó với các số thay cho các iđêan. Vành $\mathbb{Z}[\sqrt{-2}]$ có tính phân tích duy nhất, nên các thừa số nguyên tố cùng nhau của một lập phương là các lập phương, sai khác các phần tử khả nghịch, và không cần bước với $\mathfrak{a}$. Phương trình $b(3a^2 - 2b^2) = 1$ thì giống hệt.
:::

::: solution exr:fcls-minus-163
Ở đây $d_K = -163$ và $M_K = \frac2\pi\sqrt{163}$. Vì $163 < 169$ và $\pi > 3$, ta có $M_K < \frac23 \cdot 13 < 9$. Vậy chỉ cần tìm các iđêan nguyên tố có chuẩn nhiều nhất là $8$. Chúng nằm trên $2$, $3$, $5$ và $7$. Đa thức tối tiểu của $\omega = \frac12(1 + \sqrt{-163})$ là $t^2 - t + 41$. Với $t = 0, 1, 2, 3, 4, 5, 6$, các giá trị của nó là $41, 41, 43, 47, 53, 61, 71$. Không giá trị nào chia hết cho $2$, $3$, $5$ hoặc $7$. Vậy đa thức không có nghiệm modulo các số nguyên tố này, và chúng là quán tính (@thm:ramk-kummer-dedekind). Các chuẩn của chúng là $4$, $9$, $25$ và $49$. Iđêan nguyên tố duy nhất có chuẩn nhiều nhất là $8$ là iđêan chính $(2)$. Theo @prop:fcls-generators, $h_K = 1$.
:::

::: solution exr:fcls-generators
1. Cho $c$ là một lớp. Theo @thm:fcls-finite, nó chứa một iđêan $\mathfrak{c}$ của $\mathcal{O}_K$ với $\operatorname{N}\mathfrak{c} \leq M_K$. Viết $\mathfrak{c} = \mathfrak{q}_1\cdots\mathfrak{q}_r$ với các iđêan nguyên tố $\mathfrak{q}_i$, trong đó $r = 0$ khi $\mathfrak{c} = \mathcal{O}_K$. Chuẩn có tính nhân, và mỗi $\operatorname{N}\mathfrak{q}_i$ là một số nguyên dương. Vậy $\operatorname{N}\mathfrak{q}_i \leq \operatorname{N}\mathfrak{c} \leq M_K$, và mỗi $\mathfrak{q}_i$ là một trong các $\mathfrak{p}_j$. Vậy $c = [\mathfrak{q}_1]\cdots[\mathfrak{q}_r]$ là một tích của các lớp $[\mathfrak{p}_j]$.
2. Ánh xạ lớp từ các iđêan phân tới $\operatorname{Cl}(K)$ là một đồng cấu, nên vế trái là lớp của $\mathfrak{p}_1^{e_1}\cdots\mathfrak{p}_k^{e_k}$. Lớp của một iđêan phân là $1$ khi và chỉ khi iđêan đó là $(\alpha)$ với $\alpha \in K^\times$ (@def:dede-class-group).
:::

::: solution exr:fcls-minus-21
Vì $-21 \equiv 3 \pmod 4$, ta có $\mathcal{O}_K = \mathbb{Z}[\sqrt{-21}]$, $d_K = -84$ và $M_K = \frac2\pi\sqrt{84} = 5.834\ldots$. Các số nguyên tố $2$ và $3$ rẽ nhánh, với $\mathfrak{p}_2 = (2, 1 + \sqrt{-21})$ và $\mathfrak{p}_3 = (3, \sqrt{-21})$. Vì $-21 \equiv 2^2 \pmod 5$, số nguyên tố $5$ phân rã thành $\mathfrak{p}_5 = (5, 2 + \sqrt{-21})$ và $\mathfrak{p}_5' = (5, 2 - \sqrt{-21})$.

*Các quan hệ.* $\mathfrak{p}_2^2 = (2)$ và $\mathfrak{p}_3^2 = (3)$. Số $2 + \sqrt{-21}$ có chuẩn $25$, nằm trong $\mathfrak{p}_5$ và không chia hết cho $5$. Vậy $(2 + \sqrt{-21}) = \mathfrak{p}_5^2$, và $[\mathfrak{p}_5'] = [\mathfrak{p}_5]^{-1} = [\mathfrak{p}_5]$. Số $3 + \sqrt{-21}$ có chuẩn $30$. Vậy iđêan của nó là tích của $\mathfrak{p}_2$, $\mathfrak{p}_3$ và một trong hai iđêan nguyên tố trên $5$. Vậy $[\mathfrak{p}_5] = [\mathfrak{p}_2][\mathfrak{p}_3]$. Nhóm gồm $1$, $[\mathfrak{p}_2]$, $[\mathfrak{p}_3]$ và $[\mathfrak{p}_2\mathfrak{p}_3]$, và mọi bình phương là $1$.

*Cấp không nhỏ hơn.* Các giá trị của $x^2 + 21y^2$ nhỏ hơn $21$ là các số chính phương $0, 1, 4, 9, 16$. Vậy $2$, $3$ và $6$ không phải là chuẩn, và $\mathfrak{p}_2$, $\mathfrak{p}_3$ và $\mathfrak{p}_2\mathfrak{p}_3$ không phải là iđêan chính. Vậy bốn lớp này khác nhau, và nhóm là $\mathbb{Z}/2 \times \mathbb{Z}/2$.
:::

::: solution exr:fcls-minus-47
Ta có $\omega^2 - \omega + 12 = 0$, $\operatorname{N}(x + y\omega) = x^2 + xy + 12y^2$ và $M_K = \frac2\pi\sqrt{47} = 4.364\ldots$. Đa thức $t^2 - t + 12$ là $t(t - 1)$ modulo $2$ và modulo $3$, nên cả hai số nguyên tố phân rã. Các phần tử sinh là các lớp của các iđêan nguyên tố trên $2$ và $3$, và hai iđêan nguyên tố trên cùng một số nguyên tố có các lớp nghịch đảo của nhau.

*Các quan hệ.* $\operatorname{N}(\omega) = 12$. Số $\omega$ không chia hết cho $2$, nên chỉ một trong hai iđêan nguyên tố trên $2$ chia hết $(\omega)$. Vậy $(\omega) = \mathfrak{q}^2\mathfrak{r}$ với một iđêan nguyên tố $\mathfrak{q}$ trên $2$ và một iđêan nguyên tố $\mathfrak{r}$ trên $3$. Vậy $[\mathfrak{r}] = [\mathfrak{q}]^{-2}$, và $c = [\mathfrak{q}]$ sinh ra nhóm. Tiếp theo, $\operatorname{N}(4 + \omega) = 16 + 4 + 12 = 32$, và $4 + \omega$ không chia hết cho $2$. Vậy $(4 + \omega)$ là lũy thừa bậc năm của một iđêan nguyên tố trên $2$, và $c^5 = 1$.

*Cấp không nhỏ hơn.* Nếu $\mathfrak{q}$ là iđêan chính, thì $x^2 + xy + 12y^2 = 2$, tức là $(2x + y)^2 + 47y^2 = 8$. Vậy $y = 0$ và $4x^2 = 8$, điều không thể xảy ra. Vậy $c \neq 1$. Vì $5$ là số nguyên tố, $c$ có cấp $5$.
:::

::: solution exr:fcls-minus-146
Số $146 = 2 \cdot 73$ không có nhân tử bình phương và $146 \equiv 2 \pmod 4$. Số lớp $16$ không chia hết cho $3$. Vậy @thm:fcls-cubes áp dụng được. Ta có $146 = 3 \cdot 49 - 1$, nên $a = 7$. Khi đó $y = 49 + 146 = 195$ và $x = \pm7(49 - 438) = \mp2723$. Vậy các nghiệm nguyên là $(\pm2723, 195)$. Kiểm tra: $2723^2 + 146 = 7414729 + 146 = 7414875 = 195^3$.
:::

::: solution exr:fcls-cbrt-2
Cho $\theta = \sqrt[3]{2}$. Vì $2 \not\equiv \pm1 \pmod 9$, vành các số nguyên là $\mathbb{Z}[\theta]$ và $d_K = -108$ (@prop:nrmd-pure-cubic). Có một cặp phép nhúng phức, nên
$$ M_K = \frac4\pi \cdot \frac{6}{27}\sqrt{108} = 2.940\ldots . $$
Số nguyên tố duy nhất không vượt quá cận là $2$, và $x^3 - 2 \equiv x^3 \pmod 2$. Vậy $(2) = (2, \theta)^3 = (\theta)^3$, và iđêan nguyên tố duy nhất có chuẩn nhiều nhất là $2$ là iđêan chính $(\theta)$. Vậy $h_K = 1$.
:::

::: solution exr:fcls-sqrt-82
1. Ta có $\mathcal{O}_K = \mathbb{Z}[\sqrt{82}]$, $d_K = 328$ và $M_K = \frac12\sqrt{328} = 9.055\ldots$. Số nguyên tố $2$ rẽ nhánh. Vì $82 \equiv 1 \pmod 3$, số nguyên tố $3$ phân rã thành $\mathfrak{p}_3$ và $\mathfrak{p}_3' = (3, 1 - \sqrt{82})$. Vì $82 \equiv 2 \pmod 5$ và $82 \equiv 5 \pmod 7$ không phải là các số chính phương, $5$ và $7$ là quán tính, với các chuẩn $25$ và $49$. Vậy các phần tử sinh là các lớp của $\mathfrak{p}_2$, $\mathfrak{p}_3$ và $\mathfrak{p}_3'$, và $[\mathfrak{p}_3'] = [\mathfrak{p}_3]^{-1}$.

 Số $1 + \sqrt{82}$ có chuẩn $-81$. Nó nằm trong $\mathfrak{p}_3$ và không chia hết cho $3$, nên $(1 + \sqrt{82}) = \mathfrak{p}_3^4$. Số $10 + \sqrt{82} = 9 + (1 + \sqrt{82})$ có chuẩn $18$. Nó cũng nằm trong $\mathfrak{p}_3$ và không chia hết cho $3$, nên $(10 + \sqrt{82}) = \mathfrak{p}_2\mathfrak{p}_3^2$. Vậy $[\mathfrak{p}_2] = [\mathfrak{p}_3]^{-2}$. Vậy $[\mathfrak{p}_3]$ sinh ra nhóm, và lũy thừa bậc bốn của nó là $1$.
2. Chỉ cần chứng tỏ rằng $\mathfrak{p}_3^2$ không phải là iđêan chính. Chuẩn của nó là $n = 9$. Số $\varepsilon = 9 + \sqrt{82} = 18.05\ldots$ có chuẩn $81 - 82 = -1$, nên nó là một phần tử khả nghịch. Nếu $\mathfrak{p}_3^2$ là iđêan chính, nó có một phần tử sinh $\gamma = x + y\sqrt{82}$ với $2\lvert y\rvert\sqrt{82} < 2\sqrt{9\varepsilon}$. Vậy $\lvert y\rvert < \sqrt{9 \cdot 18.06/82} < 1.41$, và $y \in \{-1, 0, 1\}$. Với $y = \pm1$ ta cần $x^2 = 82 \pm 9$, tức là $91$ hoặc $73$, và đó không phải là các số chính phương. Với $y = 0$ ta được $x^2 = 9$ và $\gamma = \pm3$. Nhưng $(3) = \mathfrak{p}_3\mathfrak{p}_3'$ khác với $\mathfrak{p}_3^2$. Vậy $\mathfrak{p}_3^2$ không phải là iđêan chính, cấp của $[\mathfrak{p}_3]$ là $4$, và $\operatorname{Cl}(K)$ là nhóm cyclic cấp $4$.
3. Phần tử $3$ có chuẩn $9$. Vậy phương trình $x^2 - 82y^2 = 9$ có một nghiệm nguyên, và do đó nó có một nghiệm modulo mọi số. Chuẩn không thể thấy rằng $3$ sinh ra một iđêan khác.
:::

::: solution exr:fcls-hurwitz
Cho $\omega_1, \dots, \omega_n$ là một cơ sở nguyên, cho $C$ như trong @eq:fcls-hurwitz-constant, cho $m \geq C$ là một số nguyên và cho $T = m^n$. Đặt $\gamma = a/b \in K$.

*Chuồng bồ câu.* Với $k = 0, 1, \dots, m^n$, viết $k\gamma = w_k + \rho_k$, trong đó $w_k \in \mathcal{O}_K$ có các tọa độ là phần nguyên của các tọa độ của $k\gamma$, và $\rho_k = \sum_i r_{k,i}\omega_i$ với các số hữu tỉ $0 \leq r_{k,i} < 1$. Điểm $(r_{k,1}, \dots, r_{k,n})$ nằm trong khối lập phương $[0, 1)^n$. Cắt khối này thành $m^n$ khối lập phương có cạnh $1/m$ với dạng $\prod_i[j_i/m, (j_i + 1)/m)$. Có $m^n + 1$ điểm, nên hai điểm trong đó, ứng với $k < l$, nằm trong cùng một khối nhỏ. Đặt $t = l - k$ và $w = w_l - w_k$. Khi đó $1 \leq t \leq m^n = T$ và
$$ t\gamma - w = \rho_l - \rho_k = \sum_i s_i\omega_i \quad \text{với} \quad \lvert s_i\rvert < \frac1m . $$

*Chuẩn.* Với mỗi phép nhúng $\sigma$ của $K$ vào $\mathbb{C}$, ta có
$$ \lvert\sigma(t\gamma - w)\rvert \leq \sum_i\lvert s_i\rvert\,\lvert\sigma(\omega_i)\rvert < \frac1m\sum_i\lvert\sigma(\omega_i)\rvert \leq \frac Cm \leq 1 . $$
Bất đẳng thức ở giữa là ngặt, vì $\sigma(\omega_i) \neq 0$ với mọi $i$. Chuẩn là tích của $n$ liên hợp (@prop:nrmd-embeddings), nên $\lvert\operatorname{N}(t\gamma - w)\rvert < 1$. Ta nhân với $\lvert\operatorname{N}(b)\rvert$ và được $\lvert\operatorname{N}(ta - wb)\rvert < \lvert\operatorname{N}(b)\rvert$. Số $T$ chỉ phụ thuộc vào cơ sở, không phụ thuộc vào $a$ và $b$.
:::

::: solution exr:fcls-all-principal
Nhóm abel hữu hạn $\operatorname{Cl}(K)$ là một tích các nhóm cyclic. Vậy có các iđêan $\mathfrak{a}_1, \dots, \mathfrak{a}_r$ của $\mathcal{O}_K$ mà các lớp của chúng có các cấp $m_1, \dots, m_r$ với $m_1\cdots m_r = h_K$, và mỗi lớp là một tích $\prod_i[\mathfrak{a}_i]^{k_i}$. Cho $\mathfrak{a}_i^{m_i} = (\alpha_i)$ với $\alpha_i \in \mathcal{O}_K$. Ta coi $K$ là một trường con của $\mathbb{C}$, chọn một nghiệm $\beta_i$ của $x^{m_i} - \alpha_i$ trong $\mathbb{C}$, và đặt $L = K(\beta_1, \dots, \beta_r)$. Ở mỗi bước, bậc nhiều nhất là $m_i$, nên $[L : K] \leq m_1\cdots m_r = h_K$.

*Các iđêan $\mathfrak{a}_i$.* Theo @thm:idfn-ideal-numbers, $\mathfrak{a}_i\mathcal{O}_{K(\beta_i)} = \beta_i\mathcal{O}_{K(\beta_i)}$, và do đó $\mathfrak{a}_i\mathcal{O}_L = \beta_i\mathcal{O}_L$. Ta nhắc lại lý do. Trong $\mathcal{O}_L$ ta có $(\mathfrak{a}_i\mathcal{O}_L)^{m_i} = \alpha_i\mathcal{O}_L = (\beta_i\mathcal{O}_L)^{m_i}$. Với mỗi iđêan nguyên tố $\mathfrak{P}$ của $L$, các số mũ thỏa mãn $m_iv_{\mathfrak{P}}(\mathfrak{a}_i\mathcal{O}_L) = m_iv_{\mathfrak{P}}(\beta_i)$. Ta giản ước $m_i$, và theo tính phân tích duy nhất, chính các iđêan bằng nhau, chứ không chỉ các lũy thừa của chúng.

*Mọi iđêan.* Cho $\mathfrak{a}$ là một iđêan của $\mathcal{O}_K$. Iđêan bằng không là iđêan chính. Trong trường hợp còn lại, $\mathfrak{a} = \alpha\prod_i\mathfrak{a}_i^{k_i}$ với $\alpha \in K^\times$ và $k_i \geq 0$. Vậy $\mathfrak{a}\mathcal{O}_L = \alpha\prod_i\beta_i^{k_i}\mathcal{O}_L$ là iđêan chính. Phần tử sinh nằm trong $\mathcal{O}_L$, vì iđêan này được chứa trong $\mathcal{O}_L$.
:::

::: solution exr:fcls-fails-26
1. Ta có $a = 3$, nên $y = 9 + 26 = 35$ và $x = \pm3(9 - 78) = \mp207$. Thật vậy $207^2 + 26 = 42849 + 26 = 42875 = 35^3$.
2. Số lớp là $6$, và $3 \mid 6$, nên giả thiết $3 \nmid h_K$ không đúng. Với cặp $(1, 3)$, các bước đầu tiên là đúng: $(1 + \sqrt{-26}) = \mathfrak{a}^3$ với $\operatorname{N}\mathfrak{a} = 3$. Câu sai là “Vậy $\mathfrak{a}$ là iđêan chính”. Một phần tử sinh $u + v\sqrt{-26}$ sẽ có chuẩn $u^2 + 26v^2 = 3$, điều không thể xảy ra. Vậy $[\mathfrak{a}]$ có cấp $3$.
3. Các bước trước câu này không dùng số lớp. Vậy mỗi nghiệm cho $(x + \sqrt{-d}) = \mathfrak{a}^3$, và $[\mathfrak{a}]^3 = 1$. Nếu $[\mathfrak{a}] = 1$, thì phần còn lại của chứng minh áp dụng được, và nghiệm được cho bởi @eq:fcls-cubes-solution. Vậy với mọi nghiệm khác $[\mathfrak{a}] \neq 1$, và cấp của nó là $3$.
:::

::: solution exr:fcls-zeta-11
1. Với $p \neq 11$, bậc thặng dư $f$ của các iđêan nguyên tố trên $p$ là cấp của $p$ modulo $11$ (@thm:ramk-cyclotomic). Nó chia hết $10$. Nếu $f = 1$, thì $p \equiv 1 \pmod{11}$. Đến $58$, số nguyên tố duy nhất như vậy là $23$, vì $12$, $34$, $45$ và $56$ không phải là số nguyên tố. Nếu $f = 2$, thì $p \equiv -1 \pmod{11}$ và $p^2 \leq 58$, nên $p \leq 7$, và không có số nguyên tố nào như vậy. Nếu $f \geq 5$, thì $p^f \leq 58$ cho $p = 2$ và $f = 5$, vì $2^{10}$ và $3^5$ quá lớn. Nhưng $2^5 = 32 \equiv -1 \pmod{11}$, nên cấp của $2$ là $10$. Trên $11$ có một iđêan nguyên tố $(1 - \zeta)$, có chuẩn $11$. Trên $23$ có mười iđêan nguyên tố, tất cả có chuẩn $23$.
2. Cho $r_1, r_2, r_3$ là các nghiệm của $f = x^3 + x + 1$. Chuẩn là tích của các $f(\zeta^k)$ với $k = 1, \dots, 10$. Vậy
$$ \operatorname{N}(1 + \zeta + \zeta^3) = \prod_{k=1}^{10}\prod_{j=1}^3(\zeta^k - r_j) = \prod_{j=1}^3\frac{r_j^{11} - 1}{r_j - 1} , $$
vì $\prod_k(r - \zeta^k) = (r^{11} - 1)/(r - 1)$ và $10$ là số chẵn. Các mẫu số có tích $\prod_j(r_j - 1) = -f(1) = -3$. Cho $s_j = r_j^{11}$. Từ $r^3 = -r - 1$, các tổng lũy thừa $P_n = \sum_jr_j^n$ thỏa mãn $P_{n+3} = -P_{n+1} - P_n$, với $P_0 = 3$, $P_1 = 0$ và $P_2 = -2$. Đi lên, ta tìm được $P_{11} = 0$, và đi xuống, $P_{-11} = -67$. Tích của các $s_j$ là $(r_1r_2r_3)^{11} = -1$. Vậy $\sum_{i<j}s_is_j = s_1s_2s_3\sum_js_j^{-1} = 67$, và
$$ \prod_j(s_j - 1) = s_1s_2s_3 - \sum_{i<j}s_is_j + \sum_js_j - 1 = -1 - 67 + 0 - 1 = -69 . $$
Vậy chuẩn là $-69/-3 = 23$.
3. Một iđêan có chuẩn là một số nguyên tố là một iđêan nguyên tố. Vậy $(1 + \zeta + \zeta^3)$ là một trong các iđêan nguyên tố trên $23$. Nhóm Galois hoán vị bắc cầu các iđêan nguyên tố trên $23$ (@thm:ramk-transitive), và nó biến các iđêan chính thành các iđêan chính. Vậy cả mười iđêan nguyên tố đều là iđêan chính. Iđêan nguyên tố trên $11$ cũng là iđêan chính. Vậy mọi phần tử sinh của @prop:fcls-generators là tầm thường, và $h_K = 1$.
:::

::: solution exr:fcls-nagell
1. Ta có $D \equiv 7 \pmod 8$, nên $-D \equiv 1 \pmod 8$. Vậy $\alpha$ là một số nguyên của $K$. Chuẩn của nó là $(1 + D)/4 = 2^m$. Các tọa độ của $\alpha$ trong cơ sở $1, \alpha$ là $0$ và $1$, nên $\alpha$ không chia hết cho $2$. Số nguyên tố $2$ phân rã, $(2) = \mathfrak{p}\mathfrak{p}'$ (@prop:ramk-quadratic). Mọi thừa số nguyên tố của $(\alpha)$ nằm trên $2$, và cả hai iđêan nguyên tố không cùng xuất hiện, vì nếu thế thì $2$ chia hết $\alpha$. Vậy $(\alpha)$ là một lũy thừa của một trong hai, chẳng hạn của $\mathfrak{p}$, và chuẩn chứng tỏ rằng số mũ là $m$.
2. Theo phần 1, cấp $k$ của $[\mathfrak{p}]$ chia hết $m$. Giả sử $k < m$, và cho $\mathfrak{p}^k = (\beta)$ với $\beta = \frac12(x + y\sqrt{-D})$. Khi đó $x^2 + Dy^2 = 4 \cdot 2^k = 2^{k+2} \leq 2^{m+1}$. Nhưng $D = 2^{m+2} - 1 > 2^{m+1}$, nên $y = 0$ và $\beta = x/2$ là một số nguyên hữu tỉ. Khi đó $(\beta) = \mathfrak{p}^k$ bằng liên hợp $\mathfrak{p}'^k$ của nó. Điều này mâu thuẫn với tính phân tích duy nhất, vì $\mathfrak{p} \neq \mathfrak{p}'$ và $k \geq 1$. Vậy cấp là $m$. Các số nửa nguyên là quan trọng ở đây: chính $\alpha$ không nằm trong $\mathbb{Z}[\sqrt{-D}]$, và phương trình cho $\beta$ có $4 \cdot 2^k$ ở vế phải.
3. Các trường là $\mathbb{Q}(\sqrt{-15})$, $\mathbb{Q}(\sqrt{-31})$ và $\mathbb{Q}(\sqrt{-127})$. Vậy $2 \mid h_K$, $3 \mid h_K$ và $5 \mid h_K$, và các số lớp ít nhất là $2$, $3$ và $5$. Đây là các giá trị đúng. Trong mỗi trường hợp, iđêan nguyên tố trên $2$ sinh ra nhóm lớp. Với $m$ lớn hơn, số lớp có thể là một bội thực sự của $m$. Với $m = 6$, trường $\mathbb{Q}(\sqrt{-255})$ có số lớp $12$.
:::

::: solution exr:fcls-cohen-lenstra
1. Tích nhỏ hơn thừa số đầu tiên $1 - \frac1p$ của nó, nên $c_p > \frac1p$. Với cận kia, cho $x_k = p^{-k}$, cho $P_n = \prod_{k \leq n}(1 - x_k)$ và cho $g_n = P_n - (1 - x_1 - \dots - x_n)$. Khi đó $g_1 = 0$ và $g_n = g_{n-1} + x_n(1 - P_{n-1}) > g_{n-1}$. Vậy giới hạn của $g_n$ là dương, và $c_p < \sum_{k \geq 1}p^{-k} = \frac{1}{p - 1}$. Tích hội tụ nhanh. Với $p = 3$, các thừa số đến $k = 8$ cho $c_3 = 0.440$. Theo cùng cách, $c_5 = 0.240$ và $c_7 = 0.163$.
2. Hàm `Classes` hoặc các dạng rút gọn của Chương 8 cho các con số sau.

| Cận cho $\lvert d_K\rvert$ | Số trường | $3 \mid h_K$ | $5 \mid h_K$ | $7 \mid h_K$ |
| --- | --- | --- | --- | --- |
| $10^3$ | $305$ | $84$, tức $0.275$ | $52$, tức $0.170$ | $30$, tức $0.098$ |
| $10^4$ | $3043$ | $1041$, tức $0.342$ | $617$, tức $0.203$ | $411$, tức $0.135$ |
| $3 \cdot 10^4$ | $9125$ | $3290$, tức $0.361$ | $1942$, tức $0.213$ | $1236$, tức $0.135$ |
| giả thuyết | | $0.440$ | $0.240$ | $0.163$ |

 Các tỉ lệ vẫn thấp hơn các giá trị của giả thuyết, và từ $10^3$ đến $10^4$ cả ba đều tăng. Điều này không mâu thuẫn với giả thuyết, nhưng nó cũng không phải là chứng minh.
3. Cho $D = \lvert d_K\rvert$, và cho $p$ là số nguyên tố nhỏ nhất chia hết $d_K$. Nó rẽ nhánh, nên $(p) = \mathfrak{p}^2$ với một iđêan nguyên tố $\mathfrak{p}$ có chuẩn $p$. Ta chứng tỏ rằng $\mathfrak{p}$ không phải là iđêan chính. Khi đó $[\mathfrak{p}]$ có cấp $2$, và $h_K$ chẵn. Một phần tử sinh $\frac12(x + y\sqrt{d_K})$ sẽ cho $x^2 + Dy^2 = 4p$. Trường hợp $y = 0$ không thể xảy ra, vì $4p$ không phải là số chính phương. Vậy $D \leq 4p$. Cho $q > p$ là một ước nguyên tố khác của $d_K$. Nếu $p = 2$, thì $d_K$ là một bội của $4q$ với $q \geq 3$, nên $D \geq 12 > 8$. Nếu $p \geq 3$, thì $q \geq 5$, nên $D \geq pq \geq 5p > 4p$. Cả hai trường hợp mâu thuẫn với $D \leq 4p$.

 Vậy với $p = 2$, số các ước nguyên tố của $d_K$ chi phối tình hình, và tỉ lệ của các trường có số lớp chẵn tiến tới $1$. Giả thuyết nói về phần của nhóm lớp mà không quy tắc nào như vậy giải thích được.
:::

::: solution exr:fcls-compute
Chương trình là `Group` trong @alg:fcls-class-group, được gọi với một cỡ tìm kiếm tăng gấp đôi cho đến khi nhóm hữu hạn và có cấp mà `Classes` cho. Có $243$ trường, $122$ trường ảo (kể cả $d = -1$) và $121$ trường thực. Mọi nhóm là nhóm cyclic, trừ $37$ trường hợp sau.

| Nhóm | $d$ |
| --- | --------- |
| $\mathbb{Z}/2 \times \mathbb{Z}/2$ | $-195$, $-190$, $-177$, $-133$, $-130$, $-102$, $-93$, $-85$, $-78$, $-70$, $-57$, $-42$, $-33$, $-30$, $-21$, $130$, $170$, $195$ |
| $\mathbb{Z}/2 \times \mathbb{Z}/4$ | $-154$, $-145$, $-141$, $-138$, $-114$, $-77$, $-69$, $-66$, $-65$ |
| $\mathbb{Z}/2 \times \mathbb{Z}/6$ | $-186$, $-182$, $-174$, $-170$, $-129$, $-110$ |
| $\mathbb{Z}/2 \times \mathbb{Z}/8$ | $-185$, $-161$ |
| $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$ | $-165, -105$ |

Các cấp được kiểm tra bằng các dạng rút gọn của Chương 8, trong hàm `ClassNumber` của gói `quadratic`. Hai chương trình không có đoạn mã chung nào, và chúng khớp nhau với cả $243$ trường. Phép thử `TestTable` của gói `classgroup` lặp lại điều này.
:::

::: solution exr:fcls-lean
```lean
import Mathlib.NumberTheory.Zsqrtd.Basic
import Mathlib.RingTheory.PrincipalIdealDomain

/-- Every element of the ideal `(2, 1 + √-5)` has an even sum of coordinates. -/
lemma even_of_mem (z : ℤ√(-5)) (hz : z ∈ Ideal.span {(2 : ℤ√(-5)), ⟨1, 1⟩}) :
    Even (z.re + z.im) := by
  rcases Ideal.mem_span_pair.mp hz with ⟨a, b, rfl⟩
  refine ⟨a.re + a.im + b.re - 2 * b.im, ?_⟩
  simp
  ring

example : ¬ (Ideal.span {(2 : ℤ√(-5)), ⟨1, 1⟩}).IsPrincipal := by
  rintro ⟨g, hg⟩
  have hgI : g ∈ Ideal.span {(2 : ℤ√(-5)), ⟨1, 1⟩} := by
    rw [hg]; exact Submodule.mem_span_singleton_self g
  have h2 : (2 : ℤ√(-5)) ∈ Submodule.span (ℤ√(-5)) {g} := by
    rw [← hg]; exact Ideal.subset_span (by simp)
  have h1 : (⟨1, 1⟩ : ℤ√(-5)) ∈ Submodule.span (ℤ√(-5)) {g} := by
    rw [← hg]; exact Ideal.subset_span (by simp)
  obtain ⟨u, hu⟩ := Submodule.mem_span_singleton.mp h2
  obtain ⟨v, hv⟩ := Submodule.mem_span_singleton.mp h1
  -- the norms: N(u) N(g) = 4 and N(v) N(g) = 6
  have n2 := congrArg Zsqrtd.norm hu
  have n1 := congrArg Zsqrtd.norm hv
  simp only [smul_eq_mul, Zsqrtd.norm_mul] at n2 n1
  have e2 : Zsqrtd.norm (2 : ℤ√(-5)) = 4 := rfl
  have e1 : Zsqrtd.norm (⟨1, 1⟩ : ℤ√(-5)) = 6 := rfl
  rw [e2] at n2
  rw [e1] at n1
  have hn : ∀ z : ℤ√(-5), Zsqrtd.norm z = z.re ^ 2 + 5 * z.im ^ 2 := by
    intro z; simp [Zsqrtd.norm_def]; ring
  rw [hn, hn] at n2 n1
  have hev := even_of_mem g hgI
  obtain ⟨k, hk⟩ := hev
  -- the norm of g divides 2, so it is 1 or 2
  have hg1 : g.re ^ 2 + 5 * g.im ^ 2 ∣ 2 := by
    have a : g.re ^ 2 + 5 * g.im ^ 2 ∣ 4 := ⟨u.re ^ 2 + 5 * u.im ^ 2, by linarith⟩
    have b : g.re ^ 2 + 5 * g.im ^ 2 ∣ 6 := ⟨v.re ^ 2 + 5 * v.im ^ 2, by linarith⟩
    have := dvd_sub b a
    norm_num at this
    exact this
  have hpos : 0 ≤ g.re ^ 2 + 5 * g.im ^ 2 := by positivity
  have hle := Int.le_of_dvd (by norm_num) hg1
  have him : g.im = 0 := by nlinarith [sq_nonneg g.re, sq_nonneg g.im]
  rw [him] at hg1 hle hk
  have hre : g.re ^ 2 ≤ 2 := by simpa using hle
  have : g.re = 1 ∨ g.re = -1 ∨ g.re = 0 := by
    have : -1 ≤ g.re ∧ g.re ≤ 1 := by constructor <;> nlinarith
    omega
  rcases this with h | h | h <;> simp [h] at hg1 hk <;> omega
```

Bổ đề nói rằng $x + y$ là số chẵn với mọi $x + y\sqrt{-5}$ trong iđêan. Nếu $g$ sinh ra iđêan, thì $\operatorname{N}(g)$ chia hết các chuẩn $4$ và $6$ của hai phần tử sinh, nên nó chia hết $2$. Từ $x^2 + 5y^2 \leq 2$ ta được $y = 0$ và $\lvert x\rvert \leq 1$. Khi đó $x + y$ chẵn cho $x = 0$, và $0$ không chia hết $2$.
:::
