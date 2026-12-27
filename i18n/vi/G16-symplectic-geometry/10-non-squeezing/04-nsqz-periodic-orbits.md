---
title: "Một quỹ đạo tuần hoàn thay cho một đường cong"
source: content/G16-symplectic-geometry/10-non-squeezing/04-nsqz-periodic-orbits.md
source_hash: "fced2b35"
translator: agent
reviewed_by: ""
---

Chứng minh đầy đủ của định lý không nén được bắt đầu ở đây. Nó thay mặt cầu chỉnh hình bằng một quỹ đạo đóng của một hệ Hamilton. Mục này phát biểu định lý về các quỹ đạo đóng và suy ra định lý không nén được từ đó.

## Quỹ đạo của các hàm chỉ phụ thuộc vào bán kính

Ta nhắc lại các dấu: trường $X_H$ được cho bởi $q' = \partial H/\partial p$ và $p' = -\partial H/\partial q$. Với $z = q + ip$, đây là
$$ z' = X_H(z) = -i\,\nabla H(z) , $$ {#eq:nsqz-field}
trong đó gradient là một vectơ trong $\mathbb{C}^n = \mathbb{R}^{2n}$. Cho $H(z) = g(\pi|z|^2)$ với một hàm trơn một biến $g$. Khi đó $\nabla H = 2\pi g'(\pi|z|^2)z$, nên $\frac{d}{dt}|z|^2 = 2\langle z, z'\rangle = 0$. Số $u = \pi|z|^2$ là hằng trên mỗi quỹ đạo, và
$$ z(t) = e^{-2\pi i g'(u)t}\,z(0) . $$ {#eq:nsqz-radial-orbits}
Với $H = \pi|z|^2$, đây là $e^{-2\pi it}z(0)$, có chu kỳ $1$. Nói chung, mọi quỹ đạo đều là đường tròn hoặc điểm. Một quỹ đạo với $g'(u) \ne 0$ và $z(0) \ne 0$ có chu kỳ nhỏ nhất là $1/|g'(u)|$. Vậy *độ dốc của $g$ là tần số*, và độ dốc nhỏ có nghĩa là quỹ đạo chậm. Biến $u$ là một diện tích: nó là diện tích của đĩa bán kính $|z|$.

## Định lý về các quỹ đạo đóng

::: theorem thm:nsqz-periodic (Hofer và Zehnder) {lean="none: Mathlib has no action functional on loops and no theorem on closed orbits"}
Cho $n \ge 1$ và $m > \pi$. Cho $H \colon \mathbb{R}^{2n} \to \mathbb{R}$ là một hàm trơn có giá compact nằm trong $Z(1)$, với $0 \le H \le m$, và với $H = m$ trên một tập mở khác rỗng. Khi đó có một ánh xạ trơn $x \colon \mathbb{R} \to \mathbb{R}^{2n}$ với
$$ x'(t) = X_H(x(t)) , \qquad x(t + 1) = x(t) \quad \text{với mọi } t , $$ {#eq:nsqz-orbit}
mà không là hằng.
:::

Chứng minh kéo dài từ @sec:nsqz-loops đến @sec:nsqz-limit và kết thúc ở đó. Chu kỳ nhỏ nhất của $x$ là $1$ hoặc $\frac1k$ với một số nguyên $k \ge 2$. Vậy định lý nói rằng một hàm trong $Z(1)$ tăng vượt quá $\pi$ có một quỹ đạo khép kín sau một thời gian nhiều nhất là $1$. Giá có thể dài tùy ý theo các hướng $z_2, \dots, z_n$. Định lý không thấy điều đó.

Cận $\pi$ là tốt nhất. @exr:nsqz-slow cho, với mỗi $m < \pi$, một hàm có giá trị lớn nhất $m$ và không có quỹ đạo nào như vậy. Ta cần điều kiện $H \le m$. Hai ước lượng cho tác dụng trong @sec:nsqz-extension dùng $H \ge 0$ và $H \le m$, mỗi ước lượng dùng một điều kiện.

## Tính không nén được suy ra từ đó

::: proposition prop:nsqz-periodic-implies (Các quỹ đạo nhanh cấm việc nén) {lean="none: Mathlib has no symplectic embeddings and no flows of Hamiltonian fields"}
Cho $n \ge 1$. Nếu @thm:nsqz-periodic đúng trong $\mathbb{R}^{2n}$, thì @thm:nsqz-gromov đúng trong $\mathbb{R}^{2n}$.
:::

::: proof
Giả sử $\varphi \colon B^{2n}(r) \to Z(R)$ là một phép nhúng symplectic với $r > R$.

*Đổi tỉ lệ.* Ánh xạ $z \mapsto \varphi(Rz)/R$ đưa $B^{2n}(r/R)$ vào trong $Z(1)$. Nó kéo lùi $\omega_0$ về $R^{-2} \cdot R^2\omega_0 = \omega_0$. Vậy ta có thể giả sử $R = 1$ và $r > 1$. Cho $a = \pi r^2 > \pi$.

*Một hàm chậm trên hình cầu.* Chọn $m$ với $\pi < m < a$, rồi chọn $w > 0$ với $a - 3w > m$ và $a > 4w$. Cho $h$ là hàm bậc thang trơn của @lem:pou-step. Hàm
$$ \sigma(u) = h\Bigl(\frac{u - w}{w}\Bigr)\,h\Bigl(\frac{a - w - u}{w}\Bigr) $$ {#eq:nsqz-plateau}
có các giá trị trong $[0, 1]$. Nó bằng $0$ với $u \le w$ và với $u \ge a - w$, và bằng $1$ với $2w \le u \le a - 2w$. Vì $h(t) + h(1 - t) = 1$, tích phân của $h$ trên $[0, 1]$ là $\frac12$, và do đó $\int\sigma = (a - 4w) + 2 \cdot \frac w2 = a - 3w$. Đặt
$$ g(u) = \theta\int_u^a\sigma(v)\,dv , \qquad \theta = \frac{m}{a - 3w} < 1 . $$ {#eq:nsqz-profile}
Khi đó $g$ là trơn và giảm từ $m$ xuống $0$, với $g = m$ khi $u \le w$ và $g = 0$ khi $u \ge a - w$. Độ dốc của nó là $-\theta\sigma(u)$, nên nằm trong $(-1, 0]$. Hàm $G(z) = g(\pi|z|^2)$ trên $B^{2n}(r)$ là trơn. Nó bằng $m$ ở gần $0$, và bằng $0$ bên ngoài hình cầu compact $A = \{ \pi|z|^2 \le a - w \}$.

*Hàm trong hình trụ.* Cho $H = G \circ \varphi^{-1}$ trên tập mở $\varphi(B^{2n}(r))$, và $H = 0$ trên phần bù của tập compact $\varphi(A)$. Hai tập mở này phủ $\mathbb{R}^{2n}$, và trên giao của chúng cả hai định nghĩa đều cho $0$. Vậy $H$ là trơn, và giá của nó là một tập con compact của $\varphi(A) \subset Z(1)$. Ngoài ra $0 \le H \le m$, và $H = m$ trên tập mở $\varphi(\{ \pi|z|^2 < w \})$.

*Mâu thuẫn.* Theo @thm:nsqz-periodic, có một quỹ đạo $x$ của $H$ với $x(t + 1) = x(t)$ mà không là hằng. Tại các điểm bên ngoài $\varphi(B^{2n}(r))$, trường $X_H$ bằng $0$, nên các quỹ đạo đi qua các điểm này là hằng. Theo tính duy nhất, $x$ ở lại trong $\varphi(B^{2n}(r))$. Cho $y = \varphi^{-1} \circ x$. Vì $\varphi$ giữ nguyên dạng và $G = H \circ \varphi$, với mỗi vectơ $\xi$ ta có
$$ \omega_0(\dot y, \xi) = \omega_0(\dot x, d\varphi_y \xi) = dH_x(d\varphi_y \xi) = dG_y(\xi) . $$ {#eq:nsqz-carry}
Vậy $y$ là một quỹ đạo của $G$. Nó có chu kỳ $1$ và không là hằng. Theo @eq:nsqz-radial-orbits, $y(1) = e^{-2\pi i g'(u)}y(0)$ với $y(0) \ne 0$. Vậy $g'(u)$ là một số nguyên, và nó nằm trong $(-1, 0]$. Từ đó $g'(u) = 0$, và khi đó $y$ là hằng. Đây là một mâu thuẫn.
:::

::: example ex:nsqz-slow-ball (Một hàm chậm trên một hình cầu quá lớn)
Cho $r = 1.2$. Khi đó $a = \pi r^2 = 4.524$, và $m = 3.5$ nằm giữa $\pi$ và $a$. Lấy $w = .2$. Tích phân của $\sigma$ là $a - .6 = 3.924$, và $\theta = 3.5/3.924 = .892$. Các quỹ đạo nhanh nhất của $G$ nằm trên các mặt cầu mà tại đó $\sigma = 1$, và chu kỳ của chúng là $1/\theta = 1.121$. Không quỹ đạo nào khép kín sau thời gian $1$. @fig:nsqz-radial cho thấy $g$ và độ dốc của nó. Trong một hình cầu với $\pi r^2 \le 3.5$, một hàm có giá trị lớn nhất này phải có độ dốc nhỏ hơn $-1$ ở đâu đó, theo định lý giá trị trung bình.
:::

::: figure fig:nsqz-radial {fig=g16-nsqz-radial width=0.95}
Hàm của @ex:nsqz-slow-ball. (a) Đồ thị của $g$ theo diện tích $u$. Nó giảm từ $3.5$ xuống $0$ trước $u = 4.524$. Đường nét đứt có độ dốc $-1$. (b) Tần số $-g'(u)$ luôn nhỏ hơn $1$.
:::

## Kế hoạch tìm quỹ đạo đóng

Phần còn lại của chứng minh là một chuỗi gồm bốn bước.

1. *Một phiếm hàm.* Các quỹ đạo có chu kỳ $1$ là các điểm tới hạn của tác dụng trên không gian các vòng (@sec:nsqz-loops). Phiếm hàm này không có giá trị lớn nhất và không có giá trị nhỏ nhất. Nó có vô hạn hướng mà theo đó nó tăng và vô hạn hướng mà theo đó nó giảm.
2. *Một hàm tốt hơn.* Ta thay đổi $H$ bên ngoài hình trụ để được một hàm tăng như một dạng toàn phương. Hệ mới có nhiều quỹ đạo hơn, nhưng các quỹ đạo thêm vào có tác dụng $\le 0$ (@sec:nsqz-extension). Một quỹ đạo có tác dụng dương là quỹ đạo mà ta muốn.
3. *Một yên ngựa.* Một mặt cầu nhỏ $\Gamma$, trên đó tác dụng dương, được móc nối với biên của một nửa hình cầu lớn $\Sigma$, và trên biên này tác dụng nhiều nhất là $0$. Điều này cho một điểm tới hạn trên một không gian các vòng có số chiều hữu hạn (@sec:nsqz-linking).
4. *Một giới hạn.* Số chiều tiến tới vô cực, và các điểm tới hạn hội tụ đến một quỹ đạo có tác dụng dương (@sec:nsqz-limit).

Số $\pi$ tham gia vào ở bước 2. Nó là tích phân của $p_1\,dq_1$ trên vòng $e^{-2\pi it}$, vòng này đi một lần quanh đĩa của hình trụ.

::: check chk:nsqz-periodic-orbits
1. Tìm chu kỳ nhỏ nhất của quỹ đạo của $H(z) = (\pi|z|^2)^2$ đi qua một điểm có $|z| = 1$.
2. Chứng minh của @prop:nsqz-periodic-implies dùng ở đâu việc $\varphi$ là symplectic?
3. Cho $n = 1$ và cho $H = g(\pi|z|^2)$ như trong @thm:nsqz-periodic, với một hàm $g$ không tăng. Hãy tìm quỹ đạo của định lý mà không dùng định lý.
:::
