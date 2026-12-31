---
title: Tính đối ngẫu
source: content/C24-control-theory/03-observability/03-obsv-duality.md
source_hash: "7211c12f"
translator: agent
reviewed_by: ""
---

Đặt hai tiêu chuẩn hạng cạnh nhau. Chương 2 đòi hỏi $[B, AB, \dots, A^{n-1} B]$ có hạng $n$, và @sec:obsv-observability đòi hỏi ma trận với các khối $C, CA, \dots, CA^{n-1}$ có hạng $n$. Chuyển vị ma trận thứ nhất. Các khối của nó trở thành $B^{\mathsf T}, B^{\mathsf T} A^{\mathsf T}, \dots, B^{\mathsf T} (A^{\mathsf T})^{n-1}$, và đây là ma trận thứ hai ứng với cặp $(B^{\mathsf T}, A^{\mathsf T})$. Vậy mỗi tiêu chuẩn là tiêu chuẩn kia dưới một hình thức khác. Mục này làm cho mối liên hệ đó chính xác, cả cho các ma trận Gram và cho năng lượng của các điều khiển.

## Hai cặp với cùng một hạng

Với $T > 0$, cho $L^2(0, T; \mathbb{R}^m)$ mang tích vô hướng $\langle u, v \rangle = \int_0^T u(t)^{\mathsf T} v(t) \, dt$, như trong @thm:ctrb-energy. Nó là một [[hilbert-space|không gian Hilbert]]. Định nghĩa ánh xạ tuyến tính $F : L^2(0, T; \mathbb{R}^m) \to \mathbb{R}^n$ bởi
$$ F u = \int_0^T e^{A(T - t)} B u(t) \, dt . $$ {#eq:obsv-input-map}
Theo công thức biến thiên hằng số, $Fu$ là trạng thái tại thời điểm $T$ của nghiệm của $x' = Ax + Bu$ với $x(0) = 0$. Ta viết $W_T$ cho ma trận Gram của tính điều khiển được của $(A, B)$ (@def:ctrb-gramian) và $M_T(C, A)$ cho ma trận Gram của tính quan sát được của một cặp $(C, A)$, khi ta phải gọi tên cặp.

::: theorem thm:obsv-duality (Đối ngẫu giữa tính điều khiển được và tính quan sát được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $A$ cỡ $n \times n$, cho $B$ cỡ $n \times m$, và cho $T > 0$.

1. $\mathcal{C}(A, B)^{\mathsf T} = \mathcal{O}(B^{\mathsf T}, A^{\mathsf T})$ và $W_T = M_T(B^{\mathsf T}, A^{\mathsf T})$. Vậy $(A, B)$ điều khiển được khi và chỉ khi $(B^{\mathsf T}, A^{\mathsf T})$ quan sát được, và $\operatorname{im} \mathcal{C}(A, B)$ là phần bù trực giao của $N(B^{\mathsf T}, A^{\mathsf T})$.
2. Ánh xạ $F$ của @eq:obsv-input-map tuyến tính và bị chặn. Toán tử liên hợp $F^* : \mathbb{R}^n \to L^2(0, T; \mathbb{R}^m)$ của nó là $(F^* p)(t) = B^{\mathsf T} e^{A^{\mathsf T}(T - t)} p$, và $F F^* = W_T$.
3. $F$ là toàn ánh khi và chỉ khi có một số $c$ sao cho mỗi $p \in \mathbb{R}^n$ thỏa
$$ |p|^2 \le c \int_0^T \bigl| B^{\mathsf T} e^{A^{\mathsf T} t} p \bigr|^2 \, dt . $$ {#eq:obsv-inequality}
Trong trường hợp này, $c$ nhỏ nhất như vậy là $1 / \lambda_{\min}(W_T)$. Nó cũng là giá trị lớn nhất của năng lượng nhỏ nhất $d^{\mathsf T} W_T^{-1} d$ của một điều khiển đưa $0$ tới một vectơ đơn vị $d$ trong thời gian $T$.
:::

::: proof
*Phần 1.* Chuyển vị của khối $A^k B$ là $B^{\mathsf T} (A^{\mathsf T})^k$, nên các cột khối của $\mathcal{C}(A, B)$ trở thành các hàng khối của $\mathcal{O}(B^{\mathsf T}, A^{\mathsf T})$. Trong @eq:obsv-gramian, đặt $C = B^{\mathsf T}$ và thay $A$ bởi $A^{\mathsf T}$. Hàm dưới dấu tích phân trở thành $e^{At} B B^{\mathsf T} e^{A^{\mathsf T} t}$, hàm dưới dấu tích phân của @eq:ctrb-gramian. Một ma trận và chuyển vị của nó có cùng hạng, nên $\operatorname{rank} \mathcal{C}(A, B) = n$ khi và chỉ khi $\operatorname{rank} \mathcal{O}(B^{\mathsf T}, A^{\mathsf T}) = n$. Theo @thm:ctrb-kalman và @thm:obsv-kalman, điều này nói rằng $(A, B)$ điều khiển được khi và chỉ khi $(B^{\mathsf T}, A^{\mathsf T})$ quan sát được. Ảnh của một ma trận là phần bù trực giao của hạt nhân của chuyển vị của nó, và hạt nhân của $\mathcal{O}(B^{\mathsf T}, A^{\mathsf T})$ là $N(B^{\mathsf T}, A^{\mathsf T})$.

*Phần 2.* Các phần tử của $e^{A(T - t)} B$ liên tục trên $[0, T]$, nên các giá trị tuyệt đối của chúng có một cận chung $k$. Bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ $2$ và $2$ cho $\int_0^T |u| \le \sqrt{T} \lVert u \rVert_2$, nên tích phân trong @eq:obsv-input-map tồn tại và $|Fu| \le k n m \sqrt{T} \lVert u \rVert_2$. Với $p \in \mathbb{R}^n$ và $u \in L^2(0, T; \mathbb{R}^m)$,
$$ p^{\mathsf T} F u = \int_0^T p^{\mathsf T} e^{A(T - t)} B u(t) \, dt = \int_0^T \bigl( B^{\mathsf T} e^{A^{\mathsf T}(T - t)} p \bigr)^{\mathsf T} u(t) \, dt = \langle F^* p, u \rangle , $$
với $F^* p$ như đã phát biểu. Hàm này liên tục, nên nó thuộc $L^2$, và $F^*$ là toán tử liên hợp của $F$. Khi đó
$$ F F^* p = \int_0^T e^{A(T - t)} B B^{\mathsf T} e^{A^{\mathsf T}(T - t)} p \, dt = \int_0^T e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} p \, ds = W_T p , $$
nhờ phép đổi biến $s = T - t$, phép này biến $[0, T]$ lên chính nó và biến $e^{A^{\mathsf T}(T - t)}$ thành $e^{A^{\mathsf T} s}$.

*Phần 3.* Cùng phép đổi biến đó cho
$$ \lVert F^* p \rVert_2^2 = \int_0^T \bigl| B^{\mathsf T} e^{A^{\mathsf T}(T - t)} p \bigr|^2 \, dt = \int_0^T \bigl| B^{\mathsf T} e^{A^{\mathsf T} s} p \bigr|^2 \, ds = p^{\mathsf T} W_T p , $$ {#eq:obsv-dual-energy}
nên vế phải của @eq:obsv-inequality là $c \, p^{\mathsf T} W_T p$. Theo Phần 2, $Fu$ là trạng thái mà $u$ tới được từ $0$, nên theo @thm:ctrb-image, ảnh của $F$ là $\operatorname{im} W_T$.

Cho $F$ là toàn ánh. Khi đó $\operatorname{im} W_T = \mathbb{R}^n$, nên ma trận đối xứng $W_T$ khả nghịch, và các trị riêng của nó dương vì nó nửa xác định dương. Theo định lý Rayleigh (@thm:rayleigh), $p^{\mathsf T} W_T p \ge \lambda_{\min}(W_T) |p|^2$, nên @eq:obsv-inequality đúng với $c = 1 / \lambda_{\min}(W_T)$. Với một vectơ riêng đơn vị $v$ của $\lambda_{\min}(W_T)$, bất đẳng thức trở thành $1 \le c \lambda_{\min}(W_T)$, nên không có $c$ nhỏ hơn nào dùng được.

Ngược lại, cho @eq:obsv-inequality đúng với một $c$ nào đó. Nếu $W_T p = 0$, thì $p^{\mathsf T} W_T p = 0$, nên $|p|^2 \le 0$ và $p = 0$. Vậy $W_T$ khả nghịch, và $F$ là toàn ánh.

Về năng lượng, lấy $x^0 = 0$ và $x^1 = d$ trong @thm:ctrb-energy. Năng lượng nhỏ nhất của một điều khiển đưa $0$ tới $d$ trong thời gian $T$ là $d^{\mathsf T} W_T^{-1} d$. Các trị riêng của $W_T^{-1}$ là nghịch đảo của các trị riêng của $W_T$, nên trị riêng lớn nhất của nó là $1 / \lambda_{\min}(W_T)$. Theo @thm:rayleigh, giá trị lớn nhất của $d^{\mathsf T} W_T^{-1} d$ trên mặt cầu đơn vị là trị riêng này.
:::

Sự tương ứng của Phần 1 là **đối ngẫu giữa tính điều khiển được và tính quan sát được**. Nó biến mỗi mệnh đề về một tính chất thành một mệnh đề về tính chất kia. Cặp $(C, A)$ quan sát được khi và chỉ khi $(A^{\mathsf T}, C^{\mathsf T})$ điều khiển được, và $M_T(C, A)$ là ma trận Gram của tính điều khiển được của $(A^{\mathsf T}, C^{\mathsf T})$. Cặp đối ngẫu $(B^{\mathsf T}, A^{\mathsf T})$ có đầu ra $B^{\mathsf T} e^{A^{\mathsf T} t} p$ từ điểm xuất phát $p$, nên @eq:obsv-inequality chặn một điểm xuất phát bởi năng lượng của đầu ra của nó. Một bất đẳng thức loại này là một **bất đẳng thức quan sát**.

Khi $F$ không là toàn ánh, bất đẳng thức sai với mọi $c$, vì có một $p \ne 0$ với $W_T p = 0$. Một $p$ như vậy là một hướng mà các điều khiển không tới được, và đầu ra đối ngẫu từ điểm xuất phát $p$ bằng $0$. Phần 3 là dạng của định lý còn đúng trong không gian vô hạn chiều, nơi không có tiêu chuẩn hạng nào. Chương 12 chứng minh một bất đẳng thức loại này cho một sợi dây dao động.

::: example ex:obsv-double-integrator-dual (Bộ tích phân kép và cặp đối ngẫu của nó)
Lấy $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và $B = e_2$. Theo @ex:ctrb-double-integrator,
$$ W_1 = \begin{bmatrix} 1/3 & 1/2 \\ 1/2 & 1 \end{bmatrix} , \qquad W_1^{-1} = \begin{bmatrix} 12 & -6 \\ -6 & 4 \end{bmatrix} . $$
Cặp đối ngẫu là $B^{\mathsf T} = \begin{bmatrix} 0 & 1 \end{bmatrix}$ và $A^{\mathsf T} = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$, và $e^{A^{\mathsf T} t} = I + t A^{\mathsf T}$. Vậy đầu ra đối ngẫu là $B^{\mathsf T} e^{A^{\mathsf T} t} p = t p_1 + p_2$, và
$$ \int_0^1 (t p_1 + p_2)^2 \, dt = \tfrac13 p_1^2 + p_1 p_2 + p_2^2 = p^{\mathsf T} W_1 p . $$
Vết của $W_1$ là $4/3$ và định thức của nó là $1/12$, nên các trị riêng của nó là $(4 \pm \sqrt{13})/6$. Giá trị $c$ nhỏ nhất trong @eq:obsv-inequality là
$$ c = \frac{6}{4 - \sqrt{13}} = 8 + 2 \sqrt{13} \approx 15.211 . $$
Đích đơn vị tệ nhất là vectơ riêng $d \approx (0.8817, -0.4719)$ của trị riêng nhỏ nhất: một vị trí phía trước và một tốc độ hướng về phía sau. Nó tốn năng lượng $15.211$. $W_1$ là ma trận $M_1$ của @ex:obsv-car với cả hai hàng và cả hai cột đổi chỗ cho nhau, nên nó có cùng các trị riêng: $c$ là bình phương của cận $3.900$ của @ex:obsv-car-error.
:::

::: example ex:obsv-dual-fails (Một lực đẩy tác động lên vị trí)
Lấy cùng $A$ với $B = e_1$, một lực đẩy tác động lên vị trí. Khi đó $AB = 0$, nên $\mathcal{C}(A, B)$ có hạng $1$ và cặp này không điều khiển được. Ở đây $e^{A(T - t)} e_1 = e_1$, nên $Fu = e_1 \int_0^T u \, dt$ và $\operatorname{im} F$ là bao tuyến tính của $e_1$. Đầu ra đối ngẫu là $e_1^{\mathsf T} e^{A^{\mathsf T} t} p = p_1$. Với $p = e_2$ nó bằng $0$, và @eq:obsv-inequality sẽ nói rằng $1 \le 0$. Không điều khiển nào thay đổi được tốc độ, và không đầu ra nào của cặp đối ngẫu cho thấy tọa độ thứ hai.
:::

::: check chk:obsv-duality
1. Viết cặp đối ngẫu của vệ tinh với trạm đo khoảng cách, từ @sec:obsv-opening. Tính chất nào của cặp đối ngẫu không đúng?
2. Dùng $W_1^{-1}$ của @ex:obsv-double-integrator-dual để tính năng lượng nhỏ nhất đưa $0$ tới $(1, 1)$ trong thời gian $1$.
3. Cho $(C, A)$ quan sát được và $T > 0$. Giá trị $c$ nhỏ nhất với $|z|^2 \le c \int_0^T |C e^{At} z|^2 \, dt$ với mọi $z$ là bao nhiêu?
:::
