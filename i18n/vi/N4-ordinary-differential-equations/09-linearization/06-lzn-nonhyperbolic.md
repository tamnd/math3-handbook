---
title: "Khi tuyến tính hóa thất bại"
source: content/N4-ordinary-differential-equations/09-linearization/06-lzn-nonhyperbolic.md
source_hash: "5958fc57"
translator: agent
reviewed_by: ""
---

Các định lý của ba mục trước cần một điểm cân bằng hyperbolic. Mục này chứng tỏ rằng không thể bỏ giả thiết đó. Khi tuyến tính hóa có trị riêng trên trục ảo, các số hạng bậc cao hơn quyết định điều gì xảy ra, và một ma trận $A$ tương thích với những dáng điệu khác nhau.

## Một tâm không phải là tâm

::: proposition prop:lzn-center-fails (Tuyến tính hóa không quyết định được tại một tâm) {lean="none: thư viện này chỉ có phương trình của bán kính và nghiệm của nó, chưa có dáng điệu của các nghiệm theo dấu của ε"}
Với mỗi $\varepsilon \in \mathbb{R}$, hệ
$$ x' = -y + \varepsilon x (x^2 + y^2) , \qquad y' = x + \varepsilon y (x^2 + y^2) $$ {#eq:lzn-center-family}
có tại $\mathbf{0}$ tuyến tính hóa $\mathbf{y}' = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \mathbf{y}$, một tâm. Trong tọa độ cực nó có dạng $r' = \varepsilon r^3$, $\theta' = 1$, và nghiệm xuất phát từ bán kính $r_0 > 0$ có
$$ r(t) = \frac{r_0}{\sqrt{1 - 2 \varepsilon r_0^2 t}} . $$ {#eq:lzn-center-radius}
Vậy với $\varepsilon < 0$ mọi nghiệm dần tới $\mathbf{0}$ khi $t \to \infty$. Với $\varepsilon > 0$ mọi nghiệm khác $\mathbf{0}$ dần tới $\mathbf{0}$ khi $t \to -\infty$ và không bị chặn khi $t$ tăng, và với $\varepsilon = 0$ mọi quỹ đạo là một đường tròn.
:::

::: proof
Các số hạng $\varepsilon x(x^2 + y^2)$ và $\varepsilon y(x^2 + y^2)$ có bậc $3$, nên các đạo hàm của chúng triệt tiêu tại $\mathbf{0}$, và ma trận Jacobi tại đó là ma trận đã cho. Đặt $r^2 = x^2 + y^2$. Khi đó
$$ r r' = x x' + y y' = \varepsilon r^2 (x^2 + y^2) = \varepsilon r^4 , \qquad r^2 \theta' = x y' - y x' = x^2 + y^2 = r^2 , $$
nên $r' = \varepsilon r^3$ và $\theta' = 1$ ở mọi nơi có $r > 0$. Phương trình $r' = \varepsilon r^3$ tách biến được: $(r^{-2})' = -2 r^{-3} r' = -2\varepsilon$, nên $r(t)^{-2} = r_0^{-2} - 2\varepsilon t$, đó chính là @eq:lzn-center-radius. Với $\varepsilon < 0$ nó xác định với mọi $t \ge 0$ và dần tới $0$. Với $\varepsilon > 0$ nó xác định với mọi $t \le 0$, dần tới $0$ khi $t \to -\infty$, và dần tới $\infty$ khi $t \to 1/(2\varepsilon r_0^2)$. Với $\varepsilon = 0$ nó là hằng.
:::

Vậy gốc tọa độ là điểm hút với $\varepsilon < 0$, điểm đẩy với $\varepsilon > 0$, và một tâm với $\varepsilon = 0$. Ba trường hợp này đôi một không liên hợp: một liên hợp biến các nghiệm dần tới điểm cân bằng thành các nghiệm dần tới điểm cân bằng. @fig:lzn-center-spiral cho thấy hai đường xoắn ốc. Chúng chậm: với $\varepsilon < 0$ khoảng cách giảm như $t^{-1/2}$, chậm hơn mọi hàm mũ, nên @thm:lzn-attracting không thể đúng ở đây với bất kỳ tốc độ $\mu > 0$ nào.

::: figure fig:lzn-center-spiral {fig=n4-lzn-center-spiral width=0.8}
Hệ @eq:lzn-center-family với $\varepsilon = -0.1$ (trái), từ $(1.2, 0)$ với $0 \le t \le 60$, và với $\varepsilon = 0.1$ (phải), từ $(0.3, 0)$ với $0 \le t \le 54$. Các đường tròn nét đứt có bán kính bằng bán kính xuất phát. Tuyến tính hóa là cùng một tâm trong cả hai ô. Bên trái, bán kính đã giảm xuống $0.28$ tại $t = 60$. Bên phải, nó tăng tới $1.8$ tại $t = 54$, và nghiệm bùng nổ tại $t = 1/(2 \cdot 0.1 \cdot 0.09) \approx 55.6$.
:::

Hàm $V(x, y) = x^2 + y^2$ phát hiện ra sự khác biệt. Dọc theo các nghiệm $V' = 2 r r' = 2\varepsilon r^4$, có dấu của $\varepsilon$. Một hàm giảm dọc theo các nghiệm và có cực tiểu ngặt tại điểm cân bằng chứng minh rằng điểm cân bằng hút, ngay cả khi tuyến tính hóa không nói gì. Chương 10 biến điều này thành phương pháp hàm Lyapunov, phương pháp xử lý được nhiều điểm cân bằng không hyperbolic.

## Một trị riêng bằng không

Một trị riêng bằng không gây ra cùng rắc rối. Trong số chiều một, các phương trình $x' = -x^3$, $x' = x^3$ và $x' = x^2$ đều có tuyến tính hóa $y' = 0$ tại $0$. Phương trình thứ nhất hút, phương trình thứ hai đẩy, và với phương trình thứ ba các nghiệm tiến tới từ bên trái và rời đi về bên phải. Với mô hình SIR của @ex:lzn-sir, mọi điểm $(S_0, 0)$ là một điểm cân bằng, với các trị riêng $0$ và $\beta S_0 - \gamma$. Trị riêng $0$ có đường thẳng các điểm cân bằng là đường thẳng vectơ riêng của nó. Dưới ngưỡng, $S_0 < \rho$, mọi nghiệm ở gần dần tới một điểm cân bằng của đường thẳng, nhưng nói chung không tới chính $(S_0, 0)$. Vậy điểm cân bằng không hút, mặc dù không có trị riêng nào có phần thực dương. Các nghiệm xuất phát gần $(S_0, 0)$ kết thúc tại những điểm khác của đường thẳng ở gần nó.

Tại một điểm cân bằng không hyperbolic, một thay đổi nhỏ của hệ cũng có thể làm thay đổi số điểm cân bằng hoặc tạo ra các quỹ đạo tuần hoàn. Các thay đổi này là các rẽ nhánh của mục tiếp theo.

::: check chk:lzn-nonhyperbolic
1. Gốc tọa độ của $x' = -y - x^3$, $y' = x - y^3$ có phải là điểm hút không? Hãy dùng $V = x^2 + y^2$.
2. Với @eq:lzn-center-family với $\varepsilon = 1$ và $r_0 = 1$, khi nào nghiệm bùng nổ?
3. Hãy đưa ra một hệ trong mặt phẳng có tuyến tính hóa $\begin{pmatrix} 0 & 0 \\ 0 & -1 \end{pmatrix}$ tại $\mathbf{0}$ mà với nó $\mathbf{0}$ là điểm hút.
:::
