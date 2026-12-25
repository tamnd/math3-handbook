---
title: "Độ đo Hausdorff là thể tích"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/04-hcov-lebesgue.md
source_hash: "e2ccbbec"
translator: agent
reviewed_by: ""
---

Theo N6, trên $\mathbb{R}^n$ độ đo $\mathcal{H}^n$ bằng một hằng số nhân với độ đo Lebesgue. Mục này chứng minh rằng hằng số đó là $1$. Bất đẳng thức đẳng kính cho một nửa. Nửa kia cần các phép phủ không lãng phí.

## Lấp đầy một tập mở bằng các hình cầu

::: lemma lem:hcov-fill (Các hình cầu rời nhau lấp đầy một tập mở)
Cho $U \subset \mathbb{R}^n$ là một tập mở và $\delta > 0$. Có một số đếm được các hình cầu đóng rời nhau $\overline{B}_1, \overline{B}_2, \dots \subset U$ có đường kính không quá $\delta$ và thỏa mãn $\big| U \setminus \bigcup_j \overline{B}_j \big| = 0$.
:::

::: proof
*Kế hoạch.* Hữu hạn hình cầu rời nhau lấp đầy một phần cố định của $U$. Phần còn lại vẫn là một tập mở, nên ta lặp lại bước này.

*Bước 1.* Cho $0 < |U| < \infty$. Chọn một tập compact $K \subset U$ với $|K| \ge \frac12 |U|$. Mỗi điểm của $K$ là tâm của một hình cầu mở nằm trong $U$ có đường kính không quá $\delta$, và hữu hạn hình cầu trong số này phủ $K$. Theo phần 1 của @thm:ldiff-vitali-lemma, một số trong chúng, $B_1, \dots, B_k$, rời nhau và có $|K| \le 3^n \sum_i |B_i|$. Hãy thay mỗi $B_i$ bằng hình cầu đóng có cùng tâm và bán kính bằng một nửa. Các hình cầu đóng này rời nhau, chúng nằm trong $U$, và tổng thể tích của chúng ít nhất là $\theta |U|$ với $\theta = 2^{-n} \cdot 3^{-n} \cdot \tfrac12 > 0$.

*Bước 2.* Hữu hạn hình cầu đóng tạo thành một tập đóng, nên phần còn lại $U_1$ của $U$ là mở, và $|U_1| \le (1 - \theta) |U|$. Áp dụng bước 1 cho $U_1$, rồi cho phần còn lại $U_2$, và cứ thế. Sau $k$ vòng, thể tích còn lại không quá $(1 - \theta)^k |U|$. Số này tiến tới $0$, nên mọi hình cầu của mọi vòng gộp lại lấp đầy $U$, sai khác một tập có độ đo không. Nếu một phần còn lại nào đó có độ đo $0$ thì ta dừng.

*Bước 3.* Cho $|U| = \infty$. Một mặt cầu bán kính $k$ có độ đo $0$, vì nó nằm giữa các hình cầu có thể tích $\omega_n (k \pm \varepsilon)^n$. Vậy sai khác một tập có độ đo không, $U$ là hợp rời nhau của các tập mở $U \cap \{ k - 1 < |x| < k \}$ với $k = 1, 2, \dots$. Hãy lấp đầy từng tập trong số đó.
:::

@fig:hcov-fill cho thấy ba vòng. Số $\theta$ nhỏ, nhưng nó chỉ phụ thuộc vào $n$.

::: figure fig:hcov-fill {fig=n20-hcov-fill width=0.95}
Một tập mở hình chữ L có diện tích $3$ sau một, hai và ba vòng với các hình tròn không chồng lên nhau. Trong mỗi vòng, mỗi hình vuông của một lưới có phần trong nằm trong phần còn lại sẽ nhận hình tròn nội tiếp của nó, và mỗi vòng có một lưới mịn hơn. Phần diện tích còn lại nhỏ dần qua mỗi vòng.
:::

## Hằng số là 1

::: theorem thm:hcov-lebesgue (Độ đo Hausdorff và độ đo Lebesgue)
Với mọi tập $A \subset \mathbb{R}^n$ và mọi $\delta \in (0, \infty]$, ta có
$$ \mathcal{H}^n_\delta(A) = \mathcal{H}^n(A) = \mathcal{S}^n(A) = |A| . $$ {#eq:hcov-lebesgue}
:::

::: proof
*Cận dưới.* Cho các tập khác rỗng $U_j$ phủ $A$. Theo @thm:hcov-isodiametric, $|A| \le \sum_j |U_j| \le \sum_j \omega_n 2^{-n} (\operatorname{diam} U_j)^n$. Lấy cận dưới đúng trên các phép phủ, ta được $|A| \le \mathcal{H}^n_\delta(A) \le \mathcal{H}^n(A) \le \mathcal{S}^n(A)$, trong đó bất đẳng thức cuối là @prop:hcov-spherical.

*Tập có độ đo không.* Cho $|Z| = 0$. Khi đó $Z$ nằm trong một tập Borel có độ đo Lebesgue $0$, và $\mathcal{H}^n(Z) = 0$ theo phần 2 của @prop:haus-lebesgue-line. Vậy $\mathcal{S}^n(Z) \le 2^n \mathcal{H}^n(Z) = 0$.

*Cận trên.* Ta có thể giả sử $|A| < \infty$. Cho $\varepsilon > 0$, và cho $U \supset A$ là một tập mở có $|U| \le |A| + \varepsilon$. Với $\delta > 0$, hãy lấy các hình cầu $\overline{B}_j$ bán kính $r_j$ từ @lem:hcov-fill, và gọi $Z$ là phần còn lại của $U$. Khi đó
$$ \mathcal{S}^n_\delta(A) \le \mathcal{S}^n_\delta(Z) + \sum_j \omega_n r_j^n = \sum_j |\overline{B}_j| \le |U| \le |A| + \varepsilon . $$
Cho $\delta \to 0$ rồi $\varepsilon \to 0$, ta được $\mathcal{S}^n(A) \le |A|$.
:::

Điều này chứng minh điều mà N6 đã phát biểu: không có hằng số ở trước, $\mathcal{H}^n$ bằng $2^n / \omega_n$ lần độ đo Lebesgue. Đặc biệt, số $4/\pi$ của @sec:hcov-opening là cận dưới đúng trên mọi phép phủ một hình tròn diện tích $1$ bằng các tập nhỏ. Với $0 \le s < n$, đẳng thức thứ nhất trong @eq:hcov-lebesgue không còn đúng cho số chiều nhỏ hơn này: một hình cầu có $\mathcal{H}^s_\infty < \infty$ và $\mathcal{H}^s = \infty$.

::: example ex:hcov-square-cover (Phủ hình vuông đơn vị bằng các hình tròn)
Làm thế nào để phủ hình vuông $[0, 1]^2$ bằng các hình tròn có tổng diện tích gần bằng $1$? Hãy lấy một lưới các hình vuông nhỏ. Hình tròn ngoại tiếp một hình vuông cạnh $h$ có diện tích $\frac\pi2 h^2$, nên phủ mọi hình vuông nhỏ theo cách này tốn tất cả $\frac\pi2 = 1.571$.

Thay vào đó, bây giờ hãy đặt hình tròn nội tiếp vào mỗi hình vuông nhỏ. Các hình tròn này không chồng lên nhau, chúng lấp đầy phần $\frac\pi4$ của diện tích, và còn lại diện tích $1 - \frac\pi4 = 0.215$. Hãy đặt một lưới mịn hơn nhiều lên phần còn lại, và làm tương tự với các hình vuông nằm trong phần còn lại. Sau $k$ vòng, còn lại một diện tích gần $(1 - \frac\pi4)^k$. Hãy phủ nó bằng các hình vuông của một lưới cuối cùng và các hình tròn ngoại tiếp chúng. Các hình tròn của mọi vòng có tổng diện tích $1 + ( \frac\pi2 - 1 ) ( 1 - \frac\pi4 )^k$, với một sai số nhỏ tùy ý khi lưới mịn dần. Với $k = 0, 1, 2, 3$, tổng này là $1.571$, $1.122$, $1.026$ và $1.006$.
:::

Định lý cũng đúng bên trong một mặt phẳng. Cho $V \subset \mathbb{R}^n$ là một không gian con tuyến tính có số chiều $m$. Một phép đẳng cự từ $V$ lên $\mathbb{R}^m$ không làm thay đổi $\mathcal{H}^m$ theo @prop:haus-lipschitz, vì lấy giao của các tập của một phép phủ với $V$ không làm tăng đường kính của chúng. Vậy $\mathcal{H}^m$ trên $V$ là độ đo Lebesgue $m$ chiều. Chẳng hạn, $\mathcal{H}^1$ của một đoạn thẳng trong $\mathbb{R}^n$ là độ dài của nó.

::: check chk:hcov-lebesgue
1. Tìm $\mathcal{H}^2$ của mặt ngoài của một hình lập phương cạnh $1$. Tìm $\mathcal{H}^3$ của mặt ngoài này.
2. Tìm hằng số $\theta$ của chứng minh với $n = 2$. Theo ước lượng này, bao nhiêu vòng làm cho phần còn lại nhỏ hơn một nửa của $|U|$?
3. Chứng minh của @thm:hcov-lebesgue dùng bất đẳng thức đẳng kính ở đâu, và dùng bổ đề Vitali ở đâu?
:::
