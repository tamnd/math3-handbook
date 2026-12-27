---
title: "Lẻ và chẵn"
source: content/D14-computational-complexity/07-counting-complexity/06-shrp-parity.md
source_hash: "e5c682a7"
translator: agent
reviewed_by: ""
---

Chỉ lấy chữ số nhị phân cuối cùng của một số đếm. Câu hỏi “số chứng chỉ có lẻ không?” có những quy tắc tốt hơn câu hỏi “có một chứng chỉ không?”.

::: definition def:shrp-parity (Lớp ⊕P) {lean="none: Mathlib chưa có lớp nào gồm các hàm đếm"}
[[parity-p-class|**Lớp ⊕P**]] là tập tất cả các tập $A \subseteq \{0, 1\}^*$ mà có một hàm $f \in \mathrm{\#P}$ sao cho $x \in A$ khi và chỉ khi $f(x)$ là số lẻ. Trong các công thức, ta viết $\mathrm{\oplus P}$.
:::

Vậy $\mathrm{P} \subseteq \mathrm{\oplus P}$: lấy $f(x) = 1$ với $x \in A$ và $f(x) = 0$ trong trường hợp còn lại. Theo @thm:shrp-sharp-sat, mỗi tập trong $\mathrm{\oplus P}$ quy dẫn được về tập các công thức 3-CNF có số phép gán thỏa mãn là số lẻ.

## Tổng và tích của các số đếm

::: lemma lem:shrp-closure (Các quy tắc cho #P) {lean="none: Mathlib chưa có lớp nào gồm các hàm đếm"}
Cho $f, g \in \mathrm{\#P}$, cho $q$ là một đa thức, và cho $h \colon \{0, 1\}^* \to \{0, 1\}^*$ tính được trong thời gian đa thức.

1. Các hàm $f + g$, $f \cdot g$ và $x \mapsto f(h(x))$ thuộc $\mathrm{\#P}$.
2. Các hàm
$$ x \mapsto \sum_{y \in \{0, 1\}^{q(|x|)}} f(\langle x, y \rangle) \qquad \text{và} \qquad x \mapsto \prod_{i=1}^{q(|x|)} f(\langle x, 1^i \rangle) $$
thuộc $\mathrm{\#P}$.
:::

::: proof
Một chứng chỉ có thể có độ dài tùy ý không vượt quá một đa thức cố định, vì ta có thể viết thêm cho đủ độ dài như trong @sec:shrp-class. Tổng và tích của hai hàm là @exr:shrp-sums. Một chứng chỉ cho $f(h(x))$ là một chứng chỉ của $f$ cho từ $h(x)$. Trong Phần 2, một chứng chỉ cho tổng là một cặp gồm một từ $y$ và một chứng chỉ của $f$ cho $\langle x, y \rangle$. Một chứng chỉ cho tích là một danh sách có một chứng chỉ của $f$ cho mỗi $\langle x, 1^i \rangle$. Các danh sách có độ dài đa thức, và một máy kiểm tra được chúng trong thời gian đa thức.
:::

Tổng trong Phần 2 có $2^{q(|x|)}$ số hạng, nhưng tích chỉ được có số thừa số không vượt quá một đa thức.

::: proposition prop:shrp-parity-rules (Các quy tắc cho ⊕P) {lean="none: Mathlib chưa có lớp nào gồm các hàm đếm"}
Cho $A \in \mathrm{\oplus P}$, và cho $q$ là một đa thức. Khi đó các tập sau thuộc $\mathrm{\oplus P}$:

1. phần bù của $A$;
2. tập tất cả các $x$ sao cho $\langle x, 1^i \rangle \in A$ với mọi $i \in \{1, \dots, q(|x|)\}$;
3. tập tất cả các $x$ sao cho $\langle x, 1^i \rangle \in A$ với một $i \in \{1, \dots, q(|x|)\}$ nào đó.
:::

::: proof
Cho $f$ là hàm ứng với $A$. Số $f(x) + 1$ là lẻ khi và chỉ khi $f(x)$ là chẵn. Đây là Phần 1. Một tích là lẻ khi và chỉ khi mọi thừa số của tích đều lẻ. Vậy hàm $\prod_i f(\langle x, 1^i \rangle)$ ứng với tập trong Phần 2. Với Phần 3, lấy
$$ 1 + \prod_{i=1}^{q(|x|)} \left( 1 + f(\langle x, 1^i \rangle) \right) . $$ {#eq:shrp-or}
Số này lẻ khi và chỉ khi có ít nhất một thừa số chẵn, nghĩa là có ít nhất một số $f(\langle x, 1^i \rangle)$ lẻ. Tất cả các hàm này thuộc $\mathrm{\#P}$ theo @lem:shrp-closure.
:::

::: example ex:shrp-parity (Ba số đếm)
Với các số đếm $2, 6, 4$, biểu thức @eq:shrp-or là $1 + 3 \cdot 7 \cdot 5 = 106$, một số chẵn. Với các số đếm $2, 3, 4$, biểu thức này là $1 + 3 \cdot 4 \cdot 5 = 61$, một số lẻ, vì $3$ là số lẻ.
:::

## Một lượng từ

Nếu một tập có hai phần tử, thì tính chẵn lẻ không nhận ra chúng. Nhưng các phương trình ngẫu nhiên thường để lại đúng một phần tử, và khi đó số đếm là lẻ. Nếu ta thử nhiều hệ phương trình, thì với xác suất cao có một hệ làm được như vậy, và @eq:shrp-or phát hiện ra điều đó.

::: lemma lem:shrp-quantifier (Một lượng từ trở thành tính chẵn lẻ) {lean="none: một mệnh đề về một lớp các hàm đếm và các từ ngẫu nhiên"}
Cho $C \in \mathrm{\oplus P}$, và cho $p, q, a$ là các đa thức với $q \geq 1$. Có một tập $D \in \mathrm{\oplus P}$ và một đa thức $r$ với tính chất sau. Cho $x \in \{0, 1\}^n$ và $v \in \{0, 1\}^{p(n)}$. Khi đó hai mệnh đề
$$ \exists y \in \{0, 1\}^{q(n)} \; \langle \langle x, v \rangle, y \rangle \in C \qquad \text{và} \qquad \langle \langle x, v \rangle, w \rangle \in D $$
cùng đúng hoặc cùng sai với mọi $w \in \{0, 1\}^{r(n)}$, trừ một tỉ lệ không vượt quá $2^{-a(n)}$.
:::

::: proof
Viết $q = q(n)$, và đặt $\ell = 8 q \cdot a(n)$. Nếu $a(n) = 0$, thì khẳng định là hiển nhiên, vì tỉ lệ được phép là $1$. Từ $w$ chứa các đồng xu cho $\ell$ phép thử độc lập. Phép thử $i$ chọn ngẫu nhiên một số $k \in \{2, \dots, q + 1\}$ và $k$ phương trình ngẫu nhiên cho $q$ bit, như trong chứng minh của @thm:shrp-valiant-vazirani. Cần không quá $q + 2$ đồng xu để có số $k$, và $(q + 1)^2$ đồng xu là đủ cho các phương trình. Vậy cho $w$ có $r(n) = \ell \, (q + 2 + (q + 1)^2)$ chữ cái. Một phép thử không nhất thiết phải dùng hết các đồng xu của mình.

Cho $f \in \mathrm{\#P}$ là hàm ứng với $C$, gọi $S$ là tập tất cả các $y$ có độ dài $q$ với $\langle \langle x, v \rangle, y \rangle \in C$, và đặt
$$ g_i = \sum_{y} f(\langle \langle x, v \rangle, y \rangle) \qquad \text{theo mọi } y \in \{0, 1\}^q \text{ thỏa mãn các phương trình của phép thử } i . $$
Một số hạng là lẻ khi và chỉ khi $y \in S$. Vậy $g_i$ có cùng tính chẵn lẻ với số phần tử còn lại của $S$ trong phép thử $i$. Gọi $D$ là tập tất cả các $\langle \langle x, v \rangle, w \rangle$ sao cho có ít nhất một số $g_i$ là lẻ.

Nếu $S$ rỗng, thì mọi $g_i$ đều chẵn, với mỗi $w$. Nếu $S$ khác rỗng, thì phép thử $i$ để lại đúng một phần tử với xác suất ít nhất là $\frac{1}{8q}$, và khi đó $g_i$ là lẻ. Các phép thử là độc lập, nên mọi $g_i$ cùng chẵn với xác suất không vượt quá
$$ \left( 1 - \tfrac{1}{8q} \right)^{\ell} \leq \exp \left( - \frac{\ell}{8q} \right) = \exp(-a(n)) \leq 2^{-a(n)} . $$

Còn phải thấy rằng $D \in \mathrm{\oplus P}$. Hàm có giá trị $f(\langle \langle x, v \rangle, y \rangle)$ nếu $y$ thỏa mãn các phương trình của phép thử $i$ của $w$, và có giá trị $0$ trong trường hợp còn lại, thuộc $\mathrm{\#P}$: một máy kiểm tra các phương trình và chứng chỉ. Theo @lem:shrp-closure, tổng $g_i$ theo $y$ thuộc $\mathrm{\#P}$, xem như một hàm của $x$, $v$, $w$ và $1^i$. Phần 3 của @prop:shrp-parity-rules cho ta phép tuyển theo $i$. Các cận của miền chạy trong những quy tắc này là các đa thức theo độ dài của cả từ. Vì vậy ta cho $y$ chạy qua các từ dài hơn, và chỉ tính những từ được tạo thành từ một từ có độ dài $q(n)$ bằng cách viết thêm các chữ số không. Với $i > \ell$, ta đặt $g_i = 0$.
:::

## Từng mức một

::: theorem thm:shrp-ph-parity (Hệ phân cấp và tính chẵn lẻ) {lean="none: Mathlib chưa có hệ phân cấp đa thức"}
Cho $A \in \mathrm{PH}$, và cho $a$ là một đa thức. Có một tập $B \in \mathrm{\oplus P}$ và một đa thức $r$ sao cho với mỗi $x$, sự tương đương $x \in A \iff \langle x, w \rangle \in B$ đúng với mọi từ $w \in \{0, 1\}^{r(|x|)}$, trừ một tỉ lệ không vượt quá $2^{-a(|x|)}$.

Vậy $\mathrm{PH} \subseteq \mathrm{BPP}^{\mathrm{\oplus P}}$, và một câu hỏi đặt cho lời sấm là đủ.
:::

Chứng minh loại bỏ các lượng từ từ trong ra ngoài. Ở mỗi mức, các đồng xu phải tốt cùng một lúc cho mọi giá trị của các biến bên ngoài.

::: proof
Ta chứng minh khẳng định cho mọi tập trong $\Sigma_k^p \cup \Pi_k^p$ và mọi đa thức $a$, bằng quy nạp theo $k$. Với $k = 0$, tập $A$ thuộc $\mathrm{P}$. Gọi $B$ là tập tất cả các $\langle x, w \rangle$ với $x \in A$ và $|w| = 1$. Khi đó không có sai số nào.

Giả sử khẳng định đúng với $k$. Nếu khẳng định đúng cho $A$, thì khẳng định đúng cho phần bù của $A$, với phần bù của $B$ (@prop:shrp-parity-rules). Vậy chỉ cần xét $A \in \Sigma_{k+1}^p$. Ta tách lượng từ đầu tiên ra. Theo @def:phie-hierarchy và Phần 1 của @prop:phie-rules, có một đa thức $q \geq 1$ và một tập $A' \in \Pi_k^p$ sao cho với mọi $x$ có độ dài $n$
$$ x \in A \iff \exists y \in \{0, 1\}^{q(n)} \; \langle x, y \rangle \in A' . $$

*Mức bên trong.* Gọi $a'$ là đa thức $a + q + 1$ với mọi hệ số được thay bằng giá trị tuyệt đối. Khi đó $a'(m) \geq a(n) + q(n) + 1$ với mọi $m \geq n$. Giả thiết quy nạp cho $A'$ và $a'$ cho ta một tập $B' \in \mathrm{\oplus P}$. Mọi từ $z = \langle x, y \rangle$ đều có độ dài $2n + 2 + q(n) \geq n$. Vậy các từ $v$ ứng với chúng có cùng một độ dài $p(n)$. Với mỗi $y$, hai mệnh đề $z \in A'$ và $\langle z, v \rangle \in B'$ không khớp nhau với một tỉ lệ không vượt quá $2^{-a(n) - q(n) - 1}$ trong tất cả các $v$. Có $2^{q(n)}$ từ $y$. Theo cận hợp, tỉ lệ các $v$ sai với ít nhất một $y$ không vượt quá $2^{-a(n) - 1}$. Với mỗi $v$ khác, ta có $x \in A$ khi và chỉ khi có một $y \in \{0, 1\}^{q(n)}$ với $\langle \langle x, y \rangle, v \rangle \in B'$.

*Lượng từ bên ngoài.* Gọi $C$ là tập tất cả các $\langle \langle x, v \rangle, y \rangle$ với $\langle \langle x, y \rangle, v \rangle \in B'$. Tập này thuộc $\mathrm{\oplus P}$ theo @lem:shrp-closure. Áp dụng @lem:shrp-quantifier cho $C$ và đa thức $a + 1$, ta được $D \in \mathrm{\oplus P}$ và các từ $w$ có độ dài $r(n)$. Gọi $B$ là tập tất cả các $\langle x, vw \rangle$ với $|v| = p(|x|)$, $|w| = r(|x|)$ và $\langle \langle x, v \rangle, w \rangle \in D$. Với một từ ngẫu nhiên $vw$, phần đầu sai với xác suất không vượt quá $2^{-a(n)-1}$, và với mỗi $v$ tốt, phần thứ hai sai với xác suất không vượt quá $2^{-a(n)-1}$. Tổng của hai xác suất này không vượt quá $2^{-a(n)}$.

*Lớp.* Với $a = 2$, xác suất sai không vượt quá $\frac14$. Một máy chọn $w$ bằng các đồng xu của mình rồi hỏi có phải $\langle x, w \rangle \in B$ không.
:::

::: pitfall pit:shrp-parity-permanent (Vĩnh thức theo môđun 2 là dễ)
Theo môđun $2$, không có sự khác nhau giữa $1$ và $-1$. Vậy vĩnh thức theo môđun $2$ chính là định thức theo môđun $2$, và phép khử tìm được giá trị này trong thời gian đa thức (@exr:shrp-mod-two). Điều này không đưa $\mathrm{\oplus P}$ vào $\mathrm{P}$: số $4^{3m} s$ của @thm:shrp-valiant luôn là số chẵn, và tính chẵn lẻ của $s$ bị mất.
:::

::: check chk:shrp-parity
1. Một công thức có $6$ phép gán thỏa mãn. Sau một phương trình ngẫu nhiên, còn lại $3$ phép gán. Tính chẵn lẻ cho biết gì trước và sau phương trình đó?
2. Một tích gồm $2^n$ thừa số $f_i$ là lẻ khi và chỉ khi mọi thừa số đều lẻ. Vậy vì sao Phần 2 của @prop:shrp-parity-rules vẫn chỉ cho phép số thừa số không vượt quá một đa thức?
3. Trong chứng minh của @thm:shrp-ph-parity, vì sao ta cần một $v$ tốt cho mọi $y$? Chứng minh sẽ hỏng ở chỗ nào nếu sai số là $\frac13$ với mỗi $y$?
:::
