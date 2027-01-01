---
title: "Cùng vành đó bằng hình vẽ"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/05-dsrg-drawing.md
source_hash: "d01ad414"
translator: agent
reviewed_by: ""
---

Vành chia của mục trước được làm từ các ánh xạ. Bây giờ ta quay lại tờ giấy và tìm cùng vành đó bằng một cây thước. Tổng đã được vẽ trong @sec:dsrg-opening. Một tích được vẽ theo cùng cách đó, với một phép kéo giãn thay cho một phép dịch.

Cho $m$ và $l$ là hai đường thẳng của một mặt phẳng, và $X = m \cap l$. Chọn hai điểm $O \ne I$ của $m$ không phải là $X$. Cho $m^*$ là tập mọi điểm của $m$ trừ $X$. Với $A, B \in m^*$ và một điểm phụ $P$ không nằm trên $m$ và không nằm trên $l$, ta vẽ hai điểm của $m$.

Tổng $S$ của $A$ và $B$:
$$ Y = OP \cap l, \quad Q = PX \cap AY, \quad Z = PB \cap l, \quad S = QZ \cap m . $$ {#eq:dsrg-sum}
Tích $S$ của $A$ và $B$:
$$ W = IP \cap l, \quad Q = OP \cap BW, \quad Z = PA \cap l, \quad S = QZ \cap m . $$ {#eq:dsrg-product}

Với $l$ ở vô cực, phép dựng thứ hai vẽ một đường song song với $IP$ qua $B$, rồi vẽ một đường song song với $PA$ qua $Q$. Trên giấy, các tam giác $OIP$ và $OBQ$ đồng dạng, với tỉ số $b$. Vậy $Q$ là $P$ được kéo giãn theo hệ số $b$, và $S$ là $A$ được kéo giãn theo hệ số $b$. Đây là số $ab$. @fig:dsrg-product cho thấy các bước với các số $2$ và $3$.

::: example ex:dsrg-two-times-three (Hai nhân ba)
Cho $m$ là trục $x$ với $O = (0, 0)$, $I = (1, 0)$, $A = (2, 0)$ và $B = (3, 0)$, và chọn $P = (0, 1)$. Đường thẳng $IP$ là $x + y = 1$. Đường song song với nó qua $B$ là $x + y = 3$, và đường này cắt $OP$ tại $Q = (0, 3)$. Đường thẳng $PA$ là $x + 2y = 2$. Đường song song với nó qua $Q$ là $x + 2y = 6$, và đường này cắt $m$ tại $S = (6, 0)$. Vậy $2 \cdot 3 = 6$.

Với phép cộng và cùng điểm $P$, đường thẳng $AY$ là $x = 2$, và $Q = (2, 1)$. Đường thẳng $PB$ là $x + 3y = 3$. Đường song song với nó qua $Q$ là $x + 3y = 5$, nên $S = (5, 0)$ và $2 + 3 = 5$.
:::

::: figure fig:dsrg-product {fig=g25-dsrg-product width=0.8}
Tích của $A = 2$ và $B = 3$ trên đường thẳng $m$, với điểm phụ $P$. Đường thẳng $BQ$ song song với $IP$, và $QS$ song song với $PA$. Điểm $S$ là $6$.
:::

::: proposition prop:dsrg-drawing (Tổng và tích bằng hình vẽ) {lean="none: this library has not stated it yet"}
Cho $\Pi$ là một mặt phẳng Desargues, với $m$, $l$, $O$ và $I$ như trên.

1. Các điểm @eq:dsrg-sum và @eq:dsrg-product không phụ thuộc vào điểm phụ $P$. Ta viết chúng là $A + B$ và $A \cdot B$.
2. Với các phép toán này, $m^*$ là một vành chia. Phần tử không của nó là $O$ và phần tử đơn vị của nó là $I$. Vành này đẳng cấu với vành chia $D$ của @thm:dsrg-coordinates.
:::

::: proof
*Tổng.* Theo @lem:dsrg-translations, có đúng một $\tau \in T$ với $\tau(O) = A$. Phần tử này là $0$ hoặc có tâm $X$. Nó cố định $Y$ và đường thẳng $PX$. Vậy $\tau(P)$ nằm trên $PX$ và trên $\tau(OP) = \tau(OY) = AY$. Hai đường thẳng này khác nhau, vì $Y \ne X$, nên $\tau(P) = Q$. Đường thẳng $PB$ đi qua $Z$, nên $\tau(PB) = QZ$. Điểm $\tau(B)$ nằm trên đường thẳng này và trên $m$, nên nó là $S$. Vậy $S = \tau(B)$, và $P$ không đóng vai trò gì trong điều này.

*Tích.* Trước hết cho $B \ne O$. Theo @cor:dsrg-all, có một $\delta \in \Gamma(O, l)$ với $\delta(I) = B$. Phần tử này là duy nhất. Nó cố định $W$, nên $\delta(IP) = BW$. Nó cố định đường thẳng $OP$, nên $\delta(P) = OP \cap BW = Q$. Nó cố định $Z$, nên $\delta(PA) = QZ$. Điểm $\delta(A)$ nằm trên đường thẳng này và trên $m$, nên nó là $S$. Vậy $S = \delta(A)$ không phụ thuộc vào $P$. Nếu $B = O$, thì $Q = O$. Đường thẳng $OZ$ không phải là $m$, vì $Z \ne X$. Vậy $S = O$ với mỗi $P$.

*Vành.* Với $A \in m^*$, cho $\tau_A \in T_X$ là phần tử có $\tau_A(O) = A$, và đặt $e = \tau_I$. Theo @thm:dsrg-coordinates và chứng minh của nó, $T_X$ là một không gian vectơ phải có số chiều $1$ trên $D$. Vậy với mỗi $A \in m^*$, có đúng một $a \in D$ với $\tau_A = e a$, và $A \mapsto a$ là một song ánh từ $m^*$ tới $D$. Song ánh này biến $O$ thành $0$ và biến $I$ thành $1$. Ta đã thấy rằng $A + B = \tau_A(B) = \tau_A \tau_B (O)$. Vậy $\tau_{A + B} = \tau_A + \tau_B$, và $A + B$ được biến thành $a + b$.

Cho $B \ne O$ và $\delta$ như trên. Như trong @eq:dsrg-conjugate, $\delta \tau_A \delta^{-1}$ biến $O$ thành $\delta(A) = A \cdot B$. Vậy $\tau_{A \cdot B} = \kappa_\delta(\tau_A)$. Với $A = I$, điều này là $\kappa_\delta(e) = \tau_B = e b$, nên $\kappa_\delta$ là phần tử $b$ của $D = K^{\mathrm{op}}$. Khi đó
$$ \tau_{A \cdot B} = \tau_A b = (e a) b = e (ab) . $$ {#eq:dsrg-product-ring}
Vậy $A \cdot B$ được biến thành $ab$. Với $B = O$, cả hai đều là $0$.
:::

Trong $\mathbf{P}^2(D)$, lấy trục $x$ làm $m$, đường thẳng $z = 0$ làm $l$, và $O = (0, 0)$, $I = (1, 0)$ trong bản đồ $z = 1$. Khi đó $A = (a, 0)$ và $B = (b, 0)$ cho $A + B = (a + b, 0)$ và $A \cdot B = (ab, 0)$. Để thấy tích, lấy $P = (0, 1)$. Các điểm của đường thẳng $BW$ là $(b, 0) + (-1, 1) \lambda$, nên $Q = (0, b)$. Các điểm của đường thẳng $QZ$ là $(0, b) + (a, -1) \lambda$, và $\lambda = b$ cho $(ab, 0)$. Trên $\mathbb{H}$, các điểm $(i, 0)$ và $(j, 0)$ có tích $(k, 0)$ theo một thứ tự và $(-k, 0)$ theo thứ tự kia.

## Các luật dưới dạng hình

Bây giờ mỗi luật của một vành chia là một mệnh đề về điểm và đường thẳng. Một số luật đúng vì một phép cộng tuyến biến một hình thành một hình khác.

- *Tổng giao hoán*, vì $A + B = \tau_A \tau_B(O)$ và $T$ là nhóm abel. Nhóm $T$ là nhóm abel vì nó có các phép elation với các tâm khác nhau (@thm:plax-elation-group). Trong một mặt phẳng Pappus, một hình cho một chứng minh thứ hai (@exr:dsrg-commute-figure).
- *Tích có tính kết hợp*, vì $A \cdot B = \delta_B(A)$, trong đó $\delta_B \in \Gamma(O, l)$ biến $I$ thành $B$. Cả $\delta_{B \cdot C}$ và $\delta_C \delta_B$ đều biến $I$ thành $B \cdot C$, nên chúng bằng nhau.
- *Luật phân phối thứ nhất* là $(A + B) \cdot C = A \cdot C + B \cdot C$. Phép vị tự xạ ảnh $\delta_C$ cố định $O$ và biến $l$ và $m$ lên chính chúng. Vậy nó biến một hình của tổng @eq:dsrg-sum thành một hình khác, với $\delta_C(P)$ làm điểm phụ.
- *Luật phân phối thứ hai* là $A \cdot (B + C) = A \cdot B + A \cdot C$. Trong bản đồ, cho $\lambda$ là ánh xạ $(x, y) \mapsto (ax, y)$ với $a \ne 0$. Đây là một phép vị tự xạ ảnh với tâm $X$, và trục của nó là đường thẳng $x = 0$ qua $O$. Nó biến $l$ và $m$ lên chính chúng và cố định $O$. Vậy nó cũng biến một hình của tổng thành một hình khác, và trên $m$, nó là $B \mapsto A \cdot B$.

Vậy hai luật phân phối đến từ hai phép vị tự xạ ảnh khác nhau: một phép có tâm $O$, và phép kia có một trục qua $O$. Trong một mặt phẳng không phải là mặt phẳng Desargues, một trong hai luật có thể đúng và luật kia có thể sai. Chương 6 có các ví dụ. Tích giao hoán khi hai loại phép vị tự xạ ảnh này trùng nhau trên $m$. Nói chung, không phép cộng tuyến nào cho điều này, và mục sau tìm ra hình cho điều đó.

::: check chk:dsrg-drawing
1. Vẽ $3 \cdot 2$ với các điểm của @ex:dsrg-two-times-three và cùng điểm $P$. Bây giờ $Q$ là điểm nào?
2. Đường thẳng $m$ là trục $x$ trên $\mathbb{F}_5$, và $P = (0, 1)$. Tìm $Q$ và $S$ cho tích của $3$ và $4$.
3. Điểm $B$ nào có $A \cdot B = I$? Hãy nêu một cách vẽ bắt đầu từ $P$ và $A$.
:::
