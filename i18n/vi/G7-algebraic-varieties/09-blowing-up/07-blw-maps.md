---
title: "Ánh xạ hữu tỉ và phép nổ"
source: content/G7-algebraic-varieties/09-blowing-up/07-blw-maps.md
source_hash: "0cf73d5a"
translator: agent
reviewed_by: ""
---

## Phép biến đổi Cremona

Ánh xạ hữu tỉ $\mathbb{A}^2 \dashrightarrow \mathbb{P}^1$, $(x, y) \mapsto [x : y]$ không xác định tại gốc tọa độ. Trên phép nổ $B$ nó trở thành một cấu xạ, tức là phép chiếu thứ hai $B \to \mathbb{P}^1$. Một phép nổ có thể làm điều tương tự cho các ánh xạ hữu tỉ khác của các mặt. Nhắc lại phép biến đổi Cremona bậc hai $\kappa([x : y : z]) = [yz : xz : xy]$ từ @prop:mrat-cremona. Nó không xác định tại các điểm tọa độ $p_1 = [1 : 0 : 0]$, $p_2 = [0 : 1 : 0]$, $p_3 = [0 : 0 : 1]$, và nó chuyển mỗi đường thẳng tọa độ thành một điểm.

Ta có thể nổ nhiều điểm của một mặt, lần lượt từng điểm một. Mỗi phép nổ chỉ làm thay đổi mặt trên điểm của chính nó, nên thứ tự không quan trọng.

::: proposition prop:blw-cremona (Phép biến đổi Cremona qua các phép nổ) {lean="none: Mathlib has no blow-up of P^2 at points, so the Cremona transformation by blow-ups has no statement there"}
Đặt
$$ G = \{ ([x : y : z], [x' : y' : z']) \in \mathbb{P}^2 \times \mathbb{P}^2 : xx' = yy' = zz' \} , $$ {#eq:blw-cremona}
với hai phép chiếu $\sigma, \tau : G \to \mathbb{P}^2$.

1. Ánh xạ $\sigma$ là phép nổ $\mathbb{P}^2$ tại $p_1, p_2, p_3$, và $\tau$ cũng vậy.
2. Tập $G$ là bao đóng của đồ thị của $\kappa$. Ta có $\tau = \kappa \circ \sigma$ tại những nơi $\kappa \circ \sigma$ xác định.
3. Đặt $E_i = \sigma^{-1}(p_i)$, và gọi $L_1, L_2, L_3$ là các biến đổi ngặt của các đường thẳng $x = 0$, $y = 0$, $z = 0$ đối với $\sigma$. Khi đó $\tau$ chuyển $L_i$ thành điểm $p_i$, và nó chuyển $E_1, E_2, E_3$ thành toàn bộ các đường thẳng $x' = 0$, $y' = 0$, $z' = 0$. Các đường cong $E_i$ và $L_j$ cắt nhau, tại một điểm, khi và chỉ khi $i \ne j$.
:::

::: proof
*Phần 1.* Trên mặt phẳng $z = 1$ các phương trình là $xx' = yy'$ và $z' = xx'$. Vậy $x'$ và $y'$ không cùng bằng $0$, và $[x' : y' : z']$ được xác định bởi $x, y$ và $[x' : y']$. Với $[u : v] = [y' : x']$ phương trình $xx' = yy'$ là $xv = yu$. Đây là @eq:blw-plane, nên trên mặt phẳng này $G$ là phép nổ tại $p_3$. Theo cùng một cách, trên các mặt phẳng $x = 1$ và $y = 1$ tập $G$ là phép nổ tại $p_1$ và tại $p_2$. Ba mặt phẳng này phủ $\mathbb{P}^2$. Các phương trình không thay đổi khi ta đổi chỗ hai nhân tử, nên điều tương tự đúng với $\tau$.

*Phần 2.* Theo phần 1, $G$ bất khả quy. Tập con mở khác rỗng $xyz \ne 0$ của nó gồm các cặp có $[x' : y' : z'] = [1/x : 1/y : 1/z] = [yz : xz : xy]$, nên tập này là một phần của đồ thị của $\kappa$.

*Phần 3.* Trên $p_3$ các phương trình nói rằng $z' = 0$, và $E_3 = \{ p_3 \} \times \{ z' = 0 \}$. Một điểm của đường thẳng $x = 0$ có $yz \ne 0$ thì có $y' = z' = 0$, nên $\tau$ chuyển điểm đó, và do đó toàn bộ $L_1$, thành $p_1$. Các chỉ số khác tương tự. Đường thẳng $x = 0$ chứa $p_2$ và $p_3$ nhưng không chứa $p_1$, và biến đổi ngặt của nó cắt $E_2$ và $E_3$ tại điểm ứng với hướng của nó.
:::

Vậy $\kappa$ nổ ba điểm rồi co ba đường cong thành các điểm (@fig:blw-cremona).

::: figure fig:blw-cremona {fig=g7-blw-cremona width=0.95}
Tam giác gồm các đường thẳng tọa độ, lục giác trên mặt phẳng được nổ, và tam giác ở phía bên kia. Ở bên trái, các điểm trở thành các cạnh $E_i$ của lục giác. Ở bên phải, các cạnh $L_i$ trở thành các điểm. Hàng số ở mỗi cạnh của lục giác là lớp của cạnh đó, mà ta định nghĩa trong @sec:blw-classes. Mỗi cạnh có số tự giao $-1$.
:::

## Mặt bậc hai và mặt phẳng

Phép chiếu một mặt bậc hai trơn từ một điểm của nó là một ánh xạ song hữu tỉ đến mặt phẳng. Ta dùng mô hình $\mathbb{P}^1 \times \mathbb{P}^1$ của @prop:mrat-segre với các tọa độ $[a : b]$ và $[c : d]$.

::: proposition prop:blw-quadric (Một mặt bậc hai và một mặt phẳng) {lean="none: Mathlib has no blow-ups of P^2 and of P^1 x P^1 at points, so this statement is not there"}
Đặt
$$ B_2 = \{ ([X : Y : Z], [a : b], [c : d]) \in \mathbb{P}^2 \times \mathbb{P}^1 \times \mathbb{P}^1 : Xb = Za , \ Xd = Yc \} . $$ {#eq:blw-quadric}
Phép chiếu lên nhân tử thứ nhất là phép nổ $\mathbb{P}^2$ tại các điểm $p_2 = [0 : 1 : 0]$ và $p_3 = [0 : 0 : 1]$. Phép chiếu lên hai nhân tử còn lại là phép nổ $\mathbb{P}^1 \times \mathbb{P}^1$ tại điểm $o = ([0 : 1], [0 : 1])$. Đường cong ngoại lệ của nó là biến đổi ngặt của đường thẳng $X = 0$ đi qua $p_2$ và $p_3$. Các biến đổi ngặt của hai đường thẳng $a = 0$ và $c = 0$ của mặt bậc hai đi qua $o$ là các đường cong ngoại lệ trên $p_3$ và $p_2$.
:::

Chứng minh là @exr:blw-quadric. Ánh xạ từ mặt bậc hai đến mặt phẳng là $[ac : ad : bc]$, tức là phép chiếu mặt bậc hai Segre từ điểm $o$ (@fig:blw-quadric).

::: figure fig:blw-quadric {fig=g7-blw-quadric width=0.95}
Phép chiếu một mặt bậc hai từ điểm $o$ của nó lên một mặt phẳng. Hai đường thẳng của mặt bậc hai đi qua $o$ co thành các điểm $p_2$ và $p_3$. Điểm $o$ được nổ, và các hướng của nó trở thành các điểm của đường thẳng đi qua $p_2$ và $p_3$.
:::

::: check chk:blw-maps
1. Trong sáu đường cong $E_i, L_i$, những đường nào được $\sigma$ co thành một điểm, và những đường nào được $\tau$ co thành một điểm? Hãy đưa ra một đường cong trên $G$ mà cả hai ánh xạ đều chuyển thành toàn bộ một đường thẳng.
2. Ánh xạ $\mathbb{P}^2 \dashrightarrow \mathbb{P}^1$, $[x : y : z] \mapsto [x : y]$ không xác định tại $p_3$. Mô tả các thớ của cấu xạ mà nó xác định trên phép nổ $\mathbb{P}^2$ tại $p_3$.
:::
