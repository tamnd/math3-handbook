---
title: "Định lý Shannon cho kênh nhị phân đối xứng"
source: content/D5-coding-theory/01-codes-channel/06-chan-shannon.md
source_hash: "7b6dab1e"
translator: agent
reviewed_by: ""
---

Phép lặp làm xác suất thất bại và tốc độ cùng nhỏ đi. Năm 1948, Shannon chỉ ra rằng sự đánh đổi này không bắt buộc [@shannon1948].

::: theorem thm:chan-shannon-bsc (Định lý Shannon cho kênh nhị phân đối xứng) {lean="none: a random code with a concentration bound; Mathlib has no channel coding theorem and the proof is long"}
Cho $0 \le p < 1/2$ và $0 < R < 1 - h(p)$, và cho $\varepsilon > 0$. Với mọi $n$ đủ lớn, có một mã nhị phân $C$ độ dài $n$ với $2^{\lceil Rn \rceil}$ từ mã và một bộ giải mã có tính chất sau. Với mọi từ mã $c \in C$ được gửi qua kênh nhị phân đối xứng với xác suất lật $p$, bộ giải mã thất bại với xác suất nhỏ hơn $\varepsilon$.
:::

Chứng minh rút các từ mã một cách ngẫu nhiên, chỉ ra rằng mã ngẫu nhiên tốt về trung bình, rồi giữ lại phần tốt của nó. Đây là phương pháp xác suất của D1.

::: proof
Ta có thể giả sử $\varepsilon < 1/2$. Vì $h$ liên tục và $h(p) < 1 - R$, có $\gamma > 0$ với $p + \gamma < 1/2$ và $h(p + \gamma) < 1 - R$. Đặt $\eta = 1 - R - h(p + \gamma) > 0$, $r = \lfloor (p + \gamma) n \rfloor$ và $k = \lceil Rn \rceil$.

*Bộ giải mã.* Với một danh sách $x_1, \dots, x_N$ gồm các từ độ dài $n$, bộ giải mã quả cầu trả về chỉ số $j$ có $x_j \in B(y, r)$ nếu có đúng một chỉ số như vậy, và thất bại trong trường hợp ngược lại. Khi $x_i$ được gửi và $y$ được nhận, nó chỉ thất bại nếu $d(x_i, y) > r$, hoặc $x_j \in B(y, r)$ với một $j \ne i$ nào đó.

*Danh sách ngẫu nhiên.* Đặt $N = 2^{k+1}$. Rút $x_1, \dots, x_N$ phân phối đều và độc lập từ $\{0, 1\}^n$, và rút nhiễu $z$ của kênh. Tất cả sống trên một không gian tích (@def:dp-product-space). Cố định một chỉ số $i$, gửi $x_i$, và đặt $y = x_i + z$. Trọng số $\operatorname{wt}(z)$ có trung bình $pn$ và phương sai $p(1 - p) n$. Nếu $\operatorname{wt}(z) > r$ thì $\operatorname{wt}(z) - pn > \gamma n$, vì $r + 1 > (p + \gamma) n$. Theo bất đẳng thức Chebyshev (@thm:chebyshev-finite),
$$ \mathbb{P}(\operatorname{wt}(z) > r) \le \frac{p(1 - p) n}{\gamma^2 n^2} = \frac{p(1 - p)}{\gamma^2 n} . $$ {#eq:chan-shannon-cheb}
Bây giờ cho $j \ne i$. Với mỗi giá trị cố định của $x_i$ và $z$, đúng $V_2(n, r)$ giá trị của $x_j$ trong $2^n$ giá trị nằm trong $B(y, r)$, và $x_j$ có phân phối đều và được rút độc lập với $x_i$ và $z$. Vậy $\mathbb{P}(x_j \in B(y, r)) = V_2(n, r)/2^n$. Vì $r/n \le p + \gamma < 1/2$, @thm:chan-ball-entropy và @prop:chan-entropy-increasing cho $V_2(n, r) \le 2^{h(r/n) n} \le 2^{h(p + \gamma) n}$. Gọi $X_i$ là số chỉ số $j \ne i$ có $x_j \in B(y, r)$. Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite),
$$ \mathbb{E}[X_i] \le N \, 2^{h(p + \gamma) n - n} \le 2^{Rn + 2 - (1 - h(p + \gamma)) n} = 4 \cdot 2^{-\eta n} , $$
vì $k + 1 \le Rn + 2$. Theo bất đẳng thức Markov (@prop:dp-markov), $\mathbb{P}(X_i \ge 1) \le \mathbb{E}[X_i]$.

*Mã trung bình là tốt.* Với một danh sách cố định, gọi $P_i$ là xác suất, lấy theo nhiễu, để bộ giải mã quả cầu thất bại khi $x_i$ được gửi. Hai cận trên chỉ ra rằng trung bình của $P_i$ trên danh sách ngẫu nhiên không vượt quá $p(1 - p)/(\gamma^2 n) + 4 \cdot 2^{-\eta n}$. Lấy $n$ đủ lớn để số này nhỏ hơn $\varepsilon/2$. Khi đó trung bình của $\bar{P} = \frac{1}{N} \sum_i P_i$ nhỏ hơn $\varepsilon/2$. Một biến ngẫu nhiên nhận một giá trị không vượt quá trung bình của nó (@prop:dp-first-moment), nên một danh sách nào đó có $\bar{P} < \varepsilon/2$. Cố định danh sách đó.

*Xóa nửa tệ hơn.* Theo bất đẳng thức Markov, tỉ lệ các chỉ số có $P_i \ge \varepsilon$ không vượt quá $\bar{P}/\varepsilon < 1/2$. Vậy ít nhất $N/2 = 2^k$ chỉ số có $P_i < \varepsilon$. Giữ lại $2^k$ chỉ số trong đó, và gọi $C$ là tập các từ của chúng. Các từ này khác nhau. Nếu $x_i = x_j$ với $i \ne j$, bộ giải mã thất bại trên $x_i$ mỗi khi $\operatorname{wt}(z) \le r$, nên $P_i \ge 1 - \varepsilon/2 > \varepsilon$ theo @eq:chan-shannon-cheb, và $i$ đã không được giữ lại. Dùng bộ giải mã quả cầu của danh sách được giữ lại. Việc xóa các từ bỏ bớt các chỉ số $j$ khỏi nguyên nhân thất bại thứ hai và không thêm chỉ số nào. Vậy với mỗi $i$ được giữ lại, xác suất thất bại vẫn không vượt quá $P_i < \varepsilon$.
:::

Mã này có tốc độ ít nhất $R$, và xác suất thất bại của nó nhỏ với mọi từ mã, không chỉ về trung bình.

Không thể vượt qua cận $1 - h(p)$. Ta phát biểu phần đảo mà không chứng minh. Chứng minh của nó dùng thông tin tương hỗ của P5 (Lý thuyết thông tin) và bất đẳng thức Fano.

::: proposition prop:chan-shannon-converse (Phần đảo, chỉ phát biểu) {lean="none: Mathlib has no mutual information of random variables and no inequality of Fano"}
Cho $0 \le p \le 1/2$. Cho $C$ là một mã nhị phân độ dài $n$ với $2^{Rn}$ từ mã, trong đó $R > 0$, được dùng với một bộ giải mã bất kỳ trên kênh nhị phân đối xứng với xác suất lật $p$, và với mọi từ mã có khả năng như nhau. Khi đó bộ giải mã thất bại với xác suất ít nhất
$$ 1 - \frac{1 - h(p)}{R} - \frac{1}{nR} . $$
:::

Vậy với một $R > 1 - h(p)$ cố định, xác suất thất bại không tiến gần 0 khi $n$ tăng. Số $1 - h(p)$ là dung lượng của kênh nhị phân đối xứng, theo nghĩa của P5. Với $p = 0.01$ nó bằng $0.919$, và với $p = 0.1$ nó bằng $0.531$. Kênh xóa nhị phân có dung lượng $1 - p$ (@exr:chan-shannon-bec).

::: example ex:chan-hamming-family (Các mã Hamming so với cận)
Với mỗi $r \ge 2$, Chương 3 xây dựng một mã Hamming độ dài $n = 2^r - 1$ với $2^{n - r}$ từ mã. Nó thất bại khi và chỉ khi hai bit trở lên bị lật, như trong @ex:chan-fail-small. Tại $p = 0.01$, các mã với $r = 2, \dots, 7$ có các tốc độ $0.33$, $0.57$, $0.73$, $0.84$, $0.90$ và $0.94$, và chúng thất bại với các xác suất $0.0003$, $0.002$, $0.010$, $0.038$, $0.13$ và $0.36$. Tốc độ tăng, nhưng xác suất thất bại cũng tăng. Định lý Shannon hứa hẹn các mã tốc độ $0.9$ với xác suất thất bại $10^{-6}$, ở một độ dài lớn. @fig:chan-shannon so sánh các mã này với lời hứa đó.
:::

::: figure fig:chan-shannon {fig=d5-chan-shannon width=1}
Tốc độ $R$ và xác suất thất bại (thang lôgarit) trên kênh nhị phân đối xứng với $p = 0.01$. Các mã lặp (vòng tròn) độ dài $1, 3, 5, 7$ và các mã Hamming (dấu chấm) độ dài $3, 7, \dots, 127$. Đường nét đứt là dung lượng $0.919$: ở bên trái nó, định lý Shannon cho mọi xác suất thất bại lớn hơn 0 ở một độ dài lớn; ở bên phải nó, phần đảo giữ xác suất thất bại của các mã dài cách xa 0.
:::

Khoảng cách giữa hai bên còn lớn. Mã của Shannon là một danh sách ngẫu nhiên gồm $2^k$ từ, nên bộ mã hóa lưu $n 2^k$ bit và bộ giải mã so sánh $y$ với mọi từ. Với $R = 1/2$ và $n = 200$, đó là $2^{100}$ từ. Một mã hữu ích cần có cấu trúc. Chương 2 bắt đầu với các mã tuyến tính, được mô tả bằng một ma trận gồm $k n$ bit, và Chương 4 chỉ ra rằng các mã tuyến tính ngẫu nhiên tốt ngang các mã ngẫu nhiên trong sự đánh đổi giữa tốc độ và khoảng cách. Các Phần II và IV của tập này xây dựng các mã có bộ giải mã nhanh.

::: check chk:chan-shannon
1. Tìm $1 - h(p)$ với $p = 0.05$. Một mã tốc độ $0.8$ có thể đạt xác suất thất bại nhỏ trên kênh này không?
2. Trong chứng minh, vì sao danh sách ngẫu nhiên có $2^{k+1}$ từ mà không phải $2^k$ từ?
3. Chứng minh dùng điều kiện $p + \gamma < 1/2$ ở đâu?
:::
