---
title: "Ba đường cong"
source: content/G6-riemann-surfaces/08-algebraic-curves/01-acrv-examples.md
source_hash: "ea5dcabc"
translator: agent
reviewed_by: ""
---

Cuốn sách đã nhiều lần gặp ba mặt compact: một xuyến, mặt $y^2 = x^5 - 1$ và đường bậc bốn Klein. Mỗi mặt trong số đó là một đường cong cho bởi các đa thức. Ta gom lại những gì đã biết về chúng, và hỏi chúng đặc biệt đến mức nào.

::: example ex:acrv-torus (Xuyến như một đường bậc ba)
Cho $X = \mathbb{C}/\Lambda$. Theo @prop:divl-torus-cubic, ánh xạ $(\wp : \wp' : 1)$ nhúng $X$ vào $\mathbb{P}^2$ với ảnh $Y^2 Z = 4 X^3 - g_2 X Z^2 - g_3 Z^3$. Theo @thm:ell-rational-in-wp, mỗi hàm phân hình trên $X$ là một biểu thức hữu tỉ của $\wp$ và $\wp'$. Bản thân phương trình đến từ một phép đếm. Bảy hàm
$$ 1, \ \wp, \ \wp', \ \wp^2, \ \wp \wp', \ \wp^3, \ \wp'^2 $$ {#eq:acrv-seven}
có cực điểm cấp nhiều nhất $6$ tại $0$ và không có cực điểm nào khác. Chúng nằm trong $L(6 [0])$, không gian có số chiều $6$ theo @prop:divl-torus-spaces. Vậy chúng thỏa mãn một hệ thức tuyến tính, và hệ thức này chính là phương trình bậc ba.
:::

::: example ex:acrv-genus-two (Một mặt giống 2)
Cho $X$ là mặt compact của $y^2 = x^5 - 1$, với bản đồ thứ hai $v^2 = u - u^6$ của @eq:rsurf-second-chart, trong đó $u = 1/x$ và $v = y/x^3$. Tại $\infty$, các hàm $x$ và $y$ có cực điểm cấp $2$ và $5$. Mười hàm
$$ 1, \ x, \ x^2, \ y, \ x^3, \ xy, \ x^4, \ x^2 y, \ x^5, \ y^2 $$ {#eq:acrv-ten}
nằm trong $L(10 \infty)$, không gian có số chiều $9$ theo @prop:divl-hyperelliptic-basis. Lại có một hệ thức tuyến tính, đó là $y^2 - x^5 + 1 = 0$. Bao đóng xạ ảnh của đường cong trong $\mathbb{P}^2$ kỳ dị tại điểm ở vô cực của nó. Nhưng $(1 : x : x^2 : y)$ nhúng $X$ vào $\mathbb{P}^3$ (@ex:divl-genus-two-map).
:::

::: example ex:acrv-klein (Đường bậc bốn Klein)
Đường cong $x^3 y + y^3 z + z^3 x = 0$ trong $\mathbb{P}^2$ trơn (@prop:rsurf-fermat-klein-smooth) và liên thông, có giống $3$ (@prop:brc-plane-curve-genus). Ở đây mặt được cho ngay từ đầu như một đường cong xạ ảnh. Với $z = 1$, phương trình $y^3 + x^3 y + x = 0$ có bậc $3$ theo $y$, nên hàm $x$ có bậc $3$.
:::

Trong cả ba trường hợp, ta đã xuất phát từ các hàm hoặc từ một phương trình. Một mặt Riemann compact trừu tượng $X$ chỉ có các bản đồ của nó. Chương này chứng minh rằng nó vẫn là một đường cong trong một $\mathbb{P}^n$ nào đó, tức tập các không điểm chung của một họ đa thức. Công cụ đầu tiên là phần đại số của Mục 8.2: hai hàm phân hình bất kỳ trên $X$ thỏa mãn một phương trình đa thức.

::: check chk:acrv-examples
1. Trong @eq:acrv-seven, tìm cấp cực điểm của mỗi hàm, và kiểm tra rằng mọi cấp $0, 2, 3, 4, 5, 6$ đều xuất hiện.
2. Trong @eq:acrv-ten, hai hàm nào có cùng cấp cực điểm?
3. Với đường bậc bốn Klein và $z = 1$, tìm bậc của hàm $y$.
:::
