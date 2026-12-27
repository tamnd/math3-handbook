---
title: "Cơ sở và số chiều"
source: content/F8-model-theory/10-morley-rank/06-morr-pregeometry.md
source_hash: "b4b48717"
translator: agent
reviewed_by: ""
---

Tính chất trao đổi là bước trong đại số tuyến tính làm cho mọi cơ sở của một không gian có cùng cỡ. Ta lấy tính chất này làm một tiên đề, chứng minh định lý về các cơ sở một lần, rồi áp dụng định lý ấy cho các tập cực tiểu mạnh.

::: definition def:morr-pregeometry (Tiền hình học)
Một **tiền hình học** (pregeometry) là một tập $X$ cùng với một ánh xạ $\operatorname{cl}$ từ các tập con của $X$ tới các tập con của $X$, thỏa mãn các điều kiện sau với mọi $B, C \subseteq X$ và mọi $b, c \in X$.

1. Ta có $B \subseteq \operatorname{cl}(B)$ và $\operatorname{cl}(\operatorname{cl}(B)) = \operatorname{cl}(B)$.
2. Nếu $B \subseteq C$, thì $\operatorname{cl}(B) \subseteq \operatorname{cl}(C)$.
3. Nếu $c \in \operatorname{cl}(B)$, thì $c \in \operatorname{cl}(B_0)$ với một tập hữu hạn $B_0 \subseteq B$ nào đó.
4. Nếu $c \in \operatorname{cl}(B \cup \{b\})$ và $c \notin \operatorname{cl}(B)$, thì $b \in \operatorname{cl}(B \cup \{c\})$.

Một tập $B \subseteq X$ là *độc lập* nếu $b \notin \operatorname{cl}(B \setminus \{b\})$ với mỗi $b \in B$. Một *cơ sở* của $Y \subseteq X$ là một tập độc lập $B \subseteq Y$ thỏa mãn $Y \subseteq \operatorname{cl}(B)$.
:::

Một không gian vectơ cùng với phép lấy bao tuyến tính là một tiền hình học. Một tập cực tiểu mạnh cùng với bao đóng đại số cũng vậy.

::: corollary cor:morr-acl-pregeometry (Bao đóng đại số trên một tập cực tiểu mạnh)
Cho $D$ là một tập định nghĩa được cực tiểu trong $\mathfrak{M}$, định nghĩa được trên $A \subseteq M$. Với $B \subseteq D$, đặt $\operatorname{cl}_A(B) = \operatorname{acl}(A \cup B) \cap D$. Nếu $D \subseteq M^n$, ta dùng các thành phần của các bộ trong $B$, và $\operatorname{cl}_A(B)$ gồm các bộ trong $D$ có các thành phần thuộc bao đóng. Khi đó $D$ cùng với $\operatorname{cl}_A$ là một tiền hình học.
:::

::: proof
Các tính chất từ 1 đến 3 suy ra từ các phần từ 1 đến 4 của @prop:mstr-closure-rules. Tính chất 4 là @thm:morr-exchange cho tập tham số $A \cup B$.
:::

::: theorem thm:morr-bases (Các cơ sở)
Cho $X$ là một tiền hình học và $Y \subseteq X$.

1. Nếu $I \subseteq Y$ độc lập, $I \subseteq Z \subseteq Y$ và $Y \subseteq \operatorname{cl}(Z)$, thì có một cơ sở $B$ của $Y$ với $I \subseteq B \subseteq Z$. Nói riêng, $Y$ có một cơ sở.
2. Hai cơ sở bất kỳ của $Y$ có cùng cỡ.
:::

::: proof
*Một nhận xét.* Nếu $I$ độc lập và $y \notin \operatorname{cl}(I)$, thì $I \cup \{y\}$ độc lập. Nếu không, có một $b \in I$ thuộc $\operatorname{cl}((I \setminus \{b\}) \cup \{y\})$. Phần tử này không thuộc $\operatorname{cl}(I \setminus \{b\})$. Theo tính chất trao đổi, $y \in \operatorname{cl}(I)$, vô lý.

*Phần 1.* Xét các tập độc lập $J$ với $I \subseteq J \subseteq Z$. Hợp $J$ của một xích gồm các tập như vậy là độc lập. Nếu không, có một $b \in J$ thuộc bao đóng của một phần hữu hạn của $J \setminus \{b\}$, và phần này cùng với $b$ là tập con của một thành viên của xích. Theo bổ đề Zorn (@thm:cho-zorn), có một tập tối đại $B$ trong các tập như vậy. Theo nhận xét trên, $Z \subseteq \operatorname{cl}(B)$. Vậy $Y \subseteq \operatorname{cl}(Z) \subseteq \operatorname{cl}(B)$.

*Phần 2, trường hợp hữu hạn.* Cho $B$ là một cơ sở của $Y$ có $n$ phần tử, và cho $c_1, \dots, c_m \in Y$ là các phần tử khác nhau của một tập độc lập. Ta chỉ ra rằng $m \leq n$. Với $j = 0, 1, \dots, m$, ta tìm một tập $B_j \subseteq B$ có $n - j$ phần tử sao cho $Y \subseteq \operatorname{cl}(\{c_1, \dots, c_j\} \cup B_j)$. Đặt $B_0 = B$. Giả sử đã có $B_j$ với $j < m$. Khi đó $c_{j+1} \in \operatorname{cl}(\{c_1, \dots, c_j\} \cup B_j)$. Chọn $F \subseteq B_j$ nhỏ nhất có thể sao cho $c_{j+1} \in \operatorname{cl}(\{c_1, \dots, c_j\} \cup F)$. Tập $F$ khác rỗng, vì các $c_i$ độc lập. Cho $b \in F$. Theo tính chất trao đổi, $b \in \operatorname{cl}(\{c_1, \dots, c_{j+1}\} \cup (F \setminus \{b\}))$. Vậy $B_{j+1} = B_j \setminus \{b\}$ có tính chất cần tìm. Vì $B_m$ có $n - m$ phần tử, ta có $m \leq n$. Vậy một cơ sở thứ hai là hữu hạn, và theo tính đối xứng, cả hai có cùng cỡ.

*Phần 2, trường hợp vô hạn.* Cho $B$ và $C$ là hai cơ sở vô hạn. Với mỗi $b \in B$, chọn một tập hữu hạn $C_b \subseteq C$ sao cho $b \in \operatorname{cl}(C_b)$, và gọi $C'$ là hợp của các tập $C_b$. Khi đó $Y \subseteq \operatorname{cl}(B) \subseteq \operatorname{cl}(C')$. Nếu có một $c \in C \setminus C'$, thì $c \in \operatorname{cl}(C \setminus \{c\})$, vô lý. Vậy $C = C'$, và $\lvert C \rvert \leq \lvert B \rvert \cdot \aleph_0 = \lvert B \rvert$ (@thm:crd-hessenberg). Theo tính đối xứng, hai cỡ bằng nhau.
:::

Cỡ của một cơ sở của $Y$ là *số chiều* $\dim(Y)$. Với một tập cực tiểu mạnh $D$ trên $A$ và $Y \subseteq D$, ta viết $\dim(Y/A)$ cho số chiều của $Y$ trong tiền hình học $\operatorname{cl}_A$. Với một bộ $b = (b_1, \dots, b_n)$ trong $D$, ta viết $\dim(b/A)$ cho số chiều của tập các thành phần của nó. Số chiều có tính chất cộng tính: $\dim(b, c / A) = \dim(b / A) + \dim(c / A \cup b)$. Để thấy điều này, lấy một cơ sở của $b$ trên $A$ và mở rộng nó bằng các thành phần của $c$. Các thành phần mới tạo thành một cơ sở của $c$ trên $A \cup b$.

## Các mô hình có số chiều

::: lemma lem:morr-independent-type (Kiểu của một bộ độc lập)
Cho $\varphi$ là một công thức cực tiểu mạnh trên $A \subseteq M$. Cho $\mathfrak{M}$ và $\mathfrak{N}$ là hai cấu trúc, và cho $f \colon A \to N$ là một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{N}$. Cho $b_1, \dots, b_n$ độc lập trên $A$ trong $\varphi(\mathfrak{M})$, và $c_1, \dots, c_n$ độc lập trên $f(A)$ trong $\varphi(\mathfrak{N})$. Khi đó $f \cup \{(b_i, c_i) : i \leq n\}$ là sơ cấp bộ phận.
:::

::: proof
Ở đây $\varphi(\mathfrak{N})$ là tập mà công thức định nghĩa sau khi ta áp dụng $f$ cho các tham số của nó. Tập này cũng cực tiểu mạnh, vì tiêu chuẩn 3 của @prop:morr-sm-tests là một tập các điều kiện bậc nhất về các tham số. Ta quy nạp theo $n$, và đặt $b' = (b_1, \dots, b_{n-1})$ và $c' = (c_1, \dots, c_{n-1})$. Theo giả thiết quy nạp, $f \cup \{(b', c')\}$ là sơ cấp bộ phận. Cho $\psi(x, y)$ là một công thức trên $A$, và gọi $\psi^f$ là ảnh của nó qua $f$. Giả sử $\psi(b_n, b')$ đúng. Vì $b_n \notin \operatorname{acl}(A \cup b')$, công thức $\varphi(x) \wedge \neg \psi(x, b')$ chỉ có hữu hạn nghiệm, chẳng hạn có $m$ nghiệm. Công thức $\varphi^f(x) \wedge \neg \psi^f(x, c')$ cũng có đúng số nghiệm ấy trong $\mathfrak{N}$. Vì $c_n \notin \operatorname{acl}(f(A) \cup c')$, phần tử $c_n$ không phải là một trong các nghiệm này. Vậy $\psi^f(c_n, c')$ đúng. Trường hợp của $\neg \psi$ được xét theo cùng cách.
:::

::: theorem thm:morr-dimension-model (Một mô hình được xác định bởi số chiều của nó)

1. Trong tình huống của @lem:morr-independent-type, giả sử $\dim(\varphi(\mathfrak{M}) / A) = \dim(\varphi(\mathfrak{N}) / f(A))$. Khi đó $f$ mở rộng được thành một ánh xạ sơ cấp bộ phận mà hạn chế của nó trên $\varphi(\mathfrak{M})$ là một song ánh từ $\varphi(\mathfrak{M})$ tới $\varphi(\mathfrak{N})$. Mỗi song ánh giữa hai cơ sở đều mở rộng được theo cách này.
2. Cho $T$ là một lý thuyết cực tiểu mạnh. Hai mô hình của $T$ đẳng cấu với nhau khi và chỉ khi chúng có cùng số chiều trên $\emptyset$.
3. Cho $T$ là một lý thuyết cực tiểu mạnh, $\mathfrak{M} \models T$ và $K \subseteq M$ với $\operatorname{acl}(K) = K$. Nếu $K$ vô hạn, thì $K$ là miền của một cấu trúc con sơ cấp của $\mathfrak{M}$.
4. Một lý thuyết cực tiểu mạnh trong một ngôn ngữ đếm được là $\kappa$-phạm trù với mỗi $\kappa > \aleph_0$.
:::

::: proof
*Phần 1.* Cho $B$ và $C$ là các cơ sở của $\varphi(\mathfrak{M})$ trên $A$ và của $\varphi(\mathfrak{N})$ trên $f(A)$, và $g \colon B \to C$ là một song ánh. Theo @lem:morr-independent-type, $f \cup g$ là sơ cấp bộ phận, vì một công thức chỉ nhắc đến hữu hạn phần tử của $B$. Xét các ánh xạ sơ cấp bộ phận $h \supseteq f \cup g$ có miền xác định là tập con của $\operatorname{acl}(A \cup B)$. Theo bổ đề Zorn, có một ánh xạ tối đại $h$ trong số đó. Giả sử có một $d \in \operatorname{acl}(A \cup B)$ không thuộc miền xác định $H$ của ánh xạ này. Cho $\theta(x)$ là một công thức trên $H$ sao cho $\theta(d)$ đúng và số nghiệm $m$ của nó nhỏ nhất có thể. Khi đó $\theta^h$ có $m \geq 1$ nghiệm trong $\mathfrak{N}$. Cho $e$ là một trong các nghiệm đó. Nếu $\psi$ là một công thức trên $H$ và $\psi(d)$ đúng, thì $\theta \wedge \psi$ có $m$ nghiệm, theo cách chọn $\theta$. Vậy $\psi$ đúng tại mọi nghiệm của $\theta$, và $\psi^h$ đúng tại $e$. Vậy $h \cup \{(d, e)\}$ là sơ cấp bộ phận, trái với cách chọn $h$. Do đó miền xác định của $h$ là $\operatorname{acl}(A \cup B)$, và tập này chứa các thành phần của mọi phần tử của $\varphi(\mathfrak{M})$. Ánh xạ $h$ là đơn ánh, và đưa $\varphi(\mathfrak{M})$ vào $\varphi(\mathfrak{N})$. Cho $e \in \varphi(\mathfrak{N}) \subseteq \operatorname{acl}(f(A) \cup C)$. Khi đó $e$ là một trong hữu hạn nghiệm của một công thức $\varphi^h \wedge \theta^h$ trên $f(A) \cup C$. Các nghiệm của $\varphi \wedge \theta$ trong $\mathfrak{M}$ có cùng số lượng và được đưa tới các nghiệm khác nhau. Vậy $e$ thuộc tập giá trị.

*Phần 2.* Một đẳng cấu đưa các cơ sở tới các cơ sở. Nếu các số chiều bằng nhau, lấy $A = \emptyset$ trong phần 1 và lấy $\varphi$ là $x = x$. Ánh xạ rỗng là sơ cấp bộ phận, vì $T$ đầy đủ. Ánh xạ của phần 1 là một song ánh từ $M$ tới $N$ giữ nguyên chân trị của mọi công thức.

*Phần 3.* Ta dùng tiêu chuẩn Tarski-Vaught (@thm:lsk-tarski-vaught). Tập $K$ là một cấu trúc con, vì giá trị của các hạng thức tại các phần tử của $K$ thuộc $\operatorname{acl}(K)$. Cho $\psi(x)$ là một công thức trên $K$ có một nghiệm trong $M$. Nếu công thức này có hữu hạn nghiệm, thì các nghiệm ấy thuộc $\operatorname{acl}(K) = K$. Nếu không, tập nghiệm của nó có phần bù hữu hạn trong $M$, và một trong các nghiệm thuộc tập vô hạn $K$.

*Phần 4.* Cho $\mathfrak{M}$ là một mô hình cỡ $\kappa$ với một cơ sở $B$. Khi đó $M = \operatorname{acl}(B)$, nên $\kappa \leq \lvert B \rvert + \aleph_0$, theo phần 5 của @prop:mstr-closure-rules. Vì $\kappa > \aleph_0$, ta được $\lvert B \rvert = \kappa$. Vậy mọi mô hình cỡ $\kappa$ có số chiều $\kappa$, và phần 2 áp dụng được.
:::

@fig:morr-dimension minh họa phần 2.

::: figure fig:morr-dimension {fig=f8-morr-dimension width=0.8}
Hai mô hình của một lý thuyết cực tiểu mạnh có các cơ sở gồm ba phần tử. Song ánh giữa hai cơ sở mở rộng được thành một đẳng cấu. Hình vẽ cho thấy một vài phần tử khác. Nó không cho thấy rằng để mở rộng, ta phải lựa chọn, giống như với các nghiệm liên hợp của một đa thức.
:::

::: example ex:morr-dimensions (Số chiều trong bốn lý thuyết)

1. *Các tập vô hạn.* Mỗi tập đều độc lập. Số chiều của một mô hình là cỡ của nó.
2. *Các không gian vectơ trên $K$.* Số chiều là số chiều thông thường. Nếu $K$ hữu hạn, các mô hình chỉ có số chiều vô hạn. Nếu $K$ vô hạn, một mô hình là một không gian có số chiều ít nhất là $1$.
3. *Các trường đóng đại số.* Theo @thm:acfm-closure, bao đóng của $A$ gồm các phần tử đại số trên trường sinh bởi $A$. Vậy một cơ sở trên $\emptyset$ là một [[transcendence-basis|cơ sở siêu việt]] trên trường nguyên tố, và phần 2 của định lý là @prop:aclo-closed-isomorphic.
4. *Các số nguyên với hàm kế tiếp.* Bao đóng của $A$ là hợp của các xích có phần tử thuộc $A$, theo các tự đẳng cấu trong @ex:morr-sm-examples. Vậy số chiều là số các xích. Các tiên đề “$S$ là một song ánh không có chu trình hữu hạn” có đúng một mô hình ở mỗi cỡ không đếm được, nên chúng đầy đủ (@thm:mstr-vaught). Vậy các mô hình đếm được của lý thuyết này có $1, 2, 3, \dots$ hoặc $\aleph_0$ xích, và có $\aleph_0$ mô hình như vậy, sai khác một đẳng cấu.
:::

Chương 11 chỉ ra cách một tập cực tiểu mạnh kiểm soát các mô hình của mỗi lý thuyết có ngôn ngữ đếm được và phạm trù ở một cỡ không đếm được.

::: check chk:morr-pregeometry

1. Trong $\mathbb{Q}^3$ với bao tuyến tính, tìm một cơ sở của $\{(1,0,0), (0,1,0), (1,1,0), (2,0,0)\}$ chứa $(1,1,0)$ và là tập con của tập này.
2. Đặt $\operatorname{cl}(B) = B$ nếu $B$ có nhiều nhất một phần tử và $\operatorname{cl}(B) = X$ trong trường hợp còn lại. Chỉ ra rằng đây là một tiền hình học trên mỗi tập $X$ có ít nhất hai phần tử, và tìm số chiều của nó.
3. Sai khác một đẳng cấu, lý thuyết của các không gian vectơ vô hạn trên $\mathbb{Q}$ có bao nhiêu mô hình đếm được, và lý thuyết tương ứng trên $\mathbb{F}_2$ có bao nhiêu?
:::
