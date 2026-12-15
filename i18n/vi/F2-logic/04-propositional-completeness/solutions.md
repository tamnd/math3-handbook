---
title: Lời giải
source: content/F2-logic/04-propositional-completeness/solutions.md
source_hash: "a665da62"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:psc-soundness
1. $v(p) = 1$, $v(q) = 0$. Khi đó $p \vee q$ có giá trị $1$ và $p \wedge q$ có giá trị $0$.
2. Các trường hợp ${\bot}\mathrm{E}$ và RAA. Trong cả hai, kết luận sẽ suy ra từ một tiền đề $\bot$ đúng dưới $v$, và chứng minh loại trừ điều này nhờ $\overline{v}(\bot) = 0$.
3. $\overline{w}(p \vee \neg p) = \max(\tfrac{1}{2}, 0) = \tfrac{1}{2}$, nên $\neg (p \vee \neg p)$ có giá trị $0$ và $\neg \neg (p \vee \neg p)$ có giá trị $1$. Điều này khớp: công thức suy dẫn được theo lối trực giác, và @prop:psc-peirce-not-intuitionistic nói rằng một công thức như thế có giá trị $1$.
:::

::: answer chk:psc-consistent
1. Không. Từ $p$ và $p \to q$, ${\to}\mathrm{E}$ cho $q$; cùng với $q \to r$ nó cho $r$; cùng với $\neg r$ nó cho $\bot$.
2. Nếu cả hai đều mâu thuẫn thì $\Gamma \vdash \neg \varphi$ theo phần 3 và $\Gamma \vdash \varphi$ theo phần 2 của @prop:psc-consistent-iff. Khi đó ${\to}\mathrm{E}$ cho $\Gamma \vdash \bot$, trái với tính phi mâu thuẫn của $\Gamma$.
3. $\{p_0, \ p_0 \to p_1, \ p_1 \to p_2, \ p_2 \to p_3\}$, với ba bước ${\to}\mathrm{E}$.
:::

::: answer chk:psc-maximal
1. $p \to q \notin \Gamma$, theo phần 6, vì $p \in \Gamma$ và $q \notin \Gamma$. $q \to p \in \Gamma$, vì $q \notin \Gamma$. $\neg q \in \Gamma$ theo phần 3, và $p \wedge \neg q \in \Gamma$ theo phần 4.
2. Không. Nó chứa $p_i$ hoặc $\neg p_i$ với mỗi $i$, nên nó có vô hạn phần tử.
3. Tập sau bước 6 là $\{p \vee q, \neg p, q, r\}$, và cùng với $q \wedge r$ nó được thỏa bởi $p = 0$, $q = r = 1$. Vậy $q \wedge r$ được thêm vào.
:::

::: answer chk:psc-completeness
1. Có. Theo bổ đề chân trị $\overline{v}(r) = 1$, nên $\overline{v}((p \to q) \vee r) = 1$, và bổ đề chân trị lại đặt công thức vào $\Gamma^*$.
2. Phần 6. Chứng minh của nó dùng ${\to}\mathrm{I}$, ${\to}\mathrm{E}$ và ${\bot}\mathrm{E}$, và phần 3, phần này dùng @prop:pnd-move-assumption.
3. $p \to (q \to p)$ là một hằng đúng, nên nó suy dẫn được. $(p \to q) \to p$ có giá trị $0$ tại $p = 0$, nên nó không suy dẫn được.
:::

::: answer chk:psc-compactness
1. Có cho cả hai câu. Lấy $p_0 = 0$, $p_1 = 1$, và $p_n = 0$ với $n \geq 2$. Khi đó $p_1 \to \neg p_2$ đúng, và mỗi $p_n \to \neg p_{n + 1}$ với $n \geq 2$ đúng vì $p_n = 0$.
2. Không. $\{p, \neg p\}$ không thỏa được, và mỗi công thức của nó đều thỏa được. Tính compact cho một tập con hữu hạn không thỏa được, tập này có thể có nhiều hơn một công thức.
3. Trong phần 1, qua phần 4 của @prop:psc-consistent-iff, và trong phần 2 một cách trực tiếp. Cả hai đều dựa trên @prop:pnd-finite-assumptions.
:::

::: answer chk:psc-konig
1. Có: một đoạn đầu của một xâu có số ký hiệu $1$ không nhiều hơn xâu đó. Mỗi dãy có nhiều nhất hai ký hiệu $1$ là một đường đi vô hạn, chẳng hạn $0, 0, 0, \dots$.
2. Phép tìm kiếm quay lại nút $0$ và thăm $01$.
3. Các biến $p_{i, c}$ phải được đổi tên thành $p_0, p_1, \dots$, và Chương 1 có đếm được biến. @sec:psc-zorn bỏ điều kiện này.
:::

## Bài tập

::: solution exr:psc-not-derivable
Trong mỗi trường hợp, phản mô hình thỏa các giả thiết và cho kết luận giá trị $0$, nên tính đúng đắn loại trừ một phép suy dẫn.

1. $p = 0$, $q = 1$: $p \to q = 1$, $\neg p = 1$, $\neg q = 0$.
2. $p = 0$, $q = 1$: $p \to q = 1$ và $q \to p = 0$.
3. $p = 1$, $q = 0$: $\neg (p \wedge q) = 1$ và $\neg p = 0$.
4. $p = 0$, $q = 1$, $r = 0$: $p \vee q = 1$, $p \to r = 1$, $r = 0$.
:::

::: solution exr:psc-consistent-sets
1. Mâu thuẫn. ${\vee}\mathrm{E}$ trên $p \vee q$: trong trường hợp $[p]^1$, ${\to}\mathrm{E}$ với $\neg p$ cho $\bot$; trong trường hợp $[q]^2$, ${\to}\mathrm{E}$ với $\neg q$ cho $\bot$.
2. Mâu thuẫn. ${\vee}\mathrm{E}$ trên $p \vee q$: từ $[p]^1$, ${\to}\mathrm{E}$ với $p \to q$ cho $q$, và với $\neg q$ cho $\bot$; từ $[q]^2$, ${\to}\mathrm{E}$ với $\neg q$ cho $\bot$.
3. Phi mâu thuẫn: $p_n = 1$ với $n$ chẵn và $p_n = 0$ với $n$ lẻ.
4. Phi mâu thuẫn: $p_0 = 1$ và $p_n = 0$ với $n \geq 1$. Khi đó $p_0 \to \neg p_1$ đúng, và các phép kéo theo còn lại có tiền đề sai.
:::

::: solution exr:psc-maximal-basic
1. Một hằng đúng $\tau$ thỏa $\vdash \tau$ theo @cor:psc-strong-completeness, nên $\Gamma \vdash \tau$ và $\tau \in \Gamma$ theo phần 1 của @prop:psc-maximal-properties.
2. $\varphi \notin \Gamma$ theo phần 3, nên $\psi \in \Gamma$ theo phần 5.
3. $\neg (\varphi \wedge \psi) \in \Gamma$ khi và chỉ khi $\varphi \wedge \psi \notin \Gamma$ (phần 3), khi và chỉ khi $\varphi \notin \Gamma$ hoặc $\psi \notin \Gamma$ (phần 4), khi và chỉ khi $\neg \varphi \in \Gamma$ hoặc $\neg \psi \in \Gamma$ (phần 3).
4. $\Gamma \setminus \{\varphi\}$ là phi mâu thuẫn, vì là một tập con của $\Gamma$. Nó không chứa $\varphi$, và thêm $\varphi$ vào ta được $\Gamma$, một tập phi mâu thuẫn. Vậy nó không tối đại.
:::

::: solution exr:psc-completeness-converse
1. Cho $\Gamma$ phi mâu thuẫn, và giả sử không phép gán nào thỏa nó. Khi đó $\Gamma \models \bot$, vì điều kiện trên các phép gán thỏa $\Gamma$ không áp dụng cho phép gán nào. Theo giả thiết $\Gamma \vdash \bot$, điều này sai.
2. Nếu $\Gamma \vdash \bot$, lấy một $\varphi$ bất kỳ: ${\bot}\mathrm{E}$ cho $\varphi$ và $\neg \varphi$. Ngược lại, ${\to}\mathrm{E}$ trên $\neg \varphi = \varphi \to \bot$ và $\varphi$ cho $\bot$.
3. Nếu $\Gamma$ mâu thuẫn, ${\bot}\mathrm{E}$ cho $\varphi \wedge \neg \varphi$. Nếu $\Gamma \vdash \varphi \wedge \neg \varphi$ thì ${\wedge}\mathrm{E}$ và phần 2 cho $\Gamma \vdash \bot$.
:::

::: solution exr:psc-iff-case
1. Theo phần 4 của @prop:psc-maximal-properties, $\varphi \leftrightarrow \psi \in \Gamma$ khi và chỉ khi $\varphi \to \psi \in \Gamma$ và $\psi \to \varphi \in \Gamma$. Theo phần 6, điều này đúng khi và chỉ khi ($\varphi \notin \Gamma$ hoặc $\psi \in \Gamma$) và ($\psi \notin \Gamma$ hoặc $\varphi \in \Gamma$), tức là khi cả hai hoặc không công thức nào nằm trong $\Gamma$.
2. $\overline{v}(\varphi \leftrightarrow \psi) = 1$ khi và chỉ khi $\overline{v}(\varphi) = \overline{v}(\psi)$. Theo giả thiết quy nạp, điều này đúng khi và chỉ khi cả hai hoặc không công thức nào trong $\varphi$, $\psi$ nằm trong $\Gamma$, và theo phần 1 khi và chỉ khi $\varphi \leftrightarrow \psi \in \Gamma$.
:::

::: solution exr:psc-maximal-is-assignment
1. Theo @lem:psc-truth-lemma, $\varphi \in \Gamma$ khi và chỉ khi $\overline{v}(\varphi) = 1$, khi và chỉ khi $\varphi \in \Gamma_v$.
2. Cho $v(p) \neq u(p)$, chẳng hạn $v(p) = 1$ và $u(p) = 0$. Khi đó $p \in \Gamma_v$ và $p \notin \Gamma_u$.
3. Mỗi $\Gamma_v$ là phi mâu thuẫn tối đại, như đã chỉ ra sau @def:psc-maximal-consistent. Ánh xạ là đơn ánh theo phần 2 và toàn ánh theo phần 1.
:::

::: solution exr:psc-infinite-path
1. Đây là các xâu không chứa $11$, cây của @fig:psc-binary-tree. Các đường đi vô hạn của nó là các dãy không có hai ký hiệu $1$ kề nhau. Có không đếm được dãy như thế.
2. Một cây: một đoạn đầu của $0^n 1^m$ là $0^k$ với $k \leq n$, hoặc $0^n 1^j$ với $j \leq m \leq n$. Nó vô hạn, và đường đi vô hạn duy nhất của nó là $0, 0, 0, \dots$: một đường đi có một $1$ ở vị trí $n$ chỉ tiếp tục bằng $1$, và nó rời khỏi cây sau $n$ vị trí nữa.
3. Không là một cây: $10$ nằm trong tập, còn đoạn đầu $1$ của nó thì không.
4. Một cây, vì điều kiện áp lên mọi đoạn đầu. Các đường đi vô hạn của nó là các dãy trong đó mỗi đoạn đầu có số $1$ nhiều hơn số $0$ nhiều nhất là một, chẳng hạn $1, 0, 1, 0, \dots$ và $0, 0, 0, \dots$.
:::

::: solution exr:psc-three-valued
1. Lấy $w(p) = \tfrac{1}{2}$, $w(q) = 1$. Khi đó $\neg p = 0$ và $\neg q = 0$, nên $\neg p \to \neg q = 1$. Ngoài ra $q \to p = (1 \to \tfrac{1}{2}) = \tfrac{1}{2}$. Công thức có giá trị $1 \to \tfrac{1}{2} = \tfrac{1}{2}$.
2. Trong hai giá trị $a$ và $b$, có một giá trị không lớn hơn giá trị kia, nên $a \to b = 1$ hoặc $b \to a = 1$, và giá trị lớn nhất là $1$. Điều đó không suy ra được: @prop:psc-peirce-not-intuitionistic chỉ cho một chiều. Thực ra $(p \to q) \vee (q \to p)$ không suy dẫn được theo lối trực giác, điều mà các mô hình Kripke chỉ ra [@vandalen2013].
3. Tại $p = 0$, $\neg p = 1$. Tại $p = \tfrac{1}{2}$ và tại $p = 1$, $\neg p = 0$ và $\neg \neg p = 1$. Vậy giá trị luôn là $1$. Công thức này cũng không suy dẫn được theo lối trực giác [@vandalen2013]. Ba giá trị chỉ ra được một số trường hợp không suy dẫn được, nhưng không thể chỉ ra tất cả.
:::

::: solution exr:psc-finite-cover
Không phép gán nào thỏa $\Delta = \{\neg \varphi : \varphi \in \Gamma\}$, vì mỗi phép gán làm đúng một $\varphi \in \Gamma$ nào đó. Theo phần 1 của @thm:psc-compactness, có một tập con hữu hạn $\{\neg \varphi_1, \dots, \neg \varphi_k\}$ của $\Delta$ không thỏa được. Vậy mỗi phép gán làm đúng một $\varphi_i$ nào đó, và $\varphi_1 \vee \dots \vee \varphi_k$ là một hằng đúng.
:::

::: solution exr:psc-konig-from-compactness
Cây $T$ có một nút với mỗi độ dài $n$: nếu mọi nút có độ dài nhỏ hơn $n$ thì $T$ có nhiều nhất $2^n - 1$ phần tử. Cho $\Gamma$ chứa, với mỗi $n$, phép tuyển các $p_\sigma$ trên các xâu $\sigma \in T$ có độ dài $n$, một phép tuyển hữu hạn khác rỗng. Thêm $\neg (p_\sigma \wedge p_\tau)$ với các xâu khác nhau $\sigma$, $\tau$ có cùng độ dài, $\neg p_\sigma$ với $\sigma \notin T$, và $p_{\sigma i} \to p_\sigma$ với mỗi $\sigma$ và $i \in \{0, 1\}$. Một tập con hữu hạn của $\Gamma$ nhắc tới các xâu có độ dài nhiều nhất $N$. Lấy $\tau \in T$ có độ dài $N$, và cho $p_\sigma$ đúng khi và chỉ khi $\sigma$ là một đoạn đầu của $\tau$. Phép gán này thỏa tập con. Theo tính compact, có một $v$ thỏa $\Gamma$. Với mỗi $n$, đúng một xâu $\sigma^{(n)}$ độ dài $n$ có $p_{\sigma^{(n)}}$ đúng, và nó nằm trong $T$. Các công thức cuối làm cho $\sigma^{(n)}$ là một đoạn đầu của $\sigma^{(n + 1)}$, nên các xâu này là các đoạn đầu của một đường đi vô hạn.
:::

::: solution exr:psc-order-extension
1. Các công thức $p_{x, x}$ cho tính phản xạ. Các công thức $p_{x, y} \wedge p_{y, x} \to \bot$ cho tính phản đối xứng, loại thứ ba cho tính bắc cầu, và $p_{x, y} \vee p_{y, x}$ cho tính toàn phần. Các công thức $p_{x, y}$ với $x \leq y$ cho $x \preceq y$.
2. Bằng quy nạp theo kích thước của $Y$. Tập rỗng là hiển nhiên. Một $Y$ hữu hạn khác rỗng có một phần tử cực tiểu $m$: không $y \neq m$ nào trong $Y$ có $y \leq m$, vì một xích giảm ngặt trong $Y$ là hữu hạn. Sắp thứ tự $Y \setminus \{m\}$ theo giả thiết quy nạp và đặt $m$ lên đầu. Nếu $x \leq y$ với $x \neq y$ thì $y \neq m$, nên hoặc $x = m$, phần tử đứng đầu, hoặc cả hai nằm trong $Y \setminus \{m\}$, nơi thứ tự chứa $\leq$.
3. Một tập con hữu hạn $\Delta$ của $\Gamma$ nhắc tới hữu hạn phần tử; cho $Y$ là tập các phần tử đó. Sắp thứ tự toàn phần $Y$ theo phần 2, và cho $p_{x, y}$ đúng khi $x$, $y \in Y$ và $x$ đứng trước hoặc bằng $y$. Mỗi công thức của $\Delta$ chỉ nhắc tới các phần tử của $Y$, nên nó đúng. Theo tính compact, $\Gamma$ thỏa được, và phần 1 cho thứ tự toàn phần.
:::

::: solution exr:psc-three-colors
Lấy các biến $p_{u, c}$ với $u \in V$ và $c \in \{1, 2, 3\}$. Cho $\Gamma$ chứa $p_{u, 1} \vee p_{u, 2} \vee p_{u, 3}$ và $\neg (p_{u, c} \wedge p_{u, d})$ với $c \neq d$, với mỗi đỉnh $u$, và $\neg (p_{u, c} \wedge p_{w, c})$ với mỗi cạnh $\{u, w\}$ và mỗi $c$. Một phép gán thỏa $\Gamma$ cho mỗi đỉnh đúng một màu, với các màu khác nhau ở hai đầu mút của mỗi cạnh. Một tập con hữu hạn của $\Gamma$ nhắc tới một tập hữu hạn $W$ các đỉnh. Tô màu $W$ cùng với các cạnh giữa các đỉnh của nó theo giả thiết, và cho $p_{u, c}$ đúng khi $u \in W$ có màu $c$. Phép gán này thỏa tập con. Theo tính compact, $\Gamma$ thỏa được.
:::

::: solution exr:psc-interpolation
1. Cho $v$ thỏa $\varphi$. Nếu $v(p) = 1$ thì $\varphi[\top/p]$ có giá trị của $\varphi$ dưới $v$, tức là $1$, vì $\top$ có giá trị $1$. Nếu $v(p) = 0$, điều tương tự đúng với $\varphi[\bot/p]$. Vậy $\models \varphi \to \varphi'$. Bây giờ cho $v$ thỏa $\varphi[\top/p]$, và cho $v'$ trùng với $v$ trừ việc $v'(p) = 1$. Khi đó $v'$ thỏa $\varphi$, vì $p$ không xuất hiện trong $\varphi[\top/p]$. Vậy $v'$ thỏa $\psi$, và $v$ cũng vậy, vì $p$ không xuất hiện trong $\psi$. Trường hợp $\varphi[\bot/p]$ tương tự với $v'(p) = 0$.
2. Mỗi bước bỏ đi một biến không có trong $\psi$, và không thêm biến nào. Nó giữ $\models \varphi \to \varphi'$ và $\models \varphi' \to \psi$. Sau bước cuối ta có $\chi$ với các biến nằm trong số $q_1, \dots, q_m$, và $\models \varphi \to \chi$ và $\models \chi \to \psi$ theo tính bắc cầu của $\models$.
3. Khi đó $\chi$ không có biến nào, nên nó có cùng giá trị dưới mỗi phép gán. Nếu giá trị là $0$ thì $\varphi$ không thỏa được, và $\chi$ tương đương với $\bot$. Nếu nó là $1$ thì $\psi$ là một hằng đúng, và $\chi$ tương đương với $\top$.
:::

::: solution exr:psc-rows
1. Viết $\Delta_v = \{p_1^v, \dots, p_n^v\}$. Chương 3 đọc $\neg \psi$ là $\psi \to \bot$ và $\leftrightarrow$ qua $\to$ và $\wedge$, nên các trường hợp dưới đây bao quát mọi công thức. Với một biến, $p_i^v \in \Delta_v$. Với $\bot$, $\bot^v = \neg \bot$, suy dẫn bằng ${\to}\mathrm{I}$ từ $[\bot]^1$. Với $\psi \wedge \chi$: nếu cả hai đúng, dùng ${\wedge}\mathrm{I}$; nếu $\psi$ sai, giả thiết $[\psi \wedge \chi]^1$, áp dụng ${\wedge}\mathrm{E}$ và ${\to}\mathrm{E}$ với $\neg \psi$, rồi ${\to}\mathrm{I}^1$. Với $\psi \vee \chi$: nếu một vế đúng, dùng ${\vee}\mathrm{I}$; nếu cả hai sai, ${\vee}\mathrm{E}$ trên $[\psi \vee \chi]^1$ cho $\bot$ trong cả hai trường hợp, rồi ${\to}\mathrm{I}^1$. Với $\psi \to \chi$: nếu $\chi$ đúng, dùng ${\to}\mathrm{I}$ không rút bỏ lá nào. Nếu $\psi$ sai, từ $[\psi]^1$ và $\neg \psi$ suy dẫn $\bot$ và $\chi$ bằng ${\bot}\mathrm{E}$, rồi ${\to}\mathrm{I}^1$. Nếu $\psi$ đúng và $\chi$ sai, giả thiết $[\psi \to \chi]^1$, suy dẫn $\chi$ rồi $\bot$, và áp dụng ${\to}\mathrm{I}^1$.
2. Với một hằng đúng, $\varphi^v = \varphi$ với mỗi $v$. Cho $v$ và $v'$ chỉ khác nhau tại $p_n$. Phần 1 cho $\Delta \cup \{p_n\} \vdash \varphi$ và $\Delta \cup \{\neg p_n\} \vdash \varphi$, trong đó $\Delta = \{p_1^v, \dots, p_{n - 1}^v\}$. Với ${\vee}\mathrm{E}$ trên $p_n \vee \neg p_n$ và phép cắt, $\Delta \vdash \varphi$. Lặp lại với $p_{n - 1}, \dots, p_1$ để được $\vdash \varphi$.
3. Một phép suy dẫn cho mỗi phép gán trong $2^n$ phép gán cho $p_1, \dots, p_n$.
:::

::: solution exr:psc-craig
1. Một $v$ thỏa $\gamma$, $p$ và $\gamma'$ thì thỏa cả hai tập, nên nó thỏa $p \leftrightarrow p'$, và do đó thỏa $p'$.
2. Công thức $\gamma \wedge p$ có các biến $p, q_1, \dots, q_m$, và $\gamma' \to p'$ có các biến $p', q_1, \dots, q_m$. @exr:psc-interpolation cho $\chi$ theo $q_1, \dots, q_m$ với $\models (\gamma \wedge p) \to \chi$ và $\models \chi \to (\gamma' \to p')$. Thế $p$ cho $p'$ trong công thức thứ hai (@prop:plf-substitution); $\chi$ không thay đổi, nên $\models \chi \to (\gamma \to p)$. Hai điều này cho $\gamma \models p \to \chi$ và $\gamma \models \chi \to p$, nên $\Gamma \models p \leftrightarrow \chi$.
3. $\chi = q_1 \wedge q_2$ với tập thứ nhất. Tập thứ hai nói rằng đúng một trong hai biến $p$ và $q_1$ đúng, nên $\chi = \neg q_1$.
:::

::: solution exr:psc-de-bruijn-erdos
1. Lấy các biến $p_{u, c}$ với $u \in V$ và $c \leq k$, và các công thức của @exr:psc-three-colors với $k$ màu. Một tập con hữu hạn thỏa được theo giả thiết. Với @thm:psc-lindenbaum-zorn thay cho bổ đề Lindenbaum, chứng minh tính đầy đủ đúng với tập biến này (@sec:psc-zorn). Chứng minh của @thm:psc-compactness chỉ dùng tính đầy đủ, tính đúng đắn và @prop:pnd-finite-assumptions, nên nó cũng đúng. Vậy tập thỏa được, và một phép gán thỏa là một phép tô màu.
2. Cho $G$ có tập đỉnh $\mathbb{N}$ và một cạnh giữa hai đỉnh bất kỳ. Một đồ thị con hữu hạn có $n$ đỉnh có một phép tô $n$ màu. Một phép tô $k$ màu của $G$ sẽ cho hai trong các đỉnh $0, \dots, k$ cùng một màu, mà chúng được nối bởi một cạnh.
3. Đây là mệnh đề phản đảo của phần 1 cho đồ thị này. Với $k = 2$, lấy ba đỉnh của một tam giác có các cạnh dài $1$. Mỗi hai đỉnh trong số đó được nối với nhau, nên cần ba màu.
:::

::: solution exr:psc-post
1. $\varphi^\circ$ không có biến nào, nên giá trị của nó như nhau dưới mỗi phép gán. Giá trị đó là $\overline{v}(\varphi)$, vì $\top$ và $\bot$ có các giá trị $1$ và $0$ mà $v$ cho các biến chúng thay thế. Vậy giá trị là $0$.
2. $\neg \varphi^\circ$ là một hằng đúng, nên $\vdash \neg \varphi^\circ$ theo @cor:psc-strong-completeness. Trong hệ mới $\varphi^\circ$ là một lá không có giả thiết, và ${\to}\mathrm{E}$ cho $\bot$. Khi đó ${\bot}\mathrm{E}$ suy dẫn được mọi công thức.
:::

::: solution exr:psc-compute-branch
1. Theo thứ tự $r$, $q$, $p$, phép tìm kiếm tìm thấy cùng phép gán $p = 0$, $q = 1$, $r = 1$, sau $12$ nút. Theo thứ tự $p$, $q$, $r$ nó cần $6$ nút. Các công thức $p \vee q$ và $\neg p$ chứa $p$, biến cuối cùng, nên chúng không cắt nút nào trước độ sâu $3$.
2. Theo thứ tự $p_1, \dots, p_n$, phép tìm kiếm thăm $31$, $511$, $8191$ và $131071$ nút, tức là $2^{n + 1} - 1$. Mỗi công thức chứa $p_n$, nên không nút nào phía trên độ sâu $n$ bị cắt. Phép tìm kiếm thử $0$ trước $1$, và phép gán thỏa duy nhất, với mọi giá trị bằng $1$, là lá cuối cùng. Theo thứ tự $p_n, \dots, p_1$ nó thăm $9$, $17$, $25$ và $33$ nút, tức là $2n + 1$. Nút $p_n = 0$ bị cắt ngay bởi công thức $p_n$. Sau đó, ở mỗi độ sâu giá trị $0$ bị cắt bởi một công thức $p_n \to p_i$, và giá trị $1$ đi tiếp.
:::
