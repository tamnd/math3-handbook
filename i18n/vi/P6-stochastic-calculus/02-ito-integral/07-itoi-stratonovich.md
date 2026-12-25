---
title: Tích phân Stratonovich
source: content/P6-stochastic-calculus/02-ito-integral/07-itoi-stratonovich.md
source_hash: "42e5cf0a"
translator: agent
reviewed_by: ""
---

Mục 2.1 đã cho thấy các tổng trung điểm của $\int B \, dB$ dần tới $B_t^2/2$, giá trị của phép tính vi tích phân thông thường. Tích phân Stratonovich dùng cách chọn này cho mọi semimartingale. Nó không phải là một martingale, nhưng nó tuân theo quy tắc dây chuyền thông thường, và nó là giới hạn của các tích phân thông thường dọc theo các xấp xỉ trơn của quỹ đạo.

::: definition def:itoi-stratonovich (Tích phân Stratonovich)
Cho $X$ và $Y$ là các semimartingale liên tục. **Tích phân Stratonovich** của $X$ theo $Y$ là
$$ \int_0^t X_s \circ dY_s = \int_0^t X_s \, dY_s + \frac12 \langle X, Y \rangle_t , $$ {#eq:itoi-stratonovich}
trong đó $\langle X, Y \rangle$ là biến phân bậc hai chéo của các phần martingale (@thm:qvs-semimartingale-bracket). Viết bằng vi phân, $X \circ dY = X \, dY + \frac12 \, d\langle X, Y \rangle$.
:::

::: proposition prop:itoi-stratonovich-sums (Các tổng hình thang)
Cho $X$ và $Y$ là các semimartingale liên tục. Với các phân hoạch của $[0, t]$ có đường kính dần tới $0$,
$$ \sum_{k=0}^{n-1} \frac{X_{t_k} + X_{t_{k+1}}}{2} (Y_{t_{k+1}} - Y_{t_k}) \to \int_0^t X_s \circ dY_s \quad \text{theo xác suất}. $$
:::

::: proof
Mỗi số hạng là $X_{t_k} (Y_{t_{k+1}} - Y_{t_k}) + \frac12 (X_{t_{k+1}} - X_{t_k})(Y_{t_{k+1}} - Y_{t_k})$. Tổng của các phần thứ nhất dần tới $\int_0^t X \, dY$ theo @prop:itoi-riemann, và tổng của các phần thứ hai dần tới $\frac12 \langle X, Y \rangle_t$ theo @thm:qvs-semimartingale-bracket.
:::

Với $X = Y = B$, các tổng hình thang thu gọn lại: $\frac12 (B_{t_k} + B_{t_{k+1}})(B_{t_{k+1}} - B_{t_k}) = \frac12 (B_{t_{k+1}}^2 - B_{t_k}^2)$. Vậy mọi tổng hình thang đều bằng $B_t^2/2$, và
$$ \int_0^t B_s \circ dB_s = \frac{B_t^2}{2} , $$ {#eq:itoi-stratonovich-bb}
phù hợp với các tổng trung điểm của Mục 2.1 và với @exr:itoi-strat-bb. Nếu $X$ hoặc $Y$ có biến phân hữu hạn, thì $\langle X, Y \rangle = 0$ và hai tích phân trùng nhau. Vậy khác biệt giữa Itô và Stratonovich chỉ xuất hiện khi cả hai quá trình đều có phần martingale.

Tổng hình thang là trung bình $(L_n + R_n)/2$ của tổng trái và tổng phải trong Mục 2.1. Trên quỹ đạo của @ex:itoi-three-sums, nó bằng $B_1^2/2 = 0.0014$ với mọi $n$, còn các tổng trung điểm là $-0.0719$, $-0.0779$ và $0.0216$ với $n = 10$, $100$ và $1000$. Cả hai loại tổng đều dần tới $B_1^2/2$, nhưng các tổng trung điểm mang theo sai số ngẫu nhiên của ba phần trong phép tách ở Mục 2.1, còn các tổng hình thang không có sai số nào. Với một $X$ tổng quát, các tổng hình thang không bằng đúng tích phân, và @prop:itoi-stratonovich-sums chỉ cho giới hạn của chúng.

Hai tích phân đáp ứng những nhu cầu khác nhau. Tích phân Itô của một quá trình bị chặn theo $B$ là một martingale, và mômen bậc hai của nó cho bởi phép đẳng cự; tích phân Stratonovich không có tính chất nào trong hai tính chất đó, vì $\mathbb{E} \int_0^t B \circ dB = t/2$. Bù lại, Chương 3 cho thấy tích phân Stratonovich tuân theo quy tắc dây chuyền $f(Y_t) = f(Y_0) + \int_0^t f'(Y_s) \circ dY_s$ không có số hạng bậc hai, và định lý tiếp theo cho thấy nó chính là giới hạn mà các xấp xỉ trơn của $B$ dẫn tới.

Cho $B^n$ là đường gấp khúc nội suy $B$ tại các điểm nhị phân $k 2^{-n}$. Nó có biến phân hữu hạn, nên với $f$ liên tục, tích phân $\int_0^t f(B^n_s) \, dB^n_s$ là một tích phân thông thường, và với $f = F'$ nó bằng $F(B^n_t) - F(0)$. Khi $n \to \infty$, giá trị này dần tới $F(B_t) - F(0)$, và đó là $\int_0^t f(B_s) \circ dB_s$ theo quy tắc dây chuyền của Chương 3 khi $f \in C^2$. Với $f(x) = x$, đây là @eq:itoi-stratonovich-bb, vì $(B^n_t)^2/2 \to B_t^2/2$. Điều tương tự đúng cho các phương trình vi phân.

::: theorem thm:itoi-wong-zakai (Định lý Wong-Zakai, chỉ phát biểu)
Cho $b$ và $\sigma$ là các hàm trên $\mathbb{R}$ có đạo hàm cấp $1$ và cấp $2$ liên tục và bị chặn, và cho $\sigma$ bị chặn. Cho $x^n$ là nghiệm của phương trình vi phân thường $\frac{d}{dt} x^n_t = b(x^n_t) + \sigma(x^n_t) \frac{d}{dt} B^n_t$ với $x^n_0 = x$. Khi đó $\sup_{t \le T} |x^n_t - X_t| \to 0$ theo xác suất với mọi $T$, trong đó $X$ là nghiệm của phương trình Stratonovich
$$ X_t = x + \int_0^t b(X_s) \, ds + \int_0^t \sigma(X_s) \circ dB_s . $$ {#eq:itoi-wong-zakai}
Nguồn là [@wongzakai1965]; dạng được phát biểu ở đây có trong [@ikedawatanabe1989, Chapter VI, Section 7].
:::

Wong và Zakai chứng minh kết quả này, **định lý Wong-Zakai**, vào năm 1965. Chương này không chứng minh nó: ý nghĩa của một nghiệm của @eq:itoi-wong-zakai và sự tồn tại của nghiệm đó có trong Chương 5. Ở dạng Itô, $\sigma(X) \circ dB = \sigma(X) \, dB + \frac12 \sigma'(X) \sigma(X) \, dt$, vì $\langle \sigma(X), B \rangle = \int \sigma'(X) \sigma(X) \, ds$ theo Chương 3. Vậy một mô hình có nhiễu trơn, khi giải theo nghĩa Itô, cần số hạng hiệu chỉnh độ trôi $\frac12 \sigma \sigma'$. Với $\sigma(x) = x$ và $b = 0$, định lý không áp dụng được, vì $\sigma$ không bị chặn, nhưng các nghiệm có công thức tường minh và cho thấy cùng một điều. Nghiệm $x^n_t = x e^{B^n_t}$ dần tới nghiệm Stratonovich $x e^{B_t}$, chứ không tới nghiệm $x e^{B_t - t/2}$ của phương trình Itô $dX = X \, dB$ (@fig:itoi-wong-zakai).

::: figure fig:itoi-wong-zakai {fig=p6-itoi-wong-zakai width=0.95}
(a) Một quỹ đạo Brown trên $[0, 1]$ và các đường gấp khúc $B^n$ của nó với $4$ và $16$ bước bằng nhau. (b) Các nghiệm $e^{B^n_t}$ của $\frac{d}{dt} x = x \frac{d}{dt} B^n$ xuất phát từ $1$, giới hạn $e^{B_t}$ của chúng, và nghiệm Itô $e^{B_t - t/2}$ (nét đứt).
:::

::: check chk:itoi-stratonovich
1. Tính $\int_0^t s \circ dB_s - \int_0^t s \, dB_s$.
2. Trên một quỹ đạo có $B_1 = 2$, tìm $\int_0^1 B \circ dB$ và $\int_0^1 B \, dB$.
:::
