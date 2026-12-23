---
title: "Bội"
source: content/A7-commutative-algebra/09-hilbert-samuel/08-hsam-multiplicity.md
source_hash: "a410f342"
translator: agent
reviewed_by: ""
---

Bậc của đa thức Hilbert-Samuel là số chiều. Hệ số cao nhất của nó cho biết điểm kỳ dị đến mức nào. Một giai thừa biến hệ số này thành một số nguyên.

::: definition def:hsam-multiplicity (Bội)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether có số chiều $d$, $\mathfrak{q}$ là một iđêan định nghĩa và $M$ là một $A$-môđun hữu hạn sinh. Bội $e(\mathfrak{q}, M)$ là $d!$ nhân với hệ số của $n^d$ trong $\chi_{\mathfrak{q}, M}(n)$. Số $e(A) = e(\mathfrak{m}, A)$ là **bội của vành địa phương** $A$.
:::

::: lean def:hsam-multiplicity
:::

Vậy $e(\mathfrak{q}, M) = \lim_{n \to \infty} d!\,\ell(M/\mathfrak{q}^nM)/n^d$, trong đó giới hạn tồn tại vì $d(M) \le d$ theo @cor:hsam-module-dimension. Nhân tử này dùng $d = \dim A$ chứ không dùng $d(M)$, và điều đó làm cho bội có tính cộng tính. Theo @cor:hsam-completion, $e(\hat{A}) = e(A)$.

::: proposition prop:hsam-multiplicity-rules (Các quy tắc cho bội)
Cho $A$, $\mathfrak{q}$, $M$ và $d$ như trong @def:hsam-multiplicity.

1. Bội $e(\mathfrak{q}, M)$ là một số nguyên và ít nhất là $0$. Nó dương khi và chỉ khi $d(M) = d$. Đặc biệt, $e(\mathfrak{q}, A) \ge 1$.
2. Nếu $0 \to N \to M \to L \to 0$ là một dãy khớp các môđun hữu hạn sinh, thì $e(\mathfrak{q}, M) = e(\mathfrak{q}, N) + e(\mathfrak{q}, L)$.
3. Nếu $\mathfrak{q} \subseteq \mathfrak{q}'$ là các iđêan định nghĩa, thì $e(\mathfrak{q}, M) \ge e(\mathfrak{q}', M)$.
:::

::: proof
1. Lấy hiệu $h(n + 1) - h(n)$ của một đa thức có bậc nhiều nhất $j \ge 1$ với hạng tử $bn^j$, ta được một đa thức có bậc nhiều nhất $j - 1$ với hạng tử $jbn^{j - 1}$. Sau $d$ bước, $\chi_{\mathfrak{q}, M}$ trở thành hằng số $e(\mathfrak{q}, M)$. Với $n$ đủ lớn, mọi giá trị đều là số nguyên, nên hằng số này là một số nguyên. Đa thức không âm với $n$ đủ lớn, nên hệ số của $n^d$ trong nó không âm, và hệ số này khác không đúng khi bậc là $d$.
2. Nếu $N = 0$, không có gì phải chứng minh. Trong trường hợp còn lại, đa thức $\rho$ trong @lem:hsam-additive có bậc nhỏ hơn $d(N) \le d$, nên nó không làm thay đổi hệ số của $n^d$.
3. Ở đây $\mathfrak{q}^nM \subseteq \mathfrak{q}'^nM$, nên $\ell(M/\mathfrak{q}^nM) \ge \ell(M/\mathfrak{q}'^nM)$. Chia cho $n^d$ và cho $n$ tăng.
:::

::: lean prop:hsam-multiplicity-rules
:::

Trong số chiều $0$, đa thức là hằng số $\ell(M)$, vì $\mathfrak{q}^n = 0$ với $n$ đủ lớn. Vậy $e(A) = \ell(A)$ với một vành địa phương Artin. Đây là trường hợp mà A6 đã gặp trong chương về độ dài. Vành địa phương của $k[x]/(f)$ tại một nghiệm $\alpha$ của $f$ là $k[x]/((x - \alpha)^m)$, với $m$ là bội của nghiệm này, và độ dài của nó là $m$.

## Siêu mặt và đường cong phẳng

::: proposition prop:hsam-plane-curve (Bội của một siêu mặt)
Cho $R = k[x_1, \dots, x_r]_{(x_1, \dots, x_r)}$ với $r \ge 1$, và cho $f \in k[x_1, \dots, x_r]$ khác không, có cấp $s \ge 1$. Khi đó $e(R) = 1$, và $A = R/(f)$ có số chiều $r - 1$ và bội $e(A) = s$.
:::

::: proof
Theo @prop:hsam-hypersurface-lengths, đa thức của $R$ là $\binom{n + r - 1}{r}$, với hạng tử cao nhất $n^r/r!$. Vì $\dim R = r$, ta được $e(R) = 1$. Theo quy tắc Pascal, dùng $s$ lần, đa thức của $A$ là
$$ \binom{n + r - 1}{r} - \binom{n - s + r - 1}{r} = \sum_{j = 1}^{s} \binom{n - j + r - 1}{r - 1} . $$
Mỗi hạng tử trong $s$ hạng tử này có hạng tử cao nhất $n^{r - 1}/(r - 1)!$. Vậy $\dim A = d(A) = r - 1$, và $e(A) = s$.
:::

::: lean prop:hsam-plane-curve
:::

Vậy một đường cong phẳng $f = 0$ có bội $1$ tại gốc tọa độ đúng khi $f$ có một hạng tử tuyến tính khác không, tức là khi gốc tọa độ là một điểm trơn. Đường cong nút $y^2 = x^2 + x^3$ và đường cong lùi $y^2 = x^3$ có bội $2$, và đỉnh của mặt nón $xz = y^2$ cũng vậy. Con số này không phân biệt được một điểm nút với một điểm lùi. Nón tiếp xúc của chúng thì phân biệt được.

Một nón có thể được đọc theo cùng cách từ đa thức Hilbert của nó. Cho $S$ và $A$ như trong @eq:hsam-vertex-dimension, với $P_S \ne 0$ và $\operatorname{HS}_S(t) = g(t)/(1 - t)^c$ như trong @thm:hsam-hilbert. Hạng tử cao nhất của $P_S$ là $g(1)n^{c - 1}/(c - 1)!$. Lấy tổng, như trong chứng minh của @lem:hsam-difference, ta được hạng tử cao nhất $g(1)n^c/c!$ cho $\chi_{\mathfrak{m}, A}$. Vậy $e(A) = g(1)$. Mặt nón $xz = y^2$ có $g = 1 + t$ và bội $2$. Với đường bậc ba xoắn, $\sum_n (3n + 1)t^n = (1 + 2t)/(1 - t)^2$, nên đỉnh của nón trên nó có bội $3$.

## Các đường thẳng đi qua điểm

Bội đếm các giao điểm với một đường thẳng tổng quát. Cho $A$ là vành địa phương tại gốc tọa độ của một đường cong phẳng $f = 0$ có cấp $s$, và đặt $u = y - ax$ với $a \in k$. Thương $A/(u)$ là vành địa phương của $k[x]/(f(x, ax))$ tại $x = 0$, và
$$ f(x, ax) = x^s f_s(1, a) + (\text{các hạng tử bậc cao hơn}) . $$
Vậy $\ell(A/(u)) \ge s$, và đẳng thức xảy ra đúng khi $f_s(1, a) \ne 0$, tức là khi đường thẳng $y = ax$ không nằm trong nón tiếp xúc. Nếu $f(x, ax) = 0$, thì đường thẳng nằm trong đường cong và độ dài là vô hạn. Với đường cong nút, $f(x, ax) = x^2(a^2 - 1 - x)$. Đường thẳng gặp đường cong hai lần tại gốc tọa độ nếu $a \ne \pm 1$, và ba lần nếu $a = \pm 1$. Đường thẳng $y = ax$ với $a$ khác $1$ và khác $-1$ có thêm một điểm trên đường cong nút, tại $x = a^2 - 1$ (@fig:hsam-multiplicity). Đường thẳng $x = 0$ chỉ gặp đường cong nút tại gốc tọa độ, hai lần. Nếu dạng bậc thấp nhất chia hết cho mọi dạng tuyến tính trên $k$, thì không đường thẳng nào trên $k$ là tổng quát. Đường cong $xy(x + y) = x^4$ trên trường có hai phần tử là một ví dụ. Trên một trường vô hạn, mọi đường thẳng đi qua gốc tọa độ, trừ hữu hạn đường, đều là tổng quát.

::: figure fig:hsam-multiplicity {fig=a7-hsam-multiplicity width=0.6}
Một đường thẳng $y = ax$ đi qua điểm nút của $y^2 = x^2 + x^3$. Nó gặp đường cong hai lần tại gốc tọa độ, mỗi nhánh một lần, và thêm một lần nữa tại $x = a^2 - 1$.
:::

Điều này giải thích các độ dài tính theo tham số. Cho $\dim A = 1$ và cho $u \in \mathfrak{m}$ là một phần tử không là ước của không. Theo phần 3 của @prop:hsam-hypersurface, $\dim A/(u) = 0$, nên $(u)$ là một iđêan định nghĩa. Phép nhân với $u^i$ cho $A/(u) \cong u^iA/u^{i + 1}A$, nên
$$ \ell(A/u^nA) = n\,\ell(A/(u)) , \qquad e((u), A) = \ell(A/(u)) \ge e(A) . $$ {#eq:hsam-one-parameter}
Trên đường cong nút, tham số $x$ cho $2 = e(A)$, còn tiếp tuyến $y - x$ cho $3$.

*Điều mà bội bỏ sót.* Vành địa phương của $k[x, y]/(x^2, xy)$ tại gốc tọa độ có các tầng $1, 2, 1, 1, \dots$, nên $\ell(A/\mathfrak{m}^n) = n + 1$ với $n \ge 2$. Số chiều của nó là $1$ và $e(A) = 1$, dù vành này không phải là một miền nguyên. Phần tử thừa ra $x$ chỉ làm thay đổi hạng tử tự do.

*Một mặt phẳng và một đường thẳng.* Cho $A$ là vành địa phương của $k[x, y, z]/(xy, xz)$ tại gốc tọa độ, một mặt phẳng và một đường thẳng gặp nhau tại một điểm. Các đơn thức bậc $n \ge 1$ nằm ngoài $(xy, xz)$ là $x^n$ và $n + 1$ đơn thức theo $y, z$. Theo @lem:hsam-vertex, các tầng là $1, 3, 4, 5, \dots$, và $\ell(A/\mathfrak{m}^n) = \binom{n + 1}{2} + n - 1$ với $n \ge 1$. Số chiều là $2$ và $e(A) = 1$. Đường thẳng chỉ làm thay đổi các hạng tử bậc thấp hơn.

@fig:hsam-map cho thấy các kết quả của chương phụ thuộc vào nhau như thế nào. Hệ tham số trở lại với các vành chính quy trong Chương 11, và bội của chúng trở lại với các vành Cohen-Macaulay trong A16.

::: figure fig:hsam-map {fig=a7-hsam-map width=0.85}
Cả chương trong một sơ đồ. Phép đếm dẫn từ các vành phân bậc tới đa thức Hilbert-Samuel. Bậc của nó là số chiều, và hệ số cao nhất của nó là bội.
:::

::: check chk:hsam-multiplicity
1. Tìm bội tại gốc tọa độ của $x^3 + y^3 = xy$, của $x^3 = y^4$, và của $x + y^5 = 0$.
2. Trên đường cong lùi, tính $e((x), A)$ và $e((y), A)$. Đường thẳng nào là tổng quát?
3. Với đỉnh của nón trên đường bậc ba xoắn, tìm $\ell(A/\mathfrak{m}^n)$ với mọi $n$, rồi đọc lại $e(A)$.
:::
