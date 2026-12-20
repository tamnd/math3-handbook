---
title: "Liên hệ: phương pháp Newton cho hệ và chi phí của hệ Newton"
source: content/C4-optimization/08-newton-quasi-newton/07-qnwt-link-c1.md
source_hash: "c24e586d"
translator: agent
reviewed_by: ""
---

Các phương pháp của chương này giải phương trình $\nabla f(x) = 0$, và C1 giải các phương trình phi tuyến. C3 giải các hệ tuyến tính bên trong mỗi bước. Mục này nối ba phần đó. Các chương sau không phụ thuộc vào nó.

## Bài toán cực tiểu như một hệ phương trình {#sec:qnwt-link-systems link=C1,C3}

[[newton-method-systems|Phương pháp Newton cho hệ]] (@def:nle-newton-system) giải $F(x) = 0$ bằng các bước $J_F(x_k) p_k = -F(x_k)$. Với $F = \nabla f$, ma trận Jacobi của $F$ là ma trận Hesse $\nabla^2 f$, và bước đó là bước Newton @eq:qnwt-newton-system. Vậy phương pháp Newton cho bài toán cực tiểu là phương pháp Newton cho hệ $\nabla f = 0$. Cho $\nabla^2 f(x^*) \succeq \mu I$ và cho $\nabla^2 f$ là $L$-Lipschitz. Khi đó @thm:nle-newton-system đúng với $\lVert \nabla^2 f(x^*)^{-1} \rVert \le 1/\mu$ và cho cận sai số $(2L/\mu) \lVert e_k \rVert^2$ trong một hình cầu bán kính nhỏ hơn $\mu/(2L)$. @thm:qnwt-local-quadratic cho hệ số $L/\mu$ trong cùng hình cầu đó.

Bài toán cực tiểu thêm cấu trúc, và các phương pháp dùng cấu trúc đó.

| | C1: $F(x) = 0$ | chương này: cực tiểu hóa $f$ |
| --- | --- | --- |
| ma trận | $J_F(x)$, ma trận vuông bất kỳ | $\nabla^2 f(x)$, đối xứng |
| phép giải | LU với chọn trụ, $2n^3/3$ flop | Cholesky, $n^3/3$ flop |
| thước đo tiến triển | $\lVert F(x) \rVert$ | giá trị $f(x)$ |
| các nghiệm khác | không có | cực đại và điểm yên ngựa |
| cập nhật tựa Newton | Broyden, hạng một | BFGS, hạng hai, đối xứng |

Một điểm cực đại hay một điểm yên ngựa cũng giải $\nabla f = 0$. Phương trình không thấy sự khác biệt, nhưng giá trị $f$ thì thấy. Vì thế tìm kiếm theo đường và phép thử vùng tin cậy dùng $f$, và một ma trận xác định dương làm cho bước là một hướng giảm.

### Phương pháp cát tuyến

Trong một biến, phương trình cát tuyến @eq:qnwt-secant có dạng $b_{k+1} (x_{k+1} - x_k) = f'(x_{k+1}) - f'(x_k)$. Nó xác định số $b_{k+1}$: hệ số góc của cát tuyến của $f'$. Khi đó bước $x_{k+2} = x_{k+1} - f'(x_{k+1})/b_{k+1}$ là [[secant-method|phương pháp cát tuyến]] (@def:nle-secant) áp dụng cho $f'$. Theo @thm:nle-secant-order, bậc của nó là $(1 + \sqrt5)/2 \approx 1.618$ gần một điểm cực tiểu với $f''(x^*) > 0$, khi $f'''$ bị chặn. Đây là [[superlinear-convergence|hội tụ siêu tuyến tính]] theo nghĩa của @def:nle-superlinear.

Trong $n$ biến, phương trình cát tuyến cho $n$ phương trình đối với $n(n+1)/2$ phần tử của một ma trận đối xứng, nên một phương pháp phải chọn giữa nhiều cập nhật. Phương pháp Broyden cho $F(x) = 0$ [@broyden1965] lấy thay đổi nhỏ nhất theo chuẩn Frobenius:
$$ B_{k+1} = B_k + \frac{(y_k - B_k s_k) s_k^{\mathsf T}}{s_k^{\mathsf T} s_k} , $$
một ma trận hạng một không đối xứng [@nocedal2006, Chapter 11]. BFGS giữ ma trận đối xứng và xác định dương, và @thm:qnwt-bfgs-superlinear giữ được hội tụ siêu tuyến tính.

### Chi phí của hệ Newton

Một bước Newton cần ma trận Hesse và một [[cholesky-factorization|phân tích Cholesky]] (@alg:cholesky của A1, được bàn lại trong Chương 3 của C3) khoảng $n^3/3$ flop. Một bước BFGS tốn $O(n^2)$ và lưu $n^2$ số. Một bước L-BFGS tốn $O(mn)$ (@prop:qnwt-two-loop) và lưu $2mn$ số. Với $n = 10^4$ và bộ nhớ $m = 10$:

| phương pháp | flop mỗi bước | số được lưu |
| --- | --- | --- |
| Newton bằng Cholesky | $3.3 \cdot 10^{11}$ | $10^8$ |
| BFGS | khoảng $10^9$ | $10^8$ |
| L-BFGS | khoảng $8 \cdot 10^5$ | $2 \cdot 10^5$ |

Các ma trận Hesse lớn thường thưa, chẳng hạn khi $f$ là tổng của các số hạng mà mỗi số hạng phụ thuộc vào một vài biến. Khi đó phân tích Cholesky thưa của C3 cần ít hơn nhiều. Phần lấp đầy phụ thuộc vào thứ tự của các biến (@thm:spm-fill-path). Với ma trận của một lưới $k \times k$, phép chia cắt lồng nhau cần $O(k^3)$ flop (@thm:spm-nested-dissection-grid), tức là $O(n^{3/2})$ với $n = k^2$.

### Phương pháp Newton không chính xác

Khi ngay cả một phân tích thưa cũng quá đắt, các phương pháp Newton không chính xác chỉ giải hệ Newton một cách gần đúng. [[conjugate-gradient|Phương pháp gradient liên hợp]] (@alg:cgm-cg của C3) chạy trên $\nabla^2 f(x_k) p = -\nabla f(x_k)$ và dừng khi
$$ \lVert \nabla^2 f(x_k) p + \nabla f(x_k) \rVert \le \eta_k \lVert \nabla f(x_k) \rVert . $$ {#eq:qnwt-inexact}
Nếu $\eta_k \to 0$, sự hội tụ gần $x^*$ là siêu tuyến tính, và nếu $\eta_k = O(\lVert \nabla f(x_k) \rVert)$, nó là bậc hai [@nocedal2006, Theorem 7.2]. Phương pháp gradient liên hợp chỉ cần các tích $\nabla^2 f(x) v$. Một tích tốn khoảng bằng một gradient nữa, bằng hiệu $(\nabla f(x + hv) - \nabla f(x))/h$ hoặc chính xác bằng vi phân tự động. Vì thế ma trận Hesse không bao giờ được lập ra. Số bước trong phụ thuộc vào số điều kiện của ma trận Hesse (@cor:cgm-kappa-bound). Nếu ma trận Hesse không xác định dương, phương pháp dừng phép lặp gradient liên hợp tại một hướng có độ cong âm [@nocedal2006, Section 7.1].

::: check chk:qnwt-link-systems
Cho $f(x) = x^4/4 - x$. Làm một bước của phương pháp cát tuyến trên $f'$ từ $x_0 = 2$ và $x_1 = 1.5$, và một bước Newton từ $x_1 = 1.5$. Sau đó, với $n = 10^5$ và $m = 10$, so sánh bộ nhớ của một ma trận BFGS đặc với bộ nhớ của L-BFGS, tính bằng byte của các số độ chính xác kép.
:::
