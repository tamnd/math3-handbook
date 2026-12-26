---
title: "Cây, tích và mã"
source: content/F9-forcing/09-martins-axiom/04-itma-consequences.md
source_hash: "4b9ddd21"
translator: agent
reviewed_by: ""
---

Ba hệ quả nữa của tiên đề thuộc về chính lý thuyết tập hợp. Hai hệ quả đầu loại trừ những đối tượng tồn tại nếu $\mathbf{V} = \mathbf{L}$. Hệ quả thứ ba tính các lũy thừa của bản số.

## Không có đường thẳng Suslin

Trong Mục 3.7, nguyên lý ◊ cho một cây Suslin, và do đó cho một đường thẳng Suslin. Một cây như vậy tự nó là một poset có ccc, và chính điều đó loại trừ nó.

::: theorem thm:itma-suslin (MA và giả thuyết Suslin)
Nếu $\mathrm{MA}(\aleph_1)$ đúng, thì không có đường thẳng Suslin nào. Vậy giả thuyết Suslin đúng.
:::

::: proof
Giả sử có một đường thẳng Suslin. Theo @thm:gchl-suslin-line, có một cây Suslin, và theo @lem:gchl-normal-tree, có một cây Suslin chuẩn tắc $T$. Ta lật ngược cây này: cho $\mathbb{P}_T$ là tập $T$ với thứ tự $s \le t$ khi và chỉ khi $s = t$ hoặc $s$ nằm trên $t$ trong cây. Gốc là điều kiện lớn nhất. Hai đỉnh có một mở rộng chung khi và chỉ khi chúng so sánh được trong cây. Thật vậy, các đỉnh nằm dưới một đỉnh cho trước tạo thành một xích. Vậy một phản xích của poset là một phản xích của cây, và $\mathbb{P}_T$ có ccc.

Với $\alpha < \omega_1$, cho $D_\alpha$ là tập các đỉnh có chiều cao ít nhất là $\alpha$. Vì $T$ chuẩn tắc, mỗi đỉnh có một đỉnh nằm trên nó ở mỗi tầng cao hơn (@def:gchl-normal-tree). Vậy $D_\alpha$ trù mật. Theo $\mathrm{MA}(\aleph_1)$, có một bộ lọc $G$ gặp tất cả $\aleph_1$ tập này. Hai phần tử bất kỳ của $G$ tương thích, nên $G$ là một xích trong $T$. Xích này có các đỉnh với chiều cao đếm được lớn tùy ý, nên nó không đếm được. Nhưng một cây Suslin không có xích không đếm được. Đây là một mâu thuẫn.
:::

## Nhiều điều kiện tương thích

Một tập không đếm được trong một poset có ccc chứa hai điều kiện tương thích. Khi có $\mathrm{MA}(\aleph_1)$, tập đó chứa không đếm được điều kiện đôi một tương thích. Ta muốn có một bộ lọc chứa không đếm được điều kiện trong số các điều kiện cho trước. Muốn vậy, ta phải bắt đầu ở đúng chỗ: ở dưới một điều kiện không bao giờ mất liên hệ với họ này.

::: lemma lem:itma-often (Một điều kiện luôn giữ tính tương thích)
Cho $\mathbb{P}$ có ccc, và cho $(p_\alpha)_{\alpha < \omega_1}$ là một họ các điều kiện. Khi đó có một $\beta < \omega_1$ sao cho mỗi $q \le p_\beta$ tương thích với $p_\alpha$ với không đếm được $\alpha$.
:::

::: proof
Giả sử không có $\beta$ nào như vậy. Khi đó với mỗi $\beta < \omega_1$, có một $q_\beta \le p_\beta$ chỉ tương thích với $p_\alpha$ với đếm được $\alpha$. Vậy có một $h(\beta) < \omega_1$ sao cho
$$ q_\beta \perp p_\alpha \quad \text{với mọi } \alpha \ge h(\beta) . $$ {#eq:itma-lost}
Ta chọn $\beta_\xi$ với $\xi < \omega_1$ bằng đệ quy: cho $\beta_\xi$ là số thứ tự nhỏ nhất không nhỏ hơn $h(\beta_\eta)$ với mỗi $\eta < \xi$. Đây là một số thứ tự đếm được. Cho $\eta < \xi$. Theo @eq:itma-lost, $q_{\beta_\eta}$ không tương thích với $p_{\beta_\xi}$, và do đó không tương thích với điều kiện mạnh hơn $q_{\beta_\xi}$. Vậy các điều kiện $q_{\beta_\xi}$ với $\xi < \omega_1$ đôi một không tương thích. Chúng cũng đôi một khác nhau, vì một điều kiện tương thích với chính nó. Vậy chúng tạo thành một phản xích không đếm được, trái với ccc.
:::

::: lemma lem:itma-knaster (Không đếm được điều kiện tương thích)
Giả sử $\mathrm{MA}(\aleph_1)$ đúng. Cho $\mathbb{P}$ có ccc, và cho $(p_\alpha)_{\alpha < \omega_1}$ là một họ các điều kiện. Khi đó có một bộ lọc $G$ trên $\mathbb{P}$ và một tập không đếm được $K \subseteq \omega_1$ với $p_\alpha \in G$ với mọi $\alpha \in K$. Nói riêng, các $p_\alpha$ với $\alpha \in K$ đôi một tương thích.
:::

::: proof
Lấy $\beta$ như trong @lem:itma-often, và đặt $\mathbb{Q} = \{q \in \mathbb{P} : q \le p_\beta\}$, với điều kiện lớn nhất $p_\beta$. Một mở rộng chung của hai phần tử của $\mathbb{Q}$ thuộc $\mathbb{Q}$. Vậy $\mathbb{Q}$ có ccc. Với $\gamma < \omega_1$, đặt
$$ D_\gamma = \{q \in \mathbb{Q} : q \le p_\alpha \text{ với một } \alpha \ge \gamma\} . $$
Mỗi $q \in \mathbb{Q}$ tương thích với $p_\alpha$ với một $\alpha \ge \gamma$ nào đó, và một mở rộng chung thuộc $D_\gamma$. Vậy $D_\gamma$ trù mật trong $\mathbb{Q}$. Theo $\mathrm{MA}(\aleph_1)$, có một bộ lọc $H$ trên $\mathbb{Q}$ gặp mỗi $D_\gamma$. Cho $G$ là tập mọi điều kiện của $\mathbb{P}$ nằm trên một phần tử nào đó của $H$. Đây là một bộ lọc trên $\mathbb{P}$. Tập $K = \{\alpha : p_\alpha \in G\}$ chứa một số thứ tự $\alpha \ge \gamma$ với mỗi $\gamma < \omega_1$, nên $K$ không đếm được.
:::

Như vậy ta đã giữ một lời hứa của Mục 7.6: khi có $\mathrm{MA}(\aleph_1)$, mỗi poset có ccc đều có tính chất Knaster (@def:pcar-knaster). Vậy tích của hai poset như vậy là an toàn.

::: theorem thm:itma-product (MA và các tích)
Giả sử $\mathrm{MA}(\aleph_1)$ đúng. Nếu $\mathbb{P}$ và $\mathbb{Q}$ có ccc, thì $\mathbb{P} \times \mathbb{Q}$ có ccc.
:::

::: proof
Cho các $(p_\alpha, q_\alpha)$ với $\alpha < \omega_1$ là những điều kiện của tích. Ta chỉ ra rằng có hai điều kiện trong số đó tương thích. Theo @lem:itma-knaster, có một tập không đếm được $K \subseteq \omega_1$ sao cho các $p_\alpha$ với $\alpha \in K$ đôi một tương thích. Vì $\mathbb{Q}$ có ccc, có $\alpha \ne \beta$ trong $K$ sao cho $q_\alpha$ và $q_\beta$ tương thích. (Nếu $q_\alpha = q_\beta$, điều đó cũng đúng.) Vậy $(p_\alpha, q_\alpha)$ và $(p_\beta, q_\beta)$ tương thích.
:::

Khi không có MA, khẳng định này có thể sai. Nếu $T$ là một cây Suslin chuẩn tắc, thì $\mathbb{P}_T \times \mathbb{P}_T$ không có ccc (@prop:pcar-suslin-square). Vậy định lý cho một chứng minh thứ hai của @thm:itma-suslin.

## Các tập hầu rời nhau

Một tập có lực lượng $\aleph_1$ có bao nhiêu tập con? Có $2^{\aleph_1}$ tập con, và số này ít nhất là $2^{\aleph_0}$. Ta chỉ ra rằng khi có $\mathrm{MA}(\aleph_1)$, hai số này bằng nhau. Muốn vậy, ta mã hóa mỗi tập con của $\omega_1$ bằng *một* tập con của $\omega$. Mã này dùng một họ các tập vô hạn số tự nhiên hầu như không gặp nhau.

::: definition def:itma-almost-disjoint (Họ hầu rời nhau)
Cho $C$ là một tập đếm được. Một **họ hầu rời nhau** trên $C$ là một tập $\mathcal{A}$ gồm các tập con vô hạn của $C$ sao cho $A \cap B$ hữu hạn với mọi $A \ne B$ trong $\mathcal{A}$.
:::

Một họ gồm các tập con khác rỗng đôi một *rời nhau* của một tập đếm được là đếm được. Một họ hầu rời nhau có thể lớn hơn nhiều.

::: lemma lem:itma-branches (Các nhánh của cây nhị phân)
Có một họ hầu rời nhau có lực lượng $2^{\aleph_0}$ trên $\omega$.
:::

::: proof
Cho $C = 2^{<\omega}$ là tập mọi dãy hữu hạn các số không và số một. Với $x \in 2^\omega$, đặt
$$ A_x = \{x \restriction n : n \in \omega\} , $$
tức là nhánh mà $x$ tạo ra trong cây nhị phân. Nhánh này vô hạn. Cho $x \ne y$, và cho $k$ là chỗ đầu tiên với $x(k) \ne y(k)$. Khi đó $x \restriction n = y \restriction n$ khi và chỉ khi $n \le k$. Vậy $A_x \cap A_y$ có đúng $k + 1$ phần tử. Tập $C$ đếm được, và một song ánh từ $C$ lên $\omega$ chuyển họ này sang $\omega$.
:::

@fig:itma-almost-disjoint cho thấy hai phần tử của họ này.

::: figure fig:itma-almost-disjoint {fig=f9-itma-almost-disjoint width=0.9}
Hai nhánh của cây nhị phân. Chúng có chung ba đỉnh $\emptyset$, $0$ và $01$. Sau chỗ đầu tiên mà hai dãy khác nhau, chúng không có đỉnh chung nào.
:::

Bây giờ cho $\mathcal{A}$ là một họ hầu rời nhau trên $C$, và cho $X \subseteq C$. Tập $X$ chia họ này thành hai phần: các phần tử có giao hữu hạn với $X$, và các phần tử khác. Vậy $X$ là một mã của tập con
$$ \mathcal{A}_X = \{A \in \mathcal{A} : A \cap X \text{ hữu hạn}\} $$ {#eq:itma-code}
của $\mathcal{A}$.

::: example ex:itma-ones (Một mã tìm bằng tay)
Cho $\mathcal{A}$ là họ mọi nhánh $A_x$, và cho $X$ là tập các dãy hữu hạn có số cuối cùng là $1$. Đỉnh $x \restriction (n + 1)$ thuộc $X$ khi và chỉ khi $x(n) = 1$. Vậy $A_x \cap X$ hữu hạn khi và chỉ khi $x$ chỉ có hữu hạn số một. Như vậy riêng tập $X$ này đã mã hóa một tập đếm được các nhánh, trong số $2^{\aleph_0}$ nhánh. Trong @fig:itma-coding, nhánh ngoài cùng bên trái không gặp $X$ ở đâu cả, và nhánh ngoài cùng bên phải nằm trong $X$ từ đỉnh thứ hai trở đi.
:::

::: figure fig:itma-coding {fig=f9-itma-coding width=0.95}
Tập $X$ gồm các đỉnh kết thúc bằng $1$, vẽ thành các hình vuông tô đặc. Nhánh của $000\dots$ không gặp $X$, và nhánh của $1000\dots$ gặp $X$ một lần. Các nhánh của $0101\dots$ và của $111\dots$ gặp $X$ vô hạn lần.
:::

Những tập con nào của $\mathcal{A}$ có một mã? Nếu $\mathcal{A}$ có $2^{\aleph_0}$ phần tử, thì không phải mọi tập con đều có mã: chỉ có $2^{\aleph_0}$ tập $X$, mà $\mathcal{A}$ có nhiều tập con hơn thế. Đối với các họ nhỏ hơn, MA cho một mã của mỗi tập con.

::: theorem thm:itma-almost-disjoint (Mã hóa hầu rời nhau)
Giả sử $\mathrm{MA}(\kappa)$ đúng với một bản số vô hạn $\kappa$.

1. Cho $\mathcal{A}$ là một họ hầu rời nhau trên $\omega$ với $|\mathcal{A}| \le \kappa$, và cho $\mathcal{B} \subseteq \mathcal{A}$. Khi đó có một tập $X \subseteq \omega$ sao cho $X \cap A$ hữu hạn với mỗi $A \in \mathcal{B}$, và $X \cap A$ vô hạn với mỗi $A \in \mathcal{A} \setminus \mathcal{B}$.
2. Ta có $2^\kappa = 2^{\aleph_0}$.
:::

::: proof
*Phần 1.* Một điều kiện là một cặp $(s, F)$, trong đó $s$ là một tập con hữu hạn của $\omega$ và $F$ là một tập con hữu hạn của $\mathcal{B}$. Tập $s$ là một phần của $X$. Tập $F$ là một lời hứa: không có phần tử mới nào của $X$ thuộc một phần tử của $F$. Vậy đặt $(s', F') \le (s, F)$ nếu
$$ s \subseteq s', \qquad F \subseteq F', \qquad (s' \setminus s) \cap B = \emptyset \text{ với mỗi } B \in F . $$
Đây là một quan hệ phản xạ và bắc cầu, và $(\emptyset, \emptyset)$ là điều kiện lớn nhất.

*Tính chất ccc.* Điều kiện $(s, F \cup F')$ mở rộng $(s, F)$ và $(s, F')$. Chỉ có đếm được tập hữu hạn $s$. Vậy poset có ccc.

*Các tập trù mật.* Với $B \in \mathcal{B}$, cho $D_B$ là tập các điều kiện $(s, F)$ với $B \in F$. Tập này trù mật, vì $(s, F \cup \{B\}) \le (s, F)$. Với $A \in \mathcal{A} \setminus \mathcal{B}$ và $n \in \omega$, cho $E_{A, n}$ là tập các điều kiện $(s, F)$ sao cho $s \cap A$ có một phần tử lớn hơn $n$. Tập này cũng trù mật. Thật vậy, với $(s, F)$ cho trước, tập $A \cap B$ hữu hạn với mỗi $B$ trong số hữu hạn phần tử $B \in F$, vì $A \ne B$. Vậy tập vô hạn $A$ có một phần tử $k > n$ không thuộc $B \in F$ nào và không thuộc $s$. Khi đó $(s \cup \{k\}, F) \le (s, F)$ thuộc $E_{A, n}$.

*Mã.* Có không quá $\kappa$ tập trù mật như vậy. Cho $G$ là một bộ lọc gặp tất cả các tập này, và cho $X$ là hợp của mọi $s$ với $(s, F) \in G$. Nếu $A \in \mathcal{A} \setminus \mathcal{B}$, thì $X \cap A$ vô hạn nhờ các tập $E_{A, n}$. Cho $B \in \mathcal{B}$. Có một $(s, F) \in G$ với $B \in F$. Ta khẳng định rằng $X \cap B \subseteq s$. Cho $k \in X \cap B$, chẳng hạn $k \in s'$ với $(s', F') \in G$. Cho $(s'', F'') \in G$ là một mở rộng chung của $(s, F)$ và $(s', F')$. Khi đó $k \in s''$. Vì $B \in F$, không phần tử nào của $s'' \setminus s$ thuộc $B$. Vậy $k \in s$.

*Phần 2.* Ta có $\kappa < 2^{\aleph_0}$ theo @prop:itma-bounds. Vậy theo @lem:itma-branches, có một họ hầu rời nhau $\mathcal{A}$ trên $\omega$ có đúng $\kappa$ phần tử. Theo phần 1, ánh xạ $X \mapsto \mathcal{A}_X$ của @eq:itma-code đi từ $\mathcal{P}(\omega)$ *lên* $\mathcal{P}(\mathcal{A})$. Vậy $2^\kappa \le 2^{\aleph_0}$. Chiều ngược lại suy ra từ $\aleph_0 \le \kappa$.
:::

::: corollary cor:itma-regular (Continuum khi có MA)
Giả sử $\mathrm{MA}$ đúng. Khi đó $2^\kappa = 2^{\aleph_0}$ với mỗi bản số vô hạn $\kappa < 2^{\aleph_0}$, và $2^{\aleph_0}$ là một bản số chính quy.
:::

::: proof
Phần thứ nhất là định lý trên. Đặt $\kappa = \operatorname{cf}(2^{\aleph_0})$, và giả sử $\kappa < 2^{\aleph_0}$. Khi đó $2^\kappa = 2^{\aleph_0}$, nên $\operatorname{cf}(2^\kappa) = \operatorname{cf}(2^{\aleph_0}) = \kappa$. Nhưng $\operatorname{cf}(2^\kappa) > \kappa$ theo @cor:cof-cof-power. Đây là một mâu thuẫn.
:::

Vậy MA loại trừ giá trị $2^{\aleph_0} = \aleph_{\omega_1}$, là giá trị mà phương pháp của Mục 6.5 cho phép.

::: pitfall
Với mỗi tập con $\mathcal{B}$ của $\mathcal{A}$ có một poset, và mỗi lần dùng MA cho một mã. Ta không bao giờ đòi hỏi một bộ lọc dùng được cho mọi $\mathcal{B}$ cùng một lúc.
:::

::: check chk:itma-consequences
1. Trong poset của @thm:itma-almost-disjoint, cho $B_0 \in \mathcal{B}$ là tập các số chẵn. Hai điều kiện $(\{1\}, \{B_0\})$ và $(\{1, 4\}, \emptyset)$ có tương thích không? Nếu thay điều kiện thứ hai bằng $(\{1, 3\}, \emptyset)$ thì sao?
2. Tập $A_x \cap A_y$ có bao nhiêu phần tử với $x = 0011000\dots$ và $y = 0010111\dots$?
3. Chứng minh của @thm:itma-suslin dùng việc $T$ chuẩn tắc ở đâu?
4. Giả sử $\mathrm{MA}(\aleph_1)$ đúng. Có phải mỗi họ gồm $\aleph_1$ điều kiện trong $\operatorname{Fn}(\omega_1, \omega_1)$ đều chứa không đếm được điều kiện đôi một tương thích hay không?
:::
