---
title: "Đếm gần đúng"
source: content/D14-computational-complexity/07-counting-complexity/08-shrp-approximate.md
source_hash: "0918cc42"
translator: agent
reviewed_by: ""
---

L. J. Stockmeyer chỉ ra rằng một lời sấm trong $\mathrm{NP}$ và các đồng xu ngẫu nhiên là đủ để xấp xỉ tốt một số đếm [@stockmeyer1983].

Ý tưởng là đo một tập bằng các phương trình ngẫu nhiên. Mỗi phương trình loại đi khoảng một nửa của tập. Nếu tập trở nên rỗng sau khoảng $k$ phương trình, thì ban đầu tập có khoảng $2^k$ phần tử.

## Một phép thử bằng các phương trình ngẫu nhiên

Cho $T \subseteq \{0, 1\}^M$ là một tập, và cho $k$ phương trình ngẫu nhiên độc lập cho $M$ bit, như trong @sec:shrp-unique. Gọi $Z_k$ là số từ của $T$ thỏa mãn tất cả các phương trình đó.

::: lemma lem:shrp-size-test (Có còn lại gì không?) {lean="none: phương sai của một tổng các biến độc lập từng đôi, cho một họ chưa có trong Mathlib"}
1. Nếu $|T| \leq \frac18 \cdot 2^k$, thì $Z_k \geq 1$ với xác suất không vượt quá $\frac18$.
2. Nếu $|T| \geq 8 \cdot 2^k$, thì $Z_k \geq 1$ với xác suất ít nhất là $\frac78$.
:::

::: proof
Theo @lem:shrp-survivor, mỗi từ của $T$ còn lại với xác suất $2^{-k}$, và với hai từ khác nhau, hai biến cố này là độc lập. Vậy $Z_k$ có kỳ vọng $\mu = |T| \, 2^{-k}$. Theo bất đẳng thức Markov (@thm:markov-inequality), biến cố $Z_k \geq 1$ có xác suất không vượt quá $\mu$. Đây là Phần 1. Phương sai của $Z_k$ là tổng của các phương sai (@prop:indep-variance-pairwise), và mỗi phương sai này không vượt quá $2^{-k}$. Vậy $\operatorname{Var}(Z_k) \leq \mu$. Theo @thm:chebyshev-inequality, ta có
$$ \Pr[Z_k = 0] \leq \Pr[|Z_k - \mu| \geq \mu] \leq \frac{\operatorname{Var}(Z_k)}{\mu^2} \leq \frac{1}{\mu} \leq \frac18 $$
trong Phần 2.
:::

Với các kích thước nằm giữa $\frac18 \cdot 2^k$ và $8 \cdot 2^k$, bổ đề không nói gì. Vậy phép thử tìm được $|T|$ sai khác không quá một thừa số hằng. Một mẹo làm cho thừa số này nhỏ đi. Nếu ta biết $|T|$ sai khác không quá một thừa số $c$, và $T = S^\ell$ là tập tất cả các danh sách gồm $\ell$ phần tử của $S$, thì $|T| = |S|^\ell$, và ta biết $|S|$ sai khác không quá thừa số $c^{1/\ell}$.

## Định lý Stockmeyer

::: theorem thm:shrp-stockmeyer (Stockmeyer) {lean="none: Mathlib chưa có lớp nào gồm các hàm đếm và chưa có máy với lời sấm trong NP"}
Cho $f \in \mathrm{\#P}$, và cho $p \geq 1$ là một đa thức. Có một máy xác suất chạy trong thời gian đa thức với một lời sấm trong $\mathrm{NP}$, sao cho với mỗi $x$ có độ dài $n$, máy đưa ra một số hữu tỉ $F$ thỏa mãn
$$ \left( 1 - \frac{1}{p(n)} \right) f(x) \leq F \leq \left( 1 + \frac{1}{p(n)} \right) f(x) $$ {#eq:shrp-stockmeyer}
với xác suất ít nhất là $1 - 2^{-n}$.
:::

::: proof
Gọi $m = q(n)$ là độ dài của các chứng chỉ. Ta có thể giả sử $m \geq 1$, vì ta có thể đặt chữ cái $0$ trước mỗi chứng chỉ. Cho $B \in \mathrm{P}$ là tập ứng với $f$, và đặt $S = \{y \in \{0, 1\}^m : \langle x, y \rangle \in B\}$. Vậy $f(x) = |S|$. Viết $p$ thay cho $p(n)$.

*Số không.* Máy hỏi xem $S$ có rỗng không. Nếu $S$ rỗng, máy trả lời $F = 0$, và câu trả lời này là chính xác. Từ đây trở đi $|S| \geq 1$.

*Các phép thử.* Đặt $\ell = 12 p$, $M = m \ell$ và $T = S^\ell \subseteq \{0, 1\}^M$. Với mỗi $k \in \{1, \dots, M + 3\}$, máy làm $t = 4 (M + 3 + n)$ phép thử độc lập. Trong một phép thử, máy chọn $k$ phương trình ngẫu nhiên cho $M$ bit và hỏi có từ nào của $T$ thỏa mãn các phương trình này không. Đây là một câu hỏi đặt cho một tập trong $\mathrm{NP}$, vì chứng chỉ chính là từ đó. Câu hỏi chứa $x$, $1^{\ell}$ và $k (M + 1)$ bit của các phương trình.

*Bỏ phiếu.* Ta gọi $k$ là *thấp* nếu $|T| \geq 8 \cdot 2^k$, và là *cao* nếu $|T| \leq \frac18 \cdot 2^k$. Với một $k$ thấp, một phép thử trả lời “không” với xác suất không vượt quá $\frac18$, và với một $k$ cao, phép thử trả lời “có” với xác suất không vượt quá $\frac18$. Theo @thm:hoeffding, ít nhất một nửa trong $t$ phép thử sai với xác suất không vượt quá
$$ \exp \left( - \frac{2 (\frac38 t)^2}{t} \right) = \exp \left( - \frac{9 t}{32} \right) = \exp \left( - \frac98 (M + 3 + n) \right) . $$
Có $M + 3$ giá trị của $k$, và $M + 3 \leq \exp(M + 3)$. Vậy với xác suất ít nhất là $1 - 2^{-n}$, đa số trả lời đúng cùng một lúc cho mọi $k$ thấp và mọi $k$ cao. Từ đây trở đi ta giả sử điều này xảy ra.

*Câu trả lời “không” đầu tiên.* Gọi $k^*$ là số $k$ nhỏ nhất mà “có” không chiếm đa số. Số này tồn tại: $k = M + 3$ là cao, vì $|T| \leq 2^M$. Số $k^*$ không thấp, nên $|T| < 8 \cdot 2^{k^*}$. Nếu $k^* \geq 2$, thì $k^* - 1$ không cao, nên $|T| > \frac{1}{16} \cdot 2^{k^*}$. Với $k^* = 1$, điều này đúng vì $|T| \geq 1$.

*Căn.* Đặt $R = 2^{k^* / \ell}$. Lấy căn bậc $\ell$ trong hai cận, ta được
$$ 2^{-3/\ell} \, |S| < R < 2^{4/\ell} \, |S| . $$ {#eq:shrp-root}
Vì $2^t \leq 1 + t$ với $0 \leq t \leq 1$, thừa số bên phải không vượt quá $1 + \frac{1}{3p}$. Ngoài ra $2^{-3/\ell} = 2^{-1/(4p)} \geq 1 - \frac{1}{4p}$, vì $2^{-t} \geq 1 - t$ với $t \geq 0$.

*Làm tròn.* Gọi $j$ là số nhỏ nhất với $2^j \geq 2p$, và gọi $F$ là bội nhỏ nhất của $2^{-j}$ với $F^\ell \geq 2^{k^*}$. Tìm kiếm nhị phân với các số nguyên có độ dài đa thức tìm được $F$. Vì $R \geq 1$, ta có $R \leq F \leq R + \frac{1}{2p} \leq (1 + \frac{1}{2p}) R$. Vậy
$$ F \leq \left( 1 + \frac{1}{2p} \right) \left( 1 + \frac{1}{3p} \right) |S| \leq \left( 1 + \frac{1}{p} \right) |S| , \qquad F \geq \left( 1 - \frac{1}{4p} \right) |S| . $$
:::

::: example ex:shrp-stockmeyer (Một tập có 1000 phần tử)
Cho $|S| = 1000$. Với $\ell = 1$, các giá trị $k \leq 6$ là thấp, vì $8 \cdot 2^6 = 512$, và các giá trị $k \geq 13$ là cao, vì $\frac18 \cdot 2^{13} = 1024$. Vậy $k^*$ nằm giữa $7$ và $13$, còn $R$ nằm giữa $128$ và $8192$.

Với $\ell = 120$, ta có $\log |T| \approx 1195.9$. Các giá trị $k \leq 1192$ là thấp và các giá trị $k \geq 1199$ là cao. Vậy $1193 \leq k^* \leq 1199$, và $R$ nằm giữa $983$ và $1019$. Sai lệch so với $|S|$ không vượt quá $2$ phần trăm.
:::

## Mức thứ ba

Một lượng từ có thể chọn các phương trình thay cho các đồng xu, và một lượng từ thứ hai có thể kiểm tra các phương trình đó. Có một máy tất định chạy trong thời gian đa thức với một lời sấm trong $\Sigma_2^p$ mà với mỗi $x$ tìm được một số $F$ thỏa mãn @eq:shrp-stockmeyer. Chứng minh là @exr:shrp-third-level. Vậy việc đếm gần đúng thuộc về mức thứ ba.

@fig:shrp-scale so sánh hai cách đếm, với $\Delta_3^p = \mathrm{P}^{\Sigma_2^p}$.

::: figure fig:shrp-scale {fig=d14-shrp-scale width=0.95}
Các lớp từ trái sang phải, mỗi lớp là tập con của lớp tiếp theo. Một máy có sức mạnh của $\Delta_3^p$ đếm gần đúng. Các số đếm chính xác là lời sấm của $\mathrm{P}^{\mathrm{\#P}}$, và lớp này chứa toàn bộ hệ phân cấp.
:::

Bao hàm cuối cùng trong hình đúng vì $\mathrm{P}^{\mathrm{\#P}} = \mathrm{P}^{\mathrm{PP}}$ (@exr:shrp-pp-oracle) và $\mathrm{PP} \subseteq \mathrm{PSPACE}$ (@prop:bppr-pp).

::: check chk:shrp-approximate
1. Vì sao máy hỏi xem $S$ có rỗng không trước tất cả các bước khác? Bước nào của chứng minh dùng $|S| \geq 1$?
2. Cho $p = 1$, $m = 5$ và $n = 10$. Các số $\ell$, $M$ và $t$ bằng bao nhiêu, và máy làm các phép thử với bao nhiêu giá trị của $k$?
3. Giả sử ta biết $|T|$ sai khác không quá thừa số $8$ và dùng $\ell = 1$. Khi đó ta biết $|S|$ sai khác không quá thừa số nào? Với $\ell = 3$ thì là thừa số nào?
:::
