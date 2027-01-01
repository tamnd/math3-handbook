---
title: Những trạng thái trông giống nhau
source: content/C24-control-theory/03-observability/02-obsv-observability.md
source_hash: "8579276a"
translator: agent
reviewed_by: ""
---

Một chiếc xe chuyển động trên một đường thẳng với vị trí $x_1$ và tốc độ $x_2$, nên $x_1' = x_2$ và $x_2' = u$. Một máy quay ghi lại vị trí $y = x_1$ trong một giây, và ta biết lực đẩy $u$. Ta có tính được tốc độ lúc xuất phát không? Đạo hàm $y' = x_2$ cho ngay tốc độ đó, nhưng một $y$ đo được có sai số, và đạo hàm của dữ liệu đo không đáng tin cậy. Mục này trả lời câu hỏi trong trường hợp tổng quát, và cho một công thức của điểm xuất phát chỉ dùng các tích phân của $y$ và không dùng đạo hàm nào.

## Tính quan sát được

Trong chương này hệ là
$$ x' = Ax + Bu , \qquad y = Cx + Du , $$ {#eq:obsv-system}
với các ma trận thực $A$ cỡ $n \times n$, $B$ cỡ $n \times m$, $C$ cỡ $p \times n$ và $D$ cỡ $p \times m$. Vectơ $y(t) \in \mathbb{R}^p$ là đầu ra, tức là phần của trạng thái mà ta đo, cùng với một tác động trực tiếp của điều khiển. Cho $u$ là một điều khiển chấp nhận được trên $[0, T]$ (@def:fbck-admissible). Theo @prop:lsys-exp-derivative, ma trận $e^{A(t - s)}$ là nghiệm của $\partial_t \Phi = A \Phi$ với giá trị $I$ tại $t = s$, nên nó là ma trận nghiệm chính của @prop:fbck-linear. Khi đó công thức biến thiên hằng số @eq:fbck-variation cho nghiệm với $x(0) = x^0$ và đầu ra của nó:
$$ y(t) = C e^{At} x^0 + \int_0^t C e^{A(t - s)} B u(s) \, ds + D u(t) . $$ {#eq:obsv-output}
Ta viết $y(\cdot \,; x^0, u)$ cho hàm này trên $[0, T]$.

::: definition def:obsv-observable (Cặp quan sát được) {lean="none: chưa có kế hoạch gắn với Lean"}
Hệ @eq:obsv-system quan sát được nếu có một thời gian $T > 0$ với tính chất sau. Với mọi điều khiển chấp nhận được $u$ trên $[0, T]$ và với hai điểm xuất phát bất kỳ $x^0 \ne \tilde x^0$, các đầu ra $y(\cdot \,; x^0, u)$ và $y(\cdot \,; \tilde x^0, u)$ khác nhau tại một điểm nào đó của $[0, T]$. Tính chất này là **tính quan sát được** của hệ.
:::

Hai điểm xuất phát được so sánh với cùng một điều khiển, và điều kiện phải đúng với mọi điều khiển. Theo @eq:obsv-output, hiệu của hai đầu ra là
$$ y(t; x^0, u) - y(t; \tilde x^0, u) = C e^{At} (x^0 - \tilde x^0) , $$ {#eq:obsv-difference}
và điều khiển đã biến mất. Vậy tính quan sát được không phụ thuộc vào $B$, $D$ hay $u$, mà chỉ phụ thuộc vào $C$ và $A$, và ta cũng nói rằng cặp $(C, A)$ quan sát được.

Ba đối tượng mô tả các điểm xuất phát mà đầu ra không phân biệt được. Ma trận của tính quan sát được ứng với cặp là ma trận cỡ $np \times n$
$$ \mathcal{O}(C, A) = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix} . $$ {#eq:obsv-matrix}
Hạt nhân $N(C, A) = \ker \mathcal{O}(C, A)$ của nó là **không gian con không quan sát được** của cặp. Với $T > 0$, **ma trận Gram của tính quan sát được** là ma trận cỡ $n \times n$
$$ M_T = \int_0^T e^{A^{\mathsf T} t} C^{\mathsf T} C e^{At} \, dt . $$ {#eq:obsv-gramian}
Hàm dưới dấu tích phân liên tục, nên $M_T$ tồn tại, và nó đối xứng. Vì $(e^{At})^{\mathsf T} = e^{A^{\mathsf T} t}$, mỗi $z \in \mathbb{R}^n$ thỏa
$$ z^{\mathsf T} M_T z = \int_0^T \bigl| C e^{At} z \bigr|^2 \, dt \ge 0 , $$ {#eq:obsv-gramian-form}
nên $M_T$ là [[positive-semidefinite|nửa xác định dương]].

## Tiêu chuẩn hạng

Định lý mô tả $N(C, A)$ theo bốn cách: bằng các lũy thừa $CA^k$, bằng các đầu ra, bằng ma trận Gram và bằng các không gian con bất biến.

::: theorem thm:obsv-kalman (Điều kiện hạng Kalman cho tính quan sát được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $T > 0$. Khi đó
$$ \ker M_T = \ker \mathcal{O}(C, A) = \{ z \in \mathbb{R}^n : C e^{At} z = 0 \text{ với mọi } t \in [0, T] \} , $$ {#eq:obsv-kernels}
và $N(C, A)$ là [[invariant-subspace|không gian con bất biến]] lớn nhất của $A$ trong $\ker C$: nó bất biến dưới $A$, nó nằm trong $\ker C$, và nó chứa mọi không gian con có hai tính chất này. Đặc biệt, $\ker M_T$ không phụ thuộc vào $T$. Các mệnh đề sau là tương đương:

(a) Cặp $(C, A)$ quan sát được.

(b) Với mọi $T > 0$, mọi điều khiển chấp nhận được $u$ trên $[0, T]$ và hai điểm xuất phát bất kỳ, các đầu ra bằng nhau trên $[0, T]$ kéo theo các điểm xuất phát bằng nhau.

(c) Ma trận $\mathcal{O}(C, A)$ có hạng $n$.

(d) Ma trận Gram $M_T$ khả nghịch với một $T > 0$ nào đó.

(e) Ma trận Gram $M_T$ khả nghịch với mọi $T > 0$.
:::

::: proof
Gọi $K_T$ là tập ở vế phải của @eq:obsv-kernels.

Bước 1: $\ker M_T = K_T$. Cho $M_T z = 0$. Khi đó $z^{\mathsf T} M_T z = 0$, và theo @eq:obsv-gramian-form hàm liên tục $|C e^{At} z|^2$ có tích phân bằng $0$ trên $[0, T]$. Vậy hàm này bằng $0$ trên $[0, T]$, và $z \in K_T$. Ngược lại, cho $z \in K_T$. Với mỗi $w \in \mathbb{R}^n$,
$$ w^{\mathsf T} M_T z = \int_0^T \bigl( C e^{At} w \bigr)^{\mathsf T} C e^{At} z \, dt = 0 , $$
nên $M_T z = 0$.

Bước 2: $K_T = \ker \mathcal{O}(C, A)$. Cho $z \in K_T$ và đặt $g(t) = C e^{At} z$. Theo @prop:lsys-exp-derivative, $g$ có các đạo hàm $g^{(k)}(t) = C A^k e^{At} z$, và chúng liên tục. Vì $g = 0$ trên $[0, T]$, mọi đạo hàm triệt tiêu trên $(0, T)$. Cho $t \to 0$: do tính liên tục, $C A^k z = 0$ với mọi $k \ge 0$, và đặc biệt với $k \le n - 1$. Ngược lại, cho $CA^k z = 0$ với $k = 0, \dots, n - 1$. Theo định lý Cayley-Hamilton (@thm:minp-cayley-hamilton), $A^n$ là một tổ hợp tuyến tính của $I, A, \dots, A^{n-1}$. Nhân với $A$ nhiều lần: mỗi lũy thừa $A^k$ với $k \ge n$ cũng là một tổ hợp như vậy. Vậy $C A^k z = 0$ với mọi $k \ge 0$, và mỗi $t \in \mathbb{R}$ cho
$$ C e^{At} z = \sum_{k=0}^{\infty} \frac{t^k}{k!} C A^k z = 0 . $$
Vậy $z \in K_T$. Điều này chứng minh @eq:obsv-kernels. Tập ở giữa không phụ thuộc vào $T$, nên ba tập này như nhau với mọi $T > 0$.

Bước 3: không gian con bất biến lớn nhất. Viết $N = N(C, A)$. Khối đầu tiên của $\mathcal{O}(C, A)$ là $C$, nên $N \subseteq \ker C$. Cho $z \in N$. Bước 2 đã chỉ ra rằng $CA^k z = 0$ với mọi $k \ge 0$. Khi đó $C A^k (Az) = C A^{k+1} z = 0$ với mọi $k$, nên $Az \in N$, và $N$ bất biến dưới $A$. Bây giờ cho $V$ là một không gian con với $AV \subseteq V$ và $V \subseteq \ker C$. Với $z \in V$, mỗi $A^k z$ thuộc $V$, nên $C A^k z = 0$, và $z \in N$. Vậy $V \subseteq N$.

Bước 4: các phép tương đương. Cho $T > 0$, cho $u$ là một điều khiển chấp nhận được trên $[0, T]$, và cho $x^0$ và $\tilde x^0$ là hai điểm xuất phát. Theo @eq:obsv-difference, các đầu ra bằng nhau trên $[0, T]$ khi và chỉ khi $x^0 - \tilde x^0 \in K_T = N$. Điều kiện này không chứa $T$ và cũng không chứa $u$. Vậy (a) đúng khi và chỉ khi $N = 0$, và (b) đúng khi và chỉ khi $N = 0$. Theo Bước 1 và Bước 2, $\ker M_T = N$ với mọi $T > 0$, nên (d) và (e) đúng khi và chỉ khi $N = 0$. Cuối cùng, (c) nói rằng $\ker \mathcal{O}(C, A) = N$ bằng $0$.
:::

Vậy một thời gian dùng được cho mọi điểm xuất phát và mọi điều khiển, và một bản ghi ngắn cũng tốt như một bản ghi dài. Cái giá của một bản ghi ngắn là độ lớn của các sai số, như kết quả tiếp theo chỉ ra.

::: example ex:obsv-car (Tốc độ của một chiếc xe từ các vị trí của nó)
Lấy chiếc xe với $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$. Khi đó $CA = \begin{bmatrix} 0 & 1 \end{bmatrix}$, nên $\mathcal{O}(C, A) = I$ và cặp này quan sát được. Vì $A^2 = 0$, ta có $e^{At} = I + tA$ và $C e^{At} = \begin{bmatrix} 1 & t \end{bmatrix}$. Vậy
$$ M_T = \int_0^T \begin{bmatrix} 1 & t \\ t & t^2 \end{bmatrix} dt = \begin{bmatrix} T & T^2/2 \\ T^2/2 & T^3/3 \end{bmatrix} , $$
và $\det M_T = T^4/3 - T^4/4 = T^4/12$. Với $T = 1$,
$$ M_1 = \begin{bmatrix} 1 & 1/2 \\ 1/2 & 1/3 \end{bmatrix} , \qquad M_1^{-1} = \begin{bmatrix} 4 & -6 \\ -6 & 12 \end{bmatrix} . $$
:::

## Điểm xuất phát từ đầu ra

Chứng minh của @thm:obsv-kalman cũng cho một công thức. Nhân @eq:obsv-output với $e^{A^{\mathsf T} t} C^{\mathsf T}$ và lấy tích phân: các số hạng chứa $x^0$ cho $M_T x^0$. Để đo sai số của đầu ra, ta dùng không gian $L^2(0, T; \mathbb{R}^p)$ của các hàm đo được $e : [0, T] \to \mathbb{R}^p$ với $\lVert e \rVert_2^2 = \int_0^T |e(t)|^2 \, dt < \infty$. Đó là [[lp-space|không gian]] Lebesgue của N6 với số mũ $2$ và với giá trị trong $\mathbb{R}^p$.

::: proposition prop:obsv-reconstruction (Khôi phục điểm xuất phát) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $(C, A)$ quan sát được, cho $T > 0$, và cho $u$ là một điều khiển chấp nhận được trên $[0, T]$. Đặt
$$ z(t) = y(t) - \int_0^t C e^{A(t - s)} B u(s) \, ds - D u(t) , $$
tức là đầu ra trừ đi tác động đã biết của điều khiển. Khi đó
$$ x^0 = M_T^{-1} \int_0^T e^{A^{\mathsf T} t} C^{\mathsf T} z(t) \, dt . $$ {#eq:obsv-recover}
Cho đầu ra đo được là $y + e$ với một sai số $e \in L^2(0, T; \mathbb{R}^p)$ và $\lVert e \rVert_2 \le \delta$, và cho $\hat x^0$ là giá trị của @eq:obsv-recover khi thay $y$ bằng $y + e$. Khi đó
$$ |\hat x^0 - x^0| \le \frac{\delta}{\sqrt{\lambda_{\min}(M_T)}} , $$ {#eq:obsv-error-bound}
trong đó $\lambda_{\min}(M_T) > 0$ là trị riêng nhỏ nhất của $M_T$. Với mỗi $\delta > 0$ có một sai số $e$ với $\lVert e \rVert_2 = \delta$ sao cho đẳng thức xảy ra.
:::

::: proof
Theo @eq:obsv-output, $z(t) = C e^{At} x^0$. Vậy
$$ \int_0^T e^{A^{\mathsf T} t} C^{\mathsf T} z(t) \, dt = \int_0^T e^{A^{\mathsf T} t} C^{\mathsf T} C e^{At} \, dt \, x^0 = M_T x^0 , $$
và $M_T$ khả nghịch theo @thm:obsv-kalman. Đây là @eq:obsv-recover.

Với các hàm $f, g \in L^2(0, T; \mathbb{R}^p)$, đặt $\langle f, g \rangle = \int_0^T f(t)^{\mathsf T} g(t) \, dt$. Vì $|f^{\mathsf T} g| \le |f| \, |g|$ tại mỗi điểm, bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ $2$ và $2$ chỉ ra rằng tích phân này tồn tại và $|\langle f, g \rangle| \le \lVert f \rVert_2 \lVert g \rVert_2$, tức là bất đẳng thức Cauchy-Schwarz. Với $g$ là một vectơ đơn vị hằng, nó chỉ ra rằng mỗi thành phần của $e$ khả tích, nên các tích phân dưới đây tồn tại.

Công thức tuyến tính theo $y$, nên $w = \hat x^0 - x^0 = M_T^{-1} \int_0^T e^{A^{\mathsf T} t} C^{\mathsf T} e(t) \, dt$. Đặt $g(t) = C e^{At} w$. Khi đó $\lVert g \rVert_2^2 = w^{\mathsf T} M_T w$ theo @eq:obsv-gramian-form, và
$$ w^{\mathsf T} M_T w = \int_0^T w^{\mathsf T} e^{A^{\mathsf T} t} C^{\mathsf T} e(t) \, dt = \langle g, e \rangle \le \sqrt{w^{\mathsf T} M_T w} \; \delta . $$
Vậy $w^{\mathsf T} M_T w \le \delta^2$. Theo định lý Rayleigh (@thm:rayleigh), $w^{\mathsf T} M_T w \ge \lambda_{\min}(M_T) |w|^2$, và $\lambda_{\min}(M_T) > 0$ vì $M_T$ nửa xác định dương và khả nghịch. Vậy $|w|^2 \le \delta^2 / \lambda_{\min}(M_T)$, tức là @eq:obsv-error-bound.

Về đẳng thức, viết $\lambda = \lambda_{\min}(M_T)$, cho $v$ là một vectơ riêng đơn vị với $M_T v = \lambda v$, và đặt $e(t) = \delta \lambda^{-1/2} C e^{At} v$. Khi đó $\lVert e \rVert_2^2 = \delta^2 \lambda^{-1} v^{\mathsf T} M_T v = \delta^2$, và
$$ w = M_T^{-1} \, \delta \lambda^{-1/2} M_T v = \delta \lambda^{-1/2} v , $$
nên $|w| = \delta / \sqrt{\lambda}$.
:::

Sai số tệ nhất tự nó là một đầu ra của hệ, từ điểm xuất phát $\delta \lambda^{-1/2} v$. Khi đó dữ liệu $y + e$ là đầu ra chính xác của điểm xuất phát $x^0 + \delta \lambda^{-1/2} v$. Vậy mọi phương pháp cho kết quả đúng với dữ liệu chính xác đều mắc cùng sai số này ở đây.

::: example ex:obsv-car-error (Chiếc xe với một sai số trong dữ liệu)
Lấy chiếc xe của @ex:obsv-car với $T = 1$ và $u = 0$, và cho máy quay ghi được $y(t) = 2t$. Khi đó
$$ \int_0^1 \begin{bmatrix} 1 \\ t \end{bmatrix} 2t \, dt = \begin{bmatrix} 1 \\ 2/3 \end{bmatrix} , $$
và @eq:obsv-recover cho $x^0 = M_1^{-1} (1, 2/3) = (0, 2)$, tức là vị trí $0$ và tốc độ $2$. Bây giờ cho máy quay cộng thêm sai số hằng $e = 1$, với $\lVert e \rVert_2 = 1$. Tích phân của $\begin{bmatrix} 1 & t \end{bmatrix}^{\mathsf T}$ là $(1, 1/2)$, nên sai số của kết quả là $M_1^{-1} (1, 1/2) = (1, 0)$: vị trí sai $1$ và tốc độ đúng. Các trị riêng của $M_1$ là $(4 \pm \sqrt{13})/6$, nên
$$ \lambda_{\min}(M_1) = \frac{4 - \sqrt{13}}{6} \approx 0.06574 , \qquad \frac{1}{\sqrt{\lambda_{\min}(M_1)}} \approx 3.900 . $$
Một sai số có độ lớn $1$ có thể dời điểm xuất phát một khoảng tới $3.900$. Hướng tệ nhất là vectơ riêng $v \approx (0.4719, -0.8817)$: vị trí quá lớn và tốc độ quá nhỏ. @fig:obsv-error cho thấy cận này với các độ dài khác của bản ghi.
:::

::: figure fig:obsv-error {fig=c24-obsv-error width=0.6}
Cận $1/\sqrt{\lambda_{\min}(M_T)}$ của @eq:obsv-error-bound cho chiếc xe của @ex:obsv-car, theo độ dài $T$ của bản ghi. Chấm đánh dấu $T = 1$ với giá trị $3.900$.
:::

Khi không có tính quan sát được, ma trận Gram suy biến, và các điểm xuất phát khác nhau cho cùng dữ liệu.

::: example ex:obsv-speed-only (Một máy quay chỉ thấy tốc độ)
Lấy cùng chiếc xe với $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$, một đồng hồ đo tốc độ. Khi đó $CA = \begin{bmatrix} 0 & 0 \end{bmatrix}$, ma trận $\mathcal{O}(C, A)$ có hạng $1$, và $N(C, A)$ là bao tuyến tính của $e_1$. Ở đây $C e^{At} = \begin{bmatrix} 0 & 1 \end{bmatrix}$ và
$$ M_T = \begin{bmatrix} 0 & 0 \\ 0 & T \end{bmatrix} , $$
ma trận này suy biến với mọi $T$. Hai chiếc xe với các vị trí $0$ và $5$ và cùng tốc độ cho cùng một đầu ra. Không công thức nào khôi phục được vị trí, và @eq:obsv-recover không tồn tại.
:::

::: check chk:obsv-observability
1. Tính $M_2$ và $\det M_2$ cho chiếc xe của @ex:obsv-car.
2. Cặp $C = \begin{bmatrix} 1 & 1 \end{bmatrix}$, $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ có quan sát được không?
3. $N(C, A)$ là gì khi $C = 0$? Phần nào của @thm:obsv-kalman cho thấy ngay điều đó?
:::
