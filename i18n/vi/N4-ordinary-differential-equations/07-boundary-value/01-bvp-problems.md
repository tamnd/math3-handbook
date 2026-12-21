---
title: Bài toán hai điểm
source: content/N4-ordinary-differential-equations/07-boundary-value/01-bvp-problems.md
source_hash: "4a645e10"
translator: agent
reviewed_by: ""
---

Một bài toán giá trị ban đầu cố định giá trị và hệ số góc của một nghiệm tại một điểm. Nhiều bài toán từ vật lý thay vào đó cố định một điều kiện tại mỗi điểm trong hai điểm. Mục này đưa ra các định nghĩa và ba ví dụ, và chỉ ra rằng các câu trả lời khác với câu trả lời cho bài toán giá trị ban đầu.

## Nhiệt độ dừng trong một thanh

Một thanh mảnh nằm dọc theo $[0, 1]$. Mặt bên của nó được cách nhiệt, hai đầu của nó được giữ ở nhiệt độ $0$, và một nguồn cấp nhiệt với tốc độ $f(t)$ trên một đơn vị độ dài. Sau một thời gian dài, nhiệt độ $u(t)$ không còn thay đổi. Khi đó nhiệt lượng chảy ra khỏi một đoạn ngắn $[t, t + \Delta t]$ qua hai đầu của nó bằng nhiệt lượng mà nguồn cấp vào đoạn đó. Theo định luật Fourier, dòng nhiệt là $-u'$, trong các đơn vị mà độ dẫn nhiệt bằng $1$, và phương trình cân bằng là $-u'(t + \Delta t) + u'(t) = \int_t^{t + \Delta t} f$. Chia cho $\Delta t$ và cho $\Delta t \to 0$:
$$ -u'' = f \quad \text{trên } [0, 1] , \qquad u(0) = 0 , \qquad u(1) = 0 . $$ {#eq:bvp-rod}
Phương trình có cấp hai, và có một điều kiện tại mỗi đầu. Không điều kiện nào cố định $u'(0)$: hệ số góc tại đầu mút là một phần của câu trả lời, vì nó cho nhiệt lượng rời khỏi thanh tại đó.

::: example ex:bvp-rod (Hai nguồn nhiệt)
Với $f = 1$, lấy tích phân hai lần cho $u = -\frac12 t^2 + c_1 t + c_2$. Các điều kiện cho $c_2 = 0$ và $c_1 = \frac12$, nên $u = \frac12 t (1 - t)$, với giá trị lớn nhất $\frac18$ tại điểm giữa.

Bây giờ cho cùng tổng nhiệt lượng $1$ chỉ đi vào trên một phần ba ở giữa: $f = 3$ trên $[\frac13, \frac23]$ và $f = 0$ bên ngoài. Bài toán đối xứng qua $t = \frac12$, nên $u'(\frac12) = 0$. Trên một phần ba ở giữa $u'' = -3$, nên $u'(t) = -3(t - \frac12)$, và $u'(\frac13) = \frac12$. Trên $[0, \frac13]$ nhiệt độ là tuyến tính với $u(0) = 0$ và hệ số góc $\frac12$. Gộp lại,
$$ u(t) = \frac{t}{2} \quad \text{trên } \big[ 0, \tfrac13 \big] , \qquad u(t) = \frac{t}{2} - \frac32 \Big( t - \frac13 \Big)^2 \quad \text{trên } \big[ \tfrac13, \tfrac12 \big] , $$
và $u(1 - t) = u(t)$. Giá trị lớn nhất là $u(\frac12) = \frac14 - \frac{1}{24} = \frac{5}{24}$. Ở đây $f$ có hai bước nhảy, và $u''$ có cùng các bước nhảy đó, trong khi $u$ và $u'$ liên tục.
:::

@fig:bvp-rod cho thấy hai nguồn và hai nhiệt độ. Cùng một nhiệt lượng trong một miền nhỏ hơn cho nhiệt độ cao hơn tại điểm giữa, $\frac{5}{24}$ so với $\frac{3}{24}$. Gần các đầu mút, cả hai nhiệt độ có cùng hệ số góc $\frac12$, vì cùng một nhiệt lượng $\frac12$ rời đi qua mỗi đầu.

::: figure fig:bvp-rod {fig=n4-bvp-rod width=1.0}
Nhiệt độ dừng trong một thanh với cả hai đầu ở $0$. (a) Hai nguồn nhiệt với cùng tổng nhiệt lượng $1$: $f = 1$ (nét liền) và $f = 3$ trên một phần ba ở giữa (nét đứt). (b) Các nhiệt độ $u = \frac12 t(1 - t)$ với giá trị lớn nhất $\frac18$ (nét liền) và hàm bậc hai từng khúc của @ex:bvp-rod với giá trị lớn nhất $\frac{5}{24}$ (nét đứt).
:::

## Các định nghĩa

::: definition def:bvp-problem (Bài toán biên hai điểm)
Cho $p$, $q$ và $g$ liên tục trên $[a, b]$, với $a < b$. Một **bài toán biên** tuyến tính trên $[a, b]$ là phương trình
$$ L y = y'' + p(t) y' + q(t) y = g(t) , \qquad a \le t \le b , $$ {#eq:bvp-linear}
cùng với hai điều kiện $B_1 y = \gamma_1$ và $B_2 y = \gamma_2$, trong đó $\gamma_1, \gamma_2$ là các số và mỗi $B_j$ là một dạng tuyến tính theo bốn giá trị $y(a)$, $y'(a)$, $y(b)$, $y'(b)$, và $B_1$, $B_2$ độc lập tuyến tính. Một nghiệm là một hàm $y$ thuộc lớp $C^2$ trên $[a, b]$ thỏa phương trình và cả hai điều kiện. Bài toán là thuần nhất khi $g = 0$ và $\gamma_1 = \gamma_2 = 0$. Một bài toán biên phi tuyến thay phương trình bởi $y'' = f(t, y, y')$.
:::

::: lean def:bvp-problem
:::

::: definition def:bvp-separated (Điều kiện biên tách)
Các điều kiện của một bài toán biên là **điều kiện biên tách** khi điều kiện thứ nhất chỉ liên quan tới đầu mút $a$ và điều kiện thứ hai chỉ liên quan tới đầu mút $b$:
$$ \alpha_0 \, y(a) + \alpha_1 \, y'(a) = \gamma_a , \qquad \beta_0 \, y(b) + \beta_1 \, y'(b) = \gamma_b , $$ {#eq:bvp-separated}
với $(\alpha_0, \alpha_1) \ne (0, 0)$ và $(\beta_0, \beta_1) \ne (0, 0)$. Chúng là điều kiện Dirichlet khi $\alpha_1 = \beta_1 = 0$, các điều kiện cố định giá trị tại hai đầu, và là điều kiện Neumann khi $\alpha_0 = \beta_0 = 0$, các điều kiện cố định hệ số góc.
:::

::: lean def:bvp-separated
:::

Các điều kiện tách còn lại, với cả hai hệ số khác không, thường được gọi là điều kiện Robin. Với thanh, $u'(1) + h u(1) = 0$ với $h > 0$ nói rằng đầu mút truyền nhiệt cho không khí với tốc độ tỉ lệ với nhiệt độ của nó. Các điều kiện tuần hoàn $y(a) = y(b)$ và $y'(a) = y'(b)$ không tách, vì mỗi điều kiện liên quan tới cả hai đầu. Chúng mô tả một vòng, nơi $a$ và $b$ là cùng một điểm.

Thanh là trường hợp đơn giản nhất. Hai bài toán khác từ cơ học có cùng dạng. Một dầm chịu tải dọc theo chiều dài của nó bị uốn thành một đường cong $y$ với $E I \, y'''' = w(t)$, trong đó $w$ là tải và $E I$ là độ cứng. Phương trình này có cấp bốn và cần hai điều kiện tại mỗi đầu: một dầm được ngàm phẳng vào tường có $y = y' = 0$ tại đó, và một dầm tựa trên một gối có $y = y'' = 0$. Một dây cáp treo giữa hai cột có hình dạng $y$ với $y'' = k \sqrt{1 + y'^2}$, trong đó $k$ là trọng lượng trên một đơn vị độ dài chia cho lực căng ngang. Độ cao của hai cột là hai điều kiện. Phương trình này phi tuyến, và @exr:bvp-cable chỉ ra rằng một đường dây xích $y = \frac1k \cosh\big( k(t - t_0) \big) + c$ là nghiệm của nó.

## Một nghiệm, không có nghiệm hoặc nhiều nghiệm

Với phương trình @eq:bvp-linear khi cho trước hai giá trị $y(a)$ và $y'(a)$, @thm:lvar-global cho đúng một nghiệm trên toàn bộ $[a, b]$. Với một bài toán biên thì không như vậy.

::: example ex:bvp-three-cases (Cùng một phương trình với các đầu mút khác nhau)
Xét $y'' + y = 0$ trên $[0, b]$ với $y(0) = 0$ và $y(b) = \beta$. Các nghiệm của phương trình là $y = c_1 \cos t + c_2 \sin t$, và $y(0) = 0$ cho $c_1 = 0$. Điều kiện thứ hai là $c_2 \sin b = \beta$.

1. Nếu $b$ không là bội của $\pi$, thì $c_2 = \beta / \sin b$, và có đúng một nghiệm.
2. Nếu $b = \pi$ và $\beta \ne 0$, điều kiện trở thành $0 = \beta$, và không có nghiệm.
3. Nếu $b = \pi$ và $\beta = 0$, mọi $c_2$ đều thỏa, và có vô số nghiệm $c_2 \sin t$.
:::

Phương trình là như nhau trong ba trường hợp, và nó có các hệ số trơn. Điều thay đổi là khoảng và dữ kiện. Với $b = \pi$, bài toán thuần nhất, với $\beta = 0$, có nghiệm khác không $\sin t$, và đó là chỗ hỏng. Mục tiếp theo chứng minh rằng đây là cách duy nhất mà một bài toán tuyến tính có thể thất bại.

Phương pháp của ví dụ dùng được cho mọi bài toán tuyến tính. Cho $y_1$, $y_2$ là một hệ nghiệm cơ bản của $L y = 0$ và cho $y_p$ là một nghiệm của $L y = g$. Mọi nghiệm của $L y = g$ có dạng $y = y_p + c_1 y_1 + c_2 y_2$, và hai điều kiện là hai phương trình tuyến tính cho $c_1$ và $c_2$. Vậy một bài toán biên tuyến tính thực chất là một hệ tuyến tính $2 \times 2$, và các nghiệm của nó là các nghiệm của hệ đó.

::: check chk:bvp-problems
1. Giải $y'' = 0$ trên $[0, 1]$ với $y(0) = 1$ và $y'(1) = 2$.
2. Với những $b > 0$ nào thì $y'' + 4y = 0$ với $y(0) = 0$ và $y(b) = 1$ có đúng một nghiệm?
3. Các điều kiện $y(0) = y(1)$ và $y'(0) = -y'(1)$ có tách không? Viết chúng thành hai dạng tuyến tính $B_1$, $B_2$.
:::
