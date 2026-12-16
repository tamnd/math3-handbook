---
title: Bài tập
source: content/A4-rings/03-domains-fractions/exercises.md
source_hash: "95f334fa"
translator: agent
reviewed_by: ""
---

::: exercise exr:idom-is-domain {level=1}
Những vành nào sau đây là miền nguyên? Nêu lý do cho mỗi câu trả lời.

1. $\mathbb{Z}/15$ và $\mathbb{Z}/13$.
2. $(\mathbb{Z}/4)[x]$.
3. $\mathbb{Q} \times \mathbb{Q}$.
4. Tập các số phức $a + 2bi$ với $a, b \in \mathbb{Z}$.
5. Vành các ma trận thực đường chéo cỡ $2 \times 2$.
:::

::: exercise exr:idom-char-product {level=1}
1. Tìm đặc số của $\mathbb{Z}/4 \times \mathbb{Z}/6$, của $\mathbb{Z}/5 \times \mathbb{Z}/5$ và của $\mathbb{Z} \times \mathbb{Z}/2$.
2. Cho $R$ và $S$ là các vành có đặc số dương $m$ và $n$. Chứng minh rằng $\operatorname{char}(R \times S) = \operatorname{lcm}(m, n)$.
3. Vành nào trong ba vành ở phần 1 là miền nguyên?
:::

::: exercise exr:idom-units-sqrt-minus-two {level=1}
Trong $\mathbb{Z}[\sqrt{-2}]$:

1. tìm các phần tử khả nghịch;
2. tìm mọi phần tử có chuẩn $2$, có chuẩn $3$ và có chuẩn $6$;
3. chứng minh rằng $2 + \sqrt{-2} = \sqrt{-2}\,(1 - \sqrt{-2})$, và so sánh các phân tích $6 = 2 \cdot 3$ và $6 = (2 + \sqrt{-2})(2 - \sqrt{-2})$ với các phân tích của $6$ trong $\mathbb{Z}[\sqrt{-5}]$.
:::

::: exercise exr:idom-norm-mult {level=2}
1. Chứng minh đẳng thức $(a^2 - db^2)(c^2 - de^2) = (ac + dbe)^2 - d(ae + bc)^2$ bằng cách khai triển cả hai vế.
2. Lấy $d = -1$. Dùng $5 = 1^2 + 2^2$ và $13 = 2^2 + 3^2$ để viết $65$ thành tổng của hai bình phương theo hai cách. (Gợi ý: dùng $(1 + 2i)(2 + 3i)$ và $(1 + 2i)(2 - 3i)$.)
3. Lấy $d = 2$. Dùng $7 = 3^2 - 2 \cdot 1^2$ để tìm các số nguyên $u$ và $v$ với $49 = u^2 - 2v^2$ và $v \neq 0$.
:::

::: exercise exr:idom-sqrt3-units {level=2}
1. Chứng minh rằng $2 + \sqrt 3$ là một phần tử khả nghịch của $\mathbb{Z}[\sqrt 3]$, và suy ra rằng $\mathbb{Z}[\sqrt 3]$ có vô hạn phần tử khả nghịch.
2. Chứng minh rằng không có phần tử nào của $\mathbb{Z}[\sqrt 3]$ có chuẩn $-1$. (Gợi ý: làm việc modulo $3$.)
3. Chứng minh rằng các phần tử khả nghịch của $\mathbb{Z}[\sqrt 3]$ là các số $\pm(2 + \sqrt 3)^n$ với $n \in \mathbb{Z}$, bằng phương pháp của @prop:idom-sqrt2-units.
:::

::: exercise exr:idom-finite-char {level=2}
Cho $R$ là một vành hữu hạn có $n$ phần tử.

1. Chứng minh rằng $\operatorname{char} R$ dương và chia hết $n$. (Gợi ý: cấp cộng của $1$ trong nhóm $(R, +)$.)
2. Cho $R$ là một miền nguyên có đặc số $p$. Dùng định lý Cauchy (@thm:act-cauchy) cho nhóm $(R, +)$ để chứng minh rằng $n$ là một lũy thừa của $p$, mà không dùng các không gian vectơ của A2.
3. Tìm một vành có $12$ phần tử và đặc số $6$.
:::

::: exercise exr:idom-frac-gaussian {level=2}
1. Chứng minh rằng $\mathbb{Q}(i)$ là một trường con của $\mathbb{C}$ và mọi phần tử của $\mathbb{Q}(i)$ đều là thương của hai số nguyên Gauss. Suy ra rằng $\Phi : \operatorname{Frac} \mathbb{Z}[i] \to \mathbb{Q}(i)$ của @thm:idom-universal là một đẳng cấu.
2. Viết $\dfrac{3 + 4i}{1 - 2i}$ và $\dfrac{2 + i}{1 + i}$ dưới dạng $r + si$. $1 - 2i$ có chia hết $3 + 4i$ trong $\mathbb{Z}[i]$ không? $1 + i$ có chia hết $2 + i$ không?
:::

::: exercise exr:idom-frac-x2 {level=2}
Cho $F$ là một trường, và cho $R = F[x^2]$ là tập các đa thức trong $F[x]$ chỉ có các lũy thừa chẵn của $x$.

1. Chứng minh rằng $R$ là một vành con của $F[x]$, do đó là một miền nguyên.
2. Theo @cor:idom-smallest-field, $\operatorname{Frac} R$ là một bản sao của tập $L$ các thương $f/g$ trong $F(x)$ với $f, g \in R$. Chứng minh rằng $x \notin L$.
3. Cho $\operatorname{char} F \neq 2$. Chứng minh rằng $L$ là tập các $h$ trong $F(x)$ với $h(-x) = h(x)$. (Gợi ý: nhân tử số và mẫu số của $h = f/g$ với $g(-x)$.)
:::

::: exercise exr:idom-zp-ideals {level=2}
Cho $p$ là một số nguyên tố.

1. Chứng minh rằng mọi iđêan khác không của $\mathbb{Z}_{(p)}$ đều là $p^k\mathbb{Z}_{(p)}$ với đúng một $k \geq 0$. (Gợi ý: lấy một phần tử của iđêan với $k$ nhỏ nhất trong @eq:idom-zp-form.)
2. Suy ra rằng mọi iđêan của $\mathbb{Z}_{(p)}$ đều là iđêan chính, và các iđêan tạo thành một xích.
3. Chứng minh rằng $\mathbb{Z}_{(p)}/p\mathbb{Z}_{(p)}$ là một trường có $p$ phần tử.
:::

::: exercise exr:idom-universal-localization {level=3}
Cho $R$ là một miền nguyên, và cho $S$ là một tập nhân với $0 \notin S$. Cho $\varphi : R \to T$ là một đồng cấu vành vào một vành giao hoán $T$ sao cho $\varphi(s)$ khả nghịch trong $T$ với mọi $s$ trong $S$.

1. Chứng minh rằng có đúng một đồng cấu vành $\Phi : S^{-1}R \to T$ với $\Phi(a/1) = \varphi(a)$ với mọi $a$ trong $R$, và $\Phi(a/s) = \varphi(a)\varphi(s)^{-1}$.
2. Giải thích vì sao @thm:idom-universal là trường hợp $S = R \setminus \{0\}$.
3. Tìm các đồng cấu vành từ $\mathbb{Z}[\tfrac12]$ vào $\mathbb{Z}/5$, và chứng minh rằng không có đồng cấu nào từ $\mathbb{Z}[\tfrac12]$ vào $\mathbb{Z}/4$.
:::

::: exercise exr:idom-frobenius-onto {level=3}
Cho $p$ là một số nguyên tố.

1. Cho $F$ là một trường hữu hạn có đặc số $p$. Chứng minh rằng mọi phần tử của $F$ có đúng một căn bậc $p$ trong $F$. Trong $\mathbb{F}_9$ của @ex:idom-frobenius-f9, tìm căn bậc ba của $\alpha$.
2. Chứng minh rằng $x$ không phải là một lũy thừa bậc $p$ trong $\mathbb{F}_p(x)$. (Gợi ý: so sánh bậc trong $f^p = xg^p$.)
3. Suy ra rằng ánh xạ Frobenius của trường vô hạn $\mathbb{F}_p(x)$ là đơn ánh nhưng không là toàn ánh.
:::

::: exercise exr:idom-finite-ideals {level=3}
Cho $R$ là một miền nguyên chỉ có hữu hạn iđêan.

1. Với $a \neq 0$ trong $R$, chứng minh rằng $(a^n) = (a^{n+1})$ với một $n \geq 1$ nào đó.
2. Suy ra rằng $a$ khả nghịch, nên $R$ là một trường.
3. Cho một ví dụ về một vành có hữu hạn iđêan mà không phải là trường.
:::

::: exercise exr:idom-subrings-q {level=3}
Cho $A$ là một vành con của $\mathbb{Q}$. Lưu ý rằng $A$ chứa $\mathbb{Z}$, vì nó chứa $1$.

1. Cho $a/b \in A$ ở dạng tối giản. Chứng minh rằng $1/b \in A$. (Gợi ý: dùng định lý Bézout, @thm:bezout.)
2. Cho $P$ là tập các số nguyên tố $p$ với $1/p \in A$, và cho $S$ là tập các tích của các số nguyên tố trong $P$, với $1$ là tích rỗng. Chứng minh rằng $S$ là một tập nhân và $A = S^{-1}\mathbb{Z}$.
3. Suy ra rằng các vành con của $\mathbb{Q}$ tương ứng một đối một với các tập số nguyên tố. Tập nào cho $\mathbb{Z}$, tập nào cho $\mathbb{Q}$, và tập nào cho $\mathbb{Z}_{(3)}$?
:::

::: exercise exr:idom-gauss-fermat {level=4 source=gauss1801}
Gauss đã đưa ra một chứng minh định lý Fermat bằng định lý nhị thức trong *Disquisitiones Arithmeticae* năm 1801 của ông.

1. Cho $a_1, \dots, a_k$ là các phần tử của một vành giao hoán có đặc số nguyên tố $p$. Chứng minh rằng $(a_1 + \dots + a_k)^p = a_1^p + \dots + a_k^p$.
2. Suy ra rằng $a^p \equiv a \pmod p$ với mọi số nguyên $a \geq 0$, bằng cách viết $a = 1 + 1 + \dots + 1$.
3. Gauss dùng các hệ số đa thức thay vào đó: chứng minh trực tiếp rằng $p$ chia hết hệ số $p!/(e_1! \cdots e_k!)$ của $a_1^{e_1} \cdots a_k^{e_k}$ trong $(a_1 + \dots + a_k)^p$, trừ khi có một $e_j$ bằng $p$.
4. Đếm các xâu độ dài $p$ trên một bảng chữ cái có $a$ chữ cái mà không gồm toàn một chữ cái, và nhóm chúng theo các phép dịch vòng. Suy ra $a^p \equiv a \pmod p$ lần thứ ba.
:::

::: exercise exr:idom-pell {level=4 source=lenstra2002}
Cho $d > 1$ là một số nguyên không phải là số chính phương.

1. Chứng minh rằng các nghiệm nguyên của $x^2 - dy^2 = 1$ là các phần tử $x + y\sqrt d$ có chuẩn $1$ trong $\mathbb{Z}[\sqrt d]$, và chúng tạo thành một nhóm con có chỉ số $1$ hoặc $2$ trong $\mathbb{Z}[\sqrt d]^{\times}$.
2. Chấp nhận rằng có một phần tử khả nghịch $u \neq \pm 1$, như tập sách về lý thuyết số chứng minh. Chứng minh rằng có một phần tử khả nghịch nhỏ nhất $\varepsilon > 1$, và các phần tử khả nghịch là các số $\pm \varepsilon^n$ với $n \in \mathbb{Z}$.
3. Với $d = 7$, tìm $\varepsilon$ bằng cách tìm kiếm trên $b = 1, 2, 3, \dots$, và chứng minh rằng không có phần tử khả nghịch nào có chuẩn $-1$.
4. Với $d = 61$, chấp nhận rằng $\varepsilon = 29718 + 3805\sqrt{61}$. Kiểm tra rằng $N(\varepsilon) = -1$, và tìm nghiệm nguyên dương nhỏ nhất của $x^2 - 61y^2 = 1$.
:::

::: exercise exr:idom-units-compute {level=2 compute=true}
Dùng gói `quadint` của @alg:idom-factor-norm.

1. Với $d = 2, 3, 5, 6, 7, 13$, liệt kê các phần tử khả nghịch của $\mathbb{Z}[\sqrt d]$ với $\lvert b \rvert \leq 10^5$. Tìm phần tử khả nghịch nhỏ nhất $\varepsilon > 1$, và kiểm tra rằng mọi phần tử khả nghịch trong danh sách đều là $\pm \varepsilon^n$.
2. Với những $d$ nào trong số này thì có một phần tử khả nghịch có chuẩn $-1$?
3. Với $d = -5$, liệt kê các phân tích của $6$, $9$, $14$ và $21$. Số nào trong số chúng có nhiều hơn một phân tích?
:::

## Cùng trao đổi

- Luật giản ước tự nhiên trong $\mathbb{Z}$ đến mức dễ quên rằng nó là một định lý. Thảo luận với một người bạn xem bạn đã dùng luật giản ước ở đâu trong đại số phổ thông, và những bước nào trong số đó sai khi làm modulo $6$.
- Chứng minh rằng một miền nguyên hữu hạn là một trường không tìm ra nghịch đảo. Hãy bàn xem trong thực tế ta tìm $a^{-1}$ thế nào, trong $\mathbb{Z}/p$ và trong $\mathbb{F}_9$.
- Giải thích cho một người bạn vì sao các số hữu tỉ, các hàm hữu tỉ và $\mathbb{Q}(i)$ là ba trường hợp của cùng một phép dựng, và vì sao phép dựng thất bại với $\mathbb{Z}/6$.
- Một dự án nhỏ: với mỗi $d$ từ $-10$ tới $-1$, tìm các phần tử của $\mathbb{Z}[\sqrt d]$ có chuẩn nhiều nhất là $30$, và tìm các số có hai phân tích khác nhau.
