---
title: Profunctor
source: content/F14-monoidal-categories/08-coends-day-convolution/05-cody-profunctors.md
source_hash: "130a5842"
translator: agent
reviewed_by: ""
---

Một quan hệ từ một tập $A$ tới một tập $B$ là một bảng các giá trị chân lý, và các quan hệ có thể hợp thành với nhau. Ta được gì nếu $A$ và $B$ là các phạm trù và các ô của bảng là các tập hợp?

## Hợp thành qua phạm trù ở giữa

::: definition def:cody-profunctor (Profunctor)
Cho $\mathcal{A}$ và $\mathcal{B}$ là các phạm trù. Một **profunctor** $P$ từ $\mathcal{A}$ tới $\mathcal{B}$ là một hàm tử $P \colon \mathcal{B}^{\mathrm{op}} \times \mathcal{A} \to \mathsf{Set}$. Một cấu xạ giữa các profunctor là một phép biến đổi tự nhiên. Cho $Q$ là một profunctor từ $\mathcal{B}$ tới $\mathcal{C}$, và cho $\mathcal{B}$ là phạm trù nhỏ. Hợp thành $Q \circ P$ là profunctor từ $\mathcal{A}$ tới $\mathcal{C}$ với
$$ (Q \circ P)(c, a) = \int^b Q(c, b) \times P(b, a) . $$ {#eq:cody-profunctor}
Với một phạm trù nhỏ địa phương $\mathcal{A}$, profunctor $H_{\mathcal{A}}(a', a) = \mathcal{A}(a', a)$ từ $\mathcal{A}$ tới $\mathcal{A}$ là đơn vị.
:::

Hãy hình dung $p \in P(b, a)$ như một mũi tên từ $b$ tới $a$. Với $g \colon b' \to b$ và $f \colon a \to a'$ ta có $p g \in P(b', a)$ và $f p \in P(b, a')$. Các phần tử của một hợp thành là các $q \otimes p$, mỗi phần tử gồm hai mũi tên $q \in Q(c, b)$ và $p \in P(b, a)$ gặp nhau tại $b$. Quy tắc là
$$ g q \otimes p = q \otimes p g \qquad \text{với } g \colon b \to b' , \; q \in Q(c, b) , \; p \in P(b', a) . $$ {#eq:cody-profunctor-rule}
Vậy một cấu xạ của $\mathcal{B}$ ở giữa có thể chuyển sang bên này hoặc bên kia (@fig:cody-profunctor). Phạm trù ở giữa phải nhỏ, vì đối mút của một họ lớn các tập hợp không nhất thiết là một tập hợp.

::: figure fig:cody-profunctor {fig=f14-cody-profunctor width=0.9}
Hợp thành của hai profunctor. Một cấu xạ $g \colon b \to b'$ nối $q$ với $p$. Đường qua $b$ và đường qua $b'$ cho cùng một phần tử của hợp thành.
:::

::: example ex:cody-relations (Quan hệ và ma trận)
Cho $A = \{1, 2\}$, $B = \{u, v, w\}$ và $C = \{x, y\}$ là các tập hợp, xem như các phạm trù chỉ có các cấu xạ đồng nhất. Cho các tập của $P$ và $Q$ có các kích thước
$$ P = \begin{pmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{pmatrix} \begin{matrix} u \\ v \\ w \end{matrix} \, , \qquad Q = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} \begin{matrix} x \\ y \end{matrix} \, , $$
trong đó $P$ có các cột $1, 2$ và $Q$ có các cột $u, v, w$. Phạm trù ở giữa không có cấu xạ nào để dán, nên @eq:cody-profunctor là một hợp rời theo $b$, và các kích thước nhân với nhau như các ma trận. Tích $Q P$ có các hàng $2, 1$ và $0, 1$. Số $2$ đếm các đường từ $x$ tới $1$, qua $u$ và qua $v$.

Một quan hệ chỉ biết là có đường hay không. Với các giá trị chân lý thay cho các tập hợp, "và" thay cho tích và "hoặc" thay cho đối tích, đối mút trở thành $\bigvee_b ( Q(c, b) \wedge P(b, a) )$, tức là hợp thành quen thuộc của các quan hệ. Ở đây nó có các hàng $1, 1$ và $0, 1$.
:::

Các song môđun là phiên bản cộng tính. Với các vành $R$ và $S$, xem như các phạm trù có một vật, một profunctor cộng tính từ $R$ tới $S$ là một nhóm với hai tác động giao hoán với nhau, của $R$ từ bên trái và của $S$ từ bên phải. Phép hợp thành là tích tensor trên vành ở giữa.

::: proposition prop:cody-composition (Hợp thành của các profunctor)
Cho $\mathcal{A}$, $\mathcal{B}$, $\mathcal{C}$ và $\mathcal{D}$ là các phạm trù nhỏ, và cho $P$, $Q$, $R$ là các profunctor từ $\mathcal{A}$ tới $\mathcal{B}$, từ $\mathcal{B}$ tới $\mathcal{C}$ và từ $\mathcal{C}$ tới $\mathcal{D}$. Các quy tắc $(r \otimes q) \otimes p \mapsto r \otimes (q \otimes p)$, $g \otimes p \mapsto p g$ và $p \otimes f \mapsto f p$ xác định các đẳng cấu $\alpha \colon (R \circ Q) \circ P \to R \circ (Q \circ P)$, $\lambda \colon H_{\mathcal{B}} \circ P \to P$ và $\rho \colon P \circ H_{\mathcal{A}} \to P$, tự nhiên theo $P$, $Q$ và $R$. Chúng thỏa mãn ngũ giác và tam giác. Nói riêng, các profunctor từ $\mathcal{A}$ tới $\mathcal{A}$ tạo thành một phạm trù monoidal với tích $\circ$ và đơn vị $H_{\mathcal{A}}$.
:::

::: proof
Theo @eq:cody-product-rule và đối ngẫu của @thm:cody-fubini, cả $((R \circ Q) \circ P)(d, a)$ và $(R \circ (Q \circ P))(d, a)$ đều là đối mút của $R(d, c) \times Q(c, b) \times P(b, a)$ trên $\mathcal{C} \times \mathcal{B}$, trong đó lớp của bộ ba $(r, q, p)$ lần lượt là $(r \otimes q) \otimes p$ và $r \otimes (q \otimes p)$. Điều này cho $\alpha$. Các ánh xạ $\lambda$ và $\rho$ là các đẳng cấu của @eq:cody-co-yoneda-presheaf và @eq:cody-co-yoneda.

Mỗi phần tử của một hợp thành của bốn profunctor có dạng $((s \otimes r) \otimes q) \otimes p$. Cả hai đường quanh ngũ giác đều gửi nó tới $s \otimes (r \otimes (q \otimes p))$. Với tam giác, lấy $(q \otimes g) \otimes p \in (Q \circ H_{\mathcal{B}}) \circ P$. Ánh xạ $\rho$ cho $g q \otimes p$. Ánh xạ $\alpha$, tiếp theo là $\lambda$, cho $q \otimes p g$. Hai kết quả bằng nhau theo @eq:cody-profunctor-rule.
:::

## Hàm tử xem như profunctor

Cũng như một ánh xạ giữa các tập hợp là một quan hệ đặc biệt, một hàm tử $F \colon \mathcal{A} \to \mathcal{B}$ cho một profunctor $F_*(b, a) = \mathcal{B}(b, F(a))$ từ $\mathcal{A}$ tới $\mathcal{B}$, và một profunctor theo chiều ngược lại, $F^*(a, b) = \mathcal{B}(F(a), b)$.

Một profunctor $L$ từ $\mathcal{A}$ tới $\mathcal{B}$ là *liên hợp trái* của một profunctor $R$ từ $\mathcal{B}$ tới $\mathcal{A}$ nếu có các cấu xạ $\eta \colon H_{\mathcal{A}} \to R \circ L$ và $\varepsilon \colon L \circ R \to H_{\mathcal{B}}$ sao cho các hợp thành
$$ L \to L \circ (R \circ L) \to (L \circ R) \circ L \to L , \qquad R \to (R \circ L) \circ R \to R \circ (L \circ R) \to R $$ {#eq:cody-profunctor-triangles}
là các cấu xạ đồng nhất. Hợp thành thứ nhất là $\lambda \circ (\varepsilon \circ 1) \circ \alpha^{-1} \circ (1 \circ \eta) \circ \rho^{-1}$, và hợp thành thứ hai là $\rho \circ (1 \circ \varepsilon) \circ \alpha \circ (\eta \circ 1) \circ \lambda^{-1}$. Hãy so sánh với @def:adj-unit-counit.

::: proposition prop:cody-representable (Cặp liên hợp của một hàm tử)
Cho $F \colon \mathcal{A} \to \mathcal{B}$ là một hàm tử giữa các phạm trù nhỏ. Khi đó $F_*$ là liên hợp trái của $F^*$. Với một hàm tử $G \colon \mathcal{B} \to \mathcal{C}$ tới một phạm trù nhỏ, $G_* \circ F_* \cong (G \circ F)_*$.
:::

::: proof
Bổ đề đối Yoneda cho $(F^* \circ F_*)(a', a) = \int^b \mathcal{B}(F(a'), b) \times \mathcal{B}(b, F(a)) \cong \mathcal{B}(F(a'), F(a))$. Ở đây $q \otimes p$ được gửi tới $p \circ q$. Cho $\eta$ gửi $f \in \mathcal{A}(a', a)$ tới $F(f)$, tức là tới $F(f) \otimes 1$. Cho $\varepsilon$ gửi $p \otimes q$, với $p \in \mathcal{B}(b', F(a))$ và $q \in \mathcal{B}(F(a), b)$, tới $q \circ p \in \mathcal{B}(b', b)$. Ánh xạ này được xác định tốt, vì $(q \circ F(f)) \circ p = q \circ (F(f) \circ p)$.

Cho $p \in F_*(b, a)$. Hợp thành thứ nhất gửi nó lần lượt tới $p \otimes 1_a$, tới $p \otimes (1_{F(a)} \otimes 1_{F(a)})$, tới $(p \otimes 1_{F(a)}) \otimes 1_{F(a)}$, tới $p \otimes 1_{F(a)}$ và tới $p$. Với $q \in F^*(a, b)$, hợp thành thứ hai cho $1_a \otimes q$, rồi $(1_{F(a)} \otimes 1_{F(a)}) \otimes q$, $1_{F(a)} \otimes (1_{F(a)} \otimes q)$, $1_{F(a)} \otimes q$ và $q$.

Với khẳng định cuối, $\int^b \mathcal{C}(c, G(b)) \times \mathcal{B}(b, F(a)) \cong \mathcal{C}(c, G(F(a)))$ theo @thm:cody-co-yoneda cho hàm tử $\mathcal{C}(c, G(-))$.
:::

Với các tập hợp, $F_*$ là đồ thị của ánh xạ $F$, và $F^*$ là đồ thị đó đọc theo chiều ngược lại. Có phải mỗi profunctor có liên hợp phải đều có dạng $F_*$ không? Điều này phụ thuộc vào các lũy đẳng (@sec:cody-karoubi).

::: check chk:cody-profunctors
1. Một profunctor từ phạm trù $\mathsf{1}$ có một vật và một cấu xạ tới $\mathcal{C}$ là gì? Một profunctor từ $\mathcal{C}$ tới $\mathsf{1}$ là gì, và hợp thành của hai profunctor đó, từ $\mathsf{1}$ tới $\mathsf{1}$, là gì?
2. Cho $G$ và $H$ là các nhóm. Một profunctor từ $\mathsf{B}G$ tới $\mathsf{B}H$ là gì?
3. Trong @ex:cody-relations, thêm một cấu xạ $u \to v$ vào $B$. Giả sử nó gửi phần tử của $Q(x, u)$ tới phần tử của $Q(x, v)$, và gửi phần tử của $P(v, 1)$ tới phần tử của $P(u, 1)$. Bây giờ kích thước của $(Q \circ P)(x, 1)$ là bao nhiêu?
:::
