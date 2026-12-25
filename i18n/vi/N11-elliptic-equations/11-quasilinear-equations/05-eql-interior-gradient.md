---
title: "Gradient ở bên trong"
source: content/N11-elliptic-equations/11-quasilinear-equations/05-eql-interior-gradient.md
source_hash: "7d10d24b"
translator: agent
reviewed_by: ""
---

## Một nghiệm và bản tịnh tiến của nó

Ta dời đồ thị của $u$ theo một vectơ $\tau$, và so sánh nó với đồ thị cũ trên các điểm thuộc cả hai miền. Ý tưởng này thay cho việc lấy đạo hàm của phương trình (@fig:eql-translate).

::: figure fig:eql-translate {fig=n11-eql-translate width=0.95}
Một nghiệm và bản tịnh tiến của nó. (a) Đĩa $U$, đĩa đã dời $U - \tau$ và phần chung $V$ của chúng. Mỗi điểm $z$ của $\partial V$ nằm trên $\partial U$ hoặc có $z + \tau \in \partial U$. (b) Mặt cắt của $u(z)$ và $u(z + \tau)$ trên phần chung. Hiệu của chúng lớn nhất tại biên của $V$.
:::

::: proposition prop:eql-gradient-maximum (Độ dốc lớn nhất nằm ở biên)
Giả sử $u \in C^2(U) \cap C(\bar U)$ với $Qu = 0$ trong $U$, và
$$ |u(x) - u(x_0)| \le K \, |x - x_0| \qquad \text{với mọi } x \in \bar U , \ x_0 \in \partial U . $$
Khi đó $|u(x) - u(y)| \le K |x - y|$ với mọi $x, y \in \bar U$. Nói riêng, $|\nabla u| \le K$ trong $U$.
:::

::: proof
Lấy $x, y \in U$ và đặt $\tau = y - x \ne 0$. Tập $V = \{ z \in U : z + \tau \in U \}$ là mở, và $x \in V$. Hàm $u_\tau(z) = u(z + \tau)$ thỏa mãn $Q u_\tau = 0$ trong $V$, và hàm $u + K |\tau|$ cũng vậy. Cả hai hàm liên tục trên $\bar V$. Lấy $z \in \partial V$. Khi đó $z$ và $z + \tau$ thuộc $\bar U$. Hai điểm này không cùng thuộc $U$, vì nếu thế thì $z$ thuộc tập mở $V$. Vậy một trong hai điểm nằm trên $\partial U$, và theo giả thiết
$$ u_\tau(z) = u(z + \tau) \le u(z) + K |\tau| \qquad \text{với } z \in \partial V . $$
Theo @thm:eql-comparison, bất đẳng thức này đúng trong $V$. Với $z = x$, đó là $u(y) \le u(x) + K |x - y|$. Ta đổi chỗ $x$ và $y$ và được khẳng định trong $U$. Do tính liên tục, khẳng định đúng trong $\bar U$.
:::

Chứng minh chỉ dùng hai điều: các hệ số của $Q$ không chứa $x$, nên các bản tịnh tiến của nghiệm cũng là nghiệm, và ta có thể cộng thêm hằng số. Tính lồi của $U$ không có vai trò gì ở đây.

::: corollary cor:eql-gradient-bound (Cận của gradient)
Giả sử $U$ lồi đều với bán kính $R$, $g \in C^2(\bar U)$, và $K$ là số trong @eq:eql-slope-constant. Nếu $u \in C^2(U) \cap C(\bar U)$ thỏa mãn $Qu = 0$ trong $U$ và $u = g$ trên $\partial U$, thì $|\nabla u| \le K$ trong $U$.
:::

::: proof
Kết hợp @lem:eql-bounded-slope, @prop:eql-boundary-gradient và @prop:eql-gradient-maximum.
:::

Vậy các bước 2 và 3 của kế hoạch đã xong. Số $K$ chỉ phụ thuộc vào $U$ và $g$, và phương trình không có mặt trong đó. Số này là như nhau với phương trình mặt cực tiểu và với $\Delta u = 0$.

::: example ex:eql-films-bound (Các độ dốc trên đĩa)
Gọi $U$ là đĩa đơn vị và đặt $g = x_1^2$. Theo @ex:eql-disc-slope, mỗi nghiệm của mỗi phương trình $Qu = 0$ với giá trị biên này có $|\nabla u| \le 2$. Với $Q = -\Delta$, nghiệm là $u = \frac12 (1 + x_1^2 - x_2^2)$ với $|\nabla u| = |x|$. Độ dốc lớn nhất là $1$, nên cận có được nhờ các mặt phẳng là đúng nhưng không chặt. Với màng, ta không biết công thức nào. Nhưng ta biết rằng trên màng này, ma trận trong @eq:eql-minimal-surface-open có các giá trị riêng nằm giữa $\frac15$ và $1$.
:::

## Các cận cần ít thông tin hơn

Cận $K$ cần toàn bộ $\partial U$ và các dữ liệu trơn. Với phương trình mặt cực tiểu, ta có một kết quả mạnh hơn: độ dốc tại một điểm có một cận chỉ dùng $u$. Nếu $u > 0$ là nghiệm của phương trình trong hình cầu $B_R \subset \mathbb{R}^n$, thì
$$ |\nabla u(0)| \le C_1 \, e^{C_2 u(0)^2 / R^2} $$ {#eq:eql-interior-bound}
với các hằng số chỉ phụ thuộc vào $n$. Với hai biến, một cận loại này có từ công trình của Finn [@finn1954]. Bombieri, De Giorgi và Miranda chứng minh một cận bên trong với mọi $n$ [@bombieridegiorgimiranda1969], và Korevaar tìm ra một chứng minh chỉ cần nguyên lý cực đại [@korevaar1986]. @exr:eql-interior-bound hướng dẫn chứng minh đó. Nhờ một cận như thế, ta có thể giải bài toán Dirichlet với giá trị biên chỉ liên tục. Với các hàm điều hòa $u > 0$, cận này là $|\nabla u(0)| \le \frac nR \, u(0)$, không có hàm mũ.

::: check chk:eql-interior-gradient
1. Trong chứng minh của @prop:eql-gradient-maximum, vì sao $V$ khác rỗng?
2. Chứng minh không còn đúng ở chỗ nào với $- \sum a_{ij}(x, \nabla u) \, \partial_{ij} u = 0$?
3. Gọi $U$ là hình cầu đơn vị và đặt $g = \frac12 |x|^2 + x_1$. Hãy tìm $K$ từ @eq:eql-slope-constant. Nghiệm thật sự với $Q = -\Delta$ là gì, và độ dốc của nó bằng bao nhiêu?
4. @prop:eql-gradient-maximum có đúng với phương trình $Qu + u = 0$ không?
:::
