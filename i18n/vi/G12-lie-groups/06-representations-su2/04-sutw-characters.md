---
title: "Các đặc trưng của SU(2)"
source: content/G12-lie-groups/06-representations-su2/04-sutw-characters.md
source_hash: "fe94655e"
translator: agent
reviewed_by: ""
---

Theo @eq:sutw-torus-action, đặc trưng $\chi_m$ của $V_m$ trên ma trận đường chéo $d(t) = \operatorname{diag}(e^{it}, e^{-it})$ là một tổng cấp số nhân:
$$ \chi_m(d(t)) = \sum_{j=0}^m e^{i(m - 2j)t} = \frac{\sin((m + 1)t)}{\sin t} , $$ {#eq:sutw-character}
ở đó phân số cần $\sin t \ne 0$. Tại $t = 0$ giá trị là $m + 1$, và tại $t = \pi$ nó là $(-1)^m(m + 1)$. Ma trận $d(t)$ là phép xoay góc $\theta = 2t$ (@fig:sutw-characters). Vậy đặc trưng của $V_{2l}$ tại một phép xoay góc $\theta$ là
$$ \chi_{2l} = \frac{\sin\big( (2l + 1)\theta/2 \big)}{\sin(\theta/2)} = 1 + 2\cos\theta + 2\cos 2\theta + \dots + 2\cos l\theta . $$ {#eq:sutw-character-so3}

::: figure fig:sutw-characters {fig=g12-sutw-characters width=0.95}
Các đặc trưng $\chi_0, \dots, \chi_5$ trên $d(t)$ với $0 \le t \le \pi$. Tại $t = 0$ giá trị là số chiều $m + 1$, và $\chi_m$ có $m$ không điểm.
:::

::: example ex:sutw-dimension-seven (Phép xoay góc $90^\circ$)
Trên không gian $V_6$ có số chiều $7$, phép xoay góc $\theta = 90^\circ$ có $t = 45^\circ$. Đặc trưng của nó là $1 + 2 \cdot 0 + 2 \cdot (-1) + 2 \cdot 0 = -1$.
:::

## Tích phân của một hàm lớp

::: theorem thm:sutw-integration (Tích phân các hàm lớp) {lean="none: chứng minh cần độ đo Haar của SU(2) trong tọa độ, mà thư viện này chưa phát biểu"}
Mỗi phần tử của $SU(2)$ liên hợp với $d(t)$ với đúng một $t \in [0, \pi]$. Cho $F$ là một hàm lớp liên tục trên $SU(2)$, và cho $f(t) = F(d(t))$. Khi đó
$$ \int_{SU(2)} F(g) \, dg = \frac2\pi \int_0^\pi f(t)\sin^2 t \, dt . $$ {#eq:sutw-integration}
:::

::: proof
Với tư cách một quaternion đơn vị, một phần tử của $SU(2)$ là $q = \cos t + \sin t\,\mathbf{n}$ với $t \in [0, \pi]$ và một vectơ đơn vị $\mathbf{n}$. Phép liên hợp bởi $SU(2)$ cho mọi phép quay của $\mathbf{n}$, nên $q$ liên hợp với $\cos t + \sin t\,i$, và đây là $d(t)$. Vết của $d(t)$ là $2\cos t$. Vậy các $t \in [0, \pi]$ khác nhau cho các phần tử không liên hợp với nhau.

Độ đo Haar là $\sigma/(2\pi^2)$ với độ đo mặt $\sigma$ của $S^3$ (@ex:lhaa-three-groups). Các điểm có tham số $t$ tạo thành một mặt cầu có bán kính $\sin t$ và diện tích $4\pi\sin^2 t$. Vậy đối với $dg$, tham số $t$ có mật độ $4\pi\sin^2 t/(2\pi^2) = \frac2\pi\sin^2 t$ trên $[0, \pi]$ (@ex:lhaa-angle). Vì $F(g) = f(t)$ chỉ phụ thuộc vào $t$, điều này cho @eq:sutw-integration.
:::

Với một hàm lớp trên $SO(3)$, các tham số $t = \theta/2$ và $t = \pi - \theta/2$ cho cùng một góc $\theta$. Vậy @eq:sutw-integration trở thành mật độ $(1 - \cos\theta)/\pi$ của @eq:lhaa-angle.

## Trực chuẩn và đầy đủ

::: theorem thm:sutw-complete (Các đặc trưng của $SU(2)$) {lean="none: phát biểu dùng các đặc trưng của các biểu diễn V_m, mà thư viện này chưa định nghĩa"}
1. $\displaystyle\int_{SU(2)} \chi_m\chi_n \, dg = 1$ nếu $m = n$, và nó bằng $0$ nếu $m \ne n$.
2. Cho $F$ là một hàm lớp liên tục trên $SU(2)$ với $\displaystyle\int_{SU(2)} F\chi_m \, dg = 0$ với mọi $m \ge 0$. Khi đó $F = 0$.
:::

::: proof
Theo @eq:sutw-character và @eq:sutw-integration
$$ \int_{SU(2)} F\chi_m \, dg = \frac2\pi \int_0^\pi f(t)\sin t \, \sin((m + 1)t) \, dt . $$ {#eq:sutw-sine-coefficient}
Với $F = \chi_n$, đây là $\frac2\pi\int_0^\pi \sin((n + 1)t)\sin((m + 1)t) \, dt$, bằng $1$ khi $m = n$ và bằng $0$ trong trường hợp khác. Đây là phần 1.

Với phần 2, đặt $f(t) = F(d(t))$ với mọi $t$ thực. Nó liên tục với chu kỳ $2\pi$. Các ma trận $d(t)$ và $d(-t)$ liên hợp với nhau bởi $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, nên $f$ chẵn. Khi đó $h(t) = f(t)\sin t$ lẻ, và tích phân của tích của nó với $\cos kt$ trên một chu kỳ bằng $0$ với mọi $k \ge 0$. Tích phân tương ứng với $\sin kt$ bằng hai lần tích phân trên $[0, \pi]$. Theo @eq:sutw-sine-coefficient, nó bằng $0$ với mọi $k \ge 1$. Vậy $\int_{-\pi}^\pi h\,q \, dt = 0$ với mỗi đa thức lượng giác $q$. Theo @cor:sw-trigonometric, có các $q$ như vậy hội tụ đều đến $\bar h$. Do đó $\int_{-\pi}^\pi |h|^2 dt = 0$ và $h = 0$. Vậy $f(t) = 0$ nếu $\sin t \ne 0$, và theo tính liên tục thì tại mọi nơi. Mỗi phần tử liên hợp với một $d(t)$, nên $F = 0$.
:::

::: corollary cor:sutw-multiplicity (Đặc trưng xác định biểu diễn) {lean="none: phát biểu dùng các đặc trưng của các biểu diễn V_m, mà thư viện này chưa định nghĩa"}
Cho $V \cong \bigoplus_m a_mV_m$ là một biểu diễn của $SU(2)$ có số chiều hữu hạn. Khi đó
$$ a_m = \int_{SU(2)} \chi_V\chi_m \, dg , \qquad \int_{SU(2)} |\chi_V|^2 dg = \sum_m a_m^2 . $$ {#eq:sutw-multiplicity}
Vậy hai biểu diễn có cùng đặc trưng thì đẳng cấu, và $V$ bất khả quy đúng khi tích phân thứ hai bằng $1$.
:::

::: proof
$\chi_V = \sum_m a_m\chi_m$, và các $\chi_m$ là thực và trực chuẩn.
:::

Ta không cần tích phân nào để tìm $a_m$. Viết $\chi_V(d(t)) = \sum_k n_ke^{ikt}$, ở đó $n_k$ là số vectơ trọng độc lập có trọng $k$. Trong $V_m$, mỗi trọng trong số $m, m - 2, \dots, -m$ xuất hiện một lần, nên $n_m = a_m + a_{m+2} + \dots$ với $m \ge 0$, và
$$ a_m = n_m - n_{m+2} . $$ {#eq:sutw-count}
Đây là @eq:sltw-multiplicity trong ngôn ngữ của các nhóm.

::: example ex:sutw-forms (Dạng toàn phương và dạng bậc ba)
Không gian các dạng toàn phương trên $\mathbb{R}^3$ với hệ số phức là $\operatorname{Sym}^2 V_2$, vì $V_2$ là không gian các hàm tuyến tính. Các tích của hai vectơ trọng có trọng $2, 0, -2$ có các trọng $4, 2, 0, 0, -2, -4$. Vậy không gian đó là $V_4 \oplus V_0$, với $6 = 5 + 1$ như trong @prop:sutw-five. Với các dạng bậc ba, các trọng $6, 4, 2, 0$ xuất hiện $1, 1, 2, 2$ lần. Vậy không gian đó là $V_6 \oplus V_2$, và $10 = 7 + 3$.
:::

::: check chk:sutw-characters
1. Tính $\chi_4$ tại các phép xoay góc $90^\circ$, $120^\circ$ và $180^\circ$.
2. Một biểu diễn của $SU(2)$ có đặc trưng $4\cos^2 t$ trên $d(t)$. Nó là biểu diễn nào?
3. Hàm $F(g) = \operatorname{tr}(g^3)$ có phải là đặc trưng của một biểu diễn của $SU(2)$ không?
:::
