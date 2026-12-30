---
title: Bài tập
source: content/N4-ordinary-differential-equations/01-first-order/exercises.md
source_hash: "7f545def"
translator: agent
reviewed_by: ""
---

::: exercise exr:foe-classify {level=1}
Hãy cho biết mỗi phương trình sau thuộc lớp nào trong các lớp tách biến, tuyến tính, toàn phần, đẳng cấp, Bernoulli và Riccati. Một số phương trình thuộc nhiều hơn một lớp.

1. $y' = t^2 + y^2$.
2. $x' = 1 - \dfrac{4x}{100 + t}$, cái bể của @sec:foe-models với dòng chảy ra $4$ lít mỗi phút.
3. $y' = t y + t y^3$.
4. $(y + 2t) + (t + 1) y' = 0$.
5. $y' = \dfrac{t + y}{t - y}$.

Sau đó giải phương trình 2 với $x(0) = 0$, và tìm giới hạn của nồng độ $x/(100 + t)$.
:::

::: exercise exr:foe-isoclines-linear {level=1}
Vẽ các đường đẳng tà có hệ số góc $-1$, $0$, $1$ và $2$ của $y' = t - y$, cùng các đoạn thẳng ngắn trên chúng. Một đường đẳng tà là một nghiệm. Đó là đường nào, và vì sao mọi nghiệm khác tiến lại gần nó? Kiểm tra đáp số bằng công thức @eq:foe-linear-solution.
:::

::: exercise exr:foe-sine {level=1}
Vẽ đường pha của $y' = \sin y$ trên $[-2\pi, 2\pi]$. Phân loại mỗi điểm cân bằng bằng @prop:foe-sign-test, và phác họa các nghiệm với $y(0) = 1$, $3$ và $-4$. Giới hạn của mỗi nghiệm khi $t \to \infty$ là gì?
:::

::: exercise exr:foe-cooling {level=1}
Một thi thể được tìm thấy lúc nửa đêm với nhiệt độ $30^\circ$ trong một căn phòng ở $20^\circ$. Một giờ sau, nhiệt độ của nó là $28^\circ$. Lấy $37^\circ$ làm nhiệt độ lúc tử vong và dùng định luật làm nguội của Newton @eq:foe-cooling, hãy ước lượng thời điểm tử vong.
:::

::: exercise exr:foe-solve-exact {level=2}
Chứng tỏ rằng phương trình
$$ \big( y e^{ty} + 2t \big) + \big( t e^{ty} + 2y \big) y' = 0 $$
là toàn phần trên mặt phẳng, tìm một hàm thế bằng @eq:foe-rectangle-potential, và tìm nghiệm với $y(0) = 1$ ở dạng ẩn. Trên khoảng nào của $t$ thì nó là một hàm?
:::

::: exercise exr:foe-mu-t {level=2}
Tìm một thừa số tích phân $\mu(t)$ cho $(t^2 + y^2 + t) + t y \, y' = 0$ bằng @prop:foe-integrating-factor, tìm một hàm thế, và giải phương trình với $y(1) = 1$.
:::

::: exercise exr:foe-bernoulli-solve {level=2}
Giải phương trình Bernoulli $y' + y/t = t y^2$ với $t > 0$. Với những giá trị ban đầu $y(1) = y_0 > 0$ nào thì nghiệm tồn tại trên toàn $[1, \infty)$?
:::

::: exercise exr:foe-homogeneous {level=2}
Giải phương trình đẳng cấp $y' = (y^2 + 2ty)/t^2$ với $t > 0$ bằng @prop:foe-homogeneous. Những nghiệm nào là các tia $y = ct$? Chứng tỏ rằng nghiệm với $y(1) = 1$ đi ra vô cực tại một $t$ hữu hạn, và tìm điểm đó.
:::

::: exercise exr:foe-riccati-t {level=2}
Chứng tỏ rằng $y = t$ là nghiệm của phương trình Riccati $y' = y^2 - t^2 + 1$. Dùng @thm:foe-riccati-linear để tìm phương trình tuyến tính cho $v$, và viết các nghiệm của nó bằng một tích phân. Nghiệm nào có $y(0) = 0$, và nghiệm nào có $y(0) = 1$? Với nghiệm thứ hai, chứng tỏ rằng $y$ đi ra vô cực tại một điểm $t^* \in (0, \infty)$, và chặn $t^*$ từ dưới và từ trên.
:::

::: exercise exr:foe-transcritical {level=2}
Với $y' = ry - y^2$, tìm các điểm cân bằng và loại của chúng với mỗi $r$, và vẽ biểu đồ rẽ nhánh. Chứng tỏ rằng $r = 0$ là một giá trị rẽ nhánh, và giải thích vì sao @prop:foe-saddle-node không áp dụng được. Sau đó thêm một hằng số: chứng tỏ rằng $y' = ry - y^2 + \varepsilon$ với $\varepsilon > 0$ không có rẽ nhánh, và với $\varepsilon < 0$ thì có hai rẽ nhánh yên-nút.
:::

::: exercise exr:foe-exact-test-proof {level=3}
Cho $M$ và $N$ thuộc lớp $C^1$ trên một hình chữ nhật mở $R$ chứa $(t_0, y_0)$, với $M_y = N_t$ trên $R$. Chứng tỏ rằng hàm $F$ của @eq:foe-rectangle-potential thỏa mãn $F_t = M$ và $F_y = N$ trên $R$. Bạn có thể lấy đạo hàm dưới dấu tích phân. Điều này chứng minh @thm:foe-exact-test trên một hình chữ nhật mà không cần bổ đề Poincaré.
:::

::: exercise exr:foe-continuous-f {level=3}
Xét $y' = -2\sqrt{|y|}$ với $y(0) = 1$.

1. Chứng tỏ rằng $y(t) = (1 - t)^2$ với $0 \le t \le 1$ và $y(t) = 0$ với $t \ge 1$ là một nghiệm trên $[0, \infty)$.
2. Nghiệm đạt tới điểm cân bằng $0$ tại $t = 1$. Giả thiết nào của @thm:foe-phase-line không thỏa mãn, và giả thiết đó được dùng ở đâu trong chứng minh?
3. Chứng tỏ rằng bài toán $y' = -2\sqrt{|y|}$, $y(1) = 0$ có nhiều hơn một nghiệm trên $[0, 2]$.
:::

::: exercise exr:foe-monotone {level=3}
Cho $f$ liên tục trên một khoảng mở, và cho $y$ là một nghiệm của $y' = f(y)$ trên một khoảng $J$. Không giả thiết điều kiện Lipschitz nào, nên nghiệm không nhất thiết duy nhất. Chứng tỏ rằng $y$ đơn điệu trên $J$. Gợi ý: nếu $y(t_1) = y(t_2)$ với $t_1 < t_2$ và $y$ không hằng trên $[t_1, t_2]$, hãy xét giá trị lớn nhất và giá trị nhỏ nhất của $y$ trên đó, và dấu của $f$ tại một giá trị nằm giữa chúng.
:::

::: exercise exr:foe-normal-form {level=3}
Xét $y' = r - y - e^{-y}$.

1. Chứng tỏ bằng @prop:foe-saddle-node rằng phương trình có một rẽ nhánh yên-nút tại $(r, y) = (1, 0)$, và cho biết ở phía nào của $r = 1$ có hai điểm cân bằng.
2. Khai triển $f$ tới cấp hai tại $(1, 0)$, và chứng tỏ rằng các điểm cân bằng với $r$ lớn hơn $1$ một chút là $y \approx \pm\sqrt{2(r - 1)}$.
3. Tìm các điểm cân bằng với $r = 1.02$ bằng vài bước của phương pháp Newton, và so sánh chúng với phần 2.
:::

::: exercise exr:foe-bernoulli-history {level=4 source=bernoulli1695}
Vào tháng 12 năm 1695, Jacob Bernoulli đặt câu hỏi trên Acta Eruditorum về nghiệm của $a \, dy = y p \, dx + b y^n q \, dx$, với $p$ và $q$ là các hàm của $x$. Leibniz trả lời rằng ông có thể đưa nó về một phương trình tuyến tính. Hãy chỉ ra cách làm: tìm lũy thừa của $y$ thỏa mãn một phương trình tuyến tính, viết phương trình đó, và giải nó bằng một thừa số tích phân. Sau đó so sánh với phép đổi biến $y = uv$ của Johann Bernoulli, trong đó $v$ là nghiệm của phương trình không có số hạng $y^n$, và chứng tỏ rằng $u$ được tìm từ một phương trình tách biến.
:::

::: exercise exr:foe-riccati-history {level=4 source=riccati1724}
Riccati nghiên cứu các phương trình có dạng $y' = a y^2 + b t^m$ với các hằng số $a$, $b$ và $m$.

1. Với $m = -2$, chứng tỏ rằng $y = v/t$ cho một phương trình tách biến đối với $v$ theo biến $\ln t$, và giải $y' = y^2 - 2/t^2$.
2. Với $m = 0$, hãy giải phương trình.
3. Dùng @thm:foe-riccati-linear, viết phương trình tuyến tính cấp hai cho $y' = a y^2 + b t^m$. Với $m = 1$ và $a = 1$, $b = -1$, đó là phương trình nào của chương này?
:::

::: exercise exr:foe-pitchfork-compute {level=2 compute=true}
Viết một chương trình vẽ biểu đồ rẽ nhánh của $y' = ry - y^3$ với $-1 \le r \le 1$ theo hai cách.

1. Với mỗi $r$ trên một lưới, tìm các không điểm của $f(r, \cdot)$ trên $[-2, 2]$ bằng phương pháp chia đôi trên một lưới các giá trị $y$, đánh dấu mỗi không điểm, và vẽ nó bằng nét liền hoặc nét đứt tùy theo dấu của $f_y$.
2. Với mỗi $r$, giải phương trình bằng phương pháp Runge-Kutta từ $40$ giá trị ban đầu trong $[-2, 2]$ tới $t = 50$, và vẽ các giá trị cuối theo $r$.

Giải thích vì sao cách thứ hai chỉ tìm được các điểm hút, và vì sao nó chậm gần $r = 0$. Sau đó lặp lại cả hai cách cho dạng dưới tới hạn $y' = ry + y^3 - y^5$, và tìm khoảng giá trị của $r$ mà trong đó hai điểm hút và điểm hút $0$ cùng tồn tại.
:::

::: exercise exr:foe-lean {level=2 lean=true}
Phát biểu các sự kiện sau trong Lean 4 với Mathlib, trong đó `HasDerivAt g a t` nói rằng $g$ có đạo hàm $a$ tại $t$, và chứng minh chúng.

1. Hàm $t \mapsto e^{2t}$ là nghiệm của $y' = 2y$: đạo hàm của nó tại mỗi $t$ là $2 e^{2t}$.
2. Nó có giá trị $1$ tại $t = 0$.
3. Với mỗi hằng số $c$, hàm $t \mapsto c \, e^{2t}$ là nghiệm của $y' = 2y$.
4. Tích $e^{-t} \cdot e^{t}$ có đạo hàm $0$ tại mỗi $t$, phép tính đằng sau thừa số tích phân $e^{-t}$ trong @prop:foe-integrating-factor.
:::

::: lean exr:foe-lean
:::
