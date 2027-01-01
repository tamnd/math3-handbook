---
title: "Hạng thức gần nhất trí và định lý Baker-Pixley"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/07-jns-baker-pixley.md
source_hash: "f018b9d0"
translator: agent
reviewed_by: ""
---

Một hạng thức đa số trả về giá trị mà ít nhất hai trong ba đối số của nó có chung. Cùng ý tưởng đó dùng được với nhiều đối số hơn.

::: definition def:jns-nu-term (Hạng thức gần nhất trí) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $d \ge 2$. Một hạng thức $t \in T(X_{d+1})$ là một **hạng thức gần nhất trí** có số ngôi $d + 1$ cho một lớp $\mathcal{K}$ khi $\mathcal{K}$ thỏa mãn
$$ t(y, x, \dots, x) \approx t(x, y, x, \dots, x) \approx \dots \approx t(x, \dots, x, y) \approx x . $$ {#eq:jns-nu}
Ở đây mỗi hạng thức có $d + 1$ đối số, và $y$ đứng ở một vị trí.
:::

Một hạng thức đa số là một hạng thức gần nhất trí có số ngôi $3$. Đặt $y = x$ trong @eq:jns-nu: điều này cho $t(x, \dots, x) \approx x$. Vậy một hạng thức gần nhất trí $t$ có số ngôi $d + 1$ cũng là một hạng thức gần nhất trí có số ngôi $d + 2$. Ta đọc nó như một hạng thức theo $x_1, \dots, x_{d+2}$ trong đó $x_{d+2}$ không xuất hiện. Thật vậy, $y$ ở vị trí cuối cho $t(x, \dots, x) \approx x$, và $y$ ở một vị trí khác cho @eq:jns-nu. Vậy một đa tạp có một hạng thức gần nhất trí thì có một hạng thức như thế với mỗi số ngôi lớn hơn.

::: proposition prop:jns-nu-cd (Gần nhất trí kéo theo tính phân phối) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Mỗi đa tạp có một hạng thức gần nhất trí thì có tương đẳng phân phối.
:::

::: proof
Cho $t$ là một hạng thức gần nhất trí có số ngôi $k = d + 1$ cho $\mathcal{V}$. Cho $F = F_{\mathcal{V}}(\{x, y, z\})$, với $\eta_{xy}$, $\eta_{xz}$, $\eta_{yz}$ như trong @sec:jns-cd-varieties, và đặt $\xi = \eta_{xz} \cap \eta_{xy}$ và $\zeta = \eta_{xz} \cap \eta_{yz}$. Ta kiểm tra @thm:jns-jonsson-terms (b). Với $0 \le j \le k$ và $0 \le j' < k$, đặt
$$ u_j = t(\underbrace{x, \dots, x}_{j}, \underbrace{z, \dots, z}_{k - j}) , \qquad v_{j'} = t(\underbrace{x, \dots, x}_{j'}, y, \underbrace{z, \dots, z}_{k - 1 - j'}) . $$
Khi đó $\bar{u}_0 = \bar{z}$ và $\bar{u}_k = \bar{x}$, vì $F \models t(x, \dots, x) \approx x$.

Mọi phần tử này có quan hệ với $\bar{x}$ theo $\eta_{xz}$. Thật vậy, $\bar{z} \mathrel{\eta_{xz}} \bar{x}$, nên theo @prop:hsp-term-preserved (2) ta được $\bar{u}_j \mathrel{\eta_{xz}} t(\bar{x}, \dots, \bar{x}) = \bar{x}$. Tương tự, $\bar{v}_{j'}$ có quan hệ với $t(\bar{x}, \dots, \bar{x}, \bar{y}, \bar{x}, \dots, \bar{x})$, và phần tử này là $\bar{x}$ theo @eq:jns-nu.

Các hạng thức $u_j$ và $v_j$ chỉ khác nhau ở vị trí $j + 1$, tại đó chúng có $z$ và $y$. Vì $\bar{z} \mathrel{\eta_{yz}} \bar{y}$, ta được $\bar{u}_j \mathrel{\eta_{yz}} \bar{v}_j$. Các hạng thức $v_j$ và $u_{j+1}$ chỉ khác nhau ở vị trí $j + 1$, tại đó chúng có $y$ và $x$. Vậy $\bar{v}_j \mathrel{\eta_{xy}} \bar{u}_{j+1}$. Cùng với đoạn trước, điều này cho xích
$$ \bar{z} = \bar{u}_0 \mathrel{\zeta} \bar{v}_0 \mathrel{\xi} \bar{u}_1 \mathrel{\zeta} \bar{v}_1 \mathrel{\xi} \dots \mathrel{\zeta} \bar{v}_{k-1} \mathrel{\xi} \bar{u}_k = \bar{x} . $$
Vậy $(\bar{x}, \bar{z}) \in \xi \vee \zeta$, và $\mathcal{V}$ có tương đẳng phân phối theo @thm:jns-jonsson-terms.
:::

@exr:jns-majority-nu đọc ra các hạng thức Jónsson từ xích của chứng minh này.

Các hạng thức gần nhất trí kiểm soát việc những phép toán nào trên một đại số hữu hạn là phép toán hạng thức. Với một tập $A$, một phép toán $f \colon A^n \to A$ tác động trên $A^d$ theo từng tọa độ: với $r_1, \dots, r_n \in A^d$, bộ $f(r_1, \dots, r_n)$ có tọa độ thứ $i$ là $f(r_1(i), \dots, r_n(i))$. Ta nói $f$ *bảo toàn* một tập con $R \subseteq A^d$ khi $f(r_1, \dots, r_n) \in R$ với mọi $r_1, \dots, r_n \in R$.

Những phép toán nào trên một đại số hữu hạn $A$ là phép toán hạng thức? Với một đại số có một hạng thức gần nhất trí, **định lý Baker-Pixley** trả lời câu hỏi này bằng các đại số con của một lũy thừa hữu hạn của $A$. Kế hoạch của chứng minh rất ngắn. Ta xây dựng một hạng thức bằng $f$ trên các tập hữu hạn $S \subseteq A^n$ ngày càng lớn. Khi $|S| \le d$, các giá trị của $f$ trên $S$ nằm trong một đại số con của một lũy thừa của $A$ sinh bởi các cột của $S$. Khi đó một hạng thức biểu diễn bộ giá trị đó qua các phần tử sinh sẽ làm được việc này. Khi $S$ lớn hơn, ta bỏ đi mỗi lần một điểm, và hạng thức gần nhất trí bỏ phiếu.

::: theorem thm:jns-baker-pixley (Định lý Baker-Pixley) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $A$ là một đại số hữu hạn có một hạng thức gần nhất trí có số ngôi $d + 1$. Cho $n \ge 1$ và $f \colon A^n \to A$. Khi đó $f$ là một phép toán hạng thức của $A$ khi và chỉ khi $f$ bảo toàn mỗi đại số con của $A^d$.
:::

::: proof
Cho $f = s^A$ với $s \in T(X_n)$, cho $R$ là một đại số con của $A^d$, và cho $r_1, \dots, r_n \in R$. Theo @prop:hsp-term-preserved (3), $f(r_1, \dots, r_n) = s^{A^d}(r_1, \dots, r_n)$, và theo (4) phần tử này là $s^R(r_1, \dots, r_n) \in R$.

Ngược lại, cho $f$ bảo toàn mỗi đại số con của $A^d$, và cho $t$ là hạng thức gần nhất trí. Ta chứng minh rằng với mỗi tập hữu hạn $S \subseteq A^n$, có ít nhất một $s \in T(X_n)$ sao cho $s^A(a) = f(a)$ với mọi $a \in S$. Vì $A^n$ hữu hạn, trường hợp $S = A^n$ khi đó cho $f = s^A$. Ta dùng quy nạp theo $|S|$. Với $S = \varnothing$, lấy $s = x_1$.

Cho $S = \{a^1, \dots, a^k\}$ với $1 \le k \le d$. Với $i = 1, \dots, n$, cho $c_i \in A^k$ là cột $(a^1(i), \dots, a^k(i))$, và đặt $e = (f(a^1), \dots, f(a^k))$. Cho $R = \operatorname{Sg}^{A^k}(\{c_1, \dots, c_n\})$. Ánh xạ $\iota \colon A^k \to A^d$ lặp lại tọa độ cuối,
$$ \iota(b(1), \dots, b(k)) = (b(1), \dots, b(k), b(k), \dots, b(k)) , $$
là một đồng cấu đơn ánh, vì các phép toán của $A^k$ và $A^d$ tác động theo từng tọa độ. Vậy $\iota(R)$ là một đại số con của $A^d$, và $f$ bảo toàn nó. Xét từng tọa độ, $f(\iota(c_1), \dots, \iota(c_n)) = \iota(e)$. Do đó $\iota(e) \in \iota(R)$, và $e \in R$.

Theo @prop:hsp-term-preserved (5), $e = h(s_0)$ với một hạng thức $s_0 \in T(X_\omega)$ và một đồng cấu $h \colon T(X_\omega) \to A^k$ với $h(X_\omega) \subseteq \{c_1, \dots, c_n\}$. Với mỗi $x \in X_\omega$, cho $g(x)$ là chỉ số $i$ nhỏ nhất sao cho $h(x) = c_i$. Theo @lem:hsp-term-universal, $x \mapsto x_{g(x)}$ mở rộng thành một đồng cấu $\sigma \colon T(X_\omega) \to T(X_n)$. Cho $h' \colon T(X_n) \to A^k$ là đồng cấu với $h'(x_i) = c_i$. Khi đó $h' \circ \sigma$ và $h$ bằng nhau trên $X_\omega$, nên chúng bằng nhau theo @lem:hsp-term-universal. Đặt $s = \sigma(s_0)$. Khi đó
$$ s^{A^k}(c_1, \dots, c_n) = h'(s) = h(s_0) = e . $$
Theo @prop:hsp-term-preserved (3), tọa độ $j$ của phương trình này nói rằng $s^A(a^j) = f(a^j)$.

Cho $|S| \ge d + 1$, và chọn các phần tử phân biệt $a^1, \dots, a^{d+1} \in S$. Theo giả thiết quy nạp, với mỗi $j \le d + 1$ có $s_j \in T(X_n)$ bằng $f$ trên $S \setminus \{a^j\}$. Cho $s \in T(X_n)$ là ảnh của $t$ qua đồng cấu $T(X_{d+1}) \to T(X_n)$ với $x_j \mapsto s_j$. Như trong đoạn trước, @lem:hsp-term-universal cho
$$ s^A(a) = t^A(s_1^A(a), \dots, s_{d+1}^A(a)) \qquad (a \in A^n) . $$
Cho $a \in S$. Khi đó $a$ nằm trong $S \setminus \{a^j\}$ với mọi $j$, trừ nhiều nhất một giá trị. Vậy ít nhất $d$ trong các giá trị $s_j^A(a)$ bằng $f(a)$, và @eq:jns-nu cho $s^A(a) = f(a)$.
:::

Chứng minh chỉ dùng hạng thức gần nhất trí ở bước cuối, và chỉ dùng tính hữu hạn của $A$ để đi đến $S = A^n$. Burris và Sankappanavar chứng minh trường hợp của một hạng thức đa số và đặt tên nó theo Baker và Pixley [@burrissankappanavar1981, Chapter IV, Definition 10.3 and Lemma 10.4, pp. 171-173]. Họ trích dẫn bài báo năm 1975 của Baker và Pixley [@bakerpixley1975]; sách này đã không mở bài báo đó. Bước cơ sở của họ xét riêng trường hợp một điểm và trường hợp hai điểm.

::: example ex:jns-interpolation (Nội suy trên dàn 2)
Cho $A$ là dàn $\mathbf{2}$, với hạng thức đa số $m$ của @prop:jns-majority-cd, nên $d = 2$. Ta viết $x, y, z$ thay cho $x_1, x_2, x_3$. Cho $f(x, y, z) = x \vee (y \wedge z)$, và lấy
$$ S = \{a^1, a^2, a^3\} , \qquad a^1 = (1, 0, 0) , \quad a^2 = (0, 1, 1) , \quad a^3 = (0, 1, 0) , $$
với $f(a^1) = 1$, $f(a^2) = 1$ và $f(a^3) = 0$. Hạng thức $z$ bằng $f$ trên $\{a^2, a^3\}$. Hạng thức $x$ bằng $f$ trên $\{a^1, a^3\}$, và $x \vee y$ bằng $f$ trên $\{a^1, a^2\}$. Vậy $s = m(z, x, x \vee y)$ bằng $f$ trên $S$. Tại $a^1$ nó là $m(0, 1, 1) = 1$, tại $a^2$ nó là $m(1, 0, 1) = 1$, và tại $a^3$ nó là $m(0, 0, 1) = 0$. @fig:jns-interpolation cho thấy phép bỏ phiếu.

Bước cơ sở tìm ra hạng thức $z$ theo cách sau. Các cột của $\{a^2, a^3\}$ là $c_1 = (0, 0)$, $c_2 = (1, 1)$ và $c_3 = (1, 0)$, và $e = (1, 0) = c_3$. Vậy $s = x_3$, tức là $z$.
:::

::: figure fig:jns-interpolation {fig=a14-jns-interpolation width=0.85}
Bước quy nạp của @thm:jns-baker-pixley trong @ex:jns-interpolation. Mỗi hạng thức $z$, $x$ và $x \vee y$ bằng $f$ tại hai trong ba điểm và có thể sai tại điểm thứ ba. Tại mỗi điểm, hạng thức đa số lấy giá trị của ít nhất hai trong ba hạng thức đó.
:::

Cùng cách bỏ phiếu đó cho một sự kiện về các đại số con của các lũy thừa.

::: proposition prop:jns-projections (Các phép chiếu xác định đại số con) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Cho $A$ là một đại số có một hạng thức gần nhất trí có số ngôi $d + 1$. Cho $n \ge d$, cho $R$ là một đại số con của $A^n$, và cho $a \in A^n$. Với $K \subseteq \{1, \dots, n\}$, viết $a|_K$ cho thu hẹp của $a$ lên $K$, và $R|_K = \{ r|_K : r \in R \}$. Khi đó $a \in R$ khi và chỉ khi $a|_K \in R|_K$ với mỗi $K$ có $|K| = d$.
:::

::: proof
Nếu $a \in R$, thì $a|_K \in R|_K$ với mỗi $K$. Ngược lại, cho $a|_K \in R|_K$ với mỗi $K$ có $|K| = d$, và cho $t$ là hạng thức gần nhất trí. Bằng quy nạp theo $|K|$, ta chứng minh rằng $a|_K \in R|_K$ với mỗi $K$ có $d \le |K| \le n$. Trường hợp $|K| = d$ là giả thiết. Cho $|K| > d$, và chọn các chỉ số phân biệt $i_1, \dots, i_{d+1} \in K$. Với mỗi $j$, tập $K \setminus \{i_j\}$ có ít nhất $d$ phần tử. Theo giả thiết quy nạp, có ít nhất một $r^j \in R$ bằng $a$ trên $K \setminus \{i_j\}$. Đặt $r = t(r^1, \dots, r^{d+1})$, tính trong $A^n$; khi đó $r \in R$. Với $i \in K$, nhiều nhất một $r^j$ có thể khác $a$ tại $i$, cụ thể là phần tử $r^j$ có $i_j = i$. Vậy $r(i) = t^A(r^1(i), \dots, r^{d+1}(i)) = a(i)$ theo @eq:jns-nu và @prop:hsp-term-preserved (3). Do đó $a|_K = r|_K \in R|_K$. Trường hợp $K = \{1, \dots, n\}$ cho $a \in R$.
:::

Điều này cho một chứng minh thứ hai của chiều khó của @thm:jns-baker-pixley. Cho $f$ bảo toàn mỗi đại số con của $A^d$. Trước hết, $f$ bảo toàn mỗi đại số con $R$ của $A^s$ với mọi $s \ge d$. Thật vậy, cho $r_1, \dots, r_n \in R$ và $a = f(r_1, \dots, r_n)$. Với $|K| = d$, tập $R|_K$ là ảnh của $R$ qua một đồng cấu lên $A^K$, nên nó là một đại số con của $A^K \cong A^d$. Vậy $a|_K = f(r_1|_K, \dots, r_n|_K) \in R|_K$, và $a \in R$ theo @prop:jns-projections. Với $s < d$, hãy dùng ánh xạ $\iota$ của chứng minh trên. Bây giờ lấy lũy thừa $A^{A^n}$, với $|A^n|$ tọa độ, và đại số con của nó sinh bởi các phép chiếu $p_1, \dots, p_n$. Theo @prop:hsp-locally-finite (1), các phần tử của đại số con này là các phép toán hạng thức của $A$. Bộ $f(p_1, \dots, p_n)$ có tọa độ $f(p_1(a), \dots, p_n(a)) = f(a)$ tại $a \in A^n$, nên nó chính là $f$. Do đó $f$ là một phép toán hạng thức.

Định lý này đưa một câu hỏi về mọi phép toán hạng thức về một phép kiểm tra hữu hạn trên các đại số con của $A^d$. Trong cuốn A22, Thỏa mãn ràng buộc, các tập con của các lũy thừa của $A$ đóng đối với các phép toán của nó đóng vai trò các quan hệ ràng buộc. Một bài báo của Barto và Kozik nghiên cứu các bài toán thỏa mãn ràng buộc mà các phương pháp nhất quán địa phương giải được, như tên của bài báo nói [@bartokozik2014]. Sách này đã không mở bài báo đó.

::: check chk:jns-baker-pixley

1. Hãy viết một hạng thức gần nhất trí có số ngôi $4$ cho các dàn.
2. Phép lấy phần bù $x \mapsto x'$ trên $\{0, 1\}$ có bảo toàn dàn con $\{(0, 0), (0, 1), (1, 1)\}$ của $\mathbf{2}^2$ không? Khi đó @thm:jns-baker-pixley nói gì?
:::
