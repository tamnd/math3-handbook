---
title: "Lời giải"
source: content/F8-model-theory/07-types-saturation/solutions.md
source_hash: "72e44a21"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mtyp-opening
1. Lấy các công thức $q < x$ với các số hữu tỉ $q < \pi$, và các công thức $x < r$ với các số hữu tỉ $r > \pi$. Một phần hữu hạn có một cận dưới lớn nhất và một cận trên nhỏ nhất, và có một số hữu tỉ nằm giữa hai cận ấy. Vì $\pi$ không phải là số hữu tỉ, với mỗi số hữu tỉ $s$, một trong hai công thức $s < x$ và $x < s$ thuộc tập đang xét, và $s$ không thỏa mãn công thức ấy.
2. Chẳng hạn $\{\underline{1} < x, \underline{2} < x, \underline{3} < x\}$, với nghiệm $4$. Một nghiệm của toàn bộ $\Pi$ sẽ là một số thực lớn hơn mọi số tự nhiên, mà các số thực có tính chất Archimedes.
3. “Không”. Phần hữu hạn $\{0 < x, x < 1\}$ không có nghiệm trong $\mathbb{Z}$.
:::

::: answer chk:mtyp-types
1. Theo @ex:mtyp-sets-spaces, có ba kiểu: $\operatorname{tp}(a/A)$, $\operatorname{tp}(b/A)$, và kiểu $p_A$ của một phần tử khác $a$ và $b$.
2. Theo @prop:mtyp-cuts, có năm kiểu: $\operatorname{tp}(0/A)$, $\operatorname{tp}(1/A)$, và các kiểu của các lát cắt $(\emptyset, \{0, 1\})$, $(\{0\}, \{1\})$ và $(\{0, 1\}, \emptyset)$. Các số $-1$, $\frac{1}{2}$ và $2$ lần lượt thực hiện ba lát cắt này.
3. Đó là iđêan $(x^3 - 2)$. Đa thức $x^3 - 2$ không có nghiệm hữu tỉ, vì một nghiệm hữu tỉ sẽ là một trong các số $\pm 1, \pm 2$. Một đa thức bậc $3$ không có nghiệm thì bất khả quy, nên $x^3 - 2$ sinh ra iđêan gồm mọi $f$ thỏa mãn $f(\sqrt[3]{2}) = 0$. Hai nghiệm còn lại là $\sqrt[3]{2} \, \omega$ và $\sqrt[3]{2} \, \omega^2$, với $\omega = \frac{1}{2}(-1 + \sqrt{-3})$. Hai nghiệm này có cùng iđêan ấy, và do đó có cùng kiểu theo @prop:mtyp-prime-ideals.
:::

::: answer chk:mtyp-space
1. Theo phần 1 của @thm:mtyp-space, $[\varphi] \subseteq [\psi]$ có nghĩa là $[\varphi \wedge \neg \psi] = \emptyset$. Nếu $b$ thỏa mãn $\varphi \wedge \neg \psi$, thì $\operatorname{tp}(b/A)$ thuộc tập này. Nếu một kiểu $p$ thuộc tập này, thì $\varphi \wedge \neg \psi \in p$ có một nghiệm, vì $p$ là một kiểu bộ phận. Vậy tập này rỗng khi và chỉ khi $\mathfrak{M}_A \models \forall x \, (\varphi \to \psi)$.
2. “Có”. Đặt $\Sigma = \{x \neq a : a \in K\}$. Mỗi kiểu $\operatorname{tp}(a/K)$ chứa $x = a$, nên $p_{\mathrm{gen}}$ là kiểu duy nhất chứa $\Sigma$. Theo phần 4 của @thm:mtyp-space, tập $[\Sigma] = \{p_{\mathrm{gen}}\}$ là đóng.
3. Theo @ex:mtyp-sets-spaces, các điểm là các kiểu $\operatorname{tp}(a/A)$ với $a \in A$ và kiểu $p_A$. Công thức $x = a$ cô lập $\operatorname{tp}(a/A)$. Hội của các công thức $x \neq a$ với $a \in A$, hoặc công thức $x = x$ nếu $A = \emptyset$, cô lập $p_A$, vì mỗi kiểu khác chứa một công thức $x = a$ nào đó.
:::

::: answer chk:mtyp-separation
1. “Có”. Khi đó $p \cap \Delta = p$, nên giả thiết nói rằng $p = q$ kéo theo $p = q$. Định lý nói rằng mỗi công thức tương đương với một thành viên của $\Delta$, chẳng hạn với chính công thức ấy. Vậy định lý không nói điều gì mới.
2. Ở cuối chứng minh, khi $k = 0$. Một công thức $\varphi$ tương đương với $\bot_\Delta$ modulo $T$ khi và chỉ khi không mô hình nào của $T$ có nghiệm của $\varphi$.
3. Đó là công thức $x = 1 + 1$. Công thức này không có lượng từ, nên hai kiểu không có lượng từ cũng khác nhau.
:::

::: answer chk:mtyp-saturated
1. “Không”. Tập $A = \mathbb{N}$ là đếm được, và kiểu $p_{\mathbb{N}}$ của một phần tử mới không được thực hiện trong $\mathbb{N}$.
2. Trong cận cho cỡ của cấu trúc mới: $\lvert M'' \rvert \leq \lvert M' \rvert + \lvert \mathcal{L} \rvert + \lvert I \rvert$, và $\lvert \mathcal{L} \rvert \leq \kappa < 2^\kappa$. Cận $\kappa \geq \lvert \mathcal{L} \rvert$ cũng được dùng để đếm các công thức trên một tập $A$ có cỡ không vượt quá $\kappa$: có không quá $\kappa$ công thức như vậy.
3. Một tập hữu hạn có ít hơn $\aleph_0$ phần tử. Áp dụng phần 2 của @lem:mtyp-one-variable với $\kappa = \aleph_0$ và $n = 2$.
:::

::: answer chk:mtyp-homogeneous
1. Cho $\mathfrak{M}$ là một tập vô hạn. Theo @thm:qelm-examples, lý thuyết $T_\infty$ có tính chất khử lượng từ. Vậy một ánh xạ giữa hai tập con của $M$ là sơ cấp bộ phận khi và chỉ khi ánh xạ ấy bảo toàn các công thức $x = y$, tức là khi và chỉ khi ánh xạ ấy là đơn ánh. Cho $f \colon A \to M$ là một đơn ánh với $\lvert A \rvert < \lvert M \rvert$, và cho $b \in M$. Nếu $b \in A$, đặt $c = f(b)$. Nếu $b \notin A$, chọn $c \notin f(A)$; có một $c$ như vậy vì $\lvert f(A) \rvert < \lvert M \rvert$. Khi đó $f \cup \{(b, c)\}$ là đơn ánh.
2. Tính phổ dụng chỉ cho ta các phép nhúng sơ cấp đối với những cấu trúc có cỡ không vượt quá $\lvert M \rvert$. Một cấu trúc $\mathfrak{N}$ lớn hơn không có đơn ánh nào vào $M$.
3. “Có”. Lý thuyết các thứ tự trù mật không có điểm đầu mút có tính chất khử lượng từ (@thm:dfn-dlo-qe), nên các ánh xạ bảo toàn thứ tự là sơ cấp bộ phận. Ánh xạ $f$ bảo toàn thứ tự. Đưa $\frac{1}{2}$ tới $6$ và đưa $3$ tới $8$; cả hai mở rộng đều bảo toàn thứ tự.
:::

::: answer chk:mtyp-big-model
1. Tập $U$ không nhỏ. Tính chất 1 sai với tập này: $\mathbb{U}$ bỏ qua kiểu trên $U$ của một phần tử mới.
2. Đó là tập $U \setminus A$, tập các phần tử thực hiện $p_A$, theo phần 1 của @thm:mtyp-automorphisms.
3. Một bước mở rộng ánh xạ theo chiều tiến, để miền xác định của ánh xạ chứa $M_\beta$, và bước kế tiếp mở rộng theo chiều lùi, để tập giá trị của ánh xạ chứa $M_{\beta + 1}$. Bước thứ hai cần cấu trúc đích $\mathfrak{M}_{\beta + 2}$.
:::

::: answer chk:mtyp-examples
1. Bao đóng đại số của $\mathbb{F}_p(t)$ có cơ sở siêu việt $\{t\}$, một tập hữu hạn, nên không bão hòa theo @prop:mtyp-acf-saturated. Bao đóng đại số của $\mathbb{F}_p(t_1, t_2, \dots)$ có cơ sở siêu việt vô hạn $\{t_1, t_2, \dots\}$, nên bão hòa.
2. Tập $\{n < x : n \in \mathbb{N}\}$ trên $\mathbb{N}$. Mỗi phần hữu hạn đều có nghiệm, và không số thực nào lớn hơn mọi số tự nhiên.
3. Số $\varepsilon^2$. Công thức $x < 1$ thuộc $0^+$, nên $0 < \varepsilon < 1$, và $\varepsilon^2 - \varepsilon^3 = \varepsilon^2 (1 - \varepsilon) > 0$.
:::

::: answer chk:mtyp-back-and-forth
1. Đặt $x = (0, 3)$ và $y = (0, 5)$. Khi đó $S^k(x) = S^l(y)$ đúng khi và chỉ khi $k = l + 2$, và $S^k(x) < S^l(y)$ đúng khi và chỉ khi $k < l + 2$; chẳng hạn, $y = S^2(x)$ thuộc kiểu này. Với $(0, 3)$ và $(1, 2)$, kiểu nói rằng $S^k(x) < S^l(y)$ với mọi $k, l$. Mỗi phần tử của bản sao thứ hai có cùng kiểu không có lượng từ trên $(0, 3)$, chẳng hạn $d = (1, 7)$.
2. Mô hình $\mathbb{Z} + \mathbb{Z}$ thì không, vì $\{0, 1\}$ có điểm đầu mút (phần 3 của @thm:mtyp-discrete-orders). Mô hình $\mathbb{R} \times \mathbb{Z}$ thì có, vì $\mathbb{R}$ trù mật và không có điểm đầu mút.
3. Công thức $\exists z \, (x < z \wedge z < y)$ không tương đương với một công thức không có lượng từ nào. Một công thức không có lượng từ theo $x, y$ trong ngôn ngữ $\{<\}$ là một tổ hợp Boole của $x < y$, $y < x$ và $x = y$. Hai cặp $(0, 1)$ và $(0, 2)$ thỏa mãn cùng các công thức như vậy, nhưng chỉ cặp thứ hai thỏa mãn công thức đang xét.
:::

## Bài tập

::: solution exr:mtyp-empty-types
*Một tập vô hạn.* Theo @ex:mtyp-sets-spaces với $A = \emptyset$, tập $S_1(\emptyset)$ chỉ gồm một kiểu $p_\emptyset$. Vậy mọi phần tử có cùng kiểu.

*Đường thẳng hữu tỉ.* Theo @prop:mtyp-cuts với $A = \emptyset$, các kiểu trên $\emptyset$ là các kiểu $p_{L, U}$ của các lát cắt của $\emptyset$. Lát cắt duy nhất là $(\emptyset, \emptyset)$, nên có đúng một kiểu.
:::

::: solution exr:mtyp-naturals
Một phần hữu hạn chỉ nhắc tới hữu hạn số $n$, và $n_0 + 1$ thỏa mãn phần ấy, trong đó $n_0$ là số lớn nhất trong các số này, hoặc là $0$ nếu không có số nào. Vậy tập đã cho là một kiểu bộ phận trên $\mathbb{N}$. Một phần tử $m \in \mathbb{N}$ không thỏa mãn công thức $m < x$, nên $\mathbb{N}$ bỏ qua kiểu này.
:::

::: solution exr:mtyp-successor
Với $k \geq 0$, kiểu $\operatorname{tp}(k/\{0\})$ chứa $x = S^k(0)$, và với $k < 0$, kiểu này chứa $S^{-k}(x) = 0$. Các kiểu này đôi một khác nhau, vì $\mathbb{Z} \models S^k(0) \neq S^l(0)$ với $k \neq l$. Ta chỉ ra rằng còn đúng một kiểu nữa.

Gọi $\Sigma(x)$ là tập các công thức $x \neq S^k(0)$ và $S^k(x) \neq 0$ với $k \geq 0$. Mỗi phần hữu hạn đều có nghiệm, chẳng hạn một số nguyên dương đủ lớn, nên $\Sigma$ là tập con của một kiểu đầy đủ trên $\{0\}$. Một kiểu không chứa công thức $x = S^k(0)$ nào và không chứa công thức $S^k(x) = 0$ nào thì chứa $\Sigma$, vì kiểu ấy đầy đủ. Vậy chỉ còn phải chỉ ra rằng hai kiểu $p, q \supseteq \Sigma$ bằng nhau.

Theo phần 2 của @prop:mtyp-realize, trong một $\mathfrak{N} \succcurlyeq (\mathbb{Z}, S)$ nào đó có một phần tử $b$ thực hiện $p$ và một phần tử $c$ thực hiện $q$. Các câu $\forall y \, \exists x \, S(x) = y$, $\forall x \, \forall y \, (S(x) = S(y) \to x = y)$ và $\forall x \, S^m(x) \neq x$ với $m \geq 1$ đúng trong $\mathbb{Z}$, nên đúng trong $\mathfrak{N}$. Vậy $S$ là một song ánh của $N$, và $N$ là hợp rời của các xích $\{S^k(e) : k \in \mathbb{Z}\}$, trong mỗi xích ta có $S^k(e) \neq S^l(e)$ với $k \neq l$. Vì $b, c$ thỏa mãn $\Sigma$, hai phần tử này không thuộc xích của $0$.

Ta định nghĩa $\sigma \colon N \to N$. Nếu $c = S^m(b)$ với một $m \in \mathbb{Z}$, đặt $\sigma(S^k(b)) = S^{k + m}(b)$ trên xích của $b$. Nếu không có $m$ như vậy, đặt $\sigma(S^k(b)) = S^k(c)$ và $\sigma(S^k(c)) = S^k(b)$ trên hai xích. Ở những chỗ khác, cho $\sigma$ là ánh xạ đồng nhất. Khi đó $\sigma$ là một song ánh thỏa mãn $\sigma(S(y)) = S(\sigma(y))$, nên là một tự đẳng cấu của $\mathfrak{N}$. Tự đẳng cấu này giữ cố định $0$ và đưa $b$ tới $c$. Một tự đẳng cấu bảo toàn các công thức trên những điểm mà tự đẳng cấu ấy giữ cố định, nên $p = \operatorname{tp}(b/\{0\}) = \operatorname{tp}(c/\{0\}) = q$.
:::

::: solution exr:mtyp-finite
Cho $M = \{m_1, \dots, m_r\}$, $A \subseteq M$ và $p \in S_1(A)$. Giả sử không $m_i$ nào thực hiện $p$. Chọn $\varphi_i \in p$ thỏa mãn $\mathfrak{M} \models \neg \varphi_i(m_i)$. Khi đó $\varphi_1 \wedge \dots \wedge \varphi_r$ là hội của một phần hữu hạn của $p$, và hội này không có nghiệm trong $M$. Kết quả này mâu thuẫn với định nghĩa của kiểu bộ phận. Vậy mỗi kiểu trên mỗi tập $A \subseteq M$ được thực hiện, và cả hai điều kiện của @def:mtyp-saturated đều đúng.
:::

::: solution exr:mtyp-finite-parameters
Cho $A = \{a_1 < \dots < a_k\}$ và $p \in S_1(A)$. Theo @prop:mtyp-cuts, $p = \operatorname{tp}(a_i/A)$ với một $i$ nào đó, hoặc $p = p_{L, U}$ với một lát cắt $(L, U)$ của $A$. Trong trường hợp thứ nhất, $a_i$ thực hiện $p$. Trong trường hợp thứ hai, ta tìm một $c \in \mathbb{Q}$ thỏa mãn $\Sigma_{L, U}$. Nếu $L$ và $U$ không rỗng, lấy $c$ nằm giữa $\max L$ và $\min U$, nhờ tính trù mật. Nếu $L = \emptyset \neq U$, lấy $c < a_1$, và nếu $U = \emptyset \neq L$, lấy $c > a_k$; các phần tử này tồn tại vì không có điểm đầu mút. Nếu $A = \emptyset$, lấy $c$ bất kỳ. Khi đó $\operatorname{tp}(c/A)$ là một kiểu đầy đủ chứa $\Sigma_{L, U}$, nên kiểu này là $p_{L, U}$ theo @prop:mtyp-cuts.
:::

::: solution exr:mtyp-count-cuts
Theo @prop:mtyp-cuts, các phần tử của $S_1(\mathbb{Q})$ là $\aleph_0$ kiểu $\operatorname{tp}(q/\mathbb{Q})$ và một kiểu cho mỗi lát cắt $(L, U)$, và các kiểu này đôi một khác nhau. Một lát cắt được xác định bởi $L \subseteq \mathbb{Q}$, nên có không quá $2^{\aleph_0}$ lát cắt. Vậy $\lvert S_1(\mathbb{Q}) \rvert \leq \aleph_0 + 2^{\aleph_0} = 2^{\aleph_0}$ (@prop:crd-max).

Với mỗi số thực $r$, đặt $L_r = \{q \in \mathbb{Q} : q < r\}$ và $U_r = \mathbb{Q} \setminus L_r$. Đây là một lát cắt. Nếu $r < s$, có một số hữu tỉ nằm giữa hai số này, nên số ấy thuộc $L_s$ và không thuộc $L_r$. Vậy $r \mapsto (L_r, U_r)$ là đơn ánh, và có ít nhất $\lvert \mathbb{R} \rvert = 2^{\aleph_0}$ lát cắt (@prop:crd-continuum). Vậy $\lvert S_1(\mathbb{Q}) \rvert = 2^{\aleph_0}$.
:::

::: solution exr:mtyp-closed-set
Theo @prop:mtyp-cuts, $0^+$ là kiểu duy nhất chứa $\Sigma_0$. Vậy $\{0^+\} = [\Sigma_0]$, và tập này là đóng theo phần 4 của @thm:mtyp-space. Tập này không mở: @ex:mtyp-space-examples chỉ ra rằng mỗi $[\varphi]$ với $\varphi \in 0^+$ chứa kiểu trên $\mathbb{Q}$ của một số hữu tỉ, và kiểu ấy khác $0^+$.

Mỗi kiểu được thực hiện $\operatorname{tp}(q/\mathbb{Q})$ được cô lập bởi $x = q$. Vậy tập $D$ các kiểu được thực hiện là một hợp của các tập mở, nên là mở. Cho $O \neq \emptyset$ là một tập mở. Tập $O$ chứa một tập cơ sở không rỗng $[\varphi]$ nào đó. Một kiểu $p \in [\varphi]$ là một kiểu bộ phận, nên $\varphi$ có một nghiệm $q \in \mathbb{Q}$. Khi đó $\operatorname{tp}(q/\mathbb{Q}) \in [\varphi] \subseteq O$. Vậy $O$ giao với $D$, và $D$ trù mật.
:::

::: solution exr:mtyp-one-point
Ta dùng lời giải của câu hỏi thứ nhất trong @chk:mtyp-space: $[\varphi] \subseteq [\psi]$ khi và chỉ khi $\mathfrak{M}_A \models \forall x \, (\varphi \to \psi)$.

Giả sử $[\varphi] = \{p\}$, và cho $\psi$ là một công thức. Nếu $\psi \in p$, thì $[\varphi] \subseteq [\psi]$, nên $\forall x \, (\varphi \to \psi)$ đúng. Nếu $\psi \notin p$, thì $\neg \psi \in p$, và tương tự, $\forall x \, (\varphi \to \neg \psi)$ đúng.

Ngược lại, cho $p, q \in [\varphi]$ và cho $\psi$ là một công thức. Nếu $\forall x \, (\varphi \to \psi)$ đúng, thì $[\varphi] \subseteq [\psi]$, nên $\psi \in p$ và $\psi \in q$. Trong trường hợp còn lại, $\forall x \, (\varphi \to \neg \psi)$ đúng, và $\neg \psi$ thuộc cả hai kiểu. Vậy $p$ và $q$ chứa cùng các công thức, và $p = q$. Vì $[\varphi] \neq \emptyset$, tập $[\varphi]$ có đúng một điểm.
:::

::: solution exr:mtyp-constants
Cho $A \subseteq M$ với $\lvert A \rvert < \kappa$, và cho $p$ là một kiểu đầy đủ trên $A$ trong $\mathfrak{M}_B$. Các công thức của $p$ là các $\mathcal{L}(B)$-công thức với tham số từ $A$, tức là các $\mathcal{L}$-công thức với tham số từ $A \cup B$. Mỗi phần hữu hạn đều có nghiệm trong $M$, và $p$ là đầy đủ trên $A \cup B$. Vậy $p \in S_1(A \cup B)$ trong $\mathfrak{M}$. Theo @prop:crd-max, $\lvert A \cup B \rvert < \kappa$, vì $\kappa$ vô hạn. Vậy $\mathfrak{M}$ thực hiện $p$.

Cấu trúc $(\mathbb{Q}, <)_{\mathbb{Q}}$ có $\aleph_0$ phần tử. Trên $A = \emptyset$, cấu trúc này có kiểu $+\infty$ của @ex:mtyp-dlo-types, kiểu nói rằng $q < x$ với mỗi hằng $q$. Không số hữu tỉ nào thực hiện kiểu này, nên cấu trúc không bão hòa.
:::

::: solution exr:mtyp-vector-space
Theo @ex:mtyp-sets-spaces, các kiểu trên $A$ là các kiểu của các phần tử của $\langle A \rangle$, được thực hiện, và kiểu $q_A$, được thực hiện khi và chỉ khi $\langle A \rangle \neq V$. Vậy $V$ là bão hòa khi và chỉ khi $\langle A \rangle \neq V$ với mỗi $A \subseteq V$ thỏa mãn $\lvert A \rvert < \lvert V \rvert$.

Giả sử $\dim V = \lvert V \rvert$, và cho $\lvert A \rvert < \lvert V \rvert$. Bao tuyến tính $\langle A \rangle$ có một cơ sở là tập con của $A$, nên $\dim \langle A \rangle \leq \lvert A \rvert < \dim V$, và $\langle A \rangle \neq V$. Vậy $V$ bão hòa. Giả sử $\dim V < \lvert V \rvert$. Một cơ sở $A$ của $V$ thỏa mãn $\lvert A \rvert < \lvert V \rvert$ và $\langle A \rangle = V$, nên $V$ bỏ qua $q_A$ và không bão hòa.

Nếu $K$ hữu hạn và $V$ vô hạn, thì $\dim V$ vô hạn, vì một không gian có số chiều hữu hạn $d$ có $\lvert K \rvert^d$ phần tử. Vậy $\lvert V \rvert = \max(\lvert K \rvert, \dim V) = \dim V$, và $V$ bão hòa.
:::

::: solution exr:mtyp-ordered-field
Đặt $\Sigma(x) = \{0 < x\} \cup \{\underline{n} \cdot x < 1 : n \geq 1\}$, một tập công thức không có tham số. Một phần hữu hạn chỉ nhắc tới các số $n \leq N$ với một $N \geq 1$ nào đó. Phần tử $c = 1/(2N)$ thỏa mãn phần ấy, vì $0 < c$ và $n c \leq \frac{1}{2} < 1$. Vậy $\Sigma$ là một kiểu bộ phận trên $\emptyset$, và theo phần 2 của @lem:mtyp-one-variable, có một $\varepsilon$ thực hiện $\Sigma$. Khi đó $n \varepsilon < 1$, nên $\varepsilon < 1/n$ với mỗi $n \geq 1$.
:::

::: solution exr:mtyp-restriction
*Ánh xạ $\pi$ được xác định.* Mỗi phần hữu hạn của $\pi(p)$ là một phần hữu hạn của $p$, nên có nghiệm, và $n$ tọa độ đầu tiên của một nghiệm là một nghiệm của phần ấy. Với một công thức $\varphi(x_1, \dots, x_n)$, một trong hai công thức $\varphi, \neg \varphi$ thuộc $p$, nên thuộc $\pi(p)$. Vậy $\pi(p) \in S_n(A)$.

*Liên tục.* Với một công thức $\varphi(x_1, \dots, x_n)$, ta có $\pi^{-1}([\varphi]) = \{p : \varphi \in p\}$, tập cơ sở của $\varphi$ trong $S_{n+1}(A)$.

*Ảnh của một tập cơ sở.* Cho $\varphi(x_1, \dots, x_{n+1})$ là một công thức. Nếu $\varphi \in p$, thì $\exists x_{n+1} \, \varphi \in p$, vì $\varphi \wedge \neg \exists x_{n+1} \, \varphi$ không có nghiệm. Vậy $\pi(p) \in [\exists x_{n+1} \, \varphi]$. Ngược lại, cho $r \in S_n(A)$ là một kiểu chứa $\exists x_{n+1} \, \varphi$. Tập $r \cup \{\varphi\}$ là một kiểu bộ phận theo $n + 1$ biến. Thật vậy, mỗi phần hữu hạn là hệ quả của $\{\psi, \varphi\}$ với một $\psi \in r$ nào đó. Công thức $\psi \wedge \exists x_{n+1} \, \varphi$ thuộc $r$, nên có một nghiệm $b$, và có một $c$ thỏa mãn $\varphi(b, c)$. Khi đó $(b, c)$ là một nghiệm của phần hữu hạn này. Có một kiểu đầy đủ $q \supseteq r \cup \{\varphi\}$, như đã chỉ ra ngay sau @prop:mtyp-realize. Khi đó $\pi(q) \supseteq r$, và hai kiểu đầy đủ mà kiểu này chứa kiểu kia thì bằng nhau: một công thức thuộc $\pi(q) \setminus r$ sẽ có phủ định thuộc $r \subseteq \pi(q)$. Vậy $r = \pi(q)$ với $q \in [\varphi]$.

*Toàn ánh và mở.* Khi $\varphi$ là công thức $x_{n+1} = x_{n+1}$, ảnh của $S_{n+1}(A)$ là $[\exists x_{n+1} \, \varphi] = S_n(A)$. Mỗi tập mở là một hợp của các tập cơ sở, và $\pi$ đưa tập mở ấy tới hợp của các ảnh của những tập cơ sở này, mà các ảnh ấy cũng là các tập cơ sở.
:::

::: solution exr:mtyp-algebraic-numbers
*Thuần nhất.* Trường $\overline{\mathbb{Q}}$ là đếm được (Mục 7.8), nên ta phải mở rộng các ánh xạ sơ cấp bộ phận $f$ có miền xác định hữu hạn $A = \{a_1, \dots, a_m\}$. Với $g \in \mathbb{Q}[y_1, \dots, y_m]$, công thức $g(a) = 0$ trở thành một công thức không có tham số sau khi ta nhân với một mẫu số chung, nên $g(a) = 0$ khi và chỉ khi $g(f(a)) = 0$. Vậy $g(a) \mapsto g(f(a))$ là một đẳng cấu vành được xác định tốt từ $\mathbb{Q}[a]$ lên $\mathbb{Q}[f(a)]$. Đẳng cấu này mở rộng được thành một đẳng cấu giữa các trường các thương $\mathbb{Q}(a) \to \mathbb{Q}(f(a))$ (@thm:idom-fraction-field). Theo @thm:aclo-uniqueness, với $L = C = \overline{\mathbb{Q}}$, đẳng cấu ấy mở rộng được thành một đồng cấu $\tau \colon \overline{\mathbb{Q}} \to \overline{\mathbb{Q}}$, và $\tau$ là một đẳng cấu, vì $\overline{\mathbb{Q}}$ đại số trên $\mathbb{Q}(f(a))$. Với $b \in \overline{\mathbb{Q}}$, đặt $c = \tau(b)$. Ánh xạ $f \cup \{(b, c)\}$ là một hạn chế của tự đẳng cấu $\tau$, nên là sơ cấp bộ phận.

*Không bão hòa.* Đây là trường hợp $B = \emptyset$ của @prop:mtyp-acf-saturated. Ta cũng có thể chứng minh trực tiếp: tập $\{g(x) \neq 0 : g \in \mathbb{Z}[x], g \neq 0\}$ là một kiểu bộ phận trên $\emptyset$, vì một số hữu hạn đa thức $g \neq 0$ chỉ có tất cả hữu hạn nghiệm. Mỗi phần tử của $\overline{\mathbb{Q}}$ là đại số, nên không phần tử nào thực hiện kiểu này.
:::

::: solution exr:mtyp-dense-aleph-one
Cho $A \subseteq M$ là một tập đếm được. Tập $\{a < x : a \in A\}$ là một kiểu bộ phận trên $A$: mỗi phần hữu hạn có một nghiệm nằm trên tham số lớn nhất của phần ấy, vì $M$ không có phần tử cuối cùng. Theo phần 2 của @lem:mtyp-one-variable với $\kappa = \aleph_1$, có một phần tử thực hiện kiểu này, và phần tử ấy là một cận trên của $A$.

Cho $A, B$ là hai tập đếm được thỏa mãn $a < b$ với mọi $a \in A$ và $b \in B$. Nếu $B = \emptyset$, ta dùng phần thứ nhất. Nếu $A = \emptyset$, ta dùng phần thứ nhất cho thứ tự ngược. Trong trường hợp còn lại, đặt $\Sigma = \{a < x : a \in A\} \cup \{x < b : b \in B\}$. Một phần hữu hạn có một cận dưới lớn nhất $a_0$ và một cận trên nhỏ nhất $b_0$, với $a_0 < b_0$. Tính trù mật cho ta một phần tử nằm giữa hai cận này, và phần tử ấy là một nghiệm của phần hữu hạn; nếu thiếu một loại cận, ta dùng giả thiết rằng thứ tự không có điểm đầu mút. Vậy $\Sigma$ là một kiểu bộ phận trên tập đếm được $A \cup B$, và có một phần tử thực hiện $\Sigma$.
:::

::: solution exr:mtyp-definable-size
Đặt $\lambda = \lvert M \rvert$. Theo @prop:crd-max, $\lvert X \rvert \leq \lvert M^n \rvert = \lambda$. Giả sử $\lvert X \rvert < \lambda$, và cho $X$ được định nghĩa bởi $\varphi(x, e)$ với một bộ $e$ trong $M$. Đặt
$$ \Sigma(x) = \{\varphi(x, e)\} \cup \{x \neq a : a \in X\} , $$
trong đó $x \neq a$ là cách viết tắt của $x_1 \neq a_1 \vee \dots \vee x_n \neq a_n$. Một phần hữu hạn chỉ loại bỏ hữu hạn điểm của tập vô hạn $X$, nên có nghiệm. Các tham số là $e$ và các tọa độ của các phần tử của $X$. Vì $X$ vô hạn, các tham số này lập thành một tập có cỡ không vượt quá $\lvert X \rvert < \lambda$. Mô hình là bão hòa, tức là $\lambda$-bão hòa, và phần 2 của @lem:mtyp-one-variable cho ta một bộ $c$ thực hiện $\Sigma$. Khi đó $c \in X$ và $c \neq a$ với mỗi $a \in X$, mâu thuẫn.
:::

::: solution exr:mtyp-prime-cones
Với $p \in S_n(R)$, đặt $P_p = \{f \in R[x] : (f(x) \geq 0) \in p\}$.

*Tập $P_p$ là một nón nguyên tố.* Cho $b$ thực hiện $p$ trong một mở rộng sơ cấp $S$ của $R$. Khi đó $P_p = \{f : f(b) \geq 0\}$. Thứ tự của $S$ cho ta $P_p + P_p \subseteq P_p$, $P_p P_p \subseteq P_p$, $P_p \cup (-P_p) = R[x]$, $f^2 \in P_p$ và $-1 \notin P_p$. Tập $P_p \cap (-P_p) = \{f : f(b) = 0\}$ là hạt nhân của đồng cấu $f \mapsto f(b)$ vào trường $S$, nên là một iđêan nguyên tố. Với $c \in R$, câu $c \geq 0$ thuộc $p$ khi và chỉ khi câu ấy đúng trong $R$, nên $P_p \cap R = R_{\geq 0}$.

*Đơn ánh.* Một công thức nguyên tử trên $R$ theo $x$ nói rằng $f(x) = 0$ hoặc $f(x) > 0$ với một $f \in R[x]$ nào đó, sau khi ta chuyển mọi hạng tử về một vế. Ở đây $f(x) = 0$ thuộc $p$ khi và chỉ khi $f \in P_p \cap (-P_p)$, và $f(x) > 0$ thuộc $p$ khi và chỉ khi $f \notin -P_p$. Theo @thm:rcfm-tarski, mỗi công thức trên $R$ tương đương trong $R$ với một công thức không có lượng từ trên $R$. Vậy $P_p$ quyết định mỗi công thức có thuộc $p$ hay không, và $P_p = P_q$ kéo theo $p = q$.

*Toàn ánh.* Cho $P$ là một nón nguyên tố thỏa mãn $P \cap R = R_{\geq 0}$, và đặt $\mathfrak{p} = P \cap (-P)$. Trong miền nguyên $D = R[x]/\mathfrak{p}$, quy ước $\bar{f} \geq 0$ có nghĩa là $f \in P$. Quy ước này không phụ thuộc vào cách chọn $f$: nếu $f \in P$ và $g - f \in \mathfrak{p} \subseteq P$, thì $g \in P + P \subseteq P$. Tập các phần tử dương, tức là các phần tử $\bar{f} \neq 0$ với $f \in P$, đóng đối với phép nhân $\cdot$, vì $\mathfrak{p}$ là nguyên tố. Tập này cũng đóng đối với phép cộng $+$: nếu $f, g \in P$ và $f + g \in \mathfrak{p}$, thì $-f = g - (f + g) \in P$, nên $f \in \mathfrak{p}$. Mỗi $\bar{f}$ là dương, bằng $0$ hoặc là âm, và đúng một trong ba khả năng xảy ra. Vậy $D$ là một miền nguyên sắp thứ tự. Trên trường các thương $F$ (@thm:idom-fraction-field), quy ước $u / v > 0$ có nghĩa là $u v > 0$. Như trong @ex:rcfm-infinite, quy ước này không phụ thuộc vào $u$ và $v$, và cho ta một thứ tự trên $F$. Với $c \in R$, từ $c \in \mathfrak{p}$ suy ra $c \geq 0$ và $-c \geq 0$, nên $c = 0$. Vậy $R$ là một trường con của $F$, và thứ tự của $R$ là hạn chế của thứ tự của $F$, vì $P \cap R = R_{\geq 0}$.

Gọi $S$ là một bao đóng thực của $F$ (@thm:rcfm-real-closure). Khi đó $R \subseteq S$ là hai trường đóng thực, nên $R \preccurlyeq S$ theo phần 2 của @cor:rcfm-decidable. Đặt $b = (\bar{x}_1, \dots, \bar{x}_n) \in S^n$ và $p = \operatorname{tp}(b/R)$, một kiểu thuộc $S_n(R)$ theo @rem:mtyp-extension-types. Khi đó $f(b) = \bar{f}$, nên $f(b) \geq 0$ khi và chỉ khi $f \in P$. Vậy $P_p = P$.
:::

::: solution exr:mtyp-svenonius
1. Giả sử định lý sai. Gọi $\Phi$ là tập mọi $\mathcal{L}$-công thức theo $x = (x_1, \dots, x_k)$, và đặt $\Gamma = T' \cup \{\neg \forall x \, (R(x) \leftrightarrow \varphi(x)) : \varphi \in \Phi\}$. Một phần hữu hạn của $\Gamma$ chỉ nhắc tới hữu hạn công thức $\varphi_1, \dots, \varphi_m$. Vì định lý sai với các công thức này, có một mô hình của $T'$ trong đó không $\varphi_i$ nào định nghĩa $R$, và đó là một mô hình của phần hữu hạn này. Theo tính compact, $\Gamma$ có một mô hình $\mathfrak{M}'$. Lý thuyết $T''$ của $\mathfrak{M}'$ là đầy đủ và chứa $T'$, nên mỗi mô hình của $T''$ có tính chất nêu trong giả thiết. Trong mọi mô hình của $T''$, không $\mathcal{L}$-công thức nào định nghĩa $R$.

2. Cho $\mathfrak{N}'$ là một $\mathcal{L}'$-cấu trúc $\kappa$-bão hòa, $A \subseteq N$ với $\lvert A \rvert < \kappa$, và $p$ là một kiểu đầy đủ trên $A$ trong thu hẹp $\mathfrak{N}$. Các công thức của $p$ là các $\mathcal{L}'(A)$-công thức, và mỗi phần hữu hạn đều có nghiệm. Vậy $p$ là một kiểu bộ phận trong $\mathfrak{N}'$, và theo phần 2 của @lem:mtyp-one-variable, có một phần tử thực hiện $p$. Vậy $\mathfrak{N}$ là $\kappa$-bão hòa.

3. Cho $\kappa \geq \lvert \mathcal{L}' \rvert$. Dựng $\mathfrak{U}' \succcurlyeq \mathfrak{M}'$ như trong chứng minh của @thm:mtyp-big-model, là hợp của một xích $(\mathfrak{M}'_\alpha)_{\alpha < \kappa^+}$ trong đó $\mathfrak{M}'_{\alpha + 1}$ là $\lvert M_\alpha \rvert^+$-bão hòa. Các thu hẹp về $\mathcal{L}$ lập thành một xích sơ cấp có hợp là $\mathfrak{U}'|_{\mathcal{L}}$, vì mỗi $\mathcal{L}$-công thức là một $\mathcal{L}'$-công thức. Theo bước 2, thu hẹp của $\mathfrak{M}'_{\alpha + 1}$ là $\lvert M_\alpha \rvert^+$-bão hòa. Chứng minh của tính chất 2 chỉ dùng những kết quả này, nên áp dụng được cho các thu hẹp. Vậy mỗi ánh xạ sơ cấp bộ phận của $\mathfrak{U}'|_{\mathcal{L}}$ có miền xác định với cỡ không vượt quá $\kappa$ mở rộng được thành một tự đẳng cấu của $\mathfrak{U}'|_{\mathcal{L}}$.

4. Giả sử không có $a, b \in U^k$ nào có cùng $\mathcal{L}$-kiểu trên $\emptyset$ và thỏa mãn $R(a)$ và $\neg R(b)$. Với mỗi $a$ thỏa mãn $R(a)$, tập $\operatorname{tp}_{\mathcal{L}}(a) \cup \{\neg R(x)\}$ không được thực hiện trong $\mathfrak{U}'$. Cấu trúc $\mathfrak{U}'$ này là $\kappa^+$-bão hòa, nên theo phần 2 của @lem:mtyp-one-variable, tập ấy không phải là một kiểu bộ phận. Vậy có một $\theta_a \in \operatorname{tp}_{\mathcal{L}}(a)$ thỏa mãn $\mathfrak{U}' \models \forall x \, (\theta_a \to R(x))$. Tập $\{R(x)\} \cup \{\neg \theta_a : \mathfrak{U}' \models R(a)\}$ cũng không được thực hiện: một bộ $c$ thực hiện tập này sẽ thỏa mãn $R(c)$ và $\neg \theta_c(c)$. Vậy tập này không phải là một kiểu bộ phận, và $\mathfrak{U}' \models \forall x \, (R(x) \to \theta_{a_1} \vee \dots \vee \theta_{a_m})$ với các $a_1, \dots, a_m$ nào đó. Khi đó $\theta_{a_1} \vee \dots \vee \theta_{a_m}$ định nghĩa $R$ trong $\mathfrak{U}' \models T''$, trái với bước 1.

Vậy có $a$ và $b$ như thế. Ánh xạ $a \mapsto b$ là sơ cấp bộ phận trong $\mathfrak{U}'|_{\mathcal{L}}$ và có miền xác định hữu hạn, nên theo bước 3, ánh xạ này mở rộng được thành một tự đẳng cấu $\sigma$ của $\mathfrak{U}'|_{\mathcal{L}}$. Theo giả thiết, $\sigma$ ánh xạ $R$ lên chính $R$, nên từ $R(a)$ suy ra $R(b)$, mâu thuẫn.
:::

::: solution exr:mtyp-lean
Theo tính compact, `p` có một mô hình `N`. Lý thuyết đầy đủ của `N` trong ngôn ngữ có thêm các hằng là một kiểu đầy đủ chứa `p`, và Mathlib cho ta một mô hình của `T` thực hiện kiểu này. Chứng minh đã được kiểm tra bằng Lean và Mathlib trên máy thử nghiệm của ta.

```lean
import Mathlib.ModelTheory.Types

open FirstOrder FirstOrder.Language

universe u v w

theorem F8.mtyp_realize {L : Language.{u, v}} (T : L.Theory) {α : Type w}
    (p : L[[α]].Theory) (hT : (L.lhomWithConstants α).onTheory T ⊆ p)
    (hp : p.IsFinitelySatisfiable) :
    ∃ q : T.CompleteType α, p ⊆ (q : L[[α]].Theory) ∧
      ∃ M : Theory.ModelType.{u, v, max u v w} T, q ∈ T.realizedTypes M α := by
  have hs : p.IsSatisfiable := Theory.isSatisfiable_iff_isFinitelySatisfiable.2 hp
  let N := hs.some
  let q : T.CompleteType α :=
    ⟨L[[α]].completeTheory N,
      fun φ hφ => Theory.realize_sentence_of_mem p (hT hφ),
      completeTheory.isMaximal _ N⟩
  exact ⟨q, fun φ hφ => Theory.realize_sentence_of_mem p hφ,
    Theory.exists_modelType_is_realized_in T q⟩
```
:::
