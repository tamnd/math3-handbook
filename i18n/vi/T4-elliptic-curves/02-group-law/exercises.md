---
title: Bài tập
source: content/T4-elliptic-curves/02-group-law/exercises.md
source_hash: "3aceb02b"
translator: agent
reviewed_by: ""
---

::: exercise exr:glaw-double-three-five {level=1}
Trên $y^2 = x^3 - 2$, hãy tính $2P$ với $P = (3, 5)$ bằng @eq:glaw-short-add. Kiểm tra rằng điểm này nằm trên đường cong.
:::

::: exercise exr:glaw-37a-inverse {level=1}
Trên $y^2 + y = x^3 - x$, hãy tìm nghịch đảo của $(2, -3)$. Kiểm tra rằng cả hai điểm đều nằm trên đường cong.
:::

::: exercise exr:glaw-delta-32a {level=1}
Hãy tính $b_2$, $b_4$, $b_6$, $b_8$, $c_4$, $c_6$, $\Delta$ và $j$ cho $y^2 = x^3 - x$. Hình vẽ thực của nó có bao nhiêu thành phần?
:::

::: exercise exr:glaw-collinear-sum {level=1}
Chứng minh rằng ba điểm $P$, $Q$, $R$ của $E(K)$ nằm trên một đường thẳng, tính cả bội, đúng khi $P + Q + R = O$. Suy ra $P * Q = -(P + Q)$.
:::

::: exercise exr:glaw-lean-delta {level=1 lean=true}
Trong Mathlib, một phương trình Weierstrass trên một vành $R$ là một `WeierstrassCurve R`, và biệt thức `WeierstrassCurve.Δ` của nó được định nghĩa như trong @def:glaw-discriminant. Hãy định nghĩa đường cong $y^2 = x^3 - x$ trên $\mathbb{Q}$ và chứng minh rằng biệt thức của nó bằng 64, bằng cách mở các định nghĩa và gọi `norm_num`.
:::

::: exercise exr:glaw-37a-multiples {level=2}
Trên $y^2 + y = x^3 - x$, cho $P = (0, 0)$. Xuất phát từ $2P = (1, 0)$ và $3P = (-1, -1)$ của @ex:glaw-37a-multiples, hãy tính $4P$, $5P$ và $6P$ bằng @prop:glaw-formulas.
:::

::: exercise exr:glaw-xy-weierstrass {level=2}
Hãy đưa $y^2 + xy = x^3 - 1$ về dạng $Y^2 = X^3 - 27c_4X - 54c_6$ bằng cách hoàn thành bình phương và lập phương. Tính biệt thức và bất biến j của nó, và kiểm tra rằng $\Delta$ thay đổi theo đúng thừa số mà @prop:glaw-delta-scale dự đoán.
:::

::: exercise exr:glaw-j-zero-f7 {level=2}
Trên $\mathbb{F}_7$, hãy tìm mọi đường cong eliptic có $j = 0$, sai khác một đẳng cấu trên $\mathbb{F}_7$. Chứng minh rằng chúng là các đường cong $y^2 = x^3 + b$ với $b \in \{1, \dots, 6\}$, và đếm số điểm của mỗi đường cong.
:::

::: exercise exr:glaw-order-f5 {level=2}
Trên $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, hãy chứng minh rằng $(0, 1)$ có cấp 9 bằng cách tính các bội của nó. Sau đó tìm cấp của $(2, 1)$ và $(3, 4)$ mà không cần tính thêm.
:::

::: exercise exr:glaw-flex-order-three {level=2}
Cho $E$ là một đường cong eliptic trên $K$ và $P \in E(K)$ với $P \neq O$. Chứng minh rằng $P$ là một điểm uốn đúng khi $3P = O$. Tìm các điểm uốn hữu tỉ của $y^2 = x^3 + 1$ và kiểm tra khẳng định bằng @prop:glaw-e1-z6.
:::

::: exercise exr:glaw-sum-cubes-26 {level=2}
Vì $26 = 3^3 + (-1)^3$, đường bậc ba $u^3 + v^3 = 26$ có điểm hữu tỉ $(3, -1)$. Hãy chuyển nó sang mô hình của @prop:glaw-fermat-cubic, nhân đôi nó ở đó, rồi chuyển ngược lại. Chứng minh rằng 26 là tổng lập phương của hai số hữu tỉ dương.
:::

::: exercise exr:glaw-assoc-thousand {level=2 compute=true}
Lấy 1000 bộ ba ngẫu nhiên $A$, $B$, $C$ gồm các bội $kP$ của $P = (3, 5)$ trên $y^2 = x^3 - 2$, với $-10 \le k \le 10$. Kiểm tra $(A + B) + C = A + (B + C)$ bằng số học hữu tỉ chính xác. Tọa độ $x$ của $30P$ có bao nhiêu chữ số thập phân ở tử số và ở mẫu số?
:::

::: exercise exr:glaw-cayley-bacharach-distinct {level=3}
Cho $K$ là một trường với $2 \neq 0$, và cho $F_1$ và $F_2$ là các dạng bậc ba trên $K$ không có nhân tử chung, cùng triệt tiêu tại chín điểm phân biệt của $\mathbb{P}^2(K)$. (a) Chứng minh rằng không có bốn điểm nào trong chín điểm nằm trên một đường thẳng. (b) Chứng minh rằng không có bảy điểm nào trong số đó nằm trên một cônic. Trong (b), hãy chuyển sang $\overline{K}$ và dùng @prop:cubc-bezout-conic. (c) Kết luận rằng mọi đường bậc ba qua tám trong số các điểm đó đều đi qua điểm thứ chín.
:::

::: exercise exr:glaw-delta-scale {level=3}
Hãy chứng minh @prop:glaw-delta-scale. (a) Viết mỗi phép đổi biến dưới dạng một phép tịnh tiến, một phép trượt và một phép co giãn. (b) Tính xem các $b_i$ thay đổi thế nào dưới mỗi phép. (c) Suy ra các quy tắc cho $c_4$, $c_6$ và $\Delta$ trong mọi đặc số.
:::

::: exercise exr:glaw-j-classifies {level=3}
Hãy hoàn thành chứng minh của @thm:glaw-j-classifies: với các dạng rút gọn có cùng bất biến j và $ab \neq 0$ trên một trường $K$ đóng đại số, tìm $u$ với $u^4 = a/a'$ và $u^6 = b/b'$. Sau đó chỉ ra bằng một ví dụ rằng phát biểu không đúng trên $\mathbb{Q}$ khi $ab \neq 0$.
:::

::: exercise exr:glaw-real-circles {level=3}
Cho $E$ là $y^2 = x^3 + ax + b$ trên $\mathbb{R}$. Chứng minh rằng $E(\mathbb{R})$ là $\mathbb{R}/\mathbb{Z}$ hoặc $\mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$. (a) Chứng minh rằng lưới $\Lambda$ của $E$ thỏa mãn $\bar\Lambda = \Lambda$. (b) Chứng minh rằng các điểm thực đến từ các $z$ với $\bar z - z \in \Lambda$. (c) Tìm nhóm con này của $\mathbb{C}/\Lambda$ khi $\Lambda$ là lưới chữ nhật và khi không phải. (d) Ghép hai trường hợp với dấu của $\Delta$.
:::

::: exercise exr:glaw-poincare {level=4 source=poincare1901}
Poincaré dùng một điểm hữu tỉ bất kỳ của một đường bậc ba làm điểm xuất phát. Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ với phần tử không $O$, và cho $T \in E(\mathbb{Q})$. (a) Chứng minh rằng $P \oplus Q = T * (P * Q)$ biến $E(\mathbb{Q})$ thành một nhóm abel với phần tử không $T$. (b) Chứng minh rằng $P \oplus Q = P + Q - T$, và $P \mapsto P - T$ là một đẳng cấu từ $(E(\mathbb{Q}), \oplus)$ đến $(E(\mathbb{Q}), +)$. (c) Kết luận rằng cấu trúc của nhóm không phụ thuộc vào cách chọn phần tử không.
:::

::: exercise exr:glaw-nagell {level=4 source=nagell1928}
Cho $C$ là một đường bậc ba không kỳ dị có một điểm hữu tỉ $P$ không phải là điểm uốn. (a) Chứng minh rằng tiếp tuyến tại $P$ cắt $C$ tại một điểm hữu tỉ $Q \neq P$. (b) Chọn tọa độ với $Q = [0 : 1 : 0]$, và chứng minh rằng $F = y^2L + yM + N$ với các dạng $L$, $M$, $N$ theo $x$ và $z$ có bậc 1, 2 và 3. (c) Chứng minh rằng $4LF = (2Ly + M)^2 - G$ với $G = M^2 - 4LN$ có bậc 4, và $G$ triệt tiêu tại điểm của $\mathbb{P}^1$ ứng với đường thẳng qua $Q$ và $P$. (d) Cho $\eta^2 = g(x)$ với một đa thức bậc bốn $g$ có một nghiệm hữu tỉ đơn $r$. Chứng minh rằng $x = r + 1/t$ biến nó thành một đa thức bậc ba theo $t$, và đưa đường bậc ba đó về dạng Weierstrass.
:::
