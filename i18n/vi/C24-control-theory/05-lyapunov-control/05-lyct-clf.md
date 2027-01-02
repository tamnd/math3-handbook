---
title: Các hàm Lyapunov đòi hỏi một điều khiển
source: content/C24-control-theory/05-lyapunov-control/05-lyct-clf.md
source_hash: "0f6ef3e5"
translator: agent
reviewed_by: ""
---

Mục 5.1 đã hỏi một hàm duy nhất của trạng thái có thể cho động cơ biết phải làm gì hay không. Đây là trường hợp đơn giản nhất. Với $x' = x + u$ trên $\mathbb{R}$ lấy $V = \frac12 x^2$. Khi đó $\dot V = x^2 + xu$, và điều khiển quyết định dấu: mỗi $u$ có $xu < -x^2$ đều làm $V$ giảm. Cách chọn $u = -(1 + \sqrt 2) x$ cho $x' = -\sqrt 2 \, x$. Mục này chỉ ra một cách chọn như vậy đến từ đâu, và khi nào nó liên tục.

## Các hàm Lyapunov điều khiển

Trong mục này hệ là
$$ x' = f(x) + G(x) u , \qquad x \in \mathbb{R}^n , \ u \in \mathbb{R}^m , $$ {#eq:lyct-affine}
trong đó $f \colon \mathbb{R}^n \to \mathbb{R}^n$ và $G \colon \mathbb{R}^n \to \mathbb{R}^{n \times m}$ thuộc lớp $C^1$ và $f(0) = 0$. Điều khiển đi vào một cách afin, và $U = \mathbb{R}^m$. Với một hàm $V$ thuộc lớp $C^1$ ta viết
$$ a(x) = \nabla V(x) \cdot f(x) , \qquad b(x) = \nabla V(x)^{\mathsf T} G(x) \in \mathbb{R}^{1 \times m} . $$ {#eq:lyct-ab}
Khi đó $\nabla V(x) \cdot (f(x) + G(x) u) = a(x) + b(x) u$. Một luật điều khiển $u = k(x)$ cho vòng kín $x' = f(x) + G(x) k(x)$.

::: definition def:lyct-clf (Hàm Lyapunov điều khiển) {lean="none: một định nghĩa bằng lời; chưa có kế hoạch gắn với Lean"}
1. Một hàm $V \colon \mathbb{R}^n \to \mathbb{R}$ thuộc lớp $C^2$ là một **hàm Lyapunov điều khiển** cho @eq:lyct-affine nếu nó không bị chặn theo bán kính, $V(0) = 0$, $V(x) > 0$ với $x \ne 0$, và với mỗi $x \ne 0$
$$ b(x) = 0 \quad \Longrightarrow \quad a(x) < 0 . $$
2. Một hàm $V$ như vậy có **tính chất điều khiển nhỏ** nếu với mỗi $\varepsilon > 0$ có một $\delta > 0$ có tính chất sau: mỗi $x$ với $0 < |x| < \delta$ có một $u \in \mathbb{R}^m$ với $|u| < \varepsilon$ và $a(x) + b(x) u < 0$.
:::

Điều kiện của phần 1 nói rằng với mỗi $x \ne 0$ có một giá trị điều khiển nào đó làm $V$ giảm. Nếu $b(x) \ne 0$, lấy $u$ là một bội lớn của $-b(x)^{\mathsf T}$. Nếu $b(x) = 0$, không điều khiển nào tác động lên $V$, và trường trôi phải làm việc đó. Vì $V$ đạt giá trị nhỏ nhất tại $0$, $\nabla V(0) = 0$, nên $a(0) = 0$ và $b(0) = 0$.

## Công thức Sontag

Với $a$ và $\beta$ thực đặt
$$ \phi(a, \beta) = \frac{a + \sqrt{a^2 + \beta^2}}{\beta} \quad (\beta \ne 0) , \qquad \phi(a, 0) = 0 \quad (a < 0) . $$ {#eq:lyct-phi}
Với $\beta \ne 0$ ta có $(a + \sqrt{a^2 + \beta^2})(\sqrt{a^2 + \beta^2} - a) = \beta^2$. Vậy trên tập nơi $a < 0$,
$$ \phi(a, \beta) = \frac{\beta}{\sqrt{a^2 + \beta^2} - a} , $$ {#eq:lyct-phi-alt}
và dạng này cũng đúng tại $\beta = 0$. Trên tập mở $D = \{ (a, \beta) : \beta \ne 0 \text{ hoặc } a < 0 \}$ hàm $\phi$ là giải tích thực, theo công thức thứ nhất ở nơi $\beta \ne 0$ và theo @eq:lyct-phi-alt ở nơi $a < 0$. Hai công thức trùng nhau ở nơi cả hai cùng áp dụng được.

::: theorem thm:lyct-sontag (Công thức Sontag) {lean="none: đẳng thức vô hướng là bài tập Lean của chương này; văn bản không gắn với Lean"}
Cho $V$ là một hàm Lyapunov điều khiển cho @eq:lyct-affine, với $a$ và $b$ như trong @eq:lyct-ab. Định nghĩa $k \colon \mathbb{R}^n \to \mathbb{R}^m$ bởi $k(0) = 0$ và
$$ k(x) = -\phi\big( a(x), |b(x)|^2 \big) \, b(x)^{\mathsf T} \qquad (x \ne 0) . $$ {#eq:lyct-sontag}

1. Luật điều khiển $k$ thuộc lớp $C^1$ trên $\mathbb{R}^n \setminus \{ 0 \}$, và với $x \ne 0$
$$ \nabla V(x) \cdot \big( f(x) + G(x) k(x) \big) = -\sqrt{a(x)^2 + |b(x)|^4} < 0 . $$ {#eq:lyct-sontag-decrease}
2. Luật điều khiển $k$ liên tục tại $0$ khi và chỉ khi $V$ có tính chất điều khiển nhỏ.
3. Cho $V$ có tính chất điều khiển nhỏ, và đặt $F = f + Gk$. Với mỗi $x^0$ phương trình $x' = F(x)$ có đúng một nghiệm trên $[0, \infty)$ với $x(0) = x^0$. Gốc tọa độ ổn định tiệm cận toàn cục: với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $|x^0| < \delta$ cho $|x(t)| < \varepsilon$ với mọi $t \ge 0$, và mỗi nghiệm dần tới $0$.
4. Khi không có tính chất điều khiển nhỏ, cho $x^0 \ne 0$. Phương trình $x' = F(x)$ trên tập mở $\mathbb{R}^n \setminus \{ 0 \}$ có một nghiệm cực đại từ $x^0$ trên $[0, T)$. Nghiệm đó nằm trong $\Omega_{V(x^0)}$, và $x(t) \to 0$ khi $t \to T$, trong đó $T$ hữu hạn hoặc vô hạn.
:::

Luật điều khiển @eq:lyct-sontag là **công thức Sontag**. Nó chỉ cần hai số $a(x)$ và $b(x)$, nên một công thức dùng được cho mọi hàm Lyapunov điều khiển. Sontag gọi nó là một công thức phổ dụng [@sontag1998, Section 5.9, p. 246].

Chứng minh có bốn bước. Phần 1 là một phép tính với công thức của $\phi$. Phần 2 so sánh $k(x)$ với các điều khiển nhỏ mà tính chất điều khiển nhỏ cho. Phần 4 đi theo nghiệm trong $\mathbb{R}^n \setminus \{ 0 \}$, nơi trường thuộc lớp $C^1$, và dùng sự giảm của $V$. Phần 3 đến sau cùng. Nó kéo dài nghiệm này bằng $0$ sau khi nghiệm tới $0$, được tính duy nhất từ $V$, và được tính ổn định từ các tập mức dưới của $V$.

::: proof
*Phần 1.* Hàm $V$ thuộc lớp $C^2$ còn $f$ và $G$ thuộc lớp $C^1$, nên $a$ và $\beta(x) = |b(x)|^2$ thuộc lớp $C^1$. Với $x \ne 0$ điểm $(a(x), \beta(x))$ nằm trong $D$, vì $\beta(x) = 0$ có nghĩa là $b(x) = 0$, và khi đó $a(x) < 0$. Vậy $x \mapsto \phi(a(x), \beta(x))$ thuộc lớp $C^1$ trên $\mathbb{R}^n \setminus \{ 0 \}$, và $k$ cũng vậy. Cho $x \ne 0$. Nếu $b(x) \ne 0$, thì
$$ a + bk = a - \phi(a, |b|^2) |b|^2 = a - \big( a + \sqrt{a^2 + |b|^4} \big) = -\sqrt{a^2 + |b|^4} . $$
Nếu $b(x) = 0$, thì $k(x) = 0$ và $a + bk = a = -\sqrt{a^2}$, vì $a < 0$. Trong cả hai trường hợp giá trị này âm, vì $a$ và $b$ không đồng thời bằng $0$.

*Phần 2.* Cho $k$ liên tục tại $0$, và cho $\varepsilon > 0$. Có một $\delta > 0$ sao cho $|k(x)| < \varepsilon$ với $|x| < \delta$. Với $0 < |x| < \delta$ giá trị $u = k(x)$ có $a + bu < 0$ theo phần 1. Vậy $V$ có tính chất điều khiển nhỏ.

Ngược lại, cho $V$ có tính chất điều khiển nhỏ, và cho $\varepsilon > 0$. Vì $b$ liên tục với $b(0) = 0$, có một $\delta > 0$ sao cho $|b(x)| \le \varepsilon$ với $|x| < \delta$, và sao cho mỗi $x$ với $0 < |x| < \delta$ có một $u$ với $|u| < \varepsilon$ và $a(x) + b(x) u < 0$. Cho $0 < |x| < \delta$. Nếu $b(x) = 0$, thì $k(x) = 0$. Nếu không thì $a < -bu \le |b| |u| < \varepsilon |b|$. Với $b \ne 0$ ta có $|k| = \phi(a, |b|^2) |b| = (a + \sqrt{a^2 + |b|^4}) / |b|$, và $a \mapsto a + \sqrt{a^2 + c}$ tăng với $c > 0$. Vậy
$$ |k(x)| < \frac{\varepsilon |b| + \sqrt{\varepsilon^2 |b|^2 + |b|^4}}{|b|} = \varepsilon + \sqrt{\varepsilon^2 + |b|^2} \le (1 + \sqrt 2) \varepsilon . $$
Do đó $k(x) \to 0 = k(0)$ khi $x \to 0$.

*Phần 4.* Đặt $W = \mathbb{R}^n \setminus \{ 0 \}$. Trên $W$ trường $F$ thuộc lớp $C^1$, nên @thm:exu-maximal cho một nghiệm cực đại duy nhất $x$ trong $W$ với $x(0) = x^0$, trên $[0, T)$. Hàm $v(t) = V(x(t))$ thuộc lớp $C^1$ với $v' = -\sqrt{a^2 + |b|^4} < 0$ theo phần 1. Vậy $x(t) \in \Omega_c$ với $c = V(x^0)$, một tập compact theo @eq:lyct-sublevel. Nếu $T < \infty$, cho $\rho > 0$. Tập $K_\rho = \{ x \in \Omega_c : |x| \ge \rho \}$ là một tập con compact của $W$. Theo @thm:exu-blowup nghiệm rời khỏi $K_\rho$ vĩnh viễn, và nó nằm trong $\Omega_c$, nên $|x(t)| < \rho$ với mọi $t$ gần $T$. Do đó $x(t) \to 0$. Nếu $T = \infty$, thì $v$ giảm tới một giới hạn $v_\infty \ge 0$. Giả sử $v_\infty > 0$. Khi đó $x(t)$ nằm trong tập $\{ v_\infty \le V \le c \}$, tập này compact và nằm trong $W$. Hàm liên tục $\sqrt{a^2 + |b|^4}$ có một giá trị nhỏ nhất dương $m$ trên tập đó, nên $v' \le -m$ với mọi $t \ge 0$, và $v \to -\infty$, điều này không thể xảy ra. Vậy $v(t) \to 0$, và $x(t) \to 0$ theo @lem:lyct-sandwich.

*Phần 3.* Bây giờ $k$ liên tục trên $\mathbb{R}^n$ theo phần 2, nên $F$ liên tục, với $F(0) = 0$. Hằng $0$ là một nghiệm từ $x^0 = 0$. Cho $x^0 \ne 0$, và cho $x$ trên $[0, T)$ là nghiệm của phần 4. Nếu $T < \infty$, đặt $x(t) = 0$ với $t \ge T$. Hàm này liên tục, và $x' = F(x)$ đúng với $t \ne T$. Tại $t = T$ đạo hàm trái là giới hạn của $F(x(t))$ khi $t \to T$, giới hạn này bằng $F(0) = 0$ theo tính liên tục, và đạo hàm phải bằng $0$. Vậy $x$ là một nghiệm thuộc lớp $C^1$ trên $[0, \infty)$.

Tính duy nhất từ $0$. Cho $y$ là một nghiệm với $y(s) = 0$ tại một $s$ nào đó. Hàm $w = V \circ y$ có $w(s) = 0$, $w \ge 0$, và $w' \le 0$ theo phần 1, vì $w' = 0$ ở nơi $y = 0$. Vậy $w = 0$ và $y = 0$ sau $s$. Bây giờ cho $y$ là một nghiệm bất kỳ từ $x^0 \ne 0$. Cho tới không điểm đầu tiên của nó, nó là một nghiệm trong $W$, nên nó trùng với $x$ ở đó theo @thm:exu-maximal, và nó có cùng không điểm đầu tiên. Sau đó, cả hai đều bằng $0$. Vậy nghiệm từ mỗi điểm xuất phát là duy nhất.

Tính ổn định. Cho $\alpha_1$ và $\alpha_2$ như trong @lem:lyct-sandwich, cho $\varepsilon > 0$, và đặt $c = \frac12 \alpha_1(\varepsilon)$ và $\delta = \alpha_2^{-1}(c)$. Nếu $|x^0| < \delta$, thì $V(x^0) < c$, và $V$ không tăng dọc theo nghiệm. Vậy $\alpha_1(|x(t)|) \le V(x(t)) < c < \alpha_1(\varepsilon)$, và $|x(t)| < \varepsilon$. Tính hút là phần 4, với $x = 0$ sau một $T$ hữu hạn.
:::

Sự tồn tại của các nghiệm trong phần 3 không dùng định lý Peano. Nghiệm nằm trong $W$, nơi trường thuộc lớp $C^1$, cho tới khi nó tới $0$, và sau đó nó ở lại đó. Sontag đặt cùng lập luận này thành một bài tập [@sontag1998, Exercise 5.9.9, p. 247]. Định lý này là chứng minh của Sontag cho một kết quả của Artstein [@sontag1989, Theorem 1, p. 119]. Sontag làm việc với dữ liệu trơn và được một luật điều khiển trơn ngoài $0$. Định lý trong sách là [@sontag1998, Proposition 5.9.10, p. 247].

::: example ex:lyct-sontag-linear (Một hệ tuyến tính vô hướng)
Với $x' = x + u$ và $V = \frac12 x^2$ ta có $a = x^2$ và $b = x$. Với $x \ne 0$,
$$ k(x) = -\frac{x^2 + \sqrt{x^4 + x^4}}{x^4} \, x = -(1 + \sqrt 2) x . $$
Vòng kín là $x' = -\sqrt 2 \, x$, và $\dot V = -\sqrt 2 \, x^2 = -\sqrt{a^2 + b^4}$. Luật điều khiển tuyến tính, nên tính chất điều khiển nhỏ đúng.
:::

::: example ex:lyct-no-small-control (Không có tính chất điều khiển nhỏ)
Lấy $x' = x + x^2 u$ trên $\mathbb{R}$ và $V = \frac12 x^2$. Khi đó $a = x^2$ và $b = x^3$, nên $b(x) = 0$ chỉ tại $x = 0$, và $V$ là một hàm Lyapunov điều khiển. Một giá trị $u$ có $a + bu < 0$ cần $xu < -1$, nên $|u| > 1/|x|$. Với $|x|$ nhỏ không có $u$ nhỏ nào dùng được, và $V$ không có tính chất điều khiển nhỏ. Công thức Sontag cho, với $x \ne 0$,
$$ k(x) = -\frac{x^2 + \sqrt{x^4 + x^{12}}}{x^6} \, x^3 = -\frac{1 + \sqrt{1 + x^8}}{x} , $$
luật này không bị chặn gần $0$. Vòng kín là $x' = x + x^2 k(x) = -x \sqrt{1 + x^8}$, một trường thuộc lớp $C^1$, và $x(t) \to 0$ khi $t \to \infty$ từ mỗi điểm xuất phát. Vậy ở đây $T = \infty$ trong phần 4.

Không có luật điều khiển liên tục $k$ nào làm được điều này. Một $k$ liên tục thì bị chặn gần $0$, nên $1 + x k(x) > 0$ với $|x|$ nhỏ. Khi đó $x' = x (1 + x k(x))$ cùng dấu với $x$ gần $0$, và các nghiệm đi ra xa $0$.
:::

@fig:lyct-universal so sánh hai ví dụ.

::: figure fig:lyct-universal {fig=c24-lyct-universal width=0.97}
Luật điều khiển Sontag cho hai hệ vô hướng với $V = \frac12 x^2$. (a) Với $x' = x^3 + u$ luật điều khiển $k(x) = -x^3 - x \sqrt{1 + x^4}$ (nét liền) liên tục và gần với luật điều khiển $-x^3 - x$ (nét đứt), luật này khử trường trôi. (b) Với $x' = x + x^2 u$ luật điều khiển $k(x) = -(1 + \sqrt{1 + x^8})/x$ không bị chặn gần $0$, vì tính chất điều khiển nhỏ không đúng.
:::

## Định lý Artstein

Năm 1983 Artstein đã chứng minh rằng một hàm Lyapunov điều khiển cho một luật điều khiển làm ổn định. Chứng minh của ông dùng một phân hoạch đơn vị, và công thức Sontag thay nó bằng một cách dựng tường minh [@sontag1989, pp. 118-119]. Điều ngược lại cũng đúng, và Sontag mô tả nó như sau [@sontag1998, Section 5.10, p. 260]. Cho dữ liệu trơn, và cho một luật điều khiển $k$ với $k(0) = 0$, trơn trên $\mathbb{R}^n \setminus \{ 0 \}$, làm gốc tọa độ ổn định tiệm cận toàn cục. Khi đó vòng kín có một hàm Lyapunov trơn, không bị chặn theo bán kính, và một hàm như vậy là một hàm Lyapunov điều khiển [@sontag1989, p. 119]. Các định lý ở cuối Mục 5.3, ở dạng hiện có, không bao hàm bước này, vì trường vòng kín không nhất thiết liên tục tại $0$. Vậy với các hệ dạng @eq:lyct-affine có dữ liệu trơn, một hàm Lyapunov điều khiển trơn tồn tại khi và chỉ khi một luật điều khiển như vậy tồn tại. Luật điều khiển có thể liên tục tại $0$ khi và chỉ khi hàm có thể có tính chất điều khiển nhỏ. Bài báo của Artstein xét nhiều hơn: các giá trị điều khiển trong một tập đóng, và các hệ không afin theo $u$, với các điều khiển nới lỏng [@sontag1989, p. 119]. Ta phát biểu các kết quả này mà không chứng minh.

::: check chk:lyct-clf
1. Tính luật điều khiển Sontag cho $x' = -x + u$ với $V = \frac12 x^2$, và vòng kín.
2. Chỉ ra rằng $V = \frac12 (x_1^2 + x_2^2)$ là một hàm Lyapunov điều khiển cho $x_1' = x_2$, $x_2' = u$ bằng cách tính $a$ và $b$, hoặc chỉ ra rằng nó không phải.
3. Với $\beta > 0$, chỉ ra rằng $\phi(a, \beta) > 0$, và $\phi(a, \beta) \to 0$ khi $a \to -\infty$.
:::
