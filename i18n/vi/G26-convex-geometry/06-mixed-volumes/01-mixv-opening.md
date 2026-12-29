---
title: "Thể tích của một vật thể song song"
source: content/G26-convex-geometry/06-mixed-volumes/01-mixv-opening.md
source_hash: "af0c1afe"
translator: agent
reviewed_by: ""
---

## Các vật thể song song

Trong chương này, $\operatorname{vol}$ là độ đo Lebesgue trên $\mathbb{R}^n$, $B$ là hình cầu đơn vị đóng và $\kappa_n = \operatorname{vol}(B)$. Ta đặt $\kappa_0 = 1$, và @thm:volume-ball cho $\kappa_1 = 2$, $\kappa_2 = \pi$ và $\kappa_3 = 4\pi/3$. Với một vật thể lồi $K$, $h_K$ là hàm tựa của nó và $F(K, u)$ là mặt của nó theo hướng $u$ (@def:cbod-support-function). Ta lấy $n \ge 1$. Các kết quả về mặt cầu và về hình chiếu cần $n \ge 2$, và chúng nói rõ điều đó.

Với một vật thể lồi $K$ và $t \ge 0$, vật thể $K + tB$ là **vật thể song song** của $K$ ở khoảng cách $t$. Nó là tập các điểm có khoảng cách đến $K$ không quá $t$. Thật vậy, nếu $x = k + tb$ với $k \in K$ và $|b| \le 1$, thì $|x - k| \le t$. Ngược lại, cho $d(x, K) \le t$. Tập $K$ compact, nên có một điểm $k \in K$ với $|x - k| = d(x, K)$. Với $t > 0$, điểm $b = (x - k)/t$ nằm trong $B$ và $x = k + tb$; với $t = 0$ ta có $x = k$.

Thể tích của một vật thể song song là chủ đề của chương này. Trước hết ta tính nó cho một hình lập phương, nơi vật thể chia thành những phần đơn giản.

::: example ex:mixv-cube (Vật thể song song của một hình lập phương)
Cho $Q = [0, 1]^n$. Khi đó với mọi $t \ge 0$,
$$ \operatorname{vol}(Q + tB) = \sum_{k=0}^n \binom{n}{k} \kappa_k t^k . $$ {#eq:mixv-cube}
Với $n = 3$, đẳng thức này là $1 + 6t + 3\pi t^2 + \frac{4\pi}{3} t^3$, và với $n = 2$ nó là $1 + 4t + \pi t^2$.

Với một số thực $s$, gọi $d(s)$ là khoảng cách từ $s$ đến đoạn $[0, 1]$. Với $y \in Q$ ta có $|x - y|^2 = \sum_i (x_i - y_i)^2$, và mỗi số hạng nhỏ nhất khi $y_i$ là điểm của $[0, 1]$ gần $x_i$ nhất. Vậy $d(x, Q)^2 = \sum_i d(x_i)^2$.

Với một điểm $x$, gọi $J(x)$ là tập các chỉ số $i$ có $x_i \notin [0, 1]$. Cố định một tập $J$ gồm $k$ chỉ số, và với mỗi $i \in J$ chọn một phía, $x_i < 0$ hoặc $x_i > 1$. Gọi $A$ là tập các điểm của $Q + tB$ có $J(x) = J$ và nằm ở các phía đã chọn. Với $i \in J$, đặt $y_i = -x_i$ ở phía $x_i < 0$ và $y_i = x_i - 1$ ở phía $x_i > 1$. Khi đó $y_i = d(x_i) > 0$, và $x \in A$ nghĩa là: $x_i \in [0, 1]$ với $i \notin J$, mọi $y_i > 0$, và $\sum_{i \in J} y_i^2 \le t^2$.

Sau khi đổi thứ tự các tọa độ, $A$ là tích của $[0, 1]^{n - k}$ với một tập mà một phép đối xứng và một phép tịnh tiến mang lên $C = \{ y \in tB_k : y_1, \dots, y_k > 0 \}$. Ở đây $B_k$ là hình cầu đơn vị của $\mathbb{R}^k$. Các phép đối xứng $y_i \mapsto -y_i$ biến $2^k$ góc tọa độ mở của $\mathbb{R}^k$ thành nhau, và chúng bảo toàn thể tích (@thm:cvar-linear). Các siêu phẳng tọa độ là các tập có độ đo không, nên $\operatorname{vol}_k(C) = 2^{-k} \kappa_k t^k$ (@prop:omeas-dilation). Thể tích của một tích là tích các thể tích (@thm:fub-tonelli), nên $\operatorname{vol}(A) = 2^{-k} \kappa_k t^k$.

Các tập $A$ không chồng lên nhau, và chúng phủ $Q + tB$. Với mỗi $k$ có $\binom{n}{k}$ tập $J$ và $2^k$ cách chọn các phía. Tổng các thể tích của chúng là @eq:mixv-cube.
:::

## Các phần của hình lập phương

Hãy xem trường hợp $n = 3$ trong @fig:mixv-cube. Phần với $k = 0$ là chính hình lập phương. Các phần với $k = 1$ là sáu tấm dày $t$ trên sáu mặt, và thể tích $6t$ của chúng bằng $t$ lần diện tích bề mặt. Các phần với $k = 2$ là mười hai phần tư hình trụ bán kính $t$ và chiều dài $1$, mỗi cạnh một phần. Thể tích $12 \cdot \frac{\pi}{4} t^2 = 3\pi t^2$ của chúng bằng $\frac{\pi}{4} t^2$ lần tổng độ dài các cạnh. Các phần với $k = 3$ là tám phần tám hình cầu tại các đỉnh, và chúng ghép thành một hình cầu bán kính $t$.

Vậy các hệ số của đa thức đo hình lập phương: thể tích của nó, diện tích bề mặt của nó, độ dài các cạnh của nó, và số đỉnh của nó ở một dạng có trọng số. Trong mặt phẳng, cách đếm này cho $1 + 4t + \pi t^2$: số $4$ là chu vi của hình vuông, và bốn phần tư hình tròn ghép thành một hình tròn.

Hình lập phương là một vật thể đặc biệt, nhưng kết quả thì không đặc biệt. Với mỗi vật thể lồi $K$, thể tích của $K + tB$ là một đa thức bậc $n$ theo $t$; đây là công thức Steiner (@thm:mixv-steiner). Chứng minh dùng một sự kiện tổng quát hơn. Với các vật thể lồi $K_1, \dots, K_m$, thể tích của $\lambda_1 K_1 + \dots + \lambda_m K_m$ là một đa thức thuần nhất bậc $n$ theo $\lambda_1, \dots, \lambda_m \ge 0$ (@thm:mixv-polynomial). Các hệ số của nó là các thể tích hỗn hợp $V(K_1, \dots, K_n)$ của @def:mixv-mixed-volume. Với hình lập phương và hình cầu trong $\mathbb{R}^3$, @eq:mixv-cube sẽ có dạng
$$ \operatorname{vol}(Q + tB) = V(Q, Q, Q) + 3V(Q, Q, B) t + 3V(Q, B, B) t^2 + V(B, B, B) t^3 , $$
nên $V(Q, Q, B) = 2$, $V(Q, B, B) = \pi$ và $V(B, B, B) = \kappa_3$.

Một vật thể không nhất thiết có điểm trong. Đoạn thẳng $I = [0, 1] \times \{0\}$ trong mặt phẳng có vật thể song song $I + tB$, một hình chữ nhật diện tích $2t$ với hai nửa hình tròn ở hai đầu. Vậy $\operatorname{vol}(I + tB) = 2t + \pi t^2$. Hệ số của $t$ bằng hai lần độ dài của $I$: một vật thể dẹt có hai phía.

::: check chk:mixv-opening

1. Viết @eq:mixv-cube cho $n = 1$, và kiểm tra nó với đoạn $[-t, 1 + t]$.
2. Với hình vuông $Q = [0, 1]^2$ và $t = 1/2$: tìm diện tích của $Q + tB$ từ các phần trong @fig:mixv-cube, và so sánh với @eq:mixv-cube.
3. Trong @ex:mixv-cube, vì sao ta có thể bỏ qua các điểm có $x_i = 0$ hoặc $x_i = 1$ với một $i$ nào đó khi tính thể tích của một phần $A$?
:::
