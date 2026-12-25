---
title: "Các mở rộng bậc p"
source: content/T5-local-fields/10-positive-characteristic/03-lpos-artin-schreier.md
source_hash: "721f24c4"
translator: agent
reviewed_by: ""
---

Trong mục này, $K = \mathbb{F}_q((t))$ với $q = p^f$. Với $n$ nguyên tố cùng nhau với $p$, chỉ có hữu hạn mở rộng bậc $n$ trong $\bar K$ (@thm:lunr-finitely-many). Bây giờ ta xét bậc $p$, trường hợp mà định lý đó không nói gì.

## Mở rộng không tách được

::: proposition prop:lpos-inseparable (Một mở rộng không tách được) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Trường $K$ có đúng một mở rộng không tách được bậc $p$ trong $\bar K$. Mở rộng đó là $K(\sqrt[p]t) = \mathbb{F}_q((\sqrt[p]t))$, và nó gồm các căn bậc $p$ của mọi phần tử của $K$.
:::

::: proof
Cho $L/K$ là một mở rộng không tách được bậc $p$. Các phần tử tách được của $L$ lập thành một trường $L_s$ có bậc là ước của $p$. Trường này khác $L$, nên $L_s = K$. Với $y \in L$, một lũy thừa $y^{p^m}$ nào đó tách được trên $K$, nên nó thuộc $K$. Nếu $m$ là số nhỏ nhất như vậy thì $x^{p^m} - y^{p^m}$ bất khả quy trên $K$, và $p^m \leq p$. Vậy $y^p \in K$ với mọi $y \in L$. Do đó $L \subseteq K^{1/p}$, trong đó vế phải là trường gồm mọi căn bậc $p$ của các phần tử của $K$.

Mỗi phần tử của $\mathbb{F}_q$ là một lũy thừa bậc $p$. Vậy $(\sum a_it^i)^{1/p} = \sum a_i^{1/p}(\sqrt[p]t)^i$, và $K^{1/p} = \mathbb{F}_q((\sqrt[p]t))$. Trường này có bậc $p$ trên $K$, vì $x^p - t$ là một đa thức Eisenstein. Vậy $L = K^{1/p}$.
:::

Một trường hoàn chỉnh không có mở rộng không tách được nào, và $K$ gần với điều này tới mức tối đa có thể đối với một trường không hoàn chỉnh. Trường mới lại là một trường các chuỗi Laurent trên $\mathbb{F}_q$.

## Các mở rộng cyclic

Với $y \in \bar K$, ta viết $\wp(y) = y^p - y$. Trong đặc số $p$, đây là một đồng cấu giữa các nhóm cộng, có hạt nhân $\mathbb{F}_p$. Theo @prop:kumm-artin-schreier, các mở rộng cyclic bậc $p$ của $K$ là các trường $K(y)$ với $\wp(y) = a$, trong đó $a \in K$ không thuộc $\wp(K)$. Phần tử $y + b$ với $b \in K$ sinh ra cùng một trường và ứng với $a + \wp(b)$. Vì vậy ta tìm một đại diện đơn giản trong mỗi lớp của $K/\wp(K)$.

Ta cố định một phần tử $c_0 \in \mathbb{F}_q$ với $\operatorname{Tr}_{\mathbb{F}_q/\mathbb{F}_p}(c_0) = 1$. Khi $q = p$, ta lấy $c_0 = 1$. Một phần tử của $K$ được gọi là *rút gọn* nếu nó có dạng
$$ a = jc_0 + \sum_{m > 0,\ p \nmid m} a_mt^{-m} , \qquad 0 \leq j < p , \quad a_m \in \mathbb{F}_q , $$ {#eq:lpos-reduced}
trong đó chỉ có hữu hạn $a_m \neq 0$.

::: theorem thm:lpos-artin-schreier (Các mở rộng cyclic bậc $p$) {lean="none: Mathlib không có lý thuyết Artin-Schreier cho các trường chuỗi Laurent"}
Cho $K = \mathbb{F}_q((t))$.

1. Mỗi lớp của $K/\wp(K)$ chứa đúng một phần tử rút gọn.
2. Với các phần tử rút gọn $a, b \neq 0$, hai phương trình $y^p - y = a$ và $y^p - y = b$ cho cùng một trường khi và chỉ khi $b = ia$ với một $i \in \mathbb{F}_p^\times$ nào đó.
3. Cho $a \neq 0$ là một phần tử rút gọn, và cho $L = K(y)$ với $y^p - y = a$. Nếu $a = jc_0$ thì $L/K$ không phân nhánh. Nếu $a$ có cực điểm cấp $m > 0$ thì $L/K$ phân nhánh hoàn toàn với điểm nhảy duy nhất $m$, và
$$ d(L/K) = (p - 1)(m + 1) . $$ {#eq:lpos-different}
:::

::: proof
*Phần 1, sự tồn tại.* Ta loại dần các số hạng của $a = \sum_{i \geq -N} a_it^i$ từ trái sang phải.

- Cho $m > 0$ và $a_{-pm} \neq 0$. Ta chọn $c \in \mathbb{F}_q$ với $c^p = a_{-pm}$. Khi đó $a - \wp(ct^{-m})$ có số hạng $ct^{-m}$ thay cho $a_{-pm}t^{-pm}$. Các số hạng khác không thay đổi. Sau hữu hạn bước, không còn số hạng nào có cực điểm với cấp chia hết cho $p$.
- Phần $b = \sum_{i > 0} a_it^i$ thuộc $\wp(K)$. Thật vậy, $z = -\sum_{n \geq 0} b^{p^n}$ hội tụ vì $v_K(b^{p^n}) \geq p^n$, và $\wp(z) = -\sum_{n \geq 1} b^{p^n} + \sum_{n \geq 0} b^{p^n} = b$.
- Gọi $j$ là vết của $a_0$. Khi đó $a_0 - jc_0$ có vết $0$. Theo dạng cộng của Định lý 90 của Hilbert (@thm:kumm-hilbert90), nó bằng $z - z^p$ với một $z \in \mathbb{F}_q$ nào đó, tức là bằng $\wp(-z)$.

*Phần 1, tính duy nhất.* Hiệu của hai phần tử rút gọn có dạng $b = jc_0 + \sum b_mt^{-m}$ với $p \nmid m$, trong đó $j$ là một số nguyên. Giả sử $b = \wp(y)$ với $y \in K$. Nếu $v_K(y) < 0$ thì $v_K(b) = p\,v_K(y)$ là số âm và chia hết cho $p$. Nhưng $b$ không có cực điểm với cấp như vậy. Vậy $v_K(y) \geq 0$, và $b = jc_0$. Gọi $\bar y$ là lớp của $y$ trong $\mathbb{F}_q$. Khi đó $jc_0 = \bar y^p - \bar y$ có vết $0$. Vậy $p \mid j$ và $b = 0$.

*Phần 2.* Theo phần 1, một phần tử rút gọn $a \neq 0$ không thuộc $\wp(K)$, nên $K(y)$ là mở rộng cyclic bậc $p$ theo @prop:kumm-artin-schreier. Nếu $b = ia$ thì $iy$ là một nghiệm của $x^p - x - b$. Bây giờ cho $L = K(y) = K(z)$ với $\wp(y) = a$ và $\wp(z) = b$. Gọi $\sigma$ là tự đẳng cấu với $\sigma(y) = y + 1$. Khi đó $\sigma(z) = z + i$ với $i \in \mathbb{F}_p$, và $i \neq 0$ vì $z \notin K$. Vậy $\sigma$ cố định $z - iy$, nên phần tử này thuộc $K$, và $b - ia = \wp(z - iy)$. Phần tử $ia$ tương đương với một phần tử rút gọn có các số hạng cực điểm $ia_mt^{-m}$ và hằng số $(ij \bmod p)c_0$. Trong đặc số $p$, đây chính là $ia$. Theo tính duy nhất, $b = ia$.

*Phần 3.* Cho $a = jc_0$. Vết của nó khác $0$, nên $x^p - x - a$ không có nghiệm trong $\mathbb{F}_q$. Theo @prop:kumm-artin-schreier, đa thức này bất khả quy trên $\mathbb{F}_q$. Lớp của $y$ là một nghiệm của nó, nên bậc thặng dư bằng $p$ và mở rộng của trường thặng dư tách được.

Cho $a$ có cực điểm cấp $m > 0$, và đặt $e = e(L/K)$. Khi đó $v_L(y) < 0$, và $p\,v_L(y) = v_L(a) = -em$. Vì $p \nmid m$ nên $p \mid e$. Vậy $e = p$ và $v_L(y) = -m$. Tồn tại các số nguyên $r$ và $s$ với $-mr + ps = 1$, và $\Pi = y^rt^s$ là một phần tử đơn trị hóa. Cho $\sigma(y) = y + i$ với $i \in \mathbb{F}_p^\times$. Khi đó
$$ \frac{\sigma(\Pi)}\Pi = \Bigl( 1 + \frac iy \Bigr)^r = 1 + \frac{ri}y + \cdots , $$ {#eq:lpos-break}
và các số hạng tiếp theo chia hết cho $y^{-2}$. Ngoài ra $p \nmid r$, vì $-mr \equiv 1 \pmod p$. Vậy $\frac{\sigma(\Pi)}\Pi$ thuộc $U_L^{(m)}$ và không thuộc $U_L^{(m + 1)}$. Theo phần 6 của @prop:lrmg-lower, mỗi $\sigma \neq 1$ đều thuộc $G_m$ và không thuộc $G_{m + 1}$. Vậy $m$ là điểm nhảy duy nhất. Công thức Hilbert (@thm:ldif-hilbert) có $m + 1$ số hạng bằng $p - 1$, và tổng của chúng cho @eq:lpos-different.
:::

::: example ex:lpos-three-right-sides (Ba vế phải)
Cho $K = \mathbb{F}_2((t))$. Các phần tử $t^{-1}$ và $t^{-3}$ là các phần tử rút gọn. Vậy $y^2 + y = t^{-1}$ có điểm nhảy $1$ và số mũ $2$, còn $y^2 + y = t^{-3}$ có điểm nhảy $3$ và số mũ $4$. Phần tử $t^{-2}$ không phải là phần tử rút gọn. Ta có $\wp(t^{-1}) = t^{-2} + t^{-1}$, nên $t^{-2}$ tương đương với $t^{-1}$. Phương trình $y^2 + y = t^{-2}$ lại cho trường thứ nhất, với $y + t^{-1}$ thay cho $y$. Một phép rút gọn dài hơn được vẽ trong @fig:lpos-reduction.
:::

::: figure fig:lpos-reduction {fig=t5-lpos-reduction width=0.95}
Phép rút gọn của $a = t^{-6} + t^{-4} + t^{-1} + 1$ trên $\mathbb{F}_2$. Trong mỗi bước, một số hạng có cực điểm cấp chẵn được thay bằng một số hạng có cấp bằng một nửa. Hai số hạng bằng nhau triệt tiêu nhau. Kết quả là $t^{-3} + 1$. Vậy điểm nhảy là $3$, mặc dù $a$ có cực điểm cấp $6$.
:::

::: pitfall pit:lpos-break (Cấp của cực điểm không phải là điểm nhảy)
Cấp của cực điểm của $a$ là điểm nhảy chỉ khi nó nguyên tố cùng nhau với $p$. Với $a = t^{-p^2}$, phần tử rút gọn là $t^{-1}$, và điểm nhảy là $1$. Trên một trường thặng dư không hoàn chỉnh, hệ số $a_{-pm}$ có thể không có căn bậc $p$. Khi đó phép rút gọn dừng lại sớm hơn, và định lý không còn đúng.
:::

::: corollary cor:lpos-infinitely-many (Vô số mở rộng) {lean="none: chứng minh cần sự phân loại các mở rộng Artin-Schreier, mà thư viện này chưa phát biểu"}
Trường $K$ có vô số mở rộng cyclic bậc $p$ trong $\bar K$. Với mỗi $m \geq 1$ thỏa mãn $p \nmid m$, có một mở rộng như vậy với điểm nhảy $m$.
:::

::: proof
Phần tử $t^{-m}$ là một phần tử rút gọn, và các $m$ khác nhau cho các điểm nhảy khác nhau.
:::

Trên một mở rộng hữu hạn $K$ của $\mathbb{Q}_p$, điều này không thể xảy ra. Cho $L/K$ là một mở rộng cyclic bậc $p$, phân nhánh hoàn toàn, với điểm nhảy $m$. Theo công thức Hilbert và cận trong @thm:ldif-exponent, ta có
$$ (p - 1)(m + 1) = d(L/K) \leq p - 1 + v_L(p) = p - 1 + pe_K , \qquad \text{nên} \qquad m \leq \frac{p\,e_K}{p - 1} . $$ {#eq:lpos-break-bound}
Với $K = \mathbb{Q}_p$ và $p$ lẻ, chỉ còn lại $m = 1$, và với $K = \mathbb{Q}_2$, các điểm nhảy là $1$ và $2$. Khi $e_K$ tăng, cận này tiến tới vô cùng. Trong đặc số $p$, ta có $e_K = v_K(p) = \infty$, và không có cận nào. Trong @fig:lpos-breaks, hai trường hợp được đặt cạnh nhau.

::: figure fig:lpos-breaks {fig=t5-lpos-breaks width=0.95}
Các điểm nhảy của các mở rộng cyclic bậc $p$ phân nhánh hoàn toàn, với $p = 2$, $3$ và $5$. Các ô vuông đặc là các điểm nhảy trên $\mathbb{Q}_p$, còn các vòng tròn rỗng là các điểm nhảy trên $\mathbb{F}_p((t))$. Các vòng tròn kéo dài mãi và bỏ qua các bội của $p$. Điểm nhảy $2$ đối với $\mathbb{Q}_2$ là một bội của $p$.
:::

Trên trường toàn cục $F = \mathbb{F}_q(t)$, các phương trình này cũng có một tính chất mới. Mở rộng của $F$ cho bởi $y^p - y = t$ không phân nhánh tại mỗi $P$, vì modulo $P$ đa thức $x^p - x - t$ có đạo hàm $-1$ và không có nghiệm bội. Tại $\infty$, phần tử $t = (1/t)^{-1}$ là một phần tử rút gọn, và điểm nhảy là $1$. Vậy một chỗ là đủ cho một mở rộng phân nhánh, và với $y^p - y = t^m$ và $p \nmid m$ ta có vô số mở rộng bậc $p$ chỉ phân nhánh tại $\infty$. Đối với các trường số, @thm:ldif-finite loại trừ điều này.

::: check chk:lpos-artin-schreier
1. Hãy đưa $t^{-9} + t^{-3} + 2$ trên $\mathbb{F}_3((t))$ về dạng rút gọn. Điểm nhảy và số mũ của iđêan sai phân bằng bao nhiêu?
2. Trường $\mathbb{F}_3((t))$ có bao nhiêu mở rộng cyclic bậc $3$ với điểm nhảy $m \leq 2$? Hãy đếm cả mở rộng không phân nhánh.
3. Mở rộng của $\mathbb{F}_p((t))$ cho bởi $y^p - y = t^{-1} + t$ có bằng mở rộng cho bởi $y^p - y = t^{-1}$ không?
:::
