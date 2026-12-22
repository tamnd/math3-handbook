---
title: "Đáp án bài kiểm tra"
source: content/C8-classical-mechanics/99-back/01-c8-answers.md
source_hash: "b1fa1c5d"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là các đáp án cho @sec:c8-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của N4, G4, N2, A1 hay A2 dạy kỹ năng đó, và nhãn của kết quả chính của nó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Các điểm cân bằng là các không điểm của $(y, -\sin x)$, nên chúng là $(0, 0)$ và $(\pm\pi, 0)$. Thế năng là $V(x) = -\cos x$. Nó có một cực tiểu tại $x = 0$, nên gốc tọa độ là một tâm. Tại $x = \pm\pi$ phép tuyến tính hóa có ma trận với các hàng $(0, 1)$ và $(1, 0)$, với các trị riêng $\pm 1$, nên các điểm này là điểm yên ngựa. Năng lượng $E = y^2/2 - \cos x$ bằng $1$ tại các điểm yên ngựa, nên các quỹ đạo nối chúng nằm trên mức $E = 1$. Tại $x = 0$ chúng có tốc độ $|y| = 2$. (N4, các Mục 11.1 và 11.3, @cor:phpl-minimum.)
2. Đa thức đặc trưng là $x^2 + 1$, với các nghiệm $\pm i$. Vì vậy $x(t) = a\cos t + b\sin t$, và các giá trị ban đầu cho $x(t) = \cos t$. Chu kỳ là $2\pi$. Mọi nghiệm $a\cos t + b\sin t$ có chu kỳ $2\pi$, nên chu kỳ không phụ thuộc vào biên độ. (N4, Mục 2.6, @thm:lsys-order-n-basis.)
3. Ma trận có các hàng $(0, 1)$ và $(-1, -1)$, vết $-1$ và định thức $1$. Các trị riêng của nó là các nghiệm của $\lambda^2 + \lambda + 1$, tức là $(-1 \pm i\sqrt{3})/2$. Cả hai có phần thực $-1/2 < 0$, nên gốc tọa độ là một điểm tiêu ổn định, và nó ổn định tiệm cận. (N4, Mục 2.4, @thm:lsys-classification, và Mục 10.1, @def:lyap-asymptotic.)
4. Hệ là $x'' = -V'(x)$ với $V(x) = -x^2/2 + x^4/4$. Vì vậy $H = y^2/2 - x^2/2 + x^4/4$ là một tích phân đầu. Kiểm tra: $\nabla H \cdot (y, x - x^3) = (x^3 - x) y + y (x - x^3) = 0$. (N4, Mục 3.7, @def:exu-first-integral, và Mục 11.3, @thm:phpl-energy.)
5. Hệ là $x' = y$, $y' = -x$. Các nghiệm với các giá trị ban đầu $(1, 0)$ và $(0, 1)$ là $(\cos t, -\sin t)$ và $(\sin t, \cos t)$. Tại $t = 2\pi$ cả hai trở về điểm đầu của chúng, nên ma trận đơn đạo là ma trận đơn vị $I$, và vết của nó là $2$. (N4, Mục 5.6, @def:lvar-monodromy.)
6. Với $f(x) = x$ và $h = 0.1$, bốn hệ số góc là $s_1 = 1$, $s_2 = 1.05$, $s_3 = 1.0525$ và $s_4 = 1.10525$. Bước này cho $x_1 = 1 + \frac{0.1}{6}(s_1 + 2s_2 + 2s_3 + s_4) = 1.105170833$. Đây là $1 + h + h^2/2 + h^3/6 + h^4/24$, đa thức Taylor của $e^h$ có bậc 4. Vì $e^{0.1} = 1.105170918$, sai số khoảng $8.5 \times 10^{-8}$. (N4, Mục 1.7, @alg:foe-rk4.)
7. Cho $F = x^2 + y^2 - z^2$. Vi phân của nó $dF = 2(x, y, -z)$ chỉ bằng không tại gốc tọa độ, điểm không nằm trên $F = 1$. Vì vậy 1 là một giá trị chính quy, và $F = 1$ là một đa tạp con nhúng có số chiều 2, một hyperboloid một tầng. Tập $F = 0$ là một mặt nón kép. Gốc tọa độ là một điểm tới hạn trên đó, và mặt nón không phải là một đa tạp con nhúng với bất kỳ số chiều nào gần đỉnh của nó. (G4, Mục 3.5, @thm:sie-regular-level-set.)
8. $SO(3)$ là một đa tạp con nhúng của không gian các ma trận $3 \times 3$, và $T_I SO(3)$ là không gian các ma trận phản đối xứng, $B^{\mathsf{T}} = -B$. Một ma trận phản đối xứng $3 \times 3$ được xác định bởi ba phần tử của nó ở phía trên đường chéo, nên số chiều là $3$. (G4, Mục 3.5, @prop:sie-orthogonal-group.)
9. Trường này là trường tuyến tính $A\mathbf{x}$ với các hàng $(1, 1)$ và $(0, 1)$ của $A$. Vì $A = I + N$ với $N^2 = 0$, ta được $e^{tA} = e^t(I + tN)$. Vì vậy $\theta_t(x, y) = e^t (x + ty, \ y)$ với mọi $t$, và trường này đầy đủ. (G4, Mục 5.3, @def:vff-flow, và N4, Mục 2.2, @thm:lsys-exp-solution.)
10. Với một hàm $f$, $X(Yf) = x \, \partial_y (y f_x) = x f_x + xy f_{xy}$ và $Y(Xf) = y \, \partial_x (x f_y) = y f_y + xy f_{xy}$. Hiệu là $x f_x - y f_y$. Vì vậy $[X, Y] = x \, \partial/\partial x - y \, \partial/\partial y$. (G4, Mục 5.6, @def:vff-lie-bracket.)
11. $d(x \, dy) = dx \wedge dy$. (G4, Mục 8.4, @def:dfm-exterior-derivative.)
12. Với một vectơ $w$, $(i_X(dx \wedge dy))(w) = (dx \wedge dy)(\partial/\partial x, w) = dy(w)$. Vì vậy $i_X(dx \wedge dy) = dy$. (G4, Mục 8.1, @def:dfm-interior-product.)
13. Gradient là $(3x^2 - 3, 2y)$, nên các điểm tới hạn là $(1, 0)$ và $(-1, 0)$. Ma trận Hesse là ma trận chéo với các phần tử $6x$ và $2$. Tại $(1, 0)$ nó xác định dương, nên $f$ có một cực tiểu địa phương ở đó, với giá trị $-2$. Tại $(-1, 0)$ các phần tử của nó là $-6$ và $2$, nên điểm này là một điểm yên ngựa, với giá trị $2$. (N2, Mục 7.3, @thm:second-derivative-test-rn.)
14. Đa thức đặc trưng là $(2 - \lambda)^2 - 1$, với các nghiệm $1$ và $3$. Các vectơ riêng là $(1, 1)$ ứng với $1$ và $(1, -1)$ ứng với $3$. Chúng trực giao, như định lý phổ nói. (A1, Mục 12.2, @thm:spectral-real.)
15. Dạng này là $B(x, y) = x^{\mathsf{T}} M y$, trong đó $M$ có các phần tử $1$ phía trên đường chéo ở các vị trí $(1, 2)$, $(2, 3)$ và $(3, 4)$, và $-1$ ở các vị trí đối xứng qua đường chéo. Vì $M^{\mathsf{T}} = -M$, ta được $B(x, x) = 0$, nên $B$ là thay phiên. Định thức của nó là $1$, nên hạng là $4$ và $B$ không suy biến. Một cơ sở symplectic là $e_1 = u_1$, $f_1 = u_2$, $e_2 = u_3 + u_1$, $f_2 = u_4$, trong cơ sở chính tắc $u_1, \dots, u_4$. (A2, Mục 10.6, @thm:form-symplectic-basis.)
