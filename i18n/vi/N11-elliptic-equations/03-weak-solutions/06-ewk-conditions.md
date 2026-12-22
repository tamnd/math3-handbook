---
title: "Các điều kiện biên khác"
source: content/N11-elliptic-equations/03-weak-solutions/06-ewk-conditions.md
source_hash: "8cf11674"
translator: agent
reviewed_by: ""
---

## Giá trị biên cho trước

Cho $g \in H^1(U)$. Ta nói rằng $u \in H^1(U)$ có các giá trị biên của $g$ nếu $u - g \in H_0^1(U)$. Trên một miền Lipschitz, điều này có nghĩa là $Tu = Tg$ (@thm:esb-trace-kernel).

::: proposition prop:ewk-dirichlet-data (Bài toán Dirichlet với giá trị biên)
Cho $U$ bị chặn và $L$ như trong @thm:ewk-fredholm với $N = \{0\}$. Với mọi $\ell \in H^{-1}(U)$ và $g \in H^1(U)$ có đúng một $u \in H^1(U)$ sao cho $Lu = \ell$ theo nghĩa yếu và $u - g \in H_0^1(U)$. Ta có $\lVert u \rVert_{H^1(U)} \le C \big( \lVert \ell \rVert_{H^{-1}(U)} + \lVert g \rVert_{H^1(U)} \big)$, trong đó $C$ chỉ phụ thuộc vào $U$ và $L$.
:::

::: proof
Hàm $w = u - g$ phải thuộc $H_0^1(U)$ và thỏa mãn $a(w, v) = \ell(v) - a(g, v)$ với mọi $v \in H_0^1(U)$. Theo @eq:ewk-bounded, vế phải thuộc $H^{-1}(U)$, với chuẩn không vượt quá $\lVert \ell \rVert_{H^{-1}(U)} + M \lVert g \rVert_{H^1(U)}$. Dùng các khẳng định 1 và 4 của @thm:ewk-fredholm.
:::

Vậy các giá trị biên phải là vết của một hàm trong $H^1(U)$. Tính liên tục là chưa đủ: hàm Hadamard của @prop:pne-hadamard liên tục trên đường tròn, nhưng không phải là một vết như vậy (@ex:esb-three-data).

## Bài toán Neumann

Điều gì xảy ra nếu ta thử với mọi $v \in H^1(U)$, chứ không chỉ với những hàm triệt tiêu trên biên? Cho $U$ là một miền Lipschitz, và cho $A$ và $u$ trơn trên $\bar U$. Theo @cor:esb-green
$$ \int_U A \nabla u \cdot \nabla v \, dx = -\int_U \operatorname{div}(A \nabla u) \, v \, dx + \int_{\partial U} (A \nabla u \cdot \nu) \, v \, dS . $$ {#eq:ewk-green}
Giả sử vế trái bằng $\int_U fv \, dx + \int_{\partial U} hv \, dS$ với mọi $v \in H^1(U)$. Trước hết lấy $v \in C_c^\infty(U)$. Ta được $-\operatorname{div}(A \nabla u) = f$ trong $U$. Bây giờ các tích phân trên $U$ triệt tiêu nhau, và các tích phân trên $\partial U$ bằng nhau với mọi $v$. Vậy $A \nabla u \cdot \nu = h$ trên $\partial U$. Điều kiện biên này không được viết ra ở đâu cả. Nó suy ra từ cách chọn các hàm thử, và nó được gọi là một **điều kiện biên tự nhiên**. Điều kiện $u = 0$ thì khác: phải đưa nó vào không gian.

::: definition def:ewk-neumann (Bài toán Neumann yếu)
Cho $U$ là một miền Lipschitz, $f \in L^2(U)$ và $h \in L^2(\partial U)$. Một hàm $u \in H^1(U)$ là một nghiệm yếu của
$$ -\operatorname{div}(A \nabla u) = f \text{ trong } U , \qquad A \nabla u \cdot \nu = h \text{ trên } \partial U $$ {#eq:ewk-neumann}
nếu $\int_U A \nabla u \cdot \nabla v \, dx = \int_U f v \, dx + \int_{\partial U} h v \, dS$ với mọi $v \in H^1(U)$.
:::

Phương trình không thể có nghiệm với mọi dữ liệu. Một vật không trao đổi nhiệt với bên ngoài mà được đun nóng từ bên trong thì không bao giờ đạt trạng thái dừng.

::: theorem thm:ewk-neumann (Bài toán Neumann)
Cho $U$ là một miền Lipschitz liên thông, và cho $A$ thỏa mãn @eq:ewk-elliptic. Bài toán @eq:ewk-neumann có một nghiệm yếu khi và chỉ khi
$$ \int_U f \, dx + \int_{\partial U} h \, dS = 0 . $$ {#eq:ewk-compatibility}
Trong trường hợp này, nghiệm là duy nhất sai khác một hằng số cộng. Nghiệm với $\int_U u \, dx = 0$ thỏa mãn $\lVert u \rVert_{H^1(U)} \le C \big( \lVert f \rVert + \lVert h \rVert_{L^2(\partial U)} \big)$, trong đó $C$ chỉ phụ thuộc vào $U$ và $a_0$.
:::

::: proof
*Điều kiện là cần*: lấy $v = 1$.

*Các hàm có trung bình $0$.* Đặt $H = \{ v \in H^1(U) : \int_U v \, dx = 0 \}$. Đây là một không gian con đóng của $H^1(U)$. Theo bất đẳng thức Poincaré-Wirtinger (@thm:esm-poincare-wirtinger) có một hằng số $C_1$ sao cho $\lVert v \rVert \le C_1 \lVert \nabla v \rVert$ với $v \in H$. Vậy
$$ \int_U A \nabla v \cdot \nabla v \, dx \ge a_0 \lVert \nabla v \rVert^2 \ge \frac{a_0}{1 + C_1^2} \lVert v \rVert_{H^1(U)}^2 , \qquad v \in H . $$
Phiếm hàm $\ell(v) = \int_U f v \, dx + \int_{\partial U} h v \, dS$ bị chặn trên $H^1(U)$ theo @thm:esb-trace, và chuẩn của nó không vượt quá $C_2 (\lVert f \rVert + \lVert h \rVert_{L^2(\partial U)})$. Theo @thm:hilb-lax-milgram có đúng một $u \in H$ sao cho $\int_U A \nabla u \cdot \nabla v \, dx = \ell(v)$ với mọi $v \in H$, và $u$ thỏa mãn ước lượng.

*Mọi hàm thử.* Mỗi $v \in H^1(U)$ bằng $v_0 + t$ với $v_0 \in H$ và một hằng số $t$. Với hằng số này, vế trái bằng $0$, và $\ell(t) = 0$ theo @eq:ewk-compatibility. Vậy $u$ là một nghiệm yếu.

*Tính duy nhất.* Gọi $w$ là hiệu của hai nghiệm. Hàm thử $v = w$ cho $a_0 \lVert \nabla w \rVert^2 \le 0$. Vậy $w$ là hằng số, vì $U$ liên thông (@prop:esb-constant).
:::

Đây lại là định lý luân phiên Fredholm. $N$ và $N^*$ là tập các hằng số, và @eq:ewk-compatibility nói rằng dữ liệu triệt tiêu trên $N^*$. @fig:ewk-neumann đưa ra một ví dụ.

::: figure fig:ewk-neumann {fig=n11-ewk-neumann width=0.9}
Bài toán Neumann $-u'' = f$ trên $(0, 1)$, $u'(0) = u'(1) = 0$, với $f = x - \frac12$. (a) Nguồn $f$. Hai diện tích bằng nhau, nên @eq:ewk-compatibility đúng. (b) Các nghiệm $u = \frac{x^2}{4} - \frac{x^3}{6} + t$ sai khác nhau một hằng số. Nghiệm có trung bình $0$ ứng với $t = -\frac{1}{24}$.
:::

## Bài toán Robin

Lượng nhiệt mà một bức tường mất vào không khí tỉ lệ với hiệu nhiệt độ giữa tường và không khí. Nếu không khí có nhiệt độ $0$, điều kiện là $A \nabla u \cdot \nu + \kappa u = h$ trên $\partial U$, với một hệ số $\kappa \ge 0$ và $h = 0$.

::: proposition prop:ewk-robin (Bài toán Robin)
Cho $U$ là một miền Lipschitz, cho $A$ thỏa mãn @eq:ewk-elliptic, và cho $\kappa \in L^\infty(\partial U)$ với $\kappa \ge \kappa_0 > 0$. Với $f \in L^2(U)$ và $h \in L^2(\partial U)$ có đúng một $u \in H^1(U)$ sao cho
$$ \int_U A \nabla u \cdot \nabla v \, dx + \int_{\partial U} \kappa u v \, dS = \int_U f v \, dx + \int_{\partial U} h v \, dS \qquad \text{với mọi } v \in H^1(U) . $$ {#eq:ewk-robin}
:::

::: proof
Vế trái là một dạng bị chặn trên $H^1(U)$ theo @thm:esb-trace. Ta chứng tỏ rằng nó cưỡng bức. Cho $U \subset B_R$ và $u \in H^1(U)$. Với $u$ trơn, áp dụng định lý divergence cho trường $u^2 x$, ta được
$$ n \lVert u \rVert^2 + 2 \int_U u \, x \cdot \nabla u \, dx = \int_{\partial U} u^2 \, x \cdot \nu \, dS \le R \int_{\partial U} u^2 \, dS , $$
và nhờ tính trù mật, điều này đúng với mọi $u \in H^1(U)$ (@thm:esb-density-boundary). Theo @eq:ewk-young, số hạng thứ hai ít nhất là $-\frac n2 \lVert u \rVert^2 - \frac{2R^2}{n} \lVert \nabla u \rVert^2$. Vậy
$$ \lVert u \rVert^2 \le \frac{2R}{n} \int_{\partial U} u^2 \, dS + \frac{4R^2}{n^2} \lVert \nabla u \rVert^2 . $$ {#eq:ewk-boundary-poincare}
Do đó $\lVert u \rVert_{H^1(U)}^2$ không vượt quá một hằng số nhân với $a_0 \lVert \nabla u \rVert^2 + \kappa_0 \int_{\partial U} u^2 \, dS$. Bây giờ dùng @thm:hilb-lax-milgram.
:::

Không gian và dạng song tuyến tính quyết định ta được điều kiện nào.

| Điều kiện | Không gian của $u$ và $v$ | Số hạng thêm trong dạng | Dữ liệu |
| --- | --- | --- | --- |
| Dirichlet, $u = 0$ | $H_0^1(U)$ | không có | $\ell \in H^{-1}(U)$ |
| Neumann, $A \nabla u \cdot \nu = h$ | $H^1(U)$, trung bình $0$ | không có | $f$ và $h$ thỏa mãn @eq:ewk-compatibility |
| Robin, $A \nabla u \cdot \nu + \kappa u = h$ | $H^1(U)$ | $\int_{\partial U} \kappa u v \, dS$ | $f$ và $h$ |
| hỗn hợp: $u = 0$ trên $\Gamma_0$, Neumann trên phần còn lại | $v \in H^1(U)$ với $Tv = 0$ trên $\Gamma_0$ | không có | $f$ và $h$ (@exr:ewk-mixed) |

::: pitfall pit:ewk-normal-derivative (Đạo hàm pháp tuyến của một nghiệm yếu)
Với $u \in H^1(U)$, gradient chỉ thuộc $L^2(U)$, và nó không có vết. Vì vậy không thể kiểm tra $A \nabla u \cdot \nu = h$ tại các điểm của $\partial U$. Với các nghiệm yếu, câu “$u$ thỏa mãn điều kiện Neumann” chỉ có nghĩa như trong @def:ewk-neumann.
:::

::: check chk:ewk-conditions
1. Cho $h = 1$ trên biên của hình cầu $B_R \subset \mathbb{R}^n$, và cho $f$ là hằng số. Với $f$ nào thì bài toán Neumann cho $-\Delta$ có nghiệm? Hãy tìm nghiệm đó.
2. Một căn phòng $(0, 1)$ với nguồn nhiệt không đổi $f = 1$ mất nhiệt ở cả hai đầu với hệ số $\kappa$. Hãy giải $-u'' = 1$ với $-u'(0) + \kappa u(0) = 0$ và $u'(1) + \kappa u(1) = 0$. Điều gì xảy ra khi $\kappa \to 0$ và khi $\kappa \to \infty$?
3. Cho $U$ là hợp của hai hình cầu rời nhau có khoảng cách dương. Khi $h = 0$, $f$ phải thỏa mãn điều kiện gì để bài toán Neumann có nghiệm?
:::
