---
title: "Có bao nhiêu mở rộng?"
source: content/T5-local-fields/06-unramified-ramified/07-lunr-finite.md
source_hash: "11171d6c"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{Q}$ có vô số mở rộng bậc hai, còn $\mathbb{Q}_2$ có bảy. Trong mục này, ta chứng tỏ rằng số mở rộng là hữu hạn với mỗi bậc không chia hết cho đặc số, và ta gán trọng số cho các mở rộng.

::: theorem thm:lunr-finitely-many (Chỉ có hữu hạn mở rộng với bậc cho trước) {lean="none: chứng minh cần bổ đề Krasner cho các họ đa thức Eisenstein và tính compact của các hệ số của chúng, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương, và cho $n \geq 1$ không chia hết cho đặc số của $K$. Khi đó $\bar K$ chỉ chứa hữu hạn mở rộng của $K$ có bậc $n$.
:::

::: proof
*Đưa về mở rộng phân nhánh hoàn toàn.* Một mở rộng $L$ bậc $n$ có phần không phân nhánh lớn nhất $L_0 = K_f$, trong đó $f$ là ước của $n$. Chỉ có hữu hạn trường như vậy. Mở rộng $L/K_f$ phân nhánh hoàn toàn bậc $\frac nf$, và $K_f$ là một trường địa phương có cùng đặc số. Do đó chỉ cần chứng tỏ rằng $K$ chỉ có hữu hạn mở rộng phân nhánh hoàn toàn bậc $n$. Ta có thể giả sử $n \geq 2$.

*Không gian các đa thức.* Một đa thức Eisenstein bậc $n$ là một điểm $(a_0, \dots, a_{n - 1})$ của
$$ \mathcal{E}_n = (\mathfrak{m} \setminus \mathfrak{m}^2) \times \mathfrak{m}^{n - 1} . $$ {#eq:lunr-space}
Vành $\mathcal{O}_K$ là compact (@thm:lcmp-locally-compact), và $\mathfrak{m}$ và $\mathfrak{m} \setminus \mathfrak{m}^2$ là các tập con đóng. Do đó $\mathcal{E}_n$ là compact (@thm:tcpt-finite-product).

*Các đa thức gần nhau.* Mỗi $g \in \mathcal{E}_n$ đều bất khả quy. Đạo hàm có hệ số cao nhất $n \neq 0$, nên $g(x)$ cũng tách được. Ta cố định một nghiệm $a$ của $g(x)$. Theo @prop:lext-near-polynomials, có một lân cận mở $W_g$ của $g$ trong $\mathcal{E}_n$ sao cho mỗi $h \in W_g$ có một nghiệm $b$ với $K(b) = K(a)$. Các nghiệm khác của $h(x)$ sinh ra các trường liên hợp của trường này. Do đó các nghiệm của mọi đa thức trong $W_g$ sinh ra tổng cộng không quá $n$ trường khác nhau.

*Tính compact.* Hữu hạn tập trong số các tập $W_g$ phủ $\mathcal{E}_n$. Theo @thm:lunr-eisenstein, mỗi mở rộng phân nhánh hoàn toàn bậc $n$ được sinh bởi một nghiệm của một đa thức trong $\mathcal{E}_n$. Vậy chỉ có hữu hạn mở rộng như thế.
:::

Điều kiện về $n$ là cần thiết. Trong đặc số $p$, có vô số mở rộng bậc $p$, theo @thm:lpos-artin-schreier ở Chương 10. Chứng minh không còn đúng tại một điểm: gần $x^p - t$ không có lân cận nào như trên, vì đa thức này không tách được.

Với $n = 2$, ta biết số các mở rộng.

::: proposition prop:lunr-quadratic (Các mở rộng bậc hai) {lean="none: chứng minh cần các lớp bình phương của một trường địa phương, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương mà trường thặng dư có $q$ phần tử, và giả sử đặc số khác $2$.

1. Nếu $q$ lẻ thì $K$ có ba mở rộng bậc hai. Mở rộng $K(\sqrt\varepsilon)$ không phân nhánh, trong đó $\varepsilon$ là một phần tử khả nghịch có lớp không phải là một bình phương. Các mở rộng $K(\sqrt\pi)$ và $K(\sqrt{\varepsilon\pi})$ phân nhánh.
2. Nếu $K$ là một mở rộng của $\mathbb{Q}_2$ có bậc $d$ thì $K$ có $2^{d + 2} - 1$ mở rộng bậc hai. Đúng một trong số đó là không phân nhánh.
:::

::: proof
Mỗi mở rộng bậc hai có dạng $K(\sqrt c)$, và $K(\sqrt c) = K(\sqrt{c'})$ khi và chỉ khi $\frac c{c'}$ là một bình phương trong $K$. Do đó các mở rộng ứng với các lớp trong $K^\times/K^{\times 2}$ trừ lớp của $1$, và @cor:lcdv-square-classes cho số các lớp. Theo @cor:lunr-each-degree, đúng một mở rộng trong số đó là không phân nhánh. Khi $q$ lẻ, đa thức $x^2 - \varepsilon$ bất khả quy modulo $\mathfrak{m}$, nên mở rộng đó là $K(\sqrt\varepsilon)$.
:::

## Số d(L)

Một cách đếm tinh hơn gán cho mỗi trường một trọng số. Cách đếm này dùng một con số cho biết một mở rộng phân nhánh nhiều đến đâu. Cho $L/K$ là một mở rộng tách được, phân nhánh hoàn toàn bậc $n$, và cho $\Pi$ là một phần tử đơn trị hóa với đa thức Eisenstein $g(x)$. Ta đặt
$$ d(L) = v_K(\operatorname{disc} g) = v_L(g'(\Pi)) . $$ {#eq:lunr-d}
Hai giá trị này bằng nhau, vì $\operatorname{disc} g = \pm N_{L/K}(g'(\Pi))$ và $f(L/K) = 1$ (@thm:lext-ef).

::: lemma lem:lunr-discriminant (Số $d(L)$ chỉ phụ thuộc vào $L$) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Số $d(L)$ là như nhau với mọi phần tử đơn trị hóa $\Pi$ của $L$. Nếu $g(x)$ có các hệ số $a_i$, với $a_n = 1$, thì
$$ d(L) = \min_{1 \leq i \leq n} \bigl( n\,v_K(ia_i) + i - 1 \bigr) . $$ {#eq:lunr-d-formula}
Do đó $d(L) \geq n - 1$, và đẳng thức xảy ra khi và chỉ khi $L/K$ là hiền.
:::

::: proof
Cho $\Pi'$ là một phần tử đơn trị hóa khác, có đa thức tối tiểu $h(x)$. Các lũy thừa của $\Pi$ và các lũy thừa của $\Pi'$ là hai cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$. Ma trận đổi cơ sở $C$ và ma trận nghịch đảo của nó có các phần tử trong $\mathcal{O}_K$, nên $\det C$ là một phần tử khả nghịch. Biệt thức của một đa thức là định thức của ma trận các vết $\operatorname{Tr}(\Pi^{i + j})$ của cơ sở gồm các lũy thừa, như trong @def:nrmd-discriminant. Do đó $\operatorname{disc} h = (\det C)^2\operatorname{disc} g$, và hai định giá bằng nhau.

Trong $g'(\Pi) = \sum_{i = 1}^{n} ia_i\Pi^{i - 1}$, hạng tử thứ $i$ có định giá $v_L = n\,v_K(ia_i) + i - 1$. Các số này đôi một khác nhau modulo $n$, nên số nhỏ nhất là định giá của tổng. Hạng tử ứng với $i = n$ cho $n\,v_K(n) + n - 1$. Các hạng tử với $i < n$ cho ít nhất là $n$. Do đó $d(L) \geq n - 1$, và đẳng thức xảy ra khi và chỉ khi $n$ là một phần tử khả nghịch của $K$.
:::

Công thức cho phép đọc $d(L)$ từ các hệ số. Trong Chương 8, cũng số này là số mũ của biệt thức của $L/K$.

## Công thức khối lượng

Nếu đặc số của $K$ không phải là ước của $n$ thì không gian $\mathcal{E}_n$ được chia thành hữu hạn phần mở, mỗi phần ứng với một lớp các trường đẳng cấu với nhau. Mỗi phần lớn đến đâu? Ta đo bằng tỉ lệ các lớp thặng dư modulo một lũy thừa cao của $\mathfrak{m}$.

::: example ex:lunr-discs (Sáu trường bậc hai phân nhánh trên $\mathbb{Q}_2$)
Đặt $g(x) = x^2 + ax + b$ với $a, b \in 2\mathbb{Z}_2$ và $\frac b2$ là một phần tử khả nghịch. Trường thu được là $\mathbb{Q}_2(\sqrt c)$ với $c = (\frac a2)^2 - b$.

*$v(a) = 1$.* Ở đây $(\frac a2)^2 \equiv 1 \pmod 8$, nên $c \equiv 1 - b$. Khi $b \equiv 2 \pmod 8$, số này là $7$, và khi $b \equiv 6$, nó là $3$. Do đó mỗi trường trong hai trường có $d(L) = 2$ nhận một nửa số đa thức với $v(a) = 1$. Phần này chiếm tỉ lệ $\frac14$ trong mọi đa thức.

*$v(a) \geq 2$.* Ta viết $a = 4a_1$ và $b = 2b_1$. Khi đó $c = 2(2a_1^2 - b_1)$. Nếu $a_1$ chẵn thì lớp của $2a_1^2 - b_1$ modulo $8$ là lớp của $-b_1$. Nếu $a_1$ lẻ thì đó là lớp của $2 - b_1$. Trong cả hai trường hợp, bốn lớp của phần tử khả nghịch $b_1$ modulo $8$ cho bốn lớp khả nghịch, nên mỗi trường có $d(L) = 3$ chiếm tỉ lệ $\frac18$.

Tổng là $2 \cdot \frac14 + 4 \cdot \frac18 = 1$, đúng như phải có. @fig:lunr-finite cho thấy các phần này.
:::

::: figure fig:lunr-finite {fig=t5-lunr-finite width=0.95}
Các đa thức Eisenstein $x^2 + ax + b$ trên $\mathbb{Z}_2$. Mỗi cột là một lớp của $a$ modulo $8$, và mỗi hàng là một lớp của $b$ modulo $16$. Số trong mỗi ô là số $c$ sao cho trường thu được là $\mathbb{Q}_2(\sqrt c)$. Hai trường lấp đầy các cột với $v(a) = 1$, và bốn trường lấp đầy các cột còn lại.
:::

Trong ví dụ này, tỉ lệ là $\frac12 \cdot 2^{-(d(L) - 1)}$. Tổng quát, tỉ lệ của lớp của $L$ là
$$ \frac{1}{\lvert \operatorname{Aut}(L/K) \rvert} \cdot q^{-(d(L) - n + 1)} . $$ {#eq:lunr-share}
Ta không chứng minh điều này. Ý tưởng như sau. Ta ánh xạ mỗi phần tử đơn trị hóa của $L$ thành đa thức tối tiểu của nó. Đây là một ánh xạ vào $\mathcal{E}_n$ từ tập các phần tử đơn trị hóa, tức là từ một đĩa bỏ đi một đĩa nhỏ hơn. Mỗi điểm của ảnh đến từ $\lvert \operatorname{Aut}(L/K) \rvert$ phần tử đơn trị hóa. Một định thức Jacobi cho biết ánh xạ làm thay đổi thể tích như thế nào, và sau khi chuẩn hóa, định thức này bằng $q^{-(d(L) - n + 1)}$. Với các mở rộng hiền, thể tích không bị mất đi.

Lớp của $L$ gồm $n/\lvert \operatorname{Aut}(L/K) \rvert$ trường con của $\bar K$. Tổng của mọi tỉ lệ là $1$. Do đó tổng của $q^{-(d(L) - n + 1)}$ lấy theo tất cả các trường con $L$ này của $\bar K$ là $n$.

::: theorem thm:lunr-mass (Công thức khối lượng Serre, phát biểu không chứng minh) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Cho $K$ là một trường địa phương mà trường thặng dư có $q$ phần tử, và cho $n \geq 1$. Khi đó
$$ \sum_{L} q^{-(d(L) - n + 1)} = n , $$ {#eq:lunr-mass}
trong đó $L$ chạy qua các mở rộng tách được phân nhánh hoàn toàn của $K$ có bậc $n$ trong $\bar K$.
:::

Đây là **công thức khối lượng Serre** ([@serre1978]). Nếu đặc số của $K$ là ước của $n$ thì tổng có vô số hạng tử, và nó hội tụ về $n$. Vế phải không phụ thuộc vào $K$: một trường có nhiều mở rộng thì có những mở rộng với $d(L)$ lớn.

::: example ex:lunr-mass-check (Hai phép kiểm tra)
Với $K = \mathbb{Q}_2$ và $n = 2$, các hạng tử là $2^{-(d(L) - 1)}$. Mục mở đầu cho hai trường có $d(L) = 2$ và bốn trường có $d(L) = 3$. Do đó tổng là $2 \cdot \frac12 + 4 \cdot \frac14 = 2$.

Khi $n$ nguyên tố cùng nhau với $q$, mọi hạng tử đều bằng $1$. Do đó công thức nói rằng trong $\bar K$ có $n$ mở rộng phân nhánh hoàn toàn bậc $n$. Đây là @cor:lunr-tame-count.
:::

Nếu $p$ không phải là ước của $n$, ta có thể đếm mọi mở rộng bậc $n$, chứ không chỉ các mở rộng phân nhánh hoàn toàn. Mỗi mở rộng $L$ có bậc thặng dư $f$ đều phân nhánh hoàn toàn trên trường $K_f$, và ở đó ta lại áp dụng được @cor:lunr-tame-count.

::: example ex:lunr-small-degrees (Các mở rộng bậc hai, bậc ba và bậc bốn của $\mathbb{Q}_p$)
Xét $n = 2$ và $p \neq 2$. Có một mở rộng với $f = 2$, và có hai mở rộng với $e = 2$. Vậy có ba mở rộng, như trong @prop:lunr-quadratic. Xét $n = 3$ và $p \neq 3$. Có một mở rộng với $f = 3$, và có ba mở rộng với $e = 3$. Vậy có bốn mở rộng.

Xét $n = 4$ và $p \neq 2$. Có một mở rộng với $f = 4$, và có bốn mở rộng với $e = 4$. Một mở rộng với $e = f = 2$ chứa trường không phân nhánh $K_2$ bậc $2$, và nó là một trong hai mở rộng bậc hai phân nhánh của $K_2$. Vậy có $1 + 2 + 4 = 7$ mở rộng bậc bốn. @exr:lunr-count-tame cho số mở rộng với mỗi $n$.

Bốn trường bậc ba được chia thành các lớp như thế nào? Có một trường không phân nhánh. Nếu $p \equiv 1 \pmod 3$ thì $\mathbb{Q}_p$ chứa các căn bậc ba của đơn vị, mỗi trường trong ba trường phân nhánh là mở rộng Galois, và có bốn lớp. Nếu $p \equiv 2 \pmod 3$ thì ba trường phân nhánh là các trường liên hợp $\mathbb{Q}_p(\zeta_3^i\sqrt[3]p)$, và có hai lớp.

Nếu $p$ là ước của $n$ thì có nhiều trường hơn. Trường $\mathbb{Q}_2$ có $7$ mở rộng bậc hai chứ không phải $3$. Trường $\mathbb{Q}_3$ có $22$ mở rộng bậc ba chứ không phải $4$, như ta sẽ thấy trong @sec:lunr-computing. Trong các trường hợp này, các hạng tử của công thức khối lượng nhỏ hơn $1$, nên cần nhiều hạng tử hơn để có cùng một tổng.
:::

@fig:lunr-mass cho thấy các hạng tử với bậc $2$ và $3$. Các mở rộng bậc ba của $\mathbb{Q}_3$ trong hình này được liệt kê trong @sec:lunr-computing.

::: figure fig:lunr-mass {fig=t5-lunr-mass width=0.95}
Các hạng tử của công thức khối lượng. Mỗi hộp là một trường con $L$ của $\bar K$, và chiều cao của nó là $q^{-(d(L) - n + 1)}$. Các cột ứng với bậc $2$ có tổng chiều cao $2$, và các cột ứng với bậc $3$ có tổng chiều cao $3$. Trong các trường hợp hiền, có $n$ hộp với chiều cao $1$.
:::

::: check chk:lunr-finite
1. Hãy dùng @eq:lunr-d-formula để chứng tỏ rằng $d(L) \leq n - 1 + n\,v_K(n)$ trong đặc số $0$. Những đa thức nào đạt giá trị này?
2. Trường $\mathbb{Q}_2(i)$ có bao nhiêu mở rộng bậc hai?
3. Hãy tính $d(L)$ ứng với một nghiệm của $x^3 + 3x^2 + 3$ và ứng với một nghiệm của $x^3 - 3$ trên $\mathbb{Q}_3$.
:::
