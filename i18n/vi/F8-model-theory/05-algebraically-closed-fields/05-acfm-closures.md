---
title: "Một tập xác định những gì"
source: content/F8-model-theory/05-algebraically-closed-fields/05-acfm-closures.md
source_hash: "b99c25cb"
translator: agent
reviewed_by: ""
---

Chương 1 đã định nghĩa bao đóng định nghĩa được $\operatorname{dcl}(A)$ và bao đóng đại số $\operatorname{acl}(A)$ của một tập $A$ trong một cấu trúc (@def:mstr-closure), và @ex:mstr-closure-field đã hứa sẽ tính $\operatorname{acl}(A)$ trong các trường đóng đại số. Mục này tính cả hai bao đóng. Câu trả lời nằm trong lý thuyết trường: $\operatorname{acl}$ là bao đóng đại số theo nghĩa của các trường, còn $\operatorname{dcl}$ là trường sinh bởi $A$, thêm một số căn bậc $p$ khi đặc số là $p$.

Trong mục này $K$ là một trường đóng đại số, $A \subseteq K$, và $k$ là trường con của $K$ sinh bởi $A$. Mỗi phần tử của $k$ có dạng $u(a) / v(a)$ với các đa thức hệ số nguyên $u$ và $v$ và một bộ $a$ trong $A$ sao cho $v(a) \neq 0$. Phần tử ấy là $x$ duy nhất với $v(a) x = u(a)$, nên $k \subseteq \operatorname{dcl}(A)$.

Ở đặc số $p > 0$, một phần tử $b$ là *thuần túy không tách được* (purely inseparable) trên $k$ nếu $b^{p^e} \in k$ với một số $e \geq 0$ nào đó. Ở đặc số $0$, điều này nghĩa là $b \in k$.

::: theorem thm:acfm-closure (Các bao đóng trong một trường đóng đại số)
Cho $K$ là một trường đóng đại số, cho $A \subseteq K$, và gọi $k$ là trường con sinh bởi $A$.

1. Tập $\operatorname{acl}(A)$ là tập các phần tử của $K$ đại số trên $k$. Tập này là một bao đóng đại số của $k$.
2. Tập $\operatorname{dcl}(A)$ là tập các phần tử của $K$ thuần túy không tách được trên $k$. Ở đặc số $0$, tập này là $k$.
3. Tập $\operatorname{dcl}(A)$ là một trường hoàn chỉnh. Nếu $k$ hoàn chỉnh, thì $\operatorname{dcl}(A) = k$.
:::

::: proof
1. Giả sử $b$ đại số trên $k$. Lấy một đa thức khác đa thức không trên $k$ có nghiệm $b$, và nhân đa thức này với tích các mẫu số của các hệ số của nó. Ta được $H(x, a)$ với $H$ là một đa thức hệ số nguyên, $a$ nằm trong $A$, và $H(x, a)$ không phải là đa thức không theo $x$. Công thức $H(x, a) = 0$ có hữu hạn nghiệm (@prop:idom-roots), và $b$ là một trong các nghiệm đó. Vậy $b \in \operatorname{acl}(A)$.

Giả sử $b$ siêu việt trên $k$, và cho $\varphi(x, a)$ là một công thức trên $A$ có nghiệm $b$. Theo @thm:acfm-elimination và @thm:acfm-projection, $\varphi(x, a)$ định nghĩa một hợp hữu hạn của các tập $\{f_1 = \dots = f_r = 0, \ g \neq 0\}$, trong đó bây giờ các $f_i$ và $g$ có hệ số trong $k$. Điểm $b$ nằm trong một tập trong số đó. Vì $b$ siêu việt, $f_i(b) = 0$ buộc $f_i = 0$. Vậy tập này là $\{g \neq 0\}$ với $g \neq 0$, và tập này vô hạn. Vậy $b$ không nằm trong tập hữu hạn nào định nghĩa được trên $A$, và $b \notin \operatorname{acl}(A)$.

Tập các phần tử của $K$ đại số trên $k$ là một trường đóng đại số theo @prop:aclo-qbar-closed, và trường này đại số trên $k$. Vậy trường này là một bao đóng đại số của $k$.

2. Giả sử $b^{p^e} = c \in k$. Trong $K[x]$ ta có $x^{p^e} - c = (x - b)^{p^e}$, vì phép lấy lũy thừa bậc $p$ là cộng tính (@prop:idom-frobenius-hom). Vậy $b$ là nghiệm duy nhất của $x^{p^e} - c$. Viết $c = u(a)/v(a)$. Khi đó $v(a) x^{p^e} = u(a)$ định nghĩa $\{b\}$, và $b \in \operatorname{dcl}(A)$.

Ngược lại, giả sử $\varphi(x, a)$ định nghĩa $\{b\}$. Theo phần 1, $b$ đại số trên $k$. Gọi $m$ là đa thức tối tiểu của $b$ trên $k$, và cho $b'$ là một nghiệm của $m$ trong $K$. Theo @thm:splf-extension có một đẳng cấu trường $\tau \colon k(b) \to k(b')$ với $\tau(b) = b'$ giữ cố định $k$. Đẳng cấu này giữ nguyên chân trị của mỗi công thức không có lượng từ. Theo @thm:acfm-elimination, mỗi công thức tương đương trong $\operatorname{ACF}$ với một công thức không có lượng từ, nên $\tau$ là một ánh xạ sơ cấp bộ phận từ $K$ vào $K$ (@def:mstr-partial-elementary). Từ $K \models \varphi(b, a)$ ta được $K \models \varphi(b', a)$, nên $b' = b$.

Vậy $b$ là nghiệm duy nhất của $m$, và $m = (x - b)^n$ với $n = \deg m$, vì $K$ đóng đại số. Ở đặc số $0$, hệ số của $x^{n - 1}$ là $-n b \in k$, nên $b \in k$. Ở đặc số $p$, viết $n = p^e n'$ với $p \nmid n'$. Khi đó $m = (x^{p^e} - b^{p^e})^{n'}$, và hệ số của $x^{p^e (n' - 1)}$ trong $m$ là $-n' b^{p^e} \in k$. Vì $n' \neq 0$ trong $k$, ta có $b^{p^e} \in k$.

3. Đặt $D = \operatorname{dcl}(A)$. Ở đặc số $0$, $D = k$, và $k$ hoàn chỉnh theo @thm:sepn-perfect-fields. Giả sử đặc số là $p$. Nếu $b^{p^e}$ và $c^{p^f}$ thuộc $k$, đặt $g = \max(e, f)$. Khi đó $(b + c)^{p^g}$, $(bc)^{p^g}$, $(-b)^{p^g}$ và, với $b \neq 0$, cả $(b^{-1})^{p^g}$ đều thuộc $k$. Vậy $D$ là một trường. Cho $d \in D$ với $d^{p^e} \in k$, và cho $r \in K$ là một nghiệm của $x^p - d$. Khi đó $r^{p^{e + 1}} = d^{p^e} \in k$, nên $r \in D$. Ánh xạ Frobenius của $D$ là toàn ánh, và $D$ hoàn chỉnh theo @thm:sepn-perfect-fields.

Giả sử $k$ hoàn chỉnh, và cho $b^{p^e} = c \in k$. Ánh xạ Frobenius của $k$ là toàn ánh, nên $c = r^{p^e}$ với một $r \in k$ nào đó. Ánh xạ $x \mapsto x^{p^e}$ của $K$ là đơn ánh, vì ánh xạ này là một đồng cấu vành có hạt nhân $0$. Vậy $b = r \in k$.
:::

Trường $D = \operatorname{dcl}(A)$ là *bao đóng hoàn chỉnh* (perfect closure) của $k$ trong $K$: đó là trường con hoàn chỉnh nhỏ nhất của $K$ chứa $k$. Thật vậy, đoạn cuối của chứng minh dùng được cho mỗi trường con hoàn chỉnh $E \supseteq k$ thay cho $k$, và cho ta $D \subseteq E$. Theo phần 3, một trường hữu hạn hay một trường đặc số $0$ là bao đóng định nghĩa được của chính nó. Mục 5.9 dùng kết quả này cho các trường hữu hạn. @fig:acfm-closures cho thấy xích $A \subseteq k \subseteq \operatorname{dcl}(A) \subseteq \operatorname{acl}(A) \subseteq K$ với một phần tử ở mỗi bước.

::: figure fig:acfm-closures {fig=f8-acfm-closures width=0.95}
Các bao đóng của $A = \{t\}$ trong một trường đóng đại số $K$ đặc số $3$, với $t$ siêu việt trên $\mathbb{F}_3$. Căn bậc ba của $t$ nằm trong $\operatorname{dcl}(A)$, một căn bậc hai của $t$ chỉ nằm trong $\operatorname{acl}(A)$, và một phần tử $s$ siêu việt trên $\mathbb{F}_3(t)$ không nằm trong bao đóng nào. Hình vẽ bỏ qua các cỡ: mỗi trường trong bốn trường này đều vô hạn.
:::

::: example ex:acfm-closures (Các bao đóng trong hai trường)
1. Trong $\mathbb{C}$, ta có $\operatorname{dcl}(\emptyset) = \mathbb{Q}$, và $\operatorname{acl}(\emptyset) = \overline{\mathbb{Q}}$ là trường các số đại số. Điều này hoàn tất @ex:mstr-closure-field.
2. Cho $K$ là một bao đóng đại số của $\mathbb{F}_3(t)$ và $A = \{t\}$, khi đó $k = \mathbb{F}_3(t)$. Nghiệm $b$ của $x^3 - t$ nằm trong $\operatorname{dcl}(A)$: đó là nghiệm duy nhất, vì $x^3 - t = (x - b)^3$. Hai nghiệm $\pm c$ của $x^2 - t$ khác nhau, vì $3 \neq 2$, và cả hai đều nằm trong $\operatorname{acl}(A)$. Vì $t$ không phải là một bình phương trong $k$, đa thức $x^2 - t$ bất khả quy. Một đẳng cấu $k(c) \to k(-c)$ trên $k$ đưa $c$ đến $-c \neq c$, nên $c \notin \operatorname{dcl}(A)$.
:::

Chứng minh của phần 2 cho ta nhiều hơn phát biểu. Hai nghiệm của cùng một đa thức bất khả quy trên $k$ thỏa mãn cùng các công thức trên $A$. Vậy các công thức trên $A$ không phân biệt được hai nghiệm ấy, và một tập hữu hạn $X$ định nghĩa được trên $A$ mà chứa một nghiệm thì chứa mọi nghiệm.

::: check chk:acfm-closures
1. Trong $\mathbb{C}$ cho $A = \{i\}$. Hai tập $\operatorname{dcl}(A)$ và $\operatorname{acl}(A)$ là gì?
2. Cho $K$ là một bao đóng đại số của $\mathbb{F}_2(t)$ và $k = \mathbb{F}_2(t)$. Những nghiệm nào của $x^2 - t$ và của $x^2 + x + t$ nằm trong $\operatorname{dcl}(k)$?
3. Không dùng định lý, hãy chỉ ra rằng $\operatorname{dcl}(A)$ đóng đối với $+$ trong mỗi cấu trúc có một hàm hai biến $+$.
:::
