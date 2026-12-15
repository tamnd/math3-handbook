---
title: Định lý Rolle
source: content/N1-calculus/08-mean-value/02-mvt-rolle.md
source_hash: "38e1567f"
translator: agent
reviewed_by: ""
---

Một hàm khả vi bắt đầu và kết thúc ở cùng một độ cao thì phải đổi chiều ở đâu đó, và tại chỗ đổi chiều, tiếp tuyến của nó nằm ngang. Đó là định lý Rolle. Chứng minh của định lý ghép hai kết quả: định lý giá trị lớn nhất nhỏ nhất cho một điểm mà tại đó hàm đổi chiều, và quy tắc Fermat cho tiếp tuyến nằm ngang tại điểm đó.

::: theorem thm:rolle (Định lý Rolle)
Cho $f$ liên tục trên $[a, b]$ và khả vi trên $(a, b)$, với $a < b$ và $f(a) = f(b)$. Khi đó có một $c \in (a, b)$ sao cho $f'(c) = 0$.
:::

::: proof
Theo @thm:extreme-value, $f$ có giá trị lớn nhất $M$ và giá trị nhỏ nhất $m$ trên $[a, b]$. Nếu $M = m$ thì $f$ là hàm hằng, và $f'(c) = 0$ với mọi $c \in (a, b)$. Nếu $M > m$ thì $M$ hoặc $m$ khác giá trị chung $f(a) = f(b)$. Giả sử $M$ khác, và gọi $c$ là điểm có $f(c) = M$. Khi đó $c$ không phải $a$ hay $b$, nên $c \in (a, b)$. Giá trị lớn nhất tại $c$ là một cực đại địa phương, và $f$ khả vi tại $c$. Theo @thm:fermat-extremum, $f'(c) = 0$. Trường hợp của $m$ được chứng minh tương tự.
:::

::: lean thm:rolle
:::

Trong @fig:mvt-rolle, định lý cho hai điểm.

::: figure fig:mvt-rolle {fig=n1-rolle width=0.8}
Đồ thị của $f(x) = 1 + \tfrac15 x(x - 2.6)(x - 4)$ trên $[0, 4]$, với $f(0) = f(4) = 1$. Định lý Rolle cho ít nhất một điểm có tiếp tuyến nằm ngang. Hàm này có hai điểm như vậy, một cực đại địa phương gần $1.03$ và một cực tiểu địa phương gần $3.37$, được đánh dấu cùng với tiếp tuyến của chúng bằng màu.
:::

Định lý cần đủ mọi giả thiết của nó. Trên $[-1, 1]$, hàm $|x|$ có giá trị bằng nhau ở hai đầu, nhưng đạo hàm của nó bằng $-1$ hoặc $1$ và không bao giờ bằng 0; hàm này không khả vi tại 0. Trên $[0, 1]$, hàm với $f(x) = x$ khi $x < 1$ và $f(1) = 0$ khả vi trên $(0, 1)$ với $f' = 1$; hàm này không liên tục tại 1. Định lý nói rằng có một điểm $c$, nhưng không nói điểm đó ở đâu. Trong @fig:mvt-rolle, hai điểm là nghiệm của một phương trình bậc hai, nhưng với phần lớn các hàm, chúng không có công thức.

Định lý Rolle giúp đếm nghiệm. Nếu $f(r) = f(s) = 0$ với $r < s$, thì $f'$ có một nghiệm nằm giữa $r$ và $s$. Vậy giữa hai nghiệm của $f$ có một nghiệm của $f'$, và nếu $f'$ không có nghiệm trên một khoảng thì $f$ có nhiều nhất một nghiệm trên khoảng đó.

::: example ex:mvt-one-root (Đúng một nghiệm)
Phương trình $x^5 + x - 1 = 0$ có đúng một nghiệm thực. Đặt $f(x) = x^5 + x - 1$. Khi đó $f(0) = -1 < 0 < 1 = f(1)$, nên theo @thm:intermediate-value, $f$ có một nghiệm trong $(0, 1)$. Nếu $f$ có hai nghiệm $r < s$, thì định lý Rolle cho một $c$ với $f'(c) = 0$. Nhưng $f'(x) = 5x^4 + 1 \ge 1$ với mọi $x$. Vậy nghiệm là duy nhất.
:::

Rolle tìm ra định lý của mình trong đúng bối cảnh này, như một công cụ cho nghiệm của phương trình đa thức; phần ghi chú nói thêm về điều này. @exr:mvt-poly-roots dùng định lý để chứng minh rằng một đa thức bậc $n$ có nhiều nhất $n$ nghiệm thực.

::: pitfall pit:mvt-rolle-converse
Định lý Rolle không nói rằng $f(a) = f(b)$ khi $f'(c) = 0$ với một $c$ nào đó. Hàm $x^3 - 3x$ trên $[0, 2]$ có $f'(1) = 0$, nhưng $f(0) = 0$ và $f(2) = 2$. Định lý chỉ đi từ các giá trị bằng nhau đến một tiếp tuyến nằm ngang.
:::

::: check chk:mvt-rolle
1. Kiểm tra các giả thiết của định lý Rolle cho $x^2 - 2x$ trên $[0, 2]$, và tìm mọi điểm $c$ mà định lý cho.
2. Chứng minh rằng $x^3 + 2x + 1 = 0$ có đúng một nghiệm thực.
3. Cho $f(x) = 1 - x^{2/3}$ trên $[-1, 1]$. Khi đó $f(-1) = f(1) = 0$. Có điểm $c$ nào với $f'(c) = 0$ không? Giả thiết nào của định lý Rolle không thỏa mãn?
:::
