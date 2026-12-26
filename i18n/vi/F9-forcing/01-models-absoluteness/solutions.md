---
title: "Lời giải"
source: content/F9-forcing/01-models-absoluteness/solutions.md
source_hash: "a5216367"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:absm-opening
1. Có ba cặp. Cặp $\{a, b\}$ thuộc $V_3$ khi và chỉ khi $a, b \in V_2 = \{0, 1\}$. Các cặp đó là $\{0\}$, $\{1\}$ và $\{0, 1\}$.
2. Trong $V_3$ câu này sai: các phần tử $0$, $1$, $\{1\}$ và $2$ của nó có lần lượt 0, 1, 1 và 2 phần tử. Trong $V_4$ câu này đúng, chẳng hạn với $\{0, 1, 2\}$.
3. Đó là các tập $1 = \{0\}$ và $\{0, 2\}$. Phần tử $2$ của tập thứ hai không thuộc $\{0, 1, \{0, 2\}\}$, nên cả hai tập chỉ có phần tử $0$ ở đó.
:::

::: answer chk:absm-relativization
1. Trước hết, $\varphi$ là $\exists y\, \forall z\, (z \in y \leftrightarrow \forall u\, (u \in z \to u \in x))$. Vậy $\varphi^M$ là
$$ \exists y\, \Bigl( y \in M \wedge \forall z\, \bigl( z \in M \to ( z \in y \leftrightarrow \forall u\, (u \in M \to (u \in z \to u \in x)) ) \bigr) \Bigr) . $$
2. Có. Câu đó là $\exists x \in M\ \forall y \in M\ (y \notin x)$. Tập $1 = \{0\}$ là một $x$ như vậy, vì $0 \notin M$. Nhìn từ bên trong, nó giống tập rỗng.
3. Giả thiết $T$ chứng minh được $\exists x\, (x \in N)$ không thỏa. Với $N = \emptyset$, mỗi câu bắt đầu bằng $\forall$ là đúng. Vậy mọi tiên đề bắt đầu bằng $\forall$ đều đúng. Tiên đề vô hạn bắt đầu bằng $\exists$, và nó sai. Câu $\exists x\, (x = x)$, mà logic chứng minh được, cũng sai với $N$ này.
:::

::: answer chk:absm-axioms
1. Tiên đề cặp đúng: với $a, b \in \omega$, lấy $c = \max(a, b) + 1$. Tiên đề hợp đúng, vì $\bigcup n \subseteq n$. Tiên đề tách sai: tập con $\{1\}$ của $2$ được định nghĩa bằng “$x$ khác rỗng”, và $\{1\}$ không phải là một số tự nhiên.
2. Tập $\mathbb{R}$ không đếm được, nên nó không thuộc $H(\omega_1)$. Một lát cắt là một tập các số hữu tỉ. Mỗi số hữu tỉ là đếm được di truyền, và một lát cắt là một tập đếm được các số hữu tỉ. Vậy mỗi số thực thuộc $H(\omega_1)$, theo phần 3 của @lem:absm-h-kappa.
3. Tiên đề thay thế. Lấy $A = \omega$ và cho $\psi(n, y)$ nói rằng $y = \omega + n$. Trong $V_{\omega + \omega}$ có mặt mỗi giá trị này, nhưng một tập chứa tất cả chúng có hạng ít nhất là $\omega + \omega$. Trong $H(\omega_1)$, tập $\{\omega + n : n \in \omega\}$ là một tập đếm được các số thứ tự đếm được, nên nó có mặt ở đó.
:::

::: answer chk:absm-delta-zero
1. Công thức “$z = x \cap y$” là $\forall u \in z\ (u \in x \wedge u \in y) \wedge \forall u \in x\ (u \in y \to u \in z)$. Công thức “$x$ là một tập đơn tử” là $\exists y \in x\ \forall u \in x\ (u = y)$.
2. Phát biểu “có một song ánh $f$ từ $x$ lên $y$” là $\Sigma_1$, vì “$f$ là một song ánh từ $x$ lên $y$” là $\Delta_0$. Vậy nó tuyệt đối đi lên. Giả sử có một mô hình bắc cầu đếm được $M$ của ZFC. Khi đó phát biểu này không tuyệt đối đối với $M$, nên theo @cor:absm-sigma-one, nó không tương đương với một công thức $\Pi_1$ trong ZFC. Thật vậy, $M$ chứa các tập vô hạn cùng lực lượng trong $\mathbf{V}$ mà không cùng lực lượng trong $M$, như $\omega$ và $\omega_1^M$.
3. Có. Phát biểu “$\alpha$ là một bản số” là $\Pi_1$. Nếu một hàm $f \in M$ ánh xạ một phần tử của $\alpha$ lên $\alpha$ thì $f \in N$, và ở đó nó cũng làm như vậy. Vậy phát biểu này đi xuống từ $N$ đến $M$.
:::

::: answer chk:absm-recursion
1. Tập xác định nhỏ nhất là $\{x\} \cup \operatorname{TC}(x) = \{0, 1, \{1\}, \{\{1\}\}, x\}$. Xấp xỉ đó là
$$ \{(0, 0), \ (1, 1), \ (\{1\}, 2), \ (\{\{1\}\}, 3), \ (x, 4)\} . $$
2. Tổng của các số thứ tự là một hàm tuyệt đối theo @prop:absm-recursive-notions, và theo @def:absm-absolute, các giá trị của nó tại các phần tử của $M$ thuộc $M$. Vì $\omega \in M$, ta cũng có $\omega + \omega \in M$.
3. Chứng minh cần một hàm $\rho \in M$ với $\rho(y) < \rho(x)$ mỗi khi $y \mathrel{R} x$. Không có hàm nào như vậy, ở trong $M$ hay ở ngoài, vì $\rho(0) > \rho(2) > \rho(4) > \cdots$ sẽ là một dãy giảm các số thứ tự. Bước không thực hiện được là phép đệ quy bên trong $M$. Chứng minh của phép đệ quy đó dựng các xấp xỉ và chọn ra tập $X$ gồm các điểm mà không xấp xỉ nào đạt đến. Trong $\mathbf{V}$, tập $X$ này là tập các số chẵn. Mô hình $M$ không có tập này và cũng không có các xấp xỉ, nên không thể thực hiện chứng minh đó trong $M$.
:::

::: answer chk:absm-well-founded-sets
1. Tập $\emptyset$ thuộc $\mathrm{WF}$. Tập $a \cap b$ cũng rỗng, vì $b \ne a$, nên nó thuộc $\mathrm{WF}$. Tập $a$ thì không: tập $\{a, b\}$ không có phần tử $\in$-tối tiểu nào, vì $b \in a$ và $a \in b$. Tập $\{a, 1\}$ có phần tử $a \notin \mathrm{WF}$, và $\mathrm{WF}$ là bắc cầu. Vậy $\{a, 1\}$ không thuộc $\mathrm{WF}$.
2. Trong phần 2 của @lem:absm-wf, nơi hạng của các phần tử của $x$ phải tạo thành một tập. Các bước cho các tiên đề tách, cặp, hợp, tập lũy thừa, thay thế và chọn dùng phần đó. Tiên đề thay thế cũng cần cho định nghĩa các tầng $V_\alpha$ bằng đệ quy trên mọi số thứ tự.
3. Ta cần một lý thuyết $T$ chứng minh được mỗi tiên đề của ZF trong $V_\alpha$. Với cùng một $\alpha$ và mọi tiên đề, lý thuyết ZF bỏ đi tiên đề chính quy không chứng minh được rằng có một tầng như vậy, nếu nó phi mâu thuẫn. Một chứng minh như vậy sẽ cho tính phi mâu thuẫn của ZF, trái với định lý bất toàn thứ hai của Gödel.
:::

::: answer chk:absm-ctm
1. Phép co. Định lý Mostowski cần một quan hệ có tính ngoại diên, và đây chính là tiên đề ngoại diên trong $N$.
2. Ta có $\pi(0) = 0$, $\pi(\{0\}) = \{0\} = 1$ và $\pi(\omega) = \{\pi(0), \pi(1)\} = 2$, vì $\omega \cap N = \{0, 1\}$. Tập $N$ không phải là một mô hình con sơ cấp. Trong mỗi $V_\beta$ với $\omega \in V_\beta$, tập $2$ định nghĩa được, nên nó sẽ phải thuộc $N$.
3. Tập $M$ chứa mỗi tập hữu hạn các số tự nhiên, theo quy nạp trên số phần tử, với các tiên đề cặp và hợp trong $M$. Nó cũng chứa mỗi tập mà một chương trình liệt kê. Câu “chương trình $p$ liệt kê $n$” nói rằng có một phép tính hữu hạn. Một phép tính như vậy có thể được mã hóa bằng một số tự nhiên, nên câu này có cùng nghĩa trong $M$, và tiên đề tách cho tập đó.
4. Với mỗi danh sách hữu hạn, ZFC chứng minh được rằng danh sách này có một mô hình. Đây là một định lý cho mỗi danh sách, với vô hạn chứng minh. Dùng tính compact bên trong ZFC thì cần một câu duy nhất “mỗi danh sách hữu hạn các tiên đề của ZFC có một mô hình”. Từ vô hạn định lý riêng rẽ, ZFC không thu được câu này bằng một chứng minh hữu hạn. Theo @prop:absm-no-model, nó không thể chứng minh câu này, nếu nó phi mâu thuẫn.
:::

::: answer chk:absm-elementary-submodels
1. Không, $\delta_X \notin X$: vì $\delta_X = X \cap \omega_1$ là một số thứ tự đếm được, $\delta_X \in X$ sẽ cho $\delta_X \in \delta_X$. Tập $\mathcal{P}(\omega)$ thuộc $H(\omega_2)$ khi và chỉ khi $2^{\aleph_0} \le \aleph_1$. Vậy nếu CH đúng thì $\mathcal{P}(\omega)$ định nghĩa được trong $H(\omega_2)$, và nó thuộc $X$. Nếu CH sai thì nó thậm chí không thuộc $H(\omega_2)$.
2. Cho $\alpha < \delta_X$. Khi đó $\alpha \in X$. Tập $f(\alpha)$ định nghĩa được từ $f$ và $\alpha$, nên $f(\alpha) \in X$. Hơn nữa $f(\alpha) < \omega_1$, nên $f(\alpha) \in X \cap \omega_1 = \delta_X$.
3. Đó là chính $X$. Mỗi phần tử của $X$ đếm được, nên $X$ là bắc cầu theo phần 1 của @prop:absm-submodels, và phép co của một tập bắc cầu là ánh xạ đồng nhất.
:::

::: answer chk:absm-computing
1. Ta có $9 = 8 + 1 = 2^3 + 2^0$, nên đó là tập $\{0, 2\}$. Nó không bắc cầu, vì $1 \in 2$ mà $1$ không phải là một phần tử của nó.
2. Trong $V_3$ câu này sai: tập $\{1\}$ khác rỗng, và phần tử duy nhất $1$ của nó cũng khác rỗng. Trong $\{0, 1\}$ câu này đúng, vì tập khác rỗng duy nhất là $1 = \{0\}$.
3. Tập $M$ có một phần tử khác rỗng. Trong các phần tử như vậy, lấy một phần tử $x$ có hạng nhỏ nhất. Mỗi phần tử của $x$ thuộc $M$ và có hạng nhỏ hơn, nên nó rỗng. Vậy $x = \{0\} = 1$.
:::

## Bài tập

::: solution exr:absm-union
1. Ta có $V_3 = \{0, 1, \{1\}, 2\}$. Hợp của các phần tử của nó là $0 \cup \{0\} \cup \{1\} \cup \{0, 1\} = \{0, 1\} = 2$. Trong trường hợp tổng quát, cho $A \in V_4$. Khi đó $A \subseteq V_3$, và mỗi phần tử của một phần tử của $A$ thuộc $V_2$. Vậy $\bigcup A$ là một tập con của $V_2$, và nó thuộc $V_3 \subseteq V_4$. Theo phần 4 của @prop:absm-axiom-tests, tiên đề này đúng.
2. Đặt $A = \{1, \{1\}\}$. Khi đó $\bigcup A = \{0\} \cup \{1\} = \{0, 1\}$. Tiên đề đòi hỏi một phần tử $u$ của tập đã cho chứa cả $0$ và $1$. Nhưng $0$ không có phần tử nào, $1$ chỉ có $0$, $\{1\}$ chỉ có $1$, và $\{1, \{1\}\}$ không chứa $0$. Vậy không có $u$ nào như vậy.
:::

::: solution exr:absm-code
Mã của $\{1\}$ là 2, nên mã của $\{0, \{1\}\}$ là $2^0 + 2^2 = 5$. Theo chiều kia, $20 = 2^4 + 2^2$. Mã 2 thuộc về $\{1\}$, và mã $4 = 2^2$ thuộc về $\{\{1\}\}$. Vậy 20 là mã của $\{\{1\}, \{\{1\}\}\}$. Không tập nào trong hai tập này bắc cầu: cả hai có phần tử $\{1\}$, và $1$ không phải là một phần tử của chúng.
:::

::: solution exr:absm-natural
Một số tự nhiên là một tập bắc cầu $x$ được sắp thứ tự tuyến tính bởi $\in$, sao cho $x$ và mỗi phần tử của $x$ là rỗng hoặc là một số kế tiếp. Gọi $Z(y)$ là công thức
$$ \forall u \in y\ (u \ne u) \ \vee\ \exists u \in y\ \forall v \in y\ (v \in u \vee v = u) . $$
Với một số thứ tự $y$, nó nói rằng $y$ rỗng hoặc có một phần tử lớn nhất. Vậy công thức cần tìm là
$$ \forall y \in x\ \forall z \in y\ (z \in x) \ \wedge\ \forall y \in x\ \forall z \in x\ (y \in z \vee y = z \vee z \in y) \ \wedge\ Z(x) \ \wedge\ \forall y \in x\ Z(y) . $$
Mọi lượng từ đều có cận. Với $x = \{1\}$, phần đầu tiên sai: với $y = 1$ và $z = 0$, ta có $z \in y \in x$ và $z \notin x$. Các phần khác đúng.
:::

::: solution exr:absm-pairing-infinity
Tập $V_\omega$ là một tập như vậy. Nếu $a, b \in V_n$ thì $\{a, b\} \in V_{n+1}$, nên tiên đề cặp đúng. Một tập quy nạp thì vô hạn, còn mỗi phần tử của $V_\omega$ hữu hạn, nên tiên đề vô hạn sai.

Một tập như vậy không thể hữu hạn và khác rỗng. Cho $a$ là một phần tử có hạng lớn nhất trong một tập bắc cầu hữu hạn $M \neq \emptyset$. Một tập $c \in M$ với $a \in c$ sẽ có hạng lớn hơn. Vậy tiên đề cặp sai với $a, a$. Trong tập rỗng tiên đề cặp đúng, nhưng ta không coi tập rỗng là một mô hình.
:::

::: solution exr:absm-onto
Công thức “$f$ là một hàm” là $\Delta_0$ theo @prop:absm-basic-notions. Nói chung, một tọa độ của một cặp trong $f$ cần ba lần chặn. Phần còn lại của công thức nói rằng mỗi cặp trong $f$ đi từ $a$ đến $b$, rằng mỗi $x \in a$ có một giá trị, và rằng mỗi $y \in b$ là một giá trị:
$$ \begin{aligned} &\forall p \in f\ \exists x \in a\ \exists y \in b\ (p = (x, y)) \\ &\wedge\ \forall x \in a\ \exists p \in f\ \exists y \in b\ (p = (x, y)) \\ &\wedge\ \forall y \in b\ \exists p \in f\ \exists x \in a\ (p = (x, y)) . \end{aligned} $$
Ở đây các cận là $a$ và $b$, vì cả ba tập đều đã cho.

Với ví dụ, đặt $a = b = 1$ và $f = \{(0, 0)\}$, một hàm ánh xạ $1$ lên $1$. Đặt $M' = \{0, 1, f\}$. Phần tử duy nhất của $f$ là cặp $(0, 0) = \{1\}$, và nó không thuộc $M'$. Vậy nhìn từ bên trong $M'$, tập $f$ là rỗng. Với $y = 0 \in b$, không có $p \in f$ nào trong $M'$, và phần cuối sai.
:::

::: solution exr:absm-countable
1. Phát biểu “$x$ đếm được” nói rằng có một hàm đơn ánh $f$ từ $x$ vào $\omega$. Cho $f \in M$ là một hàm như vậy theo nghĩa của $M$. Khái niệm “hàm đơn ánh từ $x$ vào $\omega$” là tuyệt đối cho $M$ và cho $N$, và $f \in N$. Vậy $f$ cho thấy rằng $x$ đếm được trong $N$.
2. Cho $M$ là một mô hình bắc cầu đếm được của ZFC, và đặt $x = \omega_1^M$, số thứ tự nhỏ nhất không đếm được trong $M$. Nó là một tập con của tập đếm được $M$, nên nó đếm được trong $\mathbf{V}$. Theo định nghĩa, nó không đếm được trong $M$.
3. Phủ định của một công thức tuyệt đối đi lên là tuyệt đối đi xuống. Vậy “$x$ không đếm được” đi xuống từ $N$ đến $M$.
:::

::: solution exr:absm-h-omega
Theo phần 1 của @lem:absm-h-kappa với $\kappa = \omega$, ta có $H(\omega) \subseteq V_\omega$. Với bao hàm thức kia, cho $x \in V_\omega$. Khi đó $x \in V_n$ với một $n$ nào đó. Tập $V_n$ là bắc cầu, nên $\operatorname{TC}(x) \subseteq V_n$. Theo quy nạp, $V_n$ hữu hạn, vì một tập hữu hạn có tập lũy thừa hữu hạn. Vậy $\operatorname{TC}(x)$ hữu hạn và $x \in H(\omega)$.

Tiên đề vô hạn sai, vì mỗi phần tử của $V_\omega$ hữu hạn. Mọi tiên đề khác của ZFC đều đúng ở đó (@thm:zfc-hf-model). Điều này không mâu thuẫn với @thm:absm-h-kappa, vì định lý đó cần một $\kappa$ không đếm được.
:::

::: solution exr:absm-h-omega-one
*Cận dưới.* Mỗi tập con của $\omega$ thuộc $H(\omega_1)$, nên $|H(\omega_1)| \ge 2^{\aleph_0}$.

*Cận trên.* Cho $x \in H(\omega_1)$. Tập $\{x\} \cup \operatorname{TC}(x)$ đếm được và khác rỗng, nên có một hàm $f$ từ $\omega$ lên nó. Ta có thể lấy $f$ với $f(0) = x$. Đặt
$$ E = \{(m, n) \in \omega \times \omega : f(m) \in f(n)\} . $$
Ta khẳng định rằng $E$ xác định $x$. Tập $\{x\} \cup \operatorname{TC}(x)$ chứa các phần tử của các phần tử của nó, và $f$ là toàn ánh lên tập này. Vậy $f(n) = \{f(m) : m \mathrel{E} n\}$ với mỗi $n$. Giả sử $f'$ và $x'$ dẫn đến cùng quan hệ $E$. Nếu $f \ne f'$, lấy $n$ với $f(n) \ne f'(n)$ sao cho $\operatorname{rank}(f(n))$ nhỏ nhất có thể. Với $m \mathrel{E} n$, hạng của $f(m)$ nhỏ hơn, nên $f(m) = f'(m)$. Khi đó ta có
$$ f(n) = \{f(m) : m \mathrel{E} n\} = \{f'(m) : m \mathrel{E} n\} = f'(n) , $$
và đây là một mâu thuẫn. Vậy $f = f'$ và $x = f(0) = f'(0) = x'$.

Dùng tiên đề chọn, ta chọn một $f$ cho mỗi $x$. Điều này cho một hàm đơn ánh từ $H(\omega_1)$ vào $\mathcal{P}(\omega \times \omega)$, một tập có $2^{\aleph_0}$ phần tử.
:::

::: solution exr:absm-v-omega-one
Gọi $A$ là tập mọi quan hệ $W \subseteq \omega \times \omega$ sắp thứ tự tốt $\omega$. Hạng của nó nhỏ hơn $\omega + \omega$, nên $A \in V_{\omega_1}$. Gọi $\psi(W, \alpha)$ là công thức “$\alpha$ là một số thứ tự, và có một đẳng cấu $f$ từ $(\omega, W)$ lên $(\alpha, \in)$”.

Với $W \in A$, kiểu thứ tự $\alpha$ là một số thứ tự đếm được, nên $\alpha \in V_{\omega_1}$. Đẳng cấu $f$ là một tập con của $\omega \times \alpha$, nên hạng của nó đếm được và $f \in V_{\omega_1}$. Phần của $\psi$ đứng sau chữ “có” có thể được viết dưới dạng một công thức $\Delta_0$. Vậy $\psi$ có cùng nghĩa trong $V_{\omega_1}$ và trong $\mathbf{V}$, với các $W$ này và mọi $\alpha < \omega_1$. Với mỗi $W \in A$, có đúng một $\alpha$ như vậy.

Giả sử tiên đề thay thế đúng trong $V_{\omega_1}$. Khi đó có một $B \in V_{\omega_1}$ chứa mọi kiểu thứ tự này. Với mỗi số thứ tự vô hạn $\alpha < \omega_1$, một song ánh từ $\omega$ lên $\alpha$ cho một quan hệ $W \in A$ có kiểu $\alpha$. Vậy $B$ chứa mọi số thứ tự vô hạn đếm được, và $\operatorname{rank}(B) \ge \omega_1$. Điều này sai với một phần tử của $V_{\omega_1}$.
:::

::: solution exr:absm-intersection
1. Tập $M \cap N$ là bắc cầu, vì $M$ và $N$ là bắc cầu. Cho $a, b \in M \cap N$. Khi đó $\{a, b\}$ thuộc $M$ và thuộc $N$, nên nó thuộc $M \cap N$. Theo phần 3 của @prop:absm-axiom-tests, tiên đề cặp đúng.
2. Trong $\omega$, lấy $c = \max(a, b) + 1$. Với $N$, trước hết mỗi $N_n$ là bắc cầu: điều này đúng với $N_0$, và các phần tử của phần tử mới $N_n$ thuộc $N_n$. Vậy $N$ là bắc cầu. Nếu $a, b \in N$ thì cả hai thuộc một $N_n$ nào đó, và $N_n \in N$. Vậy tiên đề cặp đúng trong $N$.

   Một phần tử $N_n$ của $N$ chứa $\{1\}$, mà tập này không phải là một số thứ tự. Vậy $N_n$ không phải là một số thứ tự, và $N_n \notin \omega$. Ta cũng có $\{1\} \notin \omega$. Vậy $\omega \cap N = \{0, 1\} = 2$. Không phần tử nào của $2$ chứa $1$, nên tiên đề cặp sai với $1, 1$. Trong $\omega$, nhân chứng cho cặp này là $2$, còn trong $N$ nó là $N_0$, và hai mô hình không có nhân chứng chung nào.
:::

::: solution exr:absm-cofinality
1. Đặt $\mu = \operatorname{cf}^M(\lambda)$. Có một hàm $f \in M$ từ $\mu$ vào $\lambda$ có tập giá trị không bị chặn trong $\lambda$. Đây là một phát biểu $\Delta_0$ về $f$, $\mu$, $\lambda$: với mỗi $\beta \in \lambda$, có một giá trị của $f$ không nhỏ hơn $\beta$. Vậy nó đúng trong $N$, và $f \in N$. Độ đồng cuối trong $N$ là số thứ tự nhỏ nhất có một hàm như vậy trong $N$, nên $\operatorname{cf}^N(\lambda) \le \mu$.

   Nếu $\lambda$ là một bản số chính quy trong $N$ thì $\lambda = \operatorname{cf}^N(\lambda) \le \operatorname{cf}^M(\lambda) \le \lambda$. Vậy $\operatorname{cf}^M(\lambda) = \lambda$, và $\lambda$ là một bản số chính quy trong $M$.
2. Cho $M$ là một mô hình bắc cầu đếm được của ZFC, và đặt $N = \mathbf{V}$, $\lambda = \omega_1^M$. Trong $M$ đây là một bản số kế tiếp, nên $\operatorname{cf}^M(\lambda) = \lambda$. Trong $\mathbf{V}$ nó là một số thứ tự giới hạn đếm được, nên độ đồng cuối của nó là $\omega$.
:::

::: solution exr:absm-height
1. Nếu $\beta \in M$ là một số thứ tự và $\gamma < \beta$ thì $\gamma \in M$, vì $M$ là bắc cầu. Vậy các số thứ tự trong $M$ chính là các số thứ tự nhỏ hơn $\alpha$, và $M \cap \mathbf{Ord} = \alpha$. Hạng của một số thứ tự $\beta$ là $\beta$, nên $\beta \in V_{\omega + \omega}$ khi và chỉ khi $\beta < \omega + \omega$, và ở đây $\alpha = \omega + \omega$. Với $H(\omega_1)$, ta được $\alpha = \omega_1$, theo phần 2 của @lem:absm-h-kappa.
2. Theo @prop:absm-recursive-notions, ba hàm này là tuyệt đối cho $M$. Vậy các giá trị của chúng tại các số thứ tự của $M$ là phần tử của $M$, và là các số thứ tự nhỏ hơn $\alpha$. Vì $\omega \in M$, ta cũng có $\omega^\omega \in M$, nên $\alpha > \omega^\omega$. Số thứ tự $\alpha$ cũng lớn hơn mỗi số $\omega^{\omega^\omega}, \omega^{\omega^{\omega^\omega}}, \dots$
:::

::: solution exr:absm-compute
Có 111 tập như vậy. Theo số phần tử, chúng gồm có:

| số phần tử | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| số tập | 1 | 1 | 2 | 9 | 24 | 74 |

Các tiên đề ngoại diên và chính quy đúng trong cả 111 tập. Tiên đề tách đúng trong 15 tập, tiên đề hợp trong 107 tập, tiên đề chọn trong 6 tập, và tiên đề thay thế chỉ trong $\{0\}$. Ở đây tiên đề chọn là dạng với một hàm chọn. Dạng cho các họ rời nhau đúng trong 107 tập. Các tiên đề cặp, tập lũy thừa và vô hạn không đúng trong tập nào. Điều này phù hợp với @prop:absm-finite-models.

Tập $\{0\}$ thỏa nhiều tiên đề nhất, sáu trong chín tiên đề. Tập $\{0, 1\}$ đứng tiếp theo với năm tiên đề: nó thiếu tiên đề thay thế. Hàm `TestSmall` trong gói `examples/F9/models` kiểm tra các con số này.
:::

::: solution exr:absm-lean
```lean
import Mathlib.SetTheory.ZFC.Rank

open Order

example (x y : ZFSet) :
    (ZFSet.pair x y).rank = succ (succ (max x.rank y.rank)) := by
  rw [ZFSet.pair, ZFSet.rank_pair, ZFSet.rank_singleton, ZFSet.rank_pair,
    ← succ_max, ← succ_max, max_eq_right (succ_le_succ (le_max_left _ _))]
```

Bước `rw` đầu tiên viết đầy đủ định nghĩa của cặp. Ba bước tiếp theo cho giá trị lớn nhất của $\operatorname{rank}(x) + 2$ và $\max(\operatorname{rank}(x) + 1, \operatorname{rank}(y) + 1) + 1$. Bổ đề `succ_max` đưa các phép lấy số kế tiếp ra ngoài giá trị lớn nhất, và bước cuối bỏ số hạng nhỏ hơn.
:::

::: solution exr:absm-wrong-numbers
1. Giả sử $E$ bị chặn dưới tốt. Vì tiên đề ngoại diên thuộc $\Lambda$, định lý Mostowski cho một đẳng cấu $\pi$ từ $(M, E)$ lên $(N, \in)$ với $N$ bắc cầu. Trong $(N, \in)$, phần tử $\pi(\omega^M)$ thỏa công thức “$x$ là một số thứ tự giới hạn, và không phần tử nào của $x$ là một số thứ tự giới hạn”. Công thức này là $\Delta_0$, nên nó đúng trong $\mathbf{V}$, và $\pi(\omega^M) = \omega$. Vậy $\pi$ là một đẳng cấu từ tập các $n$ với $n \mathrel{E} \omega^M$ lên $\omega$.
2. Ta thêm một hằng mới $c$ vào ngôn ngữ. Gọi $T$ là $\Lambda$ cùng với câu $c \in \omega$ và các câu $c \ne n$ với $n = 0, 1, 2, \dots$, trong đó ta viết đầy đủ định nghĩa của số $n$. Theo @thm:absm-ctm, $\Lambda$ có một mô hình bắc cầu $M_0$. Một phần hữu hạn của $T$ chỉ có hữu hạn câu trong các câu $c \ne n$. Ta được một mô hình của nó từ $M_0$, nếu ta cho $c$ nhận một số tự nhiên lớn làm giá trị. Theo định lý compact (@thm:lsk-compactness), $T$ có một mô hình $(M, E)$.

   Gọi $n^M$ là phần tử mà $(M, E)$ coi là $n$. Giả sử $M$ không có các số tự nhiên sai, và cho $h$ là một đẳng cấu từ các số tự nhiên của $M$ lên $\omega$. Danh sách $\Lambda$ chứng minh được rằng các phần tử của $n$ là $0, \dots, n-1$. Theo quy nạp trên $n$, điều này cho $h(n^M) = n$. Vậy các phần tử $n^M$ nhận mọi giá trị trong $\omega$. Nhưng $c^M \mathrel{E} \omega^M$, và $c^M$ khác mỗi $n^M$, nên không còn chỗ nào cho $h(c^M)$. Đây là một mâu thuẫn. Vậy $M$ có các số tự nhiên sai, và theo phần 1, quan hệ $E$ không bị chặn dưới tốt.
:::

::: solution exr:absm-inaccessible-ctm
Cho $\kappa$ là một bản số không đạt tới được. Theo @thm:cum-inaccessible-model, $(V_\kappa, \in)$ là một mô hình của ZFC. Theo @thm:lsk-downward, có một tập đếm được $N$ với $(N, \in) \preccurlyeq (V_\kappa, \in)$. Mọi tiên đề của ZFC đều đúng trong $N$. Quan hệ $\in$ bị chặn dưới tốt trên $N$, và nó có tính ngoại diên ở đó. Phép co của $N$ là một tập bắc cầu đếm được $M$ đẳng cấu với $(N, \in)$. Vậy mọi tiên đề của ZFC đều đúng trong $M$.

Bước thứ hai lấy một tập $N$ cho mọi công thức cùng một lúc. Vậy “mọi tiên đề của ZFC đều đúng trong $V_\kappa$” phải là một câu duy nhất, về quan hệ thỏa mãn trong tập $V_\kappa$. Một sơ đồ với một định lý cho mỗi tiên đề là không đủ ở đây. Sơ đồ đó cho một mô hình với mỗi danh sách hữu hạn, nhưng không cho một $N$ nào với mọi tiên đề. Chứng minh này cũng áp dụng được cho một $\alpha$ bất kỳ sao cho $V_\alpha$ là một mô hình của ZFC.
:::

::: solution exr:absm-least-model
Số thứ tự $\alpha$ là số thứ tự giới hạn. Thật vậy, trong $V_{\gamma + 1}$ tiên đề cặp sai, vì không phần tử nào của $V_{\gamma + 1}$ chứa $V_\gamma$. Giả sử $\operatorname{cf}(\alpha) > \omega$.

*Một bước.* Cho $\beta < \alpha$, và cho $\varphi(y, x_1, \dots, x_n)$ là một công thức. Ta chỉ ra rằng có $\gamma < \alpha$ với tính chất sau: với mọi $\bar{a} \in V_\beta$, nếu $V_\alpha \models \exists y\, \varphi[\bar{a}]$ thì $V_\alpha \models \varphi[b, \bar{a}]$ với một $b \in V_\gamma$ nào đó. Tập $A$ gồm mọi bộ $n$ phần tử của $V_\beta$ thuộc $V_\alpha$. Xét hàm gửi $\bar{a} \in A$ đến hạng nhỏ nhất của một nhân chứng $b$, và đến $0$ nếu không có nhân chứng nào. Hàm này định nghĩa được trong $V_\alpha$. Theo tiên đề thay thế trong $V_\alpha$, tập giá trị của nó là một tập con của một phần tử của $V_\alpha$. Vậy tập giá trị này bị chặn bởi một số thứ tự nào đó nhỏ hơn $\alpha$, và điều này cho $\gamma$. Gọi $g_\varphi(\beta)$ là $\gamma$ nhỏ nhất như vậy.

*Vô hạn bước.* Đặt $\beta_0 = \omega$, và đặt $\beta_{n+1}$ là cận trên nhỏ nhất của $\beta_n + 1$ và mọi $g_\varphi(\beta_n)$. Có một số đếm được các công thức, và $\operatorname{cf}(\alpha) > \omega$. Vậy $\beta_{n+1} < \alpha$, và cũng có $\beta = \sup_n \beta_n < \alpha$.

*Mâu thuẫn.* Ta dùng tiêu chuẩn Tarski-Vaught. Cho $\bar{a} \in V_\beta$ và giả sử $V_\alpha \models \exists y\, \varphi[\bar{a}]$. Hữu hạn tham số này đều thuộc một $V_{\beta_n}$ nào đó, nên có một nhân chứng trong $V_{\beta_{n+1}} \subseteq V_\beta$. Vậy $V_\beta \preccurlyeq V_\alpha$, và $V_\beta$ là một mô hình của ZFC. Nhưng $\beta < \alpha$, trái với cách chọn $\alpha$. Vậy $\operatorname{cf}(\alpha) \le \omega$, và vì $\alpha$ là số thứ tự giới hạn, $\operatorname{cf}(\alpha) = \omega$.
:::

::: solution exr:absm-quine-atom
Ta có $F(0) = 1$, $F(1) = 0$ và $F(F(x)) = x$ với mỗi $x$. Ta gọi $x$ là một *$E$-phần tử* của $y$ nếu $x \mathrel{E} y$. Vậy $F(y)$ là tập các $E$-phần tử của $y$.

1. Quan hệ $x \mathrel{E} 0$ nghĩa là $x \in F(0) = 1 = \{0\}$, nên $x = 0$. Tập $1$ không có $E$-phần tử nào, vì $F(1) = 0$. Vậy $1$ là tập rỗng của thế giới mới, và $0$ là một tập ở đó mà phần tử duy nhất là chính nó.
2. Với một tập $s$, lấy $y = F(s)$. Khi đó $x \mathrel{E} y$ nghĩa là $x \in F(F(s)) = s$. Nếu $y'$ có cùng các $E$-phần tử với $y$ thì $F(y') = F(y)$, nên $y' = F(F(y')) = F(F(y)) = y$. Đây là tiên đề ngoại diên cho $E$. Vậy mỗi tập $s$ có một tên $F(s)$ trong thế giới mới.
3. Trong mỗi trường hợp, ta lập một tập $s$ trong ZF và lấy tên $F(s)$ của nó.
   - *Cặp:* đặt $s = \{a, b\}$.
   - *Hợp:* đặt $s = \bigcup \{F(y) : y \in F(A)\}$. Khi đó $z \in s$ khi và chỉ khi $z \mathrel{E} y$ với một $y \mathrel{E} A$ nào đó.
   - *Tập lũy thừa:* mỗi $E$-phần tử của $x$ là một $E$-phần tử của $A$ khi và chỉ khi $F(x) \subseteq F(A)$. Vậy ta đặt $s = \{F(t) : t \subseteq F(A)\}$, và đây là một tập theo các tiên đề tập lũy thừa và thay thế.
   - *Tách:* đặt $s = \{x \in F(A) : \varphi^E(x, \bar{p})\}$.
   - *Thay thế:* giả sử với mỗi $x \in F(A)$, công thức $\psi^E$ cho đúng một $y$. Theo tiên đề thay thế cho công thức $\psi^E$, tập $s$ gồm các $y$ này tồn tại.
4. *Vô hạn.* Đặt $x_0 = 1$, tập rỗng của thế giới mới, và $x_{n+1} = F(F(x_n) \cup \{x_n\})$. Các $E$-phần tử của $x_{n+1}$ là các $E$-phần tử của $x_n$ và chính $x_n$, nên $x_{n+1}$ là tập kế tiếp của $x_n$ trong thế giới mới. Tên của $s = \{x_n : n \in \omega\}$ là một tập quy nạp ở đó.

   *Chọn.* Giả sử các $E$-phần tử $y$ của $A$ khác rỗng và rời nhau trong thế giới mới. Khi đó các tập $F(y)$ với $y \in F(A)$ khác rỗng và rời nhau. Theo tiên đề chọn, có một tập $s$ giao với mỗi tập đó tại đúng một phần tử, và $F(s)$ làm được điều này trong thế giới mới.
5. Gọi $S$ là lý thuyết ZF bỏ đi tiên đề chính quy và thêm câu $\exists x\, (x = \{x\})$. Phần 1 chứng minh câu này cho $E$, với $x = 0$, và các phần 2 đến 4 chứng minh các tiên đề khác cho $E$. Giả sử $S$ mâu thuẫn. Xét phép suy dẫn của một mâu thuẫn từ các tiên đề $\sigma_1, \dots, \sigma_k$ của $S$. Trong đó ta thay mỗi công thức nguyên tử $x \in y$ bằng công thức $x \in F(y)$. Các quy tắc của logic không nhìn vào bên trong các công thức nguyên tử, nên đây là một phép suy dẫn từ $\sigma_1^E, \dots, \sigma_k^E$, sau khi đổi tên các biến ràng buộc nếu cần. Lý thuyết ZF chứng minh được mỗi $\sigma_i^E$, nên ZF mâu thuẫn.

Đây là lập luận của @thm:absm-relative-consistency với một nghĩa mới cho $\in$ thay vì một lớp nhỏ hơn. Tiên đề chính quy sai với $E$: tập $0$ có $E$-phần tử duy nhất là $0$, và cả hai có chung $E$-phần tử $0$.
:::
