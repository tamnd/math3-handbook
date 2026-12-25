---
title: "Không phải hàm Lipschitz nào cũng tập trung"
source: content/P8-high-dimensional-probability/04-convex-distance/01-tcd-opening.md
source_hash: "a744d2cd"
translator: agent
reviewed_by: ""
---

Trong không gian Gauss, mọi hàm $1$-Lipschitz đều có các dao động bị chặn, trong mọi số chiều (@thm:cms-gauss). Điều này có đúng với các đỉnh của hình lập phương không?

Cho $X$ có phân phối đều trên $\{0, 1\}^n$ với $n$ chẵn, và gọi $A$ là tập các điểm có không quá $\frac n2$ tọa độ bằng $1$. Khi đó $\mathbb{P}(A) \ge \frac12$, do tính đối xứng. Trên hình lập phương này $\lvert x - y \rvert = \sqrt{d_H(x, y)}$, vì mỗi tọa độ khác nhau cộng thêm $1$ vào $\lvert x - y \rvert^2$. Một điểm có $\frac n2 + k$ tọa độ bằng $1$ khác mỗi điểm của $A$ ở ít nhất $k$ tọa độ, và khác một điểm nào đó của $A$ ở đúng $k$ tọa độ. Vậy khoảng cách Euclid từ điểm này đến $A$ là $\sqrt k$.

Lấy $n = 10^4$ và $k = \sqrt n = 100$. Các điểm có ít nhất $5100$ tọa độ bằng $1$ cách $A$ ít nhất là $10$, và $\mathbb{P}(X \text{ có ít nhất } 5100 \text{ tọa độ bằng } 1) = 0.023$. Với mỗi $n$, các điểm có ít nhất $\frac n2 + \sqrt n$ tọa độ bằng $1$ cách $A$ ít nhất là $n^{1/4}$, và xác suất của tập các điểm này tiến tới $1 - \Phi(2) = 0.023$ (@thm:clt). Hàm $f(x) = d(x, A)$ là $1$-Lipschitz và có trung vị $0$. Các dao động của $f$ có cỡ $n^{1/4}$, và chúng không bị chặn.

Trên hình lập phương này không có hàm $1$-Lipschitz $f$ nào có các dao động với cỡ lớn hơn. Đặt $D = \{ f \le Mf \}$. Nếu $f(x) \ge Mf + t$ thì $\lvert x - y \rvert \ge t$ với mọi $y \in D$, nên $d_H(x, D) \ge t^2$. Theo @eq:cms-cube-sets, điều này khó xảy ra nếu $t^2$ lớn so với $\sqrt n$. Vậy @eq:cms-cube-sets cho cỡ đúng đối với các hàm Lipschitz tổng quát.

Tập $A$ có gì đặc biệt? Nó chỉ gồm các đỉnh, và thiếu mọi điểm nằm giữa các đỉnh đó. Gọi $K$ là tập mọi trung bình $\sum_j \lambda_j y_j$ của các điểm $y_j$ của $A$, với $\lambda_j \ge 0$ và $\sum_j \lambda_j = 1$. Đây là tập lồi nhỏ nhất chứa $A$. Cho $x$ có $m = \frac n2 + k$ tọa độ bằng $1$. Đổi $k$ trong số các tọa độ này thành $0$, rồi lấy trung bình theo cả $\binom mk$ cách chọn. Kết quả là một điểm $z$ của $K$, có giá trị $1 - \frac km$ ở chỗ của mỗi số $1$ của $x$, nên
$$ \lvert x - z \rvert = \sqrt{m \cdot \frac{k^2}{m^2}} = \frac{k}{\sqrt{n/2 + k}} . $$ {#eq:tcd-hull-distance}
Với $n = 10^4$ và $k = 100$, giá trị này là $1.40$. Với mọi $n$ và $k = \sqrt n$, nó nhỏ hơn $\sqrt2$. @fig:tcd-opening so sánh hai khoảng cách.

::: figure fig:tcd-opening {fig=p8-tcd-opening width=1.0 panels=2}
Hình lập phương $\{0, 1\}^n$ với $n = 10^4$. Bên trái: phân phối của số tọa độ bằng $1$, trong đó phần từ $5100$ trở lên được tô màu và có xác suất $0.023$. Bên phải: khoảng cách từ một điểm đến tập $A$ (nét liền) và đến tập lồi nhỏ nhất $K$ chứa $A$ (nét đứt), theo số tọa độ bằng $1$ của điểm đó. Tại $5100$ tọa độ bằng $1$ (đường mảnh, các chấm), hai khoảng cách này là $10$ và $1.40$.
:::

Khoảng cách từ $x$ đến $K$ ít nhất là $t > 0$ chỉ khi $k \ge t \sqrt{n/2}$. Xác suất của điều này không vượt quá $e^{-t^2}$ (@thm:hoeffding), trong mọi số chiều. Vậy chưa đến $1$ phần trăm số điểm cách tập lồi $K$ một khoảng lớn hơn $2.2$, mặc dù có những điểm của hình lập phương ở xa $A$. Điều này gợi ý rằng các tập lồi, và các hàm lồi, có sự tập trung không phụ thuộc vào số chiều.

::: check chk:tcd-opening
1. Với $n = 10^4$, khoảng cách Euclid lớn nhất từ một điểm của $\{0, 1\}^n$ đến tập $A$ là bao nhiêu, và khoảng cách từ chính điểm đó đến $K$ là bao nhiêu?
2. Hãy chứng tỏ không có điểm nào của $K$ gần $x$ hơn điểm $z$ của @eq:tcd-hull-distance.
:::
