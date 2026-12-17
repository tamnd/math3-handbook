---
title: Tuyến tính hóa Koenigs trong một chiều
source: content/N10-dynamical-systems/02-hartman-grobman/07-hgr-koenigs.md
source_hash: "4b4015a6"
translator: agent
reviewed_by: ""
---

Trong một chiều, một điểm bất động hút không có cộng hưởng nào, và phép liên hợp với phần tuyến tính có một công thức. Koenigs tìm ra nó năm 1884 [@koenigs1884]: đi theo quỹ đạo của $x$ về phía điểm bất động và đổi tỉ lệ nó bằng các lũy thừa của nhân tử.

::: theorem thm:hgr-koenigs (Tuyến tính hóa Koenigs)
Cho $f$ là một ánh xạ $C^2$ gần $0$ trong $\mathbb{R}$ với $f(0) = 0$ và $f'(0) = \lambda$, trong đó $0 < |\lambda| < 1$. Khi đó trên một khoảng $[-r, r]$ nào đó, giới hạn
$$ \varphi(x) = \lim_{n \to \infty} \frac{f^n(x)}{\lambda^n} $$ {#eq:hgr-koenigs}
tồn tại đều, $\varphi$ là một vi phôi $C^1$ lên ảnh của nó với $\varphi(0) = 0$ và $\varphi'(0) = 1$, và
$$ \varphi(f(x)) = \lambda \, \varphi(x) . $$ {#eq:hgr-schroeder}
Nếu $\psi$ là một ánh xạ $C^1$ gần $0$ với $\psi(0) = 0$, $\psi'(0) = 1$ và $\psi \circ f = \lambda \psi$ gần $0$, thì $\psi = \varphi$ gần $0$.
:::

Ánh xạ $\varphi$ là **tuyến tính hóa Koenigs** của $f$ tại $0$, còn gọi là hàm Koenigs, và @eq:hgr-schroeder là phương trình Schröder.

::: proof
Cho $M$ chặn $\frac12 |f''|$ gần $0$. Định lý Taylor cho $|f(x) - \lambda x| \le M x^2$ và $|f'(x) - \lambda| \le 2M|x|$. Chọn $r > 0$ đủ nhỏ để $\kappa = |\lambda| + Mr$ thỏa $\kappa^2 < |\lambda|$. Khi đó $|f(x)| \le (|\lambda| + M|x|)|x| \le \kappa |x|$ với $|x| \le r$, nên các điểm $x_j = f^j(x)$ thỏa $|x_j| \le \kappa^j |x|$.

*Sự hội tụ.* Cho $\varphi_n(x) = x_n / \lambda^n$. Khi đó
$$ |\varphi_{n+1}(x) - \varphi_n(x)| = \frac{|f(x_n) - \lambda x_n|}{|\lambda|^{n+1}} \le \frac{M \kappa^{2n} x^2}{|\lambda|^{n+1}} = \frac{M x^2}{|\lambda|} \Big( \frac{\kappa^2}{|\lambda|} \Big)^n . $$
Vế phải là một chuỗi hình học hội tụ, nên $\varphi_n$ hội tụ đều trên $[-r, r]$, và $\varphi(0) = 0$. Vì $\varphi_n(f(x)) = x_{n+1}/\lambda^n = \lambda \varphi_{n+1}(x)$, giới hạn thỏa @eq:hgr-schroeder.

*Đạo hàm.* Theo quy tắc dây chuyền, $\varphi_n'(x) = \prod_{j=0}^{n-1} f'(x_j)/\lambda = \prod_{j=0}^{n-1} (1 + a_j)$ với $|a_j| \le 2M \kappa^j r / |\lambda|$. Tổng các chặn là hữu hạn, nên các tích hội tụ đều tới một hàm liên tục, hàm này không có không điểm nếu $r$ đủ nhỏ để mọi $|a_j| < 1$. Theo định lý về giới hạn đều của các đạo hàm, $\varphi$ thuộc lớp $C^1$ với $\varphi'(x) = \prod_{j \ge 0} f'(x_j)/\lambda$, và $\varphi'(0) = 1$. Một hàm $C^1$ có đạo hàm không đổi dấu là một vi phôi lên ảnh của nó.

*Tính duy nhất.* Cho $g = \psi \circ \varphi^{-1}$ gần $0$. Nó thuộc lớp $C^1$ với $g(0) = 0$ và $g'(0) = 1$, và @eq:hgr-schroeder cho $\psi$ và $\varphi$ cho $g(\lambda y) = \lambda g(y)$. Vậy $g(y) = g(\lambda^n y)/\lambda^n$ với mọi $n$, và vế phải dần tới $g'(0) y = y$.
:::

Công thức @eq:hgr-koenigs là một thuật toán. Chứng minh chặn sai số của nó bởi một hằng số nhân $(\kappa^2/|\lambda|)^n$, đại lượng dần tới $0$ nhanh với các điểm gần $0$, nơi $\kappa$ gần $|\lambda|$.

::: algorithm alg:hgr-koenigs (Hàm Koenigs)
1. đầu vào: một ánh xạ $f$ có một điểm bất động hút tại $0$ và nhân tử $\lambda$, một điểm $x$ trong miền hút của nó, một số bước $n$
2. $y \leftarrow x$, $p \leftarrow 1$
3. lặp $n$ lần: $y \leftarrow f(y)$, $p \leftarrow \lambda p$
4. trả về $y / p$
:::

```go file=examples/N10/linearize/linearize.go region=koenigs
y, p := x, 1.0
for k := 0; k < n; k++ {
    y = f(y)
    p *= lambda
}
return y / p
```

## Một ví dụ

Cho $f(x) = x/2 + x^2$, với $\lambda = \frac12$. Các điểm bất động của nó là $0$, điểm hút, và $\frac12$, điểm đẩy. Một chuỗi lũy thừa $\varphi(x) = x + a x^2 + b x^3 + \cdots$ thỏa @eq:hgr-schroeder khi
$$ \frac{x}{2} + \Big( 1 + \frac a4 \Big) x^2 + \Big( a + \frac b8 \Big) x^3 + \cdots = \frac x2 + \frac a2 x^2 + \frac b2 x^3 + \cdots , $$
nên $a = 4$ và $b = \frac{32}{3}$. Mỗi hệ số được tìm từ một phương trình tuyến tính có thừa số đứng đầu là $\lambda^m - \lambda$, với $\lambda^m$ đến từ $\varphi(f(x))$ và $\lambda$ đến từ $\lambda \varphi(x)$. Thừa số này không bao giờ bằng $0$, vì không có cộng hưởng. Với $n = 60$, @alg:hgr-koenigs cho $\varphi(0.1) = 0.154233$, $\varphi(0.2) = 0.526459$ và $\varphi(0.3) = 1.638603$, và gói `linearize` kiểm tra @eq:hgr-schroeder tới $10^{-12}$.

Hàm $\varphi$ mở rộng ra ngoài khoảng của định lý. Công thức $\varphi(x) = \lambda^{-k} \varphi(f^k(x))$, với $k$ đủ lớn để đưa $f^k(x)$ tới gần $0$, xác định $\varphi$ trên toàn miền hút của $0$, tức là khoảng $(-1, \frac12)$. Trên $(-\frac14, \frac12)$, ánh xạ $f$ tăng, $\varphi$ là một vi phôi lên $(\varphi(-\frac14), \infty)$, và $\varphi(-\frac14) = -0.098227$. Khi $x$ dần tới điểm đẩy $\frac12$, quỹ đạo của $x$ nán lại gần $\frac12$, và $\varphi(x)$ dần tới $\infty$. Tại điểm tới hạn $-\frac14$, đạo hàm $\varphi'$ triệt tiêu, vì $f'(-\frac14) = 0$ là một thừa số của tích trong chứng minh. @fig:hgr-koenigs vẽ $\varphi$ và phép liên hợp.

::: figure fig:hgr-koenigs {fig=n10-hgr-koenigs panels=2 width=1.0}
Hàm Koenigs của $f(x) = x/2 + x^2$. (a) Đồ thị của $\varphi$ trên miền hút $(-1, \frac12)$, cắt ở độ cao $4$, cùng xấp xỉ bậc ba $x + 4x^2 + \frac{32}{3} x^3$ của nó gần $0$ (nét đứt). Vì $f(-\frac12 - x) = f(x)$, đồ thị đối xứng qua điểm tới hạn $-\frac14$, và nó tăng không bị chặn ở cả hai đầu. (b) Quỹ đạo của $f$ từ $x_0 = 0.4$ (màu đen) và ảnh $\varphi(x_n) = \varphi(x_0)/2^n$ của nó (màu nhấn) theo $n$, trên thang logarit. Ảnh nằm trên một đường thẳng, và quỹ đạo tiến tới đường thẳng đó khi $x_n$ dần tới $0$.
:::

Định lý Koenigs cũng đúng cho các ánh xạ chỉnh hình của mặt phẳng phức với $0 < |\lambda| < 1$, với cùng chứng minh, và khi đó $\varphi$ là chỉnh hình. Nó là điểm xuất phát của lý thuyết địa phương của động lực học phức, ở đó trường hợp $|\lambda| = 1$ dẫn tới các câu hỏi của lý thuyết số, về việc $\theta$ trong $\lambda = e^{2\pi i \theta}$ được xấp xỉ bởi các phân số tốt tới mức nào.

::: check chk:hgr-koenigs
1. Tìm hàm Koenigs của $f(x) = \lambda x / (1 + x)$ với $0 < \lambda < 1$. (Gợi ý: xét $1/f(x)$.)
2. Với $f(x) = x/2 + x^2$, tính hệ số của $x^4$ trong $\varphi$.
3. Vì sao chứng minh cần $\lambda \ne 0$?
:::
