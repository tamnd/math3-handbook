---
title: "Bài tập"
source: content/D15-randomized-algorithms/05-random-walks-electrical/exercises.md
source_hash: "29c5ace3"
translator: agent
reviewed_by: ""
---

::: exercise exr:rwg-star-stationary {level=1}
Tìm phân phối dừng của bước ngẫu nhiên trên đồ thị hình sao có một tâm và $s \ge 1$ lá. Kiểm tra cân bằng chi tiết trên một cạnh.
:::

::: exercise exr:rwg-star-return {level=1}
Trên đồ thị hình sao có $s$ lá, hãy tìm thời gian quay lại trung bình của tâm. Sau đó tìm $H(a, b)$ với hai lá $a \ne b$, bằng phân tích bước đầu từ tâm.
:::

::: exercise exr:rwg-cube {level=1}
Tìm $R(u, v)$ với hai góc đối diện $u, v$ của hình lập phương $\{0, 1\}^3$, với các điện trở đơn vị. Hãy dùng tính đối xứng: mọi đỉnh ở cùng khoảng cách tới $u$ có cùng điện thế. Sau đó tìm $C(u, v)$.
:::

::: exercise exr:rwg-path-commute {level=1}
Tìm thời gian khứ hồi giữa hai đầu của đường đi có $N \ge 2$ đỉnh, theo hai cách: bằng @ex:rwg-path và bằng @thm:rwg-commute-time.
:::

::: exercise exr:rwg-cycle-hitting {level=1}
Trên chu trình $C_n$, chứng tỏ rằng $H(0, j) = j(n - j)$. Hãy nêu các giá trị với $n = 5$.
:::

::: exercise exr:rwg-k4-trees {level=1}
Tìm số cây khung của $K_4$ và số cây khung trong đó chứa một cạnh cố định. So sánh tỷ lệ này với @cor:rwg-edge-resistance.
:::

::: exercise exr:rwg-triangle {level=2}
Chứng tỏ rằng $R(u, w) \le R(u, v) + R(v, w)$ với mọi đỉnh $u, v, w$ của một đồ thị liên thông. Gợi ý: trước hết hãy so sánh các thời gian chạm.
:::

::: exercise exr:rwg-foster {level=2}
Chứng minh định lý Foster, $\sum_{uv \in E}R(u, v) = n - 1$, mà không dùng cây khung. Hãy dùng thời gian quay lại trung bình của mỗi đỉnh $x$ và @thm:rwg-commute-time. Kiểm tra định lý trên $C_4$.
:::

::: exercise exr:rwg-cycle-cover {level=2}
Chứng tỏ rằng thời gian phủ của $C_n$ là $n(n - 1)/2$ từ mọi đỉnh. Gợi ý: các đỉnh đã thăm luôn tạo thành một cung, và bước ngẫu nhiên đứng ở một đầu của cung đó.
:::

::: exercise exr:rwg-asymmetric {level=2}
Đồ thị kẹo mút $\operatorname{Lol}(6, 3)$ của @ex:rwg-lollipop là đường đi $0, 1, \dots, 8$ thêm $10$ cạnh trong clique. So sánh $H(0, 8)$ và $H(8, 0)$ với các giá trị trên đường đi. Chứng tỏ rằng thêm các cạnh có thể làm tăng một thời gian chạm trong khi làm giảm thời gian khứ hồi.
:::

::: exercise exr:rwg-two-sat-stop {level=2}
Chứng tỏ rằng bước ngẫu nhiên cho 2-SAT không bao giờ dừng trên một công thức không có nghiệm. Hãy đưa ra một thuật toán chạy bước ngẫu nhiên nhiều nhất $2rn^2$ nước đi tổng cộng, không bao giờ sai trên một công thức không có nghiệm, và sai với xác suất nhiều nhất $2^{-r}$ trên một công thức thỏa được.
:::

::: exercise exr:rwg-max-hitting {level=2 compute=true}
Với mỗi $n \le 8$, tìm thời gian chạm $H(u, v)$ lớn nhất trên mọi đồ thị liên thông có $n$ đỉnh và mọi cặp $u, v$, bằng đại số tuyến tính chính xác. Các đồ thị nào đạt giá trị đó? So sánh với các đồ thị kẹo mút và với @eq:rwg-lollipop.
:::

::: exercise exr:rwg-aldous-broder-cycle {level=2}
Chạy thuật toán Aldous-Broder trên $C_4$ từ đỉnh $0$. Tìm xác suất chính xác để mỗi cạnh là cạnh bị bỏ đi, bằng công thức của bài toán phá sản của con bạc: bước ngẫu nhiên trên $0, 1, \dots, N$ từ $a$ chạm $N$ trước $0$ với xác suất $a/N$.
:::

::: exercise exr:rwg-wilson-grid {level=2 compute=true}
Chạy thuật toán Wilson $10^5$ lần trên lưới $4 \times 4$ với gốc ở một góc và bộ sinh `rand.NewPCG(2026, 7)`. Với mỗi cạnh, so sánh tỷ lệ các cây chứa nó với $R(e)$ tính từ ma trận Laplace. Các cạnh nào có $R$ lớn nhất và nhỏ nhất, và vì sao?
:::

::: exercise exr:rwg-complete-cover {level=3}
Chứng tỏ rằng cận trên của @thm:rwg-matthews đạt dấu bằng với $K_n$. So sánh cận dưới $mR_{\max}$ với thời gian phủ, và giải thích cận dưới bị hụt ở đâu.
:::

::: exercise exr:rwg-schoening-upper {level=3}
Cho $Y$ là bước ngẫu nhiên trên các số nguyên đi xuống với xác suất $\frac{1}{k}$ và đi lên với xác suất $\frac{k-1}{k}$. Chứng tỏ rằng $Y$ từ $j \ge 0$ có lúc đạt tới $0$ với xác suất $(k - 1)^{-j}$. Hãy kết luận rằng chứng minh của @thm:rwg-schoening, vốn so sánh bước ngẫu nhiên với $Y$, không thể cho một cơ số nhỏ hơn $2(k - 1)/k$.
:::

::: exercise exr:rwg-paths {level=3}
Cho $u$ và $v$ được nối bởi $k$ đường đi có $\ell_1, \dots, \ell_k$ cạnh và không có cạnh chung. Với các điện trở đơn vị, hãy chứng tỏ bằng @prop:rwg-thomson rằng
$$ R(u, v) \le \Bigl(\frac{1}{\ell_1} + \dots + \frac{1}{\ell_k}\Bigr)^{-1} \le \frac{\ell}{k} , \qquad \ell = \max_i \ell_i . $$
Chứng tỏ rằng cận thứ nhất đạt dấu bằng khi đồ thị gồm đúng các đường đi này và chúng không có đỉnh trong nào chung.
:::

::: exercise exr:rwg-recurrence {level=4}
Bài tập này theo Doyle và Snell [@doylesnell1984]. Cho $B_N$ là đồ thị của các điểm của $\mathbb{Z}^d$ với $|x_1| + \dots + |x_d| \le N$, trong đó mọi điểm với $|x_1| + \dots + |x_d| = N$ được dán thành một đỉnh $z$. Thừa nhận rằng @eq:rwg-energy, @prop:rwg-thomson và @prop:rwg-green đúng cho các đồ thị có cạnh bội, với cùng các chứng minh. Đặt $R_N = R(0, z)$, và gọi $p_N$ là xác suất để bước ngẫu nhiên trên $\mathbb{Z}^d$ từ $0$ tới được khoảng cách $N$ trước khi nó quay lại $0$.

1. Chứng tỏ rằng $p_N = 1/(2dR_N)$.
2. Với $d = 2$, gọi $\Pi_k$ là tập các cạnh giữa các khoảng cách $k$ và $k + 1$. Chứng tỏ rằng $|\Pi_k| = 8k + 4$ và $R_N \ge \sum_{k<N}1/|\Pi_k|$. Hãy kết luận rằng bước ngẫu nhiên trên $\mathbb{Z}^2$ quay lại $0$ với xác suất $1$.
3. Với $d = 3$, gửi luồng $2(a + 1)/((n + 1)(n + 2)(n + 3))$ từ điểm $(a, b, c)$ với $a, b, c \ge 0$ và $a + b + c = n$ tới $(a + 1, b, c)$, và làm như vậy khi đổi vai trò của các tọa độ. Chứng tỏ rằng đây là một luồng đơn vị từ $0$ tới $z$ có năng lượng nhỏ hơn $1$. Hãy kết luận rằng bước ngẫu nhiên trên $\mathbb{Z}^3$ quay lại $0$ với xác suất nhiều nhất $\frac{5}{6}$.
:::

::: exercise exr:rwg-lean {level=2 lean=true}
Chứng minh trong Lean, trên $\mathbb{Q}$, bước tính của @ex:rwg-path: hàm $h(k) = n^2 - k^2$ thỏa mãn các phương trình bước đầu của đường đi.

```lean
import Mathlib

theorem path_hitting_step (n k : ℚ) :
    n ^ 2 - k ^ 2 = 1 + ((n ^ 2 - (k - 1) ^ 2) + (n ^ 2 - (k + 1) ^ 2)) / 2 := by
  sorry

theorem path_hitting_end (n : ℚ) :
    n ^ 2 - 0 ^ 2 = 1 + (n ^ 2 - 1 ^ 2) := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói rằng một bước ngẫu nhiên cần khoảng $n^2$ bước để đi hết một đồ thị bất kỳ có $n$ đỉnh. Hãy dùng đồ thị đầy đủ, đường đi và đồ thị kẹo mút để trả lời.
- @cor:rwg-rayleigh nói rằng một cạnh thêm vào không bao giờ làm tăng một điện trở, còn @exr:rwg-asymmetric cho thấy các cạnh thêm vào có thể làm tăng một thời gian chạm. Vì sao không có mâu thuẫn?
- *Dạy lại cho người khác.* Hãy giải thích @thm:rwg-commute-time trên bảng trong mười phút, với các dòng điện $d(x)$ của nó và mạng của @ex:rwg-network.
