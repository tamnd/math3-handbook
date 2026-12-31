---
title: "Bài tập"
source: content/F9-forcing/09-martins-axiom/exercises.md
source_hash: "0d233a65"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $M$ là một mô hình bắc cầu đếm được của ZFC. Ta viết $\mathfrak{c}$ cho $2^{\aleph_0}$.

::: exercise exr:itma-smaller {level=1}
Cho $\lambda < \kappa$ là các bản số vô hạn.

1. Vì sao từ $\mathrm{MA}(\kappa)$ suy ra $\mathrm{MA}(\lambda)$?
2. Giả sử $\mathrm{MA}(\kappa)$ đúng. Cho $p$ là một điều kiện trong một poset có ccc, và cho $\mathcal{D}$ là một tập gồm không quá $\kappa$ tập trù mật. Chỉ ra rằng có một bộ lọc chứa $p$ và gặp mỗi $D \in \mathcal{D}$.
:::

::: exercise exr:itma-collapse {level=1}
Tìm $\aleph_1$ tập con trù mật của $\operatorname{Fn}(\omega, \omega_1)$ sao cho không có bộ lọc nào gặp tất cả các tập này. Ở đây thiếu giả thiết nào của @def:itma-ma?
:::

::: exercise exr:itma-four {level=1}
Tìm một họ hầu rời nhau gồm bốn tập số tự nhiên, trong đó hai phần tử bất kỳ của họ có đúng một phần tử chung, và không có ba phần tử nào của họ có một phần tử chung. Sau đó tìm một tập có giao hữu hạn với hai phần tử của họ và có giao vô hạn với hai phần tử còn lại.
:::

::: exercise exr:itma-aleph-one {level=1}
Giả sử $\mathrm{MA}$ và $\mathfrak{c} = \aleph_2$ đúng. Cho $X$ là một tập gồm $\aleph_1$ số thực, và cho $f: \mathbb{R} \to \mathbb{R}$ là một hàm bất kỳ. Chỉ ra rằng $f[X]$ có độ đo không và là tập gầy.
:::

::: exercise exr:itma-closed {level=2}
Trong tiên đề Martin, ta có thể thay ccc bằng điều kiện rằng mỗi dãy giảm $p_0 \ge p_1 \ge \dots$ có một cận dưới hay không?

1. Chỉ ra trong ZFC: nếu $\mathbb{P}$ có tính chất này và $\mathcal{D}$ là một tập gồm $\aleph_1$ tập trù mật, thì có một bộ lọc gặp mỗi $D \in \mathcal{D}$.
2. Tìm một poset có tính chất này và $\aleph_2$ tập trù mật mà không có bộ lọc nào như vậy.
:::

::: exercise exr:itma-boolean {level=2}
Giả sử phát biểu của $\mathrm{MA}(\kappa)$ đúng với mọi poset $\mathbb{B} \setminus \{0\}$, trong đó $\mathbb{B}$ là một đại số Boole đầy đủ. Chứng minh $\mathrm{MA}(\kappa)$. (Dùng @lem:itma-small và @thm:fpos-completion.)
:::

::: exercise exr:itma-centered {level=2}
Giả sử $\mathrm{MA}(\aleph_1)$ đúng.

1. Cho $Y$ là một tập con không đếm được của một poset có ccc. Chỉ ra rằng $Y$ có một tập con không đếm được $Z$ sao cho hữu hạn phần tử bất kỳ của $Z$ có một mở rộng chung.
2. Cho $(\mathbb{P}_i)_{i \in I}$ là một họ các poset có ccc. *Tích với giá hữu hạn* gồm các hàm $p$ trên những tập hữu hạn $s \subseteq I$ với $p(i) \in \mathbb{P}_i$. Đặt $p' \le p$ nếu $\operatorname{dom}(p) \subseteq \operatorname{dom}(p')$ và $p'(i) \le p(i)$ với mọi $i \in \operatorname{dom}(p)$. Chỉ ra rằng tích này có ccc.
:::

::: exercise exr:itma-dominate {level=2}
Giả sử $\mathrm{MA}(\kappa)$ đúng, và cho $F \subseteq \omega^\omega$ có không quá $\kappa$ phần tử. Tìm một poset có các điều kiện là những cặp $(s, E)$ gồm một dãy hữu hạn $s$ và một tập hữu hạn $E \subseteq F$, và dùng poset này để tìm một $g$ với $f \le^* g$ với mọi $f \in F$. Không dùng Mục 9.8.
:::

::: exercise exr:itma-check-product {level=2}
Cho $\mathbb{P}, \mathbb{Q} \in M$ là các poset.

1. Chỉ ra rằng $(p, q) \mapsto (p, \check{q})$ là một đẳng cấu từ $\mathbb{P} \times \mathbb{Q}$ lên $\mathbb{P} * \check{\mathbb{Q}}$.
2. Cho $\dot{\mathbb{Q}}$ là một tên khác với $\mathbb{1} \Vdash \dot{\mathbb{Q}} = \check{\mathbb{Q}}$ và với cùng thứ tự, và cho mọi $\check{q}$ thuộc miền xác định của tên này. Chỉ ra rằng ánh xạ trên là một phép nhúng trù mật vào $\mathbb{P} * \dot{\mathbb{Q}}$. Vì sao nói chung ánh xạ đó không phải là toàn ánh?
:::

::: exercise exr:itma-limit-cohen {level=2}
Cho $\mathbb{P}_\omega$ là một phép lặp giá hữu hạn của các $\dot{\mathbb{Q}}_n$ với $n \in \omega$. Giả sử với mỗi $n$, phần tử lớn nhất của $\mathbb{P}_n$ cưỡng bức rằng $\dot{\mathbb{Q}}_n$ có hai phần tử không tương thích. Cho $\dot{a}_n, \dot{b}_n$ là tên của hai phần tử như vậy. Cho $G$ generic trên $\mathbb{P}_\omega$, và đặt $c(n) = 1$ nếu giá trị của $\dot{a}_n$ thuộc $H_n$, và $c(n) = 0$ trong trường hợp khác. Chỉ ra rằng $\{p \in \operatorname{Fn}(\omega, 2) : p \subseteq c\}$ là một bộ lọc generic đối với $M$. Vậy $M[G]$ có một số thực Cohen đối với $M$.
:::

::: exercise exr:itma-not-maximal {level=2}
1. Chỉ ra rằng một họ hầu rời nhau vô hạn đếm được trên $\omega$ không phải là tối đại: ta có thể thêm vào họ một tập vô hạn nữa.
2. Giả sử $\mathrm{MA}$ đúng. Chỉ ra rằng mỗi họ hầu rời nhau tối đại vô hạn trên $\omega$ có lực lượng $\mathfrak{c}$.
:::

::: exercise exr:itma-weak-power {level=2}
1. Chỉ ra rằng từ $\mathrm{MA}$ suy ra $2^{<\mathfrak{c}} = \mathfrak{c}$.
2. Chỉ ra rằng cả hai giả thiết về $\kappa$ trong @thm:itma-solovay-tennenbaum đều cần thiết: nếu một mở rộng ccc của $M$ thỏa mãn $\mathrm{MA}$ và $2^{\aleph_0} = \kappa$, thì $\kappa$ chính quy trong $M$ và $2^{<\kappa} = \kappa$ trong $M$.
:::

::: exercise exr:itma-luzin {level=3}
Giả sử $\mathrm{MA}$ đúng. Chỉ ra rằng có một tập $X \subseteq \mathbb{R}$ với $|X| = \mathfrak{c}$ sao cho $|X \cap N| < \mathfrak{c}$ với mỗi tập gầy $N$. (Có $\mathfrak{c}$ tập gầy là hợp của đếm được tập đóng.)
:::

::: exercise exr:itma-special {level=3}
Giả sử $\mathrm{MA}(\aleph_1)$ đúng, và cho $T$ là một cây Aronszajn. Ta chỉ ra rằng $T$ là đặc biệt: cây này là hợp của đếm được phản xích. Cho $\mathbb{S}$ là poset các hàm bộ phận hữu hạn $p$ từ $T$ vào $\omega$ với $p(s) \ne p(t)$ với mọi $s <_T t$ trong $\operatorname{dom}(p)$, với thứ tự $\supseteq$.

1. Chỉ ra rằng $T$ là đặc biệt nếu $\mathbb{S}$ có ccc.
2. Giả sử $\mathbb{S}$ không có ccc. Tìm một $n \ge 1$ và các tập đôi một rời nhau $\{x^\alpha_1, \dots, x^\alpha_n\} \subseteq T$ với $\alpha < \omega_1$, sao cho với mọi $\alpha < \beta$, có $i, j$ với $x^\alpha_i <_T x^\beta_j$.
3. Lấy một siêu lọc $U$ trên $\omega_1$ chứa mọi tập có phần bù đếm được. Chỉ ra rằng với một cặp $i, j$ nào đó và với không đếm được $\alpha$, ta có $\{\beta : x^\alpha_i <_T x^\beta_j\} \in U$. Tìm một xích không đếm được trong $T$.
:::

::: exercise exr:itma-random {level=3}
Cho GCH đúng trong $M$. Trước hết ta làm việc trong $M$. Đặt $I = \omega_2 \times \omega$, và cho $\mu$ là độ đo tích trên $2^I$, trong đó mỗi tọa độ là $0$ hoặc $1$ với xác suất $\frac{1}{2}$. Cho $\mathbb{B}$ là poset các tập có độ đo dương trong σ-đại số do các tọa độ sinh ra, với thứ tự $\subseteq$.

1. Chỉ ra rằng $\mathbb{B}$ có ccc và $|\mathbb{B}| = \aleph_2$.
2. Cho $p \Vdash \dot{f} \in \omega^\omega$. Tìm $q \le p$ và $g \in M$ với $q \Vdash \dot{f}(n) \le \check{g}(n)$ với mọi $n$. (Với mỗi $n$, giữ lại hữu hạn giá trị có thể có, và chỉ làm mất ít độ đo.)
3. Chỉ ra rằng $\mathfrak{d} = \aleph_1$ và $\mathfrak{c} = \aleph_2$ trong mở rộng.
:::

::: exercise exr:itma-tower {level=4 source=rothberger1948}
Chỉ ra rằng từ $\mathfrak{p} = \aleph_1$ suy ra $\mathfrak{t} = \aleph_1$. Giả sử $\mathfrak{p} = \aleph_1 < \mathfrak{t}$, và cho $\mathcal{F} = \{B_\alpha : \alpha < \omega_1\}$ có tính chất giao hữu hạn mạnh và không có giả giao.

1. Vì sao ta có thể giả sử rằng $\mathcal{F}$ đóng với các giao hữu hạn?
2. Cho $C_0 \supseteq C_1 \supseteq \dots$ là các tập sao cho mọi $C_n \cap B$ với $B \in \mathcal{F}$ đều vô hạn. Dùng $\aleph_1 < \mathfrak{b}$ để tìm một tập $C$ với $C \subseteq^* C_n$ với mọi $n$, sao cho mọi $C \cap B$ với $B \in \mathcal{F}$ đều vô hạn.
3. Xây dựng một dãy $(A_\alpha)_{\alpha < \omega_1}$ với $A_\beta \subseteq^* A_\alpha$ với $\alpha < \beta$ và $A_{\alpha + 1} \subseteq B_\alpha$. Tìm một mâu thuẫn.
4. Chứng minh không còn đúng ở chỗ nào với $\mathfrak{p} = \aleph_2$?
:::

::: exercise exr:itma-wait {level=2 compute=true}
Một nhiệm vụ $(\beta, \gamma)$ *chờ* từ bước $\beta$ đến lượt của nó. Xét các nhiệm vụ với $\beta, \gamma < 100$.

1. Tính thời gian chờ dài nhất và thời gian chờ trung bình đối với @alg:itma-bookkeeping. Dự đoán các công thức cho cạnh $n$ và chứng minh chúng.
2. Tìm thời gian chờ dài nhất đối với đường đi theo các đường chéo $\beta + \gamma = 0, 1, 2, \dots$, từ $(0, d)$ đến $(d, 0)$.
:::

::: exercise exr:itma-lean {level=2 lean=true}
Chứng minh trong Lean phần chính của @lem:itma-branches cho các dãy `x : ℕ → Bool`: mỗi nhánh là vô hạn, và các nhánh của hai dãy khác nhau có giao hữu hạn. Nhánh của `x` là tập các danh sách `(List.range n).map x`.
:::

## Cùng trao đổi

- *Giải thích cho một người bạn.* Vì sao tiên đề Martin đòi hỏi ccc, và vì sao tiên đề này chỉ nói về ít hơn $2^{\aleph_0}$ tập trù mật?
- Với giả thiết $\mathbf{V} = \mathbf{L}$, có một đường thẳng Suslin, còn khi có $\mathrm{MA}(\aleph_1)$ thì không có. Có phải một trong hai tiên đề gần với sự thật hơn không? Điều gì sẽ được coi là một lý do?
- *Dạy lại.* Vẽ một cây nhị phân có năm tầng trên sàn nhà. Hai người đi từ gốc xuống theo kết quả của việc tung đồng xu. So sánh thời gian họ đi chung với nhau với các số của Mục 9.9.
