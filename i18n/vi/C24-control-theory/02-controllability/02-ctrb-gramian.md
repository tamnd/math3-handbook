---
title: Tập tới được và ma trận Gram
source: content/C24-control-theory/02-controllability/02-ctrb-gramian.md
source_hash: "92559a8c"
translator: agent
reviewed_by: ""
---

Lấy chiếc xe $x_1' = x_2$, $x_2' = u$ của Chương 1, tức là bộ tích phân kép, đang đứng yên tại $x = (1, 0)$. Một lực đẩy lùi rồi một lực đẩy tới bằng nó đưa xe về trạng thái đứng yên tại $0$ trong mọi thời gian $T > 0$. Nhiều điều khiển làm được việc này, và một trong số đó dùng năng lượng $\int_0^T u^2 \, dt$ nhỏ nhất. Mục này tìm mọi trạng thái mà một hệ tuyến tính tới được trong thời gian $T$, và điều khiển có năng lượng nhỏ nhất cho mỗi trạng thái đó.

Trong cả chương này, $A$ là một ma trận thực cỡ $n \times n$ và $B$ là một ma trận thực cỡ $n \times m$, với $n, m \ge 1$, và hệ là
$$ x' = Ax + Bu , \qquad U = \mathbb{R}^m . $$ {#eq:ctrb-system}
Đây là một hệ điều khiển theo nghĩa của @def:fbck-control-system. Các điều khiển chấp nhận được của nó trên $[0, T]$ là các hàm đo được $u : [0, T] \to \mathbb{R}^m$ bị chặn bên ngoài một tập có độ đo không (@def:fbck-admissible). Ta viết $|\cdot|$ cho chuẩn Euclid, và ta gọi $(A, B)$ là một cặp.

## Công thức nghiệm

Cho $u$ khả tích trên $[0, T]$. Khi đó $b(t) = Bu(t)$ khả tích, và theo @prop:fbck-linear phương trình @eq:ctrb-system có đúng một nghiệm với $x(0) = x^0$. Ma trận nghiệm chính của nó là $\Phi(t, s) = e^{A(t - s)}$. Thật vậy, theo @prop:lsys-exp-derivative hàm $t \mapsto e^{A(t - s)}$ là nghiệm của $\partial_t \Phi = A \Phi$ với giá trị $I$ tại $t = s$, và phần 1 của @prop:fbck-linear, áp dụng cho từng cột, nói rằng chỉ có một nghiệm như vậy. Vậy @eq:fbck-variation có dạng
$$ x(t) = e^{At} x^0 + \int_0^t e^{A(t - s)} B u(s) \, ds . $$ {#eq:ctrb-solution}
Một điều khiển $u$ đưa $x^0$ tới $x^1$ trong thời gian $T$ nếu nghiệm này có $x(T) = x^1$.

::: definition def:ctrb-reachable (Tập tới được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $T > 0$ và $x^0 \in \mathbb{R}^n$. **Tập tới được** $R_T(x^0)$ là tập các điểm $x(T)$, trong đó $x$ là nghiệm của @eq:ctrb-system với $x(0) = x^0$ và $u$ chạy trên các điều khiển chấp nhận được trên $[0, T]$.
:::

::: definition def:ctrb-controllable (Cặp điều khiển được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cặp $(A, B)$ điều khiển được nếu với hai trạng thái bất kỳ $x^0$ và $x^1$ có một thời gian $T > 0$ và một điều khiển chấp nhận được trên $[0, T]$ đưa $x^0$ tới $x^1$ trong thời gian $T$. Tính chất này là **tính điều khiển được** của cặp.
:::

::: definition def:ctrb-gramian (Ma trận Gram của tính điều khiển được) {lean="none: chưa có kế hoạch gắn với Lean"}
Với $T > 0$, **ma trận Gram của tính điều khiển được** của $(A, B)$ là ma trận cỡ $n \times n$
$$ W_T = \int_0^T e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} \, ds . $$ {#eq:ctrb-gramian}
Ma trận của tính điều khiển được ứng với cặp là ma trận $\mathcal{C}(A, B) = [B, AB, \dots, A^{n-1} B]$ cỡ $n \times nm$.
:::

Hàm dưới dấu tích phân của @eq:ctrb-gramian liên tục, nên $W_T$ tồn tại. Ma trận này đối xứng, và vì $(e^{As})^{\mathsf T} = e^{A^{\mathsf T} s}$,
$$ v^{\mathsf T} W_T v = \int_0^T \big| B^{\mathsf T} e^{A^{\mathsf T} s} v \big|^2 \, ds \ge 0 \qquad \text{với mọi } v \in \mathbb{R}^n . $$ {#eq:ctrb-gramian-form}
Vậy $W_T$ là [[positive-semidefinite|nửa xác định dương]].

## Tập tới được

::: theorem thm:ctrb-image (Tập tới được là một không gian con) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $T > 0$. Khi đó
$$ R_T(0) = \operatorname{im} W_T = \operatorname{im} \mathcal{C}(A, B) , \qquad R_T(x^0) = e^{AT} x^0 + R_T(0) . $$
Các điều khiển $u$ trong $L^2(0, T; \mathbb{R}^m)$ cũng cho nghiệm, theo @eq:ctrb-solution, và từ $0$ chúng tới được đúng tập $R_T(0)$ đó.
:::

::: proof
Với $u \in L^2(0, T; \mathbb{R}^m)$, bất đẳng thức Hölder (@thm:lsp-holder) cho $\int_0^T |u| \le \sqrt{T} \lVert u \rVert_2$. Vậy $u$ khả tích, và @eq:ctrb-solution đúng. Đặt
$$ Lu = \int_0^T e^{A(T - s)} B u(s) \, ds , \qquad \text{nên} \qquad x(T) = e^{AT} x^0 + Lu . $$
Điều này cho công thức của $R_T(x^0)$. Gọi $R^2$ là tập các $Lu$ với $u \in L^2(0, T; \mathbb{R}^m)$. Một điều khiển chấp nhận được trên $[0, T]$ bị chặn, nên nó thuộc $L^2$, và $R_T(0) \subseteq R^2$. Ta chứng minh $R^2 \subseteq \operatorname{im} \mathcal{C}(A, B) \subseteq \operatorname{im} W_T \subseteq R_T(0)$.

Bước 1. Cho $w^{\mathsf T} A^k B = 0$ với $k = 0, \dots, n - 1$. Theo @thm:minp-cayley-hamilton, $A^n$ là một tổ hợp của $I, A, \dots, A^{n-1}$, và theo quy nạp mỗi $A^k$ với $k \ge n$ cũng vậy. Vậy $w^{\mathsf T} A^k B = 0$ với mọi $k \ge 0$, và $w^{\mathsf T} e^{Ar} B = \sum_k r^k w^{\mathsf T} A^k B / k! = 0$ với mọi $r$. Do đó $w^{\mathsf T} Lu = 0$ với mọi $u$. Mỗi $w$ trực giao với $\operatorname{im} \mathcal{C}(A, B)$ đều trực giao với $R^2$, nên $R^2 \subseteq \operatorname{im} \mathcal{C}(A, B)$.

Bước 2. Vì $W_T$ đối xứng, $\operatorname{im} W_T$ là phần bù trực giao của $\ker W_T$. Cho $W_T w = 0$. Khi đó $w^{\mathsf T} W_T w = 0$, và theo @eq:ctrb-gramian-form hàm liên tục $g(s) = w^{\mathsf T} e^{As} B$ bằng $0$ trên $[0, T]$. Các phần tử của $g(s) = \sum_k s^k w^{\mathsf T} A^k B / k!$ là các chuỗi lũy thừa có bán kính hội tụ vô hạn. Vậy $g$ là một [[analytic-function|hàm giải tích]], và theo @cor:ps-smooth các đạo hàm của nó liên tục với $g^{(k)}(0) = w^{\mathsf T} A^k B$. Mọi đạo hàm của $g$ triệt tiêu trên $(0, T)$, nên do tính liên tục $w^{\mathsf T} A^k B = 0$ với mọi $k$. Vậy $\ker W_T$ trực giao với $\operatorname{im} \mathcal{C}(A, B)$, và $\operatorname{im} \mathcal{C}(A, B) \subseteq (\ker W_T)^\perp = \operatorname{im} W_T$.

Bước 3. Cho $x = W_T v$. Điều khiển $u(s) = B^{\mathsf T} e^{A^{\mathsf T}(T - s)} v$ liên tục trên $[0, T]$, nên nó chấp nhận được. Với $r = T - s$,
$$ Lu = \int_0^T e^{A(T - s)} B B^{\mathsf T} e^{A^{\mathsf T}(T - s)} v \, ds = \int_0^T e^{Ar} B B^{\mathsf T} e^{A^{\mathsf T} r} v \, dr = W_T v = x . $$
Vậy $x \in R_T(0)$. Chuỗi bao hàm khép kín, và mọi tập trong chuỗi bằng nhau.
:::

Vậy $R_T(0)$ là một không gian con tuyến tính, tức là không gian tới được của cặp, và nó như nhau với mọi $T > 0$. Một thời gian ngắn đủ để tới mọi điểm mà một thời gian dài tới được. Cái giá của một thời gian ngắn là độ lớn của điều khiển, như @sec:ctrb-cost chỉ ra.

## Điều khiển có năng lượng nhỏ nhất

::: theorem thm:ctrb-energy (Điều khiển có năng lượng nhỏ nhất) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $T > 0$ với $W_T$ khả nghịch. Cho $x^0, x^1 \in \mathbb{R}^n$, và đặt $d = x^1 - e^{AT} x^0$. Điều khiển
$$ u^*(t) = B^{\mathsf T} e^{A^{\mathsf T}(T - t)} W_T^{-1} d $$ {#eq:ctrb-least-control}
đưa $x^0$ tới $x^1$ trong thời gian $T$. Mỗi $u \in L^2(0, T; \mathbb{R}^m)$ làm được điều này đều thỏa
$$ \int_0^T |u|^2 \, dt = d^{\mathsf T} W_T^{-1} d + \int_0^T |u - u^*|^2 \, dt . $$ {#eq:ctrb-energy}
Vậy $u^*$ có năng lượng nhỏ nhất $d^{\mathsf T} W_T^{-1} d$, và mỗi điều khiển khác có năng lượng này đều bằng $u^*$ hầu khắp nơi. Với $d = 0$, năng lượng nhỏ nhất là $0$, và chỉ các điều khiển bằng $0$ hầu khắp nơi mới đạt được nó.
:::

::: proof
Ta dùng $L$ từ chứng minh của @thm:ctrb-image và tích trong $\langle u, v \rangle = \int_0^T u^{\mathsf T} v \, dt$ của $L^2(0, T; \mathbb{R}^m)$. Một điều khiển $u$ đưa $x^0$ tới $x^1$ khi và chỉ khi $Lu = d$. Bước 3 của chứng minh đó với $v = W_T^{-1} d$ cho $Lu^* = d$. Với mỗi $u \in L^2$, vì $W_T^{-1}$ đối xứng,
$$ \langle u^*, u \rangle = \int_0^T d^{\mathsf T} W_T^{-1} e^{A(T - t)} B u(t) \, dt = d^{\mathsf T} W_T^{-1} L u . $$
Nếu $Lu = d$, thì $\langle u^*, u \rangle = d^{\mathsf T} W_T^{-1} d$. Điều này cũng đúng với $u = u^*$, nên $\langle u^*, u - u^* \rangle = 0$, và
$$ \lVert u \rVert_2^2 = \lVert u^* + (u - u^*) \rVert_2^2 = \lVert u^* \rVert_2^2 + \lVert u - u^* \rVert_2^2 , \qquad \lVert u^* \rVert_2^2 = d^{\mathsf T} W_T^{-1} d . $$
Đây là @eq:ctrb-energy. Đẳng thức $\lVert u \rVert_2^2 = d^{\mathsf T} W_T^{-1} d$ xảy ra khi và chỉ khi $\int_0^T |u - u^*|^2 = 0$, tức là khi $u = u^*$ hầu khắp nơi. Với $d = 0$ ta được $u^* = 0$, nên năng lượng nhỏ nhất là $0$, và các điều khiển đạt được nó là đúng các điều khiển triệt tiêu hầu khắp nơi.
:::

Theo ngôn ngữ của @thm:lsp-projection, $u^*$ là điểm gần $0$ nhất của tập afin đóng $\{u : Lu = d\}$, và $u - u^*$ chạy trên hạt nhân của $L$. Từ $0$, các trạng thái có năng lượng không quá $1$ tạo thành elipxoit $x^{\mathsf T} W_T^{-1} x \le 1$. Elipxoit này lớn dần theo $T$, như @fig:ctrb-ellipses cho thấy.

::: figure fig:ctrb-ellipses {fig=c24-ctrb-ellipses width=0.6}
Bộ tích phân kép: các trạng thái $x$ mà các điều khiển với $\int_0^T u^2 \le 1$ tới được từ $0$, với $T = 0.5$, $1$, $1.5$ và $2$, từ trong ra ngoài. Mỗi tập là elip $x^{\mathsf T} W_T^{-1} x \le 1$. Elip mỏng theo hướng của vị trí $x_1$ khi $T$ nhỏ.
:::

::: example ex:ctrb-double-integrator (Bộ tích phân kép từ đứng yên tới đứng yên)
Với $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, chuỗi của $e^{As}$ dừng sau hai số hạng, nên $e^{As} B = (s, 1)^{\mathsf T}$, và
$$ W_T = \int_0^T \begin{bmatrix} s^2 & s \\ s & 1 \end{bmatrix} ds = \begin{bmatrix} T^3/3 & T^2/2 \\ T^2/2 & T \end{bmatrix} , \qquad \det W_T = \frac{T^4}{12} . $$
Để đưa $x^0 = (1, 0)$ tới $x^1 = 0$, ta có $d = -e^{AT} x^0 = (-1, 0)$ và $W_T^{-1} d = (-12/T^3, 6/T^2)$. Với $B^{\mathsf T} e^{A^{\mathsf T}(T - t)} = (T - t, 1)$,
$$ u^*(t) = -\frac{12 (T - t)}{T^3} + \frac{6}{T^2} = \frac{6 (2t - T)}{T^3} . $$
Lúc đầu xe bị đẩy lùi, và lúc cuối xe được đẩy tới. Kiểm tra bằng @eq:ctrb-solution: $x_2(T) = \int_0^T u^* = 0$ và $x_1(T) = 1 + \int_0^T (T - s) u^*(s) \, ds = 1 - 1 = 0$. Năng lượng nhỏ nhất là $d^{\mathsf T} W_T^{-1} d = 12 / T^3$.
:::

Khi $W_T$ không khả nghịch, công thức không có nghĩa. Với một $d$ trong ảnh của $W_T$, chứng minh vẫn đúng với mọi $v$ có $W_T v = d$. Khi đó $u(t) = B^{\mathsf T} e^{A^{\mathsf T}(T - t)} v$ là điều khiển duy nhất có năng lượng nhỏ nhất, sai khác một tập có độ đo không, và năng lượng này là $d^{\mathsf T} v$. Với một $d$ nằm ngoài ảnh, không điều khiển nào làm được. Lấy $A = 0$ và $B = e_1$ trong $\mathbb{R}^2$. Khi đó $W_T = \operatorname{diag}(T, 0)$, và $R_T(0)$ là trục $x_1$. Tọa độ thứ hai không bao giờ thay đổi, và không điều khiển nào đưa $0$ tới $e_2$.

::: check chk:ctrb-gramian
1. Với $x' = u$ trong $\mathbb{R}^1$, tính $W_T$, điều khiển $u^*$ đưa $0$ tới $1$, và năng lượng của nó.
2. Vì sao $R_T(0)$ là một không gian con tuyến tính, ngay cả trước mọi định lý? Hãy dùng @eq:ctrb-solution.
3. Trong @ex:ctrb-double-integrator, tại thời điểm nào $u^*$ đổi dấu, và $x_1$ bằng bao nhiêu tại thời điểm đó?
:::
