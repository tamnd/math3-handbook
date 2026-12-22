---
title: Ước lượng bình phương tối thiểu
source: content/P2-statistics/10-least-squares-regression/03-ols-estimator.md
source_hash: "f53b81e9"
translator: agent
reviewed_by: ""
---

Đường bình phương tối thiểu của @sec:ols-line cực tiểu hóa một tổng bình phương. Cùng ý tưởng đó dùng được cho mọi ma trận thiết kế. Ở dạng ma trận, tổng bình phương là bình phương độ dài của một vectơ, và điểm cực tiểu là một phép chiếu trực giao, như trong A1. Mục này viết ra ước lượng, đặt tên cho ma trận của phép chiếu, và liệt kê các tính chất của nó.

## Ước lượng

::: definition def:ols-estimator (Ước lượng bình phương tối thiểu)
Trong mô hình của @def:ols-linear-model, **ước lượng bình phương tối thiểu** của $\boldsymbol{\beta}$ là vectơ $\hat{\boldsymbol{\beta}}$ cực tiểu hóa
$$ S(\mathbf{b}) = \lVert \mathbf{Y} - X\mathbf{b} \rVert^2 = \sum_{i=1}^n (Y_i - \mathbf{x}_i^{\mathsf T}\mathbf{b})^2 , \qquad \mathbf{b} \in \mathbb{R}^p . $$
:::

::: lean def:ols-estimator
:::

Định nghĩa đòi hỏi một điểm cực tiểu. Định lý dưới đây nói rằng điểm đó tồn tại, duy nhất, và cách tính nó.

::: theorem thm:ols-estimator-formula (Ước lượng bình phương tối thiểu)
Cho $X$ là một ma trận $n \times p$ có hạng $p$. Với mỗi $\mathbf{Y}$, hàm $S$ có đúng một điểm cực tiểu, tại
$$ \hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{Y} . $$ {#eq:ols-estimator}
Vectơ $X\hat{\boldsymbol{\beta}}$ là hình chiếu trực giao của $\mathbf{Y}$ lên không gian cột $C(X)$, và $X^{\mathsf T}(\mathbf{Y} - X\hat{\boldsymbol{\beta}}) = \mathbf{0}$.
:::

::: proof
Ma trận $X^{\mathsf T}X$ khả nghịch theo @thm:ata-invertible, nên $\hat{\boldsymbol{\beta}}$ được xác định. Nó là nghiệm của hệ phương trình chuẩn $X^{\mathsf T}X\hat{\boldsymbol{\beta}} = X^{\mathsf T}\mathbf{Y}$, nên $X^{\mathsf T}(\mathbf{Y} - X\hat{\boldsymbol{\beta}}) = \mathbf{0}$. Cho $\mathbf{b} \in \mathbb{R}^p$. Viết $\mathbf{Y} - X\mathbf{b} = (\mathbf{Y} - X\hat{\boldsymbol{\beta}}) + X(\hat{\boldsymbol{\beta}} - \mathbf{b})$. Số hạng chéo của bình phương độ dài là
$$ 2(\hat{\boldsymbol{\beta}} - \mathbf{b})^{\mathsf T}X^{\mathsf T}(\mathbf{Y} - X\hat{\boldsymbol{\beta}}) = 0 , $$
nên
$$ S(\mathbf{b}) = S(\hat{\boldsymbol{\beta}}) + \lVert X(\hat{\boldsymbol{\beta}} - \mathbf{b}) \rVert^2 \ge S(\hat{\boldsymbol{\beta}}) . $$
Đẳng thức xảy ra khi và chỉ khi $X(\hat{\boldsymbol{\beta}} - \mathbf{b}) = \mathbf{0}$. Vì các cột của $X$ độc lập, điều này có nghĩa là $\mathbf{b} = \hat{\boldsymbol{\beta}}$. Vectơ $\mathbf{Y} - X\hat{\boldsymbol{\beta}}$ trực giao với mọi cột của $X$, nên $X\hat{\boldsymbol{\beta}}$ là hình chiếu trực giao của $\mathbf{Y}$ lên $C(X)$ (@prop:lsq-projection).
:::

::: lean thm:ols-estimator-formula
:::

Trên dữ liệu quan sát được $\mathbf{y}$, giá trị ước lượng $\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{y}$ là nghiệm bình phương tối thiểu của $X\mathbf{b} = \mathbf{y}$ theo nghĩa của A1 (@thm:least-squares-unique). Điều mới ở đây là góc nhìn. Trước khi thấy dữ liệu, $\hat{\boldsymbol{\beta}}$ là một vectơ ngẫu nhiên, một [[estimator|ước lượng]] của $\boldsymbol{\beta}$, và ta có thể hỏi về phân phối của nó. Định nghĩa không dùng đến xác suất: ước lượng bình phương tối thiểu được định nghĩa với mọi dữ liệu. Mô hình xuất hiện ở @sec:ols-moments, nơi nó đem lại cho ước lượng các tính chất của nó.

Với mô hình đơn, @eq:ols-estimator cho lại @eq:ols-line. Chương 12 chứng minh rằng khi sai số có phân phối chuẩn, ước lượng bình phương tối thiểu cũng là ước lượng hợp lý cực đại của $\boldsymbol{\beta}$ (@def:mle-mle).

## Ma trận mũ

::: definition def:ols-hat-matrix (Ma trận mũ)
**Ma trận mũ** của một ma trận thiết kế $X$ có hạng $p$ là ma trận $n \times n$
$$ H = X(X^{\mathsf T}X)^{-1}X^{\mathsf T} . $$
:::

::: lean def:ols-hat-matrix
:::

Tên gọi đến từ công thức $\hat{\mathbf{Y}} = H\mathbf{Y}$: ma trận $H$ đội chiếc mũ lên $\mathbf{Y}$. Nó là ma trận của phép chiếu trực giao lên $C(X)$, và chỉ phụ thuộc vào không gian con đó (@prop:orth-projection-matrix).

::: definition def:ols-fitted-residual (Giá trị khớp và phần dư)
Các **giá trị khớp** là các phần tử của $\hat{\mathbf{Y}} = X\hat{\boldsymbol{\beta}} = H\mathbf{Y}$. Các phần dư là các phần tử của $\mathbf{e} = \mathbf{Y} - \hat{\mathbf{Y}} = (I - H)\mathbf{Y}$. Tổng bình phương phần dư là $\operatorname{RSS} = \lVert \mathbf{e} \rVert^2 = \sum_i e_i^2$.
:::

::: lean def:ols-fitted-residual
:::

Các [[residual|phần dư]] $e_i$ không phải là các sai số $\varepsilon_i$. Các sai số là khoảng cách đến đường thẳng thật và không quan sát được. Các phần dư là khoảng cách đến đường khớp và được tính từ dữ liệu.

::: proposition prop:ols-hat-properties (Các tính chất của ma trận mũ)
Cho $X$ là một ma trận $n \times p$ có hạng $p$, và $H$ là ma trận mũ của nó. Khi đó

1. $H^{\mathsf T} = H$ và $H^2 = H$;
2. $HX = X$ và $(I - H)X = 0$;
3. $\operatorname{tr} H = p$ và $\operatorname{tr}(I - H) = n - p$;
4. $X^{\mathsf T}\mathbf{e} = \mathbf{0}$ và $\hat{\mathbf{Y}}^{\mathsf T}\mathbf{e} = 0$; nếu $X$ có một cột hệ số chặn thì tổng các phần dư bằng 0.
:::

::: proof
Ma trận $X^{\mathsf T}X$ đối xứng, nên nghịch đảo của nó cũng vậy, và $H^{\mathsf T} = X(X^{\mathsf T}X)^{-1}X^{\mathsf T} = H$. Tiếp theo,
$$ H^2 = X(X^{\mathsf T}X)^{-1}(X^{\mathsf T}X)(X^{\mathsf T}X)^{-1}X^{\mathsf T} = H , \qquad HX = X(X^{\mathsf T}X)^{-1}X^{\mathsf T}X = X . $$
Với vết, $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ cho $\operatorname{tr} H = \operatorname{tr}\big((X^{\mathsf T}X)^{-1}X^{\mathsf T}X\big) = \operatorname{tr} I_p = p$, và $\operatorname{tr}(I - H) = n - p$. Cuối cùng $X^{\mathsf T}\mathbf{e} = X^{\mathsf T}(I - H)\mathbf{Y} = \big((I - H)X\big)^{\mathsf T}\mathbf{Y} = \mathbf{0}$, và $\hat{\mathbf{Y}}^{\mathsf T}\mathbf{e} = \hat{\boldsymbol{\beta}}^{\mathsf T}X^{\mathsf T}\mathbf{e} = 0$. Nếu cột đầu tiên của $X$ là $\mathbf{1}$ thì phần tử đầu tiên của $X^{\mathsf T}\mathbf{e}$ là $\sum_i e_i = 0$.
:::

::: lean prop:ols-hat-properties
:::

Vậy vectơ dữ liệu tách thành hai phần trực giao, $\mathbf{Y} = \hat{\mathbf{Y}} + \mathbf{e}$, với $\hat{\mathbf{Y}}$ thuộc $C(X)$ và $\mathbf{e}$ trực giao với nó. Theo định lý Pythagore,
$$ \lVert \mathbf{Y} \rVert^2 = \lVert \hat{\mathbf{Y}} \rVert^2 + \lVert \mathbf{e} \rVert^2 . $$ {#eq:ols-pythagoras}
Hạng của $H$ là $p$, số chiều của $C(X)$, và hạng của $I - H$ là $n - p$. Hai số này trở lại dưới dạng bậc tự do ở @sec:ols-inference.

::: example ex:ols-three-points (Ba điểm trong không gian)
Lấy $n = 3$, các cột $\mathbf{1} = (1, 1, 1)$ và $\mathbf{x} = (1, 2, 3)$, và $\mathbf{y} = (1, 3, 2)$. Khi đó
$$ X^{\mathsf T}X = \begin{bmatrix} 3 & 6 \\ 6 & 14 \end{bmatrix} , \qquad (X^{\mathsf T}X)^{-1} = \frac16 \begin{bmatrix} 14 & -6 \\ -6 & 3 \end{bmatrix} , \qquad X^{\mathsf T}\mathbf{y} = \begin{bmatrix} 6 \\ 13 \end{bmatrix} , $$
nên $\hat{\boldsymbol{\beta}} = \frac16 (84 - 78, \, -36 + 39) = (1, 0.5)$. Các giá trị khớp là $\hat{\mathbf{y}} = (1.5, 2, 2.5)$ và các phần dư là $\mathbf{e} = (-0.5, 1, -0.5)$. Tổng các phần dư bằng 0, và $\mathbf{e} \cdot \mathbf{x} = -0.5 + 2 - 1.5 = 0$. Các bình phương độ dài thỏa mãn $14 = 12.5 + 1.5$, đúng như @eq:ols-pythagoras nói. Đường chéo của $H$ là $(\frac56, \frac13, \frac56)$, có tổng $2 = p$.
:::

@fig:ols-geometry vẽ ví dụ này trong $\mathbb{R}^3$. Các cột của $X$ sinh ra một mặt phẳng. Vectơ khớp là chân đường vuông góc hạ từ $\mathbf{y}$ xuống mặt phẳng, và phần dư là đường vuông góc đó.

::: figure fig:ols-geometry {fig=p2-ols-geometry width=0.8}
Bình phương tối thiểu trong $\mathbb{R}^3$ cho @ex:ols-three-points. Mặt phẳng là không gian cột của $X$, sinh bởi $\mathbf{1}$ và $\mathbf{x}$. Vectơ khớp $\hat{\mathbf{y}} = H\mathbf{y}$ nằm trong mặt phẳng, và phần dư $\mathbf{e}$ vuông góc với mặt phẳng.
:::

::: pitfall pit:ols-inverse (Đừng tính ma trận nghịch đảo)
Công thức @eq:ols-estimator dành cho chứng minh. Một chương trình lập $X^{\mathsf T}X$ rồi nghịch đảo nó sẽ mất khoảng gấp đôi số chữ số cần thiết. @sec:ols-computing giải thích vì sao và đưa ra một phương pháp tốt hơn.
:::

::: check chk:ols-estimator
1. Với lò xo của @ex:ols-spring, tính $X^{\mathsf T}X$ và $X^{\mathsf T}\mathbf{y}$, và kiểm tra rằng @eq:ols-estimator cho $(1.3, 0.9)$.
2. Vì sao $(I - H)^2 = I - H$?
3. Một ma trận thiết kế có 20 hàng và 4 cột. $\operatorname{tr} H$ và trung bình các phần tử đường chéo của $H$ bằng bao nhiêu?
:::
