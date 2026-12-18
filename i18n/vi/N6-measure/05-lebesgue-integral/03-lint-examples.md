---
title: Tổng và khối lượng điểm
source: content/N6-measure/05-lebesgue-integral/03-lint-examples.md
source_hash: "c1cca566"
translator: agent
reviewed_by: ""
---

Định nghĩa của tích phân dùng được trên mọi không gian độ đo, không chỉ trên đường thẳng. Trên tập $\mathbb{N} = \{1, 2, 3, \dots\}$ với độ đo đếm, mỗi điểm có độ đo $1$. Một hàm $a : \mathbb{N} \to [0, \infty]$ là một dãy, và diện tích dưới đồ thị của nó là một hàng các cột rộng $1$, như trong @fig:lint-counting. Vậy tích phân của $a$ phải là tổng của chuỗi $\sum a_n$.

::: figure fig:lint-counting {fig=n6-lint-counting width=0.8}
Dãy $a_n = 1/n^2$ xem như một hàm trên $\mathbb{N}$ với độ đo đếm. Mỗi điểm $n$ mang khối lượng $1$, được vẽ thành một cột rộng $1$ và cao $a_n$ với $n \le 12$. Tổng diện tích của mọi cột là $\sum a_n = \pi^2/6 \approx 1.645$.
:::

## Một công thức cho ba trường hợp

Nhắc lại độ đo $\mu = \sum_k w_k \delta_{x_k}$ của @ex:salg-measure-examples, với các điểm $x_k \in X$ và các trọng số $w_k \ge 0$: nó gán cho một tập $E$ tổng trọng số $\sum_{k : x_k \in E} w_k$ của các điểm nằm trong $E$.

::: proposition prop:lint-counting (Tích phân theo các khối lượng điểm)
Cho $X$ mang σ-đại số $\mathcal{P}(X)$, cho $x_1, x_2, \dots \in X$, cho $w_1, w_2, \dots \ge 0$, và cho $\mu = \sum_k w_k \delta_{x_k}$. Khi đó với mỗi $f : X \to [0, \infty]$
$$ \int f \, d\mu = \sum_k w_k \, f(x_k) . $$
Đặc biệt:

1. với độ đo đếm trên $\mathbb{N}$, $\int a \, d\mu = \sum_{n=1}^\infty a_n$;
2. với độ đo Dirac $\delta_x$, $\int f \, d\delta_x = f(x)$.
:::

::: proof
Với một hàm đơn giản $\varphi = \sum_i a_i \mathbf{1}_{A_i}$ ở dạng chuẩn, các tập $A_i$ rời nhau và phủ $X$, nên
$$ \int \varphi \, d\mu = \sum_i a_i \sum_{k : x_k \in A_i} w_k = \sum_k w_k \, \varphi(x_k) . $$
Bây giờ gọi $\varphi_n$ là các hàm bậc thang của $f$ (@thm:mfn-simple-approx). Theo @thm:lint-simple-increasing, $\int f \, d\mu = \lim_n \sum_k w_k \, \varphi_n(x_k)$. Các số hạng $b_{n,k} = w_k \varphi_n(x_k)$ không âm, tăng theo $n$, và tiến tới $w_k f(x_k)$. Với những số hạng như vậy, ta có thể đổi chỗ giới hạn và tổng, vì cả hai đều là cận trên đúng:
$$ \lim_n \sum_k b_{n,k} = \sup_n \sup_K \sum_{k \le K} b_{n,k} = \sup_K \sup_n \sum_{k \le K} b_{n,k} = \sup_K \sum_{k \le K} w_k f(x_k) . $$
Bước cuối dùng sự kiện rằng một tổng hữu hạn các dãy hội tụ thì hội tụ tới tổng các giới hạn. Vế phải là $\sum_k w_k f(x_k)$. Độ đo đếm trên $\mathbb{N}$ là trường hợp $x_k = k$ và $w_k = 1$, còn $\delta_x$ là trường hợp một điểm với trọng số $1$.
:::

Mọi σ-đại số ở đây đều là $\mathcal{P}(X)$, nên mỗi hàm đều đo được. Với một chuỗi các số hạng không âm, @thm:lint-additive là quy tắc $\sum (a_n + b_n) = \sum a_n + \sum b_n$, và @thm:lint-simple-increasing chứa sự kiện rằng các tổng riêng của $\sum a_n$ đạt tới tổng của nó: lấy $\varphi_N = a \mathbf{1}_{\{1, \dots, N\}}$ khi mọi $a_n$ đều hữu hạn.

## Ví dụ

Cho $\mu = \sum_{k \ge 1} 2^{-k} \delta_k$ trên $\mathbb{N}$. Đây là một xác suất, vì $\sum 2^{-k} = 1$. Nó là luật của số lần tung một đồng xu cân đối cho tới lần đầu ra mặt ngửa. Theo @prop:lint-counting,
$$ \int x \, d\mu(x) = \sum_{k=1}^\infty k \, 2^{-k} = 2 , \qquad \int x^2 \, d\mu(x) = \sum_{k=1}^\infty k^2 \, 2^{-k} = 6 . $$
Tích phân thứ nhất là thời gian chờ trung bình cho một lần ra mặt ngửa. Hàm $x \mapsto 2^x$ có tích phân $\sum_k 2^k 2^{-k} = \infty$.

Có thể cộng một khối lượng điểm với độ đo Lebesgue. Với $\mu = m + 3\delta_0$ trên các tập Borel của $\mathbb{R}$, mỗi hàm đơn giản có $\int \varphi \, d\mu = \int \varphi \, dm + 3 \varphi(0)$, theo @def:lint-simple-integral. Bổ đề chính mở rộng điều này cho mọi hàm đo được $f \ge 0$:
$$ \int f \, d(m + 3 \delta_0) = \int f \, dm + 3 f(0) . $$
Với $f = \mathbf{1}_{[0, 1]}$ kết quả là $1 + 3 = 4$. Tổng, tích phân trên các khoảng và giá trị tại các điểm là ba trường hợp của cùng một tích phân. Chính điều này cho phép xác suất xử lý các luật rời rạc, các luật có mật độ và các hỗn hợp của hai loại đó bằng một công thức.

::: check chk:lint-examples
1. Tính $\int f \, d\mu$ với $f(n) = 1/(n(n + 1))$ và độ đo đếm $\mu$ trên $\mathbb{N}$.
2. Tính $\int (x^2 + 1) \, d(\delta_1 + \delta_2)$.
3. Cho $\mu$ là độ đo đếm trên $\mathbb{R}$, với σ-đại số $\mathcal{P}(\mathbb{R})$. Chứng minh rằng $\int f \, d\mu = \infty$ khi $f > 0$ tại không đếm được điểm.
:::
