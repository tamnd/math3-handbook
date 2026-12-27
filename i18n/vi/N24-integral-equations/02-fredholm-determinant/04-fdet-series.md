---
title: "Bất đẳng thức Hadamard và chuỗi"
source: content/N24-integral-equations/02-fredholm-determinant/04-fdet-series.md
source_hash: "feef9277"
translator: agent
reviewed_by: ""
---

Ta trở lại với một nhân liên tục $k$ trên $[a, b]^2$, và tìm giới hạn của các định thức trong @sec:fdet-opening. Nếu ta khai triển $\det(I - \lambda K_n)$ theo các lũy thừa của $\lambda$, thì mỗi hệ số trở thành một tích phân. Để cộng các giới hạn lại, ta cần một cận cho các định thức cỡ bất kỳ, tốt hơn nhiều so với cận mà $n!$ số hạng của định thức gợi ra.

::: theorem thm:fdet-hadamard-inequality (Bất đẳng thức Hadamard) {lean="none: Mathlib chỉ có cận với n giai thừa số hạng"}
Cho $A = (a_{ij})$ là một ma trận phức $n \times n$. Khi đó
$$ |\det A| \le \prod_{i=1}^n \Big( \sum_{j=1}^n |a_{ij}|^2 \Big)^{1/2} . $$
Nói riêng, $|\det A| \le M^n n^{n/2}$ nếu $|a_{ij}| \le M$ với mọi $i, j$.
:::

::: proof
Nếu các hàng phụ thuộc tuyến tính, thì $\det A = 0$. Nếu các hàng độc lập tuyến tính, thì quá trình Gram-Schmidt (@alg:cip-gram-schmidt) cho các vectơ trực chuẩn $q_1, \dots, q_n$ của $\mathbb{C}^n$ sao cho hàng $i$ của $A$ là $\sum_{j \le i} l_{ij} q_j$. Viết bằng ma trận, $A = LQ$, trong đó $L = (l_{ij})$ là tam giác dưới và $Q$ có các hàng $q_j$. Ma trận $Q$ là unita, nên $|\det Q| = 1$ và $|\det A| = \prod_i |l_{ii}|$. Bình phương độ dài của hàng $i$ của $A$ là $\sum_{j \le i} |l_{ij}|^2 \ge |l_{ii}|^2$.
:::

Với số thực, **bất đẳng thức Hadamard cho định thức** này có một hình vẽ (@fig:fdet-hadamard). Số $|\det A|$ là thể tích của hình hộp có các cạnh là các hàng của $A$, còn vế phải là thể tích của một hình hộp chữ nhật có các cạnh vuông góc với cùng các độ dài đó.

::: figure fig:fdet-hadamard {fig=n24-fdet-hadamard width=0.82}
Trái: hình hộp với các cạnh $u = (2, 0, 0)$, $v = (1, 1.6, 0)$, $w = (0.6, 0.5, 1.3)$. Thể tích của hình hộp là định thức $4.16$. Phải: hình hộp chữ nhật với các cạnh vuông góc có cùng các độ dài. Thể tích của hình này khoảng $5.72$.
:::

## Chuỗi của Fredholm

Với các điểm $x_1, \dots, x_n$ và $y_1, \dots, y_n$ trong $[a, b]$, ta viết
$$ k\binom{x_1, \dots, x_n}{y_1, \dots, y_n} = \det \big( k(x_i, y_j) \big)_{i, j \le n} . $$

::: definition def:fdet-determinant (Định thức Fredholm)
Cho $k$ liên tục trên $[a, b]^2$. **Định thức Fredholm** của $k$ là hàm
$$ D(\lambda) = \sum_{n=0}^\infty \frac{(-\lambda)^n}{n!} \, c_n , \qquad c_n = \int_a^b \!\! \cdots \! \int_a^b k\binom{x_1, \dots, x_n}{x_1, \dots, x_n} \, dx_1 \cdots dx_n , \quad c_0 = 1 . $$ {#eq:fdet-series}
Khi so sánh các nhân, ta viết $D_k$ thay cho $D$.
:::

Các số hạng đầu tiên là
$$ D(\lambda) = 1 - \lambda \int_a^b k(x, x) \, dx + \frac{\lambda^2}{2} \int_a^b \!\! \int_a^b \big( k(x, x) \, k(y, y) - k(x, y) \, k(y, x) \big) \, dx \, dy - \cdots $$
@exr:fred-fredholm1903 có chuỗi này trên $[0, 1]$. Bây giờ ta chứng minh rằng chuỗi là giới hạn của các định thức hữu hạn. Ta làm điều này cho một công thức cầu phương bất kỳ và còn cho phép thay đổi nhân, vì về sau ta cần cả hai điều ấy. Một *dãy công thức cầu phương hội tụ* gồm các nút $x_{n,i} \in [a, b]$ và các trọng số thực $w_{n,i}$, $1 \le i \le N_n$, sao cho $\sum_i |w_{n,i}| \le W$ với mọi $n$ và
$$ \sum_{i=1}^{N_n} w_{n,i} \, f(x_{n,i}) \to \int_a^b f(x) \, dx \qquad \text{với mỗi hàm liên tục } f . $$ {#eq:fdet-rules}
Các tổng với bước $\frac{b-a}{n}$ là những công thức như vậy, với $W = b - a$. Các công thức Gauss cũng vậy: trọng số của chúng dương với tổng $b - a$, và chúng chính xác với các đa thức có bậc nhỏ hơn $2n$.

::: theorem thm:fdet-limit (Chuỗi và các ma trận) {lean="none: Mathlib không có định thức Fredholm"}
Cho $k$ liên tục trên $[a, b]^2$ với $|k| \le M$.

1. Chuỗi @eq:fdet-series hội tụ với mỗi $\lambda \in \mathbb{C}$, và $D$ là một hàm nguyên.
2. Cho một dãy công thức cầu phương hội tụ, và cho $k_n$ là các nhân liên tục với $k_n \to k$ đều. Khi đó
$$ \det \big( I - \lambda \, ( k_n(x_{n,i}, x_{n,j}) \, w_{n,j} )_{i, j \le N_n} \big) \to D_k(\lambda) $$
đều trên mỗi tập bị chặn các số $\lambda$.
3. Nếu $k_n \to k$ đều, thì $D_{k_n} \to D_k$ đều trên mỗi tập bị chặn.
:::

::: proof
*Phần 1.* Theo @thm:fdet-hadamard-inequality, $|c_m| \le (b - a)^m M^m m^{m/2}$. Vì $m! \ge (m/e)^m$, số hạng thứ $m$ của chuỗi không vượt quá $\big( \frac{e (b - a) M |\lambda|}{\sqrt m} \big)^m$. Với $m \ge 4 e^2 (b - a)^2 M^2 |\lambda|^2$, đại lượng này không vượt quá $2^{-m}$. Vậy chuỗi hội tụ đều trên các tập bị chặn, và $D$ là hàm nguyên theo @thm:cif-weierstrass.

*Phần 2.* Cho $B$ là một ma trận cỡ $N$. Theo @prop:eig-charpoly-coefficients, hệ số của $(-\lambda)^m$ trong $\det(I - \lambda B)$ là tổng của các định thức con chính cấp $m$ của $B$. Với $B = (k_n(x_i, x_j) w_j)$, định thức con với các chỉ số $i_1 < \dots < i_m$ là $w_{i_1} \cdots w_{i_m} \, k_n\binom{x_{i_1}, \dots, x_{i_m}}{x_{i_1}, \dots, x_{i_m}}$. Số này không thay đổi nếu ta hoán vị các chỉ số, và khi có hai chỉ số bằng nhau thì định thức bằng 0. Vậy
$$ \det(I - \lambda B) = \sum_{m \ge 0} \frac{(-\lambda)^m}{m!} \, c_{m,n} , \qquad c_{m,n} = \sum_{i_1, \dots, i_m = 1}^{N_n} w_{i_1} \cdots w_{i_m} \, k_n\binom{x_{i_1}, \dots, x_{i_m}}{x_{i_1}, \dots, x_{i_m}} . $$ {#eq:fdet-minor-sum}
Không có số hạng nào với $m > N_n$, vì khi đó có hai chỉ số bằng nhau.

Cố định $m$. Ta chỉ ra rằng $c_{m,n} \to c_m$. Hàm $F_n(t_1, \dots, t_m) = k_n\binom{t_1, \dots, t_m}{t_1, \dots, t_m}$ hội tụ đều trên $[a, b]^m$ tới hàm $F$ ứng với nhân $k$. Tổng của các tích $|w_{i_1} \cdots w_{i_m}|$ không vượt quá $W^m$, nên ta có thể thay $F_n$ bằng $F$. Nếu $F$ là một tích $f_1(t_1) \cdots f_m(t_m)$, thì tổng là một tích của $m$ tổng, và @eq:fdet-rules cho giới hạn $\int F$. Theo @cor:sw-several-variables, mỗi hàm liên tục $F$ là một giới hạn đều của các đa thức, và các đa thức là các tổng của những tích như vậy. Vì các trọng số có cận $W^m$, giới hạn là $\int F = c_m$ với mỗi hàm liên tục $F$.

Lấy $M' \ge \max|k_n|$ với mọi $n$. Như trong phần 1, số hạng thứ $m$ của @eq:fdet-minor-sum không vượt quá $\big( \frac{eWM'|\lambda|}{\sqrt m} \big)^m$ với mọi $n$. Với $|\lambda| \le R$, chọn $m_0$ sao cho tổng của các cận này trên $m > m_0$ nhỏ hơn $\varepsilon$, và điều đó cũng đúng cho $D_k$. Hữu hạn số hạng với $m \le m_0$ hội tụ đều trên $|\lambda| \le R$. Vậy hiệu nhỏ hơn $3\varepsilon$ khi $n$ lớn.

*Phần 3.* Các tích phân $c_m$ của $k_n$ hội tụ tới các tích phân của $k$, vì các hàm dưới dấu tích phân hội tụ đều. Cận cho tổng trên $m > m_0$ giống như trong phần 2.
:::

Định lý áp dụng được cho các nhân suy biến và đem lại mối liên hệ đã hứa. Cho $k(x, y) = \sum_i a_i(x) b_i(y)$ và $A_{ij} = \int b_i a_j$. Ma trận $(k(x_r, x_s) w_s)$ là một tích $PQ$ với $P = (a_i(x_r))$ và $Q = (b_i(x_s) w_s)$. Theo @lem:fdet-sylvester, $\det(I - \lambda PQ) = \det(I - \lambda QP)$, và các phần tử của $QP$ là $\sum_s w_s b_i(x_s) a_j(x_s) \to A_{ij}$. Vậy
$$ D(\lambda) = \det(I - \lambda A) \qquad \text{với } k(x, y) = \sum_{i=1}^N a_i(x) \, b_i(y) . $$ {#eq:fdet-degenerate-determinant}

::: example ex:fdet-zero-corner (Một nhân liên tục với $D = 1$)
Cho $k$ liên tục trên $[0, 1]^2$ với $k(x, y) = 0$ khi $y \ge x$, chẳng hạn $k(x, y) = \max(x - y, 0)$. Với $x_1 \le x_2 \le \dots \le x_n$, ma trận $(k(x_i, x_j))$ có các số không trên đường chéo và phía trên đường chéo, nên định thức của nó bằng 0. Với một thứ tự khác của các điểm, định thức vẫn như vậy. Vậy $c_n = 0$ với mọi $n \ge 1$ và $D(\lambda) = 1$. Đây là một phương trình Volterra (@def:volt-equation). Theo @thm:volt-resolvent, phương trình có một nghiệm duy nhất với mỗi $\lambda$, và điều này phù hợp với $D(\lambda) \ne 0$.
:::

::: algorithm alg:fdet-matrix (Tính định thức của một nhân bằng một ma trận)
Đầu vào: một nhân liên tục $k$ trên $[a, b]^2$, một số $\lambda$, và một công thức cầu phương với các nút $x_i$ và các trọng số $w_i$. Đầu ra: một xấp xỉ của $D(\lambda)$.

1. Lập ma trận với các phần tử $\delta_{ij} - \lambda \, k(x_i, x_j) \, w_j$.
2. Tính định thức của ma trận này bằng phép khử có đổi chỗ hàng: tích của các phần tử trụ, với dấu của các phép đổi chỗ.

Đây là thân của hàm `Det(k, r, lambda)` trong gói `examples/N24/fredholm`. Các danh sách `r.X` và `r.W` là các nút và các trọng số của công thức, còn `k` là nhân. Hàm `eliminate` trả về tích của các phần tử trụ kèm theo dấu.

```go file=examples/N24/fredholm/fredholm.go region=matrix
n := len(r.X)
m := make([][]complex128, n)
for i := range m {
    m[i] = make([]complex128, n)
    for j := range m[i] {
        m[i][j] = -lambda * complex(k(r.X[i], r.X[j])*r.W[j], 0)
    }
    m[i][i]++
}
return eliminate(m)
```
:::

::: example ex:fdet-exponential (Bốn nút là đủ)
Lấy $k(x, y) = e^{xy}$ trên $[0, 1]$ và $\lambda = \frac12$. Với các công thức Gauss có 1, 2, 3 và 4 nút, @alg:fdet-matrix cho $.357987$, $.307424$, $.305825$ và $.305786$. Với 5 nút trở lên, sáu chữ số $.305786$ không thay đổi nữa. Với nhân trơn này, sai số giảm nhanh. Mục 12.4 chứng minh sai số giảm nhanh đến mức nào, bằng một phương pháp của F. Bornemann [@bornemann2010].
:::

## Định thức tăng nhanh đến mức nào

Một hàm nguyên có cấp $\rho$ nếu giá trị lớn nhất $M(r)$ của môđun trên $|\lambda| = r$ tăng gần như $e^{r^\rho}$ (@def:ent-order). Theo @thm:ent-hadamard, cấp hạn chế số các không điểm và dạng của hàm. Một nhân trơn hơn có các hệ số $c_n$ nhỏ hơn, và do đó có cấp nhỏ hơn.

::: proposition prop:fdet-order (Cấp của định thức) {lean="none: Mathlib không có định thức Fredholm và cũng không có cấp của một hàm nguyên"}
Cho $k$ liên tục trên $[a, b]^2$. Khi đó $D$ có cấp không vượt quá $2$. Nếu có $L > 0$ và $0 < \alpha \le 1$ sao cho $|k(x, y) - k(x', y)| \le L |x - x'|^\alpha$ với mọi $x, x', y$, thì $D$ có cấp không vượt quá
$$ \frac{2}{1 + 2\alpha} . $$
Kết luận này cũng đúng nếu $k$ thỏa mãn điều kiện ấy theo biến $y$.
:::

::: proof
Trong trường hợp thứ nhất, đặt $\alpha = 0$ và $L = 2M$, khi đó bất đẳng thức cho $k$ đúng trong cả hai trường hợp. Cho $n \ge 2$ và $x_1 < \dots < x_n$, với $\delta_i = x_{i+1} - x_i$. Trong ma trận $(k(x_i, x_j))$, lấy hàng $n$ trừ hàng $n - 1$, rồi lấy hàng $n - 1$ trừ hàng $n - 2$, và cứ thế tiếp tục. Định thức không thay đổi. Bây giờ hàng $i + 1$ có các phần tử với độ lớn không vượt quá $L\delta_i^\alpha$, và hàng thứ nhất có các phần tử với độ lớn không vượt quá $M$. Theo @thm:fdet-hadamard-inequality,
$$ \Big| k\binom{x_1, \dots, x_n}{x_1, \dots, x_n} \Big| \le M L^{n-1} n^{n/2} \Big( \prod_{i=1}^{n-1} \delta_i \Big)^\alpha \le M L^{n-1} n^{n/2} \Big( \frac{b - a}{n - 1} \Big)^{\alpha(n - 1)} . $$
Bước cuối là bất đẳng thức giữa trung bình nhân và trung bình cộng, với $\sum \delta_i \le b - a$. Định thức là như nhau với mỗi thứ tự của các điểm, nên cận đúng với mọi thứ tự. Bây giờ $n^{\alpha n} \le (en)^\alpha (n-1)^{\alpha(n-1)}$ và $n! \ge (n/e)^n$. Vậy có một $C > 0$ với
$$ \frac{|c_n|}{n!} \le \Big( \frac{C}{n^s} \Big)^n , \qquad s = \frac12 + \alpha , \quad n \ge 1 . $$ {#eq:fdet-coefficient-bound}

*Từ các hệ số đến sự tăng trưởng.* Cho $|\lambda| \leq r$ và $r \ge 1$. Các số hạng với $n^s \ge 2Cr$ có độ lớn không vượt quá $2^{-n}$, nên tổng của chúng không vượt quá 1. Có nhiều nhất $(2Cr)^{1/s}$ giá trị khác của $n \ge 1$. Với $t > 0$, hàm $t \log(Cr) - st \log t$ đạt giá trị lớn nhất tại $\log t = \frac1s \log(Cr) - 1$, và giá trị lớn nhất là $st = \frac se (Cr)^{1/s}$. Vậy
$$ |D(\lambda)| \le 2 + (2Cr)^{1/s} \, \exp\Big( \frac se \, (Cr)^{1/s} \Big) . $$
Với mỗi $\varepsilon > 0$, đại lượng này nhỏ hơn $\exp(r^{1/s + \varepsilon})$ khi $r$ lớn. Vậy cấp không vượt quá $\frac1s = \frac{2}{1 + 2\alpha}$. Với điều kiện theo $y$, ta trừ các cột.
:::

Với một nhân Lipschitz ($\alpha = 1$), cấp không vượt quá $\frac23$. Nhân $\min(x, y) - xy$ là Lipschitz, và định thức $\frac{\sin\sqrt\lambda}{\sqrt\lambda}$ của nhân này có cấp $\frac12$. Ở đây cận không đạt được, nhưng cận nhỏ hơn 1, và đó là điều mà @sec:fdet-traces cần. @fig:fdet-coefficients so sánh một nhân trơn với một nhân không trơn.

::: figure fig:fdet-coefficients {fig=n24-fdet-coefficients width=0.82}
Độ lớn của các hệ số $\frac{c_n}{n!}$ trên thang lôgarit. Các chấm tròn: nhân $\sum_{j \ge 1} j^{-3/2} \cos 2\pi j(x - y)$, liên tục nhưng không trơn. Các hình vuông: nhân trơn $e^{xy}$, với $n \le 5$. Đường nét đứt: cận $\frac{n^{n/2}}{n!} M^n$ từ bất đẳng thức Hadamard, với $M = e$ cho nhân $e^{xy}$.
:::

::: pitfall pit:fdet-diagonal (Đường chéo có vai trò)
Hai nhân chỉ khác nhau trên đường chéo cho cùng một toán tử, vì đường chéo có độ đo 0. Nhưng các tích phân $c_n$ dùng các giá trị $k(x_i, x_i)$. Với một nhân liên tục, các giá trị này được xác định bởi các giá trị khác. Với một nhân có bước nhảy trên đường chéo, bạn phải chọn các giá trị ấy, và $D$ phụ thuộc vào cách chọn (@exr:fdet-step). Với $\log|x - y|$, hoàn toàn không có cách chọn nào, và chuỗi không có nghĩa. @sec:fdet-regularized khắc phục điều này.
:::

::: check chk:fdet-series
1. Tính $c_0$, $c_1$, $c_2$ cho $k(x, y) = x + y$ trên $[0, 1]$. Chỉ ra rằng $c_n = 0$ với $n \ge 3$, và viết ra $D(\lambda)$.
2. Cho $A$ là một ma trận $n \times n$ với các phần tử có độ lớn không vượt quá 1. So sánh cận của @thm:fdet-hadamard-inequality với cận $n!$ từ công thức với các hoán vị khi $n = 4$ và $n = 10$.
3. Cho $k_h(x, y) = k(x, y) + h$ với một hằng số $h$. Vì sao $D_{k_h}(\lambda) \to D_k(\lambda)$ khi $h \to 0$?
:::
