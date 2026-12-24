---
title: "Góc"
source: content/G9-differential-topology/05-tubular-neighbourhoods/07-tubn-corners.md
source_hash: "ec261188"
translator: agent
reviewed_by: ""
---

Hình vuông $[0, 1] \times [0, 1]$ là tích của hai đa tạp có biên, nhưng nó không phải là một đa tạp có biên theo nghĩa của chúng tôi. Nó có bốn góc. Một đĩa không có góc nào, nhưng ta vẫn muốn nói rằng hình vuông "là" một đĩa. Mục này giải thích điều đó có nghĩa gì.

## Các góc đến từ đâu

Gọi $\mathbb{R}^n_{++}$ là tập $[0, \infty)^2 \times \mathbb{R}^{n-2}$, với $n \geq 2$. Một ánh xạ từ một tập con mở của tập này là trơn nếu ở gần mỗi điểm nó mở rộng được thành một ánh xạ trơn trên một tập con mở của $\mathbb{R}^n$.

::: definition def:tubn-corners (Đa tạp có góc) {lean="none: Mathlib có góc trong mô hình EuclideanQuadrant, và không có cặp mặt bên"}
Trong chương này, một *đa tạp có góc* là một không gian Hausdorff đếm được thứ hai $W$ với một tập bản đồ gồm các bản đồ lên các tập con mở của $\mathbb{R}^n_{++}$ và các phép đổi bản đồ trơn. Nó có hai tập con đóng $\partial_0W$ và $\partial_1W$, gọi là các *mặt bên*. Ở gần mỗi điểm có một bản đồ $(x_1, \dots, x_n)$ sao cho $\partial_0W$ rỗng hoặc bằng $\{ x_1 = 0 \}$, còn $\partial_1W$ rỗng hoặc bằng $\{ x_2 = 0 \}$, và không có tọa độ nào khác cho biên. Tập $C = \partial_0W \cap \partial_1W$ là *tập góc*.
:::

Một phép đổi bản đồ biến các điểm góc thành các điểm góc. Vận tốc tại một điểm của mọi đường cong xuất phát từ điểm đó và ở lại trong tập tạo thành một nón. Nón này là toàn bộ $\mathbb{R}^n$ tại một điểm trong, là một nửa không gian tại một điểm chỉ thuộc một mặt bên, và là một tập $\{ v_1 \geq 0, v_2 \geq 0 \}$ tại một góc. Không có đẳng cấu tuyến tính nào biến một trong các nón này thành một nón khác loại. Vậy $C$ là một tập con đóng, và là một đa tạp không có biên, có số chiều $n - 2$. Mỗi mặt bên là một đa tạp có biên $C$.

Ví dụ chính là một tích. Nếu $X$ và $Y$ là các đa tạp có biên thì $W = X \times Y$ có các mặt bên $\partial X \times Y$ và $X \times \partial Y$, và có tập góc $\partial X \times \partial Y$. Ở đây chỉ có hai mặt bên gặp nhau tại một góc. Một hình lập phương có những điểm mà ba mặt gặp nhau, và chúng tôi không xét các điểm như thế. Chúng tôi cũng loại trừ hình giọt nước có một góc, với biên là một cung duy nhất đi từ góc đến chính góc đó: hình này không có hai mặt bên.

## Làm tròn một góc

Ý tưởng nằm trong mặt phẳng. Trong tọa độ cực, góc phần tư được cho bởi các góc $\alpha$ từ $0$ đến $\pi/2$. Hãy nhân đôi góc:
$$ q(\rho \cos \alpha, \rho \sin \alpha) = (\rho \cos 2\alpha, \rho \sin 2\alpha) , \qquad q(s, t) = \frac{1}{\sqrt{s^2 + t^2}} \, (s^2 - t^2, \ 2st) . $$ {#eq:tubn-doubling}
Đây là một phép đồng phôi từ góc phần tư $[0, \infty)^2$ lên nửa mặt phẳng $\{ (a, b) : b \geq 0 \}$, như trong @fig:tubn-corner. Ở ngoài điểm góc nó là một vi phôi. Tại điểm góc nó không trơn: trước khi áp dụng $q$, biên rẽ một góc vuông, còn sau đó biên đi thẳng.

::: figure fig:tubn-corner {fig=g9-tubn-corner width=0.95}
Ánh xạ $q$ của @eq:tubn-doubling. (a) Góc phần tư với các đường tròn và các tia quanh điểm góc. (b) Ảnh của chúng trong nửa mặt phẳng. Mọi góc tại điểm góc được nhân đôi, và khoảng cách đến điểm góc giữ nguyên.
:::

Trong trường hợp tổng quát, ta cần một vành cổ của tập góc. Đó là một vi phôi $c$ từ $C \times [0, 1)^2$ lên một lân cận mở của $C$ trong $W$ với $c(y, 0, 0) = y$. Các điểm $c(y, 0, t)$ nằm trong $\partial_0W$, và các điểm $c(y, s, 0)$ nằm trong $\partial_1W$.

::: proposition prop:tubn-corners (Làm trơn các góc) {lean="none: Mathlib không có phép làm trơn các góc"}
Cho $W$ là một đa tạp có góc, với tập góc $C$.

1. Tập góc có một vành cổ $c$. Trên không gian $W$ có đúng một cấu trúc đa tạp trơn có biên với hai tính chất sau. Nó trùng với cấu trúc đã cho trên $W \setminus C$, và $(\mathrm{id} \times q) \circ c^{-1}$ là một vi phôi từ ảnh của $c$ lên một tập con mở của $C \times \{ (a, b) : b \geq 0 \}$. Ta viết $W_c$ cho đa tạp này. Biên của nó là $\partial_0W \cup \partial_1W$.
2. Giả sử $C$ compact, cho $c'$ là một vành cổ khác của $C$, và cho $U$ là một lân cận của $C$. Khi đó có một phép đồng phôi $\Theta \colon W \to W$ là một vi phôi từ $W_c$ đến $W_{c'}$. Nó biến mỗi mặt bên thành chính mặt bên đó, và là ánh xạ đồng nhất trên $C$ và ở ngoài $U$.
:::

::: proof
*Phần 1, vành cổ.* Ta lặp lại chứng minh phần 1 của @thm:tubn-collar. Như ở đó, phép bao hàm của $C$ vào một $\mathbb{R}^K$ nào đó và một phép co rút cho một ánh xạ trơn $r$ từ một lân cận của $C$ đến $C$ với $r(y) = y$ trên $C$. Phân hoạch đơn vị tồn tại ở đây với cùng lý do như trên một đa tạp có biên. Bằng một phân hoạch đơn vị, ta cộng các hàm địa phương $x_1$, hoặc hàm $1$ trong các bản đồ không gặp $\partial_0W$. Việc này cho một hàm trơn $b_0 \geq 0$ trên $W$ bằng không đúng tại các điểm của $\partial_0W$. Theo cùng cách, ta được $b_1$ cho $\partial_1W$. Ở gần một điểm góc, $b_0 = x_1 g_0$ và $b_1 = x_2 g_1$ với các hàm trơn $g_0, g_1 > 0$.

Vậy vi phân của $G = (r, b_0, b_1)$ tại một điểm của $C$ là ánh xạ đồng nhất trên $TC$, và nó biến $\partial/\partial x_1$ và $\partial/\partial x_2$ thành các vectơ có các thành phần cuối lần lượt là $(g_0, 0)$ và $(0, g_1)$. Đó là một đẳng cấu. Hãy mở rộng $g_0$, $g_1$ và $r$ ra một tập con mở của $\mathbb{R}^n$. Các hàm $b_0$ và $b_1$ đã mở rộng có dấu của $x_1$ và $x_2$. Vậy theo định lý hàm ngược, $G$ là một vi phôi từ một lân cận của điểm này trong $W$ lên một tập con mở của $C \times [0, \infty)^2$. Phần còn lại của chứng minh giống như trước: $G$ là đơn ánh trên một lân cận của $C$, ảnh của nó chứa mọi $(y, s, t)$ với $s, t < \varepsilon(y)$, và $c(y, s, t) = G^{-1}(y, \varepsilon(y)s, \varepsilon(y)t)$.

*Phần 1, cấu trúc trơn.* Các tập mở $W \setminus C$ và $c(C \times [0, 1)^2)$ phủ $W$. Tập thứ nhất là một đa tạp có biên. Trên tập thứ hai, ta lấy cấu trúc mà với nó $(\mathrm{id} \times q) \circ c^{-1}$ là một vi phôi. Trên giao của hai tập, hai cấu trúc trùng nhau, vì $c$ là một vi phôi và $q$ là một vi phôi ở ngoài điểm góc.

*Phần 2.* Như trong phần 2 của @thm:tubn-collar, ta nhìn $f = c'^{-1} \circ c = (p, u, v)$ ở gần $C \times \{(0, 0)\}$ dưới kính hiển vi. Ở đây $p(y, 0, 0) = y$, còn $u = 0$ khi và chỉ khi $s = 0$, và $v = 0$ khi và chỉ khi $t = 0$. Vậy các đạo hàm cấp một của $(u, v)$ tại $(y, 0, 0)$ tạo thành một ma trận đường chéo với các phần tử dương $u_s(y)$ và $v_t(y)$. Các ánh xạ
$$ f_\tau(y, s, t) = \bigl( p(y, \tau s, \tau t), \ \tfrac1\tau u(y, \tau s, \tau t), \ \tfrac1\tau v(y, \tau s, \tau t) \bigr) , \qquad f_0(y, s, t) = (y, \ u_s(y) s, \ v_t(y) t) $$ {#eq:tubn-corner-microscope}
trơn theo mọi biến, kể cả $\tau \in [0, 1]$. Sau $f_0$, ta đi tiếp đến ánh xạ đồng nhất bằng các tổ hợp lồi của hai thừa số dương với $1$. Mọi ánh xạ trên đường đi này đều là các vi phôi từ cùng một lân cận của $C \times \{(0,0)\}$ trong $C \times [0,1)^2$ lên các tập mở, và chúng biến mỗi tập trong hai tập $s = 0$ và $t = 0$ thành chính tập đó. Hãy lấy lân cận này đủ nhỏ để mọi ảnh nằm trong $C \times [0, 1)^2$.

Vận tốc của các điểm $c'(f_\tau(y, s, t))$ là một trường phụ thuộc thời gian ở gần $C$. Trường này bằng không trên $C$ và tiếp xúc với cả hai mặt bên. Hãy nhân nó với một hàm có giá compact nằm trong $U$ và bằng $1$ ở gần $C$. Chứng minh của @lem:tubn-time-flow áp dụng được cho một trường như thế trên $W$: một đường cong xuất phát trong một mặt bên sẽ ở lại trong mặt bên đó, vì hạn chế của trường là một trường trên mặt bên. Vậy trường này có một dòng gồm các vi phôi của $W$ xem như một đa tạp có góc. Như trong @thm:tubn-collar, ánh xạ cuối $\Theta$ của dòng thỏa mãn $\Theta \circ c = c'$ ở gần $C \times \{(0, 0)\}$. Vậy trong các bản đồ mới ở gần $C$, $\Theta$ là ánh xạ đồng nhất của $C \times \{ b \geq 0 \}$. Ở ngoài $C$, nó là một vi phôi đối với cấu trúc chung.
:::

Hàm $2\alpha$ là một trong nhiều lựa chọn. Cho $\lambda$ là một vi phôi tùy ý từ $[0, \pi/2]$ đến $[0, \pi]$ với $\lambda(0) = 0$. Nó cho một kết quả vi phôi với kết quả ở trên. Để thấy điều này, hãy biến điểm $(\rho, \alpha)$ của góc phần tư thành $(\rho, \mu_\rho(\alpha))$. Ở đây $\mu_\rho(\alpha)$ là $\lambda^{-1}(2\alpha)$ khi $\rho$ nhỏ, là $\alpha$ khi $\rho \geq 1/2$, và ở giữa là một tổ hợp lồi của hai hàm này. Ánh xạ này là một vi phôi ở ngoài điểm góc, và ở gần điểm góc nó biến bản đồ mới này thành bản đồ mới kia.

Cũng có con đường ngược lại. Cho $Y$ là một đa tạp trơn có biên, và cho $C$ là một đa tạp con đóng của $\partial Y$ có đối chiều $1$ và cắt $\partial Y$ thành hai mặt bên. Một vành cổ của $\partial Y$ và một ống của $C$ trong $\partial Y$ cho các tọa độ $(y, a, b)$ ở gần $C$, và $q^{-1}$ tạo ra một góc dọc theo $C$.

## Tích của hai đĩa

::: example ex:tubn-disc-product (Tích của hai đĩa là một đĩa)
Cho $k, l \geq 1$ và $W = D^k \times D^l$. Với $b_0 = 1 - |x|^2$ và $b_1 = 1 - |y|^2$, ánh xạ
$$ c(u, w, s, t) = \bigl( \sqrt{1 - s} \, u, \ \sqrt{1 - t} \, w \bigr) , \qquad u \in S^{k-1}, \ w \in S^{l-1}, \ s, t \in [0, 1) $$ {#eq:tubn-disc-corner}
là một vành cổ của tập góc $S^{k-1} \times S^{l-1}$. Trong vành cổ này, $b_0 = s$ và $b_1 = t$. Ta chứng tỏ rằng $W_c$ vi phôi với $D^{k+l}$.

*Một hàm độ cao.* Đặt $b = 2b_0b_1 / \sqrt{b_0^2 + b_1^2}$, và $b = 0$ trên tập góc. Theo @eq:tubn-doubling, đây là tọa độ thứ hai của $q$, nên $b$ trơn trên $W_c$, và $db \neq 0$ tại tập góc. Tại các điểm khác, $b$ là một hàm trơn của $b_0$ và $b_1$ với
$$ \frac{\partial b}{\partial b_0} = \frac{2b_1^3}{(b_0^2 + b_1^2)^{3/2}} , \qquad \frac{\partial b}{\partial b_1} = \frac{2b_0^3}{(b_0^2 + b_1^2)^{3/2}} . $$ {#eq:tubn-height-derivatives}
Vì $\sqrt{b_0^2 + b_1^2} \leq \sqrt2 \max(b_0, b_1)$, ta có $b \geq \sqrt2 \min(b_0, b_1)$. Vậy ở nơi $b \leq 1$, một trong hai số $b_0$ và $b_1$ nhỏ hơn $1$. Nếu $b_0 < 1$ và $b_1 > 0$ thì $db_0 \neq 0$ và $db \neq 0$. Nếu $b_1 = 0 < b_0$ thì $db_1 \neq 0$ và $db \neq 0$. Các trường hợp còn lại cũng như vậy, với $b_0$ và $b_1$ đổi chỗ cho nhau. Do đó $b$ không có điểm tới hạn nào ở nơi $b \leq 1$.

*Đẩy vào trong.* Chọn một mêtric trên $W_c$. Trường $\operatorname{grad} b / |\operatorname{grad} b|^2$, nhân với một hàm cắt, có một dòng làm $b$ tăng với tốc độ $1$ trong miền $b \leq 3/4$. Dòng này bắt đầu tại biên, và nó cho một vi phôi từ $\partial W_c \times [0, 3/4]$ lên miền này. Hãy thay đổi độ cao bằng một vi phôi từ $[0, 3/4]$ đến $[1/2, 3/4]$ là ánh xạ đồng nhất ở gần $3/4$. Vậy $W_c$ vi phôi với $Y = \{ b \geq 1/2 \}$, và $Y$ nằm trong phần trong của $W$, nơi cấu trúc trơn là cấu trúc của $\mathbb{R}^{k+l}$.

*Miền này có hình sao.* Trên một tia xuất phát từ gốc tọa độ, $b_0$ và $b_1$ không tăng, và một trong hai hàm có đạo hàm âm. Theo @eq:tubn-height-derivatives, $b$ giảm với đạo hàm khác không. Tại gốc tọa độ, $b = \sqrt2$. Vậy mỗi tia theo hướng $e \in S^{k+l-1}$ gặp tập $b = 1/2$ tại đúng một điểm $R(e)e$, và $R$ trơn và dương theo định lý hàm ẩn. Do đó $Y = \{ \lambda e : 0 \leq \lambda \leq R(e) \}$.

*Từ hình sao đến quả cầu.* Cho $0 < \delta < \min(1, \min R)$, và cho $\chi \colon [0, \infty) \to [0, 1]$ trơn với $\chi = 1$ ở gần $0$ và $\chi = 0$ khi $\lambda \geq \delta$. Gọi $g(\cdot, e)$ là hàm với $g(0, e) = 0$ và có đạo hàm $\chi + a(e)(1 - \chi)$. Ở đây $a(e) > 0$ là số mà với nó $g(R(e), e) = 1$. Ánh xạ $\lambda e \mapsto g(\lambda, e)e$ là một vi phôi từ $Y$ lên $D^{k+l}$, và nó là ánh xạ đồng nhất ở gần gốc tọa độ.
:::

Với $k = l = 1$, đây là khẳng định về hình vuông và đĩa. Ta cần trường hợp tổng quát trong chương sau: ở đó $D^k \times D^l$ là mảnh được dán vào một đa tạp.

Bản thân bước cuối của ví dụ cũng có ích. Một miền compact trong $\mathbb{R}^n$ có hình sao, với hàm bán kính $R$ trơn và dương, vi phôi với $D^n$.

::: check chk:tubn-corners
1. Hãy nêu hai mặt bên và tập góc của $[0, 1] \times [0, 1]$, và của $D^2 \times [0, 1]$.
2. Hãy tính $q(1, 1)$ và $q(3, 4)$. Độ dài của ảnh của một vectơ $(s, t)$ là bao nhiêu?
3. Đường cong trơn nào trong nửa mặt phẳng là ảnh của biên của góc phần tư qua $q$? Tại sao $q^{-1}$ không trơn dọc theo đường cong này?
4. Trong phần 2 của @prop:tubn-corners, tại sao ma trận các đạo hàm cấp một của $(u, v)$ là ma trận đường chéo?
:::
