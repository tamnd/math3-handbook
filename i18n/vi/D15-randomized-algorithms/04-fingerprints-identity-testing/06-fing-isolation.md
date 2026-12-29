---
title: "Bổ đề cô lập"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/06-fing-isolation.md
source_hash: "2b75d8f5"
translator: agent
reviewed_by: ""
---

Một đồ thị có thể có nhiều cặp ghép hoàn hảo: $K_{n,n}$ có $n!$ cặp ghép như vậy. Một thuật toán song song muốn tìm một cặp ghép phải làm cho mọi bộ xử lý của nó cùng tìm một cặp ghép. Mulmuley, Vazirani và Vazirani tìm ra một cách làm điều này bằng các trọng số ngẫu nhiên [@mulmuley1987]. Với xác suất khá lớn, một cặp ghép nhẹ hơn mọi cặp ghép khác, và các bộ xử lý có thể thống nhất chọn nó.

## Bổ đề

Cho $X = \{1, \dots, m\}$ là một tập hữu hạn, và cho $\mathcal{F}$ là một họ các tập con của $X$. Gán cho mỗi phần tử $x \in X$ một trọng số $w(x)$. Trọng số của một tập $S \subseteq X$ là $w(S) = \sum_{x \in S} w(x)$. Một tập $S \in \mathcal{F}$ có trọng số nhỏ nhất nếu $w(S) \le w(T)$ với mọi $T \in \mathcal{F}$.

::: theorem thm:fing-isolation (Bổ đề cô lập) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Cho $\mathcal{F}$ là một họ không rỗng các tập con của $X = \{1, \dots, m\}$, và cho $N \ge 1$. Chọn các trọng số $w(1), \dots, w(m)$ độc lập và đều từ $\{1, \dots, N\}$. Khi đó
$$ \mathbb{P}\bigl(\text{đúng một tập của } \mathcal{F}
    \text{ có trọng số nhỏ nhất}\bigr) \ge 1 - \frac{m}{N} . $$
:::

Cận này không phụ thuộc vào số tập của $\mathcal{F}$, có thể gần bằng $2^m$. Đây là điều bất ngờ của **bổ đề cô lập**.

::: proof
Ta gọi một phần tử $x$ là nhập nhằng nếu có một tập có trọng số nhỏ nhất chứa $x$ và có một tập khác có trọng số nhỏ nhất không chứa $x$. Vì $\mathcal{F}$ không rỗng và hữu hạn, nó có ít nhất một tập có trọng số nhỏ nhất. Gọi $D$ là biến cố có nhiều hơn một tập có trọng số nhỏ nhất. Nếu $D$ xảy ra, lấy hai tập như vậy $S \ne T$. Khi đó có một $x$ nằm trong đúng một trong hai tập $S$ và $T$, và $x$ này nhập nhằng. Vậy theo cận hợp (@thm:union-bound),
$$ \mathbb{P}(D) \le \sum_{x=1}^{m} \mathbb{P}(x \text{ nhập nhằng}) . $$

Ta chứng minh rằng mỗi số hạng nhiều nhất là $\frac{1}{N}$.

Cố định $x$, và cố định các trọng số của mọi phần tử khác $x$. Gọi $\lambda_0$ là trọng số nhỏ nhất của một tập $T \in \mathcal{F}$ với $x \notin T$, và gọi $\lambda_1$ là giá trị nhỏ nhất của $w(S \setminus \{x\})$ với một tập $S \in \mathcal{F}$ có $x \in S$. Nếu không có tập nào như vậy, đặt $\lambda_0 = \infty$ hoặc $\lambda_1 = \infty$. Cả $\lambda_0$ và $\lambda_1$ đều không phụ thuộc vào $w(x)$. Trọng số nhỏ nhất của một tập chứa $x$ là $\lambda_1 + w(x)$, và trọng số nhỏ nhất của một tập không chứa $x$ là $\lambda_0$. Vậy $x$ nhập nhằng khi và chỉ khi $\lambda_1 + w(x) = \lambda_0$, tức là khi $w(x)$ bằng ngưỡng
$$ \alpha_x = \lambda_0 - \lambda_1 . $$
Nếu $w(x) < \alpha_x$ thì mọi tập có trọng số nhỏ nhất đều chứa $x$. Nếu $w(x) > \alpha_x$ thì không tập nào có trọng số nhỏ nhất chứa $x$. Trọng số $w(x)$ độc lập với các trọng số khác, và do đó với $\alpha_x$, và nó nhận mỗi giá trị với xác suất $\frac{1}{N}$. Vậy $x$ nhập nhằng với xác suất nhiều nhất $\frac{1}{N}$, với mọi cách cố định trọng số của các phần tử khác. Do đó cận này cũng đúng khi bỏ điều kiện.
:::

Chứng minh không bao giờ dùng cấu trúc của $\mathcal{F}$. Nó chỉ dùng việc các trọng số độc lập và $w(x)$ không nhận giá trị nào với xác suất lớn hơn $\frac{1}{N}$. Với $N = 2m$, bổ đề cho một tập duy nhất có trọng số nhỏ nhất với xác suất ít nhất $\frac{1}{2}$. Mulmuley, Vazirani và Vazirani phát biểu nó dưới dạng này.

::: example ex:fing-isolation-k33 (Trọng số trên đồ thị ba nhân ba)
Lấy $K_{3,3}$ với $m = 9$ cạnh của nó và $N = 2m = 18$. Viết trọng số của $u_i v_j$ vào ô $(i, j)$:
$$ w = \begin{pmatrix} 3 & 7 & 12 \\ 5 & 1 & 9 \\
    11 & 4 & 6 \end{pmatrix} . $$
Sáu cặp ghép hoàn hảo $\sigma = 123, 132, 213, 231, 312, 321$ có các trọng số $10, 16, 18, 27, 21, 24$. Vậy cặp ghép $\{u_1 v_1, u_2 v_2, u_3 v_3\}$ có trọng số $10$ là cặp ghép duy nhất có trọng số nhỏ nhất.

Hãy nhìn cạnh $u_1 v_1$. Các cặp ghép không có nó là $213, 231, 312, 321$, nên $\lambda_0 = 18$. Các cặp ghép có nó là $123$ và $132$, nên $\lambda_1 = 10 - 3 = 7$. Ngưỡng là $\alpha = 11$. Cạnh này chỉ nhập nhằng với trọng số $11$. Trọng số $3$ của nó nhỏ hơn, nên nó nằm trong mọi cặp ghép có trọng số nhỏ nhất. Với cạnh $u_2 v_2$ ta được $\lambda_0 = 16$ và $\lambda_1 = 9$, nên $\alpha = 7$, và trọng số của nó là $1$. @fig:fing-isolation cho thấy hai trọng số nhỏ nhất của $u_1 v_1$ như các hàm của trọng số của nó.
:::

::: figure fig:fing-isolation {fig=d15-fing-isolation width=0.85}
Hai trọng số nhỏ nhất của cạnh $u_1 v_1$ trong @ex:fing-isolation-k33, như các hàm của trọng số $w$ của nó từ $1$ đến $18$. Đường đi lên là trọng số nhỏ nhất $7 + w$ của một cặp ghép có cạnh này. Đường nằm ngang nét đứt là trọng số nhỏ nhất $18$ của một cặp ghép không có nó. Hai đường cắt nhau tại ngưỡng $w = 11$, được khoanh tròn. Trọng số thật $w = 3$ được đánh dấu trên đường đi lên.
:::

Cận $1 - m/N$ thô với phần lớn các họ. Với $K_{4,4}$, có $m = 16$ cạnh và $24$ cặp ghép hoàn hảo, chúng tôi rút $100000$ vectơ trọng số cho mỗi $N$, với bộ sinh PCG có hạt giống $(2026, 4)$. Tỷ lệ các vectơ có một cặp ghép duy nhất có trọng số nhỏ nhất là $0.86271$ với $N = 16$, $0.92941$ với $N = 32$ và $0.96455$ với $N = 64$. Bổ đề cho $0$, $\frac{1}{2}$ và $\frac{3}{4}$. Một bài tập chỉ ra rằng với họ gồm $m$ tập $\{x\}$, xác suất thất bại vẫn ít nhất là $\frac{3m}{8N}$ khi $N \ge m$ và $m \ge 2$. Vậy không cận nào có dạng $1 - cm/N$ với $c < \frac{3}{8}$ đúng với mọi họ.

::: example ex:fing-isolation-pairs (Các cặp lấy từ ba phần tử)
Cho $U = \{a, b, c\}$, nên $m = 3$, và cho $\mathcal{F}$ gồm ba tập $\{a, b\}$, $\{a, c\}$ và $\{b, c\}$. Mỗi tập là $U$ bỏ đi một phần tử, nên trọng số của nó là $w(U)$ trừ đi trọng số của phần tử bị thiếu. Một tập có trọng số nhỏ nhất bỏ đi một phần tử có trọng số lớn nhất. Vậy tập có trọng số nhỏ nhất là duy nhất khi và chỉ khi giá trị lớn nhất của $w(a), w(b), w(c)$ chỉ đạt được một lần.

Ta đếm các vectơ trọng số trong $\{1, \dots, N\}^3$ có giá trị lớn nhất $k$ đạt được một lần. Có $3$ cách chọn phần tử có trọng số $k$, và $(k - 1)^2$ cách chọn hai trọng số còn lại. Với $N = 6$ điều này cho
$$ \sum_{k=1}^{6} 3(k - 1)^2 = 3(0 + 1 + 4 + 9 + 16 + 25) = 165 $$
trong $216$ vectơ, tức là một tỷ lệ $\frac{55}{72} \approx 0.764$. Bổ đề cho $1 - \frac{3}{6} = \frac{1}{2}$. Với $N = 3$, tỷ lệ là $\frac{15}{27} = \frac{5}{9}$, trong khi bổ đề chỉ cho $0$.
:::

## Tính toán song song

Mục tiếp theo tìm cặp ghép bằng các định thức, tất cả được tính cùng một lúc. Ta nói rõ điều này nghĩa là gì. Lớp NC gồm các bài toán mà một máy song song giải trong thời gian đa thức theo $\log n$ trên $n^{O(1)}$ bộ xử lý, với $n$ là cỡ của đầu vào. D14 Độ phức tạp tính toán định nghĩa nó trong Chương 6 bằng các mạch. Phiên bản ngẫu nhiên hóa của nó, có các bit ngẫu nhiên, gọi là RNC.

Định thức thuộc NC. Csanky chứng minh rằng định thức của một ma trận $n \times n$ trên một trường có đặc số $0$ tính được trong $O(\log^2 n)$ bước song song của số học trên trường với số bộ xử lý là đa thức [@csanky1976]. Mulmuley, Vazirani và Vazirani dùng một thuật toán của Pan. Nó tính $\det B$ và mọi phần bù đại số của một ma trận $B$ cỡ $n \times n$ có các phần tử là các số nguyên $\ell$ bit. Nó mất thời gian $O(\log^2 n)$ trên $O(n^{3.5} \ell)$ bộ xử lý [@mulmuley1987]. Ta dùng điều này như một sự kiện từ bên ngoài cuốn sách.

::: check chk:fing-isolation

1. Trong chứng minh @thm:fing-isolation, vì sao $\alpha_x$ không phụ thuộc vào $w(x)$?
2. Một họ có $m = 50$ phần tử. $N$ phải lớn bao nhiêu để bổ đề cho một tập duy nhất có trọng số nhỏ nhất với xác suất ít nhất $0.9$?
3. Trong @ex:fing-isolation-k33, đổi trọng số của $u_1 v_1$ thành $11$. Bây giờ những cặp ghép nào có trọng số nhỏ nhất?
:::
