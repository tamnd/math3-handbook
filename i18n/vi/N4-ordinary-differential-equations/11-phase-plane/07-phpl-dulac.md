---
title: "Loại trừ các quỹ đạo tuần hoàn"
source: content/N4-ordinary-differential-equations/11-phase-plane/07-phpl-dulac.md
source_hash: "46c14191"
translator: agent
reviewed_by: ""
---

Chỉ số đã cho một phép thử đầu tiên: một quỹ đạo đóng phải bao quanh các điểm cân bằng có tổng chỉ số bằng $1$. Phép thử không nói gì khi các chỉ số khớp. Hệ Duffing có cản @eq:phpl-duffing có một điểm tiêu chỉ số $1$ tại $(1, 0)$, nên chỉ số cho phép một quỹ đạo đóng quanh nó, và cả một quỹ đạo đóng quanh cả ba điểm cân bằng. Dù vậy, chân dung pha của @fig:phpl-duffing không cho thấy quỹ đạo nào như thế, và ma sát gợi ý lý do: năng lượng bị mất sau mỗi vòng, nên một nghiệm không thể trở lại nơi nó xuất phát. Mục này biến ý tưởng đó thành hai phép thử. Phép thứ nhất dùng một hàm giảm dọc theo các nghiệm. Phép thứ hai dùng định lý Green: dọc theo một quỹ đạo đóng, trường tiếp xúc với quỹ đạo, nên thông lượng của nó qua quỹ đạo bằng $0$, và độ phân kỳ bên trong phải nhận cả hai dấu.

## Hệ gradient

Cho $V \colon W \to \mathbb{R}$ thuộc lớp $C^2$. Hệ $\mathbf{x}' = -\nabla V(\mathbf{x})$ được gọi là một hệ gradient. Các nghiệm của nó chạy xuống dốc trên đồ thị của $V$, cắt ngang các đường mức và theo hướng mà $V$ giảm nhanh nhất.

::: proposition prop:phpl-gradient-no-cycle (Hệ gradient không có quỹ đạo đóng)
Cho $V \colon W \to \mathbb{R}$ thuộc lớp $C^2$. Dọc theo mỗi nghiệm của $\mathbf{x}' = -\nabla V(\mathbf{x})$ không phải là điểm cân bằng, $V$ giảm ngặt. Vậy hệ không có quỹ đạo đóng nào.
:::

::: proof
Cho $\mathbf{x}$ là một nghiệm. Theo quy tắc dây chuyền
$$ \frac{d}{dt} V(\mathbf{x}(t)) = \nabla V(\mathbf{x}(t)) \cdot \mathbf{x}'(t) = - \lVert \mathbf{x}'(t) \rVert^2 . $$
Nếu $\mathbf{x}'(t_0) = \mathbf{0}$ với một $t_0$ nào đó, thì $\mathbf{x}(t_0)$ là một điểm cân bằng, và theo tính duy nhất $\mathbf{x}$ là hằng. Vậy với một nghiệm không phải là điểm cân bằng, đạo hàm âm tại mọi thời điểm, và $V(\mathbf{x}(t))$ giảm ngặt. Nếu một nghiệm như vậy có một chu kỳ $T > 0$, thì $V(\mathbf{x}(T)) = V(\mathbf{x}(0))$, mâu thuẫn với tính giảm ngặt.
:::

::: lean prop:phpl-gradient-no-cycle
:::

Chứng minh không dùng mặt phẳng, và kết quả đúng trong $\mathbb{R}^n$. Để nhận ra một hệ gradient, hãy nhớ lại từ N2 rằng trên một tập mở hình sao, một trường thuộc lớp $C^1$ là một gradient khi và chỉ khi rot vô hướng của nó bằng $0$ (@prop:li-conservative-closed, @thm:poincare-lemma). Vậy khi $W$ là hình sao, hệ @eq:phpl-system là một hệ gradient khi và chỉ khi $\partial f / \partial y = \partial g / \partial x$ trên $W$.

::: example ex:phpl-gradient (Một hệ gradient và một hệ bảo toàn)
Hệ $x' = -2x - 2xy$, $y' = -x^2 - 2y$ trên $\mathbb{R}^2$ có $\partial f / \partial y = -2x = \partial g / \partial x$. Thật vậy, nó là $-\nabla V$ với $V(x, y) = x^2 y + x^2 + y^2$, và theo @prop:phpl-gradient-no-cycle nó không có quỹ đạo đóng nào. Các điểm cân bằng của nó là điểm cực tiểu $(0, 0)$ của $V$, một điểm nút ổn định, và các điểm yên ngựa $(\pm \sqrt2, -1)$. Con lắc $x' = y$, $y' = -\sin x$ không phải là một hệ gradient: ở đây $\partial f / \partial y = 1$ và $\partial g / \partial x = -\cos x$. Trường của nó tiếp xúc với các đường mức của năng lượng, trong khi một trường gradient sẽ cắt chúng theo một góc vuông, và nó có nhiều quỹ đạo đóng.
:::

## Tiêu chuẩn của Bendixson và Dulac

Cho $\Gamma$ là một quỹ đạo đóng và cho $R$ là $\Gamma$ cùng với phần trong của nó. Tại mỗi điểm của $\Gamma$, trường $\mathbf{f}$ là vận tốc của một nghiệm, nên nó tiếp xúc với $\Gamma$ và thành phần của nó theo pháp tuyến ngoài $\mathbf{n}$ bằng $0$. Theo định lý Green ở dạng thông lượng (@prop:green-flux-form)
$$ \iint_R \operatorname{div} \mathbf{f} \, dA = \int_\Gamma \mathbf{f} \cdot \mathbf{n} \, ds = 0 . $$ {#eq:phpl-flux-zero}
Vậy $\operatorname{div} \mathbf{f} = \partial f / \partial x + \partial g / \partial y$ không thể dương trên toàn bộ $R$, cũng không thể âm trên toàn bộ miền đó. Bendixson phát biểu phép thử này năm 1901. Dulac nhận thấy rằng các quỹ đạo không thay đổi khi trường được nhân với một hàm dương, còn độ phân kỳ thì thay đổi. Sự tự do đó làm phép thử mạnh hơn nhiều.

::: definition def:phpl-dulac (Hàm Dulac)
Cho $D \subseteq W$ mở. Một hàm $B \colon D \to \mathbb{R}$ thuộc lớp $C^1$ là một **hàm Dulac** của $\mathbf{f}$ trên $D$ nếu
$$ \operatorname{div} (B \mathbf{f}) = \frac{\partial (B f)}{\partial x} + \frac{\partial (B g)}{\partial y} $$
$\ge 0$ tại mọi điểm của $D$ hoặc $\le 0$ tại mọi điểm của $D$, và không đồng nhất bằng $0$ trên bất kỳ tập con mở khác rỗng nào của $D$.
:::

::: lean def:phpl-dulac
:::

Hằng số $B = 1$ là một hàm Dulac trên $D$ khi $\operatorname{div} \mathbf{f}$ có một dấu ở đó. Điều kiện về các tập con mở cho phép $\operatorname{div}(B \mathbf{f})$ triệt tiêu trên một đường cong hoặc tại một vài điểm.

::: theorem thm:phpl-dulac (Tiêu chuẩn của Bendixson và Dulac)
Cho $D \subseteq W$ là một tập mở sao cho phần trong của mọi đường cong đóng đơn trong $D$ nằm trong $D$, và cho $B$ là một hàm Dulac của $\mathbf{f}$ trên $D$. Khi đó không có quỹ đạo đóng nào của @eq:phpl-system nằm trong $D$.
:::

::: proof
Giả sử một quỹ đạo đóng $\Gamma$ nằm trong $D$, và cho $\mathbf{x}$ là một nghiệm trên nó với chu kỳ nhỏ nhất $T > 0$. Trên $[0, T]$, nghiệm là một đường cong đóng đơn thuộc lớp $C^1$, và tiếp tuyến $\mathbf{x}'(t) = \mathbf{f}(\mathbf{x}(t))$ của nó không bao giờ bằng $\mathbf{0}$. Gọi $U$ là phần trong của $\Gamma$ và $R = \Gamma \cup U$. Theo giả thiết về $D$, $R \subseteq D$. Trường $\mathbf{F} = B \mathbf{f}$ thuộc lớp $C^1$ trên tập mở $D$, nên @prop:green-flux-form áp dụng được cho nó trên $R$. Tại mỗi điểm của $\Gamma$, $\mathbf{F}$ là một bội của tiếp tuyến, nên $\mathbf{F} \cdot \mathbf{n} = 0$, và
$$ \iint_R \operatorname{div} (B \mathbf{f}) \, dA = 0 . $$
Giả sử $\operatorname{div}(B \mathbf{f}) \ge 0$ trên $D$; trường hợp còn lại giống như vậy với các dấu đảo ngược. Tập $U$ mở và khác rỗng, nên theo định nghĩa có một điểm $\mathbf{p} \in U$ với $\delta = \operatorname{div}(B \mathbf{f})(\mathbf{p}) > 0$. Độ phân kỳ liên tục, nên nó lớn hơn $\delta / 2$ trên một hình tròn $K \subseteq U$ tâm $\mathbf{p}$. Khi đó tích phân trên $R$ ít nhất là $\frac{\delta}{2} \operatorname{area}(K) > 0$, mâu thuẫn.
:::

Giả thiết về $D$ đúng với mọi tập mở hình sao, nên đúng với các hình tròn, các nửa mặt phẳng, các dải và các góc phần tư. Thật vậy, cho $D$ là hình sao đối với $\mathbf{c}$, và cho $\mathbf{q} \notin D$. Nếu một điểm $\mathbf{q} + s(\mathbf{q} - \mathbf{c})$ với $s \ge 0$ nằm trong $D$, thì đoạn thẳng từ điểm đó tới $\mathbf{c}$ sẽ nằm trong $D$ và đi qua $\mathbf{q}$. Vậy nửa đường thẳng xuất phát từ $\mathbf{q}$ đi ra xa $\mathbf{c}$ không gặp $D$, và do đó không gặp mọi đường cong trong $D$. Một tập liên thông không bị chặn không gặp một đường cong đóng đơn thì nằm ở phần ngoài của đường cong đó, nên $\mathbf{q}$ nằm ngoài mọi đường cong đóng đơn trong $D$.

::: example ex:phpl-dulac-duffing (Ma sát loại trừ các chu trình)
Với hệ Duffing có cản @eq:phpl-duffing, $\operatorname{div} \mathbf{f} = \frac{\partial y}{\partial x} + \frac{\partial}{\partial y}\big( x - x^3 - \tfrac14 y \big) = -\tfrac14$. Vậy $B = 1$ là một hàm Dulac trên $\mathbb{R}^2$, và hệ hoàn toàn không có quỹ đạo đóng nào. Điều tương tự đúng với $x'' + c x' + U'(x) = 0$ với mọi $c \ne 0$ và mọi $U$ thuộc lớp $C^2$, vì độ phân kỳ là $-c$.
:::

::: example ex:phpl-dulac-lv (Các chu trình dễ vỡ của Lotka và Volterra)
Cho $a, b, c, d, e > 0$, và cho con mồi cạnh tranh với chính nó:
$$ x' = x (a - e x - b y) , \qquad y' = y (-c + d x) . $$ {#eq:phpl-lv-logistic}
Ở đây $\operatorname{div} \mathbf{f} = a - 2 e x - b y - c + d x$ nhận cả hai dấu trong $Q$, và $B = 1$ không giúp được gì. Lấy $B(x, y) = 1 / (x y)$ trên góc phần tư mở $Q$. Khi đó $B \mathbf{f} = \big( (a - e x - b y) / y , \, (-c + d x) / x \big)$ và
$$ \operatorname{div} (B \mathbf{f}) = -\frac{e}{y} + 0 < 0 \quad \text{trên } Q . $$
Góc phần tư là tập lồi, nên theo @thm:phpl-dulac không có quỹ đạo đóng nào nằm trong $Q$. Đây là khẳng định của @pit:phpl-lv-fragile.
:::

Cùng hàm $B = 1 / (x y)$ đó không cho thông tin gì với chính hệ Lotka-Volterra @eq:phpl-lotka-volterra, tức là trường hợp $e = 0$: khi đó $\operatorname{div}(B \mathbf{f}) = 0$ trên toàn bộ $Q$, và hệ có một quỹ đạo đóng đi qua mọi điểm của $Q$ trừ $\mathbf{p}$. Độ phân kỳ triệt tiêu không phải là ngẫu nhiên. Khi $\operatorname{div}(B \mathbf{f}) = 0$ trên một tập hình sao, trường $(-B g, B f)$ có rot vô hướng bằng $0$, nên nó là gradient của một hàm $H$ theo @thm:poincare-lemma, và $H$ là một tích phân đầu: $\frac{d}{dt} H(\mathbf{x}) = -B g f + B f g = 0$. Với $B = 1/(xy)$, hàm $H$ này, sai khác dấu, chính là hàm @eq:phpl-lv-integral.

Với các loài cạnh tranh @eq:phpl-competition, cùng hàm $B = 1/(xy)$ cho $\operatorname{div}(B \mathbf{f}) = -1/y - 1/x < 0$ trên $Q$, và một lần nữa không có quỹ đạo đóng nào nằm trong $Q$. @ex:phpl-competition-no-cycle đã tìm ra điều này bằng chỉ số. Phép thử Dulac không cần biết các điểm cân bằng, và nó dùng được cho $x' = x(a_1 - b_1 x - c_1 y)$, $y' = y(a_2 - b_2 x - c_2 y)$ với mọi $b_1, c_2 > 0$, kể cả khi điểm cân bằng trong $Q$ là một điểm nút chỉ số $1$.

Không có quy tắc nào tìm ra một hàm Dulac trong trường hợp tổng quát. Với các mô hình quần thể, nơi các trục bất biến, hãy thử $B = x^p y^q$ và chọn các số mũ để độ phân kỳ đơn giản. Với một phương trình $x'' + h(x, x') = 0$, hãy thử $B = 1$ trước rồi $B = e^{k x}$ hoặc $B = e^{k y}$.

## Nơi phép thử dừng lại

Phép thử của @thm:phpl-dulac chỉ đúng trên miền $D$, và nhiều hệ có độ phân kỳ đổi dấu. Khi đó phép thử vẫn cho biết nơi một quỹ đạo đóng không thể nằm, và điều đó thường có ích. @fig:phpl-dulac cho thấy hai trường hợp.

::: example ex:phpl-van-der-pol-strip (Dải của van der Pol)
Phương trình van der Pol $x'' - \mu (1 - x^2) x' + x = 0$ với $\mu > 0$ là hệ
$$ x' = y , \qquad y' = \mu (1 - x^2) y - x . $$ {#eq:phpl-van-der-pol}
Độ phân kỳ của nó là $\mu (1 - x^2)$, dương trên dải $|x| < 1$. Dải là tập lồi, nên không có quỹ đạo đóng nào nằm trong nó. Điểm cân bằng duy nhất là $(0, 0)$, với vết $\mu > 0$ và định thức $1$, một điểm nút hay điểm tiêu không ổn định chỉ số $1$. Chương 12 chứng minh rằng hệ có một quỹ đạo đóng, và phát biểu rằng nó chỉ có một. Theo ví dụ này, quỹ đạo đó phải rời khỏi dải, như đường cong màu nhấn của @fig:phpl-dulac (a).
:::

::: figure fig:phpl-dulac {fig=n4-phpl-dulac panels=2 width=1.0}
Nơi độ phân kỳ có một dấu. (a) Hệ van der Pol @eq:phpl-van-der-pol với $\mu = 1$: độ phân kỳ dương trên dải tô bóng $|x| < 1$, và quỹ đạo đóng (màu nhấn) rời khỏi dải. (b) Hệ @eq:phpl-ring: độ phân kỳ $2 - 4 r^2$ âm trên hình vành khăn tô bóng $r > 1/\sqrt2$, vậy mà đường tròn đơn vị (màu nhấn) là một quỹ đạo đóng nằm trong đó, vì hình vành khăn có một lỗ.
:::

::: pitfall pit:phpl-dulac-holes (Miền không được có lỗ)
Không thể bỏ giả thiết về $D$. Trong tọa độ cực, hệ
$$ x' = x (1 - x^2 - y^2) - y , \qquad y' = y (1 - x^2 - y^2) + x $$ {#eq:phpl-ring}
là $r' = r(1 - r^2)$, $\theta' = 1$, nên đường tròn đơn vị là một quỹ đạo đóng, chạy ngược chiều kim đồng hồ. Độ phân kỳ là $2 (1 - r^2) - 2 x^2 - 2 y^2 = 2 - 4 r^2$, âm trên hình vành khăn $D = \{ r > 1/\sqrt2 \}$, và đường tròn đơn vị nằm trong $D$. Chứng minh đổ vỡ vì phần trong của đường tròn chứa hình tròn $r \le 1/\sqrt2$, vốn không thuộc $D$, và ở đó độ phân kỳ dương. Trên một hình vành khăn, điều mà định lý Green thực sự cho là có nhiều nhất một quỹ đạo đóng bao quanh lỗ (@exr:phpl-dulac-annulus).
:::

Vậy ta có ba cách loại trừ các quỹ đạo đóng: chỉ số của các điểm cân bằng bên trong, một hàm giảm dọc theo các nghiệm, và phép thử Dulac. Không cách nào trong số đó chứng minh rằng một quỹ đạo đóng tồn tại. Đó là chủ đề của Chương 12, và hệ @eq:phpl-ring, với đường tròn hút mọi quỹ đạo trừ điểm cân bằng, là ví dụ đầu tiên ở đó.

::: check chk:phpl-dulac
1. Hệ $x' = y + x^3$, $y' = -x + y^3$ có quỹ đạo đóng không?
2. $x' = y$, $y' = x$ có phải là một hệ gradient không? $x' = y$, $y' = -x$ thì sao?
3. Vì sao @thm:phpl-dulac với $B = 1/(xy)$ không loại trừ được các quỹ đạo đóng của @eq:phpl-lotka-volterra?
:::
