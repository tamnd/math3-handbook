---
title: Quá trình điểm
source: content/P4-stochastic-processes/05-poisson-processes/02-ppp-point-processes.md
source_hash: "0c3809d3"
translator: agent
reviewed_by: ""
---

Một danh sách các điểm có một thứ tự, và thứ tự đó không có ý nghĩa gì ở đây. Các số đếm $N(A)$ của các điểm trong các tập $A$ giữ lại những gì quan trọng. Chúng cũng xử lý được trường hợp hai điểm ở cùng một chỗ.

::: definition def:ppp-point-process (Quá trình điểm)
Cho $S$ là một không gian Ba Lan khác rỗng với các tập Borel $\mathcal{B}(S)$. Cho $\kappa$ là một biến ngẫu nhiên nhận giá trị trong $\{0, 1, 2, \ldots\} \cup \{\infty\}$, và cho $X_1, X_2, \ldots$ là các phần tử ngẫu nhiên của $S$ trên cùng một không gian xác suất. Đặt
$$ N(A) = \sum_{i=1}^{\kappa} \mathbf{1}_A(X_i) , \qquad A \in \mathcal{B}(S) . $$ {#eq:ppp-counts}
Giả sử có các tập Borel $S_1 \subseteq S_2 \subseteq \cdots$ với $\bigcup_n S_n = S$ và $N(S_n) < \infty$ hầu chắc chắn với mỗi $n$. Khi đó họ $N = (N(A))_{A \in \mathcal{B}(S)}$ là một **quá trình điểm** trên $S$, và $X_1, \ldots, X_\kappa$ là các điểm của nó.
:::

::: lean def:ppp-point-process
:::

Với mỗi $\omega$, ánh xạ $A \mapsto N(A)$ là một tổng các khối lượng điểm đơn vị $\sum_{i \le \kappa} \delta_{X_i}$, nên nó là một độ đo. Một quá trình điểm là một độ đo đếm ngẫu nhiên. Với một hàm đo được $f \colon S \to [0, \infty]$, tích phân là tổng lấy trên các điểm,
$$ \int f \, dN = \sum_{i=1}^{\kappa} f(X_i) , $$ {#eq:ppp-integral}
và nó là một biến ngẫu nhiên nhận giá trị trong $[0, \infty]$. Các tập $S_n$ cho phép có vô hạn điểm tất cả, chẳng hạn trên $\mathbb{R}$, nhưng chỉ hữu hạn điểm trong mỗi mảnh.

## Các số đếm xác định phân phối

Theo ngôn ngữ của Chương 1, $N$ là một quá trình ngẫu nhiên. Tập chỉ số của nó không phải là một tập các thời điểm mà là họ $\mathcal{B}(S)$, và không gian trạng thái của nó là $E = \{0, 1, 2, \ldots\} \cup \{\infty\}$. Vậy phân phối của nó là một xác suất trên $E^{\mathcal{B}(S)}$. Phiếm hàm Laplace của $N$ là ánh xạ
$$ L_N(f) = \mathbb{E}\Big[\exp\Big(-\int f \, dN\Big)\Big] , \qquad f \colon S \to [0, \infty] \text{ đo được} , $$ {#eq:ppp-laplace-functional}
với quy ước $e^{-\infty} = 0$.

::: proposition prop:ppp-law (Các số đếm trên các tập rời nhau xác định phân phối) {lean="none: chứng minh rằng các số đếm trên hữu hạn tập xác định phân phối cần một lập luận hệ pi trên không gian các độ đo, một lập luận dài mà Lean chưa có"}
Cho $N$ và $N'$ là các quá trình điểm trên $S$, có thể trên các không gian xác suất khác nhau. Các khẳng định sau là tương đương:

1. hai quá trình $N$ và $N'$ có cùng phân phối;
2. với mọi $k$ và mọi tập Borel rời nhau $A_1, \ldots, A_k$, các vectơ $(N(A_1), \ldots, N(A_k))$ và $(N'(A_1), \ldots, N'(A_k))$ có cùng phân phối;
3. ta có $L_N(f) = L_{N'}(f)$ với mỗi hàm đo được $f \ge 0$.

Khi đó $\int f \, dN$ và $\int f \, dN'$ có cùng phân phối với mỗi hàm đo được $f \ge 0$.
:::

::: proof
*Từ 1 suy ra 3, và khẳng định cuối.* Nếu $f = \sum_j a_j \mathbf{1}_{A_j}$ là hàm đơn giản thì $\int f \, dN = \sum_j a_j N(A_j)$ là một hàm của hữu hạn số đếm, nên phân phối của nó cũng như vậy với $N'$. Với một hàm $f$ tổng quát, lấy các hàm đơn giản $f_n \uparrow f$ (@thm:mfn-simple-approx). Với mỗi $\omega$, $\int f_n \, dN \uparrow \int f \, dN$ theo định lý hội tụ đơn điệu (@thm:mct-monotone). Vậy với mỗi số thực $t$, các biến cố $\{\int f_n \, dN > t\}$ tăng lên $\{\int f \, dN > t\}$, và $\mathbb{P}(\int f \, dN > t)$ cũng như vậy với $N'$. Các phân phối của các tích phân trùng nhau, do đó các giá trị của $L_N$ và $L_{N'}$ cũng trùng nhau.

*Từ 3 suy ra 2.* Cho $A_1, \ldots, A_k$ rời nhau, cho $s_1, \ldots, s_k \in (0, 1)$, và lấy $f = \sum_j (-\ln s_j) \mathbf{1}_{A_j}$. Khi đó
$$ L_N(f) = \mathbb{E}\big[s_1^{N(A_1)} \cdots s_k^{N(A_k)}\big] = \sum_{n_1, \ldots, n_k} \mathbb{P}(N(A_1) = n_1, \ldots, N(A_k) = n_k) \, s_1^{n_1} \cdots s_k^{n_k} , $$
với tổng lấy trên các $n_j$ hữu hạn, vì $s_j^\infty = 0$. Một chuỗi lũy thừa triệt tiêu trên $(0, 1)$ có mọi hệ số bằng $0$. Ta dùng điều này cho từng biến một. Vậy các xác suất của các giá trị hữu hạn là như nhau với $N$ và $N'$. Điều tương tự đúng với mỗi phần của danh sách $A_1, \ldots, A_k$. Xác suất để một số số đếm có các giá trị hữu hạn cho trước và các số đếm còn lại bằng vô cùng là một tổ hợp của các số hạng như thế. Chẳng hạn, $\mathbb{P}(N(A_1) = n, N(A_2) = \infty) = \mathbb{P}(N(A_1) = n) - \sum_m \mathbb{P}(N(A_1) = n, N(A_2) = m)$.

*Từ 2 suy ra 1.* Cho $B_1, \ldots, B_m$ là các tập Borel bất kỳ. Chúng cắt $S$ thành nhiều nhất $2^m$ mảnh rời nhau, là các giao khác rỗng của các tập $B_i$ hoặc phần bù của chúng. Mỗi $N(B_i)$ là tổng các số đếm của các mảnh nằm trong $B_i$. Vậy $(N(B_1), \ldots, N(B_m))$ là một hàm cố định của các số đếm trên các tập rời nhau, và phân phối của nó cũng như vậy với $N'$. Các phân phối hữu hạn chiều trùng nhau, và @prop:kext-fdd-determine cho $\mu_N = \mu_{N'}$.
:::

## Số đếm trung bình

::: definition def:ppp-intensity (Độ đo cường độ)
**Độ đo cường độ** của một quá trình điểm $N$ trên $S$ là $\Lambda(A) = \mathbb{E}[N(A)] \in [0, \infty]$, với $A \in \mathcal{B}(S)$.
:::

::: lean def:ppp-intensity
:::

Nó là một độ đo: với các tập rời nhau $A_1, A_2, \ldots$ ta có $N(\bigcup_j A_j) = \sum_j N(A_j)$ với mỗi $\omega$, và kỳ vọng của một tổng các biến không âm là tổng các kỳ vọng. Khi $S = \mathbb{R}^d$ và $\Lambda$ có một hàm mật độ $\lambda(x)$, giá trị $\lambda(x) \, dx$ là số điểm trung bình trong một ô nhỏ $dx$ tại $x$. Các ô vuông của Clarke gợi ý mật độ hằng $537/144 \approx 3.73$ lần trúng trên mỗi kilômét vuông.

::: example ex:ppp-binomial-process (Một số điểm cố định)
Cho $X_1, \ldots, X_n$ độc lập với phân phối $\mu$, và cho $\kappa = n$. Khi đó $N(A) \sim \operatorname{Bin}(n, \mu(A))$, nên $\Lambda = n \mu$. Với các tập rời nhau $A_1, \ldots, A_k$ phủ $S$, các số đếm có phân phối đa thức
$$ \mathbb{P}(N(A_1) = n_1, \ldots, N(A_k) = n_k) = \frac{n!}{n_1! \cdots n_k!} \, \mu(A_1)^{n_1} \cdots \mu(A_k)^{n_k} , \qquad n_1 + \cdots + n_k = n . $$ {#eq:ppp-multinomial}
:::

Cường độ không xác định phân phối. Lấy $n = 2$ và một phân phối $\mu$ không phải là một khối lượng điểm, rồi so sánh các điểm $X_1, X_2$ với các điểm $X_1, X_1$. Cả hai quá trình đều có $\Lambda = 2\mu$. Ở quá trình thứ nhất, $N(A) = 1$ có xác suất dương khi $0 < \mu(A) < 1$. Ở quá trình thứ hai, $N(A)$ luôn bằng $0$ hoặc $2$.

::: check chk:ppp-point-processes
1. Cho $N$ là một quá trình điểm. Hãy chứng tỏ rằng $\mathbb{P}(N(A) = 0) = \lim_{t \to \infty} L_N(t \mathbf{1}_A)$ với mỗi tập Borel $A$.
2. Hãy tìm $L_N(f)$ cho quá trình của @ex:ppp-binomial-process.
3. Cho $U$ có phân phối đều trên $[0, 1)$, và cho các điểm của $N$ là $U + n$ với $n \in \mathbb{Z}$. Hãy chứng tỏ rằng cường độ là độ đo Lebesgue. Các số đếm trong $[0, \frac12)$ và $[1, \frac32)$ có độc lập không?
:::
