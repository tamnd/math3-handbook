---
title: "Mở rộng không phân nhánh cực đại"
source: content/T5-local-fields/06-unramified-ramified/04-lunr-maximal.md
source_hash: "8ae855e0"
translator: agent
reviewed_by: ""
---

Ta có thể đặt mọi mở rộng không phân nhánh của $K$ vào một trường không? Để làm điều này, ta cần biết rằng trường hợp thành của các mở rộng không phân nhánh là không phân nhánh.

::: proposition prop:lunr-composite (Tháp mở rộng và trường hợp thành) {lean="none: thư viện này chưa phát biểu các phần về hợp của hai mở rộng"}
Cho $K$ là một trường đầy đủ với một định giá rời rạc, và giả sử mọi trường dưới đây đều là mở rộng hữu hạn của $K$ trong $\bar K$.

1. Cho $K \subseteq L \subseteq M$. Khi đó $M/K$ không phân nhánh khi và chỉ khi $L/K$ và $M/L$ đều không phân nhánh.
2. Nếu $L/K$ không phân nhánh thì $LM/M$ không phân nhánh với mọi $M$.
3. Nếu $L/K$ và $L'/K$ không phân nhánh thì $LL'/K$ không phân nhánh.
:::

::: proof
1. Theo @prop:lext-tower, $e(M/K) = e(M/L)e(L/K)$, nên vế trái bằng $1$ khi và chỉ khi cả hai thừa số đều bằng $1$. Mở rộng thặng dư của $M/K$ tách được khi và chỉ khi các mở rộng thặng dư của $M/L$ và $L/K$ tách được (@cor:sepn-separable-tower).
2. Lấy $L = K(a)$ và $g(x)$ như trong @thm:lunr-unramified. Khi đó $\bar g(x)$ tách được, và $LM = M(a)$. Gọi $h(x)$ là đa thức tối tiểu của $a$ trên $M$. Nó là ước của $g(x)$, và các hệ số của nó nằm trong $\mathcal{O}_M$. Do đó $\bar h(x)$ là ước của $\bar g(x)$, và nó tách được. Nếu $\bar h(x)$ là tích của hai nhân tử có bậc dương thì hai nhân tử này nguyên tố cùng nhau, và @thm:lhen-factorization sẽ cho một phép phân tích của $h(x)$. Do đó $\bar h(x)$ bất khả quy. Lớp của $a$ có bậc $\deg h = [LM : M]$ trên trường thặng dư $m$ của $M$. Vậy $f(LM/M) = [LM : M]$, $e(LM/M) = 1$, và trường thặng dư $m(\bar a)$ tách được trên $m$.
3. Theo phần 2, mở rộng $LL'/L'$ không phân nhánh. Bây giờ ta dùng phần 1.
:::

Do đó trong một trường cho trước, có một mở rộng không phân nhánh lớn nhất.

::: corollary cor:lunr-inertia-field (Phần không phân nhánh lớn nhất) {lean="none: Mathlib có nhóm quán tính của một iđêan nguyên tố, nhưng không có trường con không phân nhánh lớn nhất của một mở rộng của các trường đầy đủ"}
Cho $L/K$ là một mở rộng hữu hạn có mở rộng thặng dư $\ell/k$ tách được. Có một trường $L_0$ với $K \subseteq L_0 \subseteq L$ sao cho $L_0$ không phân nhánh trên $K$ và chứa mọi mở rộng không phân nhánh của $K$ trong $L$. Trường thặng dư của $L_0$ là $\ell$, và
$$ [L_0 : K] = f(L/K) , \qquad [L : L_0] = e(L/K) = e(L/L_0) , \qquad f(L/L_0) = 1 . $$ {#eq:lunr-two-steps}
:::

::: proof
Theo phần 1 của @thm:lunr-unramified, có một mở rộng không phân nhánh $L'$ với một đẳng cấu $\ell' \to \ell$ trên $k$. Theo phần 3, đẳng cấu này đến từ một đồng cấu $L' \to L$. Gọi $L_0$ là ảnh của đồng cấu đó. Trường $L_0$ không phân nhánh và có trường thặng dư $\ell$, nên bậc của nó là $f(L/K)$. Các đẳng thức còn lại được suy ra từ $n = ef$ và @prop:lext-tower.

Cho $E \subseteq L$ là một mở rộng không phân nhánh của $K$. Khi đó $EL_0$ không phân nhánh theo mệnh đề, và trường thặng dư của nó nằm trong $\ell$. Do đó $[EL_0 : K] \leq [\ell : k] = [L_0 : K]$. Vậy $E \subseteq L_0$.
:::

::: example ex:lunr-two-parts (Cùng một trường, tách theo hai cách)
Đặt $L = \mathbb{Q}_2(\sqrt2, \sqrt{10})$. Trường này chứa $\sqrt5$, nên $L_0 = \mathbb{Q}_2(\sqrt5)$, với $e = f = 2$. Các trường $\mathbb{Q}_2(\sqrt2)$ và $\mathbb{Q}_2(\sqrt{10})$ có $e = 2$ và $f = 1$, vậy mà trường hợp thành của chúng có $f = 2$. Do đó phần 3 của mệnh đề không có điều tương tự cho $f = 1$. Cũng không có trường con lớn nhất với $f = 1$, và $L$ là trường hợp thành của $L_0$ với mỗi trường trong hai trường này.
:::

::: definition def:lunr-maximal (Mở rộng không phân nhánh cực đại) {lean="none: định nghĩa dùng các mở rộng không phân nhánh của một trường đầy đủ trong một bao đóng đại số, mà thư viện này chưa phát biểu"}
**Mở rộng không phân nhánh cực đại** $K^{ur}$ của $K$ là hợp của mọi mở rộng không phân nhánh hữu hạn của $K$ trong $\bar K$.
:::

Theo phần 3 của mệnh đề, hai phần tử bất kỳ của $K^{ur}$ nằm trong cùng một mở rộng không phân nhánh hữu hạn. Do đó $K^{ur}$ là một trường, và một mở rộng của $K$ trong $\bar K$ không phân nhánh khi và chỉ khi nó nằm trong $K^{ur}$.

::: theorem thm:lunr-maximal (Trường thặng dư và nhóm Galois) {lean="none: phát biểu dùng mở rộng không phân nhánh cực đại, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường đầy đủ với một định giá rời rạc. Gọi $\bar k$ là trường thặng dư của $\bar K$, và gọi $k_s$ là tập các phần tử của $\bar k$ tách được trên $k$.

1. Mở rộng $K^{ur}/K$ là mở rộng Galois. Nhóm giá trị của $K^{ur}$ là nhóm giá trị của $K$, và trường thặng dư của nó là $k_s$.
2. Phép rút gọn là một đẳng cấu $\operatorname{Gal}(K^{ur}/K) \to \operatorname{Gal}(k_s/k)$.
3. Cho $K$ là một trường địa phương với $k = \mathbb{F}_q$. Khi đó $K^{ur}$ được sinh bởi các căn của đơn vị trong $\bar K$ có cấp nguyên tố cùng nhau với $q$. Có đúng một $\varphi \in \operatorname{Gal}(K^{ur}/K)$ sao cho $\varphi(\zeta) = \zeta^q$ với mọi $\zeta$ như vậy, và
$$ \widehat{\mathbb{Z}} \to \operatorname{Gal}(K^{ur}/K) , \qquad 1 \mapsto \varphi , $$ {#eq:lunr-profinite}
là một đẳng cấu giữa các nhóm tôpô.
:::

::: proof
*Phần 1.* Theo @cor:lunr-galois, mỗi mở rộng không phân nhánh hữu hạn $L$ tách được trên $K$. Một tự đẳng cấu của $\bar K$ trên $K$ giữ nguyên giá trị tuyệt đối, nên nó ánh xạ $L$ thành một mở rộng không phân nhánh. Do đó nó ánh xạ $K^{ur}$ vào chính $K^{ur}$, và $K^{ur}/K$ là mở rộng chuẩn tắc. Nhóm giá trị là hợp của các nhóm giá trị của các trường $L$, và các nhóm này đều bằng nhóm giá trị của $K$. Trường thặng dư là hợp của các trường thặng dư của các trường $L$, nên nó nằm trong $k_s$. Bây giờ cho $\alpha \in k_s$ có đa thức tối tiểu $h(x)$ trên $k$, và gọi $g(x) = \prod_i(x - a_i)$ là một đa thức nâng của $h(x)$ có hệ số cao nhất 1. Khi đó $h(x) = \prod_i(x - \bar a_i)$, nên $\alpha = \bar a_i$ với một $i$ nào đó. Trường $K(a_i)$ không phân nhánh, theo chứng minh phần 1 của @thm:lunr-unramified.

*Phần 2.* Cho $E$ chạy qua các mở rộng Galois hữu hạn của $K$ trong $K^{ur}$. Theo @cor:lunr-galois, các trường thặng dư là các mở rộng Galois hữu hạn của $k$, và $\operatorname{Gal}(E/K)$ đẳng cấu với nhóm Galois của mở rộng thặng dư tương ứng. Ta thu được mọi mở rộng Galois hữu hạn $\ell = k(\alpha)$ trong $k_s$, vì trường $K(a_i)$ trong phần 1 có trường thặng dư $\ell$. Các đẳng cấu này tương thích với phép hạn chế. Do đó chúng cho một đẳng cấu giữa các giới hạn ngược, và hai giới hạn này là hai nhóm Galois (@thm:igal-galois-limit).

*Phần 3.* Theo @cor:lunr-each-degree, $K^{ur}$ là hợp của các trường $K_n$, và nó được sinh bởi các căn của đơn vị nói trong định lý. Theo @eq:lunr-frobenius, các tự đẳng cấu Frobenius của các trường $K_n$ tương thích với nhau, và chúng cho $\varphi$. Nhóm Galois là giới hạn ngược của các nhóm cyclic $\operatorname{Gal}(K_n/K) \cong \mathbb{Z}/n$ với các phần tử sinh $\varphi$. Giới hạn này là $\widehat{\mathbb{Z}}$.
:::

Vậy một trường địa phương và trường thặng dư của nó có cùng một lý thuyết không phân nhánh. Nhóm trong phần 3 là nhóm Galois của $\bar{\mathbb{F}}_q$ trên $\mathbb{F}_q$. Với $q = p$, nhóm này đã được tính trong A5 (@thm:igal-galois-fp).

::: example ex:lunr-maximal-laurent (Hai trường thặng dư khác)
Với $K = \mathbb{R}((t))$, chỉ có $K$ và $\mathbb{C}((t))$ là các mở rộng không phân nhánh. Do đó $K^{ur} = \mathbb{C}((t))$, và nhóm Galois có hai phần tử. Với $K = \mathbb{Q}((t))$, nhóm này là nhóm Galois tuyệt đối của $\mathbb{Q}$. Trong trường hợp này, $K^{ur}$ không phải là $\bar{\mathbb{Q}}((t))$: chuỗi $\sum_{n \geq 1} \sqrt[n]2\,t^n$ có các hệ số với bậc không bị chặn, nên nó không nằm trong một mở rộng hữu hạn $\ell((t))$ nào. Với một trường địa phương, $K^{ur}$ cũng không đầy đủ (@exr:lunr-not-complete).
:::

@fig:lunr-maximal cho thấy vị trí của $K^{ur}$ bên dưới $\bar K$. Mọi bước phía trên $K^{ur}$ đều phân nhánh. Hai mục tiếp theo nghiên cứu các bước này.

::: figure fig:lunr-maximal {fig=t5-lunr-maximal width=0.95}
Tháp mở rộng trên một trường địa phương $K$ có đặc số $0$. Bước thứ nhất thêm các căn của đơn vị có cấp nguyên tố cùng nhau với $p$. Bước thứ hai thêm các căn $\sqrt[m]{\pi}$ với $p \nmid m$, và hợp của các trường này là mở rộng phân nhánh hiền cực đại của @sec:lunr-tame. Trong bước cuối cùng, mọi phần hữu hạn đều có bậc là một lũy thừa của $p$. Bên phải là các nhóm giá trị và các trường thặng dư.
:::

::: check chk:lunr-maximal
1. Hãy tìm $L_0$ khi $L = \mathbb{Q}_3(\sqrt3, \sqrt{-3})$.
2. Cho $K$ là một trường địa phương, $L/K$ là một mở rộng không phân nhánh và $M/K$ là một mở rộng hữu hạn. Hãy chứng tỏ rằng $[LM : M]$ là ước của $[L : K]$.
3. Phần tử $\varphi$ sinh ra một nhóm con đẳng cấu với $\mathbb{Z}$ trong $\operatorname{Gal}(K^{ur}/K)$. Hãy nêu một phần tử không thuộc nhóm con này.
:::
