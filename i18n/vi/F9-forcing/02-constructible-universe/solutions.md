---
title: "Lời giải"
source: content/F9-forcing/02-constructible-universe/solutions.md
source_hash: "fe353ea1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cstr-opening
1. Công thức “$x$ bắc cầu”: $\neg \exists y\, \exists z\ (z \in y \wedge y \in x \wedge z \notin x)$. Công thức này chỉ sai với $\{1\}$.
2. Công thức nói rằng $x$ chứa tập rỗng. Nó chọn ra $\{1, 2\}$.
3. Không. Mọi công thức $y \in z$ với $y, z \in A$ đều sai. Nếu ta đổi chỗ $0$ và $\{1\}$ thì không giá trị chân lý nào thay đổi. Vậy một công thức đúng với cả hai phần tử hoặc không đúng với phần tử nào.
:::

::: answer chk:cstr-definable
1. Ta có $\operatorname{Def}(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\} = 2$, và $\operatorname{Def}(2) = \{0, 1, \{1\}, 2\} = V_3$.
2. Công thức là $\forall u\ \bigl(u \in v \leftrightarrow \forall w\ (w \in u \leftrightarrow \forall z\ z \notin w)\bigr)$. Công thức này có ba lượng từ.
3. Có. Một tập con hữu hạn của $A$ thuộc $\operatorname{Def}(A)$ theo phần 3 của @prop:cstr-def-basic, và phần bù của nó cũng thuộc tập này theo phần 2.
4. Ở cuối. Tiên đề tách cho từng tập riêng lẻ $D(A, \varphi, a)$. Tiên đề thay thế gom các tập này, một tập cho mỗi cặp $(\varphi, a)$, vào một tập.
:::

::: answer chk:cstr-levels
1. Số $\omega + 1$ thuộc $L_{\omega + 2}$ và không thuộc $L_{\omega + 1}$. Vậy $\{\omega + 1\}$ là một tập con của $L_{\omega + 2}$ và không phải của $L_{\omega + 1}$. Tập này xuất hiện trong $L_{\omega + 3}$. Tương tự, $\omega \in L_{\omega + 1}$ cho $\{\omega\} \in L_{\omega + 2}$, và $\{\{\omega\}\}$ xuất hiện trong $L_{\omega + 3}$.
2. Ta có $|L_{\omega + 1}| = |\omega + 1| = \aleph_0$ theo phần 4 của @prop:cstr-levels. Tập mọi số nguyên tố là tập số học, nên nó thuộc $L_{\omega + 1}$ theo @prop:cstr-arithmetical.
3. Không. Mỗi tập con của $V_\omega$ là hợp của các tập $\{x\}$ với các phần tử $x$ của nó, và các tập này thuộc $\operatorname{Def}(V_\omega)$.
4. Chứng minh cố định một song ánh từ $\kappa$ lên $\alpha$, một song ánh từ $\kappa \times \kappa$ lên $\kappa$, và một ánh xạ từ $\omega$ lên tập các mã. Với hữu hạn tập khác rỗng, ta được chọn một phần tử của mỗi tập, theo các quy tắc của logic. Sau đó, mỗi $f_\beta$ được tính từ các ánh xạ trước bằng một quy tắc.
:::

::: answer chk:cstr-zf
1. Các tập $\{a\}$ và $\{a, b\}$ là các tập con hữu hạn của $L_\alpha$, nên chúng thuộc $L_{\alpha + 1}$. Cặp $(a, b) = \{\{a\}, \{a, b\}\}$ là một tập con hữu hạn của $L_{\alpha + 1}$, nên nó thuộc $L_{\alpha + 2}$.
2. Tập đó là $\{x \in \mathcal{P}(A) : x \in \mathbf{L}\}$, nên nó tồn tại theo tiên đề tách trong $\mathbf{V}$. Nó bằng $\mathcal{P}(A)$ khi và chỉ khi mỗi tập con của $A$ xây dựng được. Với $A$ hữu hạn, điều này đúng. Với $A$ vô hạn, điều này có thể sai.
3. Bước đến $\beta_1$ đưa vào các nhân chứng cho các phần tử của $L_{\beta_0}$. Nhưng $L_{\beta_1}$ có các phần tử mới, và nhân chứng của chúng có thể nằm ngoài $L_{\beta_1}$. Sau vô hạn bước, mỗi phần tử của hợp đã có mặt ở một bước $n$ nào đó, và nhân chứng của nó xuất hiện ở bước $n + 1$.
4. Các tiên đề cặp, hợp và vô hạn đúng. Với $a, b \in L_{\omega + n}$, cặp của chúng thuộc $L_{\omega + n + 1}$, và $\bigcup a$ cũng vậy. Tiên đề thay thế sai: “$y = \omega + n$” có thể được diễn đạt trong $L_{\omega + \omega}$ bằng một hàm hữu hạn đếm từ $\omega$ đến $y$. Các giá trị với $n \in \omega$ không cùng thuộc một tập nào của $L_{\omega + \omega}$, vì mỗi phần tử của $L_{\omega + \omega}$ là một tập con của một $L_{\omega + n}$ nào đó. Tiên đề tập lũy thừa cũng sai. Với mỗi $n \ge 1$, quy trình trong phần 4 của @prop:cstr-levels cho một ánh xạ $f_n$ từ $\omega$ lên $L_{\omega + n}$. Tính đúng trên $L_{\omega + n}$ được tìm thấy sau đó vài tầng, như với $\mathrm{Tr}$ trong @prop:cstr-arithmetical. Vậy $f_n \in L_{\omega + \omega}$. Khi đó tập $d_n = \{k \in \omega : k \notin f_n(k)\}$ thuộc $L_{\omega + \omega}$, và nó không thuộc $L_{\omega + n}$. Vậy không phần tử nào của $L_{\omega + \omega}$ chứa mọi tập con của $\omega$ thuộc $L_{\omega + \omega}$.
:::

::: answer chk:cstr-minimal
1. Theo @thm:cstr-minimal, lớp $\mathbf{L}$ là một lớp con của $N_1$ và của $N_2$.
2. Ta có $\mathbf{L}^M = L_\delta$. Đó là một mô hình của ZF: chứng minh của @thm:cstr-zf suy ra $\varphi^{\mathbf{L}}$ từ các tiên đề của ZF, và các tiên đề này đúng trong $M$. Vậy $\varphi^{\mathbf{L}}$ đúng trong $M$, và điều này nói rằng $\varphi$ đúng trong $L_\delta$.
3. Để có $L_\alpha \in N$, ta cần $\alpha \in N$. Nếu $N$ chỉ có các số thứ tự nhỏ hơn $\delta$ thì ta chỉ được $L_\delta \subseteq N$.
4. Trong $\mathbf{L}$, câu này nói về các tầng mà ta thu được khi thực hiện phép dựng bên trong $\mathbf{L}$. Ta phải chứng minh rằng các tầng này trùng với các tầng ban đầu. Với $\mathbf{HOD}$, câu cùng loại có thể sai (@exr:cstr-hod-hod).
:::

::: answer chk:cstr-recognition
1. Không, trong cả hai trường hợp. Nếu $\sigma$ đúng trong một tập bắc cầu $M$ thì $M \cap \mathbf{Ord}$ là một số thứ tự giới hạn. Ở đây giao đó là $\omega + 1$ và $\omega_1 + 1$.
2. Số $\delta$ là một số thứ tự giới hạn và $L_\delta \subseteq M$. Có một $x \in M$ không thuộc $L_\alpha$ nào với $\alpha \in M$, nên $L_\delta \ne M$.
3. Trong @lem:cstr-reflection, ta cần cận trên nhỏ nhất của đếm được số thứ tự $\beta_n < \kappa$ nhỏ hơn $\kappa$. Với $\kappa = \omega$, điều này sai. Tiên đề vô hạn cũng cần $\kappa > \omega$.
4. Mọi tiên đề của ZF, có thể trừ tiên đề tập lũy thừa, đúng trong $L_\kappa$. Với $\kappa = \omega_1$ và $\mathbf{V} = \mathbf{L}$, tiên đề tập lũy thừa sai ở đó (@ex:cstr-omega-one).
:::

::: answer chk:cstr-relative
1. Cả hai đều là $\mathbf{L}$. Các tập $\omega$ và $\{\omega, 5\}$ thuộc $\mathbf{L}$, và $\mathbf{L}$ là một mô hình trong. Vậy $\mathbf{L}[\omega]$ và $\mathbf{L}(\{\omega, 5\})$ nằm trong $\mathbf{L}$, và $\mathbf{L}$ nằm trong mỗi mô hình trong.
2. Lớp $\mathbf{L}[x]$ là một mô hình trong, và $y \cap \mathbf{L}[x] = y \in \mathbf{L}[x]$. Bây giờ dùng phần 1 của @thm:cstr-l-of-a với $A = y$.
3. Đặt $z = \{2n : n \in x\} \cup \{2n + 1 : n \in y\}$. Có thể tính cả hai tập từ $z$ trong $\mathbf{L}[z]$.
4. Cho $N$ là một mô hình trong chứa mọi tập con của $\omega$. Khi đó tập lũy thừa của $\omega$ trong $N$ là $\mathbb{R}$, nên $\mathbb{R} \in N$, và $\mathbf{L}(\mathbb{R}) \subseteq N$. Theo chiều kia, mỗi mô hình trong chứa $\mathbb{R}$ như một phần tử thì chứa các phần tử của $\mathbb{R}$. Mô hình nhỏ nhất là $\mathbf{L}(\mathbb{R})$.
:::

::: answer chk:cstr-hod
1. Tập các số nguyên tố là tập $x$ duy nhất với “$x$ là tập mọi số nguyên tố”. Vậy nó thuộc $\mathrm{OD}$, theo @lem:cstr-od-meaning với một công thức không có tham số. Các phần tử của nó là số tự nhiên, nên chúng thuộc $\mathbf{HOD}$.
2. Cho $x = E(\xi)$ và $y = E(\eta)$. Khi đó $\{x, y\}$ là tập $z$ duy nhất với $z = \{E(\xi), E(\eta)\}$, và với hợp cũng làm như vậy. Các phần tử của $x$ không nhất thiết thuộc $\mathrm{OD}$. Tập $\mathbb{R}$ thuộc $\mathrm{OD}$, và một số thực có thể không có tên.
3. Các thành phần lớn nhất là 2, 2, 1, 2 và 1. Vậy thứ tự là $(1, 1) < (0, 0, 1) < (2) < (0, 2) < (2, 0)$.
4. Chứng minh dùng nguyên lý phản chiếu, và nguyên lý này là một sơ đồ. Một định lý duy nhất cho mọi công thức sẽ phải nói “$\varphi$ đúng trong $\mathbf{V}$” với một biến $\varphi$, và điều này không thể diễn đạt được.
:::

::: answer chk:cstr-computing
1. Các công thức nguyên tử cho các ô $\{00, 11\}$ và $\{01, 10\}$, trong đó 0 và 1 thay cho hai phần tử. Từ mỗi cặp, đổi một thành phần thì đến được cả hai ô. Vậy không ô nào bị cắt, và cuối cùng có hai ô. Các cặp $00$ và $11$ ở trong cùng một ô, nên có một khối, và chỉ $\emptyset$ và $A$ định nghĩa được mà không cần tham số.
2. Hai ô: các cặp gồm hai phần tử bằng nhau, và các cặp gồm hai phần tử khác nhau.
3. Với $k = 1$, các công thức nguyên tử $x = x$ và $x \in x$ không tách hai phần tử, và “có $x$” đến được ô duy nhất. Vậy thuật toán chỉ tìm được $\emptyset$ và $A$. Một biến là không đủ.
4. Phủ định của công thức cho $\{1\}$: $\neg (\exists y\ y \in x \wedge \exists y\ x \in y)$.
:::

## Bài tập

::: solution exr:cstr-one-element
Cả hai tập có đúng một phần tử. Vậy $\exists y\, \forall z\ (z \in x \leftrightarrow z = y)$ là một công thức như vậy. Tập $0$ không có phần tử nào, và $2$ có hai phần tử.
:::

::: solution exr:cstr-l-five
Ta có $L_3 = V_3$ với 4 phần tử. Tập $L_3$ hữu hạn, nên theo @prop:cstr-def-finite, $L_4 = \mathcal{P}(L_3)$ có $2^4 = 16$ phần tử, và $L_5 = \mathcal{P}(L_4)$ có $2^{16} = 65536$. Vì $L_4 \subseteq L_5$, có $65536 - 16 = 65520$ tập mới.
:::

::: solution exr:cstr-omega-singleton
Đáp số là $\beta = \omega + 2$. Theo phần 2 của @prop:cstr-levels, $\omega \in L_{\omega + 1}$ và $\omega \notin L_\omega$. Vậy $\{\omega\}$ là một tập con hữu hạn của $L_{\omega + 1}$, và nó thuộc $L_{\omega + 2}$. Một phần tử của $L_{\omega + 1}$ là một tập con của $L_\omega$, và $\{\omega\}$ không phải là một tập con như vậy.
:::

::: solution exr:cstr-finite-subsets
Khẳng định thứ nhất là phần 3 của @prop:cstr-def-basic với $A = L_\alpha$: công thức $x_0 = x_1 \vee \dots \vee x_0 = x_n$ với các phần tử làm tham số định nghĩa tập này. Với một $\lambda$ giới hạn, cho $F \subseteq L_\lambda$ hữu hạn. Mỗi phần tử thuộc một $L_\alpha$ nào đó với $\alpha < \lambda$. Cho $\alpha$ là số lớn nhất trong hữu hạn số thứ tự này. Khi đó $F \subseteq L_\alpha$, nên $F \in L_{\alpha + 1} \subseteq L_\lambda$.
:::

::: solution exr:cstr-stage-element
1. Công thức $x_0 = x_0$ định nghĩa $L_\alpha$ trên $L_\alpha$, nên $L_\alpha \in L_{\alpha + 1}$. Không tập nào là một phần tử của chính nó. Theo phần 3 của @prop:cstr-levels, $L_\alpha \subseteq V_\alpha$, nên hạng của $L_\alpha$ không quá $\alpha$. Vì $\alpha \subseteq L_\alpha$, hạng này ít nhất là $\alpha$.
2. Với tham số $b$, công thức $x_0 \ne x_1$ định nghĩa tập này, nên nó thuộc $L_{\alpha + 1}$. Ta chỉ ra rằng hạng của nó vẫn là $\alpha$. Nếu $\alpha$ là một số thứ tự giới hạn thì các số thứ tự trong $L_\alpha \setminus \{b\}$ không bị chặn trong $\alpha$. Nếu $\alpha = \gamma + 1$ thì $\gamma$ và $L_\gamma$ thuộc $L_\alpha$, và cả hai có hạng $\gamma$. Chúng khác nhau, vì $\gamma$ vô hạn và $\{1\} \in L_\gamma$ không phải là một số thứ tự. Một trong hai tập này không phải là $b$. Vậy hạng là $\alpha$. Mọi phần tử của $L_\alpha \subseteq V_\alpha$ có hạng nhỏ hơn $\alpha$, nên tập này là mới. Các $b$ khác nhau cho các tập khác nhau. Vậy có ít nhất $|L_\alpha| = |\alpha|$ tập mới, và không quá $|L_{\alpha + 1}| = |\alpha|$. Số tập mới là $|\alpha|$.
:::

::: solution exr:cstr-rank
1. Cho $\alpha$ là bậc xây dựng của $x$. Khi đó $x \subseteq L_\alpha \subseteq V_\alpha$, nên hạng của $x$ không quá $\alpha$.
2. Tập $\mathrm{Tr}$ của @prop:cstr-arithmetical là một tập con vô hạn của $\omega$, nên hạng của nó là $\omega$. Nó thuộc $L_{\omega + 2}$ và không thuộc $L_{\omega + 1}$, nên bậc của nó là $\omega + 1$.
3. Tập $L_{\gamma + 1}$ đếm được. Có không đếm được tập con vô hạn của $\omega$, mỗi tập có hạng $\omega$, và theo $\mathbf{V} = \mathbf{L}$, tất cả chúng xây dựng được. Vậy một trong số đó không thuộc $L_{\gamma + 1}$, và bậc xây dựng của nó lớn hơn $\gamma$.
:::

::: solution exr:cstr-h-omega-one
Vì $\mathbf{V} = \mathbf{L}$, tiên đề chọn đúng (@cor:cstr-v-equals-l), và $\omega_1$ chính quy.

*Bao hàm $L_{\omega_1} \subseteq H(\omega_1)$.* Cho $x \in L_\alpha$ với một $\alpha$ vô hạn đếm được. Tập $L_\alpha$ bắc cầu và đếm được, và $\operatorname{TC}(x) \subseteq L_\alpha$. Vậy $\operatorname{TC}(x)$ đếm được.

*Bao hàm $H(\omega_1) \subseteq L_{\omega_1}$.* Cho $x \in H(\omega_1)$, và đặt $T = \{x\} \cup \operatorname{TC}(x)$. Đây là một tập bắc cầu đếm được. Theo $\mathbf{V} = \mathbf{L}$ và phần 1 của @prop:cstr-l-kappa, có một số thứ tự giới hạn $\delta$ với $x \in L_\delta$ sao cho $\sigma$ đúng trong $L_\delta$. Khi đó $T \subseteq L_\delta$. Theo @thm:lsk-downward, có một $X$ đếm được với $T \subseteq X$ và $(X, \in) \preccurlyeq (L_\delta, \in)$. Cho $\pi$ là phép co của $X$ và $M$ là ảnh của nó. Câu $\sigma$ đúng trong $X$, nên nó đúng trong $M$, và $M$ bắc cầu. Theo @thm:cstr-recognition, $M = L_\gamma$ với một số thứ tự giới hạn $\gamma$. Vì $M$ đếm được, $\gamma$ đếm được. Tập $T$ là một tập con bắc cầu của $X$, nên $\pi$ không dời các phần tử của $T$ (@lem:absm-collapse). Vậy $x = \pi(x) \in L_\gamma \subseteq L_{\omega_1}$.
:::

::: solution exr:cstr-l-of-a-cap
Cả hai phân cấp bắt đầu với $\emptyset$, và tại các số thứ tự giới hạn, cả hai lấy hợp. Cho $X = L_\alpha[A] = L_\alpha[B]$. Vì $X \subseteq \mathbf{L}[A]$, ta có $A \cap X = A \cap \mathbf{L}[A] \cap X = B \cap X$. Vậy các cấu trúc $(X, \in, A \cap X)$ và $(X, \in, B \cap X)$ trùng nhau, và $L_{\alpha + 1}[A] = \operatorname{Def}_A(X) = \operatorname{Def}_B(X) = L_{\alpha + 1}[B]$.

Cho $A = \{x\}$ với $x \notin \mathbf{L}$. Ta chỉ ra $L_\alpha[A] = L_\alpha$ bằng quy nạp. Nếu điều này đúng với $\alpha$ thì $A \cap L_\alpha = \emptyset$, vì $x$ không thuộc $\mathbf{L}$. Vậy ký hiệu quan hệ mới sai ở mọi nơi, và nó không thêm tập định nghĩa được nào. Từ đó $L_{\alpha + 1}[A] = L_{\alpha + 1}$. Vậy $\mathbf{L}[\{x\}] = \mathbf{L}$. Tập $x$ không phải là một phần tử của tầng nào, nên các công thức không bao giờ nhận ra nó.
:::

::: solution exr:cstr-l-singleton
Lớp $\mathbf{L}(\{x\})$ là một mô hình trong chứa $\{x\}$, và nó bắc cầu. Vậy nó chứa $x$, và $x \cap \mathbf{L}(\{x\}) = x$. Theo phần 1 của @thm:cstr-l-of-a, $\mathbf{L}[x] \subseteq \mathbf{L}(\{x\})$. Theo chiều kia, $\mathbf{L}[x]$ là một mô hình trong chứa $x$, nên nó chứa $\{x\}$. Theo phần 2 của định lý, $\mathbf{L}(\{x\}) \subseteq \mathbf{L}[x]$. Hai lớp bằng nhau, và tiên đề chọn đúng trong $\mathbf{L}[x]$, nên nó đúng trong $\mathbf{L}(\{x\})$.
:::

::: solution exr:cstr-v-l-hod
*Chứng minh thứ nhất.* Theo @thm:cstr-hod, lớp $\mathbf{HOD}$ là một mô hình trong. Vậy $\mathbf{V} = \mathbf{L} \subseteq \mathbf{HOD}$.

*Chứng minh thứ hai.* Ta chỉ ra bằng quy nạp theo $\alpha$ rằng $L_\alpha \subseteq \mathrm{OD}$. Với $0$ và với các số thứ tự giới hạn, điều này rõ ràng. Cho $x \in L_{\alpha + 1}$, tức là $x = D(L_\alpha, \varphi, a)$ với một mã $\varphi = d(n)$ và một phép gán $a$ có các giá trị $a_1, \dots, a_k \in L_\alpha$. Theo quy nạp, $a_i = E(\xi_i)$ với một số thứ tự $\xi_i$ nào đó. Vậy $x$ là tập $z$ duy nhất với $z = D(L_\alpha, d(n), (E(\xi_1), \dots, E(\xi_k)))$. Điều này gọi tên $x$ bằng các số thứ tự $\alpha, n, \xi_1, \dots, \xi_k$, nên $x \in \mathrm{OD}$ theo @lem:cstr-od-meaning. Vậy $\mathbf{L} \subseteq \mathrm{OD}$. Nếu $\mathbf{V} = \mathbf{L}$ thì mỗi tập và mỗi phần tử của bao đóng bắc cầu của nó thuộc $\mathrm{OD}$, và $\mathbf{HOD} = \mathbf{V}$.
:::

::: solution exr:cstr-v-omega
1. Đẳng thức $V_\omega = L_\omega$ là phần 3 của @prop:cstr-levels. Tập $V_{\omega + 1}$ chứa mọi tập con của $\omega$, nên nó không đếm được, và $L_{\omega + 1}$ đếm được. Tập $\mathrm{Tr}$ thuộc $V_{\omega + 1}$ và không thuộc $L_{\omega + 1}$.
2. Vì $\alpha > \omega$, ta có $\mathcal{P}(\omega) \subseteq V_{\omega + 1} \subseteq V_\alpha = L_\alpha$. Vậy $2^{\aleph_0} \le |L_\alpha| = |\alpha|$.
3. Đặt $\alpha_0 = \gamma + 1$. Theo $\mathbf{V} = \mathbf{L}$, mỗi phần tử của tập $V_{\alpha_n}$ thuộc một tầng nào đó, và theo tiên đề thay thế, có một số thứ tự $\alpha_{n + 1} > \alpha_n$ với $V_{\alpha_n} \subseteq L_{\alpha_{n + 1}}$. Ta lấy số nhỏ nhất. Đặt $\alpha = \sup_n \alpha_n$. Khi đó $V_\alpha = \bigcup_n V_{\alpha_n} \subseteq \bigcup_n L_{\alpha_{n + 1}} = L_\alpha \subseteq V_\alpha$.
:::

::: solution exr:cstr-new-reals
1. Tập các số chẵn thuộc $L_{\omega + 1}$ và không thuộc $L_\omega$, nên $\omega \in Z$. Tập $\mathrm{Tr}$ thuộc $L_{\omega + 2}$ và không thuộc $L_{\omega + 1}$, nên $\omega + 1 \in Z$.
2. Trong $\mathbf{L}$, câu $\mathbf{V} = \mathbf{L}$ đúng. Vậy @exr:cstr-h-omega-one, đọc trong $\mathbf{L}$, nói rằng mỗi tập con của $\omega$ trong $\mathbf{L}$ thuộc $L_\beta$ với $\beta = \omega_1^{\mathbf{L}} = \omega_1$. Giả sử $Z$ đếm được. Vì $\omega_1$ chính quy, có $\gamma < \omega_1$ với $\gamma > \omega$ và $Z \subseteq \gamma$. Khi đó không tầng nào từ $\gamma + 1$ đến $\omega_1$ nhận một tập con mới của $\omega$, nên $\mathcal{P}(\omega) \cap \mathbf{L} \subseteq L_\gamma$. Bây giờ $\gamma < \omega_1^{\mathbf{L}}$, nên $\gamma$ đếm được trong $\mathbf{L}$. Theo phần 4 của @prop:cstr-levels trong $\mathbf{L}$, tập $L_\gamma$ cũng đếm được trong $\mathbf{L}$. Vậy trong $\mathbf{L}$, tập lũy thừa của $\omega$ đếm được. Điều này mâu thuẫn với định lý Cantor trong $\mathbf{L}$.
:::

::: solution exr:cstr-quantifiers
| số các lượng từ | các tập con của $V_3$ | số tập con |
|---|---|---|
| 0 | $\emptyset$, $V_3$ | 2 |
| 1 | $\{0\}$, $\{1\}$, $\{0, 1\}$, $\{\{1\}, 2\}$, $\{1, \{1\}, 2\}$, $\{0, \{1\}, 2\}$ | 6 |
| 2 | $\{\{1\}\}$, $\{2\}$, $\{0, \{1\}\}$, $\{0, 2\}$, $\{1, \{1\}\}$, $\{1, 2\}$, $\{0, 1, \{1\}\}$, $\{0, 1, 2\}$ | 8 |

Một tập và phần bù của nó ở trong cùng một hàng. Bằng tay, ta được hai hàng đầu từ các ô gồm những cặp: công thức $\exists y\ x \in y$ cho $\{0, 1\}$, và $\exists y\ y \in x$ cho $\{1, \{1\}, 2\}$. Tập thứ ba là $\{x : x \text{ không có quan hệ với một } y \ne x \text{ nào đó}\} = \{0, \{1\}, 2\}$. Các hợp của ba tập này và của $V_3$, cùng với các phần bù, là tám tập của hai hàng đầu. Các công thức của Mục 2.1 có không quá hai lượng từ cho mỗi tập còn lại. Các hàm `TestCensus` và `TestShortFormulas` trong gói `examples/F9/constructible` kiểm tra bảng này.
:::

::: solution exr:cstr-lean
```lean
import Mathlib.ModelTheory.Definability

open FirstOrder

example {L : Language} {M : Type*} [L.Structure M] [Finite M] (s : Set M) :
    (Set.univ : Set M).Definable₁ L s := by
  have single (a : M) : (Set.univ : Set M).Definable₁ L {a} :=
    ⟨(Language.Term.var 0).equal (Language.Constants.term (L.con ⟨a, trivial⟩)), by
      ext v; simp⟩
  induction s, Set.toFinite s using Set.Finite.induction_on with
  | empty => exact Set.definable_empty
  | insert _ _ ih => exact (single _).union ih
```

Bước đầu chỉ ra rằng một tập có một phần tử $a$ định nghĩa được, bằng công thức $x_0 = a$ với tham số $a$. Sau đó ta dùng quy nạp trên tập hữu hạn $s$. Tập rỗng định nghĩa được, và hợp của hai tập định nghĩa được là định nghĩa được. Đây là chứng minh phần 3 của @prop:cstr-def-basic.
:::

::: solution exr:cstr-inner-model-test
1. Ta dùng @prop:absm-axiom-tests. Các tiên đề ngoại diên và chính quy đúng trong lớp bắc cầu $N$, và tiên đề tách đúng theo giả thiết. Lớp $N$ chứa $\omega$, nên tiên đề vô hạn đúng. Với mỗi tiên đề còn lại, ta cần một phần tử $y$ của $N$ chứa một số phần tử nhất định của $N$. Chỉ cần các phần tử này tạo thành một tập $x$ trong $\mathbf{V}$ là đủ. Khi đó $x \subseteq N$, và $x \subseteq y$ với một $y \in N$ nào đó.
   - *Cặp:* $x = \{a, b\}$ với $a, b \in N$.
   - *Hợp:* $x = \bigcup A$ với $A \in N$. Vì $N$ bắc cầu, $x \subseteq N$.
   - *Tập lũy thừa:* $x = \mathcal{P}(A) \cap N$.
   - *Thay thế:* $x$ là tập các giá trị $z \in N$ mà công thức cho với các phần tử của $A$. Tập này tồn tại theo tiên đề thay thế trong $\mathbf{V}$.

   Vậy $N$ là một lớp bắc cầu chứa mọi số thứ tự và thỏa ZF.
2. Cho $N$ là một mô hình trong và $x \subseteq N$ là một tập. Cho $\beta$ là một số thứ tự lớn hơn hạng của mọi phần tử của $x$. Hạng tuyệt đối đối với $N$, theo @prop:absm-recursive-notions. Vậy $N$ chứa tập mà $N$ gọi là $V_\beta$, và đó là $V_\beta \cap N$. Tập này là một phần tử của $N$, và $x$ là một tập con của nó.
:::

::: solution exr:cstr-dc
1. Viết $N = \mathbf{L}(\mathbb{R})$. Tập $\mathbb{R}$ là tập lũy thừa của $\omega$ trong $N$, nên nó có một định nghĩa trong $N$ không có tham số. Trong danh sách các dãy hữu hạn những số thứ tự của Mục 2.8, cho $s_\xi$ là dãy thứ $\xi$. Với $r \in \mathbb{R}$, đặt $F(\xi, r) = x$ nếu $s_\xi = (\beta, n, \gamma_1, \dots, \gamma_k)$ và $x$ là phần tử duy nhất của $V_\beta \cap N$ với
$$ (V_\beta \cap N, \in) \models d(n)[x, r, \gamma_1, \dots, \gamma_k] . $$
   Trong mọi trường hợp khác, đặt $F(\xi, r) = \emptyset$. Như trong @lem:cstr-od-meaning, sự phản chiếu trong $N$ chỉ ra: nếu $x$ là phần tử duy nhất của $N$ thỏa trong $N$ một công thức với các số thứ tự và một số thực làm tham số thì $x$ là một giá trị của $F$.

   Ta chỉ ra bằng quy nạp theo $\alpha$ rằng mỗi $x \in L_\alpha(\mathbb{R})$ là một giá trị của $F$. Với $\alpha = 0$, tập $x$ là $\mathbb{R}$, một số thực, hoặc một số tự nhiên. Trường hợp giới hạn là rõ ràng. Cho $x = D(L_\alpha(\mathbb{R}), d(n), a)$ với các giá trị $a_1, \dots, a_k$. Theo quy nạp, $a_i = F(\xi_i, r_i)$. Cho $p$ là một song ánh định nghĩa được từ $\omega \times \omega$ lên $\omega$, và đặt $r = \{p(i, m) : 1 \le i \le k,\ m \in r_i\}$. Từ một số thực này, ta lấy lại được mọi $r_i$. Vậy có thể gọi tên $x$ trong $N$ bằng các số thứ tự $\alpha, n, \xi_1, \dots, \xi_k$ và số thực $r$, vì các tầng $L_\alpha(\mathbb{R})$ tuyệt đối đối với $N$.
2. Cho $x \in X$ và $r \in \mathbb{R}$. Nếu có $\xi$ với $F(\xi, r) \in X$ và $x \mathrel{R} F(\xi, r)$ thì lấy số nhỏ nhất như vậy, và đặt $g(x, r) = F(\xi, r)$. Nếu không, $g(x, r)$ không xác định. Hàm $g$ thuộc $N$. Với mỗi $x \in X$ có $y \in X$ với $x \mathrel{R} y$, và $y = F(\xi, r)$ với $\xi$ và $r$ nào đó. Vậy với mỗi $x$ có $r$ sao cho $g(x, r)$ xác định.

   Cho $P$ là tập các cặp $(x, r)$ mà $g(x, r)$ xác định. Với mỗi $(x, r) \in P$ có một cặp $(x', r') \in P$ với $x' = g(x, r)$. Theo tiên đề chọn phụ thuộc trong $\mathbf{V}$, có các cặp $(x_n, r_n) \in P$ sao cho $x_{n + 1} = g(x_n, r_n)$ với mỗi $n$. Tập $r = \{p(n, m) : m \in r_n\}$ là một số thực, nên $r \in N$. Trong $N$, ta thực hiện một phép đệ quy từ $x_0$, $r$ và $g$: ta đọc $r_n$ từ $r$, và đặt $x_{n + 1} = g(x_n, r_n)$. Vậy dãy $(x_n)$ thuộc $N$, và $x_n \mathrel{R} x_{n + 1}$ với mỗi $n$. Các phép chọn được thực hiện trong $\mathbf{V}$, và một số thực mang tất cả chúng vào $N$.
:::

::: solution exr:cstr-goedel-operations
1. Kết quả là $\{(0, 1), (0, 2), (1, 2)\}$.
2. Đặt $E_2 = E(A \times A)$. Nghịch đảo của nó là $\{(v, u) \in A \times A : u \in v\}$. Trước hết ta xét trường hợp $i < j$. Nếu $i > 1$ thì $A^{i-1} \times E_2$ gồm các cặp $(p, (x_i, x_j))$ với $x_i \in x_j$, và $R$ biến tập này thành tập các cặp $((p, x_i), x_j)$. Nếu $i = 1$, ta giữ $E_2$. Bây giờ ta có một tập $X$ gồm các cặp $(q, x_j)$ với $q = (x_1, \dots, x_i)$. Tập $Q(X \times A)$ gồm các cặp $((q, y), x_j)$ với $(q, x_j) \in X$ và $y \in A$. Vậy phép này đặt một thành phần mới vào trước thành phần cuối. Ta làm điều này $j - i - 1$ lần. Sau đó ta nhân với $A$ từ bên phải $n - j$ lần. Với $i > j$, ta bắt đầu với nghịch đảo của $E_2$ và đổi vai trò của $i$ và $j$.
3. Ta có thể viết $\varphi$ bằng $\neg$, $\wedge$ và $\exists$. Vì $A$ bắc cầu, có thể thay $x_i = x_j$ bằng $\neg \exists z\, \neg (z \in x_i \leftrightarrow z \in x_j)$. Bằng cách đổi các biến bị ràng buộc, ta có thể giả sử rằng mỗi lượng từ bên trong một công thức về $(x_1, \dots, x_n)$ ràng buộc biến $x_{n + 1}$. Cho $[\varphi]_n \subseteq A^n$ là tập các bộ mà tại đó $\varphi$ đúng. Khi đó $[x_i \in x_i]_n = \emptyset = A \setminus A$, và các công thức nguyên tử khác là phần 2. Ta cũng có $[\neg \varphi]_n = A^n \setminus [\varphi]_n$, và $[\varphi \wedge \psi]_n = [\varphi]_n \cap [\psi]_n$, trong đó $X \cap Y = X \setminus (X \setminus Y)$. Cuối cùng, $[\exists x_{n + 1}\, \psi]_n = \operatorname{dom}([\psi]_{n + 1})$, vì một bộ trong $A^{n + 1}$ là một cặp gồm một bộ trong $A^n$ và một phần tử của $A$.
4. Cho $\varphi$ định nghĩa một tập $D \subseteq A$ với các tham số $p_1, \dots, p_k$. Ta viết công thức sao cho các tham số là các giá trị của $x_1, \dots, x_k$, và phần tử là giá trị của $x_{k + 1}$. Nếu $k = 0$ thì $D = [\varphi]_1$. Nếu $k \ge 1$ thì bộ $\bar{p} = (p_1, \dots, p_k)$ thu được từ các thành phần của nó bằng các cặp $\{X, Y\}$, và $P = \{\bar{p}\} = \{\bar{p}, \bar{p}\}$ cũng vậy. Tập $S = [\varphi]_{k + 1} \cap (P \times A)$ gồm các cặp $(\bar{p}, b)$ với $b \in D$. Vậy $D = \operatorname{dom}(S^{-1})$.

Tám phép toán là đủ cho mọi công thức, vì một công thức được dựng bằng hữu hạn loại bước. Mỗi phép toán được cho bởi một công thức $\Delta_0$. Vậy cách này dẫn đến $\mathbf{L}$ mà không cần quan hệ thỏa mãn.
:::

::: solution exr:cstr-hod-hod
1. Với $\mathbf{L}$, ta lấy $x \in \mathbf{L}$ với $x \in L_\alpha$, và ta dùng $L_\alpha^{\mathbf{L}} = L_\alpha$. Vậy lý do để $x \in \mathbf{L}$ là một sự kiện mà $\mathbf{L}$ cũng thấy. Với $x \in \mathbf{HOD}$, lý do là một tên: $x$ là phần tử duy nhất của $V_\beta$ với $(V_\beta, \in) \models \varphi[x, \bar{\gamma}]$. Tập $V_\beta$ không nhất thiết thuộc $\mathbf{HOD}$. Tập mà $\mathbf{HOD}$ gọi là $V_\beta$ là tập $V_\beta \cap \mathbf{HOD}$, một tập nhỏ hơn. Trong tập đó, $\varphi$ có thể đúng với một phần tử khác, với nhiều phần tử, hoặc không đúng với phần tử nào. Vậy bước “các tầng là tuyệt đối” hỏng, vì một tầng $V_\beta$ phụ thuộc vào tập lũy thừa. Tập $x$ thuộc $\mathbf{HOD}$, nhưng tên của nó có thể chỉ dùng được trong $\mathbf{V}$.
2. Lớp $\mathbf{HOD}$ thỏa ZF theo @thm:cstr-hod. ZF chứng minh $\mathbf{L} \subseteq \mathbf{HOD}$. Ta đọc định lý này trong $\mathbf{HOD}$ và được $\mathbf{L}^{\mathbf{HOD}} \subseteq \mathbf{HOD}^{\mathbf{HOD}}$. Theo @thm:cstr-minimal, $\mathbf{L}^{\mathbf{HOD}} = \mathbf{L}$. Bao hàm thứ hai rõ ràng, vì $\mathbf{HOD}^{\mathbf{HOD}}$ gồm các phần tử của $\mathbf{HOD}$.
3. Có. Trong $\mathbf{L}$, câu $\mathbf{V} = \mathbf{L}$ đúng, và theo @exr:cstr-v-l-hod, nó kéo theo $\mathbf{V} = \mathbf{HOD}$.

Theo [@mcaloon1974], dãy $\mathbf{HOD}$, $\mathbf{HOD}^{\mathbf{HOD}}, \dots$ không nhất thiết dừng ở số hạng đầu tiên. Chứng minh dùng phương pháp forcing, và ta không trình bày ở đây.
:::
