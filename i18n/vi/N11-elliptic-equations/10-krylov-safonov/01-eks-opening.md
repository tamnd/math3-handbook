---
title: "Không thể tích phân từng phần"
source: content/N11-elliptic-equations/10-krylov-safonov/01-eks-opening.md
source_hash: "c92be801"
translator: agent
reviewed_by: ""
---

## Một phương trình không có dạng yếu

Xét
$$ -\sum_{i,j=1}^n a_{ij}(x) \, \partial_{ij} u = f . $$ {#eq:eks-equation}
Nếu các $a_{ij}$ có đạo hàm bị chặn, ta có thể viết phương trình này thành $-\operatorname{div}(A \nabla u) + b \cdot \nabla u = f$ với $b_j = \sum_i \partial_i a_{ij}$, và Chương 3 áp dụng được. Nếu các $a_{ij}$ chỉ đo được, thì không có $b$ như vậy. Ta không thể chuyển một đạo hàm từ $u$ sang hàm thử, vì khi đó đạo hàm cũng tác động lên $a_{ij}$. Vậy @eq:eks-equation không có dạng yếu, và $u$ phải có đạo hàm cấp hai.

Một nghiệm mạnh của Chương 7 có các đạo hàm đó: nó thuộc $W^{2,p}_{\mathrm{loc}}(U)$ với một $p$ nào đó, và phương trình đúng hầu khắp nơi. Với $A$ liên tục, các ước lượng của chương đó đúng với mọi $p$ thỏa mãn $1 < p < \infty$. Vậy việc chọn $p$ có phải chỉ là chuyện sở thích không? Không phải vậy, và @pit:ecz-discontinuous đã cho thấy lý do. Ta xem lại ví dụ này, lần này với các con số.

::: proposition prop:eks-nonuniqueness (Hai nghiệm)
Giả sử $n \ge 2$ và $b > n - 2$. Đặt $\gamma = 1 - \frac{n-1}{1+b}$ và
$$ A(x) = I + b \, \frac{x \otimes x}{|x|^2} \qquad (x \ne 0) . $$ {#eq:eks-radial-matrix}
Khi đó $0 < \gamma < 1$, và $A$ có giá trị riêng $1 + b$ theo hướng của $x$ và giá trị riêng $1$ theo mọi hướng trực giao với $x$. Hàm $u(x) = |x|^\gamma - 1$ thỏa mãn $A : D^2 u = 0$ trong $B_1$ trừ tại $0$, và $u = 0$ trên $\partial B_1$. Hàm này thuộc $W^{2,p}(B_1)$ khi và chỉ khi $p < \frac{n}{2 - \gamma}$.
:::

Các đạo hàm cấp hai của $|x|^\gamma$ là $\gamma (\gamma - 1) |x|^{\gamma - 2}$ dọc theo tia và $\gamma |x|^{\gamma - 2}$ theo các hướng vuông góc với tia. Vậy $A : D^2 u = \gamma \, |x|^{\gamma - 2} \big( (1 + b)(\gamma - 1) + n - 1 \big)$, và biểu thức trong ngoặc bằng $0$ do cách chọn $\gamma$. Phần còn lại của việc kiểm tra là @exr:eks-nonuniqueness.

::: pitfall pit:eks-almost-everywhere (Phương trình hầu khắp nơi là chưa đủ)
Với $1 \le p < \frac{n}{2-\gamma}$, bài toán Dirichlet $A : D^2 u = 0$ trong $B_1$, $u = 0$ trên $\partial B_1$ có hai nghiệm trong $W^{2,p}(B_1)$, và mọi bội của $|x|^\gamma - 1$ cũng là nghiệm. Các hệ số bị chặn và chỉ có bước nhảy tại một điểm. Hàm $u$ liên tục trên $\bar B_1$. Nó thậm chí có một cực tiểu ngặt ở bên trong, nên không nguyên lý cực đại nào đúng với nó.
:::

::: example ex:eks-numbers (Các con số khi số chiều là 3)
Lấy $n = 3$. Với $b = 4$ ta được $\gamma = 1 - \frac25 = 0.6$, và $u = |x|^{0.6} - 1$ thuộc $W^{2,p}(B_1)$ khi và chỉ khi $p < \frac{3}{1.4} = 2.1429$. Với $b = 9$ các số này là $\gamma = 0.8$ và $p < 2.5$, và với $b = 2$ chúng là $\gamma = \frac13$ và $p < 1.8$. Nói chung, ngưỡng là $\frac{3(1+b)}{3+b}$. Nó tăng theo $b$, và luôn nhỏ hơn $3$ (@fig:eks-exponent).
:::

::: figure fig:eks-exponent {fig=n11-eks-exponent width=0.8}
Ngưỡng $\frac{n}{2 - \gamma} = \frac{3(1+b)}{3+b}$ của @prop:eks-nonuniqueness theo $b$ khi số chiều là $n = 3$. Với $p$ trong miền tô màu bên dưới đường cong, hàm $|x|^\gamma - 1$ là một nghiệm thứ hai trong $W^{2,p}(B_1)$. Đường nét đứt là $p = n$.
:::

## Số mũ $n$

Vì $\gamma < 1$, ngưỡng $\frac{n}{2 - \gamma}$ luôn nhỏ hơn $n$, và nó tiến tới $n$ khi $b \to \infty$. Vậy với mỗi $p < n$ có một ma trận mà với nó tính duy nhất không còn đúng trong $W^{2,p}$. Ví dụ này không nói gì về $p = n$. Thật ra ở đó tính duy nhất đúng với mọi $A$ đo được và bị chặn (@cor:eks-uniqueness). Vậy $n$ là một ngưỡng chặt: với $p \ge n$ nghiệm là duy nhất, và với $p < n$ nghiệm có thể không duy nhất.

Số $n$ đến từ đâu? Định thức của $D^2 u$ là tổng của các tích gồm $n$ đạo hàm cấp hai, nên nó khả tích nếu $u \in W^{2,n}$. Và định thức là một thể tích: nó cho biết ánh xạ $x \mapsto \nabla u(x)$ kéo giãn bao nhiêu. Mục tiếp theo dùng điều này.

Khi số chiều là $n = 1$, không có ví dụ như vậy. Phương trình là $-a u'' = f$, và nó cũng là $-u'' = f / a$. Nhờ tính eliptic, phép chia cho $a$ không gây hại gì.

::: check chk:eks-opening
1. Lấy $n = 2$. Với những $b$ nào thì @prop:eks-nonuniqueness cho một nghiệm thứ hai, và ngưỡng của $p$ là bao nhiêu nếu $b = 1$?
2. Vì sao @cor:emx-comparison không mâu thuẫn với @prop:eks-nonuniqueness?
3. Với những $b$ nào thì ma trận @eq:eks-radial-matrix liên tục tại $0$, sau khi chọn $A(0)$ thích hợp?
:::
