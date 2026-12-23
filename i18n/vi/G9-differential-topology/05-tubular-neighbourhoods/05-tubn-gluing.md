---
title: "Vành cổ và phép dán"
source: content/G9-differential-topology/05-tubular-neighbourhoods/05-tubn-gluing.md
source_hash: "71b87bcf"
translator: agent
reviewed_by: ""
---

Có thể khâu hai mảnh vải với nhau dọc theo mép của chúng. Có thể dán hai đa tạp với nhau dọc theo biên của chúng, và mối nối biến mất. Để làm điều này, ta cần một dải dọc theo biên trông giống như một tích.

## Vành cổ

Cho $X$ là một đa tạp có biên $\partial X$, compact hoặc không compact. Một **vành cổ của biên** là một vi phôi $\kappa$ từ $\partial X \times [0, 1)$ lên một lân cận mở của $\partial X$ trong $X$ với $\kappa(y, 0) = y$ với mọi $y \in \partial X$. Với $y$ cố định, các đường cong $s \mapsto \kappa(y, s)$ bắt đầu tại biên và đi vào trong, như trong @fig:tubn-collar.

::: figure fig:tubn-collar {fig=g9-tubn-collar width=0.35}
Một vành cổ của một mặt có hai đường tròn biên. Các đường cong $s \mapsto \kappa(y, s)$ là các đường dòng của một trường vectơ hướng vào trong dọc theo biên. Các đường cong đóng là ảnh của $\partial X \times \{s\}$ với hai giá trị của $s$.
:::

::: theorem thm:tubn-collar (Định lý vành cổ) {lean="none: Mathlib không có vành cổ của biên của một đa tạp"}
Cho $X$ là một đa tạp có biên.

1. Biên có một vành cổ. Có thể chọn vành cổ có ảnh nằm trong một lân cận mở cho trước của $\partial X$.
2. Giả sử $\partial X$ compact, cho $\kappa_0$ và $\kappa_1$ là hai vành cổ, và cho $U$ là một lân cận mở của $\partial X$. Khi đó có một số $\delta > 0$ và một ánh xạ trơn $\Phi \colon X \times \mathbb{R} \to X$ với $\Phi_0 = \mathrm{id}$ và với $\Phi_1 \circ \kappa_0 = \kappa_1$ trên $\partial X \times [0, \delta]$. Mỗi $\Phi_t$ là một vi phôi của $X$ giữ cố định các điểm của $\partial X$ và các điểm ở ngoài một tập con compact của $U$.
:::

::: proof
*Phần 1.* Ta cần hai ánh xạ ở gần $\partial X$: một phép chiếu lên $\partial X$ và một độ cao trên $\partial X$.

*Phép chiếu.* Đa tạp $\partial X$ không có biên, nên theo @thm:msrd-whitney nó là một đa tạp con đóng của một $\mathbb{R}^K$ nào đó. Phép bao hàm của $\partial X$ vào $\mathbb{R}^K$ mở rộng được thành một ánh xạ trơn $J \colon X \to \mathbb{R}^K$. Trong một bản đồ vào một nửa không gian, hãy mở rộng nó sao cho nó là hằng theo tọa độ cuối, rồi cộng các mở rộng địa phương bằng một phân hoạch đơn vị. @sec:trnv-approximation giải thích tại sao $X$, kể cả biên của nó, có phân hoạch đơn vị. Với phép co rút $\rho$ của @lem:trnv-retraction, đặt $r = \rho \circ J$. Ánh xạ này được xác định và trơn trên một lân cận mở $O$ của $\partial X$, nó đi vào $\partial X$, và nó là ánh xạ đồng nhất trên $\partial X$.

*Độ cao.* Cho $(U_i, \varphi_i)$ là các bản đồ phủ $X$, và cho $(\psi_i)$ là một phân hoạch đơn vị phụ thuộc phủ này. Gọi $b_i$ là tọa độ cuối của $\varphi_i$ nếu $U_i$ gặp $\partial X$, và đặt $b_i = 1$ nếu không. Khi đó hàm
$$ b = \sum_i \psi_i b_i \colon X \to [0, \infty) $$ {#eq:tubn-height}
trơn, và $b = 0$ đúng tại các điểm của $\partial X$. Nếu $v$ là một vectơ hướng vào trong tại một điểm của $\partial X$ thì $db(v) = \sum \psi_i \, db_i(v) > 0$.

*Một vi phôi địa phương.* Đặt $G = (r, b) \colon O \to \partial X \times [0, \infty)$. Tại $y \in \partial X$, vi phân của $G$ là ánh xạ đồng nhất trên $T_y\partial X$, và nó biến một vectơ hướng vào trong thành một vectơ có thành phần cuối dương. Vậy nó là một đẳng cấu. Trong các bản đồ, $G$ mở rộng được thành một ánh xạ trơn giữa các tập mở của $\mathbb{R}^n$. Ở gần $y$, hàm $b$ đã mở rộng chỉ bằng không trên biên của nửa không gian, dương ở một phía và âm ở phía kia. Vậy theo định lý hàm ngược, $y$ có một lân cận mở $W_y \subseteq O$ trong $X$ mà $G$ là một vi phôi từ $W_y$ lên một tập con mở của $\partial X \times [0, \infty)$.

*Đơn ánh ở gần biên.* Chọn các tập compact $C_1, C_2, \dots$ phủ $\partial X$, sao cho mỗi điểm có một lân cận chỉ gặp hữu hạn tập trong số đó. Hãy chọn chúng đủ nhỏ để mỗi $C_j$ nằm trong một trong các tập $W_y$, và gọi tập này là $W_j$. Đặt
$$ O' = \{ x \in O : x \in W_j \text{ với mọi } j \text{ có } r(x) \in C_j \} . $$ {#eq:tubn-injective-near}
Phần bù của $O'$ trong $O$ là hợp của các tập đóng $r^{-1}(C_j) \setminus W_j$, và ở gần mỗi điểm chỉ có hữu hạn tập trong số đó. Vậy $O'$ mở, và nó chứa $\partial X$. Nếu $G(x) = G(x')$ với $x, x' \in O'$ thì $y = r(x) = r(x')$ nằm trong một $C_j$ nào đó, nên cả hai điểm nằm trong $W_j$, nơi $G$ là đơn ánh. Do đó $x = x'$, và $G$ là một vi phôi từ $O'$ lên một tập mở.

*Vành cổ.* Theo @lem:trnv-small-function trên $\partial X$, có một hàm trơn $\varepsilon \colon \partial X \to (0, \infty)$ sao cho $G(O')$ chứa mọi $(y, s)$ với $0 \leq s < \varepsilon(y)$. Đặt $\kappa(y, s) = (G|_{O'})^{-1}(y, \varepsilon(y) s)$ với $0 \leq s < 1$. Nếu cho trước một lân cận của $\partial X$, hãy thay $O$ bằng giao của $O$ với lân cận này.

*Phần 2.* Ta dùng kính hiển vi theo hướng của $s$. Khi $s$ nhỏ, đặt $\kappa_1^{-1}(\kappa_0(y, s)) = (p(y, s), q(y, s))$. Khi đó $p(y, 0) = y$ và $q(y, 0) = 0$, và $a(y) = \frac{\partial q}{\partial s}(y, 0)$ là số dương. Như trong @lem:tubn-microscope, các ánh xạ
$$ f_t(y, s) = \bigl( p(y, ts) , \ \tfrac1t \, q(y, ts) \bigr) \quad (0 < t \leq 1) , \qquad f_0(y, s) = (y, a(y)s) $$ {#eq:tubn-collar-microscope}
trơn theo $(y, s, t)$, kể cả tại $t = 0$. Chúng là các vi phôi từ $\partial X \times [0, \delta_1)$ lên các tập mở với một $\delta_1 > 0$ nào đó. Các ánh xạ $(y, s) \mapsto (y, ((1 - t) + t \, a(y)) s)$ dẫn từ ánh xạ đồng nhất đến $f_0$. Hãy chọn $\delta_1$ nhỏ đến mức mọi độ cao trên cả hai đường đi đều nhỏ hơn $1$, để $\kappa_1$ được xác định ở đó. Ta đi dọc theo hai đường đi này từ $f_1$ đến ánh xạ đồng nhất, với hàm bậc thang trơn $h$ trong mỗi phần. Việc này cho các ánh xạ $g_t$, $t \in \mathbb{R}$, trơn theo mọi biến, với $g_t = f_1$ khi $t \leq 0$ và $g_t(y, s) = (y, s)$ khi $t \geq 1$. Mọi $g_t$ đều giữ cố định các điểm $(y, 0)$.

Vận tốc của các điểm $\kappa_1(g_t(y, s))$ là một trường trơn $V_t$. Trường này được xác định trên một lân cận mở của tập compact $\partial X \times [0, 1]$ trong $X \times \mathbb{R}$, vì ánh xạ $(y, s, t) \mapsto (\kappa_1(g_t(y, s)), t)$ là một vi phôi lên một tập mở. Nó bằng không trên $\partial X$. Hãy nhân $V_t$ với một hàm trơn bằng $1$ ở gần $\partial X \times [0, 1]$ và có giá compact nằm trong lân cận này và trong $U \times \mathbb{R}$. Theo @lem:tubn-time-flow, trường mới có một dòng $\Phi$. Do $\partial X$ compact, một đường cong xuất phát tại một điểm $\kappa_0(y, s) = \kappa_1(g_0(y, s))$ với $s$ nhỏ sẽ ở lại, khi $0 \leq t \leq 1$, trong miền mà thừa số bằng $1$. Ở đó nó là $t \mapsto \kappa_1(g_t(y, s))$. Vậy $\Phi_1(\kappa_0(y, s)) = \kappa_1(y, s)$ khi $s$ nhỏ.
:::

Chứng minh cho thấy hai hình ảnh của cùng một đối tượng. Hàm $b$ của @eq:tubn-height là một độ cao, và các tập mức của nó ở gần $0$ là các bản sao của $\partial X$ trong vành cổ. @exr:tubn-collar-field dựng một vành cổ theo cách thứ hai, từ một trường hướng vào trong.

Một ứng dụng đầu tiên: phép bao hàm của $X \setminus \partial X$ vào $X$ là một tương đương đồng luân, vì ta có thể đẩy $X$ vào phần trong của nó dọc theo vành cổ.

## Dán hai đa tạp

Cho $X_1$ và $X_2$ là hai đa tạp có biên, có số chiều $n$, và cho $B_1 \subseteq \partial X_1$ và $B_2 \subseteq \partial X_2$ là các hợp của các thành phần. Cho $\varphi \colon B_1 \to B_2$ là một vi phôi. Trên hợp rời của $X_1$ và $X_2$, hãy đồng nhất mỗi $y \in B_1$ với $\varphi(y) \in B_2$. Không gian thương là
$$ X = X_1 \cup_\varphi X_2 , $$ {#eq:tubn-glued}
tức là kết quả của **phép dán theo biên** bằng $\varphi$. Ảnh của $B_1$ và $B_2$ là *mối nối* $B$.

::: proposition prop:tubn-gluing (Dán theo một biên) {lean="none: Mathlib không có vành cổ của biên của một đa tạp"}
Cho $\kappa_1$ và $\kappa_2$ là các vành cổ của $\partial X_1$ và $\partial X_2$.

1. Không gian $X$ là không gian Hausdorff và đếm được thứ hai, và $X_1$ cùng với $X_2$ là các không gian con đóng.
2. Trên $X$ có đúng một cấu trúc trơn sao cho $X_1 \setminus B_1$ và $X_2 \setminus B_2$ là các đa tạp con mở và
$$ \kappa(y, s) = \kappa_1(y, -s) \text{ khi } s \leq 0 , \qquad \kappa(y, s) = \kappa_2(\varphi(y), s) \text{ khi } s \geq 0 $$ {#eq:tubn-bicollar}
là một vi phôi từ $B_1 \times (-1, 1)$ lên một tập con mở. Biên của $X$ là $(\partial X_1 \setminus B_1) \sqcup (\partial X_2 \setminus B_2)$, và $X_1$ cùng với $X_2$ là các đa tạp con trơn có biên.
3. Giả sử $B_1$ compact, và cho $U$ là một lân cận của mối nối. Với hai cách chọn các vành cổ, có một phép đồng phôi $\Theta \colon X \to X$ là một vi phôi từ cấu trúc trơn thứ nhất đến cấu trúc trơn thứ hai. Nó biến $X_1$ thành $X_1$ và $X_2$ thành $X_2$, và nó là ánh xạ đồng nhất trên mối nối và ở ngoài $U$. Nếu $X$ có một định hướng thì $\Theta$ bảo toàn định hướng đó.
4. Giả sử $X_1$ và $X_2$ có định hướng. Khi đó $X$ có một định hướng mà hạn chế là các định hướng đã cho khi và chỉ khi $\varphi$ đảo ngược các định hướng biên.
:::

::: proof
*Phần 1.* Một tập con của $X$ là mở nếu giao của nó với $X_1$ và với $X_2$ đều mở. Ánh xạ $\kappa$ của @eq:tubn-bicollar là một song ánh lên một lân cận của $B$, và nó là một phép đồng phôi lên tập mở này, vì các hạn chế của nó trên $s \leq 0$ và $s \geq 0$ đều như vậy. Vậy $X$ là không gian Euclid địa phương dọc theo $B$. Hai điểm ở ngoài $B$ có các lân cận rời nhau. Với một điểm $\kappa(y, 0)$ và một điểm $x \notin B$, hãy lấy một tập $\kappa(N \times (-\varepsilon, \varepsilon))$ có bao đóng đủ nhỏ để không chứa $x$. Hai điểm của mối nối được tách bởi các tập $\kappa(N \times (-1, 1))$. Tập $X_1$ đóng, vì phần bù $X_2 \setminus B_2$ của nó mở, và tương tự $X_2$ đóng. Các cơ sở đếm được của ba tập mở $X_1 \setminus B_1$, $X_2 \setminus B_2$ và $\kappa(B_1 \times (-1, 1))$ cho một cơ sở đếm được của $X$.

*Phần 2.* Ba tập mở này phủ $X$, và mỗi tập có một cấu trúc trơn. Giao của tập thứ ba với tập thứ nhất là $\kappa(B_1 \times (-1, 0))$, và ở đó hai cấu trúc trùng nhau, vì $\kappa_1$ là một vi phôi. Điều tương tự đúng với tập thứ hai. Vậy chúng cùng nhau cho một cấu trúc trơn, và không có lựa chọn nào khác. Trong cấu trúc này, ở gần mối nối, $X_1$ là phần $s \leq 0$ của một tích.

*Phần 3.* Cho $\kappa_i'$ là lựa chọn thứ hai. Theo @thm:tubn-collar, có các vi phôi $\Theta_i$ của $X_i$ với $\Theta_i \circ \kappa_i = \kappa_i'$ ở gần $B_i$. Chúng giữ cố định các điểm của $\partial X_i$ và các điểm ở ngoài $U$. Để có điều này, hãy áp dụng định lý cho đa tạp con mở của $X_i$ thu được khi bỏ đi các thành phần biên khác, với biên là tập compact $B_i$. Khi đó $\Theta_1$ và $\Theta_2$ ghép lại thành một phép đồng phôi $\Theta$. Ở gần mối nối nó biến $\kappa(y, s)$ thành $\kappa'(y, s)$, nên nó là một vi phôi ở đó. Mỗi $\Theta_i$ là điểm cuối của một dòng bắt đầu từ ánh xạ đồng nhất, nên nó bảo toàn các định hướng.

*Phần 4.* Gọi $u$ là hướng $s$ tăng tại một điểm $y$ của mối nối, và cho $w = (w_1, \dots, w_{n-1})$ là một cơ sở của $T_yB_1$. Trong $X_1$, hướng $u$ hướng ra ngoài, nên theo @def:stk-boundary-orientation $(u, w)$ là cơ sở dương trong $X_1$ khi và chỉ khi $w$ là cơ sở dương trong $\partial X_1$. Trong $X_2$, hướng ra ngoài là $-u$. Vậy $(u, w)$ là cơ sở dương trong $X_2$ khi và chỉ khi $d\varphi(w)$ là cơ sở âm trong $\partial X_2$. Hai định hướng khớp nhau qua mối nối khi và chỉ khi $\varphi$ biến các cơ sở dương thành các cơ sở âm. Khi $n = 1$, điều tương tự đúng với dấu của các điểm thay cho các cơ sở.
:::

Cùng phép dựng và cùng chứng minh này áp dụng được nếu $B_1$ và $B_2$ là hai hợp rời nhau của các thành phần biên của một đa tạp.

Bản thân cấu trúc trơn phụ thuộc vào các vành cổ, chỉ có lớp của nó sai khác một vi phôi là không phụ thuộc. Chẳng hạn, hãy dán hai nửa hình trụ $S^1 \times [0, \infty)$ bằng ánh xạ đồng nhất của đường tròn, và ở một phía dùng vành cổ $\kappa_2(y, s) = (y + s, s)$, với góc $y$. Khi đó một đường thẳng, trên đó $y$ là hằng, không phải là một đường cong trơn tại mối nối. Ánh xạ $\Theta$ làm hình thẳng trở lại.

Nếu ta cắt một đa tạp thành hai mảnh thì phép dán cho lại đa tạp đó.

::: corollary cor:tubn-cut (Cắt rồi dán trở lại) {lean="none: Mathlib không có phép dán các đa tạp theo biên"}
Cho $M$ là một đa tạp không có biên, có số chiều $n$, và là hợp của hai tập con đóng $X_1$ và $X_2$. Giả sử cả hai là các đa tạp con có số chiều $n$ với cùng một biên $B = X_1 \cap X_2$, và giả sử $B$ compact. Khi đó $M$ vi phôi với $X_1 \cup_{\mathrm{id}} X_2$, qua một ánh xạ biến mỗi mảnh thành chính nó và là ánh xạ đồng nhất ở ngoài một lân cận cho trước của $B$. Nếu $M$ có định hướng thì ánh xạ này bảo toàn định hướng, trong đó $X_1$ và $X_2$ có các định hướng lấy từ $M$.
:::

::: proof
Tại mỗi điểm của $B$, các vectơ hướng vào trong $X_2$ tạo thành một tập lồi. Vậy một phân hoạch đơn vị cho một trường vectơ dọc theo $B$ hướng vào trong $X_2$ tại mọi điểm, và trường này tầm thường hóa phân thớ pháp của $B$. Theo @thm:tubn-tubular, có một ống $e \colon B \times (-1, 1) \to M$ mà các đường cong $s \mapsto e(y, s)$ của nó đi vào $X_2$ tại $s = 0$. Chúng không gặp lại $B$, nên $e(y, s)$ nằm trong $X_2$ khi và chỉ khi $s \geq 0$, và nằm trong $X_1$ khi và chỉ khi $s \leq 0$. Do đó $\kappa_1(y, s) = e(y, -s)$ và $\kappa_2(y, s) = e(y, s)$ là các vành cổ. Với các vành cổ này, $\kappa = e$ trong @eq:tubn-bicollar, và ánh xạ đồng nhất là một vi phôi từ $M$ lên $X_1 \cup_{\mathrm{id}} X_2$. Với các vành cổ khác, hãy lấy hợp của ánh xạ này với ánh xạ $\Theta$ của @prop:tubn-gluing. Ánh xạ đồng nhất và $\Theta$ đều bảo toàn định hướng.
:::

Nếu $M$ có biên và biên này không gặp $B$ thì cùng chứng minh đó áp dụng được trong $M \setminus \partial M$.

## Các ánh xạ dán khác nhau

::: proposition prop:tubn-isotopic-gluing (Các ánh xạ dán đẳng luân với nhau) {lean="none: Mathlib không có vành cổ của biên của một đa tạp"}
Cho $X_1$, $X_2$, $B_1$ và $B_2$ như trên, với $B_1$ compact, và cho $\varphi_0, \varphi_1 \colon B_1 \to B_2$ là các vi phôi.

1. Nếu $\varphi_0$ và $\varphi_1$ đẳng luân với nhau qua các vi phôi thì có một vi phôi từ $X_1 \cup_{\varphi_0} X_2$ lên $X_1 \cup_{\varphi_1} X_2$ là ánh xạ đồng nhất trên $X_1$ và ở ngoài một lân cận cho trước của $B_2$ trong $X_2$.
2. Cho $X_1'$, $X_2'$, $B_1'$ và $B_2'$ là một bộ dữ liệu thứ hai như thế, và cho $\varphi \colon B_1 \to B_2$ và $\varphi' \colon B_1' \to B_2'$ là các vi phôi. Cho $\alpha \colon X_1 \to X_1'$ và $\beta \colon X_2 \to X_2'$ là các vi phôi với $\alpha(B_1) = B_1'$ và $\beta(B_2) = B_2'$. Nếu $\varphi' \circ \alpha = \beta \circ \varphi$ trên $B_1$ thì $X_1 \cup_\varphi X_2$ và $X_1' \cup_{\varphi'} X_2'$ vi phôi với nhau. Nếu cả hai đa tạp này có định hướng, và $\alpha$ cùng với $\beta$ bảo toàn các định hướng, thì vi phôi đó cũng bảo toàn định hướng.
:::

::: proof
*Phần 1.* Cho $\varphi_t$ là phép đẳng luân, là hằng theo $t$ khi $t \leq 0$ và khi $t \geq 1$. Khi đó $\psi_t = \varphi_t \circ \varphi_0^{-1}$ là một phép đẳng luân của $B_2$ từ ánh xạ đồng nhất đến $\varphi_1 \circ \varphi_0^{-1}$. Cho $0 < \delta < 1$. Định nghĩa $\Psi \colon X_2 \to X_2$ trên vành cổ bởi
$$ \Psi(\kappa_2(y, s)) = \kappa_2\bigl( \psi_{2 - 3s/\delta}(y), \ s \bigr) \qquad \text{với } y \in B_2 , $$ {#eq:tubn-collar-twist}
và là ánh xạ đồng nhất ở những nơi khác. Trên mỗi bản sao của $B_2$ với $s \leq \delta/3$, ánh xạ này là $\varphi_1 \circ \varphi_0^{-1}$, và nó là ánh xạ đồng nhất khi $s \geq 2\delta/3$. Vậy $\Psi$ là một vi phôi của $X_2$. Ánh xạ đồng nhất của $X_1$ và $\Psi$ khớp với nhau: một điểm $y \in B_1$ được đồng nhất với $\varphi_0(y)$ ở đa tạp thứ nhất, và $\Psi(\varphi_0(y)) = \varphi_1(y)$ được đồng nhất với $y$ ở đa tạp thứ hai. Ở gần mối nối, ánh xạ này biến $\kappa_2(\varphi_0(y), s)$ thành $\kappa_2(\varphi_1(y), s)$. Vậy nó tương thích với các ánh xạ @eq:tubn-bicollar và do đó trơn.

*Phần 2.* Nếu $y \in B_1$ được đồng nhất với $\varphi(y)$ thì $\alpha(y)$ được đồng nhất với $\varphi'(\alpha(y)) = \beta(\varphi(y))$. Vậy $\alpha$ và $\beta$ ghép lại thành một phép đồng phôi. Nó là một vi phôi nếu $X_1' \cup_{\varphi'} X_2'$ có cấu trúc trơn của các vành cổ $\alpha \circ \kappa_1 \circ (\alpha^{-1} \times \mathrm{id})$ và $\beta \circ \kappa_2 \circ (\beta^{-1} \times \mathrm{id})$ của $B_1'$ và $B_2'$. Theo phần 3 của @prop:tubn-gluing, cấu trúc này vi phôi với mọi cấu trúc khác, qua một ánh xạ bảo toàn định hướng.
:::

::: example ex:tubn-solid-tori (Hai xuyến đặc)
Đặt $V = D^2 \times S^1$, với các điểm $(z, w) \in \mathbb{C}^2$, $|z| \leq 1$, $|w| = 1$. Biên của nó là mặt xuyến với góc $\alpha$ của $z$ và góc $\beta$ của $w$. Đường cong $\beta = 0$, một *kinh tuyến*, là biên của một đĩa trong $V$. Một ma trận nguyên $A$ có định thức $\pm 1$ cho một vi phôi của mặt xuyến,
$$ \varphi_A(\alpha, \beta) = (a\alpha + b\beta, \ c\alpha + d\beta) , \qquad A = \begin{pmatrix} a & b \\ c & d \end{pmatrix} . $$ {#eq:tubn-torus-matrix}
Hãy dán hai bản sao $V_1$ và $V_2$ của $V$ bằng $\varphi_A \colon \partial V_1 \to \partial V_2$ để được một đa tạp đóng $M_A$ có số chiều $3$. Kinh tuyến của $V_1$ được biến thành một đường cong với các góc $(a\alpha, c\alpha)$.

*Chỉ có $a$ theo modulo $c$ và $|c|$ là có ảnh hưởng, sai khác dấu của $a$.* Các ánh xạ $(z, w) \mapsto (zw^m, w)$, $(\bar{z}, w)$ và $(z, \bar{w})$ là các vi phôi của $V$. Trên biên, chúng lần lượt ứng với các ma trận $\begin{pmatrix} 1 & m \\ 0 & 1 \end{pmatrix}$, $\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$. Theo phần 2 của @prop:tubn-isotopic-gluing, ta có thể nhân $A$ với các ma trận này ở cả hai phía. Khi nhân từ bên phải, chúng đổi cột thứ hai thành một cột khác tùy ý bổ sung cho $(a, c)$ để có định thức $\pm 1$, và đổi dấu của cột thứ nhất. Khi nhân từ bên trái, chúng đổi $a$ thành $a + mc$ và đổi dấu của $a$ và của $c$. Vậy ta có thể lấy $c \geq 0$.

*$c = 0$.* Khi đó $a = \pm 1$, và ta có thể lấy $A = I$. Hai bản sao của $D^2 \times S^1$ dán bằng ánh xạ đồng nhất cho $S^2 \times S^1$, vì hai đĩa dán bằng ánh xạ đồng nhất của đường tròn cho $S^2$.

*$c = 1$.* Ta có thể lấy $a = 0$ và $\varphi_A(\alpha, \beta) = (\beta, \alpha)$. Mặt cầu $S^3$ gồm các cặp với $|z_1|^2 + |z_2|^2 = 1$ là hợp của hai xuyến đặc $|z_1| \leq |z_2|$ và $|z_2| \leq |z_1|$. Xuyến đặc thứ nhất có các tọa độ $z = z_1/|z_2|$ và $w = z_2/|z_2|$, xuyến đặc thứ hai có $z = z_2/|z_1|$ và $w = z_1/|z_1|$. Trên mặt xuyến chung, phép đổi tọa độ đổi chỗ hai góc. Vậy $M_A \cong S^3$ theo @cor:tubn-cut và phần 2 của @prop:tubn-isotopic-gluing.

*$c = m \geq 2$.* Cho $\zeta = e^{2\pi i/m}$, cho $r$ nguyên tố cùng nhau với $m$, và cho $rs \equiv 1$ theo modulo $m$. Không gian thấu kính $L(m, r)$ là thương của $S^3$ theo các ánh xạ $(z_1, z_2) \mapsto (\zeta^k z_1, \zeta^{kr} z_2)$ (@prop:covr-lens). Các ánh xạ này biến mỗi xuyến đặc trong hai xuyến đặc trên thành chính nó. Trong xuyến đặc thứ nhất, ánh xạ $(z, w) \mapsto (zw^{-s}, w^m)$ nhận cùng một giá trị tại hai điểm khi và chỉ khi chúng thuộc cùng một quỹ đạo, nên nó cho một vi phôi từ thương của xuyến đặc lên $V$. Trong xuyến đặc thứ hai, nhóm tác động bởi $(z, w) \mapsto (\zeta^{kr}z, \zeta^k w)$, và ta dùng $(z, w) \mapsto (zw^{-r}, w^m)$. Với các góc $\theta_1$ và $\theta_2$ của $z_1$ và $z_2$, các tọa độ mới là $(\alpha, \beta) = (\theta_1 - s\theta_2, m\theta_2)$ và $(\alpha', \beta') = (\theta_2 - r\theta_1, m\theta_1)$. Vậy
$$ \begin{pmatrix} \alpha' \\ \beta' \end{pmatrix} = \begin{pmatrix} -r & (1 - rs)/m \\ m & s \end{pmatrix} \begin{pmatrix} \alpha \\ \beta \end{pmatrix} . $$ {#eq:tubn-lens-matrix}
Do đó, cũng với lý do trên, $M_A \cong L(m, r)$ với mỗi $A$ có $c = \pm m$ và $a \equiv \pm r$ theo modulo $m$.

Nhóm cơ bản xác nhận điều này. Theo định lý Seifert-van Kampen, $\pi_1(M_A)$ là nhóm $\mathbb{Z}$ của $V_2$ với một hệ thức, đến từ đĩa của $V_1$ được dán dọc theo một đường cong thuộc lớp $c$. Vậy nhóm này là $\mathbb{Z}/c$: tầm thường, $\mathbb{Z}$, hoặc $\mathbb{Z}/m$. Chẳng hạn, $A = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$ cho $L(2, 1) = \mathbb{R}P^3$.
:::

Định thức có ý nghĩa như sau. Nếu hai bản sao của $V$ có cùng một định hướng thì một ma trận có định thức $-1$ đảo ngược định hướng biên, và phần 4 của @prop:tubn-gluing cho một định hướng của $M_A$. Nếu định thức là $1$, như với ma trận cuối cùng, hãy cho một trong hai bản sao định hướng ngược lại.

## Đa tạp nhân đôi

::: definition def:tubn-double (Đa tạp nhân đôi) {lean="none: Mathlib không có phép dán các đa tạp theo biên"}
**Đa tạp nhân đôi** của một đa tạp $X$ có biên là $D(X) = X \cup_{\mathrm{id}} X$, tức là hai bản sao của $X$ được dán bằng ánh xạ đồng nhất của $\partial X$.
:::

Đa tạp nhân đôi của $X$ là một đa tạp không có biên, và nó compact nếu $X$ compact. Nếu hai bản sao dùng cùng một vành cổ thì phép đổi chỗ hai bản sao là một vi phôi của $D(X)$ có tập điểm bất động là mối nối. Một định hướng của $X$, cùng với định hướng ngược lại trên bản sao thứ hai, cho một định hướng của $D(X)$. Chẳng hạn, $D(D^n) = S^n$, và đa tạp nhân đôi của hình vành khăn $S^1 \times [0, 1]$ là mặt xuyến. Đa tạp nhân đôi của dải Möbius là chai Klein (@exr:tubn-double-mobius). Nhờ đa tạp nhân đôi, mỗi đa tạp có biên được nhúng vào một đa tạp không có biên có cùng số chiều.

::: check chk:tubn-gluing
1. Hãy tìm một vành cổ của quả cầu đóng $D^n$, và một hàm độ cao $b$ như trong @eq:tubn-height.
2. Hãy dán hai đầu của $[0, 1] \times S^1$ với nhau bằng $(1, w) \mapsto (0, w)$, và bằng $(1, w) \mapsto (0, \bar{w})$. Bạn được những mặt nào? Ánh xạ dán nào tuân theo quy tắc về định hướng?
3. Trong @ex:tubn-solid-tori, $M_A$ là đa tạp nào khi $A = \begin{pmatrix} 7 & 3 \\ 2 & 1 \end{pmatrix}$?
4. Chứng minh của phần 3 của @prop:tubn-gluing dùng giả thiết $B_1$ compact ở chỗ nào?
:::
