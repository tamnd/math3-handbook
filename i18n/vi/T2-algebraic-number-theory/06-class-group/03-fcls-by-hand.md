---
title: "Tính nhóm lớp bằng tay"
source: content/T2-algebraic-number-theory/06-class-group/03-fcls-by-hand.md
source_hash: "2ee0871d"
translator: agent
reviewed_by: ""
---


Các iđêan có chuẩn nhiều nhất là $M_K$ đại diện cho mọi lớp. Ta cần ít iđêan hơn thế, vì mỗi iđêan trong số đó là một tích các iđêan nguyên tố, và các iđêan nguyên tố đã mang đủ thông tin. Trong mục này, ta tính bảy nhóm lớp bằng giấy và bút.

## Phần tử sinh và quan hệ

::: proposition prop:fcls-generators (Các phần tử sinh của nhóm lớp) {lean="none: các phần tử sinh và các quan hệ của nhóm lớp từ các nguyên tố có chuẩn nhỏ cần sự phân tích các iđêan nhỏ và một phép rút gọn dàn các quan hệ, mà Mathlib không có"}
Cho $\mathfrak{p}_1, \dots, \mathfrak{p}_k$ là các iđêan nguyên tố của $K$ có chuẩn nhiều nhất là $M_K$.

1. Các lớp $[\mathfrak{p}_1], \dots, [\mathfrak{p}_k]$ sinh ra $\operatorname{Cl}(K)$.
2. Với các số nguyên $e_1, \dots, e_k$, ta có $[\mathfrak{p}_1]^{e_1}\cdots[\mathfrak{p}_k]^{e_k} = 1$ khi và chỉ khi $\mathfrak{p}_1^{e_1}\cdots\mathfrak{p}_k^{e_k} = (\alpha)$ với một $\alpha \in K^\times$ nào đó.
:::

@exr:fcls-generators yêu cầu chứng minh điều này. Điều kiện đặt lên chuẩn của iđêan nguyên tố, không phải lên số nguyên tố nằm dưới nó. Nếu $p \leq M_K$ nhưng iđêan nguyên tố $\mathfrak{p}$ trên $p$ có chuẩn $p^f > M_K$, thì ta có thể bỏ $\mathfrak{p}$ ra ngoài. @fig:fcls-bound cho thấy các iđêan nguyên tố còn lại với bảy trường của mục này.

::: figure fig:fcls-bound {fig=t2-fcls-bound width=0.8}
Các iđêan nguyên tố có chuẩn nhiều nhất là $M_K$ của bảy trường. Vạch đứng trong mỗi hàng là cận $M_K$, và mỗi chấm là một iđêan nguyên tố đặt tại vị trí của chuẩn của nó. Hai chấm nằm trên nhau là hai iđêan nguyên tố liên hợp. Với $\mathbb{Q}(\zeta_7)$, không iđêan nguyên tố nào nằm dưới cận.
:::

Vậy việc tính một nhóm lớp gồm hai nửa.

- **Nửa trên.** Phân tích $p\mathcal{O}_K$ với các số nguyên tố $p \leq M_K$ bằng @thm:ramk-kummer-dedekind, và liệt kê các iđêan nguyên tố có chuẩn nhiều nhất là $M_K$. Sau đó tìm các phần tử mà chuẩn chỉ có các thừa số nguyên tố nhỏ. Mỗi phần tử như vậy cho một quan hệ. Các quan hệ chặn nhóm từ phía trên.
- **Nửa dưới.** Chứng tỏ rằng một số tích của các iđêan nguyên tố không phải là iđêan chính. Nếu $\mathfrak{a} = (\alpha)$, thì $\operatorname{N}(\alpha) = \pm\operatorname{N}\mathfrak{a}$ (@prop:idfn-norm-principal). Vậy $\mathfrak{a}$ không phải là iđêan chính khi phương trình chuẩn này không có nghiệm trong $\mathcal{O}_K$.

Cả hai nửa đều cần. Riêng nửa thứ nhất không bao giờ chứng tỏ được rằng một nhóm là không tầm thường.

## Các trường bậc hai ảo

@ex:fcls-minus-5 đã xét trường $\mathbb{Q}(\sqrt{-5})$: một iđêan nguyên tố, quan hệ $\mathfrak{p}_2^2 = (2)$, và phương trình $a^2 + 5b^2 = 2$ không có nghiệm. Trường tiếp theo có các phần tử với tọa độ nửa nguyên.

::: example ex:fcls-minus-23 (Trường $\mathbb{Q}(\sqrt{-23})$ có số lớp $3$)
Cho $\omega = \frac12(1 + \sqrt{-23})$, nên $\mathcal{O}_K = \mathbb{Z}[\omega]$ và $\omega^2 - \omega + 6 = 0$. Chuẩn là $\operatorname{N}(x + y\omega) = x^2 + xy + 6y^2$, và $M_K = \frac2\pi\sqrt{23} = 3.053\ldots$. Đa thức $t^2 - t + 6$ là $t(t - 1)$ modulo $2$ và modulo $3$. Vậy $2$ và $3$ phân rã, và các iđêan nguyên tố có chuẩn nhiều nhất là $3$ là
$$ \mathfrak{p}_2 = (2, \omega), \quad \mathfrak{p}_2' = (2, 1 - \omega), \quad \mathfrak{p}_3 = (3, \omega), \quad \mathfrak{p}_3' = (3, 1 - \omega) . $$

*Các quan hệ.* Các tích $\mathfrak{p}_2\mathfrak{p}_2' = (2)$ và $\mathfrak{p}_3\mathfrak{p}_3' = (3)$ là iđêan chính. Số $\omega$ có chuẩn $6$ và nằm trong $\mathfrak{p}_2$ và trong $\mathfrak{p}_3$, nên $(\omega) = \mathfrak{p}_2\mathfrak{p}_3$. Với $c = [\mathfrak{p}_2]$, ta được $[\mathfrak{p}_2'] = [\mathfrak{p}_3] = c^{-1}$ và $[\mathfrak{p}_3'] = c$. Vậy $c$ sinh ra nhóm. Số $1 + \omega$ có chuẩn $8$. Nó không chia hết cho $2$, nên iđêan của nó không phải là bội của $\mathfrak{p}_2\mathfrak{p}_2'$, và nó là lũy thừa bậc ba của một trong hai iđêan nguyên tố đó. Vì $1 + \omega = 2 - (1 - \omega)$ nằm trong $\mathfrak{p}_2'$, ta có $(1 + \omega) = \mathfrak{p}_2'^3$. Vậy $c^3 = 1$.

*Cấp không nhỏ hơn.* Nếu $\mathfrak{p}_2 = (x + y\omega)$, thì $x^2 + xy + 6y^2 = 2$. Bốn lần phương trình này là $(2x + y)^2 + 23y^2 = 8$, nên $y = 0$ và $4x^2 = 8$, điều không thể xảy ra. Vậy $c \neq 1$, và $\operatorname{Cl}(K)$ là nhóm cyclic cấp $3$.
:::

Phương trình $x^2 + xy + 6y^2 = 2$ bao gồm mọi số nguyên của trường, kể cả những số có tọa độ nửa nguyên. Phương trình $a^2 + 23b^2 = 2$ chỉ bao gồm $\mathbb{Z}[\sqrt{-23}]$, và nó không chứng minh được gì về $\mathcal{O}_K$. Ba lớp này còn có một ý nghĩa hình học mà @fig:fcls-minus-23 cho thấy.

::: figure fig:fcls-minus-23 {fig=t2-fcls-minus-23 width=0.9}
Ba lớp của $\mathbb{Q}(\sqrt{-23})$ như các hình dạng của dàn: các iđêan $\mathcal{O}_K$, $\mathfrak{p}_2$ và $\mathfrak{p}_2'$ trong mặt phẳng phức, vẽ với các ô có cùng diện tích. Hai iđêan của một lớp có cùng hình dạng, sai khác một phép quay và một phép đổi tỉ lệ. Các hình dạng của $\mathfrak{p}_2$ và $\mathfrak{p}_2'$ là ảnh đối xứng gương của nhau.
:::

Phép nhân với một số $\lambda$ quay và kéo giãn mặt phẳng. Vậy các iđêan của một lớp là các dàn có cùng một hình dạng, và có ba hình dạng.

::: example ex:fcls-minus-14 (Trường $\mathbb{Q}(\sqrt{-14})$ có nhóm lớp cyclic cấp $4$)
Ở đây $\mathcal{O}_K = \mathbb{Z}[\sqrt{-14}]$, $d_K = -56$ và $M_K = 4.764\ldots$. Số nguyên tố $2$ phân nhánh, $(2) = \mathfrak{p}_2^2$ với $\mathfrak{p}_2 = (2, \sqrt{-14})$. Số nguyên tố $3$ phân rã, vì $-14 \equiv 1 \pmod 3$, thành $\mathfrak{p}_3 = (3, 1 + \sqrt{-14})$ và $\mathfrak{p}_3' = (3, 1 - \sqrt{-14})$. Không có iđêan nguyên tố nào khác có chuẩn nhiều nhất là $4$.

*Các quan hệ.* Số $2 + \sqrt{-14}$ có chuẩn $18 = 2 \cdot 3^2$. Nó không chia hết cho $3$, và $2 + \sqrt{-14} = 3 - (1 - \sqrt{-14})$ nằm trong $\mathfrak{p}_3'$. Vậy $(2 + \sqrt{-14}) = \mathfrak{p}_2\mathfrak{p}_3'^2$. Với $c = [\mathfrak{p}_3]$, điều này cho $[\mathfrak{p}_2] = c^2$. Vậy $c$ sinh ra nhóm, và $c^4 = [\mathfrak{p}_2]^2 = 1$.

*Cấp không nhỏ hơn.* Phương trình $x^2 + 14y^2 = 2$ không có nghiệm, nên $\mathfrak{p}_2$ không phải là iđêan chính và $c^2 \neq 1$. Một ước của $4$ không chia hết $2$ là $4$. Vậy $\operatorname{Cl}(K)$ là nhóm cyclic cấp $4$.
:::

Lũy thừa bậc bốn của $\mathfrak{p}_3$ có phần tử sinh $5 + 2\sqrt{-14}$ có chuẩn $81$ (@exr:idfn-minus-14). Trong @fig:fcls-minus-14, các lũy thừa của $\mathfrak{p}_3$ đi vòng quanh một chu trình.

::: figure fig:fcls-minus-14 {fig=t2-fcls-minus-14 width=0.65}
Nhóm lớp của $\mathbb{Q}(\sqrt{-14})$ như một chu trình có độ dài $4$. Mỗi mũi tên là một phép nhân với $c = [\mathfrak{p}_3]$. Bên cạnh mỗi lớp là các lũy thừa của $\mathfrak{p}_3$ và các iđêan nguyên tố nhỏ nằm trong lớp đó, với $\mathfrak{p}_5 = (5, 1 + \sqrt{-14})$.
:::

::: example ex:fcls-minus-30 (Nhóm lớp của $\mathbb{Q}(\sqrt{-30})$ là $\mathbb{Z}/2 \times \mathbb{Z}/2$)
Ở đây $\mathcal{O}_K = \mathbb{Z}[\sqrt{-30}]$, $d_K = -120$ và $M_K = 6.973\ldots$. Các số nguyên tố $2$, $3$ và $5$ chia hết $d_K$, nên chúng phân nhánh, và các iđêan nguyên tố có chuẩn nhiều nhất là $6$ là $\mathfrak{p}_2$, $\mathfrak{p}_3$ và $\mathfrak{p}_5$ với $\mathfrak{p}_p = (p, \sqrt{-30})$.

*Các quan hệ.* Các bình phương là $(2)$, $(3)$ và $(5)$. Số $\sqrt{-30}$ có chuẩn $30$ và nằm trong cả ba iđêan nguyên tố, nên $(\sqrt{-30}) = \mathfrak{p}_2\mathfrak{p}_3\mathfrak{p}_5$. Vậy $[\mathfrak{p}_5] = [\mathfrak{p}_2][\mathfrak{p}_3]$, và nhóm gồm $1$, $[\mathfrak{p}_2]$, $[\mathfrak{p}_3]$ và $[\mathfrak{p}_2\mathfrak{p}_3]$.

*Cấp không nhỏ hơn.* Dạng $x^2 + 30y^2$ chỉ nhận các số chính phương $0, 1, 4, 9, 16, 25$ làm các giá trị nhỏ hơn $30$. Vậy nó không nhận các giá trị $2$, $3$ và $6$, và các iđêan $\mathfrak{p}_2$, $\mathfrak{p}_3$ và $\mathfrak{p}_2\mathfrak{p}_3$ không phải là iđêan chính. Bốn lớp này khác nhau, và mỗi lớp có bình phương bằng $1$.
:::

Vậy $\mathbb{Q}(\sqrt{-14})$ và $\mathbb{Q}(\sqrt{-30})$ có cùng số lớp nhưng có các nhóm lớp khác nhau.

## Một trường bậc hai thực

Trong một trường thực, phương trình chuẩn $x^2 - dy^2 = m$ khó hơn, vì vế trái của nó nhận cả các giá trị dương và âm khi $x$ và $y$ lớn. Một cận cho các biến không còn có sẵn nữa. Thường thì một đồng dư giúp được.

::: example ex:fcls-sqrt-10 (Trường $\mathbb{Q}(\sqrt{10})$ có số lớp $2$)
Ở đây $\mathcal{O}_K = \mathbb{Z}[\sqrt{10}]$, $d_K = 40$ và $M_K = \frac12\sqrt{40} = 3.162\ldots$. Số nguyên tố $2$ phân nhánh, với $\mathfrak{p}_2 = (2, \sqrt{10})$. Số nguyên tố $3$ phân rã thành $\mathfrak{p}_3 = (3, 1 + \sqrt{10})$ và $\mathfrak{p}_3' = (3, 1 - \sqrt{10})$.

*Các quan hệ.* Ta có $\mathfrak{p}_2^2 = (2)$ và $\mathfrak{p}_3\mathfrak{p}_3' = (3)$. Số $4 + \sqrt{10} = 3 + (1 + \sqrt{10})$ có chuẩn $6$ và nằm trong $\mathfrak{p}_2$ và trong $\mathfrak{p}_3$, nên $(4 + \sqrt{10}) = \mathfrak{p}_2\mathfrak{p}_3$. Mọi lớp là $1$ hoặc $[\mathfrak{p}_2]$, và $[\mathfrak{p}_2]^2 = 1$.

*Cấp không nhỏ hơn.* Một phần tử sinh $x + y\sqrt{10}$ của $\mathfrak{p}_2$ thỏa mãn $x^2 - 10y^2 = \pm2$. Dấu là tùy ý, vì chuẩn của một iđêan là dương còn chuẩn của một phần tử sinh thì không nhất thiết dương. Modulo $5$, điều này cho $x^2 \equiv \pm2$. Nhưng các số chính phương modulo $5$ là $0$, $1$ và $4$. Vậy $\mathfrak{p}_2$ không phải là iđêan chính, và $h_K = 2$.
:::

## Hai trường bậc cao hơn

::: example ex:fcls-cbrt-7 (Trường $\mathbb{Q}(\sqrt[3]{7})$ có số lớp $3$)
Cho $\theta = \sqrt[3]{7}$. Vì $7 \not\equiv 1, 8 \pmod 9$, vành các số nguyên là $\mathbb{Z}[\theta]$ với $d_K = -27 \cdot 49 = -1323$ (@prop:nrmd-pure-cubic). Vậy
$$ M_K = \frac4\pi \cdot \frac{6}{27}\sqrt{1323} = 10.29\ldots . $$
Ta phân tích $x^3 - 7$ modulo $2$, $3$, $5$ và $7$, như trong @exr:ramk-cbrt7:

- $(2) = \mathfrak{p}_2\mathfrak{p}_4$ với $\mathfrak{p}_2 = (2, \theta + 1)$ có chuẩn $2$ và $\mathfrak{p}_4 = (2, \theta^2 + \theta + 1)$ có chuẩn $4$;
- $(3) = \mathfrak{p}_3^3$ với $\mathfrak{p}_3 = (3, \theta - 1)$ có chuẩn $3$;
- $(5) = \mathfrak{p}_5\mathfrak{p}_{25}$ với $\mathfrak{p}_5 = (5, \theta - 3)$ có chuẩn $5$ và một iđêan nguyên tố $\mathfrak{p}_{25}$ có chuẩn $25$;
- $(7) = (\theta)^3$, trong đó $(\theta)$ có chuẩn $7$.

Chuẩn của $\mathfrak{p}_{25}$ lớn hơn cận, nên ta bỏ nó ra ngoài. Iđêan nguyên tố $(\theta)$ là iđêan chính. Các phần tử sinh là các lớp của $\mathfrak{p}_2$, $\mathfrak{p}_3$, $\mathfrak{p}_4$ và $\mathfrak{p}_5$.

*Các quan hệ.* Chuẩn của $a + b\theta + c\theta^2$ là
$$ \operatorname{N}(a + b\theta + c\theta^2) = a^3 + 7b^3 + 49c^3 - 21abc . $$ {#eq:fcls-norm-cbrt-7}
Vậy các số $-1 + \theta$, $1 + \theta$ và $2 + \theta$ có chuẩn $6$, $8$ và $15$.

- $(-1 + \theta) = \mathfrak{p}_2\mathfrak{p}_3$, vì đó là các iđêan nguyên tố duy nhất có chuẩn $2$ và $3$.
- $(1 + \theta) = \mathfrak{p}_2^3$. Thật vậy, $1 + \theta$ nằm trong $\mathfrak{p}_2$. Nếu nó cũng nằm trong $\mathfrak{p}_4$, thì nó là một bội của $2$, và nó không phải như vậy. Vậy $\mathfrak{p}_2$ là thừa số nguyên tố duy nhất.
- $(2 + \theta) = \mathfrak{p}_3\mathfrak{p}_5$, vì đó là các iđêan nguyên tố duy nhất có chuẩn $3$ và $5$.

Với $c = [\mathfrak{p}_2]$, ta được $c^3 = 1$ và $[\mathfrak{p}_3] = c^{-1}$, rồi $[\mathfrak{p}_4] = c^{-1}$ từ $(2)$, và $[\mathfrak{p}_5] = [\mathfrak{p}_3]^{-1} = c$. Vậy $c$ sinh ra nhóm.

*Cấp không nhỏ hơn.* Theo @eq:fcls-norm-cbrt-7, chuẩn của một phần tử đồng dư với $a^3$ modulo $7$. Các lập phương modulo $7$ là $0$, $1$ và $-1$. Vậy không phần tử nào có chuẩn $2$ hoặc $-2$, và $\mathfrak{p}_2$ không phải là iđêan chính. Vậy $\operatorname{Cl}(K)$ là nhóm cyclic cấp $3$ (@fig:fcls-cubic).
:::

::: figure fig:fcls-cubic {fig=t2-fcls-cubic width=0.8}
Các iđêan nguyên tố trên $2$, $3$, $5$ và $7$ trong $\mathbb{Q}(\sqrt[3]{7})$, xếp theo các lớp $1$, $c$ và $c^2$ của chúng. Mỗi hàng là một số nguyên tố, và tích của hàng, tính cả bội, là $1$ trong nhóm lớp. Lớp của iđêan nguyên tố có chuẩn $25$ suy ra từ hàng của nó, dù chuẩn của nó lớn hơn cận.
:::

::: example ex:fcls-zeta-7 (Trường $\mathbb{Q}(\zeta_7)$ có số lớp $1$)
Bậc là $6$, có ba cặp phép nhúng phức, và $\lvert d_K \rvert = 7^5 = 16807$ (@ex:nrmd-cyclotomic). Vậy $M_K = (\frac4\pi)^3\frac{720}{46656}\sqrt{16807} = 4.129\ldots$. Cho $\mathfrak{p}$ là một iđêan nguyên tố trên $p \neq 7$ có bậc thặng dư $f$. Đa thức $x^7 - 1$ không có nghiệm kép modulo $p$, nên $\zeta_7$ vẫn có cấp $7$ trong trường $\mathcal{O}_K/\mathfrak{p}$ có $p^f$ phần tử. Do đó $7$ chia hết $p^f - 1$, và $f$ là một bội của $3$ với $p = 2$ và của $6$ với $p = 3$. Vậy các iđêan nguyên tố trên $2$ có chuẩn ít nhất là $8$, và các iđêan nguyên tố trên $3$ có chuẩn ít nhất là $3^6 = 729$. (@thm:ramk-cyclotomic nói nhiều hơn: $f$ là cấp của $p$ modulo $7$.) Không iđêan nguyên tố nào của $K$ có chuẩn nhiều nhất là $4$. Nhóm lớp được sinh bởi tập rỗng, và $h_K = 1$.
:::

Bảng tiếp theo tập hợp bảy trường. Cột cuối cho phương trình hoặc đồng dư chứng tỏ rằng nhóm không nhỏ hơn.

| Trường | $M_K$ | Các quan hệ ngoài $p\mathcal{O}_K$ | Nhóm | Vì sao không nhỏ hơn |
| --- | --- | --- | --- | --- |
| $\mathbb{Q}(\sqrt{-5})$ | $2.847$ | không có | $\mathbb{Z}/2$ | $a^2 + 5b^2 \neq 2$ |
| $\mathbb{Q}(\sqrt{-23})$ | $3.053$ | $\omega$, $1 + \omega$ | $\mathbb{Z}/3$ | $x^2 + xy + 6y^2 \neq 2$ |
| $\mathbb{Q}(\sqrt{10})$ | $3.162$ | $4 + \sqrt{10}$ | $\mathbb{Z}/2$ | $x^2 \not\equiv \pm2 \pmod 5$ |
| $\mathbb{Q}(\sqrt{-14})$ | $4.764$ | $2 + \sqrt{-14}$ | $\mathbb{Z}/4$ | $x^2 + 14y^2 \neq 2$ |
| $\mathbb{Q}(\sqrt{-30})$ | $6.973$ | $\sqrt{-30}$ | $\mathbb{Z}/2 \times \mathbb{Z}/2$ | $x^2 + 30y^2 \neq 2, 3, 6$ |
| $\mathbb{Q}(\sqrt[3]{7})$ | $10.291$ | $-1 + \theta$, $1 + \theta$, $2 + \theta$ | $\mathbb{Z}/3$ | $a^3 \not\equiv \pm2 \pmod 7$ |
| $\mathbb{Q}(\zeta_7)$ | $4.129$ | không có | tầm thường | không có gì phải chứng tỏ |

::: check chk:fcls-by-hand
1. Trong $\mathbb{Q}(\sqrt{-23})$, iđêan nguyên tố nào trong hai iđêan $\mathfrak{p}_2$ và $\mathfrak{p}_2'$ chứa $\omega + 2$? Tìm phân tích của $(2 + \omega)$, và kiểm tra nó với các lớp.
2. Trong $\mathbb{Q}(\sqrt{10})$, số $1 + \sqrt{10}$ có chuẩn $-9$. Phân tích iđêan của nó.
3. Trong $\mathbb{Q}(\sqrt[3]{7})$, tìm lớp của iđêan nguyên tố có chuẩn $25$ trên $5$.
:::
