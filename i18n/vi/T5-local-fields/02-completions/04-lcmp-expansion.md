---
title: "Khai triển theo một phần tử đơn trị hóa"
source: content/T5-local-fields/02-completions/04-lcmp-expansion.md
source_hash: "74279921"
translator: agent
reviewed_by: ""
---

## Các chữ số

Cho $K$ có định giá rời rạc với phần tử đơn trị hóa $\pi$. Một *hệ đại diện* là một tập $S \subseteq \mathcal{O}_K$ chứa đúng một phần tử của mỗi lớp thặng dư trong $k = \mathcal{O}_K/\mathfrak{m}_K$. Ta luôn lấy $0 \in S$. Với $\mathbb{Q}_p$, lựa chọn thông thường là $S = \{0, 1, \ldots, p - 1\}$. Các chữ số $-2, -1, 0, 1, 2$ với $p = 5$ cũng được phép.

::: theorem thm:lcmp-expansion (Khai triển theo một phần tử đơn trị hóa) {lean="none: Mathlib không có khai triển theo phần tử đơn trị hóa cho một trường đầy đủ với định giá rời rạc"}
Cho $K$ đầy đủ với định giá rời rạc, cho $\pi$ là một phần tử đơn trị hóa, và cho $S$ là một hệ đại diện với $0 \in S$.

1. Với mỗi $m \in \mathbb{Z}$ và mọi $s_i \in S$, chuỗi $\sum_{i \geq m} s_i\pi^i$ hội tụ trong $K$.
2. Mỗi $x \in K^\times$ là tổng của đúng một chuỗi như vậy với $s_m \neq 0$, và khi đó $m = v_K(x)$.
3. Cho $x, y \in \mathcal{O}_K$ có các chữ số $s_i$ và $s_i'$ với $i \geq 0$, và cho $n \geq 0$. Khi đó $x \equiv y \pmod{\pi^n}$ khi và chỉ khi $s_i = s_i'$ với mọi $i < n$.
:::

::: proof
Kế hoạch: một lớp thặng dư cho chữ số đầu tiên, và phép chia cho $\pi$ cho bài toán tiếp theo cùng loại. Để chứng minh tính duy nhất, ta xét vị trí đầu tiên mà tại đó hai khai triển khác nhau.

1. Ta có $\lvert s_i\pi^i \rvert \leq \lvert \pi \rvert^i \to 0$, nên chuỗi hội tụ theo @prop:lcmp-series.

*Sự tồn tại trong phần 2.* Lấy $x \in \mathcal{O}_K$ và đặt $x_0 = x$. Giả sử $x_n \in \mathcal{O}_K$ đã cho. Gọi $s_n \in S$ là đại diện của lớp của $x_n$. Khi đó $x_n - s_n \in \mathfrak{m}_K = \pi\mathcal{O}_K$, và ta đặt
$$ x_{n + 1} = \frac{x_n - s_n}{\pi} \in \mathcal{O}_K . $$ {#eq:lcmp-digit-step}
Bằng quy nạp theo $n$,
$$ x = s_0 + s_1\pi + \cdots + s_{n - 1}\pi^{n - 1} + \pi^nx_n . $$ {#eq:lcmp-digits}
Vì $\pi^nx_n \to 0$, chuỗi $\sum s_i\pi^i$ có tổng $x$. Với $x \in K^\times$, đặt $m = v_K(x)$. Khi đó $x\pi^{-m}$ khả nghịch, nên chữ số $s_0$ của nó khác 0. Ta nhân khai triển của nó với $\pi^m$.

*Phần 3.* Nếu $n$ chữ số đầu trùng nhau thì $x - y$ là một tổng của các số hạng chia hết cho $\pi^n$, nên $x - y \in \pi^n\mathcal{O}_K$. Bây giờ giả sử các chữ số khác nhau, và vị trí đầu tiên mà chúng khác nhau là $j < n$. Khi đó $x - y = (s_j - s_j')\pi^j + \pi^{j + 1}z$ với $z \in \mathcal{O}_K$. Các chữ số $s_j$ và $s_j'$ đại diện cho hai lớp khác nhau, nên $s_j - s_j'$ khả nghịch. Do đó $\lvert x - y \rvert = \lvert \pi \rvert^j > \lvert \pi \rvert^n$.

*Tính duy nhất trong phần 2.* Giả sử $\sum_{i \geq m} s_i\pi^i$ với $s_m \neq 0$ có tổng $x$. Chữ số $s_m$ khả nghịch, vì nó không đại diện cho lớp 0, lớp có đại diện là 0. Mọi số hạng sau đều nhỏ hơn, nên $\lvert x \rvert = \lvert \pi \rvert^m$ theo @prop:lcmp-series, và $m = v_K(x)$. Nếu hai chuỗi như vậy có cùng tổng $x$, ta nhân cả hai với $\pi^{-m}$. Áp dụng phần 3 với mọi $n$, ta thấy mọi chữ số trùng nhau.
:::

Chuỗi $\sum_{i \geq m} s_i\pi^i$ là **khai triển theo phần tử đơn trị hóa** $\pi$ của $x$, với các chữ số $s_i \in S$. Với $\mathbb{Q}_p$ và $\pi = p$, đó là [[p-adic-expansion|khai triển $p$-adic]] của T2.

Tính đầy đủ chỉ được dùng ở một chỗ, trong phần 1. Nếu $K$ không đầy đủ thì mỗi $x \in K^\times$ vẫn có đúng một khai triển, nhưng không phải dãy chữ số nào cũng ứng với một phần tử của $K$. Dãy @eq:lcmp-root-two không ứng với số hữu tỉ nào.

::: example ex:lcmp-digit-sets (Hai tập chữ số)
Lấy $x = \frac13$ trong $\mathbb{Q}_5$. Với $S = \{0, 1, 2, 3, 4\}$, chữ số đầu tiên là 2, vì $3 \cdot 2 = 6 \equiv 1$. Theo @eq:lcmp-digit-step, $x_1 = \frac15(\frac13 - 2) = -\frac13$, với chữ số 3, rồi $x_2 = \frac15(-\frac13 - 3) = -\frac23$, với chữ số 1, và $x_3 = \frac15(-\frac23 - 1) = -\frac13 = x_1$. Các chữ số là $2, 3, 1, 3, 1, \ldots$

Với $S = \{-2, -1, 0, 1, 2\}$, chữ số đầu tiên vẫn là 2 và $x_1 = -\frac13$. Bây giờ chữ số của $x_1$ là $-2$, và $x_2 = \frac15(-\frac13 + 2) = \frac13 = x$. Các chữ số là $2, -2, 2, -2, \ldots$ Kiểm tra: $2(1 - 5 + 25 - \cdots) = \frac{2}{1 + 5} = \frac13$.
:::

::: example ex:lcmp-f9 (Một trường thặng dư có chín phần tử)
Đa thức $P = t^2 + 1$ bất khả quy trên $\mathbb{F}_3$. Gọi $K$ là bổ sung đầy đủ của $\mathbb{F}_3(t)$ tại chỗ của $P$. Theo @thm:labs-rational-places và @prop:lcmp-invariants, $P$ là một phần tử đơn trị hóa của $K$, và trường thặng dư là $\mathbb{F}_3[t]/(t^2 + 1) = \mathbb{F}_9$. Chín đa thức $a + bt$ với $a, b \in \mathbb{F}_3$ là một hệ đại diện. Vậy mỗi phần tử của $\mathcal{O}_K$ viết được thành một chuỗi
$$ (a_0 + b_0t) + (a_1 + b_1t)P + (a_2 + b_2t)P^2 + \cdots $$
theo đúng một cách. Với $t^4$, ta chia có dư cho $P$: $t^2 = P - 1$, nên $t^4 = P^2 - 2P + 1 = 1 + P + P^2$. Các chữ số của $t^4$ là $1, 1, 1$ rồi 0. Với $\frac1t$, ta dùng $t \cdot t = P - 1$, nên $\frac1t = \frac{t}{P - 1} = -t(1 + P + P^2 + \cdots)$. Mọi chữ số của nó là $-t = 2t$.

Tập chữ số này không đóng với phép nhân, vì $t \cdot t = -1 + P$. Giống như với các chữ số của $\mathbb{Z}_p$, một tích có thể có số nhớ, mặc dù $K$ có đặc số 3. @sec:lcmp-laurent tìm các chữ số tốt hơn.
:::

## Vành các số nguyên như một giới hạn

Biết $n$ chữ số đầu của $x \in \mathcal{O}_K$ thì biết lớp của $x$ modulo $\pi^n$, và ngược lại. Vậy một phần tử của $\mathcal{O}_K$ cũng chính là một dãy các lớp khớp với nhau. [[inverse-limit|Giới hạn ngược]] của các vành $\mathcal{O}_K/\pi^n\mathcal{O}_K$ diễn đạt chính xác điều này. Các phần tử của nó là các dãy $(x_n)$ với $x_n \in \mathcal{O}_K/\pi^n\mathcal{O}_K$ và $x_{n + 1} \mapsto x_n$. Tôpô của nó là tôpô thô nhất sao cho mỗi phép chiếu lên một vành $\mathcal{O}_K/\pi^n\mathcal{O}_K$ với tôpô rời rạc là liên tục.

::: proposition prop:lcmp-limit ($\mathcal{O}_K$ là một giới hạn ngược) {lean="none: Mathlib có bổ sung đầy đủ adic của một vành, nhưng không có liên hệ của nó với tôpô của giá trị tuyệt đối"}
Cho $K$ có định giá rời rạc với phần tử đơn trị hóa $\pi$.

1. Nếu $K$ đầy đủ thì
$$ \mathcal{O}_K \to \varprojlim_n \mathcal{O}_K/\pi^n\mathcal{O}_K , \qquad x \mapsto (x \bmod \pi^n)_{n \geq 1} , $$ {#eq:lcmp-limit}
là một đẳng cấu vành và một phép đồng phôi.
2. Trong trường hợp tổng quát, vành các số nguyên $\mathcal{O}_{\hat K}$ của bổ sung đầy đủ là đầy đủ hóa $\mathfrak{m}_K$-adic của vành $\mathcal{O}_K$ theo nghĩa của @def:acmp-completion.
:::

::: proof
1. Ánh xạ này là một đồng cấu vành. Nếu $x$ có ảnh 0 thì $\lvert x \rvert \leq \lvert \pi \rvert^n$ với mọi $n$, nên $x = 0$. Cho $(x_n)$ thuộc giới hạn, và chọn $a_n \in \mathcal{O}_K$ trong lớp $x_n$. Với $m \geq n$, ta có $a_m \equiv a_n \pmod{\pi^n}$, nên $(a_n)$ là một dãy Cauchy. Nó có một giới hạn $a$, và $a \equiv a_n \pmod{\pi^n}$, vì đĩa $a_n + \pi^n\mathcal{O}_K$ là đóng. Vậy $a \mapsto (x_n)$.

Các tập gồm mọi dãy $(x_n)$ có thành phần $x_N$ cho trước tạo thành một cơ sở của tôpô trên giới hạn, vì thành phần $x_N$ xác định các thành phần đứng trước nó. Nghịch ảnh của một tập như vậy là một đĩa $a + \pi^N\mathcal{O}_K$, và các đĩa này tạo thành một cơ sở của tôpô trên $\mathcal{O}_K$. Vậy ánh xạ là một phép đồng phôi.

2. Theo @prop:lcmp-invariants, $\mathcal{O}_K/\pi^n\mathcal{O}_K \cong \mathcal{O}_{\hat K}/\pi^n\mathcal{O}_{\hat K}$, và $\pi^n\mathcal{O}_K = \mathfrak{m}_K^n$. Vậy đầy đủ hóa $\mathfrak{m}_K$-adic của $\mathcal{O}_K$ là $\varprojlim \mathcal{O}_{\hat K}/\pi^n\mathcal{O}_{\hat K}$. Ta áp dụng phần 1 cho $\hat K$.
:::

@fig:lcmp-limit vẽ tháp này cho $\mathbb{Z}_3$. Một phần tử của $\mathcal{O}_K$ là một đường đi bắt đầu từ dưới cùng và không bao giờ kết thúc. Với $K = \mathbb{Q}$ và giá trị tuyệt đối $p$-adic, phần 2 nói rằng đầy đủ hóa của vành địa phương $\mathbb{Z}_{(p)}$ là $\mathbb{Z}_p$.

::: figure fig:lcmp-limit {fig=t5-lcmp-limit width=0.95}
Các vành $\mathcal{O}_K/\pi^n$ với $K = \mathbb{Q}_3$ và $n = 1, 2, 3$. Phía trên mỗi lớp modulo $3^n$ có ba lớp modulo $3^{n + 1}$. Đường được đánh dấu là $\frac14$, với các lớp 1, 7, 7 modulo 3, 9, 27 và các chữ số $1, 2, 0$.
:::

Biết $x$ modulo $\pi^n$ cũng chính là biết $n$ chữ số, và các phép chiếu là các đồng cấu vành. Vậy $n$ chữ số đầu của một tổng hay một tích trong $\mathcal{O}_K$ chỉ phụ thuộc vào $n$ chữ số đầu của hai phần tử. @sec:lcmp-computing dùng điều này.

::: check chk:lcmp-expansion
1. Tìm các chữ số của $-2$ trong $\mathbb{Q}_5$ với $S = \{0, 1, 2, 3, 4\}$ và với $S = \{-2, -1, 0, 1, 2\}$.
2. Vì sao trong định lý, $S$ phải chứa 0? Thử $S = \{1, 2, 3, 4, 5\}$ trong $\mathbb{Q}_5$ và phần tử 5.
3. Trong @ex:lcmp-f9, tìm các chữ số của $t^3$.
:::
