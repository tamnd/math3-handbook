---
title: "Bài tập"
source: content/D15-randomized-algorithms/01-min-cut-contraction/exercises.md
source_hash: "ff2bdd9d"
translator: agent
reviewed_by: ""
---

::: exercise exr:mcut-cycle-four {level=1}
Hãy chạy @alg:mcut-contract bằng tay trên chu trình $C_4$ với các đỉnh $1, 2, 3, 4$ và các cạnh $12$, $23$, $34$ và $41$. Chỉ ra rằng mỗi lần chạy trả về một lát cắt nhỏ nhất. Hãy liệt kê 6 lát cắt nhỏ nhất, mỗi lát cắt bằng một phía của nó, và tìm xác suất của mỗi lát cắt.
:::

::: exercise exr:mcut-tree {level=1}
Cho $T$ là một cây có $n \ge 2$ đỉnh. Chỉ ra rằng $\lambda(T) = 1$ và $T$ có đúng $n - 1$ lát cắt nhỏ nhất. Chỉ ra rằng mỗi lần chạy @alg:mcut-contract trên $T$ trả về một lát cắt nhỏ nhất, và dùng @prop:mcut-kruskal để chỉ ra rằng mỗi lát cắt trong số đó xuất hiện với xác suất $1/(n - 1)$.
:::

::: exercise exr:mcut-complete {level=1}
Chỉ ra rằng đồ thị đầy đủ $K_n$ có $\lambda(K_n) = n - 1$, và nó có đúng $n$ lát cắt nhỏ nhất với $n \ge 3$. $K_2$ có bao nhiêu lát cắt nhỏ nhất? Hãy so sánh với cận của @cor:mcut-count.
:::

::: exercise exr:mcut-runs-fifty {level=1}
Một đồ thị liên thông có 50 đỉnh. Cận của @prop:mcut-amplify đòi hỏi bao nhiêu lần chạy @alg:mcut-contract, để lát cắt nhỏ nhất tìm được trong các lần chạy là một lát cắt nhỏ nhất của đồ thị với xác suất ít nhất là $1 - 10^{-6}$? Dạng chính xác $(1 - 1/\binom{50}{2})^k \le 10^{-6}$ đòi hỏi bao nhiêu lần chạy?
:::

::: exercise exr:mcut-stop-time {level=1}
Một thuật toán Las Vegas có thời gian chạy trung bình $\tau$ trên một đầu vào. Nó bị dừng với câu trả lời “thất bại” khi nó đã chạy $c\tau$ bước mà chưa có câu trả lời, với một số $c > 0$. Chỉ ra rằng nó thất bại với xác suất nhiều nhất là $1/c$. Giá trị nào của $c$ cho @prop:mcut-stop-early?
:::

::: exercise exr:mcut-product {level=2}

1. Chứng minh bằng quy nạp theo $n$ rằng $\prod_{i=3}^{n} (1 - 2/i) = 2/(n(n - 1))$ với $n \ge 2$, trong đó tích rỗng khi $n = 2$ bằng 1.
2. Chứng minh rằng $\prod_{i=r+1}^{n} (1 - r/i) = 1/\binom{n}{r}$ với các số nguyên $1 \le r \le n$.
:::

::: exercise exr:mcut-st-cut {level=2}
Chứng minh của @thm:mcut-karger không dùng được cho một lát cắt nhỏ nhất giữa hai đỉnh cho trước $s$ và $t$. Cho $G = K_{2, n-2}$ với $n \ge 4$, trong đó $s$ và $t$ là hai đỉnh của phía nhỏ.

1. Chỉ ra rằng lát cắt có một phía là $\{s\}$ là một lát cắt $s$-$t$ nhỏ nhất của $G$, với $n - 2$ cạnh, và tìm $\lambda(G)$.
2. Chỉ ra rằng @alg:mcut-contract trả về lát cắt này với xác suất đúng bằng $1/\binom{2n-4}{n-2}$, và chỉ ra rằng số này nhỏ hơn $2^{-(n-2)}$.
3. Bước nào trong chứng minh của @thm:mcut-karger không còn đúng?
:::

::: exercise exr:mcut-six-vertices {level=2}
Chu trình $C_6$ có $\binom{6}{2} = 15$ lát cắt nhỏ nhất, bằng cận của @cor:mcut-count. Hãy tìm một đồ thị đơn liên thông khác có 6 đỉnh và 15 lát cắt nhỏ nhất, hoặc chỉ ra rằng không có đồ thị nào như vậy. Bạn có thể dùng một chương trình. Đa đồ thị $C_6$ với mỗi cạnh được nhân đôi có bao nhiêu lát cắt nhỏ nhất?
:::

::: exercise exr:mcut-ks-recurrence {level=2}
Cho $q_0 = 1/15$ và $q_{h+1} = q_h - q_h^2/4$, như trong chứng minh của @thm:mcut-karger-stein, và cho $z_h = 4/q_h - 1$.

1. Chỉ ra rằng $z_{h+1} = z_h + 1 + 1/z_h$, và $h + 59 \le z_h \le h + 59 + h/59$.
2. Chỉ ra rằng độ sâu $D$ của cây các lần gọi thỏa mãn $D \ge 2\log_2 (n/6)$.
3. Kết luận rằng $q_D \log_2 n \to 2$ khi $n \to \infty$.
:::

::: exercise exr:mcut-bridge-exact {level=2 compute=true}
Với hai bản sao của $K_4$ được nối bằng một cầu trong @fig:mcut-bridge, hãy tính xác suất chính xác để @alg:mcut-contract trả về cầu. Giữ một bảng gồm các phân hoạch của các đỉnh thành các nhóm mà lần chạy có thể đạt tới, cùng với xác suất của chúng, và đi từ $k$ nhóm sang $k - 1$ nhóm. Hãy kiểm tra rằng bạn được $6571/15015$.
:::

::: exercise exr:mcut-weighted {level=2}
Cho $G$ là một đồ thị liên thông có một trọng số $w(e) > 0$ trên mỗi cạnh. Kích thước của một lát cắt là tổng trọng số các cạnh của nó, và $\lambda_w(G)$ là kích thước nhỏ nhất. Sửa dòng 3 của @alg:mcut-contract để nó chọn mỗi cạnh $e$ với xác suất $w(e)/W$, trong đó $W$ là tổng trọng số của các cạnh còn lại. Một phép co cạnh giữ trọng số của các cạnh. Chỉ ra rằng một lát cắt nhỏ nhất cố định xuất hiện với xác suất ít nhất là $2/(n(n - 1))$.
:::

::: exercise exr:mcut-cycle-near {level=2}
Cho $n \ge 3$. Hãy đếm các lát cắt của chu trình $C_n$ có nhiều nhất $3k/2$ cạnh, trong đó $k = \lambda(C_n) = 2$. So sánh số đếm được với các cận $3\binom{n}{3}$ và $n^3$ của @prop:mcut-near-minimum với $\alpha = 3/2$.
:::

::: exercise exr:mcut-kruskal-ties {level=3}
Cho mỗi cạnh trong $m$ cạnh của một đa đồ thị liên thông $G$ một trọng số được rút đều từ $\{1, 2, \dots, K\}$, độc lập với mọi cạnh khác. Sắp xếp các cạnh theo trọng số và chạy thuật toán Kruskal cho đến khi còn hai cây.

1. Giả sử các cạnh có trọng số bằng nhau được xếp theo một thứ tự ngẫu nhiên đều độc lập. Chỉ ra rằng khi đó các cạnh nằm theo một thứ tự ngẫu nhiên đều, nên áp dụng được @prop:mcut-kruskal.
2. Thay vào đó, giả sử các cạnh có trọng số bằng nhau giữ một thứ tự cố định. Chỉ ra rằng lần chạy trả về một lát cắt nhỏ nhất cố định với xác suất ít nhất là $2/(n(n - 1)) - \binom{m}{2}/K$.
3. Chỉ ra bằng một ví dụ rằng trong phần 2, phân phối của lát cắt có thể khác với phân phối của @alg:mcut-contract.
:::

::: exercise exr:mcut-any-alpha {level=3}
Cho $G$ là một đa đồ thị liên thông có $n \ge 2$ đỉnh, và cho $\alpha \ge 1$ là một số thực bất kỳ. Cho $r = \lceil 2\alpha \rceil$. Chỉ ra rằng $G$ có ít hơn $n^{2\alpha}$ lát cắt $\alpha$-nhỏ nhất. Hãy dùng các bước sau.

1. Với $0 < \theta \le 1$ và $0 \le y \le 1$, chỉ ra rằng $(1 - y)^\theta \le 1 - \theta y$.
2. Với $r \le n$, chỉ ra rằng một lát cắt $\alpha$-nhỏ nhất cố định sống sót qua việc co xuống $r$ đỉnh với xác suất ít nhất là $\binom{n}{r}^{-2\alpha/r}$.
3. Chỉ ra rằng $2^{r-1} - 1 < (r!)^{(r-1)/r}$ với mỗi $r \ge 2$, và hoàn thành chứng minh như trong @prop:mcut-near-minimum. Đừng quên trường hợp $r > n$.
:::

::: exercise exr:mcut-matrix {level=3}
Giữ một đa đồ thị có các đỉnh $1, \dots, n$ dưới dạng một bảng $n \times n$ gọi là $M$, trong đó $M[u][v]$ là số cạnh giữa $u$ và $v$, cùng với các bậc $\deg(u)$ và số cạnh $m$.

1. Chỉ ra rằng cách sau chọn mỗi cạnh với xác suất $1/m$: chọn $u$ với xác suất $\deg(u)/(2m)$, rồi chọn $v$ với xác suất $M[u][v]/\deg(u)$.
2. Chỉ ra rằng mỗi lần chọn mất $O(n)$ bước, và phép co $uv$ có thể cập nhật $M$, các bậc và $m$ trong $O(n)$ bước.
3. Kết luận rằng một lần chạy của @alg:mcut-contract mất $O(n^2)$ bước, và việc co từ $n$ xuống $t$ đỉnh trong @alg:mcut-karger-stein cũng vậy.
:::

::: exercise exr:mcut-sampling {level=4 source=karger1999}
Cho $G$ là một đa đồ thị liên thông có $n \ge 2$ đỉnh và $\lambda(G) = k$, và cho $0 < \varepsilon \le 1$. Giữ lại mỗi cạnh với xác suất $p$, một cách độc lập. Với một lát cắt $C$, gọi $X_C$ là số cạnh được giữ lại trong $C$. Chỉ ra rằng nếu $pk \ge 24 \ln n/\varepsilon^2$, thì với xác suất ít nhất là $1 - 4/n^2$ ta có $|X_C - p|C|| \le \varepsilon p|C|$ đồng thời với mọi lát cắt $C$. Hãy dùng các bước sau.

1. Dùng các cận $\mathbb{P}(X \ge (1 + \varepsilon)\mu) \le e^{-\varepsilon^2\mu/3}$ và $\mathbb{P}(X \le (1 - \varepsilon)\mu) \le e^{-\varepsilon^2\mu/2}$ cho một tổng $X$ của các đồng xu độc lập có trung bình $\mu$. Chúng suy ra từ @thm:chernoff-bound, và Chương 2 chứng minh chúng. Hãy chặn xác suất thất bại của một lát cắt.
2. Đặt mỗi lát cắt có nhiều hơn $(r - 1)k/2$ và nhiều nhất $rk/2$ cạnh vào nhóm $r$, với $r = 2, 3, \dots$. Hãy chặn số lát cắt trong nhóm $r$ bằng @prop:mcut-near-minimum.
3. Cộng các xác suất thất bại bằng @thm:union-bound.
:::

::: exercise exr:mcut-lean-product {level=2 lean=true}
Trong Lean, hãy chứng minh @exr:mcut-product, phần 1, trong $\mathbb{Q}$.

```lean
theorem prod_one_sub_two_div (n : ℕ) (hn : 2 ≤ n) :
    ∏ i ∈ Finset.Icc 3 n, (1 - 2 / (i : ℚ)) = 2 / ((n : ℚ) * (n - 1)) := by
  sorry
```
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao một cạnh ngẫu nhiên hiếm khi nằm trong một lát cắt nhỏ nhất. Dùng bậc của các đỉnh, và lấy đồ thị của @fig:mcut-bridge làm ví dụ.
- Las Vegas hay Monte Carlo: bạn sẽ chọn loại nào cho một chương trình vận hành một ngân hàng, và loại nào cho một chương trình lập lộ trình của một xe giao hàng? Hãy bàn xem trong mỗi trường hợp một câu trả lời sai và một câu trả lời muộn gây thiệt hại gì.
- @pit:mcut-merge nói phải giữ các cạnh song song. Hãy tìm một người bạn chưa đọc chương này, chơi trò chơi của Mục 1.1 trên $K_4$ với cả hai quy tắc, và xem ai thắng nhiều hơn.
- *Dạy lại cho người khác.* Hãy giải thích trên bảng vì sao thuật toán của Karger và Stein rẽ nhánh tại khoảng $n/\sqrt{2}$ đỉnh. Vẽ @fig:mcut-survive, đánh dấu chỗ tích đạt tới $1/2$, rồi vẽ hai mức đầu tiên của @fig:mcut-recursion.
- Dự án: Viết một chương trình chạy @alg:mcut-contract trên các đồ thị ngẫu nhiên có 20 đỉnh, trong đó mỗi cạnh có mặt với xác suất $1/2$, và chỉ giữ các đồ thị liên thông. Đo tỷ lệ các lần chạy tìm được một lát cắt nhỏ nhất, kiểm tra kết quả bằng một chương trình tính luồng, và so sánh tỷ lệ này với cận $1/190$.
