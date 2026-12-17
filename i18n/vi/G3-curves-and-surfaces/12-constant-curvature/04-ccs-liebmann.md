---
title: "Định lý Liebmann"
source: content/G3-curves-and-surfaces/12-constant-curvature/04-ccs-liebmann.md
source_hash: "5a0e4605"
translator: agent
reviewed_by: ""
---

Mặt cầu có độ cong hằng, và Heinrich Liebmann chứng minh vào năm 1899 rằng nó là mặt compact duy nhất có tính chất này [@liebmann1899]. Đây là **định lý Liebmann**. Hai năm sau Hilbert đưa ra một chứng minh ngắn, từ một bổ đề về độ cong chính lớn nhất và nhỏ nhất [@hilbert1901]. Mục này chứng minh bổ đề, định lý, và một định lý thứ hai về các mặt có độ cong trung bình hằng.

## Bản đồ theo các đường cong chính

Gần mỗi điểm ta có thể chọn một pháp tuyến đơn vị, và cùng với nó các độ cong chính $k_1 \ge k_2$ của @def:gmap-principal-curvatures. Theo @prop:gcv-principal-from-kh chúng là $k_{1,2} = H \pm \sqrt{H^2 - K}$, nên chúng liên tục. Ngoài các điểm rốn $k_1 > k_2$, và khi đó chúng trơn. Các chứng minh của mục này và mục sau dùng hai loại bản đồ khớp với hình dạng của mặt. Ta phát biểu sự tồn tại của chúng và không chứng minh.

::: lemma lem:ccs-special-charts (Bản đồ theo các đường cong chính và theo các đường tiệm cận)
1. Gần một điểm không phải điểm rốn có một bản đồ mà các đường tọa độ là các đường cong chính. Trong bản đồ đó $F = f = 0$.
2. Gần một điểm có $K < 0$ có một bản đồ mà các đường tọa độ là các đường tiệm cận. Trong bản đồ đó $e = g = 0$.
:::

Cả hai phần đến từ định lý nói rằng hai trường hướng trơn độc lập, gần một điểm, là các hướng tọa độ của một bản đồ [@docarmo2016, Section 3-4]. Trong một bản đồ loại thứ nhất với $\mathbf{x}_u$ theo hướng của $k_1$, ma trận của $-d\mathbf{N}$ là ma trận chéo, nên $e = k_1E$ và $g = k_2G$. Các phương trình Codazzi-Mainardi (@thm:egr-codazzi) với $F = f = 0$ trở thành
$$ e_v = \frac{E_v}{2}\Big( \frac{e}{E} + \frac{g}{G} \Big) , \qquad g_u = \frac{G_u}{2}\Big( \frac{e}{E} + \frac{g}{G} \Big) . $$ {#eq:ccs-codazzi-lines}
Thay $e = k_1E$ vào phương trình thứ nhất. Khi đó $(k_1)_vE + k_1E_v = \tfrac12 E_v(k_1 + k_2)$, và phương trình thứ hai cũng vậy với $g = k_2G$. Vậy
$$ E_v = -\frac{2E\,(k_1)_v}{k_1 - k_2} , \qquad G_u = \frac{2G\,(k_2)_u}{k_1 - k_2} . $$ {#eq:ccs-ev-gu}

## Bổ đề Hilbert

::: theorem thm:ccs-hilbert-lemma (Bổ đề Hilbert)
Cho $p$ là một điểm của $S$ không phải điểm rốn, sao cho $k_1 > k_2$ tại $p$. Nếu $k_1$ có một cực đại địa phương tại $p$ và $k_2$ có một cực tiểu địa phương tại $p$, thì $K(p) \le 0$.
:::

::: proof
Lấy một bản đồ theo các đường cong chính quanh $p = \mathbf{x}(u_0, v_0)$ như trong @lem:ccs-special-charts, với $\mathbf{x}_u$ theo hướng của $k_1$, đủ nhỏ để $k_1 > k_2$ trên nó. Tại $p$ các đạo hàm cấp một của $k_1$ và $k_2$ bằng $0$, nên $E_v = G_u = 0$ tại $p$ theo @eq:ccs-ev-gu. Hàm $v \mapsto k_1(u_0, v)$ có một cực đại địa phương tại $v_0$, nên $(k_1)_{vv} \le 0$ tại đó. Tương tự $(k_2)_{uu} \ge 0$ tại $p$. Lấy đạo hàm @eq:ccs-ev-gu. Mọi số hạng chứa $(k_1)_v$ hoặc $(k_2)_u$ triệt tiêu tại $p$, và
$$ E_{vv} = -\frac{2E\,(k_1)_{vv}}{k_1 - k_2} \ge 0 , \qquad G_{uu} = \frac{2G\,(k_2)_{uu}}{k_1 - k_2} \ge 0 \qquad \text{tại } p . $$
Công thức cho tọa độ trực giao (@thm:egr-orthogonal) là
$$ K = -\frac{1}{2\sqrt{EG}} \Big[ \Big( \frac{E_v}{\sqrt{EG}} \Big)_v + \Big( \frac{G_u}{\sqrt{EG}} \Big)_u \Big] . $$
Tại $p$ các số hạng chứa $E_v$ và $G_u$ triệt tiêu, nên $K(p) = -(E_{vv} + G_{uu})/(2EG) \le 0$.
:::

Bổ đề nói rằng tại một điểm có $K > 0$, độ cong chính lớn hơn không thể có cực đại trong khi độ cong chính nhỏ hơn có cực tiểu, trừ khi điểm đó là điểm rốn. @fig:ccs-hilbert-lemma cho thấy một điểm trên một mặt xuyến nơi các giả thiết được thỏa mãn.

::: figure fig:ccs-hilbert-lemma {fig=g3-ccs-hilbert-lemma width=1.0}
Trái: mặt xuyến $\big( (2 + \cos v)\cos u, \ (2 + \cos v)\sin u, \ \sin v \big)$ với xích đạo trong $v = \pi$ của nó. Phải: các độ cong chính $k_1 = 1$ và $k_2 = \cos v/(2 + \cos v)$ và độ cong Gauss $K = k_1k_2$ theo $v$. Trên xích đạo trong $k_1$ có cực đại, $k_2$ có cực tiểu, và $K = -1 \le 0$, như bổ đề Hilbert nói.
:::

## Các định lý

::: theorem thm:ccs-liebmann (Liebmann)
Một mặt chính quy compact liên thông $S$ có độ cong Gauss hằng $K$ là một mặt cầu bán kính $1/\sqrt{K}$.
:::

::: proof
Theo @thm:gcv-compact-elliptic, $S$ có một điểm nơi $K > 0$, nên hằng số $K$ dương. Khi đó $H^2 \ge K > 0$, nên $H \ne 0$. Tại mỗi điểm chọn pháp tuyến đơn vị với $H > 0$. Với cách chọn này $k_1 = H + \sqrt{H^2 - K}$ và $k_2 = K/k_1$ là các hàm liên tục trên $S$ với $k_1 \ge k_2 > 0$.

Mặt là compact, nên $k_1$ có cực đại tại một điểm $p$ nào đó. Vì $k_2 = K/k_1$ và $K$ là hằng, $k_2$ có cực tiểu tại $p$. Nếu $p$ không phải điểm rốn, bổ đề Hilbert sẽ cho $K(p) \le 0$. Vậy $p$ là điểm rốn, và với mỗi $q \in S$
$$ k_1(p) \ge k_1(q) \ge k_2(q) \ge k_2(p) = k_1(p) . $$
Vậy mỗi điểm của $S$ là điểm rốn, và theo @thm:gmap-umbilical mặt liên thông $S$ nằm trong một mặt phẳng hoặc trong một mặt cầu $\Sigma$. Vì $K > 0$, nó nằm trong một mặt cầu, bán kính $1/\sqrt{K}$. Tập $S$ là compact, nên nó đóng trong $\Sigma$. Phép nhúng chính tắc của $S$ vào $\Sigma$ là một vi phôi địa phương theo @thm:rsf-inverse-function, vì vi phân của nó là ánh xạ đồng nhất của $T_pS = T_p\Sigma$. Vậy $S$ mở trong $\Sigma$. Mặt cầu liên thông, nên $S = \Sigma$.
:::

Cùng chứng minh đó đúng khi $H$ là hằng thay cho $K$.

::: theorem thm:ccs-constant-mean (Mặt compact có độ cong trung bình hằng)
Một mặt chính quy compact liên thông $S$ có $K > 0$ và độ cong trung bình hằng $H$ là một mặt cầu.
:::

::: proof
Chọn pháp tuyến với $H > 0$ tại mỗi điểm, như trước. Khi đó $k_1 = H + \sqrt{H^2 - K}$ lớn nhất nơi $K$ nhỏ nhất, và $k_2 = 2H - k_1$ nhỏ nhất ở đó. Cho $p$ là một điểm nơi $K$ đạt cực tiểu trên $S$. Nếu $p$ không phải điểm rốn, bổ đề Hilbert sẽ cho $K(p) \le 0$. Vậy $p$ là điểm rốn, $H^2 - K(p) = 0$, và $H^2 - K(q) \le H^2 - K(p) = 0$ với mỗi $q \in S$. Vậy mỗi điểm là điểm rốn, và phần cuối của chứng minh trước áp dụng được.
:::

Một bong bóng xà phòng có độ cong trung bình hằng, vì hiệu giữa áp suất bên trong và bên ngoài là một bội hằng của $H$, theo định luật Young và Laplace. Alexandrov chứng minh vào năm 1962 rằng mỗi mặt nhúng compact có $H$ hằng là một mặt cầu, không cần điều kiện $K > 0$ [@alexandrov1962]. Điều kiện mặt không tự cắt không thể bỏ đi: Wente tìm ra vào năm 1986 một mặt xuyến có độ cong trung bình hằng tự cắt [@wente1986].

::: check chk:ccs-liebmann
1. Vì sao định lý Liebmann không áp dụng cho mặt hình con suốt của @sec:ccs-revolution, hay cho mặt trụ?
2. Trên mặt xuyến của @fig:ccs-hilbert-lemma, $k_2$ đạt cực đại ở đâu, và $K$ ở đó bằng bao nhiêu? Vì sao bổ đề Hilbert không nói gì tại điểm đó?
3. Ellipsoid $x^2 + y^2 + z^2/4 = 1$ là compact và có $K > 0$. @thm:ccs-constant-mean nói gì về độ cong trung bình của nó?
:::
