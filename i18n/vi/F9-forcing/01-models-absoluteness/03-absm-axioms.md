---
title: "Các tiên đề trong một lớp bắc cầu"
source: content/F9-forcing/01-models-absoluteness/03-absm-axioms.md
source_hash: "00955f2f"
translator: agent
reviewed_by: ""
---

Với một lớp bắc cầu, mỗi tiên đề trở thành một câu hỏi về việc những tập nào thuộc lớp đó. Mục này đưa ra danh sách các câu hỏi, và trả lời chúng cho các tập $H(\kappa)$.

## Tính bắc cầu cho ta điều gì

Một lớp $M$ là bắc cầu nếu $x \in M$ và $y \in x$ kéo theo $y \in M$ (@def:zrel-transitive cho các tập). Vậy “với mỗi $z \in x$” có cùng nghĩa trong $M$ và trong $\mathbf{V}$ khi $x \in M$. Theo nhận xét này, các phát biểu sau có cùng nghĩa trong một lớp bắc cầu $M$ như trong $\mathbf{V}$, với các phần tử $x, y, z$ của $M$:

- $x \subseteq y$, tức là $\forall z \in x\, (z \in y)$;
- $x = \emptyset$, tức là $\forall z \in x\, (z \ne z)$;
- $z = \{x, y\}$, và $y = \bigcup x$, và $y = x \cup \{x\}$.

Mục 1.4 chứng minh điều này cho mỗi công thức trong đó mọi lượng từ có dạng $\exists z \in x$ hoặc $\forall z \in x$. Chứng minh đó không dùng mục này.

::: proposition prop:absm-axiom-tests (Các phép thử cho các tiên đề)
Cho $M$ là một lớp bắc cầu khác rỗng.

1. Tiên đề ngoại diên và tiên đề chính quy đúng trong $M$.
2. Tiên đề tách đúng trong $M$ khi và chỉ khi, với mỗi công thức $\varphi(x, \bar{p})$ và mọi $A, \bar{p} \in M$, tập $\{x \in A : \varphi^M(x, \bar{p})\}$ thuộc $M$. Chỉ cần mỗi tập con của mỗi phần tử của $M$ thuộc $M$ là đủ.
3. Tiên đề cặp đúng trong $M$ khi và chỉ khi với mọi $a, b \in M$ có $c \in M$ với $a \in c$ và $b \in c$.
4. Tiên đề hợp đúng trong $M$ khi và chỉ khi với mỗi $A \in M$ có $u \in M$ với $\bigcup A \subseteq u$.
5. Tiên đề tập lũy thừa đúng trong $M$ khi và chỉ khi với mỗi $A \in M$ có $p \in M$ với $\mathcal{P}(A) \cap M \subseteq p$.
6. Tiên đề thay thế đúng trong $M$ khi và chỉ khi điều sau đúng với mỗi công thức $\psi(x, y, \bar{p})$ và mọi $A, \bar{p} \in M$. Nếu với mỗi $x \in A$ có đúng một $y \in M$ với $\psi^M(x, y, \bar{p})$, thì có một $B \in M$ chứa tất cả các $y$ này.
7. Nếu $\omega \in M$ thì tiên đề vô hạn đúng trong $M$. Nếu tiên đề vô hạn và tiên đề tách đúng trong $M$ thì $\omega \in M$.
8. Tiên đề chọn đúng trong $M$ khi và chỉ khi mỗi tập $A \in M$ gồm các tập khác rỗng có một hàm chọn $f \in M$.

Nếu tiên đề tách cũng đúng trong $M$ thì các tập trong phần 3 đến 5 có thể lấy chính xác: các điều kiện là $\{a, b\} \in M$, $\bigcup A \in M$ và $\mathcal{P}(A) \cap M \in M$.
:::

::: proof
*Phần 1.* Giả sử $x, y \in M$ có cùng các phần tử trong $M$. Mọi phần tử của $x$ và $y$ đều thuộc $M$, nên $x$ và $y$ có cùng các phần tử, và $x = y$. Với tiên đề chính quy, cho $x \in M$ khác rỗng. Tiên đề chính quy trong $\mathbf{V}$ cho $y \in x$ với $y \cap x = \emptyset$. Khi đó $y \in M$, và không $z \in M$ nào thuộc cả $y$ và $x$.

*Phần 2 đến 6.* Ta tương đối hóa từng tiên đề và rút gọn nó. Với phần 2, tiên đề đã tương đối hóa đòi hỏi một $b \in M$ sao cho với mọi $x \in M$ ta có: $x \in b$ khi và chỉ khi $x \in A$ và $\varphi^M(x, \bar{p})$. Vì $b \subseteq M$ và $A \subseteq M$, tập $b$ là $\{x \in A : \varphi^M(x, \bar{p})\}$. Phần 3 không có lượng từ nào ngoài các lượng từ chạy trên $M$. Với phần 4, tiên đề đã tương đối hóa đòi hỏi một $u \in M$ sao cho: với mọi $y, x \in M$, nếu $x \in y \in A$ thì $x \in u$. Vì $M$ bắc cầu, “$x, y \in M$” suy ra từ $x \in y \in A$. Với phần 5, tiên đề đòi hỏi một $p \in M$ chứa mỗi $x \in M$ với $x \subseteq A$. Phần 6 chính là tiên đề đã tương đối hóa.

*Phần 7.* Mỗi $n \in \omega$ thuộc $M$ nếu $\omega \in M$. Phát biểu “$I$ là tập quy nạp” nói rằng một $e \in I$ nào đó là rỗng và với mỗi $x \in I$ có một $y \in I$ bằng $x \cup \{x\}$. Vậy nó có cùng nghĩa trong $M$ và trong $\mathbf{V}$, và $\omega$ là tập quy nạp trong $M$. Ngược lại, cho $I \in M$ là tập quy nạp trong $M$. Khi đó $I$ là tập quy nạp, và $\omega \subseteq I$. Các số tự nhiên là các tập bắc cầu được $\in$ sắp thứ tự tuyến tính và có thêm tính chất sau. Mỗi phần tử khác rỗng, và cả chính tập đó nếu nó khác rỗng, là một số kế tiếp. Mọi lượng từ trong phát biểu này chạy trên các phần tử của tập hoặc trên các phần tử của những phần tử này. Vậy tiên đề tách trong $M$, áp dụng cho tập $I$, cho $\omega \in M$.

*Phần 8.* Câu “$f$ là một hàm chọn cho $A$” là một phát biểu về các cặp trong $f$, các tọa độ của chúng và các phần tử của $A$. Nếu $f$ và $A$ thuộc $M$ thì tất cả chúng cũng vậy, nên phát biểu này có cùng nghĩa trong $M$.

Câu cuối của mệnh đề suy ra từ phần 2: tập $\{a, b\}$ được cắt ra từ $c$, tập $\bigcup A$ từ $u$, và tập $\mathcal{P}(A) \cap M$ từ $p$.
:::

Chứng minh dùng tiên đề chính quy trong $\mathbf{V}$ hai lần. Phần 1 dùng nó cho chính tiên đề này. Trong phần 7, nó biến một thứ tự tuyến tính theo $\in$ thành một thứ tự tốt. Với tiên đề tập lũy thừa, lớp $M$ chỉ cần các tập con của $A$ *mà $M$ có*.

::: example ex:absm-v4-tests (Các tiên đề trong $V_4$)
Tập $V_4$ có 16 phần tử, là các tập con của $V_3$, và nó bắc cầu.

- Tiên đề tách đúng: một tập con của một tập con của $V_3$ là một tập con của $V_3$.
- Tiên đề cặp sai. Nếu $a \in c \in V_4$ thì $a \in V_3$. Vậy với $a = V_3$, không $c \in V_4$ nào chứa $a$.
- Tiên đề hợp đúng: với $A \in V_4$ ta có $\bigcup A \subseteq V_2$, và $u = V_2$ thuộc $V_4$.
- Tiên đề tập lũy thừa sai: cả 16 tập con của $A = V_3$ đều thuộc $V_4$, và không phần tử nào của $V_4$ có 16 phần tử.
- Tiên đề thay thế sai. Đặt $A = 1 = \{0\}$ và đặt $\psi(x, y)$ là $y = p$, với tham số $p = V_3$. Tập $B$ phải chứa $V_3$ như một phần tử, và không phần tử nào của $V_4$ làm được điều đó.
- Tiên đề vô hạn sai.
- Tiên đề chọn sai. Tập $A = \{\{1\}\}$ thuộc $V_4$, và hàm chọn của nó là $\{(\{1\}, 1)\}$. Cặp $(\{1\}, 1)$ có hạng 4, nên ngay cả cặp này cũng không thuộc $V_4$.

Một dạng khác của tiên đề chọn đòi hỏi một tập giao với mỗi thành viên của một họ các tập khác rỗng rời nhau tại đúng một phần tử. Dạng này đúng trong $V_4$, vì có thể tìm được một tập như vậy bên trong $\bigcup A$. Chứng minh rằng hai dạng tương đương cần các cặp có thứ tự, và $V_4$ có quá ít cặp như vậy.
:::

@fig:absm-axiom-table gom các câu trả lời cho năm tập. Các cột của $V_\omega$, $V_{\omega + \omega}$ và $V_\kappa$ có trong F3: @thm:zfc-hf-model, @prop:cum-zermelo-model và @thm:cum-inaccessible-model. Cột của $H(\omega_1)$ là chủ đề tiếp theo.

::: figure fig:absm-axiom-table {fig=f9-absm-axiom-table width=0.95}
Các tiên đề của ZFC trong năm tập bắc cầu. Một hình tròn đặc nghĩa là tiên đề đúng trong tập đó, và một hình vuông rỗng nghĩa là tiên đề sai. Trong cột cuối, $\kappa$ là một bản số không đạt tới được.
:::

## Các tập được dựng từ ít hơn $\kappa$ tập

Các tầng $V_\alpha$ giới hạn hạng của một tập. Ta cũng có thể giới hạn số tập cần để dựng nó: bao đóng bắc cầu $\operatorname{TC}(x)$ là tập gồm các phần tử của $x$, các phần tử của chúng, và cứ thế (@def:cum-transitive-closure).

::: definition def:absm-h-kappa (Bản số di truyền)
**Bản số di truyền** của một tập $x$ là bản số $|{\operatorname{TC}(x)}|$. Với một bản số vô hạn $\kappa$, đặt
$$ H(\kappa) = \{x : |{\operatorname{TC}(x)}| < \kappa\} . $$ {#eq:absm-h-kappa}
Các phần tử của $H(\omega_1)$ là các tập *đếm được di truyền*.
:::

Ví dụ, $\operatorname{TC}(\{\omega_1\}) = \{\omega_1\} \cup \omega_1$. Vậy tập $\{\omega_1\}$ có một phần tử, và bản số di truyền của nó là $\aleph_1$. Tập này không thuộc $H(\omega_1)$. Mỗi tập con của $\omega$ thuộc $H(\omega_1)$, và mỗi số thứ tự đếm được cũng vậy. Với $\kappa = \omega$ ta không được gì mới: $H(\omega) = V_\omega$ (@exr:absm-h-omega).

::: lemma lem:absm-h-kappa (Các tính chất của $H(\kappa)$)
Cho $\kappa$ là một bản số vô hạn.

1. Ta có $H(\kappa) \subseteq V_\kappa$. Nói riêng, $H(\kappa)$ là một tập.
2. Tập $H(\kappa)$ bắc cầu, nó chứa mỗi tập con của mỗi phần tử của nó, và $H(\kappa) \cap \mathbf{Ord} = \kappa$.
3. Nếu $\kappa$ chính quy thì $x \in H(\kappa)$ khi và chỉ khi $x \subseteq H(\kappa)$ và $|x| < \kappa$.
:::

::: proof
*Phần 1.* Trước hết ta chỉ ra rằng với mỗi tập $x$ và mỗi $\beta < \operatorname{rank}(x)$, có một $y \in \operatorname{TC}(x)$ có hạng $\beta$. Ta dùng quy nạp theo $\in$ (@thm:cum-epsilon-induction). Cho $\beta < \operatorname{rank}(x) = \sup\{\operatorname{rank}(y) + 1 : y \in x\}$. Có một $y \in x$ với $\beta \le \operatorname{rank}(y)$. Nếu $\beta = \operatorname{rank}(y)$ thì $y$ là tập ta cần. Nếu $\beta < \operatorname{rank}(y)$ thì giả thiết quy nạp cho tập đó trong $\operatorname{TC}(y) \subseteq \operatorname{TC}(x)$. Vậy hạng là một ánh xạ từ một tập con của $\operatorname{TC}(x)$ lên số thứ tự $\operatorname{rank}(x)$, và $|\operatorname{rank}(x)| \le |{\operatorname{TC}(x)}|$. Nếu $x \in H(\kappa)$ thì $|\operatorname{rank}(x)| < \kappa$, nên $\operatorname{rank}(x) < \kappa$ và $x \in V_\kappa$.

*Phần 2.* Nếu $y \in x$ hoặc $y \subseteq x$ thì $\operatorname{TC}(y) \subseteq \operatorname{TC}(x)$. Điều này cho hai khẳng định đầu. Với một số thứ tự, $\operatorname{TC}(\alpha) = \alpha$, và $|\alpha| < \kappa$ khi và chỉ khi $\alpha < \kappa$.

*Phần 3.* Nếu $x \in H(\kappa)$ thì $x \subseteq H(\kappa)$ theo phần 2, và $|x| \le |{\operatorname{TC}(x)}| < \kappa$. Ngược lại, cho $x \subseteq H(\kappa)$ với $|x| < \kappa$. Ta có $\operatorname{TC}(x) = x \cup \bigcup_{y \in x} \operatorname{TC}(y)$. Các bản số $|{\operatorname{TC}(y)}|$ với $y \in x$ đều nhỏ hơn $\kappa$, và có ít hơn $\kappa$ bản số như vậy. Vì $\kappa$ chính quy, chúng bị chặn bởi một bản số $\mu < \kappa$ nào đó (@lem:cof-bounded); với $\kappa = \omega$, hãy lấy một số tự nhiên. Khi đó $|{\operatorname{TC}(x)}| \le |x| + |x| \cdot \mu < \kappa$, theo @thm:crd-union-bound.
:::

::: theorem thm:absm-h-kappa (Mô hình $H(\kappa)$)
Cho $\kappa$ là một bản số chính quy không đếm được. Khi đó mọi tiên đề của ZFC, trừ tiên đề tập lũy thừa, đều đúng trong $H(\kappa)$.
:::

::: proof
Viết $H$ thay cho $H(\kappa)$. Đây là một tập bắc cầu khác rỗng, nên ta có thể dùng @prop:absm-axiom-tests, cùng với @lem:absm-h-kappa.

*Ngoại diên và chính quy* là phần 1 của mệnh đề. *Tách:* tiên đề đúng vì $H$ chứa mỗi tập con của mỗi phần tử của nó. *Cặp:* với $a, b \in H$, tập $\{a, b\}$ là một tập con của $H$ có không quá hai phần tử, nên nó thuộc $H$. *Hợp:* nếu $A \in H$ thì $\operatorname{TC}(\bigcup A) \subseteq \operatorname{TC}(A)$, nên $\bigcup A \in H$. *Vô hạn:* tập $\operatorname{TC}(\omega) = \omega$ đếm được, và $\kappa$ không đếm được, nên $\omega \in H$.

*Thay thế.* Cho $A \in H$, và giả sử $\psi^H$ định nghĩa một hàm gửi mỗi $x \in A$ tới một tập $F(x) \in H$. Theo tiên đề thay thế trong $\mathbf{V}$, tập $B = \{F(x) : x \in A\}$ tồn tại. Đây là một tập con của $H$, và $|B| \le |A| < \kappa$. Theo phần 3 của bổ đề, $B \in H$.

*Chọn.* Cho $A \in H$ là một tập gồm các tập khác rỗng. Theo tiên đề chọn trong $\mathbf{V}$, có một hàm chọn $f$ cho $A$. Đây là một tập các cặp $(X, f(X))$ với $X \in A$ và $f(X) \in X$. Cả hai tọa độ thuộc $H$, nên mỗi cặp thuộc $H$ theo bước cho tiên đề cặp, dùng hai lần. Hơn nữa $|f| = |A| < \kappa$. Vậy $f \in H$.
:::

Chứng minh dùng phần 3 của bổ đề, và do đó dùng tính chính quy của $\kappa$, cho các tiên đề cặp, thay thế và chọn. Chỉ tiên đề thay thế thực sự cần tính chất này, như ví dụ tiếp theo cho thấy. Vì $H(\kappa)$ là một tập, ZFC chứng minh câu duy nhất “$(H(\kappa), \in)$ là một mô hình của ZFC không có tiên đề tập lũy thừa”.

::: example ex:absm-h-singular (Một bản số kỳ dị)
Cho $\kappa = \aleph_\omega$, một bản số có độ đồng cuối $\omega$. Phần 1 và 2 của bổ đề vẫn đúng. Tập $\{\omega_n : n \in \omega\}$ là một tập con đếm được của $H(\aleph_\omega)$. Bao đóng bắc cầu của nó chứa mỗi $\omega_n$ như một tập con, nên có lực lượng $\aleph_\omega$, và tập này không thuộc $H(\aleph_\omega)$. Nhưng hàm $n \mapsto \omega_n$ có thể được định nghĩa trong $H(\aleph_\omega)$. Lý do là mô hình này chứa mỗi song ánh giữa các số thứ tự nhỏ hơn $\aleph_\omega$, nên có các bản số đúng. Vậy tiên đề thay thế sai trong $H(\aleph_\omega)$. Các tiên đề khác, có thể trừ tiên đề tập lũy thừa, đều đúng. Với tiên đề cặp và tiên đề chọn, hãy đếm các phần tử của $\operatorname{TC}(\{a, b\})$ và của $\operatorname{TC}(f)$.
:::

## Khi nào tiên đề tập lũy thừa đúng

Trong $H(\omega_1)$ tiên đề tập lũy thừa sai. Mỗi tập con của $\omega$ đếm được di truyền, nên $\mathcal{P}(\omega) \subseteq H(\omega_1)$. Một tập $p \in H(\omega_1)$ với $\mathcal{P}(\omega) \subseteq p$ sẽ đếm được, còn $\mathcal{P}(\omega)$ thì không.

::: proposition prop:absm-h-kappa-power (Tập lũy thừa trong $H(\kappa)$)
Cho $\kappa$ là một bản số chính quy không đếm được. Tiên đề tập lũy thừa đúng trong $H(\kappa)$ khi và chỉ khi $\kappa$ không đạt tới được. Trong trường hợp này $H(\kappa) = V_\kappa$. Vậy $H(\kappa)$ là một mô hình của ZFC khi và chỉ khi $\kappa$ không đạt tới được.
:::

::: proof
Giả sử tiên đề này đúng trong $H(\kappa)$, và cho $\mu < \kappa$ là một bản số. Khi đó $\mu \in H(\kappa)$, và mọi tập con của $\mu$ thuộc $H(\kappa)$. Vậy có $p \in H(\kappa)$ với $\mathcal{P}(\mu) \subseteq p$, và $2^\mu \le |p| < \kappa$. Vậy $\kappa$ là một bản số giới hạn mạnh, và nó không đạt tới được (@def:cum-inaccessible).

Ngược lại, giả sử $\kappa$ không đạt tới được, và cho $A \in H(\kappa)$. Mỗi tập con của $A$ thuộc $H(\kappa)$, và có $2^{|A|} < \kappa$ tập con như vậy. Vậy $\mathcal{P}(A) \in H(\kappa)$ theo phần 3 của @lem:absm-h-kappa.

Còn phải chỉ ra rằng $V_\kappa \subseteq H(\kappa)$ với một $\kappa$ không đạt tới được. Nếu $x \in V_\kappa$ thì $x \in V_\alpha$ với một $\alpha < \kappa$ nào đó, và $\operatorname{TC}(x) \subseteq V_\alpha$, vì $V_\alpha$ bắc cầu. Trong F3, ngay trước @thm:cum-inaccessible-model, ta đã thấy rằng $|V_\alpha| < \kappa$. Vậy $x \in H(\kappa)$.
:::

Với $\kappa$ kỳ dị, câu cuối của mệnh đề có thể sai. Giả sử một tầng $V_\alpha$ nào đó là một mô hình của ZFC. Khi đó $\alpha$ nhỏ nhất như vậy là một bản số $\kappa$ có độ đồng cuối $\omega$ (@exr:absm-least-model). Hơn nữa $H(\kappa) = V_\kappa$, vì $|V_\beta| < \kappa$ với mỗi $\beta < \kappa$.

::: check chk:absm-axioms
1. Cho $M = \{0, 1, 2, \dots\} = \omega$. Những tiên đề nào trong các tiên đề cặp, hợp và tách đúng trong $M$?
2. Tập $\mathbb{R}$ có thuộc $H(\omega_1)$ không? Mỗi số thực, xem như một lát cắt các số hữu tỉ, có thuộc $H(\omega_1)$ không?
3. Tiên đề nào đúng trong $H(\omega_1)$ và sai trong $V_{\omega + \omega}$? Hãy nêu một tập cho thấy điều đó.
:::
