---
title: Tăng trưởng và phân rã
source: content/N1-calculus/17-differential-equations/02-ode-exponential.md
source_hash: "1c8c06d1"
translator: agent
reviewed_by: ""
---

Phương trình $y' = ky$, với một hằng số thực $k$, nói rằng một đại lượng thay đổi với tốc độ tỉ lệ với độ lớn của nó. Chương 16 đã chỉ ra rằng $\exp$ là nghiệm của nó khi $k = 1$. Ở đây ta tìm tất cả các nghiệm của nó.

::: theorem thm:exp-ode-unique (Các nghiệm của y' = ky)
Cho $k$ thực và cho $I$ là một khoảng. Các nghiệm của $y' = ky$ trên $I$ chính là các hàm $y(x) = Ce^{kx}$ với một hằng số thực $C$. Với $x_0 \in I$ và $y_0$ thực, bài toán giá trị ban đầu $y' = ky$, $y(x_0) = y_0$ có đúng một nghiệm trên $I$,
$$ y(x) = y_0\, e^{k(x - x_0)} . $$ {#eq:ode-exp-solution}
:::

::: proof
Theo quy tắc dây chuyền và @thm:exp-derivative, $(Ce^{kx})' = kCe^{kx}$, nên mỗi $Ce^{kx}$ là một nghiệm. Bây giờ cho $y$ là một nghiệm bất kỳ trên $I$, và đặt $g(x) = y(x) e^{-kx}$. Theo quy tắc tích,
$$ g'(x) = y'(x) e^{-kx} - k y(x) e^{-kx} = \big(y'(x) - k y(x)\big) e^{-kx} = 0 . $$
Theo @prop:zero-derivative-constant, $g$ có một giá trị không đổi $C$ trên $I$, nên $y(x) = Ce^{kx}$. Điều kiện ban đầu $Ce^{kx_0} = y_0$ xác định $C = y_0 e^{-kx_0}$, và điều này cho @eq:ode-exp-solution.
:::

::: lean thm:exp-ode-unique
:::

Với $k = 1$ và $y(0) = 1$, định lý nói rằng $\exp$ là hàm duy nhất có $\exp' = \exp$ và $\exp 0 = 1$. Đây là @exr:elem-exp-unique. Mẹo của chứng minh, nhân với $e^{-kx}$ và chỉ ra rằng tích là hằng số, sẽ trở lại dưới dạng thừa số tích phân của @sec:ode-linear. @fig:ode-exponential-family cho thấy các nghiệm khi $k = \tfrac12$.

::: figure fig:ode-exponential-family {fig=n1-exponential-family width=0.8}
Các nghiệm $y = Ce^{x/2}$ của $y' = \tfrac12 y$ với $C = -2, -1, -\tfrac12, 0, \tfrac12, 1, 2$. Không có hai nghiệm nào gặp nhau, và $y = 0$ là nghiệm duy nhất không đi tới $\pm\infty$. Trên nghiệm với $C = 1$ các điểm được đánh dấu là $(0, 1)$, $(T, 2)$ và $(2T, 4)$, với thời gian nhân đôi $T = 2 \ln 2 = 1.386$.
:::

Qua mỗi điểm của mặt phẳng có đúng một trong các nghiệm này đi qua, nên chúng lấp đầy mặt phẳng mà không cắt nhau.

## Tăng trưởng và phân rã

Trong các mô hình, biến thường là thời gian $t$. Cho $y(t)$ là một quần thể với tỉ lệ sinh và tỉ lệ tử không đổi trên mỗi cá thể. Hoặc cho nó là một khoản tiền được cộng lãi tại mỗi thời điểm, hoặc số nguyên tử của một chất phóng xạ chưa bị phân rã. Trong mỗi trường hợp $y'(t) = ky(t)$, và theo @thm:exp-ode-unique $y(t) = y(0) e^{kt}$.

Với $k > 0$ đại lượng tăng. Sau mỗi khoảng thời gian $T = (\ln 2)/k$ nó tăng gấp đôi, vì $y(t + T) = y(t) e^{kT} = 2y(t)$. Với $k < 0$ nó phân rã, và sau mỗi khoảng thời gian $T_{1/2} = (\ln 2)/|k|$ nó giảm còn một nửa. Khoảng thời gian này là chu kỳ bán rã. Chu kỳ bán rã không phụ thuộc vào lượng chất lúc ban đầu: một gam và một kilôgam của cùng một chất mất một nửa số nguyên tử trong cùng một khoảng thời gian.

::: example ex:ode-carbon (Định tuổi bằng cacbon)
Chu kỳ bán rã của cacbon-14 khoảng 5730 năm, nên $k = -(\ln 2)/5730 = -1.2097 \times 10^{-4}$ mỗi năm. Một cái cây còn sống hấp thụ cacbon-14 từ không khí, và sau khi nó chết, cacbon-14 của nó phân rã. Một mẩu gỗ cổ có 30% lượng cacbon-14 của gỗ mới. Khi đó $e^{kt} = 0.3$, nên
$$ t = \frac{\ln 0.3}{k} = 5730\, \frac{\ln(1/0.3)}{\ln 2} = 9953 \text{ năm} . $$
Mô hình có những giả thiết ẩn, chẳng hạn rằng không khí luôn có cùng một lượng cacbon-14. Chúng giới hạn độ chính xác, chứ không phải toán học.
:::

::: example ex:ode-interest (Lãi suất)
Một ngân hàng trả lãi 5% mỗi năm. Nếu nó cộng lãi mỗi năm một lần, 1 euro sau 10 năm tăng thành $1.05^{10} = 1.62889$. Nếu nó cộng $0.05/12$ mỗi tháng, kết quả là $(1 + 0.05/12)^{120} = 1.64701$. Nếu nó cộng lãi tại mỗi thời điểm, khoản tiền thỏa mãn $y' = 0.05\,y$, và nó tăng thành $e^{0.5} = 1.64872$. Ba số này tiến lại gần nhau vì $(1 + x/n)^n \to e^x$ (@prop:elem-exp-limit). Trong @sec:ode-euler ta sẽ thấy rằng khoản tiền tính theo tháng chính là kết quả mà phương pháp Euler cho với $y' = 0.05\,y$ và bước một tháng.
:::

::: check chk:ode-exponential
1. Một chất phân rã với $k = -0.1$ mỗi ngày. Tìm chu kỳ bán rã của nó.
2. Giải $y' = -3y$, $y(1) = 2$.
3. Một quần thể tăng gấp đôi sau mỗi 20 năm. Cần bao lâu để nó tăng lên 10 lần?
:::
