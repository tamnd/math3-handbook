---
title: "Cực tiểu mà không ergodic duy nhất"
source: content/N16-ergodic-theory/05-invariant-measures/08-uqe-not-unique.md
source_hash: "9fb2ce44"
translator: agent
reviewed_by: ""
---

Nếu một ánh xạ ergodic duy nhất có một độ đo bất biến dương trên mỗi tập mở khác rỗng, thì ánh xạ ấy là cực tiểu. Thật vậy, khi đó các trung bình của một hàm liên tục $f \ge 0$ với $f \ne 0$ dần tới $\int f \, d\mu > 0$ tại mỗi điểm, nên mỗi quỹ đạo ghé thăm mỗi tập mở khác rỗng. Ngược lại, có phải một ánh xạ cực tiểu chỉ có một độ đo bất biến? Với các phép quay của các nhóm compact và với các phép thế nguyên thủy thì đúng, nhưng nói chung thì không.

| | ergodic duy nhất | không ergodic duy nhất |
| --- | --- | --- |
| cực tiểu | các phép quay vô tỉ, các phép thế nguyên thủy | @thm:uqe-minimal-torus, @thm:uqe-minimal-subshift |
| không cực tiểu | $x \mapsto \frac x2$ trên $[0, 1]$ | $x \mapsto x^2$ trên $[0, 1]$, ánh xạ nhân đôi |

Hai định lý trong bảng không được chứng minh trong phần bài học. Lời giải của @exr:uqe-minimal-torus và @exr:uqe-minimal-subshift chứng minh chúng.

::: theorem thm:uqe-minimal-torus (Một tích lệch cực tiểu, phát biểu không chứng minh)
Có một số vô tỉ $\alpha$ và một ánh xạ liên tục $c : \mathbb{T} \to \mathbb{T}$ sao cho đồng phôi $F(x, y) = (x + \alpha, y + c(x))$ của $\mathbb{T}^2$ là cực tiểu và không ergodic duy nhất.
:::

Nguồn là [@furstenberg1961]. Lý do là một hàm đo được $g : \mathbb{T} \to \mathbb{T}$ có $g(x + \alpha) - g(x) = c(x)$ với hầu mọi $x$. Không bội $l g$ nào với $l \ne 0$ trùng hầu khắp nơi với một hàm liên tục. Khi đó $y - g(x)$ bất biến dưới $F$, và đồ thị của $g$, dời lên một hằng số, mang một độ đo ergodic. Với mỗi hằng số đây là một độ đo khác. Nhưng đồ thị ấy lởm chởm đến mức nó đến gần mỗi điểm của xuyến.

::: theorem thm:uqe-minimal-subshift (Một dịch con cực tiểu, phát biểu không chứng minh)
Có một tập đóng $X \subseteq \Sigma_2^{\pm}$ với $\sigma(X) = X$ sao cho $\sigma$ là cực tiểu trên $X$ và có ít nhất hai độ đo ergodic.
:::

Oxtoby đã xây dựng một dịch con như vậy [@oxtoby1952]. Cách xây dựng trong @exr:uqe-minimal-subshift là một cách khác. Nó bắt đầu với các từ $A_0 = 0$ và $B_0 = 1$ rồi lặp lại
$$ A_{i+1} = A_i A_i \dots A_i B_i , \qquad B_{i+1} = A_i B_i \dots B_i B_i $$ {#eq:uqe-oxtoby}
với $n_i$ từ bằng nhau trong mỗi hàng và một từ khác. Cả hai từ đều có mặt trong cả hai hàng, nên hệ là cực tiểu. Nhưng nếu $n_i$ tăng nhanh, thì các $A_i$ luôn có tỉ lệ nhỏ các chữ số một, còn các $B_i$ có tỉ lệ lớn.

::: pitfall pit:uqe-dense-orbits (Trù mật không phải là phân bố đều)
Với ánh xạ của @thm:uqe-minimal-torus mọi quỹ đạo đều trù mật, nhưng có hai quỹ đạo và một hàm liên tục mà các trung bình trên hai quỹ đạo ấy có giới hạn khác nhau.
:::

::: check chk:uqe-not-unique
1. Cho $T$ là ergodic duy nhất với độ đo $\mu$, và cho $K$ là tập đóng nhỏ nhất có $\mu(K) = 1$. Hãy chỉ ra rằng mỗi tập cực tiểu của $T$ bằng $K$.
2. Cho $n_i = 3$ trong @eq:uqe-oxtoby. Tìm tỉ lệ các chữ số một trong $A_1$, $B_1$, $A_2$ và $B_2$.
3. Cho $c(x) = g(x + \alpha) - g(x)$ với một $g$ liên tục. Vì sao $F$ không cực tiểu?
:::
