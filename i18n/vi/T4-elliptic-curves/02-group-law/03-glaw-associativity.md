---
title: Tính kết hợp
source: content/T4-elliptic-curves/02-group-law/03-glaw-associativity.md
source_hash: "ba68bf75"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:glaw-group-law còn bỏ ngỏ một luật: $(P + Q) + R = P + (Q + R)$. Hai vế được dựng từ các đường thẳng khác nhau, và hình vẽ không cho biết chúng kết thúc tại cùng một điểm.

Trong suốt mục này, $E$ là đường bậc ba không kỳ dị $y^2 = x^3 + ax + b$ trên $K$, với phương trình xạ ảnh $F_E = 0$, trong đó $F_E = y^2z - x^3 - axz^2 - bz^3$.

## Kế hoạch

1. Vì $A + B = O * (A * B)$, chỉ cần chứng minh
$$ (P + Q) * R = P * (Q + R) . $$ {#eq:glaw-assoc-star}
2. Chứng minh @eq:glaw-assoc-star khi chín điểm dựng từ $P$, $Q$, $R$ phân biệt.
3. Mở rộng cho mọi bộ ba trên $\mathbb{C}$ nhờ tính liên tục.
4. Mở rộng cho mọi trường.

## Dạng và điểm

Một *dạng* bậc $d$ là một đa thức thuần nhất bậc $d$ theo $x, y, z$. Các dạng bậc $d$ trên $K$, cùng với 0, tạo thành một không gian vectơ $S_d$, và $\dim S_1 = 3$, $\dim S_2 = 6$, $\dim S_3 = 10$. Việc triệt tiêu tại một điểm là một điều kiện tuyến tính. Với các điểm $P_1, \dots, P_n$, viết $S_d(P_1, \dots, P_n)$ cho tập các dạng bậc $d$ triệt tiêu tại tất cả các điểm đó. Nó có số chiều ít nhất là $\dim S_d - n$.

::: lemma lem:glaw-line-divides (Một dạng có quá nhiều không điểm trên một đường thẳng)
Cho $L$ là một dạng tuyến tính khác không, và cho $G$ là một dạng bậc $d$ triệt tiêu tại $d + 1$ điểm phân biệt của đường thẳng $L = 0$. Khi đó $G = L \cdot H$ với một dạng $H$ bậc $d - 1$.
:::

::: proof
Đổi tọa độ để $L = z$, và viết $G = z H + G_0(x, y)$. Trên đường thẳng $z = 0$, $G$ trùng với dạng hai biến $G_0$ bậc $d$, và dạng này có $d + 1$ không điểm. Vậy $G_0 = 0$.
:::

Vậy một đường thẳng không phải là một thành phần của $E$ cắt $E$ tại nhiều nhất ba điểm.

::: lemma lem:glaw-conic-five (Năm điểm xác định một cônic)
Cho $P_1, \dots, P_5$ là các điểm phân biệt của $\mathbb{P}^2(K)$, không có bốn điểm nào trên một đường thẳng. Khi đó $S_2(P_1, \dots, P_5)$ có số chiều 1: có đúng một cônic đi qua năm điểm này.
:::

::: proof
Số chiều ít nhất là $6 - 5 = 1$; ta chỉ ra rằng nó nhiều nhất là 1.

Trước hết giả sử $P_1$, $P_2$, $P_3$ nằm trên một đường thẳng $L$, và gọi $M$ là đường thẳng qua $P_4$ và $P_5$. Theo @lem:glaw-line-divides, mọi $Q$ đều có dạng $L \cdot M'$, và khi đó $M'$ là một bội của $M$.

Tiếp theo giả sử không có ba điểm nào thẳng hàng, và $Q_1$, $Q_2$ độc lập. Một tổ hợp $Q$ nào đó triệt tiêu tại một điểm thứ ba của đường thẳng $L$ qua $P_1$ và $P_2$, nên $Q = L \cdot M$, và $P_3$, $P_4$, $P_5$ nằm trên $M = 0$, mâu thuẫn.
:::

::: lemma lem:glaw-eight-points (Tám điểm áp đặt các điều kiện độc lập)
Cho $P_1, \dots, P_8$ là các điểm phân biệt của $\mathbb{P}^2(K)$, không có bốn điểm nào trên một đường thẳng và không có bảy điểm nào trên một cônic. Khi đó $S_3(P_1, \dots, P_8)$ có số chiều 2.
:::

::: proof
Ánh xạ thế giá trị $S_3 \to K^8$ có hạt nhân số chiều $10 - 8 = 2$ nếu nó là toàn ánh. Nó là toàn ánh nếu với mỗi $j$ có một đường bậc ba triệt tiêu tại bảy điểm còn lại nhưng không triệt tiêu tại $P_j$.

Cố định $j$, viết $S = P_j$, và gọi các điểm còn lại là $R_1, \dots, R_7$. Giả sử mọi đường bậc ba qua $R_1, \dots, R_7$ đều triệt tiêu tại $S$. Với một cặp $\{a, b\}$, gọi $L_{ab}$ là đường thẳng qua $R_a$ và $R_b$, và gọi $Q_{ab}$ là cônic qua năm điểm $R_k$ còn lại, có được từ @lem:glaw-conic-five. Đường bậc ba $L_{ab} Q_{ab}$ triệt tiêu tại cả bảy điểm $R_k$, nên $S$ nằm trên $L_{ab}$ hoặc trên $Q_{ab}$.

Nếu $S$ nằm trên $L_{1b}$ và trên $L_{1c}$ với $b \ne c$ thì cả hai đường thẳng đều đi qua $R_1$ và $S$. Khi đó $R_1$, $R_b$, $R_c$, $S$ sẽ là bốn điểm trên một đường thẳng. Vậy $S$ nằm trên $Q_{1b}$ với ít nhất năm giá trị của $b$; lấy hai trong số đó, $b$ và $c$. Cả hai cônic đều chứa $S$ và bốn điểm $R_k$ với $k \ne 1, b, c$, nên $Q_{1b} = Q_{1c}$ theo @lem:glaw-conic-five. Cônic này chứa $S$ và $R_2, \dots, R_7$, tức là bảy trong tám điểm, mâu thuẫn.
:::

## Định lý của Cayley và Bacharach

::: theorem thm:glaw-cayley-bacharach (Cayley-Bacharach cho các đường bậc ba ở vị trí tổng quát)
Cho $F_1$ và $F_2$ là các dạng bậc ba trên $K$, không dạng nào là bội vô hướng của dạng kia. Giả sử cả hai triệt tiêu tại chín điểm phân biệt $P_1, \dots, P_9$ của $\mathbb{P}^2(K)$, không có bốn điểm nào trên một đường thẳng và không có bảy điểm nào trên một cônic. Khi đó mọi dạng bậc ba triệt tiêu tại $P_1, \dots, P_8$ cũng triệt tiêu tại $P_9$.
:::

::: proof
Theo @lem:glaw-eight-points, $S_3(P_1, \dots, P_8)$ có số chiều 2. Nó chứa hai dạng độc lập $F_1$ và $F_2$, nên chúng sinh ra nó. Một đường bậc ba $G$ qua $P_1, \dots, P_8$ có dạng $\alpha F_1 + \beta F_2$, và cả hai số hạng đều triệt tiêu tại $P_9$.
:::

Đây là **định lý Cayley-Bacharach** cho các đường bậc ba phẳng: khi hai đường bậc ba cắt nhau tại chín điểm, mọi đường bậc ba qua tám điểm trong số đó đều đi qua điểm thứ chín. @exr:glaw-cayley-bacharach-distinct chỉ ra rằng các giả thiết về đường thẳng và cônic luôn đúng khi hai đường bậc ba không có thành phần chung.

## Tính kết hợp ở vị trí tổng quát

Lấy $P, Q, R \in E(K)$ (@fig:glaw-associativity). Sáu đường thẳng tham gia, ba đường cho mỗi vế của @eq:glaw-assoc-star.

| đường thẳng | ba điểm của nó trên $E$ | đường thẳng | ba điểm của nó trên $E$ |
|:---|:---|:---|:---|
| $\ell_1$ | $P$, $Q$, $P * Q$ | $m_1$ | $Q$, $R$, $Q * R$ |
| $\ell_2$ | $P + Q$, $R$, $X$ | $m_2$ | $P * Q$, $O$, $P + Q$ |
| $\ell_3$ | $Q * R$, $O$, $Q + R$ | $m_3$ | $P$, $Q + R$, $Y$ |

Ở đây $X = (P + Q) * R$ và $Y = P * (Q + R)$ là hai vế của @eq:glaw-assoc-star.

::: figure fig:glaw-associativity {fig=t4-glaw-associativity width=0.95}
Hai vế của luật kết hợp trên đường bậc ba thực $y^2 = x^3 - 2x + 2$. Bên trái: $P + Q$ rồi $(P + Q) + R$. Bên phải: $Q + R$ rồi $P + (Q + R)$. Cả hai cách dựng kết thúc tại cùng một điểm, được vẽ to hơn.
:::

Giả sử chín điểm $P$, $Q$, $R$, $P * Q$, $P + Q$, $Q * R$, $Q + R$, $O$, $X$ phân biệt. Áp dụng @thm:glaw-cayley-bacharach với $F_1 = F_E$, với $F_2 = \ell_1 \ell_2 \ell_3$, và với $X$ là điểm thứ chín.

- Mỗi điểm trong chín điểm nằm trên một $\ell_i$ nào đó, nên $F_2$ triệt tiêu tại cả chín điểm, như $F_E$.
- $F_E$ không có nhân tử tuyến tính $L$, vì đường thẳng $L = 0$ sẽ cắt phần còn lại của $E$ tại một điểm kỳ dị. Vậy $F_2$ không là bội của $F_E$, và $E$ bất khả quy.
- Không có bốn điểm nào trong chín điểm nằm trên một đường thẳng, vì một đường thẳng cắt $E$ tại nhiều nhất ba điểm.
- Không có bảy điểm nào nằm trên một cônic. Theo @prop:cubc-bezout-conic trên $\overline{K}$, hoặc theo @thm:cubc-line-cubic với một cặp đường thẳng, một cônic như vậy sẽ có chung một thành phần với đường cong bất khả quy $E$.

Bây giờ lấy $G = m_1 m_2 m_3$, dạng này triệt tiêu tại tám điểm đầu tiên (@fig:glaw-nine-points). Định lý cho $G(X) = 0$. Đường thẳng $m_1$ chỉ cắt $E$ tại $Q$, $R$ và $Q * R$, nên $X$ không nằm trên $m_1$, và tương tự không nằm trên $m_2$. Vậy $X$ nằm trên $m_3$, mà các điểm của nó trên $E$ là $P$, $Q + R$ và $Y$. Vì $X \ne P$ và $X \ne Q + R$, ta được $X = Y$.

::: figure fig:glaw-nine-points {fig=t4-glaw-nine-points width=0.8}
Chín điểm trong lập luận Cayley-Bacharach cho bộ ba của @fig:glaw-associativity. Các đường liền $\ell_1$, $\ell_2$, $\ell_3$ đi qua cả chín điểm. Các đường nét đứt $m_1$, $m_2$, $m_3$ đi qua tám điểm đầu tiên, và do đó cũng đi qua điểm thứ chín $X$. Các đường thẳng qua $O$ là các đường thẳng đứng.
:::

## Các trường hợp suy biến

Chín điểm có thể trùng nhau, chẳng hạn khi $P = Q$, và khi đó lập luận không còn đúng.

Trên $\mathbb{C}$, xuyến giải quyết mọi trường hợp. Đặt $g_2 = -4a$ và $g_3 = -4b$. Ánh xạ $(x, y) \mapsto (x, 2y)$ biến $E$ lên $y^2 = 4x^3 - g_2x - g_3$ và biến đường thẳng thành đường thẳng. Theo @thm:ell-uniformization và @eq:ell-group-law, $z \mapsto (\wp(z), \wp'(z))$ là một đẳng cấu nhóm từ $\mathbb{C}/\Lambda$ lên đường cong này với luật dây cung và tiếp tuyến. Vậy luật trên $E(\mathbb{C})$ có tính kết hợp.

Trong đặc số 0, các hệ số và tọa độ của $P$, $Q$, $R$ sinh ra một trường nhúng được vào $\mathbb{C}$. Các công thức của @prop:glaw-formulas giao hoán với các phép nhúng, nên luật này đúng trong $E(K)$.

Trong đặc số $p$, ta đi qua các công thức. Ở vị trí tổng quát, mỗi vế của @eq:glaw-assoc-star là một hàm hữu tỉ với hệ số nguyên theo $a$, $b$ và tọa độ của $P$, $Q$, $R$. Một hệ đại số máy tính thấy rằng hiệu của chúng triệt tiêu theo môđulô các quan hệ $y_i^2 = x_i^3 + ax_i + b$. *Phép kiểm tra ký hiệu* này có hệ số nguyên, nên nó đúng trong mọi đặc số. Các trường hợp suy biến cần những đồng nhất thức cùng loại, và ta bỏ qua chúng. [@silverman2009, Proposition III.3.4(e)] chứng minh tính kết hợp trong mọi trường hợp và mọi đặc số.

::: pitfall pit:glaw-assoc-numbers (Một nghìn phép kiểm tra không phải là một chứng minh)
@exr:glaw-assoc-thousand kiểm tra luật kết hợp cho 1000 bộ ba điểm hữu tỉ với số học chính xác. Một phép thử như vậy tìm ra ngay một lỗi trong công thức, nhưng nó không chứng minh được gì về các bộ ba mà nó bỏ qua.
:::

::: check chk:glaw-associativity
1. Vì sao $(P + Q) * R = P * (Q + R)$ kéo theo $(P + Q) + R = P + (Q + R)$?
2. Những điểm nào trong chín điểm nằm trên $\ell_2$, và những điểm nào nằm trên $m_3$?
3. Vì sao không thể có một đường thẳng qua bốn trong chín điểm?
:::
