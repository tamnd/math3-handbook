---
title: "Phép nhúng không gian con"
source: content/C5-data-analysis/10-random-projections/05-jll-subspace.md
source_hash: "b2ebc8bd"
translator: agent
reviewed_by: ""
---

Bổ đề giữ hữu hạn khoảng cách, nhưng các phần dư $Xb - y$ của bình phương tối thiểu lấp đầy một không gian con. Trong mục này và mục sau, $n$ là số hàng của một ma trận cao, $V$ là một không gian con của $\mathbb{R}^n$ có số chiều $d$, và một ma trận ngẫu nhiên $S$ có cỡ $m \times n$.

## Định nghĩa

::: definition def:jll-subspace-embedding (Phép nhúng không gian con)
Cho $V$ là một không gian con của $\mathbb{R}^n$ và $0 < \varepsilon < 1$. Một ma trận $S$ cỡ $m \times n$ là một $\varepsilon$-**phép nhúng không gian con** cho $V$ khi
$$ (1 - \varepsilon) \lVert v \rVert^2 \le \lVert S v \rVert^2 \le (1 + \varepsilon) \lVert v \rVert^2 \quad \text{for every } v \in V . $$ {#eq:jll-embedding}
:::

::: lean def:jll-subspace-embedding
:::

Cho các cột của một ma trận $U$ cỡ $n \times d$ là một cơ sở trực chuẩn của $V$. Mỗi $v \in V$ có dạng $Uc$ với $\lVert v \rVert = \lVert c \rVert$, nên @eq:jll-embedding chặn các thương Rayleigh của $U^{\mathsf T} S^{\mathsf T} S U$. Theo @thm:rayleigh, nó đúng khi và chỉ khi các giá trị kỳ dị của $SU$ nằm trong $[\sqrt{1 - \varepsilon}, \sqrt{1 + \varepsilon}]$, tức là khi
$$ \lVert U^{\mathsf T} S^{\mathsf T} S U - I \rVert \le \varepsilon . $$ {#eq:jll-embedding-norm}

Bổ đề không áp dụng trực tiếp được, vì $V$ có vô hạn vectơ. Nhờ tính tuyến tính, chỉ cần giữ các vectơ đơn vị của $V$, chúng tạo thành một mặt cầu, và một tập hữu hạn xấp xỉ được mặt cầu đó.

## Lưới của mặt cầu

Cho $S^{d-1}$ là mặt cầu đơn vị của $\mathbb{R}^d$. Với $\rho > 0$, một tập $T \subseteq S^{d-1}$ là một $\rho$-lưới khi mỗi $y \in S^{d-1}$ nằm cách một $t \in T$ nào đó một khoảng nhỏ hơn $\rho$ (@def:cpt-epsilon-net).

::: theorem thm:jll-net (Lưới của mặt cầu)
Cho $d \ge 1$ và $\rho > 0$. Mặt cầu $S^{d-1}$ có một $\rho$-lưới $T \subseteq S^{d-1}$ với không quá $(1 + 2/\rho)^d$ điểm.
:::

::: proof
Gọi $T \subseteq S^{d-1}$ là tách rời khi $\lVert t - t' \rVert \ge \rho$ với mọi $t, t' \in T$ phân biệt. Khi đó các quả cầu mở $B(t, \rho/2)$ với $t \in T$ rời nhau, theo bất đẳng thức tam giác, và chúng nằm trong $B(0, 1 + \rho/2)$. Một quả cầu bán kính $r$ có thể tích $c_d r^d$, và
$$ \lvert T \rvert \, c_d \Big( \frac{\rho}{2} \Big)^d \le c_d \Big( 1 + \frac{\rho}{2} \Big)^d , \qquad \text{so} \qquad \lvert T \rvert \le \Big( 1 + \frac{2}{\rho} \Big)^d . $$
Thêm lần lượt từng điểm của mặt cầu trong khi tập vẫn tách rời. Theo cận này, quá trình này dừng, với một tập tách rời $T$ mà không thể thêm điểm nào vào. Khi đó mỗi $y \in S^{d-1}$ có $\lVert y - t \rVert < \rho$ với một $t \in T$ nào đó, nên $T$ là một $\rho$-lưới.
:::

::: lean thm:jll-net
:::

@fig:jll-net cho thấy một lưới của đường tròn.

::: figure fig:jll-net {fig=c5-jll-net width=0.9}
Một lưới của đường tròn đơn vị $S^1$ với $\rho = 0.5$: mười hai điểm cách đều, số điểm nhiều nhất mà các điểm kề nhau vẫn cách nhau ít nhất 0.5. Trái: các đĩa bán kính 0.5 quanh các điểm phủ đường tròn. Phải: các đĩa bán kính 0.25 không chồng lên nhau và nằm trong đĩa bán kính 1.25 (nét đứt), như trong chứng minh của @thm:jll-net.
:::

Với $d = 2$ và $\rho = \frac12$ định lý cho phép $5^2 = 25$ điểm, còn lưới của @fig:jll-net có 12 điểm. Lập luận thể tích lãng phí diện tích, nhưng chứng minh tiếp theo chỉ cần dạng $C^d$.

Một lưới kiểm soát được chuẩn của một ma trận đối xứng.

::: lemma lem:jll-net-norm (Chuẩn trên một lưới)
Cho $A$ là một ma trận đối xứng cỡ $d \times d$, và cho $T$ là một $\frac14$-lưới của $S^{d-1}$. Khi đó
$$ \lVert A \rVert \le 2 \max_{t \in T} \lvert t^{\mathsf T} A t \rvert . $$
:::

::: proof
Theo @thm:rayleigh, $\lVert A \rVert = \lvert y^{\mathsf T} A y \rvert$ với một vectơ đơn vị $y$ nào đó. Lấy $t \in T$ với $\lVert y - t \rVert < \frac14$. Khi đó
$$ y^{\mathsf T} A y - t^{\mathsf T} A t = (y - t)^{\mathsf T} A y + t^{\mathsf T} A (y - t) , $$
và mỗi số hạng có giá trị tuyệt đối không quá $\lVert y - t \rVert \, \lVert A \rVert \le \frac14 \lVert A \rVert$. Vậy $\lVert A \rVert = \lvert y^{\mathsf T} A y \rvert \le \lvert t^{\mathsf T} A t \rvert + \frac12 \lVert A \rVert$, và từ đó ta có cận cần chứng minh.
:::

::: lean lem:jll-net-norm
:::

## Ma trận ngẫu nhiên nhúng các không gian con

::: theorem thm:jll-subspace (Phép nhúng không gian con Gauss) {lean="none: chứng minh áp dụng cận đuôi khi bình phương thm:jll-chi-squared tại mỗi điểm của một lưới, và Mathlib không có phân phối khi bình phương"}
Cho $V$ là một không gian con của $\mathbb{R}^n$ có số chiều $d$, cho $0 < \varepsilon < 1$ và $0 < \delta < 1$, và cho
$$ m \ge \frac{24}{\varepsilon^2} \Big( d \ln 9 + \ln \frac{2}{\delta} \Big) . $$ {#eq:jll-subspace-rows}
Cho $G$ là một ma trận $m \times n$ có các phần tử độc lập theo phân phối chuẩn tắc, và cho $S = G/\sqrt{m}$. Khi đó với xác suất ít nhất $1 - \delta$, $S$ là một $\varepsilon$-phép nhúng không gian con cho $V$.
:::

::: proof
Cho $U$ như trên và $A = U^{\mathsf T} S^{\mathsf T} S U - I$, một ma trận đối xứng cỡ $d \times d$. Theo @eq:jll-embedding-norm ta phải chứng minh $\lVert A \rVert \le \varepsilon$. Lấy một $\frac14$-lưới $T$ của $S^{d-1}$ với không quá $9^d$ điểm (@thm:jll-net với $\rho = \frac14$).

Với $t \in T$ vectơ $Ut$ là một vectơ đơn vị của $\mathbb{R}^n$, và $t^{\mathsf T} A t = \lVert S U t \rVert^2 - 1 = Q/m - 1$, trong đó $Q = \lVert G U t \rVert^2 \sim \chi^2(m)$ theo @eq:jll-chi. Áp dụng @thm:jll-chi-squared với $\varepsilon/2$ thay cho $\varepsilon$. Vì $\varepsilon < 1$,
$$ \frac{(\varepsilon/2)^2}{2} - \frac{(\varepsilon/2)^3}{3} = \frac{\varepsilon^2}{8} - \frac{\varepsilon^3}{24} \ge \frac{\varepsilon^2}{8} - \frac{\varepsilon^2}{24} = \frac{\varepsilon^2}{12} , $$
nên $P(\lvert t^{\mathsf T} A t \rvert \ge \varepsilon/2) \le 2 e^{-m \varepsilon^2 / 24}$. Theo cận hợp trên $T$,
$$ P\Big( \max_{t \in T} \lvert t^{\mathsf T} A t \rvert \ge \frac{\varepsilon}{2} \Big) \le 2 \cdot 9^d e^{-m \varepsilon^2/24} \le \delta , $$
trong đó bước cuối là @eq:jll-subspace-rows. Ngoài biến cố này, @lem:jll-net-norm cho $\lVert A \rVert < 2 \cdot \varepsilon/2 = \varepsilon$.
:::

Đây là chứng minh của bổ đề, với $9^d$ điểm của một lưới thay cho $n$ điểm dữ liệu. Vậy $m$ tăng theo $d / \varepsilon^2$, và nó không phụ thuộc vào $n$. Chứng minh chỉ dùng cận đuôi @eq:jll-one-vector, nên các ma trận dấu nhúng các không gian con với cùng số hàng.

## Rượu vang

Dữ liệu của P. Cortez và các cộng sự gồm 1599 loại rượu vang đỏ từ Bồ Đào Nha, với 11 số đo của mỗi loại rượu và chất lượng của nó, một điểm số từ 0 đến 10 [@cortez2009]. Ma trận $[\mathbf{1} \ X \ y]$ có 13 cột với hạng đầy đủ, nên không gian cột $V$ của nó có số chiều $d = 13$.

Với $\varepsilon = 0.5$ và $\delta = 0.1$, @eq:jll-subspace-rows đòi $m = 3030$ hàng, nhiều hơn 1599 hàng của dữ liệu. @fig:jll-subspace cho thấy một ma trận Gauss làm được gì.

::: figure fig:jll-subspace {fig=c5-jll-subspace width=1}
13 giá trị kỳ dị của $SU$ theo $m$ với dữ liệu rượu vang, trong đó $S$ là $m$ hàng đầu của một ma trận Gauss (hạt giống 17), chia cho $\sqrt{m}$. Các đường đậm là giá trị kỳ dị lớn nhất và nhỏ nhất, và các đường cong nét đứt là $1 \pm \sqrt{13/m}$ từ định lý Gordon. Giá trị lớn nhất tiến sát đường cong trên tại $m = 20$ và $m = 120$, và giá trị nhỏ nhất rơi xuống dưới đường cong dưới tại $m = 780$. Định lý nói về các giá trị trung bình.
:::

Tại $m = 200$ các giá trị kỳ dị nằm giữa 0.784 và 1.216, nên $\varepsilon = 0.479$, số lớn hơn trong hai số $1 - 0.784^2$ và $1.216^2 - 1$. Tại $m = 800$ chúng nằm giữa 0.873 và 1.087, và $\varepsilon = 0.238$.

Ma trận $GU$ cỡ $m \times d$ có các phần tử độc lập theo phân phối chuẩn tắc. Với $m \ge d$, định lý Gordon nói rằng kỳ vọng của giá trị kỳ dị nhỏ nhất của nó ít nhất là $\sqrt{m} - \sqrt{d}$ và kỳ vọng của giá trị kỳ dị lớn nhất không quá $\sqrt{m} + \sqrt{d}$ [@vershynin2018]. Vậy $m$ gần $4d/\varepsilon^2$ là đủ về trung bình, và các hằng số 24 và $\ln 9$ là cái giá của lưới và của cận hợp.

::: check chk:jll-subspace
1. Vì sao chỉ cần kiểm tra @eq:jll-embedding cho các vectơ đơn vị của $V$?
2. Một $\rho$-lưới của $S^0 = \{-1, 1\}$ là gì, và @thm:jll-net cho cận nào với $d = 1$?
3. Cho $U$ có các cột trực chuẩn và cho $G$ có các phần tử độc lập theo phân phối chuẩn tắc. Vì sao các phần tử của $GU$ độc lập và có phân phối chuẩn tắc?
:::
