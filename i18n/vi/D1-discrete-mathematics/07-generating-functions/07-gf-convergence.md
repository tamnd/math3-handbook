---
title: Khi nào một chuỗi hình thức là một hàm
source: content/D1-discrete-mathematics/07-generating-functions/07-gf-convergence.md
source_hash: "9ebbed5d"
translator: agent
reviewed_by: ""
---

Cho tới giờ $x$ là một ký hiệu, và không định lý nào của chương này cần một giá trị cho nó. Nhiều hàm sinh cũng là hàm của một biến thực, và khi đó giải tích cho thêm nhiều điều: các công thức của N1 cho các hàm đã biết, và các ước lượng độ lớn của các hệ số. Mục này là một phần Liên kết tới N1 Chương 15. Không phần nào khác của sách phụ thuộc vào nó.

## Chuỗi hình thức có bán kính {#sec:gf-convergence-link link=N1}

Cho $A(x) = \sum a_n x^n$ là một chuỗi lũy thừa hình thức có [[radius-of-convergence|bán kính hội tụ]] $R$ dương (@def:radius-of-convergence). Khi đó [[power-series|chuỗi lũy thừa]] xác định một hàm $f_A(x) = \sum a_n x^n$ với $\lvert x \rvert < R$. Ba kết quả của N1 Chương 15 nói rằng các phép toán hình thức của chương này khớp với các phép toán trên các hàm đó:

- nếu $A$ và $B$ có bán kính dương thì tích hình thức $AB$ có bán kính dương và $f_{AB} = f_A f_B$ gần 0, theo tích của các chuỗi lũy thừa (@prop:ps-product); điều tương tự đúng cho tổng;
- đạo hàm hình thức $A'$ có cùng bán kính, và $f_{A'} = (f_A)'$ (@thm:power-series-differentiable);
- hai chuỗi xác định cùng một hàm gần 0 thì có cùng các hệ số (@cor:ps-uniqueness).

Vậy một đẳng thức giữa các hàm gần 0 cho một đẳng thức giữa các chuỗi hình thức, và chiều ngược lại đúng khi mọi chuỗi trong đẳng thức có bán kính dương. Chẳng hạn $f_E(x) = e^x$ với mọi $x$, theo chuỗi của [[exponential-function|hàm mũ]] (@ex:ps-exp-sin-cos), và @prop:gf-exp-add trở thành quy tắc $e^{ax} e^{bx} = e^{(a+b)x}$. Chuỗi hình thức $\frac{1}{1 - cx}$ là tổng của một [[geometric-series|chuỗi hình học]] với $\lvert x \rvert < 1/\lvert c \rvert$.

## Bán kính cho biết tốc độ tăng {#sec:gf-radius-growth link=N1}

Theo công thức tỉ số (@prop:ps-ratio-radius), nếu $\lvert a_{n+1}/a_n \rvert$ tiến tới một giới hạn $L > 0$ thì $R = 1/L$. Vậy bán kính đo các hệ số tăng nhanh tới mức nào.

- Với các số Fibonacci, $F_{n+1}/F_n$ tiến tới $\phi$, nên chuỗi @eq:gf-fibonacci có bán kính $1/\phi = \phi - 1 \approx 0.618$. Đây là nghiệm của $1 - x - x^2$ gần 0 nhất, nơi hàm $\frac{x}{1 - x - x^2}$ không xác định. N1 bàn về chuỗi này trong @ex:ps-fibonacci.
- Với các số Catalan, theo @eq:gf-catalan-ratio, $C_{n+1}/C_n = \frac{4n + 2}{n + 2}$ tiến tới 4, nên $R = \frac14$.
- Với các số phân hoạch, vì $p(n) \ge 1$, bán kính của @eq:gf-euler-product không quá 1. @exr:gf-partition-radius chỉ ra rằng nó đúng bằng 1: $p(n)$ tăng chậm hơn $c^n$ với mỗi $c > 1$.
- Với các giai thừa, chuỗi thường $\sum n! \, x^n$ có bán kính 0. Nó không xác định hàm nào, vậy mà phương pháp hình thức của Mục 6 vẫn làm việc được với nó. Chuỗi mũ của các hoán vị không điểm bất động, $\frac{E(-x)}{1 - x}$, có bán kính 1, và nó là hàm $\frac{e^{-x}}{1 - x}$. Các hệ số $D_n/n!$ của nó tiến tới $e^{-1}$, như Chương 5 đã chỉ ra (@prop:ie-derangement-limit).

## Chuỗi Catalan như một hàm {#sec:gf-catalan-function link=N1}

Chứng minh của @thm:catalan-formula dùng chuỗi $D(x) = 1 - 2x C(x)$ với $D(x)^2 = 1 - 4x$ và hệ số tự do 1. Chỉ có một chuỗi hình thức có hai tính chất này. Thật vậy, nếu $G^2 = H^2$ và cả $G$ lẫn $H$ có hệ số tự do 1 thì $(G - H)(G + H) = 0$. Chuỗi $G + H$ có hệ số tự do 2, nên nó có nghịch đảo (@prop:gf-inverse), và $G = H$. Theo chuỗi nhị thức (@thm:binomial-series) với $\alpha = \frac12$, hàm $\sqrt{1 - 4x}$ là một chuỗi lũy thừa với $\lvert x \rvert < \frac14$, có hệ số tự do 1, và bình phương của nó là $1 - 4x$. Theo tính duy nhất, các hệ số của nó là các hệ số của $D$:
$$ D(x) = \sum_{n \ge 0} \binom{1/2}{n} (-4)^n x^n , \qquad C_n = -\frac12 \, d_{n+1} = -\frac12 \binom{1/2}{n+1} (-4)^{n+1} . $$
Hệ số $\binom{1/2}{n+1}$ của N1 (@def:ps-binomial-series) cho lại $\frac{1}{n+1}\binom{2n}{n}$, như @exr:gf-catalan-binomial yêu cầu bạn kiểm tra. Dưới dạng hàm,
$$ C(x) = \frac{1 - \sqrt{1 - 4x}}{2x} \qquad \text{với } 0 < \lvert x \rvert < \tfrac14 , $$
đây là nghiệm của @eq:gf-catalan-equation mà công thức nghiệm bậc hai cho, với dấu được chọn sao cho $C(0) = 1$.

::: check chk:gf-convergence
1. Bán kính hội tụ của hàm sinh mũ $\sum n! \, x^n/n!$ của các hoán vị là bao nhiêu?
2. Bán kính của $\frac{1}{(1 - 2x)(1 - 3x)}$ là bao nhiêu?
3. Tính $\binom{1/2}{2}$ và kiểm tra rằng $-\frac12 \binom{1/2}{2} (-4)^2 = C_1$.
:::
