---
title: "Định lý biểu diễn"
source: content/C5-data-analysis/11-kernel-methods/04-krn-representer.md
source_hash: "2a493673"
translator: agent
reviewed_by: ""
---

RKHS của hạch Gauss có số chiều vô hạn. Một phép khớp trong nó vẫn chỉ cần $n$ con số cho $n$ điểm dữ liệu, vì phần của một hàm trực giao với dữ liệu không thể giúp ích gì. Đây là **định lý biểu diễn**.

## Định lý

Cho $k$ là một hạch xác định dương trên $\mathcal{X}$ với RKHS $\mathcal{H} = \mathcal{H}_k$, và cho $x_1, \dots, x_n \in \mathcal{X}$ là các điểm dữ liệu. Một phép khớp chọn $f \in \mathcal{H}$ để cực tiểu hóa
$$ J(f) = L\big(f(x_1), \dots, f(x_n)\big) + \Omega\big(\lVert f \rVert_{\mathcal{H}}\big) , $$ {#eq:krn-penalized}
trong đó hàm mất mát $L \colon \mathbb{R}^n \to \mathbb{R}$ đo mức khớp với dữ liệu, có thể bao gồm các nhãn hoặc các biến đáp ứng, và $\Omega$ là một hàm không giảm trên $[0, \infty)$.

::: theorem thm:krn-representer (Định lý biểu diễn)
Cho $S$ là bao tuyến tính của $k(\cdot, x_1), \dots, k(\cdot, x_n)$ trong $\mathcal{H}$.

1. Với mỗi $f \in \mathcal{H}$ có $f_S \in S$ với $f_S(x_i) = f(x_i)$ với mọi $i$ và $J(f_S) \le J(f)$. Vậy nếu $J$ có một điểm cực tiểu thì nó có một điểm cực tiểu dạng $f = \sum_{i = 1}^n \alpha_i k(\cdot, x_i)$.
2. Nếu $\Omega$ tăng ngặt thì mọi điểm cực tiểu của $J$ đều nằm trong $S$.

Cả hai phần vẫn đúng khi hàm mất mát là $L(f(x_1) + \beta, \dots, f(x_n) + \beta)$ và cực tiểu được lấy theo $f$ và một hệ số chặn $\beta \in \mathbb{R}$.
:::

::: proof
Không gian con $S$ có số chiều hữu hạn, nên nó có một cơ sở trực chuẩn, và mỗi $f \in \mathcal{H}$ có một hình chiếu trực giao $f_S$ lên $S$ (@def:orthogonal-projection, @prop:orth-projection-formula). Hiệu $f - f_S$ trực giao với mỗi $k(\cdot, x_i)$, nên theo tính chất tái sinh $f(x_i) - f_S(x_i) = \langle f - f_S, k(\cdot, x_i) \rangle_{\mathcal{H}} = 0$. Số hạng mất mát là như nhau với $f$ và $f_S$. Theo định lý Pythagoras (@prop:orth-pythagoras), $\lVert f \rVert^2 = \lVert f_S \rVert^2 + \lVert f - f_S \rVert^2 \ge \lVert f_S \rVert^2$, nên $\Omega(\lVert f_S \rVert) \le \Omega(\lVert f \rVert)$. Điều này chứng minh phần 1. Nếu $f \notin S$ thì $\lVert f - f_S \rVert > 0$ và $\lVert f_S \rVert < \lVert f \rVert$. Với $\Omega$ tăng ngặt, điều này cho $J(f_S) < J(f)$, nên $f$ không phải là một điểm cực tiểu. Hệ số chặn $\beta$ chỉ xuất hiện trong hàm mất mát, và lập luận đúng với mỗi $\beta$ cố định.
:::

::: lean thm:krn-representer
:::

Trên $S$, bài toán có $n$ ẩn. Với $f = \sum_i \alpha_i k(\cdot, x_i)$, tính chất tái sinh cho
$$ f(x_j) = \sum_i \alpha_i k(x_j, x_i) = (K \alpha)_j , \qquad \lVert f \rVert_{\mathcal{H}}^2 = \sum_{i, l} \alpha_i \alpha_l \, k(x_i, x_l) = \alpha^{\mathsf T} K \alpha , $$ {#eq:krn-finite}
với ma trận Gram $K$ của dữ liệu. Phép khớp cần $K$ và không cần gì khác.

## Hồi quy ridge hạch

Cho dữ liệu là các cặp $(x_i, y_i)$ với $y_i \in \mathbb{R}$. **Hồi quy ridge hạch** với mức phạt $\lambda > 0$ cực tiểu hóa
$$ J(f) = \sum_{i = 1}^n \big(y_i - f(x_i)\big)^2 + \lambda \lVert f \rVert_{\mathcal{H}}^2 $$ {#eq:krn-ridge}
theo $f \in \mathcal{H}$. Ở đây $\Omega(t) = \lambda t^2$ tăng ngặt.

::: proposition prop:krn-ridge (Hồi quy ridge hạch dưới dạng đóng)
Bài toán @eq:krn-ridge có đúng một điểm cực tiểu, $\hat f = \sum_{i = 1}^n \alpha_i k(\cdot, x_i)$ với $\alpha = (K + \lambda I)^{-1} y$. Các giá trị khớp của nó là $K (K + \lambda I)^{-1} y$.
:::

::: proof
Ma trận $K + \lambda I$ xác định dương, vì $K$ nửa xác định dương, nên nó khả nghịch. Theo phần 2 của @thm:krn-representer, mọi điểm cực tiểu đều nằm trong $S$, và theo @eq:krn-finite, hàm mục tiêu trên $S$ là $J(\alpha) = \lVert y - K \alpha \rVert^2 + \lambda \alpha^{\mathsf T} K \alpha$. Đặt $\alpha^* = (K + \lambda I)^{-1} y$ và lấy $r \in \mathbb{R}^n$. Khai triển, và dùng $K (y - K \alpha^*) = \lambda K \alpha^*$,
$$ J(\alpha^* + r) = J(\alpha^*) - 2 r^{\mathsf T} K \big(y - (K + \lambda I) \alpha^*\big) + r^{\mathsf T} (K^2 + \lambda K) r = J(\alpha^*) + r^{\mathsf T} (K^2 + \lambda K) r \ge J(\alpha^*) . $$
Vậy $\hat f$ là một điểm cực tiểu. Nếu $r^{\mathsf T} (K^2 + \lambda K) r = 0$ thì $\lVert K r \rVert^2 = 0$ và $r^{\mathsf T} K r = 0$, nên $\sum_i r_i k(\cdot, x_i)$ có chuẩn 0 theo @eq:krn-finite, và hàm không thay đổi. Vậy điểm cực tiểu trong $\mathcal{H}$ là duy nhất. Các giá trị khớp là $K \alpha^*$.
:::

::: lean prop:krn-ridge
:::

Với hạch tuyến tính trên $\mathbb{R}^p$, $K = X X^{\mathsf T}$ và $\hat f(x) = x^{\mathsf T} X^{\mathsf T} (X X^{\mathsf T} + \lambda I)^{-1} y$. Theo một đẳng thức của @exr:krn-ridge-linear, nó bằng $x^{\mathsf T} (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T} y$, phép khớp của [[ridge-regression|hồi quy ridge]], mà C3 gọi là chỉnh hóa Tikhonov. Dạng thứ nhất giải một hệ cỡ $n$, dạng thứ hai giải một hệ cỡ $p$.

Trong thực hành, ta khớp các độ lệch $y_i - \bar y$ rồi cộng lại $\bar y$, để ở xa dữ liệu phép khớp Gauss tiến tới trung bình chứ không tiến tới 0.

::: algorithm alg:krn-ridge (Hồi quy ridge hạch)
Đầu vào: ma trận Gram $K$, các biến đáp ứng $y$, mức phạt $\lambda > 0$.
1. $m \leftarrow \bar y$
2. $L \leftarrow$ nhân tử Cholesky của $K + \lambda I$, với $K + \lambda I = L L^{\mathsf T}$
3. giải $L z = y - m \mathbf{1}$, rồi giải $L^{\mathsf T} \alpha = z$
4. trả về $\alpha$ và $m$; phép khớp tại $x$ là $m + \sum_i \alpha_i k(x, x_i)$
:::

Hàm `Ridge` của gói `kernel` làm theo thuật toán này. Nhân tử Cholesky tốn khoảng $n^3 / 3$ phép tính và ma trận chiếm $n^2$ con số. Đây là chi phí chính của các phương pháp hạch chính xác, và @sec:krn-random-features giảm chi phí này.

## Mức tiết kiệm nhiên liệu theo mã lực

Chương 2 đã khớp số dặm trên một galông của 392 xe trong Auto MPG có ghi mã lực [@quinlan1993]. Một đường thẳng để lại tổng bình phương phần dư 9385.9, và một spline hồi quy bậc ba với các nút tại 75, 93 và 125 mã lực để lại 7096.9 (@fig:linm-spline-fit). @fig:krn-ridge khớp cùng dữ liệu đó bằng @alg:krn-ridge với hạch Gauss, mức phạt $\lambda = 1$ và ba độ rộng, tính theo đơn vị mã lực. Trung bình là $\bar y = 23.446$.

::: figure fig:krn-ridge {fig=c5-krn-ridge width=0.95}
Các phép khớp ridge hạch Gauss của số dặm trên một galông theo mã lực cho 392 xe, với $\lambda = 1$. Độ rộng 2: đường cong bám sát các xe và dao động. Độ rộng 20 (nét đứt): đường cong giảm từ 33.2 tại 46 mã lực xuống 12.5 gần 206 và tăng lên 15.9 tại 230. Độ rộng 100: một đường uốn nhẹ từ 35.3 xuống 12.9 gần 187, kết thúc tại 14.4.
:::

| độ rộng $\sigma$ | tổng bình phương phần dư | sai số bình phương trung bình trên tập kiểm tra |
| --- | --- | --- |
| 2 | 6013.3 | 23.82 |
| 20 | 7057.8 | 20.67 |
| 100 | 7568.3 | 22.23 |

Tổng bình phương phần dư giảm khi độ rộng thu nhỏ. Để đánh giá các độ rộng một cách công bằng, ta chia ngẫu nhiên các xe (hạt giống 20261101) thành 294 xe để khớp và 98 xe để kiểm tra, rồi khớp lại trên 294 xe. Sai số kiểm tra nhỏ nhất với độ rộng 20, có phép khớp giống spline của Chương 2. Chương 6 của tập này chọn các tham số như vậy bằng kiểm định chéo.

Bản thân spline cũng là một phương pháp hạch. Kimeldorf và Wahba đã chứng minh rằng hàm $f$ trên $[a, b]$ cực tiểu hóa $\sum_i (y_i - f(x_i))^2 + \lambda \int_a^b f''(t)^2 \, dt$ là một spline bậc ba tự nhiên có các nút tại các điểm dữ liệu [@kimeldorf1971]. Mức phạt là bình phương chuẩn của một RKHS, sai khác một đường thẳng không bị phạt. Một phép khớp như vậy được gọi là một spline làm trơn.

::: check chk:krn-representer
1. Cho $n = 1$, $k(x_1, x_1) = 1$ và $y_1 = 3$. Hãy tìm phép khớp ridge hạch $\hat f(x_1)$ với $\lambda = 1$ và với $\lambda = 2$.
2. Vì sao @thm:krn-representer không cho một điểm cực tiểu duy nhất khi $\Omega$ là hằng?
3. Với hạch Gauss, phép khớp $m + \sum_i \alpha_i k(x, x_i)$ tiến tới đâu khi $x$ đi ra xa mọi điểm dữ liệu?
:::
