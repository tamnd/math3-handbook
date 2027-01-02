---
title: "Nguyên lý chẻ"
source: content/G11-characteristic-classes/02-stiefel-whitney/04-swhc-splitting.md
source_hash: "a25166f3"
translator: agent
reviewed_by: ""
---

Theo công thức Whitney, một tổng các phân thớ đường $L_1 \oplus \cdots \oplus L_k$ có lớp toàn phần $\prod_i (1 + w_1(L_i))$. Vậy các lớp của nó là các đa thức đối xứng sơ cấp theo các lớp bậc $1$. Mục này chứng tỏ rằng mỗi phân thớ trở thành một tổng như thế sau một phép kéo lùi không làm mất đối đồng điều. Khi đó một công thức cho các lớp chỉ cần được chứng minh cho các tổng của các phân thớ đường. Thứ tự của các nhân tử trong một tích các lớp không quan trọng: theo @thm:cup-commutative, $u v = (-1)^{p q} \, v u = v u$ trong $H^*(X)$, vì $-1 = 1$ trong $\mathbb{Z}/2$.

## Tích của các không gian xạ ảnh

Đặt $a_i = \mathrm{pr}_i^* a \in H^1((\mathbb{R}P^\infty)^k)$. Tích $(\mathbb{R}P^\infty)^k$ là một phức CW, vì mỗi nhân tử có đếm được ô [@hatcher2002, Định lý A.6, tr. 524].

::: lemma lem:swhc-rp-products (Đối đồng điều của một tích các không gian xạ ảnh) {lean="none: Mathlib không có đối đồng điều kỳ dị"}
Ta có $H^*((\mathbb{R}P^\infty)^k) = \mathbb{Z}/2[a_1, \dots, a_k]$, một vành đa thức theo $k$ biến bậc $1$.
:::

::: proof
Ta dùng quy nạp theo $k$. Trường hợp $k = 1$ là @eq:swhc-rp-infinity. Đặt $X = (\mathbb{R}P^\infty)^{k-1}$, $Y = X \times \mathbb{R}P^\infty$ và $Z = X \times \mathbb{R}P^N$. Các ô của $Y$ có số chiều không quá $N$ nằm trong phức con $Z$, nên $Y^N = Z^N$. Theo phần 3 của @lem:cell-skeleta và @thm:coh-uct, các phép thu hẹp $H^i(Y) \to H^i(Y^N)$ và $H^i(Z) \to H^i(Z^N)$ là các đẳng cấu với $i < N$. Vậy $H^i(Y) \to H^i(Z)$ là một đẳng cấu với $i < N$. Theo @cor:swhc-kunneth với $F = \mathbb{R}P^N$ và @thm:cup-projective, $H^*(Z)$ có cơ sở $\mathrm{pr}_X^*(m) \, a_k^j$, với $m$ là các đơn thức theo $a_1, \dots, a_{k-1}$ và $j \leq N$. Ở bậc $i < N$, mọi đơn thức đều có $j < N$. Vậy các đơn thức bậc $i$ theo $a_1, \dots, a_k$ tạo thành một cơ sở của $H^i(Y)$.
:::

::: proposition prop:swhc-tensor-lines (Lớp của một tích tensor các đường thẳng) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có các lớp Stiefel-Whitney"}
Cho $L$ và $L'$ là các phân thớ đường trên một không gian Hausdorff paracompact $X$. Khi đó $w_1(L \otimes L') = w_1(L) + w_1(L')$.
:::

::: proof
Cho $f$ và $f'$ phân loại $L$ và $L'$. Khi đó $L \otimes L' \cong (f, f')^* (\mathrm{pr}_1^* \gamma \otimes \mathrm{pr}_2^* \gamma)$ theo @prop:clsp-functors, nên nhờ tính tự nhiên, chỉ cần xét $\mathrm{pr}_1^* \gamma \otimes \mathrm{pr}_2^* \gamma$ trên $(\mathbb{R}P^\infty)^2$. Theo @lem:swhc-rp-products, lớp $w_1$ của nó là $\lambda a_1 + \mu a_2$ với $\lambda, \mu \in \mathbb{Z}/2$. Thu hẹp lên $\mathbb{R}P^\infty \times \{ \text{điểm} \}$. Ở đó phân thớ là $\gamma \otimes \varepsilon^1 \cong \gamma$, $a_1$ thu hẹp thành $a$ và $a_2$ thu hẹp thành $0$. Vậy $\lambda = 1$, và theo cùng cách $\mu = 1$. Lớp $w_1(\mathrm{pr}_1^* \gamma) + w_1(\mathrm{pr}_2^* \gamma)$ cũng là $a_1 + a_2$.
:::

## Cờ

Cho $E$ là một phân thớ hạng $k$ trên một không gian Hausdorff paracompact $X$, với một mêtric (@prop:clsp-metric). *Phân thớ cờ* của nó là
$$ \operatorname{Fl}(E) = \{ (L_1, \dots, L_k) : L_i \in P(E_b) \text{ với cùng một } b, \ L_i \perp L_j \text{ khi } i \neq j \} , $$
một không gian con của tích của $k$ bản sao của $P(E)$, với ánh xạ $q(L_1, \dots, L_k) = b$. Gọi $\ell_i$ là phân thớ kéo lùi của $\ell_E$ theo phép chiếu $\operatorname{Fl}(E) \to P(E)$ lên nhân tử thứ $i$, và đặt $x_i = w_1(\ell_i)$. Không gian $\operatorname{Fl}(\mathbb{R}^k)$ của phân thớ trên một điểm là compact, vì nó đóng trong $(\mathbb{R}P^{k-1})^k$.

Một tầm thường hóa đẳng cự $E_U \cong U \times \mathbb{R}^k$, có được theo phần 2 của @prop:clsp-metric, cho một phép đồng phôi $\operatorname{Fl}(E)_U \cong U \times \operatorname{Fl}(\mathbb{R}^k)$ theo phần 1 của @prop:swhc-projective-bundle. Vậy $q$ là một phân thớ với thớ compact $\operatorname{Fl}(\mathbb{R}^k)$. Chứng minh phần 2 của @prop:swhc-projective-bundle chỉ dùng điều này, nên $\operatorname{Fl}(E)$ paracompact và Hausdorff. Ánh xạ $(v_1, \dots, v_k) \mapsto v_1 + \cdots + v_k$ từ $\ell_1 \oplus \cdots \oplus \ell_k$ vào $q^* E$ liên tục và là một đẳng cấu trên mỗi thớ, vì các đường thẳng trực giao sinh ra $E_b$. Vậy nó là một đẳng cấu, như trong chứng minh của @lem:clsp-injections:
$$ q^* E \cong \ell_1 \oplus \cdots \oplus \ell_k . $$ {#eq:swhc-split}

::: lemma lem:swhc-flags (Đối đồng điều của các cờ) {lean="none: Mathlib không có đối đồng điều kỳ dị"}
Các đơn thức $x_1^{m_1} \cdots x_k^{m_k}$ sao cho $m_i \leq k - i$ với mọi $i$ tạo thành một cơ sở của $H^*(\operatorname{Fl}(\mathbb{R}^k))$.
:::

::: proof
Ta dùng quy nạp theo $k$. Với $k = 1$, không gian là một điểm và cơ sở là $1$. Cho $k \geq 2$, và gọi $V = \gamma^\perp$ là phân thớ bù của phân thớ tự nhiên trong $\mathbb{R}P^{k-1} \times \mathbb{R}^k$, có hạng $k - 1$. Thớ của $V$ tại $L_1$ là $L_1^\perp$, nên $(L_1, (L_2, \dots, L_k)) \mapsto (L_1, \dots, L_k)$ là một song ánh từ $\operatorname{Fl}(V)$ lên $\operatorname{Fl}(\mathbb{R}^k)$. Song ánh này liên tục, vì ánh xạ $P(V) \to \mathbb{R}P^{k-1}$, $(L_1, [v]) \mapsto [v]$, đến từ ánh xạ liên tục $v \mapsto v$ trên các vectơ khác không. Không gian $\operatorname{Fl}(V)$ là compact, vì $\mathbb{R}P^{k-1}$ được phủ bởi hữu hạn tập compact $C_j$, mỗi tập nằm trong một tập mở mà trên đó $V$ tầm thường, và mỗi mảnh trên $C_j$ là $C_j \times \operatorname{Fl}(\mathbb{R}^{k-1})$. Vậy song ánh là một phép đồng phôi. Qua nó, các phân thớ $\ell_2, \dots, \ell_k$ của $\operatorname{Fl}(\mathbb{R}^k)$ là các phân thớ $\ell_1, \dots, \ell_{k-1}$ của $\operatorname{Fl}(V)$, và $\ell_1$ là phân thớ kéo lùi của $\gamma$ từ $\mathbb{R}P^{k-1}$.

Thớ của $\operatorname{Fl}(V)$ tại $L_1$ là $\operatorname{Fl}(L_1^\perp) \cong \operatorname{Fl}(\mathbb{R}^{k-1})$. Theo giả thiết quy nạp, các đơn thức $x_2^{m_2} \cdots x_k^{m_k}$ với $m_i \leq k - i$ thu hẹp thành một cơ sở của mỗi thớ. Đáy $\mathbb{R}P^{k-1}$ là một phức CW. Theo @thm:swhc-leray-hirsch, đối đồng điều của $\operatorname{Fl}(\mathbb{R}^k)$ là tự do trên $H^*(\mathbb{R}P^{k-1}) = \mathbb{Z}/2[\alpha] / (\alpha^k)$ với cơ sở này. Nhờ tính tự nhiên, $\alpha$ kéo lùi thành $x_1$. Vậy các tích $x_1^{m_1} x_2^{m_2} \cdots x_k^{m_k}$ với $m_1 \leq k - 1$ tạo thành một cơ sở.
:::

::: theorem thm:swhc-splitting (Nguyên lý chẻ) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có phân thớ cờ"}
Cho $E$ là một phân thớ hạng $k$ trên một đáy tốt $X$, với một mêtric, và cho $q \colon \operatorname{Fl}(E) \to X$ là phân thớ cờ của nó. Khi đó $q^* E \cong \ell_1 \oplus \cdots \oplus \ell_k$, và $H^*(\operatorname{Fl}(E))$ là một môđun tự do trên $H^*(X)$ với cơ sở $x_1^{m_1} \cdots x_k^{m_k}$, $m_i \leq k - i$. Đặc biệt, $q^* \colon H^*(X) \to H^*(\operatorname{Fl}(E))$ là đơn ánh, và
$$ q^* w_i(E) = e_i(x_1, \dots, x_k) , $$ {#eq:swhc-split-classes}
trong đó $e_i$ là đa thức đối xứng sơ cấp thứ $i$.
:::

::: proof
Khẳng định thứ nhất là @eq:swhc-split. Nhờ tính tự nhiên, các lớp $x_i$ thu hẹp thành các lớp $x_i$ của mỗi thớ $\operatorname{Fl}(E_b) \cong \operatorname{Fl}(\mathbb{R}^k)$. Vậy @lem:swhc-flags và @thm:swhc-leray-hirsch cho cơ sở. Cơ sở chứa $1$, nên $q^*$ là đơn ánh. Theo @thm:swhc-axioms, $q^* w(E) = w(q^* E) = \prod_i (1 + x_i)$, và phần bậc $i$ là $e_i(x_1, \dots, x_k)$.
:::

Mục này không chứng tỏ rằng $\operatorname{Fl}(E)$ là một đáy tốt. Nó paracompact và Hausdorff, và các lớp chỉ cần có vậy. Phương pháp mà định lý này cho là **nguyên lý chẻ**. Để chứng minh một đồng nhất thức giữa các lớp của các phân thớ trên một đáy tốt, ta kéo lùi nó theo $q$ và chứng minh nó cho các tổng của các phân thớ đường.

## Tính duy nhất

::: proposition prop:swhc-unique (Các tính chất xác định các lớp) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có các lớp Stiefel-Whitney"}
Giả sử rằng mỗi phân thớ $E$ trên một đáy tốt $X$ có các lớp $w'_i(E) \in H^i(X)$ thỏa mãn bốn phần của @thm:swhc-axioms, với các phân thớ trên các đáy tốt và các ánh xạ giữa các đáy tốt. Khi đó $w'_i(E) = w_i(E)$ với mọi phân thớ $E$ như thế.
:::

::: proof
Cho $g \colon (\mathbb{R}P^\infty)^k \to \operatorname{Gr}_k$ phân loại $\mathrm{pr}_1^* \gamma \oplus \cdots \oplus \mathrm{pr}_k^* \gamma$. Cả hai không gian đều là phức CW, nên chúng là các đáy tốt.

Trước hết, $g^*$ là đơn ánh trên đối đồng điều. Cho $q \colon \operatorname{Fl}(\gamma_k) \to \operatorname{Gr}_k$ là phân thớ cờ, và cho $h_i \colon \operatorname{Fl}(\gamma_k) \to \mathbb{R}P^\infty$ phân loại $\ell_i$, với $h = (h_1, \dots, h_k)$. Khi đó $g h$ phân loại $\bigoplus_i h_i^* \gamma \cong q^* \gamma_k$, và $q$ phân loại $q^* \gamma_k$. Không gian $\operatorname{Fl}(\gamma_k)$ paracompact và Hausdorff, nên $q \simeq g h$ theo @thm:clsp-classification. Do đó $q^* = h^* g^*$, và $q^*$ là đơn ánh theo @thm:swhc-splitting.

Tiếp theo, tính chất về hạng và phép chuẩn hóa cho $w'(\mathrm{pr}_i^* \gamma) = \mathrm{pr}_i^* w'(\gamma) = 1 + a_i$. Theo công thức Whitney,
$$ g^* w'(\gamma_k) = \prod_i (1 + a_i) = g^* w(\gamma_k) . $$
Vậy $w'(\gamma_k) = w(\gamma_k)$. Với một phân thớ $E$ hạng $k$ trên một đáy tốt $X$, có ánh xạ phân loại $f$, tính tự nhiên cho $w'(E) = f^* w'(\gamma_k) = f^* w(\gamma_k) = w(E)$.
:::

## Đa thức đối xứng

Cho $A$ là một vành giao hoán có đơn vị $1$. Một đa thức $p \in A[t_1, \dots, t_k]$ là *đối xứng* nếu mọi hoán vị của các biến đều giữ nó cố định. Các *đa thức đối xứng sơ cấp* là $e_i = \sum_{j_1 < \cdots < j_i} t_{j_1} \cdots t_{j_i}$, nên $\prod_j (1 + t_j) = \sum_i e_i$. Ta sắp các đơn thức $t^\alpha = t_1^{\alpha_1} \cdots t_k^{\alpha_k}$ *theo thứ tự từ điển*: $t^\alpha > t^\beta$ nếu $\alpha_j > \beta_j$ tại chỉ số $j$ đầu tiên có $\alpha_j \neq \beta_j$. Thứ tự này là toàn phần, và $t^\alpha > t^\beta$ kéo theo $t^\alpha t^\gamma > t^\beta t^\gamma$. *Đơn thức cao nhất* của $p \neq 0$ là đơn thức lớn nhất của nó có hệ số khác không.

::: lemma lem:swhc-symmetric (Đa thức đối xứng) {lean="none: Mathlib phát biểu điều này thành MvPolynomial.esymmAlgEquiv, và chương này không có hộp Lean"}
Mỗi đa thức đối xứng $p \in A[t_1, \dots, t_k]$ có dạng $P(e_1, \dots, e_k)$ với đúng một đa thức $P \in A[s_1, \dots, s_k]$.
:::

::: proof
Với $\beta \in \mathbb{N}^k$, đặt $\alpha(\beta) = (\beta_1 + \cdots + \beta_k, \ \beta_2 + \cdots + \beta_k, \ \dots, \ \beta_k)$. Đơn thức cao nhất của $e_i$ là $t_1 \cdots t_i$, với hệ số $1$. Các đơn thức cao nhất nhân với nhau, và tích của các hệ số là $1$. Vậy đơn thức cao nhất của $e^\beta = e_1^{\beta_1} \cdots e_k^{\beta_k}$ là $t^{\alpha(\beta)}$, với hệ số $1$.

*Sự tồn tại.* Một hoán vị giữ nguyên bậc, nên mỗi phần thuần nhất của $p$ là đối xứng, và ta có thể lấy $p$ thuần nhất bậc $d$. Gọi $c \, t^\alpha$ là hạng tử cao nhất của nó. Khi đó $\alpha_1 \geq \alpha_2 \geq \cdots \geq \alpha_k$. Thật vậy, nếu $\alpha_j < \alpha_{j+1}$, thì phép đổi chỗ $t_j$ và $t_{j+1}$ cho một đơn thức lớn hơn với cùng hệ số $c$. Đặt $\beta_j = \alpha_j - \alpha_{j+1}$, với $\alpha_{k+1} = 0$, nên $\alpha(\beta) = \alpha$. Khi đó $p - c \, e^\beta$ đối xứng và thuần nhất bậc $d$, và nó bằng $0$ hoặc có một đơn thức cao nhất nhỏ hơn. Có hữu hạn đơn thức bậc $d$, nên sau hữu hạn bước ta đi tới $0$. Tổng của các hạng tử $c \, e^\beta$ là $P(e_1, \dots, e_k)$.

*Tính duy nhất.* Ánh xạ $\beta \mapsto \alpha(\beta)$ là đơn ánh, vì $\beta_j = \alpha_j - \alpha_{j+1}$. Cho $P = \sum c_\beta s^\beta \neq 0$, và lấy $\beta$ có $c_\beta \neq 0$ sao cho $t^{\alpha(\beta)}$ lớn nhất. Mỗi $e^{\beta'}$ khác trong $P(e)$ chỉ có các đơn thức không lớn hơn $t^{\alpha(\beta')} < t^{\alpha(\beta)}$. Vậy hệ số của $t^{\alpha(\beta)}$ trong $P(e_1, \dots, e_k)$ là $c_\beta \neq 0$, và $P(e_1, \dots, e_k) \neq 0$. Hai đa thức có cùng giá trị thì hiệu của chúng có giá trị $0$, nên chúng bằng nhau.
:::

::: proposition prop:swhc-tensor (Tích tensor với một phân thớ đường) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có các lớp Stiefel-Whitney"}
Cho $E$ là một phân thớ hạng $k$ và $L$ là một phân thớ đường trên một không gian Hausdorff paracompact $X$. Khi đó
$$ w(E \otimes L) = \sum_{i=0}^{k} w_i(E) \, (1 + w_1(L))^{k-i} . $$
:::

::: proof
Như trong chứng minh của @prop:swhc-tensor-lines, chỉ cần xét trường hợp phổ dụng trên $\operatorname{Gr}_k \times \mathbb{R}P^\infty$, một phức CW và do đó là một đáy tốt. Cho $q$ là phân thớ cờ của $E$ và $y = q^* w_1(L)$. Khi đó $q^*(E \otimes L) \cong \bigoplus_i \ell_i \otimes q^* L$, và theo @prop:swhc-tensor-lines
$$ q^* w(E \otimes L) = \prod_{j=1}^k ((1 + y) + x_j) = \sum_{i=0}^k e_i(x_1, \dots, x_k) \, (1 + y)^{k-i} . $$
Theo @eq:swhc-split-classes, đây là ảnh qua $q^*$ của vế phải, và $q^*$ là đơn ánh.
:::

::: check chk:swhc-splitting

1. Với $k = 2$, hãy liệt kê cơ sở của $H^*(\operatorname{Fl}(\mathbb{R}^2))$ mà @lem:swhc-flags cho. Không gian $\operatorname{Fl}(\mathbb{R}^2)$ là không gian nào?
2. Hãy viết $t_1^2 + t_2^2 + t_3^2$ thành một đa thức theo $e_1, e_2, e_3$ trên $\mathbb{Z}$.
3. Hãy tính $w(\gamma^1_n \otimes \gamma^1_n)$ trên $\mathbb{R}P^n$ theo hai cách.
:::
