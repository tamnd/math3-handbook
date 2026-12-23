---
title: "Định lý Cochran"
source: content/P2-statistics/12-normal-linear-model/06-nlm-cochran.md
source_hash: "577adc0a"
translator: agent
reviewed_by: ""
---

Tổng bình phương toàn phần $\lVert\mathbf{Z}\rVert^2 = \mathbf{Z}^{\mathsf T}I\mathbf{Z}$ của một vectơ chuẩn tắc thường được tách thành nhiều phần, mỗi phần ứng với một nguồn biến thiên trong dữ liệu. **Định lý Cochran** cho một phép thử bằng cách đếm: nếu các hạng của các phần có tổng bằng $n$, thì các phần độc lập và có phân phối khi bình phương. Không cần kiểm tra tích ma trận nào.

## Định lý

::: theorem thm:nlm-cochran (Định lý Cochran)
Gọi $\mathbf{Z}$ là một vectơ chuẩn tắc trong $\mathbb{R}^n$, và $A_1, \dots, A_k$ là các ma trận đối xứng $n \times n$ với
$$ A_1 + A_2 + \dots + A_k = I_n , \qquad r_i = \operatorname{rank} A_i . $$
Nếu $r_1 + r_2 + \dots + r_k = n$, thì:

1. mỗi $A_i$ thỏa $A_i^2 = A_i$, và $A_iA_j = 0$ với $i \ne j$;
2. các dạng $Q_i = \mathbf{Z}^{\mathsf T}A_i\mathbf{Z}$ độc lập, và $Q_i \sim \chi^2(r_i)$.

Ngược lại, nếu mọi $A_i$ thỏa $A_i^2 = A_i$, thì $r_1 + \dots + r_k = n$.
:::

::: proof
Gọi $L_i$ là không gian cột của $A_i$, một không gian con có số chiều $r_i$. Với mọi $\mathbf{x} \in \mathbb{R}^n$,
$$ \mathbf{x} = I_n\mathbf{x} = A_1\mathbf{x} + \dots + A_k\mathbf{x} , \qquad A_i\mathbf{x} \in L_i , $$ {#eq:nlm-cochran-split}
nên $\mathbb{R}^n = L_1 + \dots + L_k$. Các số chiều có tổng bằng $n = \dim\mathbb{R}^n$, nên tổng là tổng trực tiếp theo @thm:inv-direct-sum-many: mọi vectơ có đúng một phân tích $\mathbf{x} = \mathbf{x}_1 + \dots + \mathbf{x}_k$ với $\mathbf{x}_i \in L_i$.

Cố định $j$ và một vectơ $\mathbf{x} \in L_j$. Một phân tích của $\mathbf{x}$ có $\mathbf{x}$ ở vị trí $j$ và $\mathbf{0}$ ở các vị trí khác. Một phân tích khác là @eq:nlm-cochran-split. Theo tính duy nhất, $A_j\mathbf{x} = \mathbf{x}$ và $A_i\mathbf{x} = \mathbf{0}$ với $i \ne j$. Bây giờ gọi $\mathbf{y}$ là một vectơ bất kỳ và áp dụng điều này cho $\mathbf{x} = A_j\mathbf{y} \in L_j$: ta được $A_jA_j\mathbf{y} = A_j\mathbf{y}$ và $A_iA_j\mathbf{y} = \mathbf{0}$. Điều này đúng với mọi $\mathbf{y}$, và nó chứng minh phần 1.

Theo phần 1, mỗi $A_i$ là một ma trận đối xứng với $A_i^2 = A_i$, nên $Q_i \sim \chi^2(r_i)$ theo @thm:nlm-idempotent-chi-squared. Nó cũng là ma trận chiếu lên $L_i$ (@prop:orth-projection-matrix), và $A_iA_j = 0$ làm $L_j$ trực giao với $L_i$, như trong chứng minh của @prop:nlm-craig. Khi đó các vectơ $A_1\mathbf{Z}, \dots, A_k\mathbf{Z}$ độc lập theo @cor:sdist-independent-projections, và các độ dài bình phương $Q_i = \lVert A_i\mathbf{Z}\rVert^2$ cũng vậy. Điều này chứng minh phần 2.

Với chiều ngược lại, hạng của một ma trận chiếu bằng [[trace|vết]] của nó (@thm:sdist-projection-chi-squared). Vậy $\sum_i r_i = \sum_i \operatorname{tr}A_i = \operatorname{tr}I_n = n$.
:::

::: lean thm:nlm-cochran
:::

Chứng minh chỉ dùng đại số tuyến tính cho đến bước cuối. Tính cộng tính của hạng buộc các phần nằm trong các không gian con đôi một trực giao, và rồi phân phối chuẩn làm các phần trực giao trở nên độc lập. @fig:nlm-cochran vẽ phép tách này.

::: figure fig:nlm-cochran {fig=p2-nlm-cochran width=1}
Phép tách Cochran cho một bố trí một nhân tố với $k = 3$ nhóm, mỗi nhóm 4 phần tử, nên $n = 12$. Không gian $\mathbb{R}^{12}$ là tổng trực tiếp trực giao của đường thẳng của $\mathbf{1}$ (số chiều 1), không gian các hiệu ứng nhóm trực giao với $\mathbf{1}$ (số chiều 2) và không gian các độ lệch trong nhóm (số chiều 9). Độ dài bình phương của vectơ dữ liệu tách theo cùng cách thành ba tổng bình phương độc lập.
:::

## Điều kiện về hạng

Không thể bỏ điều kiện $\sum_i r_i = n$. Lấy $k = 2$ và $A_1 = A_2 = \frac12 I_n$. Hai ma trận có tổng bằng $I_n$, nhưng mỗi ma trận có hạng $n$, nên tổng các hạng là $2n$. Các dạng $Q_1 = Q_2 = \frac12\lVert\mathbf{Z}\rVert^2$ bằng nhau, nên chúng không độc lập, và $\frac12\chi^2(n)$ không phải là một phân phối khi bình phương.

Các hạng của những ma trận đối xứng có tổng bằng $I_n$ luôn có tổng ít nhất bằng $n$, vì các không gian cột phải sinh ra $\mathbb{R}^n$. Định lý nói rằng tổng nhỏ nhất có thể buộc ra cấu trúc tốt nhất có thể.

## Dạng không trung tâm

Phần lớn các ứng dụng có dữ liệu $\mathbf{Y} \sim \mathcal{N}_n(\boldsymbol{\mu}, \sigma^2 I_n)$ thay vì một vectơ chuẩn tắc. Đặt $\mathbf{Y} = \boldsymbol{\mu} + \sigma\mathbf{Z}$. Dưới các điều kiện của @thm:nlm-cochran, các vectơ $A_i\mathbf{Y} = A_i\boldsymbol{\mu} + \sigma A_i\mathbf{Z}$ vẫn độc lập, vì chúng là hàm của các vectơ độc lập $A_i\mathbf{Z}$. Theo phần 4 của @prop:nlm-noncentral-mean,
$$ \frac{\mathbf{Y}^{\mathsf T}A_i\mathbf{Y}}{\sigma^2} \sim \chi^2\Big(r_i, \frac{\boldsymbol{\mu}^{\mathsf T}A_i\boldsymbol{\mu}}{\sigma^2}\Big) , \qquad i = 1, \dots, k , $$ {#eq:nlm-cochran-noncentral}
và các dạng này độc lập. Một phần là trung tâm đúng khi $A_i\boldsymbol{\mu} = \mathbf{0}$, tức là khi kỳ vọng không có thành phần nào trong $L_i$.

## Hai phép tách

Với hai mô hình tuyến tính lồng nhau có các không gian cột $L_0 \subset L$, với số chiều $p_0 < p$, gọi $P_0$ và $H$ là các ma trận mũ. Khi đó
$$ I_n = P_0 + (H - P_0) + (I_n - H) , $$ {#eq:nlm-three-pieces}
với các hạng $p_0$, $p - p_0$ và $n - p$, có tổng bằng $n$. Ma trận ở giữa chiếu lên phần của $L$ trực giao với $L_0$, và $\mathbf{Y}^{\mathsf T}(H - P_0)\mathbf{Y} = \lVert\hat{\mathbf{y}} - \hat{\mathbf{y}}_0\rVert^2$ là cạnh góc vuông của tam giác trong @fig:nlm-opening. @sec:nlm-f-test xây dựng kiểm định $F$ từ phép tách này.

::: example ex:nlm-one-way-cochran (Bố trí một nhân tố)
Lấy $k$ nhóm, nhóm $i$ có $n_i$ quan sát, $n = \sum_i n_i$, và $Y_{ij} = \mu_i + \varepsilon_{ij}$ với các sai số $\mathcal{N}(0, \sigma^2)$ độc lập. Gọi $L_0$ là đường thẳng của $\mathbf{1}$ và $L$ là không gian sinh bởi $k$ cột chỉ thị nhóm. Khi đó @eq:nlm-three-pieces là phép tách
$$ \sum_{i,j} Y_{ij}^2 = n\bar{Y}^2 + \sum_i n_i(\bar{Y}_i - \bar{Y})^2 + \sum_{i,j}(Y_{ij} - \bar{Y}_i)^2 , $$
với các hạng $1$, $k - 1$ và $n - k$. Phần cuối luôn là trung tâm: $\frac{1}{\sigma^2}\sum_{i,j}(Y_{ij} - \bar Y_i)^2 \sim \chi^2(n - k)$. Phần giữa là trung tâm khi mọi $\mu_i$ bằng nhau. Nếu không, theo @eq:nlm-cochran-noncentral, nó có tham số không trung tâm $\frac{1}{\sigma^2}\sum_i n_i(\mu_i - \bar\mu)^2$, trong đó $\bar\mu = \frac1n\sum_i n_i\mu_i$. Tỉ số của hai phần, mỗi phần chia cho hạng của nó, là thống kê $F$ của [[one-way-anova|phân tích phương sai một nhân tố]], và phép tách của hai phần cuối là @thm:anova-decomposition. Chương 11 đã chứng minh trực tiếp phân phối của chúng (@thm:anova-f-null).
:::

William Cochran công bố định lý vào năm 1934, trong một bài báo về phân phối của các dạng toàn phương của các biến chuẩn, với ứng dụng vào phân tích hiệp phương sai [@cochran1934]. Fisher đã dùng những phép tách như vậy trong phân tích phương sai, chủ đề chiếm hai chương trong cuốn sách năm 1925 của ông [@fisher1925]. Cochran đưa ra lý do tổng quát vì sao chúng đúng.

::: check chk:nlm-cochran
1. Một phép tách của $\mathbb{R}^{20}$ có ba phần đối xứng với các hạng 1, 4 và 15. Ba dạng có phân phối gì khi $\mathbf{Z}$ chuẩn tắc?
2. Ba ma trận đối xứng với các hạng 2, 2 và 2 có thể có tổng bằng $I_5$ không? Chúng có thể thỏa kết luận của định lý không?
3. Trong @ex:nlm-one-way-cochran với $k = 4$ nhóm, mỗi nhóm 6 phần tử, hãy cho ba hạng.
:::
