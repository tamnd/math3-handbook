---
title: Hệ động lực
source: content/N10-dynamical-systems/01-orbits/01-orb-systems.md
source_hash: "2c7c990b"
translator: agent
reviewed_by: ""
---

Một hệ động lực là một quy tắc di chuyển các điểm của một không gian, được áp dụng lặp đi lặp lại. Quy tắc có thể tác động theo từng bước, như một ánh xạ, hoặc liên tục theo thời gian, như dòng của một phương trình vi phân. Mục này cố định các từ cho cả hai, và giới thiệu các ví dụ mà phần còn lại của cuốn sách sẽ quay lại.

## Ánh xạ và các lần lặp của nó

::: definition def:orb-dynamical-system (Hệ động lực rời rạc)
Một **hệ động lực rời rạc** là một ánh xạ liên tục $f \colon X \to X$ từ một không gian mêtric $X$ vào chính nó. Các lần lặp của nó là $f^0 = \mathrm{id}_X$ và $f^{n+1} = f \circ f^n$ với $n \ge 0$. Nếu $f$ là một phép đồng phôi, $f^{-n}$ là lần lặp thứ $n$ của $f^{-1}$.
:::

Các lần lặp là các phép lặp hàm của S17, và chúng thỏa mãn
$$ f^{m+n} = f^m \circ f^n \qquad (m, n \ge 0) , $$ {#eq:orb-iterates}
với mọi số nguyên $m$ và $n$ khi $f$ là một phép đồng phôi. Số $n$ đóng vai trò thời gian. Ta coi $x$ là trạng thái hiện tại và $f(x)$ là trạng thái một bước sau đó, nên $f^n(x)$ là trạng thái sau $n$ bước. Quy tắc không thay đổi theo thời gian, như với một phương trình ôtônôm của N4.

Một ánh xạ không cần liên tục để các định nghĩa của chương này có nghĩa, và ánh xạ nhân đôi dưới đây không liên tục khi xem như một ánh xạ của $[0, 1)$. Nó liên tục khi xem như một ánh xạ của đường tròn, và đường tròn là không gian đúng cho nó. Phần lớn cuốn sách làm việc với các ánh xạ thuộc lớp $C^1$ hoặc $C^2$ của một khoảng, của đường tròn, của mặt phẳng hoặc của $\mathbb{R}^n$.

## Các ví dụ của cuốn sách

Năm ánh xạ quay lại trong mọi phần của cuốn sách.

**Phép quay đường tròn** một góc $\alpha$ là $R_\alpha(x) = x + \alpha \bmod 1$, một ánh xạ của đường tròn $\mathbb{R}/\mathbb{Z}$, tức là khoảng $[0, 1)$ với hai đầu được nối lại. Mọi phép quay đều là một phép đồng phôi, và $R_\alpha^n = R_{n\alpha}$. @sec:orb-circle chỉ ra rằng các quỹ đạo của nó hành xử theo hai cách khác nhau, tùy theo $\alpha$ hữu tỉ hay không.

**Ánh xạ nhân đôi** là $D(x) = 2x \bmod 1$ trên $[0, 1)$, hoặc trên đường tròn. Trong hệ nhị phân, $D$ xóa chữ số đầu tiên sau dấu phẩy:
$$ D(0.b_1 b_2 b_3 \ldots) = 0.b_2 b_3 b_4 \ldots . $$ {#eq:orb-doubling-binary}
Vậy quỹ đạo của $x$ đọc từng chữ số nhị phân của $x$ một. Hai điểm trùng nhau ở $40$ chữ số đầu tiên thì cách nhau không quá $2^{-40}$, và sau $40$ bước chúng có thể ở bất cứ đâu. Đây là sự phụ thuộc nhạy cảm của N4, ở dạng đơn giản nhất.

**Ánh xạ lều** là $T(x) = 1 - |2x - 1|$ trên $[0, 1]$, tức là $T(x) = 2x$ với $x \le \frac12$ và $T(x) = 2 - 2x$ với $x \ge \frac12$. Đồ thị của nó là một cái lều cao $1$. Giống $D$, nó kéo giãn theo hệ số $2$ và phủ $[0, 1]$ hai lần. Khác $D$, nó gấp lại thay vì cắt, nên nó liên tục trên khoảng.

Ánh xạ logistic là $f_\mu(x) = \mu x (1 - x)$ trên $[0, 1]$, với một tham số $0 < \mu \le 4$. Nó là dạng rời rạc của phương trình logistic của N1: một quần thể có kích thước $x_n$, tính theo tỉ lệ của kích thước lớn nhất có thể của nó, có $x_{n+1} = \mu x_n (1 - x_n)$ ở thế hệ sau. Các quần thể nhỏ tăng theo hệ số $\mu$, và sự chật chội làm chậm sự tăng trưởng. @fig:orb-opening cho thấy ba quỹ đạo. Chương 7 nói về cả họ ánh xạ này.

Phương pháp Newton tìm nghiệm của một hàm $g$ là ánh xạ
$$ N(x) = x - \frac{g(x)}{g'(x)} . $$ {#eq:orb-newton}
N1 nghiên cứu nó gần một nghiệm đơn, nơi nó hội tụ nhanh. Khi xem như một hệ động lực, nó có thể làm được nhiều hơn thế, và với $g(x) = x^2 + 1$, hàm không có nghiệm thực, nó là hỗn loạn (@sec:orb-conjugacy).

::: example ex:orb-logistic-fixed
Các điểm bất động của $f_\mu$ là nghiệm của $\mu x (1 - x) = x$, nên chúng là $0$ và $p_\mu = 1 - 1/\mu$, điểm này nằm trong $(0, 1)$ với $\mu > 1$. Với $\mu = 2.8$ ta có $p_\mu = 9/14 = 0.642857$, và quỹ đạo của $0.2$ trong @fig:orb-opening dần tới nó. Với $\mu = 3.3$, quỹ đạo dần tới hai điểm mà $f_\mu$ hoán đổi, và với $\mu = 3.9$ nó không có quy luật nào.
:::

## Dòng và ánh xạ thời gian một của nó

Một dòng di chuyển các điểm một cách liên tục. Với một hệ ôtônôm $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ trên một tập mở $W \subseteq \mathbb{R}^n$, N4 định nghĩa dòng $\varphi_t(\boldsymbol{\xi})$, giá trị tại thời điểm $t$ của nghiệm bắt đầu tại $\boldsymbol{\xi}$ (@def:exu-flow). Nó thỏa mãn
$$ \varphi_0 = \mathrm{id} , \qquad \varphi_{t + s} = \varphi_t \circ \varphi_s , $$ {#eq:orb-flow-group}
ở những chỗ cả hai vế đều xác định. Khi mọi nghiệm tồn tại với mọi thời gian, mỗi $\varphi_t$ là một phép đồng phôi của $W$ với nghịch đảo $\varphi_{-t}$.

Một dòng cho ta các ánh xạ: với mỗi $\tau > 0$ cố định, ánh xạ $\varphi_\tau$ là một hệ động lực rời rạc, và theo @eq:orb-flow-group các lần lặp của nó là $\varphi_\tau^n = \varphi_{n\tau}$. Ánh xạ $\varphi_1$ là **ánh xạ thời gian một** của dòng. Nó lấy mẫu dòng tại các thời điểm nguyên, như một đèn chớp. Với con lắc $\theta'' = -\sin \theta$, ánh xạ thời gian một biến trạng thái $(\theta, \theta')$ thành trạng thái một đơn vị thời gian sau đó. Nó có cùng các điểm cân bằng như dòng, và mỗi quỹ đạo đóng của dòng là một đường cong bất biến của ánh xạ.

Không phải ánh xạ nào cũng là một ánh xạ thời gian một. Một dòng trên đường thẳng di chuyển mỗi điểm một cách đơn điệu, và hai nghiệm không thể vượt qua nhau. Vậy ánh xạ thời gian một của một dòng trên $\mathbb{R}$ là hàm tăng. Ánh xạ $x \mapsto -x/2$ là một phép đồng phôi của $\mathbb{R}$ và là hàm giảm, nên nó không là ánh xạ thời gian một của dòng nào. Các ánh xạ của khoảng không đơn ánh, như ánh xạ lều và ánh xạ logistic, còn xa dòng hơn nữa: một quỹ đạo của một dòng không bao giờ nhập vào một quỹ đạo khác. Đây là một lý do khiến các ánh xạ một chiều có thể hỗn loạn, trong khi các dòng cần ba chiều (N4, Chương 12).

| | thời gian rời rạc | thời gian liên tục |
| --- | --- | --- |
| quy tắc | một ánh xạ $f \colon X \to X$ | một trường vectơ $\mathbf{f}$ |
| trạng thái tại thời điểm $n$ hoặc $t$ | $f^n(x)$ | $\varphi_t(\boldsymbol{\xi})$ |
| một điểm nghỉ | $f(p) = p$ | $\mathbf{f}(\mathbf{p}) = \mathbf{0}$ |
| một chuyển động tuần hoàn | $f^n(x) = x$ | $\varphi_T(\boldsymbol{\xi}) = \boldsymbol{\xi}$ |
| mô hình tuyến tính | $x \mapsto A x$ | $\mathbf{x}' = A \mathbf{x}$ |
| ổn định khi | các trị riêng có môđun nhỏ hơn $1$ | các trị riêng có phần thực âm |

Bảng ghép cặp hai loại thời gian. Hai hàng cuối đến từ Chương 2, và chúng khớp nhau qua $e^{tA}$: ánh xạ thời gian một của $\mathbf{x}' = A\mathbf{x}$ là $\mathbf{x} \mapsto e^{A} \mathbf{x}$, có các trị riêng là $e^\lambda$ với $\lambda$ là các trị riêng của $A$, và $|e^\lambda| < 1$ khi và chỉ khi $\operatorname{Re} \lambda < 0$.

::: check chk:orb-systems
1. Tính $D^3(\frac15)$ và $T^3(\frac15)$.
2. Tìm các điểm bất động của $f_\mu$ với $\mu = 3.9$.
3. Vì sao $x \mapsto x^3$ là ánh xạ thời gian một của một dòng trên $\mathbb{R}$? Tìm trường vectơ. (Gợi ý: $\varphi_t(x) = x^{3^t}$ với $x > 0$.)
:::
