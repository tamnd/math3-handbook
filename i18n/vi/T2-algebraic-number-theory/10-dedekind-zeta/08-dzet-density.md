---
title: "Mật độ"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/08-dzet-density.md
source_hash: "13aa894b"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Q}(i)$, khoảng một nửa số nguyên tố phân rã, và trong $\mathbb{Q}(\zeta_5)$, khoảng một phần tư. Cực điểm của $\zeta_K$ giải thích các tỉ lệ này, và nó cho thấy nhiều hơn: một mở rộng Galois của $\mathbb{Q}$ được biết ngay khi ta biết những số nguyên tố nào phân rã hoàn toàn trong nó.

## Đo một tập các số nguyên tố

Theo @thm:dzet-dirichlet với $m = 1$, tổng $\sum_p p^{-s}$ theo mọi số nguyên tố là $\log\frac{1}{s-1} + O(1)$ với $1 < s < 2$. Ta so sánh các tập số nguyên tố khác với nó.

::: definition def:dzet-density (Mật độ Dirichlet)
Một tập $A$ các số nguyên tố có **mật độ Dirichlet** $\delta$ nếu
$$ \lim_{s \to 1,\ s > 1}\ \frac{\sum_{p \in A}p^{-s}}{\log\frac{1}{s-1}} = \delta . $$
:::

::: lean def:dzet-density
:::

Tập mọi số nguyên tố có mật độ $1$, và một tập hữu hạn có mật độ $0$. Nếu $A$ và $B$ rời nhau và có mật độ thì mật độ của $A \cup B$ là tổng của chúng. Theo @thm:dzet-dirichlet, các số nguyên tố $p \equiv a \pmod m$ với $\gcd(a, m) = 1$ có mật độ Dirichlet $1/\varphi(m)$.

A5 dùng *mật độ tự nhiên*. Đây là giới hạn, nếu nó tồn tại, của tỉ lệ các số nguyên tố $p \leq x$ nằm trong $A$. Hai khái niệm khớp nhau theo một chiều.

::: proposition prop:dzet-natural-density (Mật độ tự nhiên cho mật độ Dirichlet) {lean="none: chứng minh bằng phép lấy tổng từng phần dùng mật độ tự nhiên của một tập các số nguyên tố, mà Mathlib không có"}
Nếu một tập $A$ các số nguyên tố có mật độ tự nhiên $\delta$ thì nó có mật độ Dirichlet $\delta$.
:::

::: proof
Với một số nguyên tố $p$, cho $u_p = 1 - \delta$ nếu $p \in A$ và $u_p = -\delta$ nếu không. Cho $U(x) = \sum_{p \leq x}u_p$, và cho $\pi(x)$ là số các số nguyên tố $p \leq x$. Cho $\eta > 0$. Theo giả thiết, có một $x_0$ sao cho $\lvert U(x)\rvert \leq \eta\pi(x)$ với $x \geq x_0$. Với $s > 1$ ta có $p^{-s} = \int_p^\infty sx^{-s-1}\,dx$, nên
$$ \Bigl\lvert\sum_p\frac{u_p}{p^s}\Bigr\rvert = \Bigl\lvert\int_2^\infty\frac{s\,U(x)}{x^{s+1}}\,dx\Bigr\rvert \leq \pi(x_0) + \eta\int_2^\infty\frac{s\,\pi(x)}{x^{s+1}}\,dx = \pi(x_0) + \eta\sum_p\frac{1}{p^s} . $$
Ta chia cho $\log\frac{1}{s-1}$ và cho $s$ dần tới $1$. Khi đó vế trái nhiều nhất là $2\eta$ với mọi $s$ đủ gần $1$. Vì $\eta$ là tùy ý nên giới hạn là $0$, và $\sum_{p \in A}p^{-s} = \sum_p u_pp^{-s} + \delta\sum_p p^{-s}$.
:::

## Các nguyên tố bậc 1

::: lemma lem:dzet-degree-one (Các nguyên tố có bậc thặng dư 1) {lean="none: tổng trên các nguyên tố có bậc thặng dư 1 cần tích Euler của hàm zeta Dedekind, mà Mathlib không có"}
Cho $K$ là một trường số, và cho $n_1(p)$ là số các iđêan nguyên tố của $K$ trên $p$ có bậc thặng dư $1$. Khi đó với $1 < s < 2$
$$ \sum_p\frac{n_1(p)}{p^s} = \log\frac{1}{s-1} + O(1) . $$
:::

::: proof
Theo @thm:dzet-class-number-formula, hàm $(s-1)\zeta_K(s)$ liên tục và dương với $1 < s \leq 2$, và nó có một giới hạn dương tại $s = 1$. Vậy $\log\zeta_K(s) = \log\frac{1}{s-1} + O(1)$. Theo @prop:dzet-euler
$$ \log\zeta_K(s) = \sum_{\mathfrak{p}}\sum_{k=1}^{\infty}\frac{1}{k(\operatorname{N}\mathfrak{p})^{ks}} . $$
Các số hạng với $k = 1$ và bậc thặng dư $1$ cho tổng của bổ đề. Có nhiều nhất $n = [K : \mathbb{Q}]$ iđêan nguyên tố trên mỗi $p$. Các số hạng khác cho một $\mathfrak{p}$ trên $p$ là các lũy thừa khác nhau $p^{-js}$ với $j \geq 2$, có hệ số nhiều nhất là $1$. Vậy cùng nhau chúng nhiều nhất là $\sum_p n\sum_{j \geq 2}p^{-j} \leq n$.
:::

Bổ đề đúng với mỗi trường số, Galois hay không. Trung bình theo các số nguyên tố, một đa thức bất khả quy trên $\mathbb{Q}$ có một nghiệm modulo $p$.

::: theorem thm:dzet-split-density (Các số nguyên tố phân rã hoàn toàn) {lean="none: chứng minh dùng tổng trên các nguyên tố có bậc thặng dư 1, tổng này cần một tích Euler mà Mathlib không có"}
Cho $K$ là một mở rộng Galois của $\mathbb{Q}$ có bậc $n$. Các số nguyên tố phân rã hoàn toàn trong $K$ có mật độ Dirichlet $1/n$.
:::

::: proof
Hữu hạn số nguyên tố phân nhánh trong $K$ (@thm:ramk-discriminant). Với các số nguyên tố khác, mọi bậc thặng dư trên $p$ bằng nhau, vì $K$ là Galois (@thm:ramk-transitive), và $efg = n$ với $e = 1$. Vậy $n_1(p) = n$ nếu $p$ phân rã hoàn toàn, và $n_1(p) = 0$ nếu không. Theo @lem:dzet-degree-one, tổng của $p^{-s}$ theo các số nguyên tố phân rã hoàn toàn là $\frac1n\log\frac{1}{s-1} + O(1)$.
:::

::: example ex:dzet-shares (Ba trường)
Trong $10000$ số nguyên tố đầu tiên, $4984$ số phân rã hoàn toàn trong $\mathbb{Q}(i)$, $2484$ số trong $\mathbb{Q}(\zeta_5)$, và $1634$ số trong trường phân rã của $x^3 - 2$ (@fig:dzet-density). Các bậc là $2$, $4$ và $6$. Với trường thứ ba, không đồng dư nào mô tả các số nguyên tố này (@prop:ramk-no-congruence).
:::

::: figure fig:dzet-density {fig=t2-dzet-density width=0.85}
Tỉ lệ các số nguyên tố phân rã hoàn toàn trong $N$ số nguyên tố đầu tiên, với $N \leq 10000$: trong $\mathbb{Q}(i)$, trong $\mathbb{Q}(\zeta_5)$ và trong trường phân rã của $x^3 - 2$. Các đường nét đứt là $\frac12$, $\frac14$ và $\frac16$.
:::

## Các số nguyên tố xác định trường

::: corollary cor:dzet-bauer (Bauer) {lean="none: chứng minh dùng mật độ của các số nguyên tố phân rã hoàn toàn, mà Mathlib không có"}
Cho $K$ và $L$ là các mở rộng Galois hữu hạn của $\mathbb{Q}$ trong $\mathbb{C}$. Nếu mọi số nguyên tố phân rã hoàn toàn trong $K$, trừ hữu hạn số, phân rã hoàn toàn trong $L$ thì $L \subseteq K$. Vậy $K = L$ khi và chỉ khi các số nguyên tố phân rã hoàn toàn trong $K$ và trong $L$ là như nhau, trừ hữu hạn số.
:::

@exr:dzet-bauer yêu cầu chứng minh, trong đó ta so sánh các mật độ cho $K$ và cho trường hợp thành $KL$. Kết quả này có từ Bauer [@bauer1916]. Vậy luật nói rằng những số nguyên tố nào phân rã hoàn toàn là một mô tả đầy đủ của một mở rộng Galois. Với các mở rộng abel của $\mathbb{Q}$, luật này là một đồng dư, và tìm những luật như vậy trên các trường khác là mục đích của lý thuyết trường các lớp.

::: pitfall pit:dzet-bauer (Cần giả thiết Galois)
Cho $K = \mathbb{Q}(\sqrt[3]2)$, và cho $L$ là bao đóng Galois của nó. Theo @prop:ramk-split-subfield, các số nguyên tố phân rã hoàn toàn trong $K$ và trong $L$ là như nhau, nhưng $K \neq L$. Với các trường không Galois, ngay cả toàn bộ hàm zeta cũng không xác định trường sai khác một đẳng cấu (@exr:dzet-perlis).
:::

Phân rã hoàn toàn là một hình dạng có thể có. Trong một mở rộng Galois, mỗi số nguyên tố không phân nhánh có một [[frobenius-element|phần tử Frobenius]], sai khác liên hợp, và nó phân rã hoàn toàn khi phần tử này là $1$. Định lý Chebotarev xử lý mọi phần tử theo cùng một cách. A5 phát biểu nó với mật độ tự nhiên (@thm:cgal-chebotarev). Với một mở rộng Galois $K/\mathbb{Q}$ có nhóm $G$ và một lớp liên hợp $C$ của $G$, các số nguyên tố có phần tử Frobenius nằm trong $C$ có mật độ $\lvert C\rvert/\lvert G\rvert$.

Theo @prop:dzet-natural-density, chúng có cùng mật độ Dirichlet đó. Với $C = \{1\}$, đây là @thm:dzet-split-density. Với $K = \mathbb{Q}(\zeta_m)$, phần tử Frobenius của $p$ đưa $\zeta_m$ tới $\zeta_m^p$, và phát biểu là @thm:dzet-dirichlet. Vậy chương này chứng minh hai trường hợp của định lý Chebotarev, với mật độ Dirichlet. Trường hợp tổng quát do Chebotarev chứng minh [@chebotarev1926].

::: check chk:dzet-density
1. Các số nguyên tố tận cùng bằng $1$ hoặc bằng $9$ có mật độ nào? Chúng phân rã trong trường bậc hai nào?
2. Các số nguyên tố phân rã hoàn toàn trong $\mathbb{Q}(\sqrt2, \sqrt3)$ có mật độ nào? Mô tả các số nguyên tố này bằng một đồng dư.
3. Cho $K$ là một trường bậc ba không Galois trên $\mathbb{Q}$. Các số nguyên tố phân rã hoàn toàn trong $K$ có mật độ nào?
:::
