---
title: Phương trình như những mô hình
source: content/N4-ordinary-differential-equations/01-first-order/01-foe-models.md
source_hash: "30cb8dc1"
translator: agent
reviewed_by: ""
---

Một [[differential-equation|phương trình vi phân]] liên hệ một hàm chưa biết với các đạo hàm của nó. [Cấp]{.idx} của phương trình là cấp của đạo hàm cao nhất có mặt trong nó. Chương này xét các phương trình cấp một ở dạng chuẩn
$$ y' = f(t, y) , $$ {#eq:foe-normal-form}
trong đó $f$ là một hàm liên tục trên một tập mở $U$ của mặt phẳng (@def:ode-first-order). Một nghiệm là một hàm khả vi $y$ trên một khoảng $J$ với $(t, y(t)) \in U$ và $y'(t) = f(t, y(t))$ với mọi $t \in J$. Biến $t$ thường là thời gian. Một [[initial-value-problem|bài toán giá trị ban đầu]] thêm một điều kiện $y(t_0) = y_0$ (@def:solution-ivp). Trong N1, định lý Picard-Lindelöf cho đúng một nghiệm gần $t_0$ khi $f$ thỏa mãn một [[lipschitz-condition|điều kiện Lipschitz]] theo $y$ (@thm:picard-lindelof). Chương 3 mở rộng điều này cho các hệ và tìm khoảng dài nhất mà trên đó nghiệm tồn tại.

Một công thức chứa một hằng số tự do $C$ và cho một nghiệm với mỗi giá trị của $C$ là một [nghiệm tổng quát]{.idx}. Một nghiệm ứng với một giá trị của $C$ là một [nghiệm riêng]{.idx}. Hai phương pháp của N1 cho các nghiệm tổng quát. Một [[separable-equation|phương trình tách biến]] $y' = g(t) h(y)$ được giải bằng $\int dy/h(y) = \int g(t) \, dt$ (@prop:ode-separable). Một [[linear-differential-equation|phương trình vi phân tuyến tính]] $y' + a(t) y = b(t)$ được giải bằng [[integrating-factor|thừa số tích phân]] $e^{A(t)}$, trong đó $A' = a$ (@thm:linear-first-order):
$$ y(t) = e^{-A(t)} \Big( C + \int e^{A(s)} b(s) \, ds \Big) . $$ {#eq:foe-linear-solution}
Mục này lập bốn mô hình cấp một. Ba mô hình đầu là tuyến tính hoặc tách biến, nên các công thức này giải được chúng.

## Làm nguội

Một tách cà phê ở nhiệt độ $T$ đặt trong một căn phòng ở nhiệt độ $A$. Định luật làm nguội của Newton nói rằng nhiệt độ thay đổi với tốc độ tỉ lệ với hiệu $T - A$:
$$ T' = -k (T - A) , \qquad k > 0 . $$ {#eq:foe-cooling}
Phương trình này tuyến tính và tách biến. Với $u = T - A$, nó là $u' = -ku$, nên $u = u_0 e^{-kt}$ (@thm:exp-ode-unique), và
$$ T(t) = A + (T_0 - A) e^{-kt} . $$
Mỗi nghiệm tiến tới nhiệt độ phòng, từ trên xuống hoặc từ dưới lên, như trong @fig:foe-cooling. Hằng số $A$ là nghiệm hằng duy nhất.

::: example ex:foe-coffee (Một tách cà phê)
Cà phê ở $90^\circ$ trong một căn phòng ở $20^\circ$, và sau $5$ phút nó ở $70^\circ$. Khi đó $50 = 70 e^{-5k}$, nên $k = \tfrac15 \ln 1.4 = 0.0673$ mỗi phút. Cà phê đạt $40^\circ$ khi $20 = 70 e^{-kt}$, tức là tại $t = \ln 3.5 / k = 18.6$ phút. Hằng số $k$ có được từ hai lần đo, và sau đó mô hình dự đoán mọi nhiệt độ về sau.
:::

::: figure fig:foe-cooling {fig=n4-foe-cooling width=0.8}
Định luật làm nguội của Newton @eq:foe-cooling với $A = 20$ và $k = 0.0673$, cho các nhiệt độ ban đầu $90$, $50$ và $5$. Đường nét đứt $T = 20$ là nghiệm hằng. Điểm đánh dấu thời điểm cà phê của @ex:foe-coffee đạt $40^\circ$.
:::

## Pha trộn

Một bể chứa $100$ lít nước có $x(t)$ kilôgam muối. Nước muối với $0.2$ kilôgam muối trong mỗi lít chảy vào với tốc độ $5$ lít mỗi phút, và chất lỏng đã khuấy đều chảy ra với cùng tốc độ. Muối đi vào với tốc độ $5 \cdot 0.2 = 1$ kilôgam mỗi phút. Nó đi ra với tốc độ $5 \cdot x/100$, vì mỗi lít trong bể chứa $x/100$ kilôgam. Vậy
$$ x' = 1 - \frac{x}{20} . $$
Đây là một định luật làm nguội với $k = 1/20$ và $A = 20$. Từ $x(0) = 0$, nghiệm là $x(t) = 20 (1 - e^{-t/20})$. Lượng muối tiến tới $20$ kilôgam, lượng ứng với nồng độ của dòng chảy vào, và đạt một nửa lượng đó tại $t = 20 \ln 2 = 13.9$ phút. Nếu dòng chảy ra chậm hơn dòng chảy vào, chẳng hạn $4$ lít mỗi phút, thể tích $V(t) = 100 + t$ tăng, và phương trình có hệ số $4/V(t)$ thay cho $1/20$. Khi đó nó là tuyến tính với một hệ số biến thiên, và @eq:foe-linear-solution vẫn giải được nó (@exr:foe-classify).

## Rơi có lực cản

Một vật có khối lượng $m$ rơi trong không khí. Trọng lực kéo nó xuống với lực $mg$, và ở tốc độ cao không khí đẩy ngược lại với một lực $cv^2$, trong đó $v$ là tốc độ hướng xuống. Định luật thứ hai của Newton cho
$$ m v' = mg - c v^2 , \qquad\text{hay}\qquad v' = g \Big( 1 - \frac{v^2}{v_T^2} \Big), \quad v_T = \sqrt{mg/c} . $$ {#eq:foe-drag}
Phương trình này tách biến, và không tuyến tính. Với $0 \le v < v_T$, phân tích thành phân thức đơn giản cho
$$ \int \frac{dv}{1 - v^2/v_T^2} = \frac{v_T}{2} \ln \frac{v_T + v}{v_T - v} = g t + C . $$
Từ $v(0) = 0$ ta được $C = 0$, và giải ra $v$ cho
$$ v(t) = v_T \tanh \frac{g t}{v_T} . $$
Kiểm tra trực tiếp: $v' = g \, (1 - \tanh^2(gt/v_T)) = g (1 - v^2/v_T^2)$. Tốc độ tăng tới [vận tốc giới hạn]{.idx} $v_T$ và không bao giờ đạt tới nó. Hằng số $v_T$ lại là một nghiệm hằng. Một nghiệm hằng kiểu này là một điểm cân bằng, và @sec:foe-phase-line nghiên cứu các điểm cân bằng nói chung.

## Tăng trưởng của một quần thể

Một quần thể có kích thước $y$ với số sinh và số chết tỉ lệ với kích thước của nó tăng theo $y' = ry$. Khi thức ăn có hạn, tốc độ giảm khi quần thể tăng, và mô hình đơn giản nhất là [[logistic-equation|phương trình logistic]]
$$ y' = r y \Big( 1 - \frac{y}{K} \Big) , $$ {#eq:foe-logistic}
với tốc độ tăng trưởng $r > 0$ và sức chứa $K > 0$ (@eq:ode-logistic). N1 đã giải nó bằng phương pháp tách biến: nghiệm với $y(0) = y_0 > 0$ là $y(t) = K / \big(1 + (K/y_0 - 1) e^{-rt}\big)$ (@eq:ode-logistic-solution). @sec:foe-substitutions giải nó lần thứ hai như một phương trình Bernoulli, và @sec:foe-phase-line đọc hành vi của nó mà không cần công thức.

## Những gì công thức che giấu

Một nghiệm tổng quát có thể bỏ sót nghiệm. Với $y' = y^2$, phương pháp tách biến cho $y = 1/(C - t)$, và không giá trị nào của $C$ cho nghiệm $y = 0$. Một nghiệm tổng quát cũng có thể che giấu khoảng tồn tại. Hàm $1/(C - t)$ là một nghiệm trên $(-\infty, C)$ và, như một nghiệm khác, trên $(C, \infty)$. Một nghiệm luôn là một hàm trên một khoảng, và Chương 3 làm rõ điều này bằng nghiệm cực đại.

::: pitfall pit:foe-general-solution (Một công thức không phải là tập mọi nghiệm)
Một nghiệm tổng quát với một hằng số không nhất thiết chứa mọi nghiệm. Hãy kiểm tra riêng các nghiệm hằng $y = c$ với $f(t, c) = 0$ với mọi $t$, và cho mỗi nghiệm cùng với khoảng của nó. Dưới một điều kiện Lipschitz, mỗi nghiệm được xác định bởi một giá trị (@thm:picard-lindelof). Vậy một công thức nhận mỗi giá trị ban đầu $y(t_0)$ đúng một lần, với một $t_0$ cố định, thì cho mọi nghiệm gần $t_0$.
:::

Bốn mô hình có chung một dạng. Tốc độ thay đổi là tổng của một phần được và một phần mất, và mỗi phần phụ thuộc vào trạng thái hiện tại. Chỉ có vật rơi và quần thể cần một hàm $f$ phi tuyến. Phần lớn các mô hình đáng quan tâm là phi tuyến, và phần còn lại của chương đưa ra các phương pháp cho chúng.

::: check chk:foe-models
1. Mô hình nào trong bốn mô hình là tuyến tính, và mô hình nào là tách biến?
2. Trong mô hình vật rơi, tìm $v(t)$ khi vật bắt đầu với tốc độ $v(0) = 2 v_T$. Tốc độ có đạt tới $v_T$ không?
3. Nước ở $10^\circ$ được đặt vào một lò ở $200^\circ$ và ở $50^\circ$ sau $4$ phút. Dùng định luật làm nguội để tìm nhiệt độ của nó sau $8$ phút.
:::
