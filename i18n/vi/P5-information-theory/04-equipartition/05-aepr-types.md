---
title: "Kiểu"
source: content/P5-information-theory/04-equipartition/05-aepr-types.md
source_hash: "8b8d80cf"
translator: agent
reviewed_by: ""
---

Một đồng xu không quan tâm đến thứ tự của các chữ số $1$. Mọi từ có cùng số chữ số $1$ đều có cùng xác suất, với mỗi giá trị của xác suất $a$. Ý tưởng này dùng được cho mỗi bảng chữ cái. Ta xếp các từ theo số lần xuất hiện của từng chữ cái.

::: definition def:aepr-type (Kiểu và lớp kiểu) {lean="none: chưa có trong Mathlib"}
Kiểu của một từ $x^n \in \mathcal{X}^n$ là phân phối $P$ trên $\mathcal{X}$ với
$$ P(a) = \frac{\text{số các vị trí } i \text{ có } x_i = a}n \qquad (a \in \mathcal{X}) . $$ {#eq:aepr-type}
Một kiểu ứng với độ dài $n$ là một phân phối có các giá trị là bội của $\frac1n$. Tập $T(P)$ gồm tất cả các từ độ dài $n$ có kiểu $P$ là **lớp kiểu** của $P$.
:::

Từ $abacadab$ có kiểu $(\frac48, \frac28, \frac18, \frac18)$ trên các chữ cái $a, b, c, d$. Lớp của kiểu này có $\frac{8!}{4! \, 2! \, 1! \, 1!} = 840$ từ, theo @thm:multinomial-count.

Có bao nhiêu kiểu ứng với độ dài $n$? Mỗi giá trị trong $\lvert \mathcal{X} \rvert$ giá trị là một trong các số $0, \frac1n, \ldots, 1$, nên có nhiều nhất $(n + 1)^{\lvert \mathcal{X} \rvert}$ kiểu. Số chính xác nhỏ hơn. Với bốn chữ cái và $n = 100$, một kiểu là một nghiệm của $n_1 + n_2 + n_3 + n_4 = 100$ trong các số nguyên $\ge 0$, và có $\binom{103}3 = 176851$ nghiệm (@thm:stars-and-bars). Cận đơn giản ở trên là $101^4$, khoảng $10^8$. Ở đây sự khác biệt này không quan trọng. Số từ là $4^{100}$, còn số kiểu chỉ tăng như một lũy thừa của $n$.

Vậy số lớp thì nhỏ mà số từ thì nhiều, nên phải có một số lớp lớn theo hàm mũ. Bổ đề tiếp theo cho kích thước của mỗi lớp, sai khác một thừa số chỉ là một lũy thừa của $n$.

::: lemma lem:aepr-type-class (Kích thước và xác suất của một lớp kiểu) {lean="none: chưa có trong Mathlib"}
Cho $P$ là một kiểu ứng với độ dài $n$, và cho $q$ là một phân phối bất kỳ trên $\mathcal{X}$. Viết $c_n = (n + 1)^{\lvert \mathcal{X} \rvert}$.

1. Dưới $q$, mỗi từ của $T(P)$ có xác suất $2^{-n(H(P) + D(P \,\Vert\, q))}$, và xác suất này là $0$ nếu $D(P \,\Vert\, q) = \infty$.
2. Ta có $\frac1{c_n} \, 2^{nH(P)} \le \lvert T(P) \rvert \le 2^{nH(P)}$.
3. Ta có $\frac1{c_n} \, 2^{-nD(P \,\Vert\, q)} \le q^n(T(P)) \le 2^{-nD(P \,\Vert\, q)}$.
:::

::: proof
*Phần 1.* Chữ cái $a$ xuất hiện $nP(a)$ lần, nên xác suất là $\prod_a q(a)^{nP(a)}$, trong đó $0^0 = 1$. Nếu $q(a) = 0 < P(a)$ với một $a$ nào đó, thì xác suất này là $0$, và $D(P \,\Vert\, q) = \infty$. Trong trường hợp ngược lại, lôgarit của xác suất là $n \sum_a P(a) \log q(a)$, với tổng lấy theo các $a$ có $P(a) > 0$, và $-\sum_a P(a) \log q(a) = H(P) + D(P \,\Vert\, q)$ theo @eq:mutu-cross.

*Phần 2, cận trên.* Lấy $q = P$ trong phần 1. Mỗi từ của $T(P)$ có xác suất $2^{-nH(P)}$ dưới $P$, và tổng xác suất của chúng không vượt quá $1$.

*Phần 2, cận dưới.* Ta chỉ ra rằng dưới chính $P$, lớp $T(P)$ là lớp có xác suất lớn nhất. Cho $R$ là một kiểu khác ứng với độ dài $n$, và viết $k_a = nP(a)$ và $m_a = nR(a)$. Nếu $m_a > 0 = k_a$ với một $a$ nào đó, thì $P^n(T(R)) = 0$. Trong trường hợp ngược lại, các tích dưới đây lấy theo các chữ cái có $k_a > 0$, và
$$ \frac{P^n(T(P))}{P^n(T(R))} = \frac{\frac{n!}{\prod_a k_a!} \prod_a \bigl( \frac{k_a}n \bigr)^{k_a}}{\frac{n!}{\prod_a m_a!} \prod_a \bigl( \frac{k_a}n \bigr)^{m_a}} = \prod_a \frac{m_a!}{k_a!} \Bigl( \frac{k_a}n \Bigr)^{k_a - m_a} . $$
Với các số nguyên $k \ge 1$ và $m \ge 0$, ta có $\frac{m!}{k!} \ge k^{m - k}$. Với $m \ge k$, vế trái là một tích của $m - k$ thừa số lớn hơn $k$. Với $m < k$, vế trái là $1$ chia cho một tích của $k - m$ thừa số không vượt quá $k$. Vậy thương đang xét ít nhất là
$$ \prod_a k_a^{m_a - k_a} \Bigl( \frac{k_a}n \Bigr)^{k_a - m_a} = \prod_a n^{m_a - k_a} = n^{n - n} = 1 , $$
vì $\sum_a m_a = \sum_a k_a = n$. Các xác suất của tất cả các lớp dưới $P$ có tổng bằng $1$. Có nhiều nhất $c_n$ lớp, và $T(P)$ có xác suất lớn nhất. Vậy $P^n(T(P)) \ge \frac1{c_n}$. Theo phần 1 với $q = P$, điều này có nghĩa là $\lvert T(P) \rvert \, 2^{-nH(P)} \ge \frac1{c_n}$.

*Phần 3.* Nhân phần 2 với xác suất trong phần 1.
:::

Với hai chữ cái và $100$ chữ số $1$ trong $1000$ vị trí, lớp kiểu có $2^{464.4}$ từ, và $nH(P) = 469.0$. Vậy phần hụt là $4.6$ bit, trong khi cận cho phép $2 \log 1001 = 19.9$. Với các từ gồm $100$ chữ cái lấy từ bốn chữ cái và có kiểu $(0.3, 0.3, 0.2, 0.2)$, lớp kiểu có $2^{187.2}$ từ, và $nH(P) = 197.1$.

Phần 3 là lý do vì sao độ phân kỳ xuất hiện trong rất nhiều giới hạn. Nếu các chữ cái có phân phối $q$, thì xác suất để thấy kiểu $P$ giảm như $2^{-nD(P \,\Vert\, q)}$. @fig:aepr-types cho thấy tất cả các kiểu với $n = 12$ và ba chữ cái, dưới dạng các điểm của một tam giác.

::: figure fig:aepr-types {fig=p5-aepr-types width=0.8}
Các kiểu ứng với độ dài $12$ và các chữ cái $a, b, c$, tất cả gồm $91$ kiểu. Mỗi đỉnh của tam giác là kiểu của một từ chỉ dùng một chữ cái. Các điểm tô đặc là $51$ kiểu có entropy không vượt quá $1.2$ bit. Chúng chỉ chứa $28521$ trong số $531441$ từ, vì các lớp lớn nằm ở giữa.
:::

Với hai chữ cái, bổ đề cho ta một cận của tổng các số ở phần đầu của một hàng trong tam giác Pascal. Một chứng minh trực tiếp không có thừa số thêm vào.

::: corollary cor:aepr-ball (Kích thước của một hình cầu) {lean="none: chưa có trong Mathlib"}
Với $n \ge 1$ và $0 \le a \le \frac12$, trong đó $h$ là hàm entropy nhị phân,
$$ \sum_{0 \le k \le an} \binom nk \le 2^{n h(a)} . $$ {#eq:aepr-ball}
Số $an$ không nhất thiết phải nguyên.
:::

::: proof
Với $a = 0$, cả hai vế bằng $1$. Cho $0 < a \le \frac12$. Với $k \le an$ ta có $\bigl( \frac a{1 - a} \bigr)^k \ge \bigl( \frac a{1 - a} \bigr)^{an}$, vì $\frac a{1 - a} \le 1$. Theo định lý nhị thức,
$$ 1 = (a + (1 - a))^n \ge \sum_{k \le an} \binom nk (1 - a)^n \Bigl( \frac a{1 - a} \Bigr)^k \ge (1 - a)^n \Bigl( \frac a{1 - a} \Bigr)^{an} \sum_{k \le an} \binom nk , $$
và $(1 - a)^n \bigl( \frac a{1 - a} \bigr)^{an} = a^{an} (1 - a)^{(1 - a)n} = 2^{-n h(a)}$.
:::

Tổng này đếm các từ khác một từ cho trước ở không quá $an$ vị trí. Tập các từ đó được gọi là một hình cầu, và Chương 11 cần kích thước của hình cầu. Với $n = 1000$ và $a = 0.1$, kích thước chính xác là $2^{464.6}$, còn cận là $2^{469.0}$. Điều kiện $a \le \frac12$ là cần thiết: với $a = 1$, tổng bằng $2^n$ còn vế phải bằng $1$. Trong @fig:aepr-ball, các số mũ với $n = 20$, $100$ và $1000$ tiến gần đến $h(a)$ từ phía dưới.

::: figure fig:aepr-ball {fig=p5-aepr-ball width=1.0}
Số mũ $\frac1n \log \sum_{k \le an} \binom nk$ của kích thước một hình cầu, với $n = 20$ (đường bậc thang), $n = 100$ (đường cong mảnh) và $n = 1000$ (nét đứt), theo $a$. Đường cong trên cùng là $h(a)$ với $a \le \frac12$. Khi $a$ vượt quá $\frac12$, một hình cầu có ít nhất một nửa số từ, và số mũ của nó ở gần $1$.
:::

## Một danh sách cho mọi nguồn

Tập điển hình phụ thuộc vào $p$. Ta có thể làm gì nếu không biết $p$? Ta chỉ biết rằng entropy nhỏ, chẳng hạn dưới $0.6$ bit. Điều bất ngờ là một danh sách từ dùng được cho mọi nguồn như vậy. Danh sách này tốn khoảng $0.6$ bit cho mỗi chữ cái, không nhiều hơn mức mà nguồn xấu nhất trong số đó cần.

::: theorem thm:aepr-universal (Một tập từ cho mọi nguồn) {lean="none: chưa có trong Mathlib"}
Cho $R > 0$, và gọi $A_n$ là tập tất cả các từ trong $\mathcal{X}^n$ có kiểu $P$ thỏa mãn $H(P) \le R$. Khi đó $\lvert A_n \rvert \le (n + 1)^{\lvert \mathcal{X} \rvert} \, 2^{nR}$ với mọi $n$. Với mỗi phân phối $p$ trên $\mathcal{X}$ có $H(p) < R$, tồn tại một số mũ $E$ với $0 < E \le \infty$ sao cho với mọi $n$
$$ p^n(A_n^c) \le (n + 1)^{\lvert \mathcal{X} \rvert} \, 2^{-nE} . $$ {#eq:aepr-universal}
Ở đây $E$ là giá trị nhỏ nhất của $D(P \,\Vert\, p)$ khi $P$ chạy trên các phân phối trên $\mathcal{X}$ có $H(P) \ge R$. Nếu không có phân phối nào như vậy, hoặc nếu tất cả các độ phân kỳ này đều vô hạn, thì $E = \infty$ và $p^n(A_n^c) = 0$.
:::

::: proof
Tập $A_n$ gồm các lớp kiểu. Có nhiều nhất $(n + 1)^{\lvert \mathcal{X} \rvert}$ lớp, và mỗi lớp có nhiều nhất $2^{nH(P)} \le 2^{nR}$ từ theo @lem:aepr-type-class.

Tập $A_n^c$ gồm các lớp có $H(P) > R$. Theo phần 3 của bổ đề, mỗi lớp có xác suất không vượt quá $2^{-nD(P \,\Vert\, p)} \le 2^{-nE}$, và có nhiều nhất $(n + 1)^{\lvert \mathcal{X} \rvert}$ lớp. Từ đó ta được @eq:aepr-universal. Còn phải chỉ ra rằng giá trị nhỏ nhất tồn tại và dương.

Gọi $S$ là giá của $p$, và gọi $K$ là tập các phân phối $P$ có $H(P) \ge R$ và $P(a) = 0$ với mọi $a \notin S$. Với một phân phối có $H(P) \ge R$ nằm ngoài $K$, ta có $D(P \,\Vert\, p) = \infty$. Nếu $K$ rỗng, thì $E = \infty$. Điều này xảy ra chẳng hạn khi $R > \log \lvert \mathcal{X} \rvert$. Nếu $K$ không rỗng, hãy coi nó là một tập con của $\mathbb{R}^{\mathcal{X}}$. Tập này bị chặn. Nó cũng đóng: các điều kiện của nó là các đẳng thức và các bất đẳng thức không ngặt giữa các hàm liên tục, vì $H$ liên tục theo @eq:entr-small. Vậy $K$ compact (@thm:cpt-heine-borel). Trên $K$, hàm $D(P \,\Vert\, p) = -H(P) + \sum_{a \in S} P(a) \log \frac1{p(a)}$ liên tục và hữu hạn, nên nó có một giá trị nhỏ nhất $E$ (@thm:mcont-extreme-value). Nếu $E$ bằng $0$, thì $P = p$ với một $P \in K$ nào đó, theo @thm:mutu-nonnegative. Nhưng $H(p) < R$, nên $p \notin K$.
:::

Với các bit và $R = 0.6$, tập $A_{1000}$ có nhiều nhất $2^{620}$ từ, và số chính xác là $2^{596.2}$. Tập này gồm các từ có không quá $146$ chữ số $1$ và các từ có không quá $146$ chữ số $0$. Với đồng xu có xác suất $0.1$, số mũ là $E = d(0.1461 \,\Vert\, 0.1) = 0.0151$, vì $h(0.1461) = 0.6$. Với hai chữ cái chỉ có $n + 1$ kiểu, nên $p^n(A_n^c) \le 1001 \cdot 2^{-15.1} = 0.028$. Giá trị chính xác là $1.8 \cdot 10^{-6}$. Với xác suất $0.05$, số mũ là $0.0946$, với cùng tập từ đó.

Nếu entropy của nguồn lớn hơn $R$, thì tập $A_n$ không có ích gì: xác suất của tập này tiến tới $0$ theo @thm:aepr-source-coding. Vậy $R$ là một phỏng đoán bắt buộc phải đúng. Chương 6 bỏ đi phỏng đoán cuối cùng này và để độ dài của mã thay đổi theo từng từ.

::: check chk:aepr-types
1. Có bao nhiêu kiểu với ba chữ cái và độ dài $n$? Có bao nhiêu từ độ dài $4$ trên $\{a, b, c\}$ có kiểu $(\frac12, \frac12, 0)$?
2. Một con xúc xắc cân đối được gieo $n$ lần. Số mũ của xác suất để mọi lần gieo đều ra mặt $6$ là gì? Tìm số mũ này bằng @lem:aepr-type-class và cũng tìm trực tiếp.
3. Phần nào của @cor:aepr-ball không còn đúng với $a > \frac12$, và một cận tốt cho tổng trong trường hợp đó là gì?
:::
