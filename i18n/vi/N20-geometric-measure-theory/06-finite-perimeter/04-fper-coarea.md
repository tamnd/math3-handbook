---
title: "Trở lại công thức đối diện tích"
source: content/N20-geometric-measure-theory/06-finite-perimeter/04-fper-coarea.md
source_hash: "7c38815c"
translator: agent
reviewed_by: ""
---

Một hàm có nhiều tập trên mức $\{u > t\} = \{ x \in U : u(x) > t \}$. Với một hàm Lipschitz, @thm:arco-coarea nói rằng tích phân của diện tích các tập mức là $\int |\nabla u|$. Với một hàm BV, các tập mức có thể xấu, nhưng chu vi của các tập trên mức vẫn có tích phân đúng.

Lấy hình nón $u(x) = \max(1 - |x|, 0)$ trên $\mathbb{R}^2$. Gradient của nó có độ dài $1$ trên hình tròn đơn vị, nên $|Du|(\mathbb{R}^2) = \pi$. Tập $\{u > t\}$ là một hình tròn bán kính $1 - t$ với $0 \le t < 1$, là tập rỗng với $t \ge 1$, và là cả mặt phẳng với $t < 0$. Vậy $\int_{-\infty}^\infty P(\{u > t\}) \, dt = \int_0^1 2\pi (1 - t) \, dt = \pi$. @fig:fper-coarea vẽ một hàm khác cùng bốn tập trên mức của nó.

::: figure fig:fper-coarea {fig=n20-fper-coarea width=0.95}
Một hàm trên đường thẳng và một hàm trên mặt phẳng. (a) Hàm $u$ với bốn mức. Với mỗi mức, chu vi của $\{u > t\}$ là số đầu mút. (b) Bốn tập trên mức của $e^{-|x - p|^2} + e^{-|x + p|^2}$ với $p = (1.2, 0)$, và chu vi của chúng.
:::

::: theorem thm:fper-coarea (Công thức đối diện tích cho hàm BV)
Cho $u \in L^1_{\mathrm{loc}}(U)$. Hàm $t \mapsto P(\{u > t\}; U)$ đo được, với giá trị trong $[0, \infty]$, và
$$ |Du|(U) = \int_{-\infty}^\infty P(\{u > t\}; U) \, dt . $$ {#eq:fper-coarea}
Cả hai vế có thể là $\infty$. Nếu $|Du|(U) < \infty$ thì hầu hết mọi tập $\{u > t\}$ có chu vi hữu hạn trong $U$, và với mọi tập Borel $B \subset U$, ta có
$$ |Du|(B) = \int_{-\infty}^\infty P(\{u > t\}; B) \, dt . $$ {#eq:fper-coarea-borel}
:::

Bất đẳng thức $\le$ đến từ công thức bánh nhiều tầng. Với bất đẳng thức kia, ta đã biết kết quả cho các hàm trơn, và ta qua giới hạn nhờ phép xấp xỉ ngặt.

::: proof
Đặt $E_t = \{u > t\}$.

*Bước 1: tính đo được.* Ta chứng minh rằng một số đếm được các trường cho cận trên đúng trong định nghĩa của $P(E_t; U)$ với mọi $t$. Cho $K_1 \subset K_2 \subset \dots$ là các tập compact sao cho mỗi tập con compact của $U$ nằm trong một tập trong số đó. Các trường trong $C_c^\infty(U; \mathbb{R}^n)$ với $|X| \le 1$ và có giá trong $K_i$ tạo thành một không gian mêtric khả li theo chuẩn $\sup |X| + \sup |\nabla X|$, vì là một tập con của một không gian khả li. Gọi $\mathcal{D}$ là hợp của các tập con trù mật đếm được với mọi $i$. Nếu $X_k \to X$ theo chuẩn này và các giá nằm trong $K_i$ thì $\int_{E_t} \operatorname{div} X_k \to \int_{E_t} \operatorname{div} X$. Vậy $P(E_t; U) = \sup_{X \in \mathcal{D}} \int_{E_t} \operatorname{div} X$. Với mỗi $X$, tích phân này là một hàm đo được của $t$ theo định lý Tonelli (@thm:fub-tonelli), vì $\{ (x, t) : u(x) > t \}$ đo được.

*Bước 2: $\le$.* Ta có $u(x) = \int_0^\infty 1_{E_t}(x) \, dt - \int_{-\infty}^0 (1 - 1_{E_t}(x)) \, dt$. Cho $X \in C_c^\infty(U; \mathbb{R}^n)$ với $|X| \le 1$. Khi đó $\int_U \operatorname{div} X = 0$, và định lý Fubini cho
$$ \int_U u \operatorname{div} X \, dx = \int_{-\infty}^\infty \int_{E_t} \operatorname{div} X \, dx \, dt \le \int_{-\infty}^\infty P(E_t; U) \, dt . $$
Định lý này áp dụng được vì $\int |u| |\operatorname{div} X| < \infty$. Lấy cận trên đúng theo $X$. Nếu $|Du|(U) = \infty$ thì vế phải cũng là $\infty$, và @eq:fper-coarea đúng.

*Bước 3: các hàm trơn.* Cho $u \in C^\infty(U)$. Theo định lý Sard (@thm:pou-sard), với hầu hết mọi $t$ không có điểm nào có $u(x) = t$ và $\nabla u(x) = 0$. Với một số $t$ như vậy, định lý hàm ẩn (@thm:bder-implicit-function) cho thấy rằng ở gần mỗi điểm của $\{u = t\}$, tập mở $E_t$ là một phía của một đồ thị trơn. Ngoài ra $U \cap \partial E_t = \{u = t\}$. Vậy $P(E_t; U) = \mathcal{H}^{n-1}(\{u = t\})$ theo @prop:fper-lipschitz. Với một tập compact $K \subset U$, cho $\chi \in C_c^\infty(U)$ bằng $1$ trên $K$, và áp dụng @thm:arco-coarea cho $\chi u$ trên $K$. Cho $K$ tăng tới $U$. Ta được
$$ \int_U |\nabla u| \, dx = \int_{-\infty}^\infty \mathcal{H}^{n-1}(\{u = t\}) \, dt = \int_{-\infty}^\infty P(E_t; U) \, dt . $$

*Bước 4: $\ge$.* Cho $|Du|(U) < \infty$, và cho $u_h$ như trong @thm:fper-approximation. Với $x$ cố định, các số $t$ mà đúng một trong hai bất đẳng thức $u_h(x) > t$ và $u(x) > t$ đúng tạo thành một khoảng có độ dài $|u_h(x) - u(x)|$. Vậy ta có
$$ \int_{-\infty}^\infty \big| \{u_h > t\} \Delta E_t \big| \, dt = \int_U |u_h - u| \, dx \to 0 . $$ {#eq:fper-layer-difference}
Dọc theo một dãy con, $|\{u_h > t\} \Delta E_t| \to 0$ với hầu hết mọi $t$. Theo @prop:fper-semicontinuous và bổ đề Fatou (@thm:mct-fatou), ta có
$$ \int_{-\infty}^\infty P(E_t; U) \, dt \le \liminf_{h \to \infty} \int_{-\infty}^\infty P(\{u_h > t\}; U) \, dt = \lim_{h \to \infty} \int_U |\nabla u_h| \, dx = |Du|(U) . $$

*Bước 5: các tập Borel.* Cho $|Du|(U) < \infty$. Khi đó @eq:fper-coarea đúng với mỗi tập con mở của $U$, nên @eq:fper-coarea-borel đúng với các tập mở. Xét lớp các tập Borel $B$ mà với chúng hàm dưới dấu tích phân ở vế phải đo được theo $t$ và công thức đúng. Lớp này chứa các tập mở. Nó đóng đối với các hiệu $B' \setminus B$ với $B \subset B'$ và đối với các hợp tăng, vì mọi số đều hữu hạn. Vậy nó chứa mọi tập Borel.
:::

Công thức này cho các tập trơn ở gần một tập đã cho: ta làm trơn $1_E$ và chọn một mức tốt.

::: corollary cor:fper-smooth-sets (Các tập trơn ở gần một tập)
Cho $E \subset \mathbb{R}^n$ với $|E| < \infty$ và $P(E) < \infty$. Có các tập mở bị chặn $E_h$, có biên lớp $C^\infty$ hoặc rỗng, sao cho $|E_h \Delta E| \to 0$ và $P(E_h) \to P(E)$.
:::

::: proof
Đặt $\chi_R(x) = \chi(\frac xR)$, trong đó $\chi \in C_c^\infty(\mathbb{R}^n)$ thỏa mãn $0 \le \chi \le 1$, và $\chi = 1$ trên $B(0, 1)$. Với $u_\varepsilon = 1_E * \rho_\varepsilon$, ta có $\int |\nabla u_\varepsilon| \le P(E)$ theo @eq:fper-mollified. Vậy $w = \chi_R u_\varepsilon$ thỏa mãn
$$ \int |\nabla w| \, dx \le P(E) + \frac{\sup |\nabla \chi|}{R} |E| . $$
Với $R = \frac{1}{\varepsilon}$ và $\varepsilon \to 0$, ta tìm được $w_h \in C_c^\infty(\mathbb{R}^n)$ có giá trị trong $[0, 1]$, với $\int |w_h - 1_E| \to 0$ và $\limsup_h \int |\nabla w_h| \le P(E)$. Cho $\delta_h \in (0, \frac12)$ tiến tới $0$ đủ chậm để $\frac{1}{\delta_h} \int |w_h - 1_E| \to 0$. Theo @thm:fper-coarea, ta có
$$ \int_{\delta_h}^{1 - \delta_h} P(\{w_h > t\}) \, dt \le \int |\nabla w_h| \, dx . $$
Vậy ta có thể chọn $t_h \in (\delta_h, 1 - \delta_h)$ không phải là giá trị tới hạn của $w_h$ và thỏa mãn $(1 - 2\delta_h) P(\{w_h > t_h\}) \le \int |\nabla w_h|$. Tập $E_h = \{w_h > t_h\}$ bị chặn và mở. Biên của nó rỗng hoặc thuộc lớp $C^\infty$, như trong Bước 3 ở trên. Tại mỗi điểm của $E_h \Delta E$ ta có $|w_h - 1_E| \ge \delta_h$, nên $|E_h \Delta E| \le \frac{1}{\delta_h} \int |w_h - 1_E| \to 0$. Do đó $\limsup_h P(E_h) \le P(E)$, và @prop:fper-semicontinuous cho cận dưới.
:::

Điều này cho một bất đẳng thức với mọi tập. Hằng số của nó không phải là hằng số tốt nhất. Chương 7 tìm hằng số tốt nhất.

::: corollary cor:fper-isoperimetric (Thể tích và chu vi)
Cho $n \ge 2$ và $E \subset \mathbb{R}^n$ với $|E| < \infty$. Khi đó
$$ |E|^{(n-1)/n} \le \frac{1}{2 \sqrt n} \, P(E) . $$ {#eq:fper-isoperimetric}
:::

::: proof
Với $P(E) = \infty$ thì không có gì phải chứng minh. Cho $P(E) < \infty$, và cho $E_h$ là các tập của @cor:fper-smooth-sets. Một tập $E_h$ khác rỗng là một miền Lipschitz, nên @prop:esm-isoperimetric và @prop:fper-lipschitz cho bất đẳng thức với $E_h$. Với $E_h = \emptyset$, bất đẳng thức là $0 \le 0$. Bây giờ cho $h \to \infty$.
:::

::: check chk:fper-coarea
1. Kiểm tra @eq:fper-coarea với $u = 1_E$ và với $u = 3 \cdot 1_E$.
2. Vì sao mức $t_h$ trong chứng minh của @cor:fper-smooth-sets phải cách xa $0$ và $1$?
3. Bất đẳng thức @eq:fper-isoperimetric nói gì với $n = 1$ và $0 < |E| < \infty$, và nó có đúng không?
:::
