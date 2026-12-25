---
title: "Độ đo trên các thớ"
source: content/N16-ergodic-theory/10-ergodic-decomposition/03-edc-disintegration.md
source_hash: "88950ed7"
translator: agent
reviewed_by: ""
---

Cho các tập $A_1, \dots, A_r$ có độ đo dương tạo thành một phân hoạch sinh ra $\mathcal{Y}$. Khi đó $\mathbb{E}[f \mid \mathcal{Y}](x)$ là tích phân của $f$ theo độ đo $\mu(\,\cdot \mid A_i)$ với $x \in A_i$. Ta muốn có những độ đo như vậy cho mỗi $\mathcal{Y}$, cả khi các phần là các tập có độ đo không.

::: definition def:edc-conditional-measures (Độ đo có điều kiện)
Cho $(X, \mathcal{B}, \mu)$ là một không gian xác suất chuẩn và $\mathcal{Y} \subseteq \mathcal{B}$ là một σ-đại số. Xét một họ các độ đo xác suất $\mu_x$ trên $\mathcal{B}$, một độ đo cho mỗi $x \in X$. Đó là một họ **các độ đo có điều kiện của một σ-đại số** $\mathcal{Y}$ nếu với mỗi hàm đo được bị chặn $f$, hàm $x \mapsto \int f \, d\mu_x$ đo được theo $\mathcal{Y}$, và
$$ \int f \, d\mu_x = \mathbb{E}[f \mid \mathcal{Y}](x) \qquad \text{với hầu mọi } x . $$ {#eq:edc-conditional}
:::

Tập có độ đo không của @eq:edc-conditional có thể phụ thuộc vào $f$. Với các biến thực, P3 có các độ đo như vậy (@thm:cexp-regular-exists) và có công thức cho tích phân, tức là [[disintegration-of-measure|phép phân rã độ đo]].

::: theorem thm:edc-disintegration (Độ đo có điều kiện)
Cho $(X, \mathcal{B}, \mu)$ là một không gian xác suất chuẩn và $\mathcal{Y} \subseteq \mathcal{B}$ là một σ-đại số.

1. Các độ đo có điều kiện $\mu_x$ của $\mathcal{Y}$ tồn tại. Nếu $\mu'_x$ cũng là các độ đo có điều kiện của $\mathcal{Y}$, thì $\mu'_x = \mu_x$ với hầu mọi $x$.
2. Nếu $f$ khả tích đối với $\mu$, thì $f$ khả tích đối với $\mu_x$ với hầu mọi $x$, và @eq:edc-conditional đúng. Nói riêng $\int f \, d\mu = \int \big( \int f \, d\mu_x \big) d\mu(x)$.
3. Cho $\pi$ là một ánh xạ nhân tử tới một hệ trên một không gian chuẩn, và cho $\mathcal{Y} = \pi^{-1}\mathcal{C}$. Khi đó có các độ đo xác suất $\mu_y$ với $y \in Y$ sao cho $\mu_x = \mu_{\pi(x)}$ với hầu mọi $x$, và $\mu_y(\pi^{-1}\{y\}) = 1$ với $\nu$-hầu mọi $y$. Với mỗi $A \in \mathcal{B}$ hàm $y \mapsto \mu_y(A)$ đo được.
4. Cho $T$ khả nghịch và $\mathcal{Y}$ bất biến. Khi đó $T_* \mu_x = \mu_{Tx}$ với hầu mọi $x$. Với các độ đo của phần 3 và một nhân tử khả nghịch, điều này nói rằng $T_* \mu_y = \mu_{Sy}$ với $\nu$-hầu mọi $y$.
:::

Với đếm được hàm $f$, ta chỉ cần một tập có độ đo không. Ở ngoài tập đó các số $\mathbb{E}[f \mid \mathcal{Y}](x)$ xác định một phiếm hàm dương, và định lý Riesz cho độ đo.

::: proof
*Sự tồn tại.* Cho $X$ là một tập con Borel của không gian mêtric compact $K$. Không gian $C(K)$ của các hàm thực liên tục là khả li (@cor:sw-separable). Vậy có một tập con đếm được trù mật $D$ chứa $1$ và là một không gian vectơ trên $\mathbb{Q}$. Với $f \in D$ ta chọn một phiên bản đo được theo $\mathcal{Y}$ của $\mathbb{E}[f \mid \mathcal{Y}]$, trong đó $f$ được thu hẹp lên $X$, và gọi các giá trị của nó là $L_x(f)$. Theo @thm:cexp-properties có một tập có độ đo không $N \in \mathcal{Y}$ sao cho với $x \notin N$
$$ L_x(1) = 1 , \qquad L_x(pf + qg) = p L_x(f) + q L_x(g) , \qquad \lvert L_x(f) \rvert \le \max_K \lvert f \rvert $$ {#eq:edc-functional}
với mọi $f, g \in D$ và $p, q \in \mathbb{Q}$, vì ở đây chỉ có đếm được điều kiện. Với $x \notin N$ ánh xạ $L_x$ liên tục đều trên $D$. Vậy nó mở rộng thành một phiếm hàm tuyến tính trên $C(K)$ với cùng cận đó. Phiếm hàm này dương: nếu $0 \le f \le 2c$, thì $\lvert f - c \rvert \le c$, nên $\lvert L_x(f) - c \rvert \le c$ và $L_x(f) \ge 0$. Theo @thm:rmk-riesz có một độ đo $\mu_x$ trên $K$ với $L_x(f) = \int f \, d\mu_x$, và $\mu_x(K) = L_x(1) = 1$. Với $x \in N$ đặt $\mu_x = \mu$.

*Các hàm bị chặn.* Cho $\mathcal{H}$ là lớp các hàm Borel bị chặn $f$ trên $K$ mà $x \mapsto \int f \, d\mu_x$ đo được theo $\mathcal{Y}$ và bằng $\mathbb{E}[f \mid \mathcal{Y}]$ hầu khắp nơi. Lớp này chứa $D$, và nó đóng với các tổ hợp tuyến tính. Nếu các $f_n \in \mathcal{H}$ bị chặn đều và hội tụ tại mỗi điểm tới $f$, thì $f \in \mathcal{H}$ theo định lý hội tụ bị trội (@prop:cexp-convergence). Vậy $\mathcal{H}$ chứa $C(K)$. Nó cũng chứa $1_F$ với $F$ đóng, vì $1_F = \lim_n \max(0, 1 - n \, d(\cdot, F))$. Các tập đóng tạo thành một π-hệ sinh ra các tập Borel, và các tập $B$ với $1_B \in \mathcal{H}$ tạo thành một hệ Dynkin. Vậy $\mathcal{H}$ chứa mọi hàm chỉ thị (@thm:salg-pi-lambda), và do đó chứa mọi hàm Borel bị chặn. Với $f = 1_{K \setminus X}$ ta được $\mu_x(K \setminus X) = 0$ với hầu mọi $x$. Với các $x$ còn lại ta lại đặt $\mu_x = \mu$. Vậy các $\mu_x$ là các độ đo trên $X$.

*Tính duy nhất.* Với hầu mọi $x$ ta có $\int f \, d\mu'_x = \int f \, d\mu_x$ với mọi $f \in D$. Theo tính trù mật điều này đúng với mọi $f \in C(K)$, nên $\mu'_x = \mu_x$ theo tính duy nhất trong @thm:rmk-riesz.

*Phần 2.* Với $f \ge 0$ đặt $f_n = \min(f, n)$. Khi đó $\int f_n \, d\mu_x$ tăng tới $\int f \, d\mu_x$, và $\mathbb{E}[f_n \mid \mathcal{Y}]$ tăng tới $\mathbb{E}[f \mid \mathcal{Y}]$, và hàm này hữu hạn hầu khắp nơi. Vậy @eq:edc-conditional đúng với $f$, và theo tính tuyến tính nó đúng với mỗi hàm khả tích. Lấy tích phân theo $x$.

*Phần 3.* Với $f \in D$, phiên bản $L_x(f)$ là một hàm của $\pi(x)$ theo @thm:pspace-doob-dynkin, tức là có dạng $\varphi_f(\pi(x))$ với một hàm đo được $\varphi_f$ trên $Y$. Bây giờ hãy lặp lại cách xây dựng với $\varphi_f(y)$ thay cho $L_x(f)$. Cách này cho các độ đo $\mu_y$ sao cho $\mu_y(A)$ đo được theo $y$, và các độ đo $\mu_{\pi(x)}$ là các độ đo có điều kiện của $\mathcal{Y}$. Theo phần 1 chúng bằng $\mu_x$ hầu khắp nơi. Khẳng định về các thớ suy ra từ @lem:edc-constant ở dưới như sau. Không gian $Y$ là một tập con của một không gian mêtric compact, nên có đếm được hàm liên tục $h_1, h_2, \dots$ trên $Y$ tách các điểm của nó. Mỗi $h_k \circ \pi$ đo được theo $\mathcal{Y}$. Vậy với hầu mọi $x$ phương trình $h_k(\pi(z)) = h_k(\pi(x))$ đúng với mọi $k$ và với $\mu_x$-hầu mọi $z$, tức là $\pi(z) = \pi(x)$. Tập các $y$ với $\mu_y(\pi^{-1}\{y\}) = 1$ đo được, và $\nu = \pi_*\mu$. Vậy tập này có độ đo $1$.

*Phần 4.* Cho $f \in D$. Theo @prop:edc-equivariance và @eq:edc-conditional, với hầu mọi $x$
$$ \int f \, d(T_* \mu_x) = \int f \circ T \, d\mu_x = \mathbb{E}[f \circ T \mid \mathcal{Y}](x) = \mathbb{E}[f \mid \mathcal{Y}](Tx) = \int f \, d\mu_{Tx} . $$ {#eq:edc-move}
Vì $D$ đếm được, ta chỉ cần một tập có độ đo không cho mọi $f \in D$. Vậy $T_* \mu_x = \mu_{Tx}$ với hầu mọi $x$.
:::

::: lemma lem:edc-constant (Các hàm của $\mathcal{Y}$ là hằng trên các phần)
Cho $\mu_x$ là các độ đo có điều kiện của $\mathcal{Y}$ trên một không gian chuẩn.

1. Nếu $N$ là một tập có độ đo không đối với $\mu$, thì $\mu_x(N) = 0$ với hầu mọi $x$.
2. Cho $g$ hầu khắp nơi bằng một hàm đo được theo $\mathcal{Y}$. Khi đó với hầu mọi $x$ ta có $g(z) = g(x)$ với $\mu_x$-hầu mọi $z$.
3. Với hầu mọi $x$ ta có $\mu_z = \mu_x$ với $\mu_x$-hầu mọi $z$.
:::

::: proof
Phần 1 là @eq:edc-conditional với $f = 1_N$. Trong phần 2 ta có thể giả sử $g$ là hàm thực, bị chặn và đo được theo $\mathcal{Y}$, nhờ phần 1 và vì ta có thể thay $g$ bởi $\arctan g$. Khi đó $\mathbb{E}[g \mid \mathcal{Y}] = g$ và $\mathbb{E}[g^2 \mid \mathcal{Y}] = g^2$. Vậy $\int ( g(z) - g(x) )^2 \, d\mu_x(z) = g(x)^2 - 2 g(x)^2 + g(x)^2 = 0$ với hầu mọi $x$. Trong phần 3 hãy dùng phần 2 cho các hàm $x \mapsto \int f \, d\mu_x$ với $f \in D$.
:::

Chứng minh này chỉ dùng phần 1 và phần 2 của định lý.

::: example ex:edc-density (Một mật độ trên hình vuông)
Cho $\mu$ có mật độ $x + y$ trên hình vuông đơn vị, và cho $\mathcal{Y}$ là σ-đại số của tọa độ thứ nhất. Đường thẳng đứng tại $x$ nhận mật độ $\int_0^1 (x + t) \, dt = x + \frac12$. Với $f$ bị chặn và $A = C \times [0, 1]$, định lý Fubini cho
$$ \int_A f \, d\mu = \int_C \Big( \int_0^1 f(x, t) \, \frac{x + t}{x + \frac12} \, dt \Big) \big( x + \tfrac12 \big) \, dx . $$
Vậy $\mu_x$ là độ đo trên đường thẳng đứng tại $x$ với mật độ $\frac{x + t}{x + 1/2}$. @fig:edc-fibers cho thấy năm độ đo trong số đó. Trung bình của $y$ trên đường này là $\frac{3x + 2}{6x + 3}$. Nó giảm từ $\frac23$ tại $x = 0$ xuống $\frac59$ tại $x = 1$.
:::

::: figure fig:edc-fibers {fig=n16-edc-fibers width=0.95 panels=2}
Trái: độ đo với mật độ $x + y$ trên hình vuông, thể hiện bằng độ đậm, và năm đường thẳng đứng. Phải: các mật độ của các độ đo có điều kiện trên năm đường này. Mỗi mật độ có tích phân $1$.
:::

Với ánh xạ của @sec:edc-opening và $\mathcal{Y} = \mathcal{I}$, các độ đo có điều kiện là $\delta_x \times m$, theo @eq:edc-circles. Chương 11 so sánh các hàm trên một thớ, theo chuẩn của $L^2(\mu_x)$. Phần 4 của định lý chuyển chuẩn này dọc theo quỹ đạo:
$$ \int \lvert f \circ T \rvert^2 \, d\mu_x = \int \lvert f \rvert^2 \, d\mu_{Tx} \qquad \text{với hầu mọi } x . $$ {#eq:edc-fiber-norm}

::: pitfall pit:edc-atoms (Tập mọi $x$ có cùng các câu trả lời)
Với $\mathcal{Y} = \pi^{-1}\mathcal{C}$ độ đo $\mu_x$ nằm trên thớ của $x$. Với một $\mathcal{Y}$ tổng quát, nó không nhất thiết nằm trên giao của tất cả các tập của $\mathcal{Y}$ chứa $x$. Cho $T$ là một phép quay vô tỉ và $\mathcal{Y} = \mathcal{I}$. Quỹ đạo hai phía của $x$ là một tập của $\mathcal{I}$ và có độ đo $0$. Nhưng hệ này ergodic, nên $\mu_x = m$ với hầu mọi $x$.
:::

::: check chk:edc-disintegration
1. Cho $\mu$ là một độ đo xác suất trên $[0, 1)$ và $\mathcal{Y} = \{\emptyset, [0, 1)\}$. Độ đo $\mu_x$ là gì? Nó là gì với $\mathcal{Y} = \mathcal{B}$?
2. Trong chứng minh, tập $D$ là đếm được. Chứng minh hỏng ở đâu nếu $D = C(K)$?
3. Tính các độ đo có điều kiện của tọa độ thứ nhất cho độ đo với mật độ $4xy$ trên hình vuông đơn vị. Kết quả nói gì về $x$ và $y$?
:::
