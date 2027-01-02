---
title: "Nơi phương pháp thất bại"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/08-canp-fails.md
source_hash: "c89a1077"
translator: agent
reviewed_by: ""
---

Cận của @thm:canp-broder chỉ là đa thức khi $q$ là đa thức. Với các đồ thị hai phía thưa, $q$ có thể là hàm mũ theo $n$. Khi đó cả hai con đường dẫn tới các cặp ghép hoàn hảo đều không dùng được: xích Broder hiếm khi thăm một cặp ghép hoàn hảo, và xích Jerrum-Sinclair cần một hoạt độ cỡ hàm mũ. Ví dụ này nằm trong các bài giảng của Jerrum [@jerrum2003, Section 5.4 and Figure 5.4].

Cho $k \ge 1$. Đồ thị $H_k$ có một đỉnh $u$, rồi $k$ hình lục giác, rồi một đỉnh $v$. Trong mỗi hình lục giác, chúng ta đánh dấu hai đỉnh đối nhau $a_i$ và $b_i$, có khoảng cách $3$ trên hình lục giác. Các cạnh là $6k$ cạnh của các hình lục giác, cạnh $u a_1$, các cạnh $b_i a_{i+1}$ với $1 \le i < k$, và cạnh $b_k v$. @fig:canp-ratio cho thấy $H_2$ ở bên trái.

::: proposition prop:canp-exponential-ratio (Số cặp ghép gần hoàn hảo cỡ hàm mũ) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, by induction on k with the matchings of a hexagon listed by decide"}
Đồ thị $H_k$ là hai phía, có $2n = 6k + 2$ đỉnh và $7k + 1$ cạnh. Nó có đúng một cặp ghép hoàn hảo, và đúng $2^k$ cặp ghép gần hoàn hảo với các lỗ $u$ và $v$. Vậy
$$
q \ge 2^k = 2^{(n-1)/3} , \qquad \pi(\mathcal{M}_n) \le \frac{1}{1 + 2^k}
$$
với xích Broder, và $\pi_\lambda(\mathcal{M}_n) \le \lambda / (\lambda + 2^k)$ với mô hình monome-đime có hoạt độ $\lambda$.
:::

::: proof
Các số đỉnh và số cạnh là rõ ràng. Hãy tô các đỉnh của mỗi hình lục giác xen kẽ màu đen và màu trắng, để $a_i$ và $b_i$, ở một khoảng cách lẻ, nhận hai màu khác nhau, và chọn các màu sao cho $a_i$ là trắng với mọi $i$. Tô $u$ màu đen và $v$ màu trắng. Khi đó $b_i$ là đen, và mỗi cạnh $u a_1$, $b_i a_{i+1}$, $b_k v$ nối một đỉnh đen với một đỉnh trắng. Vậy $H_k$ là hai phía.

Cho $M$ là một cặp ghép hoàn hảo. Đỉnh $u$ chỉ có láng giềng $a_1$, nên $u a_1 \in M$. Giả sử $a_i$ được phủ bởi một cạnh nằm ngoài hình lục giác $i$. Hình lục giác $i$ còn $5$ đỉnh khác, và chúng tạo thành một đường đi với $b_i$ ở giữa. Một số lẻ đỉnh không có cặp ghép hoàn hảo, nên $b_i$ được ghép bên ngoài hình lục giác, bởi cạnh $b_i a_{i+1}$, hoặc bởi $b_k v$ nếu $i = k$. Khi đó hai cạnh còn lại của đường đi, mỗi cạnh ở một bên của $b_i$, là bắt buộc. Bằng quy nạp theo $i$, điều này xác định $M$, và các cạnh tìm được theo cách này quả thật tạo thành một cặp ghép hoàn hảo. Vậy $m_n = 1$.

Bây giờ cho $N$ là một cặp ghép gần hoàn hảo với các lỗ $u$ và $v$. Khi đó $a_1$ được ghép bên trong hình lục giác $1$. Nếu $b_1$ được ghép với $a_2$ thì $5$ đỉnh của hình lục giác $1$ sẽ được ghép với nhau, và điều này không thể xảy ra. Vậy hình lục giác $1$ được ghép bên trong chính nó, và theo cùng cách đó, bằng quy nạp, mỗi hình lục giác cũng vậy. Một hình lục giác có đúng $2$ cặp ghép hoàn hảo, nên có $2^k$ cặp ghép $N$ như vậy. Do đó $q = m_{n-1} \ge 2^k$, và $n = 3k + 1$. Với xích Broder, $\pi(\mathcal{M}_n) = 1/(1 + q)$ theo @thm:canp-broder. Với mô hình monome-đime, $Z(\lambda) \ge \lambda^n + 2^k \lambda^{n-1}$, và $\pi_\lambda(\mathcal{M}_n) = \lambda^n / Z(\lambda) \le \lambda / (\lambda + 2^k)$.
:::

Phép thử `TestHexagons` kiểm tra mệnh đề với $k \le 8$. Nó cũng đếm mọi cặp ghép gần hoàn hảo: với $k = 1, \dots, 8$, có
$$
10, \ 35, \ 92, \ 213, \ 462, \ 967, \ 1984, \ 4025 ,
$$
nên thực ra $q$ lớn hơn $2^k$. @fig:canp-ratio so sánh các giá trị này của $q$ với $n^2$: chúng vượt $n^2$ tại $k = 4$, nơi $q = 213 > 169 = n^2$, và với $k = 3$ vẫn còn $q = 92 < 100$.

::: figure fig:canp-ratio {fig=d15-canp-ratio width=0.95}
Bên trái: đồ thị $H_2$, với cặp ghép hoàn hảo duy nhất của nó được vẽ đậm. Bên phải: tỉ số $q$ giữa số cặp ghép gần hoàn hảo và số cặp ghép hoàn hảo theo $n$, trên một thang lôgarit. Các điểm ứng với $K_{n,n}$ (với $q = n$), với chu trình $C_{2n}$ (với $q = n^2/2$) và với $H_k$ với $n = 3k + 1$. Đường nét đứt là $n^2$, cận của @prop:canp-dense-ratio.
:::

Cái gì thất bại ở đây, và cái gì không? Mệnh đề cho thấy phân phối dừng của xích Broder chỉ cho các cặp ghép hoàn hảo một tỉ phần nhiều nhất là $1/(1 + 2^k)$. Vậy ngay cả các mẫu chính xác từ $\Omega$ cũng hiếm khi tìm được một cặp ghép hoàn hảo, và một ước lượng của $m_n / |\Omega|$ từ các mẫu đó cần khoảng $2^k$ mẫu. Với $k = 1, 2, 3$, các tỉ phần là $\frac{1}{11} \approx 0.091$, $\frac{1}{36} \approx 0.028$ và $\frac{1}{93} \approx 0.011$. Xích Jerrum-Sinclair chỉ cho các cặp ghép hoàn hảo một tỉ phần ít nhất là $\frac12$ khi $\lambda \ge 2^k$, và khi đó cận của @thm:canp-monomer-dimer chứa thừa số $\bar\lambda^2 \ge 4^k$.

Ở đây cận của @thm:canp-broder cũng nhỏ cỡ hàm mũ, nhưng điều này không chứng minh rằng xích Broder trên $H_k$ là chậm: một cận dưới của khe phổ không nói gì khi nó nhỏ. Chương trình tính các khe phổ chính xác $0.0411$, $0.0149$ và $0.0036$ với $k = 1, 2, 3$. Chúng giảm theo $k$, nhưng ba giá trị không chứng minh được gì về $k$ lớn. Trở ngại thật sự là tỉ phần nhỏ của $\mathcal{M}_n$, và không phân tích nào về thời gian trộn có thể sửa được điều đó.

Đây là chỗ mà phương pháp của chương này dừng lại. Chương 12 thay đổi phân phối dừng. Nó gán cho mỗi cặp ghép gần hoàn hảo một trọng số theo vị trí các lỗ của nó, để các cặp ghép hoàn hảo lại nhận một tỉ phần hợp lý. Nó dựng một dãy các trọng số như vậy bắt đầu tại đồ thị hai phía đầy đủ. Bằng cách này, Jerrum, Sinclair và Vigoda đếm các cặp ghép hoàn hảo của mọi đồ thị hai phía.

::: check chk:canp-fails

1. Hãy tìm cặp ghép hoàn hảo duy nhất của $H_1$, và $2$ cặp ghép gần hoàn hảo với các lỗ $u$ và $v$.
2. Có $k$ nào để $H_k$ là dày theo nghĩa của @sec:canp-dense không?
:::
