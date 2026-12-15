---
title: Phác họa đồ thị
source: content/N1-calculus/08-mean-value/08-mvt-sketch.md
source_hash: "cf634bb6"
translator: agent
reviewed_by: ""
---

Các kết quả của chương này cho ta hình dạng của một đồ thị từ dấu của $f'$ và $f''$. Ở nơi $f' > 0$, hàm đi lên, và ở nơi $f' < 0$, hàm đi xuống (@prop:derivative-sign-monotone). Ở nơi $f'' > 0$, hàm lồi, và ở nơi $f'' < 0$, hàm lõm (@prop:convex-second-derivative). Sau đó, vài giá trị tính được sẽ cố định đồ thị trên giấy.

::: definition def:mvt-inflection-point (Điểm uốn)
Cho $f$ khả vi trên một khoảng mở chứa $c$. Điểm $c$ là một **điểm uốn** của $f$ khi có một $\delta > 0$ sao cho $f$ lồi trên $(c - \delta, c]$ và lõm trên $[c, c + \delta)$, hoặc lõm trên khoảng thứ nhất và lồi trên khoảng thứ hai.
:::

::: lean def:mvt-inflection-point
:::

Tại một điểm uốn, đồ thị cắt qua tiếp tuyến của nó. Nếu $f''$ liên tục và đổi dấu tại $c$, thì $c$ là một điểm uốn và $f''(c) = 0$ theo @thm:intermediate-value. Nhưng điều kiện $f''(c) = 0$ là không đủ: $x^4$ có $f''(0) = 0$ và lồi trên toàn bộ $\mathbb{R}$.

Để phác họa đồ thị của $f$, hãy làm lần lượt các bước sau.

1. Tìm miền xác định, và kiểm tra xem $f$ là hàm chẵn hay hàm lẻ.
2. Tìm các không điểm của $f$ và dấu của nó.
3. Tính $f'$, tìm các không điểm và dấu của nó, và từ đó đọc ra những nơi $f$ đi lên và đi xuống, và các cực trị địa phương của $f$.
4. Tính $f''$, tìm dấu của nó, và từ đó đọc ra những nơi $f$ lồi hoặc lõm, và các điểm uốn của $f$.
5. Tìm giới hạn của $f$ tại các đầu mút của miền xác định và tại những điểm mà $f$ không xác định.
6. Vẽ các điểm đã tìm được, và nối chúng bằng một đường cong có chiều biến thiên và độ cong đúng.

::: example ex:mvt-sketch-cubic (Hàm bậc ba $x^3 - 3x$)
Cho $f(x) = x^3 - 3x$ trên $\mathbb{R}$. Hàm này lẻ, vì $f(-x) = -f(x)$, và các không điểm của nó là $0$ và $\pm\sqrt3$. Tiếp theo, $f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1)$ và $f''(x) = 6x$. Bảng dưới đây gom các dấu lại.

| $x$ | $(-\infty, -1)$ | $-1$ | $(-1, 0)$ | $0$ | $(0, 1)$ | $1$ | $(1, \infty)$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $f'$ | $+$ | $0$ | $-$ | $-3$ | $-$ | $0$ | $+$ |
| $f''$ | $-$ | $-6$ | $-$ | $0$ | $+$ | $6$ | $+$ |
| $f$ | đi lên, lõm | cực đại $2$ | đi xuống, lõm | điểm uốn | đi xuống, lồi | cực tiểu $-2$ | đi lên, lồi |

Vậy $f$ có cực đại địa phương $f(-1) = 2$, cực tiểu địa phương $f(1) = -2$, và một điểm uốn tại 0, nơi tiếp tuyến $y = -3x$ cắt qua đồ thị. Khi $x \to \infty$, $f(x) = x^3(1 - 3/x^2) \to \infty$, và khi $x \to -\infty$, $f(x) \to -\infty$. Vậy không cực trị địa phương nào là cực trị toàn cục. @fig:mvt-curve-sketch cho thấy kết quả.
:::

::: figure fig:mvt-curve-sketch {fig=n1-curve-sketch width=0.8}
Đồ thị của $f(x) = x^3 - 3x$ với các đặc điểm của @ex:mvt-sketch-cubic: các không điểm $0$ và $\pm\sqrt3$, cực đại địa phương tại $(-1, 2)$, cực tiểu địa phương tại $(1, -2)$, và điểm uốn tại gốc tọa độ. Tiếp tuyến $y = -3x$ tại gốc tọa độ được vẽ bằng nét đứt. Đồ thị lõm ở bên trái 0 và lồi ở bên phải 0; phần lồi được vẽ bằng màu.
:::

::: example ex:mvt-sketch-rational (Một hàm hữu tỉ)
Cho $f(x) = x/(1 + x^2)$ trên $\mathbb{R}$. Hàm này lẻ, có không điểm duy nhất là 0, và $f(x) > 0$ khi $x > 0$. Quy tắc tính đạo hàm của thương cho
$$ f'(x) = \frac{1 - x^2}{(1 + x^2)^2} , \qquad f''(x) = \frac{2x(x^2 - 3)}{(1 + x^2)^3} . $$
Vậy $f$ đi xuống trên $(-\infty, -1]$, đi lên trên $[-1, 1]$ và đi xuống trên $[1, \infty)$, với cực tiểu địa phương $f(-1) = -\tfrac12$ và cực đại địa phương $f(1) = \tfrac12$. Dấu của $f''$ thay đổi tại $-\sqrt3$, $0$ và $\sqrt3$, và đó là các điểm uốn. Khi $x \to \pm\infty$, $f(x) = (1/x)/(1/x^2 + 1) \to 0$, nên trục $x$ là một tiệm cận ngang. Ở đây các cực trị địa phương là cực trị toàn cục: $|x|/(1 + x^2) \le \tfrac12$ tương đương với $(|x| - 1)^2 \ge 0$.
:::

Chương 9 bổ sung một cách kiểm tra nhanh tại một điểm tới hạn: nếu $f'(c) = 0$ và $f''(c) > 0$, thì $f$ đạt cực tiểu địa phương tại $c$. Chương đó cũng giải thích cấp tiếp xúc giữa một đồ thị và tiếp tuyến của nó tại một điểm uốn.

::: check chk:mvt-sketch
1. Với $f(x) = x^4 - 4x^3$, tìm những nơi $f$ đi lên và đi xuống, những nơi nó lồi và lõm, các cực trị địa phương và các điểm uốn của nó.
2. Điểm tới hạn 0 của $x^4 - 4x^3$ có phải là một cực trị địa phương không?
:::
