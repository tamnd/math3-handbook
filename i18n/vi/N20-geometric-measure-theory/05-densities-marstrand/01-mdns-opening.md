---
title: "Một mật độ không ổn định"
source: content/N20-geometric-measure-theory/05-densities-marstrand/01-mdns-opening.md
source_hash: "aa2d2108"
translator: agent
reviewed_by: ""
---

Cho $C$ là tập Cantor bỏ phần ba ở giữa và $s = \log 2/\log 3 = 0.6309$, sao cho $3^s = 2$. *Độ đo tự nhiên* $\nu$ của $C$ gán khối lượng $2^{-k}$ cho mỗi đoạn trong $2^k$ đoạn độ dài $3^{-k}$ ở bước $k$ của cách dựng. Hàm phân phối $F(t) = \nu([0, t])$ của nó là hàm Cantor. Để xét khối lượng của một hình cầu nhỏ, ta nhìn vào thương
$$ q(x, r) = \frac{\nu(\overline{B}(x, r))}{(2r)^s} . $$ {#eq:mdns-quotient}

Theo @ex:hcov-cantor-value, độ đo $\mathcal{H}^s \llcorner C$ là $\omega_s 2^{-s} \nu$. Vậy $q(x, r)$ là độ đo $\mathcal{H}^s \llcorner C$ của hình cầu chia cho $\omega_s r^s$, và các giới hạn của nó khi $r \to 0$ là các mật độ của @def:hcov-density.

::: example ex:mdns-extremes (Hai giá trị cực trị tại $0$)
Tại $x = 0$, hình cầu chứa phần của $C$ trong $[0, r]$, nên $q(0, r) = 2^{-s} F(r)/r^s$ với $0 < r \le 1$. Vì $F(r/3) = \frac12 F(r)$ và $(r/3)^s = \frac12 r^s$, thương không thay đổi nếu ta thay $r$ bởi $r/3$. Ta khẳng định rằng
$$ 4^{-s} \le q(0, r) \le 2^{-s} \qquad (0 < r \le 1) , $$ {#eq:mdns-extremes}
và cả hai giá trị đều đạt được trong mỗi chu kỳ.

*Chặn từ trên.* Bất đẳng thức $F(r) \le r^s$ là một phần của @exr:haus-hausdorff. Đẳng thức xảy ra tại $r = 3^{-j}$.

*Chặn từ dưới.* Ta cần $F(t) \ge (t/2)^s$. Thương $F(t)/(t/2)^s$ liên tục và có chu kỳ nói trên, nên nó có một giá trị nhỏ nhất $m$, đạt được trong $[\frac13, 1]$. Giả sử $m < 1$. Trên $[\frac13, \frac23]$ ta có $F = \frac12$ và $(t/2)^s \le 3^{-s} = \frac12$, nên thương ít nhất là $1$. Trên $[\frac23, 1]$, viết $t = \frac{2 + u}{3}$ với $0 \le u \le 1$ và $v = \frac u2$. Khi đó $(t/2)^s = \frac12 (1 + v)^s \le \frac12 (1 + v^s)$, và
$$ F(t) = \tfrac12 + \tfrac12 F(u) \ge \tfrac12 + \tfrac m2 v^s > \tfrac m2 (1 + v^s) \ge m \, (t/2)^s . $$
Vậy thương lớn hơn $m$ trên cả đoạn, và đây là một mâu thuẫn. Trong $F(t) \ge (t/2)^s$, đẳng thức xảy ra tại $t = 2 \cdot 3^{-j}$, $j \ge 1$, vì $F(2/3) = \frac12 = (1/3)^s$.
:::

Bằng số, $2^{-s} = 0.6458$ và $4^{-s} = \frac12 (\frac34)^s = 0.4170$. Thương chạy giữa hai số này một lần trong mỗi chu kỳ, như @fig:mdns-opening cho thấy. Vậy mật độ dưới tại $0$ là $0.4170$, và mật độ trên là $0.6458$.

Điểm $0$ không phải là ngoại lệ: theo @exr:hcov-different-densities, hai mật độ khác nhau tại mọi điểm của $C$. Ta có thể thử dựng một tập tốt hơn có cùng số chiều, với các khoảng trống khác hoặc ở trong mặt phẳng. Mục đích là một tập $E$ với $0 < \mathcal{H}^s(E) < \infty$ mà mật độ $\Theta^s(\mathcal{H}^s \llcorner E, x)$ tồn tại tại hầu hết mọi $x \in E$. Với một đường cong trơn và $s = 1$, điều này đúng. Marstrand đã chứng minh rằng không có tập nào như vậy nếu $s$ không phải là số nguyên, năm 1954 cho các tập trong mặt phẳng và năm 1964 cho trường hợp tổng quát. Đây là định lý chính của chương.

Để chứng minh, ta nhìn cả độ đo ở gần $x$, được phóng to với nhân tử $\frac1r$. Nếu mật độ tồn tại tại hầu hết mọi điểm thì trong giới hạn, mọi hình cầu có cùng bán kính quanh các điểm của giá có cùng khối lượng. Mục 5.4 chứng minh rằng các độ đo như vậy chỉ tồn tại khi số chiều là số nguyên.

::: check chk:mdns-opening
1. Giá trị $q(0, 1)$ là gì, và $q(0, \frac23)$ là gì?
2. Tính chất nào của $C$ cho $q(0, r/3) = q(0, r)$?
3. Tính $q(0, r)$ với $r > 1$. Vì sao các bán kính này không quan trọng đối với mật độ?
:::
