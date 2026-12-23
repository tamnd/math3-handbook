---
title: "Bổ đề Weyl"
source: content/N9-partial-differential-equations/03-laplace-equation/07-plp-weyl.md
source_hash: "36ac00fc"
translator: agent
reviewed_by: ""
---

## Một phương trình không chứa đạo hàm của $u$

Gọi $C_c^\infty(U)$ là tập các hàm $\varphi$ trên $U$ có các đạo hàm liên tục mọi cấp và bằng $0$ ở ngoài một tập con compact của $U$. Cho $u$ lớp $C^2$ trên $U$. Hai lần tích phân từng phần theo mỗi biến chuyển chỗ các đạo hàm:
$$ \int_U \Delta u \, \varphi \, dx = \int_U u \, \Delta \varphi \, dx \qquad \text{với mọi } \varphi \in C_c^\infty(U) . $$ {#eq:plp-parts}
Không có số hạng biên nào, vì $\varphi$ bằng $0$ ở gần $\partial U$. (Thác triển $\varphi u$ và các tích khác bằng $0$ ra $\mathbb{R}^n$ và lấy tích phân trên các đường thẳng.) Vậy một hàm điều hòa $u$ có $\int_U u \, \Delta\varphi \, dx = 0$ với mọi $\varphi$.

Vế phải không cần đạo hàm nào của $u$. Nó có nghĩa với mỗi [[locally-integrable-function|hàm khả tích địa phương]] $u$. Một hàm có bước nhảy hay có chỗ gãy có thể thỏa mãn đẳng thức này không? Với các phương trình khác, điều này xảy ra. Với phương trình sóng $u_{tt} = u_{xx}$, hàm $F(x - t)$ thỏa mãn đẳng thức tương ứng với mỗi hàm khả tích địa phương $F$. Với phương trình Laplace không có nghiệm như vậy.

::: theorem thm:plp-weyl (Bổ đề Weyl cho toán tử Laplace) {lean="none: Mathlib has no Weyl lemma for weakly harmonic functions or distributions"}
Cho $u$ khả tích địa phương trên tập mở $U \subseteq \mathbb{R}^n$, và cho
$$ \int_U u \, \Delta \varphi \, dx = 0 \qquad \text{với mọi } \varphi \in C_c^\infty(U) . $$ {#eq:plp-weyl}
Khi đó có đúng một hàm điều hòa $v$ trên $U$ với $u = v$ hầu khắp nơi.
:::

::: proof
Kế hoạch có bốn bước. Cắt cụt $u$ rồi làm trơn nó. Chứng tỏ rằng các hàm trơn nhận được điều hòa trên một tập nhỏ hơn. Chứng tỏ rằng chúng hội tụ đều. Sau đó ghép các giới hạn lại.

*Bước 1.* Cho $V$ là một tập mở có bao đóng compact $\bar V \subset U$. Chọn $\delta > 0$ sao cho tập compact $W = \{ x : \operatorname{dist}(x, \bar V) \le \delta \}$ nằm trong $U$. Đặt $g = u$ trên $W$ và $g = 0$ ở những chỗ khác. Khi đó $g \in L^1(\mathbb{R}^n)$, vì $u$ khả tích trên tập compact $W$. Cho $\varphi$ là một [[mollifier|hàm làm trơn]]. Theo @prop:lsp-mollify, $g_\varepsilon = g * \varphi_\varepsilon$ hội tụ tới $g$ trong $L^1(\mathbb{R}^n)$ khi $\varepsilon \to 0$. Theo đoạn văn sau mệnh đề đó trong @sec:lsp-convolution, $g_\varepsilon$ có các đạo hàm liên tục mọi cấp, và các đạo hàm rơi vào $\varphi_\varepsilon$.

*Bước 2.* Cho $x \in V$ và $0 < \varepsilon < \delta$. Hàm $\psi(y) = \varphi_\varepsilon(x - y)$ bằng $0$ khi $|x - y| \ge \varepsilon$. Vậy nó bằng $0$ ở ngoài một tập con compact của $W$, và $\psi \in C_c^\infty(U)$. Trên $W$ ta có $g = u$. Với một hàm của $x - y$, các đạo hàm cấp hai theo $x$ và theo $y$ trùng nhau. Do đó
$$ \Delta g_\varepsilon(x) = \int g(y) \, \Delta_x \varphi_\varepsilon(x - y) \, dy = \int_U u(y) \, \Delta \psi(y) \, dy = 0 . $$ {#eq:plp-weyl-mollified}
Vậy $g_\varepsilon$ điều hòa trên $V$ với mọi $\varepsilon < \delta$.

*Bước 3.* Cho $K \subset V$ compact, và cho $r > 0$ sao cho $\bar B(x, r) \subseteq V$ với mọi $x \in K$. Với $x \in K$ và $\varepsilon, \eta < \delta$, tính chất giá trị trung bình cho $g_\varepsilon - g_\eta$ cho
$$ |g_\varepsilon(x) - g_\eta(x)| \le \frac{1}{\omega_n r^n} \int_{B(x, r)} |g_\varepsilon - g_\eta| \, dy \le \frac{1}{\omega_n r^n} \, \lVert g_\varepsilon - g_\eta \rVert_1 . $$ {#eq:plp-l1-to-sup}
Vế phải không phụ thuộc vào $x$, và nó dần tới $0$ khi $\varepsilon, \eta \to 0$. Vậy với $\varepsilon = \frac1k$, $k \to \infty$, các hàm hội tụ đều trên mỗi tập con compact của $V$. Theo @prop:plp-limits, giới hạn $v_V$ điều hòa trên $V$. Trên một tập compact $K \subset V$, các hàm cũng hội tụ tới $g = u$ trong $L^1(K)$. Do đó $\int_K |u - v_V| \, dx = 0$, và $u = v_V$ hầu khắp nơi trên $K$. Vì $V$ là hợp của một họ đếm được các tập compact, $u = v_V$ hầu khắp nơi trên $V$.

*Bước 4.* Đặt $V_j = \{ x \in U : |x| < j, \ \operatorname{dist}(x, \mathbb{R}^n \setminus U) > \frac1j \}$, bỏ điều kiện thứ hai nếu $U = \mathbb{R}^n$. Các tập này mở và tăng dần tới $U$, và bao đóng của chúng là các tập con compact của $U$. Gọi $v_j$ là hàm điều hòa của bước 3 cho $V_j$. Trên $V_j$, cả $v_j$ lẫn $v_{j+1}$ đều bằng $u$ hầu khắp nơi. Chúng liên tục, và hai hàm liên tục khác nhau tại một điểm thì khác nhau trên một hình cầu, một tập có độ đo dương. Vậy $v_{j+1} = v_j$ trên $V_j$. Khi đó $v(x) = v_j(x)$ với $x \in V_j$ xác định một hàm điều hòa $v$ trên $U$. Hơn nữa $u = v$ hầu khắp nơi, vì hợp của một họ đếm được các tập có độ đo không là một tập có độ đo không. Cùng lập luận về các hàm liên tục cho thấy $v$ là duy nhất.
:::

Đây là **bổ đề Weyl cho toán tử Laplace**. Weyl dùng nó để giải các bài toán biên bằng phép chiếu trực giao [@weyl1940]. Ở đó trước hết ta tìm một hàm trong một không gian các hàm khả tích, rồi chứng minh rằng hàm đó trơn. Chương 7 đi theo con đường này cho các hàm riêng của toán tử Laplace.

Điểm mấu chốt của chứng minh là @eq:plp-l1-to-sup: với các hàm điều hòa, sự hội tụ của các tích phân kéo theo sự hội tụ đều. Ở đây hàm làm trơn không cần xuyên tâm. Với một hàm làm trơn xuyên tâm, @eq:plp-mollified nói nhiều hơn. Một hàm điều hòa không thay đổi chút nào khi được làm trơn, như @fig:plp-mollify cho thấy.

::: figure fig:plp-mollify {fig=n9-plp-mollify width=0.95}
Các bản làm trơn với một hàm làm trơn xuyên tâm bán kính $\varepsilon = 0.4$ trong mặt phẳng, trên đường thẳng $x_2 = 0$. (a) Với hàm điều hòa $e^{x_1} \cos x_2$, bản làm trơn (các chấm) nằm trên đồ thị. (b) Với $|x_1|$, bản làm trơn (nét đứt) khác đồ thị khi $|x_1| < \varepsilon$.
:::

::: example ex:plp-weyl-kink (Chỗ gãy bị phát hiện)
Cho $u(x) = |x_1|$ trên $\mathbb{R}^n$. Hàm này điều hòa khi $x_1 \ne 0$. Đẳng thức @eq:plp-weyl có đúng không? Với $\varphi \in C_c^\infty(\mathbb{R}^n)$, các số hạng $|x_1| \, \partial_j^2 \varphi$ với $j \ge 2$ có tích phân bằng $0$, khi ta lấy tích phân theo $x_j$ trước. Với $j = 1$, hai lần tích phân từng phần trên $x_1 > 0$ và trên $x_1 < 0$ cho
$$ \int_{-\infty}^\infty |x_1| \, \partial_1^2 \varphi \, dx_1 = 2 \varphi(0, x_2, \dots, x_n) . $$
Vậy $\int u \, \Delta\varphi \, dx = 2 \int_{\mathbb{R}^{n-1}} \varphi(0, x') \, dx'$, một số không bằng $0$ với mọi $\varphi$. Chỗ gãy tác động như một lớp điện tích trên mặt phẳng $x_1 = 0$.
:::

::: check chk:plp-weyl
1. Trên $\mathbb{R}^2$, cho $u = 1$ khi $x_1$ hữu tỉ và $u = x_2$ trong trường hợp còn lại. Đẳng thức @eq:plp-weyl có đúng không? Hàm $v$ là gì?
2. Các hàm điều hòa $u_k$ trên $U$ hội tụ tới $u$ trong $L^1(K)$ với mỗi tập compact $K \subset U$. Chứng tỏ rằng $u$ điều hòa sau khi được sửa trên một tập có độ đo không.
3. Vì sao ở bước 1 ta không thể lấy $V = U$?
:::
