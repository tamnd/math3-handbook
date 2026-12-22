---
title: Tính điều kiện
source: content/C1-numerical-analysis/01-floating-point/05-flp-conditioning.md
source_hash: "013a71ef"
translator: agent
reviewed_by: ""
---

Tính $f(x) = x - 1$ tại $x = 1.000001$. Đầu vào được lưu có sai số tuyệt đối gần $10^{-16}$, phép trừ là chính xác theo @lem:flp-sterbenz, và kết quả $10^{-6}$ giữ lại sai số này, một sai số tương đối gần $10^{-10}$. Không phương pháp nào làm tốt hơn được: giá trị chính xác của $f$ tại đầu vào được lưu đã có sai số này. Mục này đo xem một bài toán khuếch đại các thay đổi của dữ liệu của nó đến mức nào.

## Số điều kiện tương đối

::: definition def:flp-condition-number (Số điều kiện tương đối)
Cho $f$ là một hàm thực xác định gần $x \ne 0$ với $f(x) \ne 0$. **Số điều kiện tương đối** của $f$ tại $x$ là
$$ \kappa_f(x) = \lim_{\varepsilon \to 0} \ \sup_{0 < \lvert \Delta x \rvert \le \varepsilon \lvert x \rvert} \frac{\lvert f(x + \Delta x) - f(x) \rvert / \lvert f(x) \rvert}{\lvert \Delta x \rvert / \lvert x \rvert} . $$ {#eq:flp-kappa}
Với một bài toán có dữ liệu $x \in \mathbb{R}^n$ và kết quả $f(x) \in \mathbb{R}^m$, cùng công thức đó với chuẩn thay cho giá trị tuyệt đối định nghĩa $\kappa_f(x)$.
:::

::: lean def:flp-condition-number
:::

Đó là thừa số lớn nhất mà một thay đổi tương đối nhỏ của dữ liệu có thể tăng lên trong kết quả. Một bài toán có điều kiện tốt tại $x$ nếu $\kappa_f(x)$ nhỏ và có điều kiện xấu nếu nó lớn, so với độ chính xác: với $\kappa = 10^{8}$, độ chính xác kép để lại khoảng 8 chữ số đúng, còn độ chính xác đơn không để lại chữ số nào.

::: proposition prop:flp-kappa-derivative (Số điều kiện của một hàm khả vi)
Nếu $f$ khả vi tại $x \ne 0$ và $f(x) \ne 0$ thì
$$ \kappa_f(x) = \Bigl\lvert \frac{x f'(x)}{f(x)} \Bigr\rvert . $$ {#eq:flp-kappa-derivative}
:::

::: proof
Viết $f(x + \Delta x) - f(x) = f'(x) \Delta x + r(\Delta x) \Delta x$ với $r(\Delta x) \to 0$ khi $\Delta x \to 0$. Khi đó thương trong @eq:flp-kappa là
$$ \frac{\lvert f'(x) + r(\Delta x) \rvert \, \lvert \Delta x \rvert / \lvert f(x) \rvert}{\lvert \Delta x \rvert / \lvert x \rvert} = \Bigl\lvert \frac{x}{f(x)} \Bigr\rvert \, \lvert f'(x) + r(\Delta x) \rvert . $$
Khi $\varepsilon \to 0$, cận trên đúng theo $0 < \lvert \Delta x \rvert \le \varepsilon \lvert x \rvert$ tiến tới $\lvert x f'(x)/f(x) \rvert$.
:::

::: lean prop:flp-kappa-derivative
:::

::: example ex:flp-kappa-examples (Số điều kiện của các hàm đơn giản)
- Với $f(x) = x - 1$, $\kappa_f(x) = \lvert x/(x - 1) \rvert$, bằng $10^{6}$ tại $x = 1.000001$, như trong ví dụ mở đầu.
- Với $f(x) = \sqrt{x}$, $\kappa_f(x) = 1/2$ với mọi $x > 0$: một căn bậc hai làm giảm một nửa các sai số tương đối.
- Với $f(x) = e^{x}$, $\kappa_f(x) = \lvert x \rvert$, nên $e^{700}$ có $\kappa = 700$.
- Với $b \mapsto A^{-1} b$, [[condition-number|số điều kiện]] $\kappa(A) = \lVert A \rVert \lVert A^{-1} \rVert$ của A1 (@def:condition-number) chặn thừa số trong @eq:flp-kappa với mọi $b$ cùng một lúc (@thm:man-perturbation).
:::

Một phản ví dụ: hàm $f(x) = (1 - \cos x)/x^2$ của @sec:flp-cancellation có $f'(x) \approx -x/12$, nên $\kappa_f(x) \approx x^2/6$, một số rất nhỏ. Các giá trị sai của @fig:flp-cancellation đến từ một công thức tồi, không phải từ bài toán.

## Nghiệm của một đa thức

Cho $r$ là một nghiệm đơn của $p(x) = \sum_{k = 0}^{n} a_k x^k$. Với $\Delta a_k$ nhỏ, đa thức $p(x) + \Delta a_k x^k$ có một nghiệm $r + \Delta r$ gần $r$ (@exr:flp-root-condition), và $0 \approx p'(r) \Delta r + \Delta a_k r^k$, nên
$$ \Delta r \approx - \frac{\Delta a_k \, r^{k}}{p'(r)} , \qquad \kappa = \Bigl\lvert \frac{a_k r^{k - 1}}{p'(r)} \Bigr\rvert , $$ {#eq:flp-root-shift}
trong đó $\kappa$ là số điều kiện tương đối của nghiệm như một hàm của $a_k$. Gần một nghiệm kép, $p'(r) \approx 0$, và một thay đổi $\Delta a_k$ dời nghiệm đi khoảng $\sqrt{\lvert \Delta a_k \rvert}$. Vì vậy không công thức nào giúp được khi $b^2 \approx 4ac$.

Vào những năm 1950, J. Wilkinson phát hiện rằng các nghiệm nằm xa nhau cũng có thể có điều kiện xấu [@wilkinson1959]. Đa thức của ông là
$$ w(x) = (x - 1)(x - 2) \cdots (x - 20) = x^{20} - 210 x^{19} + 20615 x^{18} - \dots + 20! , $$ {#eq:flp-wilkinson}
với các nghiệm tách biệt rõ $1, 2, \dots, 20$. Thay đổi hệ số $-210$ một lượng $-2^{-23}$, một thay đổi tương đối $5.7 \cdot 10^{-10}$. Theo @eq:flp-root-shift, nghiệm $r$ dời đi khoảng $2^{-23} r^{19}/w'(r)$. Với $r = 5$, lượng này là $-7.2 \cdot 10^{-8}$. Với $r = 16$, nó là $287$, với $\kappa = 3.2 \cdot 10^{10}$, nằm xa ngoài phạm vi của một ước lượng bậc nhất: các nghiệm rời khỏi trục thực, như @fig:flp-wilkinson cho thấy.

::: figure fig:flp-wilkinson {fig=c1-flp-wilkinson width=0.95}
Các nghiệm của đa thức Wilkinson $w(x) = (x - 1) \cdots (x - 20)$ sau khi hệ số $-210$ của $x^{19}$ được thay đổi một lượng $-2^{-23}$, trong mặt phẳng phức. Các điểm rỗng là các nghiệm $1, \dots, 20$ của $w$. Mười nghiệm vẫn là số thực, từ $1$ đến $8.917$ và $20.847$. Mười nghiệm còn lại tạo thành năm cặp phức; cặp $16.73 \pm 2.81 i$ dời xa trục thực nhất. Các nghiệm được tìm với 80 chữ số thập phân.
:::

Năm hệ số của $w$ không thuộc độ chính xác kép, và việc làm tròn chúng dời nghiệm 14 đến $14.00055$. Vì vậy không chương trình nào lưu các hệ số này có thể tìm mọi nghiệm đến hơn bốn chữ số: các hệ số là một cách tồi để mô tả các nghiệm. Chương 2 trở lại với tính điều kiện của một nghiệm.

::: pitfall pit:flp-blame-algorithm
Đừng đổ lỗi cho thuật toán khi bài toán có điều kiện xấu. Nếu $\kappa_f(x) = 10^{12}$, việc làm tròn dữ liệu cho một sai số gần $10^{-4}$, dù dùng phương pháp nào. Hãy tính số điều kiện trước, rồi mới đánh giá phương pháp.
:::

::: check chk:flp-conditioning
1. Tìm $\kappa_f(x)$ với $f(x) = 1/x$, và với $f(x) = \sin x$ tại $x = \pi$ trong độ chính xác kép, ở đó $\operatorname{fl}(\pi) \ne \pi$.
2. Với $x$ nào thì $f(x) = x - 1$ có điều kiện xấu?
3. Dùng @eq:flp-root-shift để ước lượng sự thay đổi của nghiệm $20$ của $w$ dưới sự thay đổi của $a_{19}$ ở trên.
:::
