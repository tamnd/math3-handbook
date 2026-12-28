---
title: "Thêm các đạo hàm"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/04-jkbn-smooth.md
source_hash: "527b6bf1"
translator: agent
reviewed_by: ""
---

## Trường hợp tuần hoàn

Một đạo hàm cho một thừa số có cỡ $\frac1n$. Nhờ @eq:jkbn-favard-step, mỗi đạo hàm tiếp theo cho thêm một thừa số như vậy.

::: theorem thm:jkbn-smooth (Các hàm tuần hoàn trơn) {lean="none: Mathlib không có tốc độ xấp xỉ nào; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $r \ge 1$, và cho $f$ có chu kỳ $2\pi$. Giả sử $f^{(r-1)}$ liên tục tuyệt đối và $f^{(r)}$ bị chặn. Khi đó với mọi $n \ge 0$
$$ E_n^*(f) \le \Big( \frac{\pi}{2(n+1)} \Big)^r \, \lVert f^{(r)} \rVert . $$
:::

::: proof
Đặt $q = \frac{\pi}{2(n+1)}$. Các đạo hàm $f', \dots, f^{(r-1)}$ liên tục. Vậy @eq:jkbn-favard-step cho
$$ E_n^*(f) \le q \, E_n^*(f') \le \dots \le q^{r-1} \, E_n^*(f^{(r-1)}) , $$
và $E_n^*(f^{(r-1)}) \le q \, \lVert f^{(r)} \rVert$ theo phần 1 của @thm:jkbn-favard.
:::

Lũy thừa của $n + 1$ là đúng, nhưng với $r \ge 2$ hằng số $(\frac\pi2)^r$ không phải là tốt nhất. Hằng số tốt nhất là số của Favard, Akhiezer và Krein
$$ K_r = \frac4\pi \sum_{j=0}^\infty \frac{(-1)^{j(r+1)}}{(2j+1)^{r+1}} , \qquad K_1 = \frac\pi2 , \quad K_2 = \frac{\pi^2}{8} , \quad K_3 = \frac{\pi^3}{24} . $$
Ta phát biểu điều này mà không chứng minh; xem cuốn sách [@devorelorentz1993]. Mọi $K_r$ đều nhỏ hơn $\frac\pi2$ khi $r \ge 2$, và $K_r \to \frac4\pi$. Với $r = 3$, định lý có $3.88$ thay cho $K_3 = 1.29$. Ở đây ta chỉ cần lũy thừa của $n$.

## Trường hợp một đoạn

Trên $[-1, 1]$ ta có thể lấy tích phân của một đa thức mà không gặp trở ngại nào. Cái giá phải trả là bậc giảm đi 1 trong mỗi bước.

::: theorem thm:jkbn-smooth-interval (Các hàm trơn trên một đoạn) {lean="none: Mathlib không có tốc độ xấp xỉ nào; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $r \ge 1$, và cho $f$ là một hàm trên $[-1, 1]$ sao cho $f^{(r-1)}$ liên tục tuyệt đối và $f^{(r)}$ bị chặn. Khi đó với mọi $n \ge r - 1$
$$ E_n(f) \le \Big( \frac\pi2 \Big)^r \, \frac{\lVert f^{(r)} \rVert}{(n+1) \, n \cdots (n - r + 2)} . $$
:::

::: proof
Với $r = 1$, đây là phần 3 của @cor:jkbn-jackson-interval. Cho $r \ge 2$. Khi đó $n \ge 1$ và $f'$ liên tục. Gọi $p \in \mathcal{P}_{n-1}$ là xấp xỉ tốt nhất của $f'$, và gọi $P$ là một đa thức với $P' = p$. Khi đó $P \in \mathcal{P}_n$, nên
$$ E_n(f) = E_n(f - P) \le \frac{\pi}{2(n+1)} \, \lVert f' - p \rVert = \frac{\pi}{2(n+1)} \, E_{n-1}(f') . $$
Ta dùng điều này $r - 1$ lần. Bước cuối cùng là $E_{n-r+1}(f^{(r-1)}) \le \frac{\pi}{2(n-r+2)} \, \lVert f^{(r)} \rVert$. Bậc $n - r + 1$ trong bước này không âm.
:::

::: example ex:jkbn-cube (Hàm $|x|^3$)
Cho $f(x) = |x|^3$. Khi đó $f''(x) = 6|x|$ liên tục tuyệt đối và $f''' = \pm 6$. Định lý với $r = 3$ cho $E_n(f) \le (\frac\pi2)^3 \frac{6}{(n+1) n (n-1)}$.

| $n$ | $4$ | $10$ | $20$ | $32$ |
| --- | --- | --- | --- | --- |
| $E_n(f)$ | $8.883 \cdot 10^{-3}$ | $5.852 \cdot 10^{-4}$ | $7.369 \cdot 10^{-5}$ | $1.802 \cdot 10^{-5}$ |
| cận | $3.876 \cdot 10^{-1}$ | $2.349 \cdot 10^{-2}$ | $2.914 \cdot 10^{-3}$ | $7.104 \cdot 10^{-4}$ |

Cả hai hàng đều giảm như $n^{-3}$. Các số $n^3 E_n(f)$ là $0.569$, $0.585$, $0.590$ và $0.590$. Với $r = 1$ hoặc $r = 2$, định lý chỉ cho các tốc độ $n^{-1}$ và $n^{-2}$.
:::

Nếu $f$ có đạo hàm mọi cấp, thì $n^r E_n(f) \to 0$ với mỗi $r$. Trong @sec:jkbn-inverse ta chỉ ra rằng điều ngược lại đúng đối với các hàm tuần hoàn.

::: check chk:jkbn-smooth
1. Cho $f$ có chu kỳ $2\pi$ với $|f''| \le 1$. Số $n$ phải lớn đến đâu để chắc chắn có $E_n^*(f) \le 10^{-4}$?
2. Ta có thể dùng những $r$ nào cho $f(x) = |x|^5$ trên $[-1, 1]$?
3. Vì sao mẫu số trong @thm:jkbn-smooth-interval có các thừa số khác nhau, còn mẫu số trong @thm:jkbn-smooth là một lũy thừa?
:::
