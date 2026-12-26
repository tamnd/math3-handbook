---
title: "Các nón ổn định là phẳng trong những số chiều thấp"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/04-scon-stable-cones.md
source_hash: "3cd39f81"
translator: agent
reviewed_by: ""
---

Bây giờ bất đẳng thức ổn định và đồng nhất thức Simons gặp nhau. Ta thử tính ổn định của một nón với $\varphi = \lvert A \rvert \rho$, trong đó $\rho$ là một hàm cắt mà ta sẽ chọn sau.

::: proposition prop:scon-cone-inequality (Tính ổn định với độ cong làm hàm thử) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Cho $M \subset \mathbb{R}^n \setminus \{0\}$ là một siêu mặt cực tiểu ổn định thỏa mãn $\lambda M = M$ với mọi $\lambda > 0$. Khi đó với mỗi hàm Lipschitz $\rho$ có giá compact trong $M$, ta có

$$ 2 \int_M \frac{\lvert A \rvert^2 \rho^2}{r^2} \le \int_M \lvert A \rvert^2 \, \lvert \nabla \rho \rvert^2 . $$ {#eq:scon-cone-inequality}
:::

::: proof
Hàm $\lvert A \rvert$ không nhất thiết khả vi ở nơi $A = 0$. Vì vậy ta lấy $h = \sqrt{\lvert A \rvert^2 + \delta}$ với $\delta > 0$, một hàm thuộc lớp $C^\infty$, và thử với $\varphi = h \rho$. Khi đó

$$ \lvert \nabla \varphi \rvert^2 = \lvert \nabla h \rvert^2 \rho^2 + \frac12 \nabla h^2 \cdot \nabla \rho^2 + h^2 \lvert \nabla \rho \rvert^2 . $$

Tích phân từng phần và @thm:scon-simons-identity, với $h^2 = \lvert A \rvert^2 + \delta$, cho

$$ \frac12 \int_M \nabla h^2 \cdot \nabla \rho^2 = - \frac12 \int_M \rho^2 \, \Delta \lvert A \rvert^2 = - \int_M \rho^2 \bigl( \lvert \nabla A \rvert^2 - \lvert A \rvert^4 \bigr) . $$

Ta đưa điều này vào $\int \lvert A \rvert^2 h^2 \rho^2 \le \int \lvert \nabla \varphi \rvert^2$. Vì $\lvert A \rvert^2 h^2 \ge \lvert A \rvert^4$, các hạng tử bậc bốn mất đi:

$$ \int_M \bigl( \lvert \nabla A \rvert^2 - \lvert \nabla h \rvert^2 \bigr) \rho^2 \le \int_M h^2 \lvert \nabla \rho \rvert^2 . $$ {#eq:scon-difference}

Bây giờ $\lvert \nabla h \rvert^2 = \frac{1}{4 h^2} \bigl\lvert \nabla \lvert A \rvert^2 \bigr\rvert^2$. Theo @lem:scon-cone-gradient, số này không quá $\frac{\lvert A \rvert^2}{h^2} \lvert \nabla A \rvert^2 - \frac{2 \lvert A \rvert^4}{h^2 r^2}$. Vì $\lvert A \rvert^2 \le h^2$, biểu thức trong ngoặc của @eq:scon-difference ít nhất bằng $\frac{2 \lvert A \rvert^4}{h^2 r^2}$. Cho $\delta \to 0$. Ở vế trái, $\frac{\lvert A \rvert^4}{h^2}$ tăng tới $\lvert A \rvert^2$, và ở vế phải, $h^2$ giảm tới $\lvert A \rvert^2$ trên giá compact của $\rho$.
:::

Độ cong ở hai vế là như nhau, nên chỉ có hàm $\rho$ mới quan trọng. Độ lớn tốt nhất của nó là một lũy thừa của $r$.

::: theorem thm:scon-stable-cones (Simons) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Cho $3 \le n \le 7$, cho $\Sigma$ là một siêu mặt compact khác rỗng, không có biên, của $S^{n-1}$, và đặt $M = \{ r \sigma : r > 0, \sigma \in \Sigma \}$. Nếu $M$ là một siêu mặt cực tiểu ổn định, thì $M = P \setminus \{0\}$ với một siêu phẳng $P$ đi qua $0$.
:::

::: proof
*Độ cong bằng không.* Ta có $\lvert A \rvert^2 = r^{-2} \alpha(\sigma)$ với một hàm liên tục $\alpha \ge 0$ trên $\Sigma$. Giả sử $\alpha_0 = \int_\Sigma \alpha > 0$. Cho $\psi \in C_c^1(\mathbb{R})$ và đặt

$$ \rho = r^{(5-n)/2} \, \psi(\log r) . $$

Với $s = \log r$, vế trái của @eq:scon-cone-inequality là $2 \alpha_0 \int \rho^2 r^{n-6} \, dr = 2 \alpha_0 \int \psi^2 \, ds$. Ở vế phải, $\rho' = r^{(3-n)/2} \bigl( \psi' + \frac{5-n}{2} \psi \bigr)$, và hạng tử hỗn hợp $\int \psi \psi' \, ds$ bằng $0$. Sau khi chia cho $\alpha_0$, ta được

$$ 2 \int_{\mathbb{R}} \psi^2 \, ds \le \int_{\mathbb{R}} \psi'^2 + \Bigl( \frac{n-5}{2} \Bigr)^2 \psi^2 \, ds . $$ {#eq:scon-one-variable}

Thay $\psi(s)$ bằng $\psi(s/L)$, chia cho $L$ và cho $L \to \infty$. Hạng tử chứa $\psi'$ tiến tới $0$, nên $2 \le \bigl( \frac{n-5}{2} \bigr)^2$. Đây là $(n - 5)^2 \ge 8$. Nhưng $\lvert n - 5 \rvert \le 2$ với $3 \le n \le 7$, một mâu thuẫn. Vậy $\alpha_0 = 0$ và $A = 0$ trên $M$.

*Nón là một siêu phẳng duy nhất.* Vì $A = 0$, pháp tuyến $\nu$ là hằng trên mỗi thành phần liên thông $M'$ của $M$, chẳng hạn $\nu = a$. Tia đi qua $x \in M'$ tiếp xúc với $M$ tại $x$, nên $x \cdot a = 0$. Do đó $M'$ nằm trong $P \setminus \{0\}$, trong đó $P$ là siêu phẳng $\{ x \cdot a = 0 \}$. Tập $M'$ là mở trong $P$, vì cả hai có số chiều $n - 1$. Nó đóng trong $\mathbb{R}^n \setminus \{0\}$, vì $\Sigma$ là compact. Tập $P \setminus \{0\}$ liên thông vì $\dim P = n - 1 \ge 2$. Vậy $M' = P \setminus \{0\}$. Hai siêu phẳng khác nhau đi qua $0$ trong $\mathbb{R}^n$ với $n \ge 3$ gặp nhau ít nhất theo một đường thẳng, nhưng các thành phần liên thông khác nhau thì rời nhau. Vậy chỉ có một thành phần liên thông.
:::

Chứng minh còn hiệu lực chừng nào $(n - 5)^2 < 8$, tức là với

$$ 2.17 = 5 - 2\sqrt2 < n < 5 + 2\sqrt2 = 7.83 . $$ {#eq:scon-range}

Đây cũng là số $5 + 2\sqrt2$ như trong phép thử cho các nón trên tích của các mặt cầu (@ex:scon-test). Điều đó có lý do. Trên các nón này, @lem:scon-cone-gradient là một đẳng thức, và $\lvert A \rvert$ là một bội của $r^{-1}$. Vậy hàm thử của định lý là hàm tốt nhất, $r^{(3-n)/2}$ cùng với một phép cắt.

::: remark rem:scon-two-powers (Hai lũy thừa thay cho một hàm cắt)
Một lựa chọn khác là $\rho = r^{a}$ với $r \le 1$ và $\rho = r^{b}$ với $r \ge 1$. Tích phân $\int \rho^2 r^{n-6} \, dr$ hội tụ tại $0$ nếu $a > \frac{5-n}{2}$ và tại $\infty$ nếu $b < \frac{5-n}{2}$. Khi đó các phép cắt ở gần $0$ và ở gần $\infty$ chỉ gây thay đổi nhỏ, và @eq:scon-cone-inequality cho

$$ (2 - a^2) \int_{\{ r < 1 \}} \frac{\lvert A \rvert^2 \rho^2}{r^2} + (2 - b^2) \int_{\{ r > 1 \}} \frac{\lvert A \rvert^2 \rho^2}{r^2} \le 0 . $$

Vậy $A = 0$ nếu $a^2 < 2$ và $b^2 < 2$. Ta chọn được cả hai số mũ khi và chỉ khi $\frac{5-n}{2}$ nằm thực sự giữa $-\sqrt2$ và $\sqrt2$, xem @fig:scon-powers.
:::

::: figure fig:scon-powers {fig=n20-scon-powers width=0.85}
Các cặp gồm một số chiều $n$ và một số mũ. Dải là tập các số mũ có bình phương nhỏ hơn $2$. Đường thẳng là $\frac{5-n}{2}$. Với $n$ nguyên từ $3$ đến $7$, đường thẳng nằm bên trong dải, nên có các số mũ $a$ ở phía trên nó và $b$ ở phía dưới nó.
:::

Với $n = 8$, lập luận dừng lại, và nó phải dừng lại: nón trên $S^3 \times S^3$ là ổn định theo @prop:scon-cone-stability, và nó không phải là một siêu phẳng. Với $n = 2$, định lý sai vì một lý do khác. Một cặp đường thẳng đi qua $0$ có $A = 0$, và nó gồm bốn tia không gặp nhau ở ngoài $0$.

::: check chk:scon-stable-cones
1. Chứng minh của @prop:scon-cone-inequality dùng việc $M$ là một nón ở đâu?
2. Hằng số ở vế trái của @eq:scon-cone-inequality cần có giá trị nào để chứng minh còn hiệu lực trong số chiều $8$?
3. Cho $n = 7$. Hãy đưa ra các số mũ $a$ và $b$ cho hàm thử có hai lũy thừa.
:::
