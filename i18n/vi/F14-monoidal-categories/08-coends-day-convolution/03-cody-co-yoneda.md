---
title: Bổ đề đối Yoneda
source: content/F14-monoidal-categories/08-coends-day-convolution/03-cody-co-yoneda.md
source_hash: "d924810e"
translator: agent
reviewed_by: ""
---

Những hàm tử nào dễ dán? Mỗi lớp của $X \times_G G$ chứa một cặp $(x, 1)$, như bạn đã thấy trong @sec:cody-opening. Các hàm tử hom có tính chất này trên mọi phạm trù.

## Một mũi tên

Cho $\mathcal{C}$ là phạm trù có hai vật $0$ và $1$ và một cấu xạ $f \colon 0 \to 1$ ngoài các cấu xạ đồng nhất. Một hàm tử $F \colon \mathcal{C} \to \mathsf{Set}$ là một ánh xạ giữa hai tập hợp. Lấy $F(0) = \{p, q, r\}$ và $F(1) = \{s, t\}$ với $f p = f q = s$ và $f r = t$. Ta dán tiền bó $W = \mathcal{C}(-, 1)$ với $F$. Nó có các tập $W(0) = \{f\}$ và $W(1) = \{1\}$, nên có năm cặp $(f, p)$, $(f, q)$, $(f, r)$, $(1, s)$ và $(1, t)$. Vì $f = 1 f$, quy tắc @eq:cody-functor-gluing cho $(f, x) = (1 f, x) \sim (1, f x)$. Vậy $(f, p) \sim (1, s)$, $(f, q) \sim (1, s)$ và $(f, r) \sim (1, t)$. Còn lại hai lớp, và mỗi lớp chứa đúng một cặp có cấu xạ đồng nhất (@fig:cody-co-yoneda). Tập thương là tập $F(1)$.

::: figure fig:cody-co-yoneda {fig=f14-cody-co-yoneda width=0.85}
Đối mút của $\mathcal{C}(x, 1) \times F(x)$ ứng với một phạm trù có một mũi tên $f$. Hàng trên gồm các cặp tại $0$, hàng dưới gồm các cặp tại $1$. Mỗi mũi tên áp dụng $f$ vào phần tử thứ hai của cặp. Mỗi lớp được tô nền có đúng một cặp có cấu xạ đồng nhất.
:::

## Bổ đề

Với một tập $S$ và một vật $E$ của $\mathcal{E}$, gọi $S \cdot E$ là đối tích của các bản sao của $E$, một bản cho mỗi $s \in S$, nếu đối tích này tồn tại. Một cấu xạ $S \cdot E \to Z$ là một họ cấu xạ $v_s \colon E \to Z$, nên
$$ \mathcal{E}(S \cdot E, Z) \cong \mathsf{Set}(S, \mathcal{E}(E, Z)) . $$ {#eq:cody-copower}
Với $\mathcal{E} = \mathsf{Set}$, $S \cdot E$ là $S \times E$.

::: theorem thm:cody-co-yoneda (Bổ đề đối Yoneda)
Cho $\mathcal{C}$ là một phạm trù nhỏ địa phương và $a$ là một vật của $\mathcal{C}$.

1. Cho $F \colon \mathcal{C} \to \mathsf{Set}$ là một hàm tử. Các ánh xạ $\mathcal{C}(x, a) \times F(x) \to F(a)$, $(h, s) \mapsto h s$, tạo thành một đối nêm phổ dụng. Vậy
$$ F(a) \cong \int^x \mathcal{C}(x, a) \times F(x) . $$ {#eq:cody-co-yoneda}
2. Tổng quát hơn, cho $F \colon \mathcal{C} \to \mathcal{E}$ là một hàm tử sao cho các đối tích $\mathcal{C}(x, a) \cdot F(y)$ tồn tại. Khi đó $F(a) \cong \int^x \mathcal{C}(x, a) \cdot F(x)$, trong đó thành phần của $h \colon x \to a$ là $F(h) \colon F(x) \to F(a)$.
3. Với $F \colon \mathcal{C} \to \mathsf{Set}$, các ánh xạ $F(a) \to \mathsf{Set}(\mathcal{C}(a, x), F(x))$, $s \mapsto (h \mapsto h s)$, tạo thành một nêm phổ dụng. Vậy
$$ F(a) \cong \int_x \mathsf{Set}(\mathcal{C}(a, x), F(x)) . $$ {#eq:cody-yoneda-end}

Tất cả các đẳng cấu này đều tự nhiên theo $a$ và theo $F$.
:::

Phần 1 là **bổ đề đối Yoneda**. Phần 3 là bổ đề Yoneda, viết như một mút.

::: proof
*Phần 2.* Một đối nêm từ $\mathcal{C}(-, a) \cdot F$ tới $Z$ là một họ cấu xạ $v_{x, h} \colon F(x) \to Z$, một cấu xạ cho mỗi $h \colon x \to a$. Điều kiện đối nêm cho $g \colon x \to x'$ và $h \colon x' \to a$ là
$$ v_{x, h \circ g} = v_{x', h} \circ F(g) . $$ {#eq:cody-co-yoneda-cowedge}
Họ $v_{x, h} = F(h)$ thỏa mãn điều kiện này. Bây giờ cho $v$ là một đối nêm bất kỳ. Ta cần chứng minh rằng có đúng một $u \colon F(a) \to Z$ sao cho $u \circ F(h) = v_{x, h}$ với mọi $h$. Với $h = 1_a$ điều này nói rằng $u = v_{a, 1}$, nên có nhiều nhất một $u$. Ngược lại, $u = v_{a, 1}$ thỏa mãn yêu cầu: @eq:cody-co-yoneda-cowedge với $x' = a$ và cấu xạ đồng nhất thay cho $h$ cho $v_{x, g} = v_{a, 1} \circ F(g)$ với mỗi $g \colon x \to a$.

*Phần 1* là phần 2 với $\mathcal{E} = \mathsf{Set}$.

*Phần 3.* Tập $\mathsf{Set}(\mathcal{C}(a, x), F(x))$ là tập hom của @prop:kan-end-nat cho các hàm tử $\mathcal{C}(a, -)$ và $F$. Chứng minh ở đó vẫn đúng mỗi khi các phép biến đổi tự nhiên tạo thành một tập hợp. Theo bổ đề Yoneda (@thm:yon-lemma), điều này đúng ở đây, và $s \mapsto (h \mapsto h s)$ là một song ánh từ $F(a)$ tới tập các phép biến đổi đó.

*Tính tự nhiên* suy ra từ $k (h s) = (k h) s$ với $k \colon a \to a'$, và từ $\theta(h s) = h \, \theta(s)$ với $\theta \colon F \Rightarrow F'$.
:::

Với một nhóm, $\mathcal{C} = \mathsf{B}G$, phần 1 nói rằng $G \times_G Y \cong Y$. Với một tiền bó $W$, bổ đề trên $\mathcal{C}^{\mathrm{op}}$ có dạng
$$ W(a) \cong \int^x W(x) \times \mathcal{C}(a, x) . $$ {#eq:cody-co-yoneda-presheaf}
Vậy mỗi tiền bó được dán từ các tiền bó biểu diễn được, như trong @thm:kan-density.

## Các quy tắc tính

Ta giả sử tất cả các mút và đối mút đều tồn tại.

1. *Hom.* $\mathcal{E}(X, \int_c T) \cong \int_c \mathcal{E}(X, T)$ và $\mathcal{E}(\int^c T, X) \cong \int_c \mathcal{E}(T, X)$ (@prop:cody-hom).
2. *Thứ tự.* Hai mút có thể đổi chỗ cho nhau, và hai đối mút cũng vậy (@thm:cody-fubini).
3. *Đối giới hạn.* Một hàm tử bảo toàn các đối giới hạn thì bảo toàn các đối mút (@prop:cody-existence). Vậy $S \times -$ và $S \cdot -$ bảo toàn các đối mút. Hàm tử thứ hai là một đối tích của các hàm tử đồng nhất, và các đối giới hạn giao hoán với nhau (@cor:lim-commute).
4. *Yoneda.* Một hàm tử hom dưới dấu tích phân có thể được bỏ đi (@thm:cody-co-yoneda).
5. *Tính tự nhiên.* Nếu $T \cong T'$ như các hàm tử, thì chúng có cùng các nêm sai khác đẳng cấu này, và vì vậy có các mút và đối mút đẳng cấu với nhau.
6. *Vật thử.* Nếu $\mathcal{E}(A, Z) \cong \mathcal{E}(B, Z)$ một cách tự nhiên theo $Z$, thì $A \cong B$ (@cor:yon-iso cho $\mathcal{E}^{\mathrm{op}}$).

::: proposition prop:cody-kan (Mở rộng Kan trái là đối mút)
Cho $K \colon \mathcal{C} \to \mathcal{D}$ và $F \colon \mathcal{C} \to \mathcal{E}$ là các hàm tử, trong đó $\mathcal{C}$ là phạm trù nhỏ, $\mathcal{D}$ là phạm trù nhỏ địa phương, còn $\mathcal{E}$ là phạm trù nhỏ địa phương và đối đầy đủ. Khi đó $L(d) = \int^c \mathcal{D}(K(c), d) \cdot F(c)$ là một mở rộng Kan trái của $F$ dọc theo $K$.
:::

::: proof
Đối ngẫu của phần 1 của @thm:cody-fubini làm cho $L$ thành một hàm tử. Cho $S \colon \mathcal{D} \to \mathcal{E}$ là một hàm tử. Theo @prop:kan-end-nat, quy tắc 1 và @eq:cody-copower,
$$ \begin{aligned} \operatorname{Nat}(L, S) &= \int_d \mathcal{E}\Bigl( \int^c \mathcal{D}(K(c), d) \cdot F(c), \, S(d) \Bigr) \cong \int_d \int_c \mathsf{Set}\bigl( \mathcal{D}(K(c), d), \mathcal{E}(F(c), S(d)) \bigr) \\ &\cong \int_c \int_d \mathsf{Set}\bigl( \mathcal{D}(K(c), d), \mathcal{E}(F(c), S(d)) \bigr) \cong \int_c \mathcal{E}(F(c), S(K(c))) = \operatorname{Nat}(F, S \circ K) . \end{aligned} $$
Dòng thứ hai dùng @eq:cody-interchange, rồi dùng @eq:cody-yoneda-end cho hàm tử $d \mapsto \mathcal{E}(F(c), S(d))$ và vật $K(c)$.

Nếu $\mathcal{D}$ lớn, ta phải chứng minh rằng các mút này tồn tại. Với mọi $c'$ và $c$, mút $\int_d \mathsf{Set}(\mathcal{D}(K(c), d), \mathcal{E}(F(c'), S(d)))$ tồn tại theo @eq:cody-yoneda-end, và nó là $\mathcal{E}(F(c'), S(K(c)))$. Các mút trên $c$ tồn tại vì $\mathcal{C}$ nhỏ. Vậy ta áp dụng được phần 3 của @thm:cody-fubini: mút kép ở đầu dòng thứ hai tồn tại, và do đó mút kép ở cuối dòng thứ nhất cũng tồn tại. Các phần tử của nó là các phép biến đổi tự nhiên $L \Rightarrow S$, như trong chứng minh của @prop:kan-end-nat, nên các phép biến đổi này tạo thành một tập hợp.

Song ánh này là tự nhiên theo $S$. Với $S = L$, cho $\eta \colon F \Rightarrow L \circ K$ là ảnh của $1_L$. Theo tính tự nhiên, $\beta \colon L \Rightarrow S$ được gửi tới $\beta K \circ \eta$. Vậy mỗi $\alpha \colon F \Rightarrow S \circ K$ là $\beta K \circ \eta$ với đúng một $\beta$, và đó chính là @def:kan-left.
:::

Với các tập hợp, đây là @prop:kan-coend-formula.

::: check chk:cody-co-yoneda
1. Trong ví dụ có một mũi tên, tính $\int^x \mathcal{C}(x, 0) \times F(x)$ bằng cách liệt kê các cặp.
2. Cặp có cấu xạ đồng nhất nào nằm trong lớp của $(h, s)$ trong @eq:cody-co-yoneda?
3. Cho $S$ là một tập hợp và $\mathcal{C}$ là một phạm trù nhỏ. Dùng các quy tắc để chứng minh $\mathsf{Set}(\int^x \mathcal{C}(x, a), S) \cong S$. $\int^x \mathcal{C}(x, a)$, đối mút của một hàm tử không phụ thuộc vào biến hiệp biến, là gì?
:::
