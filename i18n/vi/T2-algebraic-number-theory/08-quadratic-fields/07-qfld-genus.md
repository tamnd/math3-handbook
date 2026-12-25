---
title: "Lý thuyết giống"
source: content/T2-algebraic-number-theory/08-quadratic-fields/07-qfld-genus.md
source_hash: "2339ca26"
translator: agent
reviewed_by: ""
---

Một lớp các dạng nhận nhiều giá trị, và một đồng dư không thể thấy hết chúng. Mục này tìm phần của lớp mà một đồng dư thấy được. Công cụ đầu tiên là một định lý về các đường conic. Nó đã được phát biểu trong T1, nơi chỉ một chiều được chứng minh.

## Định lý Legendre

::: theorem thm:qfld-legendre (Các điều kiện của Legendre là đủ) {lean="none: định lý Legendre về các phương trình toàn phương ba biến cần một lập luận dàn của Minkowski với nhiều đồng dư, mà Mathlib không có"}
Cho $a$, $b$, $c$ là các số nguyên khác không, không có ước chính phương và đôi một nguyên tố cùng nhau, không cùng dấu cả ba. Giả sử $-bc$ là một bình phương modulo $\lvert a \rvert$, $-ca$ là một bình phương modulo $\lvert b \rvert$, và $-ab$ là một bình phương modulo $\lvert c \rvert$. Khi đó $ax^2 + by^2 + cz^2 = 0$ có một nghiệm nguyên không đồng thời bằng không.
:::

Tính cần thiết của các điều kiện là một phần của @thm:dio-legendre.

::: proof
Các điều kiện không đổi nếu ta hoán vị các hệ số hoặc đổi mọi dấu. Vậy cho $a > 0$ và $b, c < 0$. Đặt $f = ax^2 + by^2 + cz^2$.

*Một trường hợp đặc biệt.* Nếu $b = c = -1$ thì $-1$ là một bình phương modulo $a$. Vậy không số nguyên tố $q \equiv 3 \pmod 4$ nào chia hết $a$, và theo @thm:sqs-two-squares ta có $a = y^2 + z^2$. Nghiệm là $(1, y, z)$. Từ đây $bc \neq 1$.

*Các dạng tuyến tính.* Cho $p$ là một số nguyên tố chia hết $a$, và cho $k^2 \equiv -bc \pmod p$. Khi đó
$$ bf \equiv (by)^2 + bcz^2 \equiv (by - kz)(by + kz) \pmod p , $$
và $b$ khả nghịch modulo $p$. Vậy có một dạng tuyến tính $L_p(x, y, z)$ với hệ số nguyên sao cho $p \mid f(x, y, z)$ mỗi khi $p \mid L_p(x, y, z)$. Tương tự, ta tìm được $L_p$ cho các số nguyên tố chia hết $b$ hoặc $c$. Số $abc$ không có ước chính phương. Vậy nếu $p \mid L_p(x, y, z)$ với mọi $p \mid abc$ thì $abc \mid f(x, y, z)$.

*Hộp.* Xét các điểm nguyên với
$$ 0 \leq x \leq \sqrt{bc}, \qquad 0 \leq y \leq \sqrt{\lvert ca \rvert}, \qquad 0 \leq z \leq \sqrt{\lvert ab \rvert} . $$
Số các điểm này lớn hơn $\sqrt{bc}\sqrt{\lvert ca \rvert}\sqrt{\lvert ab \rvert} = abc$. Các thặng dư của các giá trị $L_p$ modulo $p$, với mọi $p \mid abc$, chỉ có $\prod p = abc$ khả năng. Vậy có hai điểm khác nhau có cùng các thặng dư. Hiệu $(x, y, z) \neq 0$ của chúng thỏa mãn $abc \mid f(x, y, z)$ và
$$ x^2 \leq bc, \qquad y^2 \leq \lvert ca \rvert, \qquad z^2 \leq \lvert ab \rvert . $$

*Độ lớn.* Số $bc > 1$ không có ước chính phương, nên $x^2 < bc$ và $f \leq ax^2 < abc$. Ở phía kia, $f \geq by^2 + cz^2 \geq -2abc$. Đẳng thức đòi hỏi $y^2 = \lvert ca \rvert$ và $z^2 = \lvert ab \rvert$. Các số này không có ước chính phương, nên $a = 1$ và $b = c = -1$, trường hợp ta đã loại. Vậy $f = 0$ hoặc $f = -abc$. Trong trường hợp thứ nhất ta xong. Trong trường hợp thứ hai ta dùng đẳng thức
$$ a(xz + by)^2 + b(yz - ax)^2 + c(z^2 + ab)^2 = (z^2 + ab)(f + abc) . $$ {#eq:qfld-legendre-identity}
Vế phải bằng $0$. Nếu $z^2 + ab \neq 0$ thì đây là một nghiệm. Nếu $z^2 = -ab$ thì số không có ước chính phương $-ab$ bằng $1$, nên $a = 1$ và $b = -1$, và $(1, 1, 0)$ là một nghiệm.
:::

## Các đặc trưng của một lớp

Cho $d = d_1 \cdots d_t$ là một biệt thức cơ bản cùng với các biệt thức nguyên tố của nó. Bổ đề tiếp theo là lý do của các đồng dư.

::: lemma lem:qfld-norm-character (Chuẩn của các phần tử) {lean="none: bổ đề được phát biểu qua các biệt thức nguyên tố, mà Mathlib không có"}
Cho $\gamma \in \mathcal{O}_K$ có chuẩn $n > 0$ nguyên tố cùng nhau với $d$. Khi đó $\chi_{d_i}(n) = 1$ với mọi $i$.
:::

::: proof
Ta có $4n = x^2 - dy^2$. Nếu $d_i = q^*$ với một số nguyên tố lẻ $q$ thì $4n \equiv x^2 \pmod q$, nên $\left(\frac nq\right) = 1$. Cho $d = 4m$. Khi đó $n = x^2 - my^2$ là lẻ. Nếu $m \equiv 3 \pmod 4$ thì $d_i = -4$, và một trong hai số $x$, $y$ là chẵn, nên $n \equiv 1 \pmod 4$. Nếu $m$ chẵn thì $x$ lẻ. Với $y$ chẵn ta được $n \equiv 1 \pmod 8$. Với $y$ lẻ ta được $n \equiv 1 - m \pmod 8$. Nếu $d_i = 8$ thì $m/2 \equiv 1 \pmod 4$ và $1 - m \equiv -1$, và $\chi_8(-1 + 8k) = 1$. Nếu $d_i = -8$ thì $m/2 \equiv -1 \pmod 4$ và $1 - m \equiv 3$, và $\chi_{-8}(3) = 1$.
:::

Mọi dạng $f$ có biệt thức $d$ đều có một giá trị dương nguyên tố cùng nhau với $d$. Thật vậy, với mỗi số nguyên tố $p \mid d$, một trong các giá trị $f(1, 0) = a$, $f(0, 1) = c$ và $f(1, 1) = a + b + c$ nguyên tố cùng nhau với $p$, vì $f$ nguyên thủy. Theo định lý phần dư Trung Hoa có $(x, y)$ với $f(x, y)$ nguyên tố cùng nhau với $d$. Ta có thể cộng các bội của $d$ vào $x$ và $y$ và nhờ đó làm cho $f(x, y) > 0$, vì tập các vectơ với $f > 0$ chứa các đĩa có độ lớn tùy ý.

Cho $C$ là một lớp hẹp, và cho $n$ là một giá trị như vậy của dạng của $C$. Ta định nghĩa
$$ \psi_i(C) = \chi_{d_i}(n), \qquad i = 1, \dots, t . $$ {#eq:qfld-genus-characters}
Theo @lem:qfld-values, các giá trị $n$ là chuẩn của các iđêan của $\mathcal{O}_K$ trong $C$. Nếu $\mathfrak{a}$ và $\mathfrak{b}$ là hai iđêan như vậy thì $\mathfrak{a}\mathfrak{b}' = (\gamma)$ với $\operatorname{N}(\gamma) = \operatorname{N}\mathfrak{a}\operatorname{N}\mathfrak{b} > 0$. Vậy $\chi_{d_i}(\operatorname{N}\mathfrak{a}) = \chi_{d_i}(\operatorname{N}\mathfrak{b})$ theo bổ đề, và $\psi_i$ được định nghĩa tốt. Nó là một đồng cấu từ $\operatorname{Cl}^+(K)$ vào $\{1, -1\}$. Tích của mọi $\psi_i(C)$ là $\chi_d(\operatorname{N}\mathfrak{a})$. Tích này bằng $1$, vì $\operatorname{N}\mathfrak{a}$ là một tích của các số nguyên tố $p$ phân rã và các bình phương của các số nguyên tố trơ.

::: definition def:qfld-genus (Giống) {lean="none: các đặc trưng giống tác động trên các lớp dạng toàn phương nhị phân, mà Mathlib không có"}
Hai lớp dạng có biệt thức $d$ thuộc cùng một giống nếu mọi $\psi_i$ có cùng giá trị trên chúng. Ta gọi **giống của một dạng** là tập các lớp thuộc cùng giống với lớp của nó. Ta gọi **giống chính** là giống của dạng chính, tức là nhóm các lớp với $\psi_i(C) = 1$ với mọi $i$. Một **lớp lưỡng nghĩa** là một lớp hẹp $C$ với $C^2 = 1$.
:::

::: theorem thm:qfld-genus (Định lý Gauss về các giống) {lean="none: chứng minh dùng các đặc trưng giống của các dạng và định lý Legendre, và Mathlib không có cả hai"}
Cho $d$ là một biệt thức cơ bản và cho $t$ là số các số nguyên tố chia hết $d$.

1. Giống chính là nhóm các bình phương $C^2$ trong $\operatorname{Cl}^+(K)$.
2. Có đúng $2^{t-1}$ lớp lưỡng nghĩa.
3. Có đúng $2^{t-1}$ giống, và mỗi giống có $h^+(d)/2^{t-1}$ lớp. Mọi vectơ dấu $(\psi_1, \dots, \psi_t)$ có tích $1$ đều xuất hiện.
:::

::: proof
*Phần 1.* Một bình phương nằm trong hạt nhân của mỗi $\psi_i$. Ngược lại, cho $\psi_i(C) = 1$ với mọi $i$. Lấy một iđêan $\mathfrak{a}$ của $\mathcal{O}_K$ trong $C$ với $n = \operatorname{N}\mathfrak{a}$ nguyên tố cùng nhau với $d$, và viết $n = n_0s^2$ với $n_0$ không có ước chính phương. Cho $K = \mathbb{Q}(\sqrt m)$ với $m$ không có ước chính phương. Ta áp dụng @thm:qfld-legendre cho
$$ X^2 - mY^2 - n_0Z^2 = 0 . $$
Các hệ số không có ước chính phương, đôi một nguyên tố cùng nhau, và không cùng dấu cả ba. Ta cần $n_0$ là một bình phương modulo $\lvert m \rvert$. Với một số nguyên tố lẻ $q \mid m$, đây là $\chi_{q^*}(n) = 1$, modulo $2$ mọi số đều là bình phương, và định lý phần dư Trung Hoa ghép các số nguyên tố lại. Ta cũng cần $m$ là một bình phương modulo $n_0$. Một số nguyên tố $p \mid n_0$ chia $\operatorname{N}\mathfrak{a}$ với một lũy thừa lẻ, nên nó không trơ. Nó không chia hết $d$, nên nó phân rã, và $m$ là một bình phương modulo $p$.

Vậy có một nghiệm. Trong nghiệm đó $Z \neq 0$, vì $m$ không phải một bình phương. Khi đó $\gamma = s(X + Y\sqrt m)/Z$ có chuẩn $n$, và $\mathfrak{b} = \gamma^{-1}\mathfrak{a}$ là một iđêan trong $C$ có chuẩn $1$. Trong phân tích của nó, các nguyên tố trơ và phân nhánh có số mũ $0$, và với mỗi số nguyên tố phân rã, các số mũ của $\mathfrak{p}$ và $\mathfrak{p}'$ có tổng $0$. Vậy $\mathfrak{b} = \mathfrak{c}/\mathfrak{c}'$ với một iđêan $\mathfrak{c}$. Lớp của $\mathfrak{c}'$ nghịch đảo với lớp của $\mathfrak{c}$. Do đó $C = ([\mathfrak{c}]^+)^2$.

*Phần 2.* Với $d = -3$ và $d = -4$ ta có $t = 1$ và $h(d) = 1$, nên cho $d \neq -3, -4$. Cho $\mathfrak{r}_1, \dots, \mathfrak{r}_t$ là các nguyên tố phân nhánh, với $\mathfrak{r}_i^2 = (p_i)$. Các lớp của chúng là lưỡng nghĩa. Vậy ta có một đồng cấu
$$ (\mathbb{Z}/2)^t \to \{\text{các lớp lưỡng nghĩa}\}, \qquad (e_1, \dots, e_t) \mapsto [\mathfrak{r}_1^{e_1} \cdots \mathfrak{r}_t^{e_t}]^+ . $$ {#eq:qfld-ambiguous}
Ta chứng tỏ nó là toàn ánh và hạt nhân của nó có cấp $2$.

Cho $C = [\mathfrak{a}]^+$ là lưỡng nghĩa. Vì $\mathfrak{a}'$ nằm trong $C^{-1} = C$, ta có $\mathfrak{a}' = \lambda\mathfrak{a}$ với $\operatorname{N}(\lambda) > 0$, và các chuẩn cho $\operatorname{N}(\lambda) = 1$. Đặt $\mu = 1 + \lambda$ nếu $\lambda \neq -1$, và $\mu = \sqrt d$ nếu $\lambda = -1$. Từ $\lambda\lambda' = 1$ ta được $\mu = \lambda\mu'$. Vậy $(\mu\mathfrak{a})' = \mu'\lambda\mathfrak{a} = \mu\mathfrak{a}$. Nếu $\operatorname{N}(\mu) < 0$, ta thay $\mu$ bởi $\sqrt d\,\mu$. Điều này đổi dấu của chuẩn, và iđêan vẫn là liên hợp của chính nó. Vậy $C$ chứa một iđêan $\mathfrak{b} = \mathfrak{b}'$. Trong phân tích của nó, $\mathfrak{p}$ và $\mathfrak{p}'$ có số mũ bằng nhau. Do đó $\mathfrak{b} = r\,\mathfrak{r}_1^{e_1} \cdots \mathfrak{r}_t^{e_t}$ với một số hữu tỉ $r > 0$ và $e_i \in \{0, 1\}$, và $C$ nằm trong ảnh.

Với hạt nhân, cho $\mathfrak{r}_1^{e_1} \cdots \mathfrak{r}_t^{e_t} = (\beta)$ với $\operatorname{N}(\beta) > 0$. Khi đó $(\beta') = (\beta)$, nên $\beta' = u\beta$ với một phần tử khả nghịch $u$ có chuẩn $1$. Ta có thể nhân $\beta$ với một phần tử khả nghịch $v$ có chuẩn $1$, và khi đó $u$ được nhân với $v'/v = v^{-2}$. Với $d < 0$ ta có $u = \pm 1$. Với $d > 0$ ta có $u\beta^2 = \operatorname{N}(\beta) > 0$, nên $u$ là một lũy thừa của $\eta$, và ta có thể đạt tới $u = 1$ hoặc $u = \eta$. Vậy có hai trường hợp cho $u$. Nếu $\beta$ và $\beta_1$ ứng với cùng một $u$ thì $\beta/\beta_1$ là liên hợp của chính nó, nên nó hữu tỉ. Hai tích của các nguyên tố phân nhánh khác nhau không thể sai khác một nhân tử hữu tỉ, nên $\beta$ và $\beta_1$ cho cùng một vectơ $(e_i)$. Do đó hạt nhân có nhiều nhất hai phần tử.

Nó có một phần tử thứ hai ngoài $0$. Với $d < 0$ cho $\beta = \sqrt d$, và với $d > 0$ cho $\beta = 1 + \eta'$, số này có $\beta' = \eta\beta$ và $\operatorname{N}(\beta) = 2 + \eta + \eta' > 0$. Trong cả hai trường hợp $(\beta) = (\beta')$, nên $(\beta) = r\,\mathfrak{r}_1^{e_1} \cdots \mathfrak{r}_t^{e_t}$ như trên, và $(e_i)$ nằm trong hạt nhân. Nếu mọi $e_i$ bằng $0$ thì $\beta = rv$ với một phần tử khả nghịch $v$, có chuẩn $1$ vì $\operatorname{N}(\beta) > 0$, và $\beta'/\beta = v^{-2}$. Nhưng $\beta'/\beta$ là $-1$ hoặc $\eta$, và không số nào trong hai số là bình phương của một phần tử khả nghịch có chuẩn $1$ trong $K$.

*Phần 3.* Trong một nhóm abel hữu hạn, số các phần tử với $C^2 = 1$ là chỉ số của nhóm các bình phương, vì cả hai đều ứng với ánh xạ $C \mapsto C^2$. Vậy giống chính có chỉ số $2^{t-1}$ theo các Phần 1 và 2. Các giống là các lớp kề của nó. Chúng có các vectơ dấu khác nhau với tích $1$, và có $2^{t-1}$ vectơ như vậy.
:::

## Các số nguyên tố trong một giống

::: corollary cor:qfld-genus-primes (Một đồng dư quyết định điều gì) {lean="none: chứng minh dùng định lý Gauss về các giống, mà Mathlib không có"}
Cho $p$ là một số nguyên tố không chia hết $d$. Nếu $\chi_d(p) = -1$ thì không dạng nào có biệt thức $d$ nhận giá trị $p$. Nếu $\chi_d(p) = 1$ thì $p$ là một giá trị của một dạng thuộc đúng một giống. Đó là giống với $\psi_i = \chi_{d_i}(p)$ với mọi $i$.
:::

::: proof
Nếu $p$ trơ thì không có iđêan nào có chuẩn $p$. Nếu $p$ phân rã thì $p = \operatorname{N}\mathfrak{p}$, và @lem:qfld-values cho một dạng với giá trị $p$. Với mỗi dạng như vậy, $\psi_i(C) = \chi_{d_i}(p)$ theo định nghĩa.
:::

::: corollary cor:qfld-five (Các số nguyên tố $x^2 + 5y^2$) {lean="none: chứng minh dùng định lý Gauss về các giống, mà Mathlib không có"}
Cho $p$ là một số nguyên tố không chia hết $20$. Khi đó $p = x^2 + 5y^2$ có nghiệm khi và chỉ khi $p \equiv 1$ hoặc $9 \pmod{20}$, và $p = 2x^2 + 2xy + 3y^2$ có nghiệm khi và chỉ khi $p \equiv 3$ hoặc $7 \pmod{20}$.
:::

::: proof
Ở đây $-20 = 5 \cdot (-4)$, nên $t = 2$ và có hai giống. Vì $h(-20) = 2$, mỗi giống có một lớp. Giống chính nhận các số nguyên tố với $\chi_5(p) = \chi_{-4}(p) = 1$, tức là $p \equiv \pm 1 \pmod 5$ và $p \equiv 1 \pmod 4$. Giống kia nhận các số nguyên tố với $\chi_5(p) = \chi_{-4}(p) = -1$, tức là $p \equiv \pm 2 \pmod 5$ và $p \equiv 3 \pmod 4$.
:::

Điều tương tự đúng mỗi khi mỗi giống có một lớp. Với $d = -84$ ta có $t = 3$, nên có bốn giống, và $h(-84) = 4$. Vậy mỗi dạng trong bốn dạng của @ex:qfld-group-84 có các thặng dư riêng của nó modulo $84$. Với $d = 12$, hai giống là các lớp của $x^2 - 3y^2$ và $3y^2 - x^2$. Dạng thứ nhất nhận các số nguyên tố $p \equiv 1 \pmod{12}$, và dạng thứ hai nhận các số nguyên tố $p \equiv 11 \pmod{12}$.

::: example ex:qfld-genus-56 (Hai giống, mỗi giống hai lớp)
Cho $d = -56 = (-7) \cdot 8$. Nhóm là cyclic cấp $4$, sinh bởi lớp $C$ của $[3, 2, 5]$. Các bình phương là $1$ và $C^2$. Vậy giống chính gồm $[1, 0, 14]$ và $[2, 0, 7]$, và giống kia gồm $[3, 2, 5]$ và $[3, -2, 5]$. Giá trị $3$ cho $\psi_1(C) = \left(\frac 37\right) = -1$ và $\psi_2(C) = \chi_8(3) = -1$, đúng như phải thế. @fig:qfld-genus vẽ nhóm này.
:::

::: figure fig:qfld-genus {fig=t2-qfld-genus width=0.9}
Nhóm lớp với $d = -56$ trong hai giống của nó. Dưới mỗi giống là các thặng dư modulo $56$ của các số nguyên tố mà các dạng của nó nhận. Một mũi tên là phép nhân với lớp của $[3, 2, 5]$.
:::

::: check chk:qfld-genus
1. Có bao nhiêu giống với $d = -104$ và với $d = -420$? Với $d = -104$, mỗi giống có bao nhiêu lớp?
2. Những thặng dư nào modulo $84$ là thặng dư của các số nguyên tố $p = x^2 + 21y^2$ không chia hết $84$?
3. Dùng @thm:qfld-legendre để quyết định $3x^2 + 5y^2 = 7z^2$ và $5x^2 + 7y^2 = 3z^2$ có nghiệm khác không hay không.
:::
