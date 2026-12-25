---
title: "Các vị từ đệ quy nguyên thủy"
source: content/F5-computability/03-primitive-recursion/03-prec-predicates.md
source_hash: "af1d6c44"
translator: agent
reviewed_by: ""
---

Một phép thử, chẳng hạn “$x$ có nguyên tố không?”, là một hàm với các giá trị $0$ và $1$. Chương 1 gọi một tập là quyết định được khi hàm chỉ thị của nó tính được (@def:rgm-decidable). Mục này hỏi những phép thử nào là đệ quy nguyên thủy, và thấy rằng các phép thử thông thường của lý thuyết số là đệ quy nguyên thủy, cùng với một dạng tìm kiếm bị chặn.

::: definition def:prec-bounded-minimization (Vị từ đệ quy nguyên thủy, cực tiểu hóa bị chặn)
Một vị từ $P \subseteq \mathbb{N}^k$ là một **vị từ đệ quy nguyên thủy** khi hàm chỉ thị $\chi_P$ của nó, với $\chi_P(x) = 1$ khi $P(x)$ đúng và $\chi_P(x) = 0$ trong trường hợp ngược lại, là đệ quy nguyên thủy.

Với một vị từ $P \subseteq \mathbb{N}^{k + 1}$, **cực tiểu hóa bị chặn** của $P$ là hàm
$$ \mu y \le z \, [P(x, y)] = \begin{cases} \text{số nhỏ nhất } y \le z \text{ với } P(x, y) & \text{nếu có,} \\ z + 1 & \text{trong trường hợp ngược lại,} \end{cases} $$
của $k + 1$ đối số $x$ và $z$.
:::

::: lean def:prec-bounded-minimization
:::

Cực tiểu hóa bị chặn là một phép tìm kiếm dừng muộn nhất tại $z$, nên nó luôn có một giá trị. Giá trị $z + 1$ báo rằng phép tìm kiếm đã thất bại. Chương 4 bỏ cận đi, và khi đó một phép tìm kiếm có thể chạy mãi mãi.

## Các quy tắc đóng

::: theorem thm:prec-closure (Các quy tắc đóng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f \colon \mathbb{N}^{k + 1} \to \mathbb{N}$ và $b \colon \mathbb{N}^k \to \mathbb{N}$ là các hàm đệ quy nguyên thủy, và cho $P, Q$ là các vị từ đệ quy nguyên thủy.

1. Tổng bị chặn $\sum_{y < z} f(x, y)$ và tích bị chặn $\prod_{y < z} f(x, y)$ là các hàm đệ quy nguyên thủy của $x$ và $z$.
2. Các vị từ $\neg P$, $P \wedge Q$ và $P \vee Q$, và các quan hệ $x = y$, $x < y$ và $x \le y$, là đệ quy nguyên thủy.
3. Các vị từ $\exists y < z \, P(x, y)$ và $\forall y < z \, P(x, y)$ của $x$ và $z$ là đệ quy nguyên thủy, và các dạng với $y \le z$ cũng vậy.
4. Định nghĩa theo trường hợp: nếu $P_1, \dots, P_n \subseteq \mathbb{N}^k$ là các vị từ đệ quy nguyên thủy, mà mỗi $x$ thỏa đúng một vị từ trong đó, và $f_1, \dots, f_n$ là đệ quy nguyên thủy, thì hàm bằng $f_i(x)$ khi $P_i(x)$ đúng là đệ quy nguyên thủy.
5. Cực tiểu hóa bị chặn $\mu y \le z \, [P(x, y)]$ là đệ quy nguyên thủy, và $x \mapsto \mu y \le b(x) \, [P(x, y)]$ cũng vậy.
:::

::: proof
1. Cho $s(x, z) = \sum_{y < z} f(x, y)$. Khi đó $s(x, 0) = 0$ và $s(x, z + 1) = s(x, z) + f(x, z)$, một phép đệ quy nguyên thủy. Tích cũng vậy, với $1$ lúc bắt đầu và một tích trong bước.
2. $\chi_{\neg P} = 1 \mathbin{\dot -} \chi_P$, $\chi_{P \wedge Q} = \chi_P \cdot \chi_Q$, và $P \vee Q$ là $\neg(\neg P \wedge \neg Q)$. Quan hệ $x = y$ có hàm chỉ thị $\overline{\operatorname{sg}}(|x - y|)$, quan hệ $x < y$ có $\operatorname{sg}(y \mathbin{\dot -} x)$, và $x \le y$ là $x < y \vee x = y$. Tất cả đều là hàm hợp của các hàm của @prop:prec-arithmetic.
3. $\exists y < z \, P(x, y)$ có hàm chỉ thị $\operatorname{sg}\bigl(\sum_{y < z} \chi_P(x, y)\bigr)$, và $\forall y < z \, P(x, y)$ có hàm chỉ thị $\prod_{y < z} \chi_P(x, y)$. Với $y \le z$, thay $z$ bởi $z + 1$.
4. Hàm đó là $\sum_{i = 1}^{n} f_i(x) \cdot \chi_{P_i}(x)$, vì $\chi_{P_i}(x)$ bằng $1$ với chỉ số $i$ duy nhất có $P_i(x)$ và bằng $0$ với các chỉ số khác.
5. Ta khẳng định rằng
$$ \mu y \le z \, [P(x, y)] = \sum_{w \le z} \prod_{y \le w} \bigl(1 \mathbin{\dot -} \chi_P(x, y)\bigr). $$ {#eq:prec-mu-sum}
Tích ứng với $w$ bằng $1$ khi không có $y \le w$ nào thỏa $P(x, y)$, và bằng $0$ trong trường hợp ngược lại. Nếu $y_0$ là số nhỏ nhất $y \le z$ với $P(x, y)$, thì tích bằng $1$ đúng khi $w < y_0$, nên tổng bằng $y_0$. Nếu không có $y$ như vậy, mọi tích bằng $1$ và tổng bằng $z + 1$. Theo các phần 1 và 2, vế phải là đệ quy nguyên thủy. Với cận $b(x)$, lấy hợp với $b$.
:::

Các quy tắc cho phép ta viết các định nghĩa đệ quy nguyên thủy bằng ngôn ngữ của toán học hằng ngày: các phép nối, các lượng từ có cận, các trường hợp và “số $y$ nhỏ nhất tới một cận sao cho”. Các công thức bị chặn của F2 (@def:pa-delta-zero) được xây dựng từ các công thức nguyên tố $s = t$ và $s < t$ bằng các phép nối và các lượng từ bị chặn $\exists y < t$ và $\forall y < t$. Một hạng thức $t$ của số học biểu thị một hàm hợp của $0$, hàm kế tiếp, $+$ và $\cdot$, nên nó là đệ quy nguyên thủy, và một cận $t$ là một cận đệ quy nguyên thủy $b(x)$. Vậy theo các phần 2 và 3, mọi tập mà một công thức bị chặn định nghĩa trong $\mathbb{N}$ là một vị từ đệ quy nguyên thủy.

## Phép chia và các số nguyên tố

Với $d \ge 1$, thương và số dư của $x$ khi chia cho $d$ là
$$ \operatorname{quot}(x, d) = \mu q \le x \, [\, x < (q + 1) \cdot d \,], \qquad \operatorname{rem}(x, d) = x \mathbin{\dot -} d \cdot \operatorname{quot}(x, d), $$
vì $q = \operatorname{quot}(x, d)$ là số $q$ nhỏ nhất với $x < (q + 1)d$, và nó không vượt quá $x$. Với $d = 0$ các công thức này cho $x + 1$ và $x$; mọi lựa chọn cố định đều được. Với chúng, $d \ge 1$ chia hết $x$ đúng khi $\operatorname{rem}(x, d) = 0$.

::: proposition prop:prec-nth-prime (Các số nguyên tố) {lean="none: Mathlib không có chứng minh rằng số nguyên tố thứ n là đệ quy nguyên thủy"}
Các đối tượng sau là đệ quy nguyên thủy:

1. vị từ “$x$ là số nguyên tố”;
2. hàm $n \mapsto p_n$, trong đó $p_0 = 2$, $p_1 = 3$, $p_2 = 5, \dots$ liệt kê các số nguyên tố theo thứ tự tăng;
3. số mũ $\operatorname{ex}(p, x)$ của $p$ trong $x$, là số $e$ lớn nhất sao cho $p^e$ chia hết $x$, với $p \ge 2$ và $x \ge 1$, và bằng $0$ khi $x = 0$ hoặc $p \le 1$.
:::

::: proof
1. $x$ là số nguyên tố đúng khi $x \ge 2$ và $\forall d < x \, [\, d \le 1 \vee \operatorname{rem}(x, d) \ne 0 \,]$. Đây là một lượng từ bị chặn trên các vị từ đệ quy nguyên thủy.
2. Cho $p$ là số nguyên tố. Mọi số nguyên tố $q \le p$ chia hết $p!$, nên nó cho số dư $1$ khi chia $p! + 1$. Số $p! + 1 \ge 2$ có một ước nguyên tố, và ước đó không là một trong các số trên, nên nó là một số nguyên tố lớn hơn $p$ và không vượt quá $p! + 1$. Vậy số nguyên tố kế tiếp sau $p$ là
$$ \operatorname{next}(p) = \mu y \le p! + 1 \, [\, y > p \wedge y \text{ nguyên tố} \,], $$
một phép cực tiểu hóa bị chặn với một cận đệ quy nguyên thủy. Khi đó $p_0 = 2$ và $p_{n + 1} = \operatorname{next}(p_n)$, phép đệ quy $\operatorname{Rec}(2, g)$ với $g(n, p) = \operatorname{next}(p)$.
3. Với $p \ge 2$ và $x \ge 1$, ta có $p^e > e$, nên $p^{x + 1}$ không chia hết $x$, và số mũ không vượt quá $x$. Vậy $\operatorname{ex}(p, x) = \mu e \le x \, [\, \operatorname{rem}(x, p^{e + 1}) \ne 0 \,]$, và một định nghĩa theo trường hợp đặt giá trị $0$ khi $x = 0$ hoặc $p \le 1$.
:::

@fig:prec-bounded vẽ phép tìm kiếm cho $\operatorname{next}(7)$. Cận $7! + 1 = 5041$ lớn hơn rất nhiều so với đáp số $11$, nhưng cận chỉ cần tồn tại: phép tìm kiếm dừng ở lần trúng đầu tiên.

::: figure fig:prec-bounded {fig=f5-prec-bounded width=1.0}
Cực tiểu hóa bị chặn $\mu y \le 7! + 1 \, [\, y > 7 \wedge y \text{ nguyên tố} \,]$ dưới dạng một phép quét $y = 0, 1, 2, \dots$. Các số nguyên tố $2$, $3$, $5$ và $7$ không qua phép thử $y > 7$, các số $8$, $9$ và $10$ không nguyên tố, và phép quét dừng tại $11$. Phép quét chỉ tới cận $5041 = 71^2$ nếu mọi $y$ nhỏ hơn đều thất bại; ước nguyên tố $71$ của nó lớn hơn $7$, như chứng minh của @prop:prec-nth-prime đảm bảo.
:::

## Các mã là đệ quy nguyên thủy

Chương 1 mã hóa một cặp bởi $\pi(m, n) = T(m + n) + n$ (@eq:rgm-pairing), và một dãy hữu hạn bởi
$$ \operatorname{code}() = 0, \qquad \operatorname{code}(a_1, \dots, a_k) = 1 + \pi(a_1, \operatorname{code}(a_2, \dots, a_k)), $$
với độ dài $\operatorname{lh}(z)$ và các phần tử $\operatorname{entry}(z, i)$ (@thm:rgm-sequence-coding). Chương 1 đã chứng minh rằng các hàm này tính được. Chúng cũng là đệ quy nguyên thủy, và đó là điều Chương 4 và Chương 9 cần.

::: proposition prop:prec-coding (Phép mã hóa là đệ quy nguyên thủy) {lean="none: chứng minh cần số nguyên tố thứ n như một hàm đệ quy nguyên thủy, mà thư viện này chưa phát biểu"}
Phép ghép cặp $\pi$, các thành phần $\pi_1$ và $\pi_2$ của nó, hàm $\operatorname{cons}(a, z) = 1 + \pi(a, z)$, các hàm $(a_1, \dots, a_k) \mapsto \operatorname{code}(a_1, \dots, a_k)$ với mỗi $k \ge 1$, độ dài $\operatorname{lh}$ và các phần tử $\operatorname{entry}$ là đệ quy nguyên thủy.
:::

::: proof
$T(d) = \operatorname{quot}(d(d + 1), 2)$, nên $\pi$ là đệ quy nguyên thủy. Vì $T(m + n) \ge m + n$, cả $m$ và $n$ đều không vượt quá $\pi(m, n)$. Vậy
$$ \pi_1(z) = \mu m \le z \, [\, \exists n \le z \;\, \pi(m, n) = z \,], \qquad \pi_2(z) = \mu n \le z \, [\, \exists m \le z \;\, \pi(m, n) = z \,]. $$
Khi đó $\operatorname{cons}$ là một hàm hợp, và $\operatorname{code}(a_1, \dots, a_k) = \operatorname{cons}(a_1, \operatorname{cons}(a_2, \dots \operatorname{cons}(a_k, 0) \dots))$ là một hàm hợp của $k$ bản sao của $\operatorname{cons}$.

Để giải mã, cho $\operatorname{hd}(z) = \pi_1(z \mathbin{\dot -} 1)$ và $\operatorname{tl}(z) = \pi_2(z \mathbin{\dot -} 1)$. Nếu $z = \operatorname{code}(a_1, \dots, a_k)$ với $k \ge 1$, thì $z - 1 = \pi(a_1, \operatorname{code}(a_2, \dots, a_k))$, nên $\operatorname{hd}(z) = a_1$ và $\operatorname{tl}(z) = \operatorname{code}(a_2, \dots, a_k)$. Cho $\operatorname{tl}^{(i)}$ là $\operatorname{tl}$ áp dụng $i$ lần, phép đệ quy nguyên thủy $t(z, 0) = z$, $t(z, i + 1) = \operatorname{tl}(t(z, i))$. Với $i < k$, $\operatorname{tl}^{(i)}(z)$ là mã của dãy khác rỗng $(a_{i + 1}, \dots, a_k)$, nên nó ít nhất là $1$, và $\operatorname{tl}^{(k)}(z) = 0$. Vì $\operatorname{cons}(a, w) > w$, mã $z$ ít nhất là $k$. Vậy
$$ \operatorname{lh}(z) = \mu i \le z \, [\, \operatorname{tl}^{(i)}(z) = 0 \,], $$
và $\operatorname{entry}(z, i)$ bằng $\operatorname{hd}(\operatorname{tl}^{(i - 1)}(z))$ khi $1 \le i \le \operatorname{lh}(z)$ và bằng $0$ trong trường hợp ngược lại, một định nghĩa theo trường hợp.
:::

F2 đã đánh số các công thức của số học (@def:inc-godel-number), và kiểm tra bằng các vòng lặp bị chặn xem một số có là mã của một công thức hay một phép suy dẫn không. Các mã của nó là tích của các lũy thừa của số nguyên tố, với các số nguyên tố được đếm từ $p_1 = 2$ như trong Chương 1, chậm hơn một vị trí so với ở đây. Với @thm:prec-closure, @prop:prec-nth-prime và @prop:prec-coding, mỗi phép kiểm tra như vậy là một vị từ đệ quy nguyên thủy. Đây là dạng mà Gödel đã dùng, và Chương 9 quay lại với nó.

::: check chk:prec-predicates
1. Tính $\mu y \le 10 \, [\, y^2 > 30 \,]$ và $\mu y \le 4 \, [\, y^2 > 30 \,]$.
2. Dùng @eq:prec-mu-sum để tính $\mu y \le 3 \, [\, y \ge 2 \,]$ dưới dạng một tổng các tích.
3. Tính $\pi_1(7)$, $\pi_2(7)$, và $\operatorname{lh}(z)$ với $z = \operatorname{code}(1, 0)$.
:::
