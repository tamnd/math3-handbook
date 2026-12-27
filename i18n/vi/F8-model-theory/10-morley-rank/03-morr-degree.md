---
title: "Bậc và hạng của một kiểu"
source: content/F8-model-theory/10-morley-rank/03-morr-degree.md
source_hash: "1d4b8916"
translator: agent
reviewed_by: ""
---

Một tập có hạng $\alpha$ không chứa vô hạn tập định nghĩa được rời nhau có hạng $\alpha$. Mục này chỉ ra rằng số các tập như vậy bị chặn, và dùng cận ấy để mô tả một kiểu đầy đủ bằng một công thức.

## Bậc

::: theorem thm:morr-degree (Bậc Morley)
Cho $X$ là một tập định nghĩa được trong một cấu trúc $\aleph_0$-bão hòa $\mathfrak{M}$, với $\operatorname{MR}(X) = \alpha$ là một số thứ tự.

1. Tập $X$ là một hợp rời $X = X_1 \cup \dots \cup X_d$ của các tập định nghĩa được có hạng $\alpha$ sao cho không $X_i$ nào chứa hai tập định nghĩa được rời nhau có hạng $\alpha$.
2. Với mỗi cách phân tích như vậy, $d$ là số lớn nhất các tập con định nghĩa được đôi một rời nhau có hạng $\alpha$ trong $X$. Vậy số $d$ chỉ phụ thuộc vào $X$.
3. Nếu $X = X'_1 \cup \dots \cup X'_d$ là một cách phân tích thứ hai như trong phần 1, thì sau khi đổi thứ tự, các tập $X_i \setminus X'_i$ và $X'_i \setminus X_i$ có hạng nhỏ hơn $\alpha$ với mỗi $i$.
:::

::: definition def:morr-degree (Bậc Morley)
Số $d$ của @thm:morr-degree là **bậc Morley** $\operatorname{MD}(X)$ của $X$. Với một công thức $\varphi$ có tham số trong một cấu trúc bất kỳ, $\operatorname{MD}(\varphi)$ là bậc của tập mà $\varphi$ định nghĩa trong một mở rộng sơ cấp $\aleph_0$-bão hòa.
:::

::: proof {of=thm:morr-degree}
*Phần 1.* Ta xây dựng một cây gồm các tập định nghĩa được có hạng $\alpha$. Đặt $X_\emptyset = X$. Giả sử $X_s$ đã được định nghĩa với một xâu nhị phân hữu hạn $s$. Nếu $X_s$ chứa hai tập định nghĩa được rời nhau có hạng $\alpha$, thì lấy $X_{s0}$ là một trong hai tập ấy và đặt $X_{s1} = X_s \setminus X_{s0}$. Cả hai tập này có hạng $\alpha$, theo phần 1 của @prop:morr-rank-rules. Nếu $X_s$ không chứa hai tập như vậy, thì $s$ không có nút con nào.

Các xâu $s$ mà $X_s$ được định nghĩa tạo thành một cây $S$. Giả sử $S$ vô hạn. Theo bổ đề König (@thm:psc-konig), cây này có một đường đi vô hạn $s_0, s_1, s_2, \dots$, trong đó $s_i$ có độ dài $i$. Các tập $Z_i = X_{s_i} \setminus X_{s_{i+1}}$ rời nhau. Mỗi $Z_i$ là nút con còn lại của $X_{s_i}$, nên có hạng $\alpha$. Khi đó $\operatorname{MR}(X) \geq \alpha + 1$, vô lý. Vậy $S$ hữu hạn. Các tập $X_s$ tại các lá của $S$ rời nhau, hợp của chúng là $X$, và không tập nào trong số đó tách được.

*Phần 2.* Cho $X = X_1 \cup \dots \cup X_d$ như trong phần 1, và cho $W_1, \dots, W_m \subseteq X$ là các tập định nghĩa được rời nhau có hạng $\alpha$. Theo phần 3 của @prop:morr-rank-rules, mỗi $W_j$ có một chỉ số $i(j)$ sao cho $\operatorname{MR}(W_j \cap X_{i(j)}) = \alpha$. Nếu $i(j) = i(l)$ với $j \neq l$ nào đó, thì $X_{i(j)}$ chứa hai tập định nghĩa được rời nhau có hạng $\alpha$, và điều này đã bị loại trừ. Vậy $j \mapsto i(j)$ là đơn ánh, và $m \leq d$. Các tập $X_1, \dots, X_d$ cho thấy số $d$ đạt được.

*Phần 3.* Ánh xạ $j \mapsto i(j)$ với $W_j = X'_j$ là một song ánh của $\{1, \dots, d\}$. Đổi thứ tự sao cho $\operatorname{MR}(X'_i \cap X_i) = \alpha$. Vì $X_i$ không tách được, $X_i \setminus X'_i$ có hạng nhỏ hơn $\alpha$. Điều tương tự đúng với $X'_i \setminus X_i$.
:::

Bậc không phụ thuộc vào mô hình bão hòa. Chứng minh của @prop:morr-rank-invariant cũng cho thấy điều này: khẳng định “$\varphi(x, a)$ chứa $m$ tập định nghĩa được rời nhau có hạng ít nhất là $\alpha$” chuyển được từ $a$ sang một bộ $b$ có cùng kiểu.

Bậc của một tập hữu hạn là số điểm của nó. @fig:morr-degree cho thấy trường hợp tổng quát. Sau đây là các quy tắc mà ta dùng nhiều nhất. Cho $X$ và $Y$ là hai tập rời nhau có hạng là số thứ tự.

- Nếu $\operatorname{MR}(X) = \operatorname{MR}(Y)$, thì $\operatorname{MD}(X \cup Y) = \operatorname{MD}(X) + \operatorname{MD}(Y)$: ghép hai cách phân tích lại với nhau.
- Nếu $\operatorname{MR}(Y) < \operatorname{MR}(X)$, thì $\operatorname{MD}(X \cup Y) = \operatorname{MD}(X)$: thêm $Y$ vào một phần của $X$.
- Một song ánh định nghĩa được giữ nguyên bậc, vì nó giữ nguyên hạng của mọi tập con định nghĩa được.

::: figure fig:morr-degree {fig=f8-morr-degree width=0.72}
Một tập $X$ có hạng $\alpha$ và bậc $3$. Khi một phần bị cắt làm hai, một trong hai mảnh có hạng nhỏ hơn, như đường cong $Y$ trong $X_2$. Diện tích trong hình vẽ không có ý nghĩa gì.
:::

::: example ex:morr-degrees (Ba bậc)

1. *Mặt phẳng và các đường cong.* Hai tập con định nghĩa được bất kỳ có hạng $2$ trong $\mathbb{C}^2$ đều có điểm chung (@ex:morr-plane), nên $\operatorname{MD}(\mathbb{C}^2) = 1$. Đường cong $x(x - 1) = 0$ là hợp của hai đường thẳng rời nhau, nên bậc của nó là $2$.
2. *Vô hạn lớp vô hạn.* Trong @ex:morr-classes, hai tập định nghĩa được rời nhau không thể cùng có hạng $2$. Vậy $\operatorname{MR}(M) = 2$ và $\operatorname{MD}(M) = 1$.
3. *Hai lớp vô hạn.* Giả sử $E$ có đúng hai lớp trên $M$, cả hai đều vô hạn. Như trong @ex:morr-classes, mỗi lớp có hạng $1$ và không thể tách thành hai tập định nghĩa được vô hạn. Vậy $\operatorname{MR}(M) = 1$ và $\operatorname{MD}(M) = 2$.
:::

## Hạng của một kiểu

::: definition def:morr-type-rank (Hạng của một kiểu)
Cho $\mathfrak{M}$ là một cấu trúc, $A \subseteq M$ và $p \in S_n(A)$. *Hạng* $\operatorname{MR}(p)$ là hạng nhỏ nhất của một công thức trong $p$. Nếu hạng này là một số thứ tự $\alpha$, thì *bậc* $\operatorname{MD}(p)$ là bậc nhỏ nhất của một công thức có hạng $\alpha$ trong $p$. Với một bộ $a$, ta viết $\operatorname{MR}(a/A)$ thay cho $\operatorname{MR}(\operatorname{tp}(a/A))$.
:::

Nếu $A \subseteq B$, thì $\operatorname{tp}(a/B)$ chứa nhiều công thức hơn, nên $\operatorname{MR}(a/B) \leq \operatorname{MR}(a/A)$. Ngoài ra, $\operatorname{MR}(a/A) = 0$ khi và chỉ khi $a$ thuộc một tập hữu hạn định nghĩa được trên $A$.

::: proposition prop:morr-type-formula (Một công thức xác định kiểu)
Cho $\mathfrak{M}$ là một cấu trúc và $A \subseteq M$.

1. Cho $p \in S_n(A)$ với $\operatorname{MR}(p) = \alpha$ là một số thứ tự, và cho $\varphi \in p$ có hạng $\alpha$ và bậc $\operatorname{MD}(p)$. Khi đó một $\mathcal{L}(A)$-công thức $\psi$ thuộc $p$ khi và chỉ khi $\operatorname{MR}(\varphi \wedge \neg \psi) < \alpha$. Vậy $p$ là kiểu duy nhất trong $S_n(A)$ chứa $\varphi$ và có hạng ít nhất là $\alpha$.
2. Mỗi $\mathcal{L}(A)$-công thức $\varphi$ theo $n$ biến và có nghiệm đều thuộc một kiểu $p \in S_n(A)$ với $\operatorname{MR}(p) = \operatorname{MR}(\varphi)$.
3. Cho $\mathfrak{M}$ là $\aleph_0$-bão hòa và $A = M$. Nếu $\varphi$ có hạng là số thứ tự $\alpha$ và có bậc $d$, thì có đúng $d$ kiểu trong $S_n(M)$ chứa $\varphi$ và có hạng $\alpha$. Mỗi kiểu trong $S_n(M)$ có hạng là một số thứ tự thì có bậc $1$.
:::

::: proof
*Phần 1.* Cho $\psi \in p$. Khi đó $\varphi \wedge \psi \in p$, nên công thức này có hạng $\alpha$ và có bậc ít nhất là $\operatorname{MD}(p) = \operatorname{MD}(\varphi)$. Nếu $\varphi \wedge \neg \psi$ cũng có hạng $\alpha$, thì bậc của $\varphi$ sẽ ít nhất là $\operatorname{MD}(p) + 1$. Vậy $\operatorname{MR}(\varphi \wedge \neg \psi) < \alpha$. Bây giờ cho $\psi \notin p$. Khi đó $\varphi \wedge \neg \psi \in p$, nên hạng của công thức này ít nhất là $\alpha$. Như vậy ta đã chứng minh sự tương đương. Cho $q \in S_n(A)$ là một kiểu chứa $\varphi$ và có hạng ít nhất là $\alpha$. Với $\psi \in p$, công thức $\varphi \wedge \neg \psi$ có hạng nhỏ hơn $\alpha$, nên nó không thuộc $q$, và $\psi \in q$. Vậy $p \subseteq q$, và $p = q$.

*Phần 2.* Đặt $\beta = \operatorname{MR}(\varphi)$, một số thứ tự hoặc $\infty$. Cho $\Sigma$ gồm $\varphi$ và các công thức $\neg \psi$ với mỗi $\mathcal{L}(A)$-công thức $\psi$ thỏa mãn $\operatorname{MR}(\psi) < \beta$. Nếu một phần hữu hạn của $\Sigma$ không có nghiệm, thì $\varphi$ sẽ kéo theo tuyển $\psi_1 \vee \dots \vee \psi_m$ của các công thức có hạng nhỏ hơn $\beta$. Theo phần 3 của @prop:morr-rank-rules, tuyển này có hạng nhỏ hơn $\beta$, vô lý. Vậy $\Sigma$ là một kiểu bộ phận, và là tập con của một $p \in S_n(A)$ nào đó. Không công thức nào trong $p$ có hạng nhỏ hơn $\beta$, và $\varphi \in p$, nên $\operatorname{MR}(p) = \beta$.

*Phần 3.* Cho $\varphi_1, \dots, \varphi_d$ định nghĩa một cách phân tích như trong @thm:morr-degree, với tham số trong $M$. Theo phần 2, có một kiểu $p_i \in S_n(M)$ có hạng $\alpha$ với $\varphi_i \in p_i$. Bậc của $\varphi_i$ là $1$, nên theo phần 1, đây là kiểu duy nhất như vậy. Các kiểu $p_1, \dots, p_d$ khác nhau, vì các tập rời nhau. Một kiểu chứa $\varphi$ thì chứa một trong các $\varphi_i$. Vậy có đúng $d$ kiểu. Với khẳng định thứ hai, cho $\varphi$ thuộc $p$ với $\operatorname{MR}(\varphi) = \operatorname{MR}(p)$. Khi đó $p$ chứa một trong các $\varphi_i$, và công thức này có bậc $1$.
:::

::: example ex:morr-type-degree (Bậc 2 trên một tập nhỏ)
Giả sử $E$ có đúng hai lớp trên một tập đếm được $M$, cả hai đều vô hạn. Trên $\emptyset$ chỉ có một $1$-kiểu $p$, vì với hai phần tử bất kỳ của $M$, có một tự đẳng cấu đưa phần tử này tới phần tử kia. Công thức $x = x$ thuộc $p$, và mỗi công thức trong $p$ định nghĩa toàn bộ $M$. Vậy $\operatorname{MR}(p) = 1$ và $\operatorname{MD}(p) = 2$. Trên một tập $A$ chỉ có một phần tử $a$, có hai kiểu có hạng $1$, một kiểu cho bởi $E(x, a)$ cùng với $x \neq a$ và một kiểu cho bởi $\neg E(x, a)$. Cả hai có bậc $1$. Số các kiểu có hạng $1$ trên $M$ là $2$, đúng như phần 3 khẳng định.
:::

::: check chk:morr-degree

1. Tìm hạng và bậc của $V(f) \subseteq \mathbb{C}^2$ với $f = (y - x^2)(y - x^2 - 1)(y - x)$.
2. Cho $\operatorname{MR}(X) = \operatorname{MR}(Y)$ là một số thứ tự và $X \subseteq Y$. Chỉ ra rằng $\operatorname{MD}(X) \leq \operatorname{MD}(Y)$, và rằng đẳng thức xảy ra khi và chỉ khi $\operatorname{MR}(Y \setminus X) < \operatorname{MR}(Y)$.
3. Tìm một kiểu $p$ trên $\emptyset$ trong trường $\mathbb{C}$ có hạng $0$ và bậc $3$.
:::
