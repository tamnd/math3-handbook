---
title: Lời giải
source: content/F3-set-theory/10-cumulative-hierarchy/solutions.md
source_hash: "b82aa0ee"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cum-stages
1. Tập $\{\{\emptyset\}\}$ có mã $2^1 = 2$, nên $\{\{\{\emptyset\}\}\}$ có mã $2^2 = 4$. Các phần tử của $V_3$ có các mã từ $0$ đến $3$, nên tập này không thuộc $V_3$. Nó thuộc $V_4$, tầng có các mã từ $0$ đến $15$.
2. Các tập $\{\{\emptyset\}\}$ và $\{\emptyset, \{\emptyset\}\}$, với các mã $2$ và $3$.
3. Mỗi phần tử của $V_\omega$ nằm trong một $V_n$ nào đó, và các phần tử của $V_n$ là các tập hữu hạn. Tập $V_\omega$ là vô hạn. Ngoài ra, không tập nào là phần tử của chính nó.
:::

::: answer chk:cum-rank
1. Các hạng là $2$, $3$ và $\omega$. Với tập thứ hai, $\operatorname{rank}(\{\{\emptyset\}\}) = 2$, nên tập đó có hạng $\max(0 + 1, 2 + 1) = 3$.
2. $\{\{\{\emptyset\}\}, \{\emptyset\}, \emptyset\}$.
3. $x \in V_\alpha$ đúng khi $\alpha > 5$, nên $x$ nằm trong $V_6, V_7, \dots$ và trong mỗi $V_\alpha$ với $\alpha \ge 6$.
:::

::: answer chk:cum-epsilon-induction
1. Giả sử mỗi $y \in x$ nằm trong một tầng nào đó, và đặt $\alpha_y$ là chỉ số nhỏ nhất như thế. Tiên đề thay thế cho tập $\{\alpha_y : y \in x\}$, với một cận trên nhỏ nhất $\alpha$. Khi đó $x \subseteq V_\alpha$, nên $x \in V_{\alpha + 1}$. Bước này dùng tiên đề thay thế. Cùng với quy nạp theo $\in$, điều này cho một chứng minh thứ hai của @thm:cum-foundation-hierarchy.
2. Không. Bằng quy nạp $F(n) = n$ với $n \in \omega$, nhưng $F(\omega) = \omega + 1$, trong khi $\operatorname{rank}(\omega) = \omega$. Hai hàm trùng nhau trên các tập mà các phần tử có một hạng lớn nhất, và trên $\emptyset$.
:::

::: answer chk:cum-where
1. $\omega + 2$.
2. Không. Một cặp số thực có hạng $\omega + 6$, nên $\mathbb{R} \times \mathbb{R}$ có hạng $\omega + 7$. Nó là một tập con của $V_{\omega + 7}$ và một phần tử của $V_{\omega + 8}$.
3. Không. Tập $\mathcal{P}(\omega)$ có hạng $\omega + 1$, nên nó thuộc $V_{\omega + 2}$, nhưng tập lũy thừa của nó có hạng $\omega + 2$. Chứng minh dùng $\operatorname{rank}(x) + 1 < \lambda$, điều cần $\lambda$ là một số thứ tự giới hạn.
:::

::: answer chk:cum-inaccessible
1. $\aleph_\omega$ kỳ dị, vì độ đồng cuối của nó là $\omega$. $\aleph_1$ không phải là một bản số giới hạn mạnh, vì $2^{\aleph_0} \ge \aleph_1$.
2. Có cho cả hai. $\mathbb{R} \in V_{\omega + 6}$ và $V_{\omega + \omega} \in V_{\omega + \omega + 1}$, và cả hai tầng đều ở dưới $\kappa$.
3. Tính chính quy chặn các hạng của các giá trị của $F$ dưới $\kappa$, và nó chặn lực lượng của các tầng giới hạn. Tính chất giới hạn mạnh cho $|V_{\alpha + 1}| = 2^{|V_\alpha|} < \kappa$, và cùng với đó $|x| < \kappa$ với mỗi $x \in V_\kappa$.
:::

::: answer chk:cum-reflection
1. Có với công thức đầu: $V_\omega$ bắc cầu, nên một phần tử của $x \in V_\omega$ thuộc $V_\omega$. Không với công thức thứ hai: câu này đúng trong $V$ nhưng sai trong $V_\omega$. Mỗi phần tử $x$ của $V_\omega$ là hữu hạn, và một song ánh từ một $n \in \omega$ nào đó lên $x$ cũng là một phần tử của $V_\omega$, nên $x$ cũng hữu hạn trong $V_\omega$.
2. Nó đúng trong $V_{\omega + \omega}$ theo @prop:cum-zermelo-model, và đúng trong $V$. Nó không có tham số, nên $V_{\omega + \omega}$ phản chiếu nó.
3. Chứng minh cần một câu $\sigma$ chứng minh được toàn bộ ZFC. ZFC chứng minh được rằng mỗi phần hữu hạn của ZFC có một mô hình $V_\alpha$, từng phần hữu hạn một. Nó không chứng minh được rằng một $V_\alpha$ là mô hình của mọi tiên đề.
:::

## Bài tập

::: solution exr:cum-list-stages
$V_2 = \{\emptyset, \{\emptyset\}\}$, với các mã $0$ và $1$. $V_3 = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$, với các mã $0$, $1$, $2$ và $3$. Các cây là: một nút đơn; một gốc có một con; một gốc có một con, và con đó có một con; và một gốc có hai con, một trong hai con có một con. @fig:cum-small-stages vẽ chúng.
:::

::: solution exr:cum-small-ranks
1. $3$. 2. $\{\emptyset, \{\emptyset\}\}$ có hạng $2$, nên tập có hạng $3$. 3. $\max(5 + 1, 4 + 1) = 6$, vì $\{3\}$ có hạng $4$. 4. $\{\omega\}$ và $\omega + 1 = \omega \cup \{\omega\}$ đều có hạng $\omega + 1$. 5. Mỗi cặp $(m, n)$ có hạng hữu hạn $\max(m, n) + 2$, và các hạng này không bị chặn, nên $\omega \times \omega$ có hạng $\omega$.
:::

::: solution exr:cum-v4-size
$|V_4| = 2^4 = 16$. Các phần tử có hạng đúng bằng $3$ là các phần tử của $V_4$ không thuộc $V_3$, nên có $16 - 4 = 12$ phần tử như thế. Một phần tử của $V_5$ có hai phần tử là một cặp gồm hai phần tử phân biệt của $V_4$, nên có $\binom{16}{2} = 120$ phần tử như thế.
:::

::: solution exr:cum-stage-transitive
Cho $x$ bắc cầu, và cho $z \in y \in \mathcal{P}(x)$. Khi đó $y \subseteq x$, nên $z \in x$, nên $z \subseteq x$, và $z \in \mathcal{P}(x)$. Ngược lại, cho $\mathcal{P}(x)$ bắc cầu, và cho $z \in y \in x$. Khi đó $y \in \{y\} \in \mathcal{P}(x)$, nên $y \in \mathcal{P}(x)$, tức là $y \subseteq x$, và $z \in x$. Với chứng minh thứ hai, dùng quy nạp theo $\alpha$: $V_0$ bắc cầu, $V_{\alpha + 1} = \mathcal{P}(V_\alpha)$ bắc cầu khi $V_\alpha$ bắc cầu, và một hợp các tập bắc cầu là bắc cầu.
:::

::: solution exr:cum-rank-powerset
Theo @exr:cum-subset-rank, $y \subseteq x$ kéo theo $\operatorname{rank}(y) \le \operatorname{rank}(x)$. Mỗi $y \in \mathcal{P}(x)$ có hạng không quá $\operatorname{rank}(x)$, và chính $x$ thuộc $\mathcal{P}(x)$. Vậy theo @prop:cum-rank-properties, phần 3, $\operatorname{rank}(\mathcal{P}(x)) = \operatorname{rank}(x) + 1$. Cùng phần đó cho $\operatorname{rank}(\{x\}) = \operatorname{rank}(x) + 1$. Mỗi phần tử của $\bigcup x$ là một phần tử của một $y \in x$ nào đó, nên nó có hạng nhỏ hơn $\operatorname{rank}(y) < \operatorname{rank}(x)$; do đó $\operatorname{rank}(\bigcup x) \le \operatorname{rank}(x)$. Với $x = \omega$, $\bigcup \omega = \omega$, và các hạng bằng nhau.
:::

::: solution exr:cum-subset-rank
Theo @def:cum-rank, $\operatorname{rank}(x) \le \alpha$ cho $x \subseteq V_{\operatorname{rank}(x)} \subseteq V_\alpha$. Ngược lại, nếu $x \subseteq V_\alpha$ thì $\alpha$ là một trong các số thứ tự trong định nghĩa, nên số nhỏ nhất không quá $\alpha$. Nếu $x \subseteq y$ thì $x \subseteq y \subseteq V_{\operatorname{rank}(y)}$, nên $\operatorname{rank}(x) \le \operatorname{rank}(y)$. Cuối cùng, $V_\alpha \subseteq V_\alpha$ cho $\operatorname{rank}(V_\alpha) \le \alpha$, và $\alpha \subseteq V_\alpha$ theo @prop:cum-rank-properties, phần 1, nên $\alpha = \operatorname{rank}(\alpha) \le \operatorname{rank}(V_\alpha)$.
:::

::: solution exr:cum-v-omega-countable
Phép mã hóa Ackermann của @thm:zfc-ackermann là một song ánh từ $V_\omega$ lên $\omega$, nên $V_\omega$ đếm được, và chứng minh định nghĩa song ánh mà không dùng tiên đề chọn. Với khẳng định thứ hai, dùng quy nạp theo $\alpha$. Với $\alpha = 0$, $|V_\omega| = \aleph_0 = \beth_0$. Với một số thứ tự kế tiếp, $|V_{\omega + \alpha + 1}| = 2^{|V_{\omega + \alpha}|} = 2^{\beth_\alpha} = \beth_{\alpha + 1}$. Với một số thứ tự giới hạn $\lambda$, $V_{\omega + \lambda}$ là hợp của các $V_{\omega + \alpha}$ với $\alpha < \lambda$. Lực lượng của nó ít nhất bằng mỗi $\beth_\alpha$, và không quá $|\lambda| \cdot \sup_{\alpha < \lambda} \beth_\alpha = \beth_\lambda$ theo @thm:crd-union-bound. Cận của hợp cần tiên đề chọn, để chọn một song ánh cho mỗi tập của hợp; việc dùng bản số cho các tập không được sắp thứ tự tốt cũng vậy.
:::

::: solution exr:cum-compute-sizes
Chương trình cho $|V_n| = 0, 1, 2, 4, 16, 65536$. Trong $V_5$ có $1, 1, 2, 12, 65520$ phần tử có các hạng $0, 1, 2, 3, 4$. Đây là các hiệu $|V_{r+1}| - |V_r|$ với $r = 0, \dots, 4$, vì các phần tử có hạng $r$ là các phần tử của $V_{r+1}$ không thuộc $V_r$.
:::

::: solution exr:cum-compute-rank
Hạng của các mã từ $0$ đến $20$ là $0, 1, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4$. Các mã $1000$ và $65535$ có hạng $4$, và $2^{40}$ có hạng $5$, vì $40$ có các phần tử $3$ và $5$, với hạng $2$ và $3$. Hạng bằng độ dài bit đúng với các mã từ $0$ đến $7$. Từ $8$ trở đi, hạng là $r$ với các mã từ $t(r)$ đến $t(r + 1) - 1$, và nó tăng chậm hơn nhiều so với độ dài bit.
:::

::: solution exr:cum-compute-closure
$\operatorname{TC}(4) = 7$, với các phần tử $0, 1, 2$. $\operatorname{TC}(16) = 23$, với các phần tử $0, 1, 2, 4$. $\operatorname{TC}(100) = 103$, với các phần tử $0, 1, 2, 5, 6$. $\operatorname{TC}(1000) = 1007$, với các phần tử $0, 1, 2, 3, 5, 6, 7, 8, 9$. Các mã bắc cầu nhỏ hơn $64$ là $0, 1, 3, 7, 11, 15, 23, 31, 39, 47, 55, 63$. Các số von Neumann $0, 1, 2, 3, 4$ có các mã $0, 1, 3, 11, 2059$, nên bốn số đầu nằm trong danh sách này. Các mã khác là các tập bắc cầu không phải là số thứ tự, như $7 = \{0, 1, \{1\}\}$ theo mã, tức là $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$.
:::

::: solution exr:cum-foundation-converse
Giả sử mỗi tập thuộc $\mathrm{WF}$, và cho $x$ là một tập khác rỗng. Mỗi phần tử của $x$ có một hạng, nên có $y \in x$ có hạng nhỏ nhất. Nếu $z \in x \cap y$ thì $\operatorname{rank}(z) < \operatorname{rank}(y)$ theo @prop:cum-rank-properties, phần 2, trái với cách chọn $y$. Vậy $x \cap y = \emptyset$, và tiên đề chính quy đúng. Các chứng minh của các phần của @prop:cum-rank-properties chỉ dùng các tầng, không dùng tiên đề chính quy, nên chúng đúng trong $\mathrm{WF}$ mà không cần tiên đề đó.
:::

::: solution exr:cum-omega-one
Mỗi quan hệ $R \subseteq \omega \times \omega$ có hạng không quá $\omega$, nên $R \in V_{\omega + 1}$, và tập $W$ các thứ tự tốt trên $\omega$ thuộc $V_{\omega + 2}$. Mỗi số thứ tự vô hạn đếm được $\beta$ là kiểu thứ tự của một $R \in W$ nào đó, và mỗi kiểu thứ tự của một $R \in W$ là vô hạn đếm được. Phép co Mostowski của $R$ là một đẳng cấu lên $\beta$, một tập các cặp có hạng nhỏ hơn $\omega_1$, nên nó thuộc $V_{\omega_1}$. Vậy công thức “$\beta$ là kiểu thứ tự của $R$” có cùng nghĩa trong $V_{\omega_1}$ như trong $V$. Tiên đề thay thế trong $V_{\omega_1}$ sẽ làm cho ảnh $\omega_1 \setminus \omega$ của ánh xạ này là một phần tử của $V_{\omega_1}$, nhưng hạng của ảnh này là $\omega_1$.
:::

::: solution exr:cum-inaccessible-model
1. Tiên đề tập lũy thừa: nếu $x \in V_\kappa$ thì $\operatorname{rank}(\mathcal{P}(x)) = \operatorname{rank}(x) + 1 < \kappa$, vì $\kappa$ là một số thứ tự giới hạn. Các tập con của $x$ trong $V_\kappa$ là mọi tập con của $x$, nên $\mathcal{P}(x)$ có cùng nghĩa trong $V_\kappa$. Điều này chỉ dùng việc $\kappa$ là một số thứ tự giới hạn. Tiên đề thay thế là chứng minh của @thm:cum-inaccessible-model. Nó dùng tính chất giới hạn mạnh để có $|x| < \kappa$, và tính chính quy để chặn các hạng của các giá trị.
2. Cho $\mu < \kappa$ là một bản số. Khi đó $\mu \in V_\kappa$, và $\mathcal{P}(\mu) \in V_\kappa$ theo tiên đề tập lũy thừa trong $V_\kappa$, với cùng nghĩa như trong $V$. Theo tiên đề chọn trong $V_\kappa$, có một song ánh trong $V_\kappa$ từ $\mathcal{P}(\mu)$ lên một số thứ tự $\beta \in V_\kappa$. Khi đó $2^\mu = |\beta| \le \beta < \kappa$.
:::

::: solution exr:cum-reflection-one
Với mỗi $x$ có $\exists y\, \psi(x, y)$, đặt $f(x)$ là $\gamma$ nhỏ nhất có một nhân chứng $y \in V_\gamma$, và đặt $f(x) = 0$ với các $x$ còn lại. Với một số thứ tự $\delta$, đặt $g(\delta) = \sup\{f(x) + 1 : x \in V_\delta\} + \delta + 1$, tồn tại theo tiên đề thay thế. Đặt $\beta_0 = \beta$, $\beta_{m+1} = g(\beta_m)$ và $\alpha = \sup_m \beta_m$. Với $x \in V_\alpha$, nếu $\varphi(x)$ thì một nhân chứng nằm trong $V_\alpha$, và $\psi^{V_\alpha}(x, y)$ đúng vì $\psi$ bị chặn và $V_\alpha$ bắc cầu. Ngược lại, $\varphi^{V_\alpha}(x)$ cho một $y \in V_\alpha$ với $\psi(x, y)$. Với lớp đóng, cho $\alpha$ là một giới hạn của các số thứ tự $\alpha_i$ có tính chất đó. Mỗi $x \in V_\alpha$ nằm trong một $V_{\alpha_i}$ nào đó, nên một nhân chứng nằm trong $V_{\alpha_i} \subseteq V_\alpha$.
:::

::: solution exr:cum-zermelo-paper
Các số biên của Zermelo là chiều cao của các mô hình của các tiên đề của ông, đọc với tiên đề thay thế cho mọi lớp con của mô hình chứ không chỉ cho các lớp con định nghĩa được. Khi không có urelement, một mô hình như thế là một tầng $V_\kappa$. Trong ZFC, một bản số $\kappa$ không đạt tới được đúng khi $V_\kappa$ là một mô hình của ZFC theo nghĩa bậc hai này; đây là định lý tính phạm trù của Zermelo. @thm:cum-inaccessible-model là chiều từ $\kappa$ đến mô hình, cho các tiên đề bậc nhất. Các urelement chỉ thay đổi tầng dưới cùng: phân cấp trên một tập $U$ các urelement bắt đầu với $U$ thay cho $\emptyset$.
:::

::: solution exr:cum-levy-paper
Các nguyên lý của bài báo đòi hỏi nhiều hơn @thm:cum-reflection. Nguyên lý của ta cho một tầng $V_\alpha$ với $\alpha$ là một số thứ tự giới hạn, và nó là một định lý của ZF. Một nguyên lý đòi một tầng phản chiếu $V_\alpha$ với một tính chất thêm, chẳng hạn $\alpha$ không đạt tới được, sẽ chứng minh rằng các số thứ tự có tính chất này tồn tại. Nếu nó chứng minh rằng một bản số không đạt tới được tồn tại thì nó không phải là một định lý của ZFC, nếu ZFC phi mâu thuẫn, theo Mục 10.5. Những nguyên lý như thế là các tiên đề mới, các tiên đề về tính vô hạn mạnh như tên bài báo nói.
:::
