---
title: Rào cản Dahlquist thứ nhất
source: content/C1-numerical-analysis/11-multistep-methods/06-lmm-first-barrier.md
source_hash: "bb2423e4"
translator: agent
reviewed_by: ""
---

Một phương pháp $k$ bước có $2k + 1$ hệ số tự do, và bậc $p$ đòi hỏi $p + 1$ điều kiện tuyến tính (@thm:lmm-order-conditions). Vậy có các phương pháp ẩn bậc $2k$ và các phương pháp hiện bậc $2k - 1$. Với $k = 2$, phương pháp hiện đó là phương pháp của @prop:lmm-unstable-example, một phương pháp vô dụng. Đây không phải là một sự tình cờ.

## Rào cản

::: theorem thm:lmm-first-barrier (Rào cản Dahlquist thứ nhất) {lean="none: chứng minh cần một chuỗi lũy thừa tại điểm 1 và điều kiện nghiệm, và nó dài"}
Một phương pháp tuyến tính $k$ bước có tính ổn định không thì có bậc
$$ p \le k + 2 \ \text{ nếu } k \text{ chẵn} , \qquad p \le k + 1 \ \text{ nếu } k \text{ lẻ} , \qquad p \le k \ \text{ nếu phương pháp là hiện} . $$
:::

Cận này là **rào cản Dahlquist thứ nhất** [@dahlquist1956]. Nó chia đôi bậc mà phép đếm hệ số cho phép. @fig:lmm-barrier so sánh hai cận và đặt các phương pháp của chương này lên hình. Các phương pháp Adams-Bashforth đạt cận cho phương pháp hiện $p = k$. Các phương pháp Adams-Moulton $k$ bước có bậc $k + 1$, là cận khi $k$ lẻ, và phương pháp Milne-Simpson có $k = 2$ và $p = 4$, là cận khi $k$ chẵn.

::: figure fig:lmm-barrier {fig=c1-lmm-barrier width=0.8}
Bậc cao nhất $p$ của một phương pháp $k$ bước theo $k$. Không có tính ổn định, cận là $2k$ (nét đứt màu xám). Rào cản Dahlquist thứ nhất cho các phương pháp có tính ổn định không (bậc thang màu đen) là $k + 1$ khi $k$ lẻ và $k + 2$ khi $k$ chẵn, và là $k$ cho các phương pháp hiện (đường phía dưới). Các chấm: Adams-Bashforth và BDF trên $p = k$ (BDF đến $k = 6$), Adams-Moulton trên $p = k + 1$, Milne-Simpson tại $(2, 4)$, và phương pháp hiện không ổn định bậc 3 (vòng rỗng) nằm trên cận cho phương pháp hiện.
:::

## Chứng minh cho một và hai bước

*Một bước.* Tính nhất quán cho $\rho(\zeta) = \zeta - 1$, nên $\alpha = (-1, 1)$. Theo @eq:lmm-constants, $C_1 = 1 - \beta_0 - \beta_1$, $C_2 = \frac{1}{2} - \beta_1$ và $C_3 = \frac{1}{6} - \frac{1}{2} \beta_1$. Bậc 2 cần $\beta_1 = \frac{1}{2}$, và khi đó $C_3 = -\frac{1}{12} \ne 0$. Vậy $p \le 2 = k + 1$, và phương pháp hình thang đạt cận này. Một phương pháp hiện có $\beta_1 = 0$, nên $C_2 = \frac{1}{2}$ và $p \le 1$.

*Hai bước.* Tính nhất quán cho $\rho(1) = 0$, nên $\rho(\zeta) = (\zeta - 1)(\zeta - a)$ với một số thực $a$, và $\alpha = (a, -1 - a, 1)$. Điều kiện nghiệm đúng khi và chỉ khi $-1 \le a < 1$. Ba điều kiện $C_1 = C_2 = C_3 = 0$ là tuyến tính theo $\beta_0, \beta_1, \beta_2$, và nghiệm của chúng là
$$ \beta_2 = \frac{5 + a}{12} , \qquad \beta_1 = \frac{2 (1 - a)}{3} , \qquad \beta_0 = -\frac{1 + 5a}{12} , $$
như ta kiểm tra được bằng cách đặt nó vào @eq:lmm-constants. Vậy với mỗi $a$ có đúng một phương pháp bậc ít nhất 3. Với phương pháp đó,
$$ C_4 = \frac{-(1 + a) + 16}{24} - \frac{\beta_1 + 8 \beta_2}{6} = \frac{15 - a}{24} - \frac{16}{24} = -\frac{1 + a}{24} . $$
Vậy bậc là 4 khi và chỉ khi $a = -1$. Đây là phương pháp Milne-Simpson, và $C_5 = -\frac{1}{90} \ne 0$ của nó. Mọi phương pháp hai bước có tính ổn định không thì có bậc không quá 4 $= k + 2$. Với một phương pháp hiện, $\beta_2 = 0$ buộc $a = -5$, và phương pháp này không có tính ổn định không (@exr:lmm-explicit-two). $\square$

## Ý tưởng của chứng minh tổng quát

Chứng minh tổng quát ánh xạ đĩa đơn vị lên một nửa mặt phẳng. Đặt $\zeta = (1 + z)/(1 - z)$, ánh xạ này đưa $\lvert \zeta \rvert < 1$ thành $\operatorname{Re} z < 0$ và $\zeta = 1$ thành $z = 0$, và đặt
$$ r(z) = \Big( \frac{1 - z}{2} \Big)^{k} \rho \Big( \frac{1 + z}{1 - z} \Big) , \qquad s(z) = \Big( \frac{1 - z}{2} \Big)^{k} \sigma \Big( \frac{1 + z}{1 - z} \Big) . $$
Cả hai là các đa thức bậc không quá $k$. Phương pháp có bậc $p$ khi và chỉ khi $\rho(e^{h}) - h \sigma(e^{h}) = O(h^{p + 1})$, theo @eq:lmm-expansion với $y = e^{t}$, và theo biến mới, điều này trở thành
$$ \frac{r(z)}{\log \frac{1 + z}{1 - z}} - s(z) = O(z^{p}) . $$
Tính ổn định không đặt các nghiệm của $r$ vào nửa mặt phẳng trái đóng, nên mọi hệ số của $r$ có cùng một dấu, và $\rho(1) = 0$ cho $r(0) = 0$. Chuỗi lũy thừa của $z / \log \frac{1 + z}{1 - z}$ là $\frac{1}{2} - \mu_2 z^{2} - \mu_4 z^{4} - \dots$ với mọi $\mu_{2j} > 0$. Khi đó hệ số của $z^{p}$ ở vế trái là một tổng các số hạng cùng dấu, và nó không thể triệt tiêu khi $p$ vượt quá rào cản [@hairer1993, Section III.3]. Cùng chứng minh đó cho thấy một phương pháp bậc $k + 2$ có mọi nghiệm của $\rho$ nằm trên đường tròn đơn vị.

## Các phương pháp nằm trên rào cản

Một phương pháp có bậc cao nhất $k + 2$ phải trả giá bằng các nghiệm trên đường tròn. Phương pháp Milne-Simpson có nghiệm ký sinh $-1$. Trên $y' = \lambda y$, phương pháp trở thành $\rho(\zeta) - h \lambda \sigma(\zeta)$ thay cho $\rho$, và nghiệm này dịch đến khoảng $-1 + h \lambda / 3$. Với $\lambda < 0$, nó có độ lớn trên 1, và nghiệm ký sinh tăng như $e^{\lvert \lambda \rvert t/3}$ trong khi nghiệm đúng $e^{\lambda t}$ tắt dần. Phương pháp hội tụ, nên trên một khoảng cố định, hiệu ứng này biến mất khi $h \to 0$, nhưng trên các khoảng dài nó lấn át. Hiện tượng này được gọi là [sự bất ổn định yếu]{.idx}. Công thức trung điểm hiện cũng cho thấy điều tương tự (@exr:lmm-leapfrog). Các chương trình không dùng những phương pháp như vậy cho các bài toán tắt dần.

## Các công thức vi phân lùi

BDF$k$ có bậc $k$, dưới rào cản, và thế mạnh của nó nằm ở chỗ khác (Chương 12). Nhưng nó chỉ có tính ổn định không với $k$ nhỏ.

::: proposition prop:lmm-bdf-zero-stable (Tính ổn định không của BDF) {lean="none: chứng minh cần nghiệm của sáu đa thức với k không quá 6 và một lập luận khác với k từ 7 trở lên, và nó dài"}
BDF$k$ có tính ổn định không với $k \le 6$ và không có tính ổn định không với $k \ge 7$.
:::

::: proof
Với $k \le 6$, ta tính các nghiệm của $\rho$ từ các hệ số chính xác. Nghiệm 1 là nghiệm đơn, và độ lớn lớn nhất của các nghiệm khác là $\frac{1}{3}$, $0.426$, $0.561$, $0.709$ và $0.863$ với $k = 2, \dots, 6$, mỗi trường hợp đều cách 1 một khoảng rộng. Với $k = 7$ và $8$, cùng phép tính đó tìm được các nghiệm có độ lớn $1.022$ và $1.184$. Với mọi $k \ge 7$, khẳng định này là một định lý của Cryer [@cryer1972].
:::

@fig:lmm-bdf-roots cho thấy nghiệm ký sinh lớn nhất theo $k$. Chẳng hạn với BDF3, $\rho(\zeta) = (\zeta - 1)(\zeta^{2} - \frac{7}{11} \zeta + \frac{2}{11})$, và hai nghiệm phức có độ lớn $\sqrt{2/11} \approx 0.426$. Đây là lý do các chương trình cho bài toán cứng dừng ở bậc 5 hoặc 6.

::: figure fig:lmm-bdf-roots {fig=c1-lmm-bdf-roots width=0.75}
Độ lớn lớn nhất của các nghiệm của $\rho$ khác 1, cho BDF1 đến BDF8 theo số bước $k$. Các giá trị tăng từ 0 với BDF1 đến $0.863$ với BDF6, và vượt qua đường tròn đơn vị (nét đứt) tại $k = 7$ với $1.022$; các điểm ứng với $k = 7$ và $8$ có màu nhấn.
:::

::: check chk:lmm-first-barrier
1. Bậc cao nhất của một phương pháp hiện ba bước có tính ổn định không là bao nhiêu, và của một phương pháp ẩn ba bước là bao nhiêu?
2. Giá trị $a$ nào trong họ hai bước ở trên cho phương pháp Adams-Moulton hai bước?
3. Một phương pháp ba bước có tính ổn định không thì có thể có bậc 5 không?
:::
