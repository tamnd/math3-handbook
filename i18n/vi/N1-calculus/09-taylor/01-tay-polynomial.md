---
title: Đa thức Taylor
source: content/N1-calculus/09-taylor/01-tay-polynomial.md
source_hash: "9c167899"
translator: agent
reviewed_by: ""
---

Tiếp tuyến $t(x) = f(a) + f'(a)(x - a)$ là đa thức bậc không quá 1 có cùng giá trị và cùng đạo hàm với $f$ tại $a$. Một đa thức bậc $n$ có $n + 1$ hệ số, nên nó có thể khớp với $f$ và $n$ đạo hàm đầu tiên của $f$ tại $a$. Các hệ số có dạng gọn khi viết theo lũy thừa của $x - a$.

::: lemma lem:tay-coefficients (Hệ số từ các đạo hàm)
Cho $p(x) = \sum_{k=0}^{n} c_k (x - a)^k$. Khi đó $p^{(k)}(a) = k!\, c_k$ với $0 \le k \le n$, và $p^{(k)} = 0$ với $k > n$.
:::

::: proof
Theo @prop:power-rule và quy tắc dây chuyền, đạo hàm cấp $k$ của $(x - a)^j$ là $j(j - 1) \cdots (j - k + 1)(x - a)^{j - k}$ với $k \le j$, và bằng 0 với $k > j$. Tại $x = a$, đạo hàm này bằng 0 trừ khi $k = j$, và với $k = j$ nó bằng $k!$. Vậy chỉ có số hạng với $j = k$ đóng góp vào $p^{(k)}(a)$, và nó cho $k!\, c_k$.
:::

::: lean lem:tay-coefficients
:::

Vậy $c_k = p^{(k)}(a)/k!$, và một đa thức bậc không quá $n$ được xác định bởi giá trị và $n$ đạo hàm đầu tiên của nó tại một điểm. Điều này cho ta đa thức cần tìm.

::: definition def:taylor-polynomial (Đa thức Taylor)
Cho $f$ có các đạo hàm tới cấp $n$ tại $a$. **Đa thức Taylor** bậc $n$ của $f$ tại $a$ là
$$ T_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!} (x - a)^k = f(a) + f'(a)(x - a) + \frac{f''(a)}{2} (x - a)^2 + \dots + \frac{f^{(n)}(a)}{n!} (x - a)^n . $$ {#eq:tay-polynomial}
:::

::: lean def:taylor-polynomial
:::

Ta viết $T_n f$ hoặc $T_{n, a} f$ khi hàm số hoặc điểm không rõ từ ngữ cảnh. Theo @lem:tay-coefficients, $T_n$ là đa thức $p$ duy nhất có bậc không quá $n$ với $p^{(k)}(a) = f^{(k)}(a)$ với $k = 0, 1, \dots, n$. Đa thức $T_1$ là tiếp tuyến, và $T_{n+1} = T_n + \frac{f^{(n+1)}(a)}{(n+1)!}(x - a)^{n+1}$: mỗi bậc thêm một số hạng. Bậc của $T_n$ nhỏ hơn $n$ khi $f^{(n)}(a) = 0$.

::: definition def:taylor-remainder (Phần dư Taylor)
**Phần dư Taylor** cấp $n$ của $f$ tại $a$ là sai số $R_n(x) = f(x) - T_n(x)$.
:::

::: lean def:taylor-remainder
:::

Phần còn lại của chương nói về độ lớn của $R_n(x)$. Trước hết, một vài đa thức Taylor.

::: example ex:tay-polynomials (Đa thức và chuỗi hình học)
1. Cho $f$ là một đa thức bậc không quá $n$. Khi đó $f - T_n$ là một đa thức bậc không quá $n$ có $n$ đạo hàm đầu tiên tại $a$ bằng 0, nên nó bằng 0 theo @lem:tay-coefficients. Vậy $T_n = f$, và $R_n = 0$. Chẳng hạn, tại $a = 1$, đa thức $x^3$ bằng $1 + 3(x - 1) + 3(x - 1)^2 + (x - 1)^3$, vì các đạo hàm của nó tại 1 là $1$, $3$, $6$ và $6$.
2. Cho $f(x) = 1/(1 - x)$ trên $(-\infty, 1)$ và $a = 0$. Bằng quy nạp, $f^{(k)}(x) = k!/(1 - x)^{k+1}$, nên $f^{(k)}(0)/k! = 1$ và $T_n(x) = 1 + x + x^2 + \dots + x^n$. Tổng hình học cho chính xác phần dư: $R_n(x) = x^{n+1}/(1 - x)$. Nó dần tới 0 khi $n \to \infty$ với $|x| < 1$, và nó lớn khi $x$ gần 1.
3. Cho $f(x) = \sqrt{1 + x}$ trên $(-1, \infty)$ và $a = 0$. Khi đó $f'(x) = \tfrac12 (1 + x)^{-1/2}$, $f''(x) = -\tfrac14 (1 + x)^{-3/2}$ và $f'''(x) = \tfrac38 (1 + x)^{-5/2}$. Vậy
$$ T_3(x) = 1 + \frac x2 - \frac{x^2}{8} + \frac{x^3}{16} . $$
:::

Các ví dụ của chương này cũng dùng các hàm $\exp$, $\sin$ và $\cos$. Chương 16 định nghĩa chúng và chứng minh các sự kiện ta cần: $\exp' = \exp$, $\exp(0) = 1$, $\exp(x) > 0$ với mọi $x$, và $\exp(1) = e$; $\sin' = \cos$, $\cos' = -\sin$, $\sin 0 = 0$, $\cos 0 = 1$, và $|\sin x| \le 1$, $|\cos x| \le 1$. Không định lý nào của chương này phụ thuộc vào các sự kiện đó.

::: example ex:tay-exp-sin (Hàm mũ, hàm sin và hàm cos)
1. Mọi đạo hàm của $\exp$ đều là $\exp$, có giá trị 1 tại 0. Vậy đa thức Taylor của $\exp$ tại 0 là
$$ T_n(x) = 1 + x + \frac{x^2}{2!} + \dots + \frac{x^n}{n!} , $$
như trong @fig:tay-polys-exp.
2. Các đạo hàm của $\sin$ là $\cos$, $-\sin$, $-\cos$, $\sin$, rồi chu trình lặp lại. Tại 0, chúng nhận các giá trị $1, 0, -1, 0$. Vậy các số hạng chẵn triệt tiêu, và
$$ T_{2m+1}(x) = T_{2m+2}(x) = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \dots + (-1)^m \frac{x^{2m+1}}{(2m+1)!} . $$
@fig:tay-polys-sin cho thấy các đa thức này.
3. Tương tự, đa thức Taylor của $\cos$ tại 0 chỉ có các số hạng chẵn: $T_{2m}(x) = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots + (-1)^m \frac{x^{2m}}{(2m)!}$.
:::

::: figure fig:tay-polys-sin {fig=n1-taylor-polys-sin width=0.8}
Đồ thị của $\sin$ trên $[-7, 7]$, màu đen, và các đa thức Taylor bậc 1, 3, 5, 7 và 9 của nó tại 0, vẽ bằng màu. Đa thức bậc 9 bám theo hàm sin trên hơn một chu kỳ, rồi rẽ ra xa.
:::

::: check chk:tay-polynomial
1. Tìm đa thức Taylor bậc 3 của $x^3 - 2x$ tại $a = 2$.
2. Tìm $T_2$ của $1/x$ tại $a = 1$.
3. Tìm $T_4$ của $\cos$ tại 0, và $T_4$ của $1/(1 - x)$ tại 0.
:::
