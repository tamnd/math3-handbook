---
title: "Tính độc lập"
source: content/F8-model-theory/12-stability-forking/07-stbl-independence.md
source_hash: "081db266"
translator: agent
reviewed_by: ""
---

Các vectơ có thể độc lập tuyến tính đối với một không gian con, và các phần tử của một trường có thể độc lập đại số trên một trường con. Các kiểu thừa kế cho ta một định nghĩa của tính độc lập dùng được trong mỗi lý thuyết ổn định.

Trong mục này, $T$ là một lý thuyết ổn định, và ta làm việc trong mô hình lớn $\mathbb{U}$.

::: definition def:stbl-independence (Tính độc lập trên một mô hình)
Cho $\mathfrak{M}$ là một mô hình, $a$ là một bộ và $B$ là một tập nhỏ. Bộ $a$ *độc lập với $B$ trên $M$*, viết là
$$ a \mathrel{\perp\!\!\!\perp}_M B , $$
nếu $\operatorname{tp}(a / M \cup B)$ là kiểu thừa kế của $\operatorname{tp}(a / M)$. Quan hệ này gọi là **tính độc lập trên một mô hình**. Với một bộ $b$, ta viết $a \mathrel{\perp\!\!\!\perp}_M b$ nếu $B$ là tập các thành phần của $b$.
:::

Theo @cor:stbl-forking-types, ta có thể thay “là kiểu thừa kế của” bằng “là một kiểu đối thừa kế của”, “không chia trên $M$” hoặc “không rẽ nhánh trên $M$” mà kết quả vẫn như vậy. Theo @thm:stbl-unique-heir, còn có một tiêu chuẩn qua các định nghĩa. Đặt $p = \operatorname{tp}(a / M)$. Khi đó $a \mathrel{\perp\!\!\!\perp}_M B$ khi và chỉ khi với mỗi công thức $\varphi(x, y)$ và mỗi bộ $b$ trong $M \cup B$
$$ \models \varphi(a, b) \iff \models d_p \varphi(b) . $$

::: theorem thm:stbl-independence (Các quy tắc của tính độc lập)
Cho $\mathfrak{M}$ là một mô hình, $a$ và $b$ là các bộ, và $B$ là một tập nhỏ.

1. *Tính đối xứng.* Ta có $a \mathrel{\perp\!\!\!\perp}_M b$ khi và chỉ khi $b \mathrel{\perp\!\!\!\perp}_M a$.
2. *Tính hữu hạn.* Ta có $a \mathrel{\perp\!\!\!\perp}_M B$ khi và chỉ khi $a \mathrel{\perp\!\!\!\perp}_M c$ với mỗi bộ hữu hạn $c$ trong $B$.
3. *Sự tồn tại và tính duy nhất.* Với mỗi $p \in S_n(M)$, có một bộ $a'$ thực hiện $p$ sao cho $a' \mathrel{\perp\!\!\!\perp}_M B$. Hai bộ như vậy bất kỳ có cùng kiểu trên $M \cup B$.
4. *Tính bắc cầu.* Cho $\mathfrak{M} \preccurlyeq \mathfrak{N}$ là các mô hình. Khi đó $a \mathrel{\perp\!\!\!\perp}_M N \cup B$ khi và chỉ khi $a \mathrel{\perp\!\!\!\perp}_M N$ và $a \mathrel{\perp\!\!\!\perp}_N B$.
5. *Tính địa phương.* Với mỗi mô hình $\mathfrak{N}$, có một mô hình $\mathfrak{M} \preccurlyeq \mathfrak{N}$ thỏa mãn $\lvert M \rvert \leq \lvert \mathcal{L} \rvert$ và $a \mathrel{\perp\!\!\!\perp}_M N$.
:::

::: proof
1. Giả sử $a \mathrel{\perp\!\!\!\perp}_M b$. Khi đó $\operatorname{tp}(a / Mb)$ là một kiểu thừa kế, nên $\operatorname{tp}(b / Ma)$ là một kiểu đối thừa kế theo @lem:stbl-duality. Theo @thm:stbl-unique-heir, đó là kiểu thừa kế. Vậy $b \mathrel{\perp\!\!\!\perp}_M a$. Chiều kia cũng như vậy.

2. Một công thức trên $M \cup B$ chỉ dùng hữu hạn phần tử của $B$. Vậy tiêu chuẩn qua các định nghĩa đúng với $B$ khi và chỉ khi nó đúng với mỗi bộ hữu hạn trong $B$.

3. Đây là @thm:stbl-unique-heir, cùng với việc $\mathbb{U}$ thực hiện mỗi kiểu trên một tập nhỏ.

4. Đặt $p = \operatorname{tp}(a / M)$ và $q = \operatorname{tp}(a / N)$. Giả sử $a \mathrel{\perp\!\!\!\perp}_M N$. Với $c$ trong $N$, ta có $\varphi(x, c) \in q$ khi và chỉ khi $\models d_p \varphi(c)$. Vậy $d_p \varphi$ cũng là một định nghĩa của $q$, và $d_p \varphi$ tương đương với $d_q \varphi$. Do đó các tiêu chuẩn cho $a \mathrel{\perp\!\!\!\perp}_M N \cup B$ và cho $a \mathrel{\perp\!\!\!\perp}_N B$ là một. Điều này chứng minh một chiều. Với chiều kia, $a \mathrel{\perp\!\!\!\perp}_M N \cup B$ cho ta $a \mathrel{\perp\!\!\!\perp}_M N$ theo phần 2, và khi đó cùng lập luận ấy cho ta $a \mathrel{\perp\!\!\!\perp}_N B$.

5. Nếu $\lvert N \rvert \leq \lvert \mathcal{L} \rvert$, lấy $\mathfrak{M} = \mathfrak{N}$. Trong trường hợp còn lại, đặt $q = \operatorname{tp}(a / N)$. Có nhiều nhất $\lvert \mathcal{L} \rvert$ công thức $d_q \varphi$, và mỗi công thức có hữu hạn tham số trong $N$. Theo @thm:mstr-downward, có $\mathfrak{M} \preccurlyeq \mathfrak{N}$ chứa tất cả các tham số này, với $\lvert M \rvert \leq \lvert \mathcal{L} \rvert$. Vậy các công thức $d_q \varphi$ là các công thức trên $M$, và chúng cũng định nghĩa $p = \operatorname{tp}(a / M)$. Do đó $q$ là kiểu thừa kế của $p$.
:::

Hình ảnh ứng với quy tắc 4 có dạng hai ô đặt cạnh nhau, như trong @fig:stbl-independence. Nếu cả hai ô đều độc lập, thì hình chữ nhật lớn cũng độc lập, và ngược lại.

::: figure fig:stbl-independence {fig=f8-stbl-independence width=0.95}
Bên trái là quy tắc bắc cầu. Hàng dưới lớn dần từ $M$ tới $N$ rồi tới $N \cup B$, còn hàng trên là hàng dưới thêm $a$. Bên phải là trường đóng đại số $k$ và các bộ $a$, $b$ lần lượt có hai và ba thành phần độc lập. Số ghi ở một cạnh là một bậc siêu việt. Độc lập nghĩa là hai cạnh đối diện có cùng một số. Hình vẽ cho thấy các quan hệ bao hàm, không cho thấy các cỡ.
:::

## Tính độc lập và hạng

::: proposition prop:stbl-fields (Tính độc lập trong các trường đóng đại số)
Cho $\mathbb{U}$ là một mô hình lớn của $\operatorname{ACF}_p$, trong đó $p$ là $0$ hoặc một số nguyên tố. Cho $k$ là một trường con nhỏ đóng đại số, và cho $a$ và $b$ là các bộ. Khi đó $a \mathrel{\perp\!\!\!\perp}_k b$ khi và chỉ khi
$$ \operatorname{trdeg}_k k(a, b) = \operatorname{trdeg}_k k(a) + \operatorname{trdeg}_k k(b) . $$
:::

Trường $k$ là một mô hình theo @cor:acfm-complete. Điều kiện nói rằng một cơ sở siêu việt của $k(a)$ trên $k$ vẫn độc lập đại số trên $k(b)$. Chứng minh dùng hạng, và bước chính đúng trong mọi lý thuyết siêu việt hoàn toàn.

::: proposition prop:stbl-rank (Tính độc lập giữ nguyên hạng)
Cho $T$ siêu việt hoàn toàn, $\mathfrak{M}$ là một mô hình và $M \subseteq B$. Cho $q \in S_n(B)$ là một mở rộng của $p \in S_n(M)$. Khi đó $q$ là kiểu thừa kế của $p$ khi và chỉ khi $\operatorname{MR}(q) = \operatorname{MR}(p)$.
:::

::: proof
Lý thuyết $T$ ổn định theo phần 1 của @thm:morr-totally-transcendental và @thm:stbl-stable-theories. Đặt $\alpha = \operatorname{MR}(p)$, đây là một số thứ tự, và cho $\varphi \in p$ có hạng $\alpha$ và bậc $\operatorname{MD}(p)$.

*Có một mở rộng của $p$ lên $B$ có hạng $\alpha$.* Theo phần 2 của @prop:morr-type-formula, công thức $\varphi$ thuộc một $q_0 \in S_n(B)$ nào đó có hạng $\alpha$. Với mỗi $\psi \in p$, công thức $\varphi \wedge \neg \psi$ có hạng nhỏ hơn $\alpha$, theo phần 1 của cùng mệnh đề ấy. Vậy nó không thuộc $q_0$, và $\psi \in q_0$. Do đó $q_0$ là một mở rộng của $p$.

*Mỗi mở rộng $q$ của $p$ có hạng $\alpha$ là một kiểu đối thừa kế.* Giả sử có một công thức $\psi(x, b)$ trong $q$ không có nghiệm trong $M$. Ta có thể lấy phép hội của nó với $\varphi$, nên có thể giả sử từ $\psi(x, b)$ suy ra $\varphi(x)$, và hạng của nó là $\alpha$. Theo @thm:stbl-forking-models, công thức này chia trên $M$. Vậy có một dãy $(b_i)$ không phân biệt được trên $M$ với $b_0 = b$ và một số $k$ sao cho không có $k$ công thức nào trong số các $\psi(x, b_i)$ có nghiệm chung. Một tự đẳng cấu trên $M$ đưa $b$ tới $b_i$, nên mỗi $\psi(x, b_i)$ có hạng $\alpha$, và từ nó suy ra $\varphi(x)$. Theo phần 4 của @prop:morr-rank-rules, hạng của $\varphi$ ít nhất là $\alpha + 1$, vô lý.

Theo @thm:stbl-unique-heir, kiểu thừa kế của $p$ là kiểu đối thừa kế duy nhất. Vậy $q_0$ là kiểu thừa kế, và nó là mở rộng duy nhất có hạng $\alpha$.
:::

::: proof {of=prop:stbl-fields}
Lý thuyết $\operatorname{ACF}_p$ siêu việt hoàn toàn (@ex:morr-stable-examples). Theo @prop:stbl-rank, $a \mathrel{\perp\!\!\!\perp}_k b$ khi và chỉ khi $\operatorname{MR}(a / k \cup b) = \operatorname{MR}(a / k)$. Theo @cor:morr-transcendence-degree, vế phải là $\operatorname{trdeg}_k k(a)$. Vế trái là $\operatorname{trdeg}_{k(b)} k(a, b)$, vì mỗi phần tử của trường $k(b)$ định nghĩa được trên $k \cup b$.

Một cơ sở siêu việt của $k(b)$ trên $k$ và một cơ sở siêu việt của $k(a, b)$ trên $k(b)$ hợp lại thành một cơ sở siêu việt của $k(a, b)$ trên $k$ (@def:aclo-basis). Vậy
$$ \operatorname{trdeg}_{k(b)} k(a, b) = \operatorname{trdeg}_k k(a, b) - \operatorname{trdeg}_k k(b) . $$
Điều này cho ta khẳng định của mệnh đề.
:::

::: corollary cor:stbl-degree-one (Các kiểu trên mô hình có bậc 1)
Trong một lý thuyết siêu việt hoàn toàn, mỗi kiểu trên một mô hình có bậc Morley $1$.
:::

::: proof
Cho $\varphi \in p$ có hạng $\alpha = \operatorname{MR}(p)$ và bậc $d = \operatorname{MD}(p)$. Theo @thm:morr-degree, có một tập nhỏ $B \supseteq M$ và các công thức $\varphi_1, \dots, \varphi_d$ trên $B$ có hạng $\alpha$, đôi một không có nghiệm chung, mà từ mỗi công thức suy ra $\varphi$. Mỗi $\varphi_i$ thuộc một kiểu trên $B$ có hạng $\alpha$. Như trong chứng minh của @prop:stbl-rank, kiểu này là một mở rộng của $p$, nên nó là kiểu thừa kế của $p$. Chỉ có một kiểu thừa kế, nên $d = 1$.
:::

::: example ex:stbl-pairwise (Độc lập từng cặp, nhưng không độc lập khi hợp lại)
Cho $k$ là một trường đóng đại số, cho $b$ và $c$ độc lập đại số trên $k$, và cho $a = b + c$. Khi đó $k(a, b) = k(b, c)$ có bậc siêu việt $2 = 1 + 1$. Vậy $a \mathrel{\perp\!\!\!\perp}_k b$, và tương tự $a \mathrel{\perp\!\!\!\perp}_k c$. Nhưng $a$ thuộc $k(b, c)$, nên $a$ không độc lập với $(b, c)$ trên $k$.

Quy tắc 4 cho biết điều gì còn thiếu. Cho $K$ là bao đóng đại số của $k(b)$. Khi đó $a \mathrel{\perp\!\!\!\perp}_k K$, nhưng $a \mathrel{\perp\!\!\!\perp}_K c$ sai, vì $a = b + c$ đại số trên $K(c)$ và siêu việt trên $K$.
:::

## Trên các tập khác

Tập nền trong @def:stbl-independence là một mô hình. Với một tập nhỏ $A$, ta nói rằng $a$ độc lập với $b$ trên $A$ nếu $\operatorname{tp}(a / A \cup b)$ không rẽ nhánh trên $A$. Trên một mô hình, đây vẫn là quan hệ ấy, theo @cor:stbl-forking-types. Các quy tắc vẫn đúng, với một thay đổi. Một kiểu thừa kế trên một mô hình là duy nhất, nhưng một kiểu trên $A$ có thể có nhiều mở rộng không rẽ nhánh. Trong @pit:stbl-heir-model có hai mở rộng, mỗi lớp một mở rộng. Hai lớp ấy là các phần tử ảo (@def:mstr-eq) đại số trên $\emptyset$. Nếu ta đặt tên cho chúng, thì kiểu tách ra trước khi ta mở rộng nó. Gọi $\operatorname{acl}^{\mathrm{eq}}(A)$ là tập mọi phần tử của $\mathbb{U}^{\mathrm{eq}}$ đại số trên $A$.

::: theorem thm:stbl-general-base (Tính độc lập trên một tập)
Cho $T$ ổn định, và cho $A \subseteq B \subseteq C$ là các tập con nhỏ của $\mathbb{U}^{\mathrm{eq}}$.

1. Tính độc lập trên $A$ có tính đối xứng.
2. Kiểu $\operatorname{tp}(a / C)$ không rẽ nhánh trên $A$ khi và chỉ khi $\operatorname{tp}(a / C)$ không rẽ nhánh trên $B$ và $\operatorname{tp}(a / B)$ không rẽ nhánh trên $A$.
3. Mỗi kiểu trên $A$ có một mở rộng lên $B$ không rẽ nhánh trên $A$.
4. Với mỗi kiểu $p$ trên $B$, có $A_0 \subseteq B$ với $\lvert A_0 \rvert \leq \lvert \mathcal{L} \rvert$ sao cho $p$ không rẽ nhánh trên $A_0$.
5. Nếu $A = \operatorname{acl}^{\mathrm{eq}}(A)$, thì mở rộng trong phần 3 là duy nhất.
:::

Ta không chứng minh định lý này; xem [@chernikov2015, Mục 3].

::: check chk:stbl-independence

1. Cho $\mathfrak{M}$ là một mô hình và $a \mathrel{\perp\!\!\!\perp}_M a$. Chỉ ra rằng $a$ thuộc $M$.
2. Cho $k$ là một trường đóng đại số, $b$ siêu việt trên $k$, và $a = (b^2, c)$ với $c$ siêu việt trên $k(b)$. Bộ $a$ có độc lập với $b$ trên $k$ không? Còn $c$ thì sao?
3. Chứng minh của tính bắc cầu dùng ở đâu việc $\mathfrak{N}$ là một mô hình?
:::
