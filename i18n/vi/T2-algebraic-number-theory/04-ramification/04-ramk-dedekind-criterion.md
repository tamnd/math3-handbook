---
title: "Khi chỉ số chia hết cho p"
source: content/T2-algebraic-number-theory/04-ramification/04-ramk-dedekind-criterion.md
source_hash: "ea34d400"
translator: agent
reviewed_by: ""
---

Trước khi dùng @thm:ramk-kummer-dedekind ta phải biết chỉ số của $a$. Để tính chỉ số, ta đã cần phép tìm kiếm của Chương 2, trên nhiều ứng viên. Dedekind phát hiện rằng chính đa thức $f(x)$ trả lời câu hỏi, bằng một phép chia. Trong mục này ta chứng minh phép thử của ông, và gặp một trường mà phép thử thất bại với mọi phần tử sinh.

## Tiêu chuẩn Dedekind

Ta giữ các ký hiệu: $f(x)$ là đa thức tối tiểu của $a \in \mathcal{O}_K$, $K = \mathbb{Q}(a)$, và
$$ f(x) = h_1(x)^{e_1} \cdots h_r(x)^{e_r} + p\,u(x) , $$ {#eq:ramk-criterion-setup}
trong đó các $h_i(x)$ là monic với hệ số nguyên và các rút gọn $\bar h_i(x)$ của chúng bất khả quy và khác nhau.

::: theorem thm:ramk-criterion (Tiêu chuẩn Dedekind) {lean="none: Mathlib không có tiêu chuẩn Dedekind ở dạng này, và chứng minh là một phép tính dài với các đa thức trên trường có p phần tử"}
Số nguyên tố $p$ chia hết chỉ số $[\mathcal{O}_K : \mathbb{Z}[a]]$ khi và chỉ khi với một $i$ nào đó, cả $e_i \geq 2$ lẫn $\bar h_i(x)$ chia hết $\bar u(x)$ trong $\mathbb{F}_p[x]$ đều đúng.
:::

Vậy **tiêu chuẩn Dedekind** chỉ nhìn vào các nhân tử lặp lại. Nếu $\bar f(x)$ không có nhân tử nào như thế thì $p$ không chia hết chỉ số. Định lý cũng cho thấy câu trả lời không phụ thuộc vào cách chọn các đa thức nâng $h_i(x)$.

::: proof
Cho $R = \mathbb{Z}[a]$ và $P(x) = h_1(x)^{e_1} \cdots h_r(x)^{e_r}$, sao cho $P(a) = -p\,u(a)$.

*Điều kiện là đủ.* Cho $e_1 \geq 2$ và cho $\bar h_1(x)$ chia hết $\bar u(x)$. Đặt $Q(x) = P(x)/h_1(x)$ và $z = Q(a)/p$. Đa thức $Q(x)$ là monic có bậc nhỏ hơn $n$. Vậy trong cơ sở $1, a, \dots, a^{n-1}$ số $z$ có tọa độ $1/p$, và $z \notin R$. Ta chứng tỏ rằng $z$ là một số nguyên của $K$. Cho $M = pR + h_1(a)R$. Khi đó
$$ z \cdot p = Q(a) \in M , \qquad z \cdot h_1(a) = P(a)/p = -u(a) \in M . $$
Điều thứ nhất đúng vì $e_1 \geq 2$, nên $h_1(x)$ chia hết $Q(x)$. Điều thứ hai đúng vì $u(x)$ là $h_1(x)$ nhân với một đa thức, sai khác một đa thức trong $p\mathbb{Z}[x]$. Vậy $zM \subseteq M$. Nhóm $M$ hữu hạn sinh và khác $0$, và nó nằm trong một trường. Vậy nó là một môđun trung thành trên $\mathbb{Z}[z]$, và $z$ nguyên trên $\mathbb{Z}$ (A7, @thm:intx-integral-criteria). Bây giờ $z \in \mathcal{O}_K$, $z \notin R$ và $pz \in R$. Nhóm $\mathcal{O}_K/R$ có một phần tử cấp $p$, nên $p$ chia hết cấp của nó.

*Điều kiện là cần.* Giả sử $p$ chia hết chỉ số, nhưng với mọi $i$ hoặc $e_i = 1$ hoặc $\bar h_i(x)$ không chia hết $\bar u(x)$. Theo định lý Cauchy có $z \in \mathcal{O}_K$ với $z \notin R$ và $pz \in R$. Cho $\mathfrak{c} = \{s \in R : sz \in R\}$. Đây là một iđêan của $R$ chứa $p$ mà không chứa $1$. Vậy nó nằm trong một iđêan tối đại $M$ của $R$ với $p \in M$. Như trong Bước 2 của chứng minh của @thm:ramk-kummer-dedekind, áp dụng cho $R/pR \cong \mathbb{F}_p[x]/(\bar f(x))$, ta có $M = pR + h_i(a)R$ với một $i$ nào đó. Ta chứng tỏ rằng iđêan tối đại của vành địa phương $R_M$ là iđêan chính.

- Cho $e_i = 1$, và đặt $Q(x) = P(x)/h_i(x)$. Khi đó $\bar h_i(x)$ không chia hết $\bar Q(x)$, nên $Q(a) \notin M$. Từ $h_i(a)Q(a) = -p\,u(a)$ ta được $h_i(a) \in pR_M$. Vậy $p$ sinh ra iđêan tối đại.
- Cho $e_i \geq 2$. Khi đó $\bar h_i(x)$ không chia hết $\bar u(x)$, nên $u(a) \notin M$. Từ $p\,u(a) = -P(a)$ ta được $p \in h_i(a)R_M$. Vậy $h_i(a)$ sinh ra iđêan tối đại.

Trong cả hai trường hợp, một phần tử sinh ra iđêan tối đại của $R_M$. Vành $R$ là vành Noether, nên $R_M$ là một miền nguyên địa phương Noether. Theo A7, @lem:dede-powers, các iđêan khác không của nó là các lũy thừa của iđêan tối đại. Vậy số chiều của nó là $1$, và nó là một vành định giá rời rạc và đóng nguyên (A7, @thm:dede-dvr). Số $z$ nguyên trên $R_M$ và nằm trong trường các thương $K$ của nó, nên $z = w/s$ với $w \in R$ và $s \in R \setminus M$. Khi đó $sz = w \in R$, nên $s \in \mathfrak{c} \subseteq M$. Đây là một mâu thuẫn.
:::

::: example ex:ramk-criterion-pure (Các đa thức bậc ba thuần túy tại 3)
Cho $f(x) = x^3 - m$ với $m$ không có ước lập phương, $m > 1$. Modulo $3$ nó là $(x - m)^3$, vì $m^3 \equiv m$. Ở đây
$$ x^3 - m = (x - m)^3 + 3u(x) , \qquad u(x) = mx^2 - m^2x + \frac{m^3 - m}{3} , $$
và $\bar h_1(x) = x - m$ chia hết $\bar u(x)$ khi và chỉ khi $u(m) = (m^3 - m)/3$ chia hết cho $3$. Vậy $3$ chia hết chỉ số của $\sqrt[3]{m}$ khi và chỉ khi $m^3 \equiv m \pmod 9$, tức là khi $m \equiv 0, 1$ hoặc $8 \pmod 9$. Với $m = 2$, chỉ số nguyên tố cùng nhau với $3$. Với $m = 10$ thì không, và chứng minh tạo ra số nguyên còn thiếu $z = (\theta - 10)^2/3$. Nó khác số nguyên $(1 + \theta + \theta^2)/3$ của Chương 2 ở phần tử $33 - 7\theta$ của $\mathbb{Z}[\theta]$.
:::

## Một trường không có phần tử sinh tốt

Nếu $p$ chia hết chỉ số của $a$, ta có thể thử một phần tử sinh khác của trường. Với $\sqrt[3]{10}$ việc này có ích, vì $\mathcal{O}_K = \mathbb{Z}[b]$ với $b = (1 + \theta + \theta^2)/3$ (@ex:nfld-power-basis). Dedekind tìm ra một trường mà không cách nào có ích [@dedekind1878].

Cho $a$ là một nghiệm của $x^3 - x^2 - 2x - 8$ và $K = \mathbb{Q}(a)$. Theo @ex:nrmd-dedekind một cơ sở nguyên là $1, a, c$ với $c = (a^2 + a)/2$, và $d_K = -503$. Tiêu chuẩn xác nhận rằng chỉ số của $a$ là số chẵn: modulo $2$ đa thức là $x^2(x + 1)$, và
$$ x^3 - x^2 - 2x - 8 = x^2(x + 1) + 2(-x^2 - x - 4) , $$
trong đó $x$ chia hết $x^2 + x$. Vậy ta không thể phân tích $2$ bằng $a$. Ta tính trực tiếp trong $\mathcal{O}_K$.

::: proposition prop:ramk-no-power-basis (Trường bậc ba của Dedekind) {lean="none: trường bậc ba của Dedekind cần các phép tính tường minh về các số nguyên của nó và về sự phân rã của 2, mà Mathlib không có"}
Cho $K$ là trường ở trên.

1. Số nguyên tố $2$ phân rã hoàn toàn trong $K$.
2. Nếu $b \in \mathcal{O}_K$ và $K = \mathbb{Q}(b)$ thì chỉ số của $b$ là số chẵn. Vậy $K$ không có cơ sở nguyên lũy thừa.
:::

::: proof
1. Từ $a^3 = a^2 + 2a + 8$ ta được các tích
$$ a^2 = 2c - a , \qquad ac = 4 + 2c , \qquad c^2 = 6 + 2a + 3c . $$ {#eq:ramk-dedekind-table}
Modulo $2$ chúng là $a^2 = a$, $ac = 0$ và $c^2 = c$. Vậy một đồng cấu từ $\mathcal{O}_K$ tới $\mathbb{F}_2$ được cho bởi các giá trị của $a$ và $c$ trong $\mathbb{F}_2$ có tích là $0$. Các giá trị $(a, c)$ là $(0, 0)$, $(1, 0)$ và $(0, 1)$. Hạt nhân của ba đồng cấu này là ba nguyên tố khác nhau có chuẩn $2$. Vì $[K : \mathbb{Q}] = 3$, @thm:ramk-fundamental không để lại chỗ cho nguyên tố nào khác, và mọi $e_i$ và $f_i$ đều là $1$.
2. Giả sử chỉ số của $b$ là số lẻ. Theo @thm:ramk-kummer-dedekind đa thức tối tiểu của $b$ có ba nhân tử bậc $1$ khác nhau modulo $2$. Nhưng $\mathbb{F}_2[x]$ chỉ có hai đa thức monic bậc $1$, là $x$ và $x + 1$.
:::

Lập luận này nằm trong @fig:ramk-index, và không có gì trong đó là riêng của $2$.

::: figure fig:ramk-index {fig=t2-ramk-index width=0.85}
Vì sao chỉ số luôn là số chẵn. Trường có ba nguyên tố có chuẩn $2$, và một số nguyên $b$ có chỉ số lẻ sẽ gửi chúng tới ba nghiệm khác nhau trong $\mathbb{F}_2$. Chỉ có hai phần tử, nên hai nguyên tố gửi $b$ tới cùng một phần tử.
:::

Nếu một số nguyên tố $p$ phân rã hoàn toàn trong một trường bậc $n > p$ thì $p$ chia hết chỉ số của mọi số nguyên $b$ với $K = \mathbb{Q}(b)$. Hensel nghiên cứu các số nguyên tố chia hết mọi chỉ số [@hensel1894]. Theo chiều ngược lại, các số nguyên tố lớn không gây rắc rối. Các số nguyên tố $59$, $73$, $79$ và $97$ phân rã hoàn toàn trong trường của Dedekind, giống như $2$. Với chúng, chỉ số của $a$ nguyên tố cùng nhau với $p$, và $f(x)$ có ba nghiệm khác nhau. Modulo $59$ các nghiệm này là $11$, $20$ và $29$. Không số nguyên tố lẻ nào dưới $59$ phân rã hoàn toàn trong trường này.

::: check chk:ramk-criterion
1. Dùng tiêu chuẩn để chứng tỏ rằng chỉ số của một nghiệm của $x^3 - x - 1$ không chia hết cho số nguyên tố $p \neq 23$ nào, và sau đó rằng chỉ số là $1$.
2. Với $f(x) = x^2 - d$ trong đó $d \equiv 1 \pmod 4$ và $p = 2$, tìm $u(x)$ cho $h_1(x) = x - 1$, và so sánh tiêu chuẩn với các trường bậc hai.
3. Số nguyên tố $2$ có chia hết mọi chỉ số trong một trường bậc ba mà $(2) = \mathfrak{p}\mathfrak{q}$ với các chuẩn $2$ và $4$ hay không?
:::
