---
title: "Bài tập"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/exercises.md
source_hash: "9fbec2d1"
translator: agent
reviewed_by: ""
---

::: exercise exr:dimr-mean {level=1}
Cho $Y = Z_1^2 + \dots + Z_k^2$ với các $Z_i$ chuẩn tắc độc lập. Hãy chỉ ra rằng $\mathbb{E}[Y] = k$ và $\operatorname{Var}(Y) = 2k$. Dùng $\mathbb{E}[Z^4] = 3$ từ @sec:dimr-achlioptas.
:::

::: exercise exr:dimr-k-hundred {level=1}
Hãy tính $k = \lceil 4 \ln n/D \rceil$ của @thm:dimr-jl với $n = 100$ và $\varepsilon = 0.3$.
:::

::: exercise exr:dimr-one-dim {level=1}
Cho $k = 1$, nên $f(x) = \langle g, x \rangle$ với một vectơ chuẩn tắc $g$. Với một vectơ đơn vị $x$, hãy tính xác suất để $\lVert f(x) \rVert^2$ nằm trong $[\frac12, \frac32]$. Vì sao một hàng không giữ tốt khoảng cách nào?
:::

::: exercise exr:dimr-jaccard {level=1}
Cho $A = \{1, \dots, 7\}$ và $B = \{5, \dots, 9\}$. Hãy tính $J(A, B)$. Với xác suất bao nhiêu thì cả ba hàm MinHash độc lập đều cho $h(A) = h(B)$?
:::

::: exercise exr:dimr-bit-three {level=1}
Hai từ $16$ bit nằm ở khoảng cách $3$. Với xác suất bao nhiêu thì phép lấy mẫu bit cho chúng cùng một giá trị? Với xác suất bao nhiêu thì $g = (h_1, \dots, h_4)$ với $4$ vị trí độc lập làm được như vậy?
:::

::: exercise exr:dimr-lower-vs-upper {level=2}
Hãy chỉ ra rằng $(1 - \varepsilon)e^{\varepsilon} \le (1 + \varepsilon)e^{-\varepsilon}$ với $0 < \varepsilon < 1$. Vậy cận của @lem:dimr-chi-square cho đuôi dưới nhiều nhất bằng cận cho đuôi trên.
:::

::: exercise exr:dimr-pairs {level=2}
1. Chứng minh của @thm:dimr-jl dùng $\binom{n}{2}$ biến cố, không phải $n^2$. Vì sao như vậy là đủ?
2. Với hằng số $a$ nào thì $k \ge a \ln n/D$ làm xác suất thất bại nhỏ hơn $1/n^2$? Hãy tính $k$ với $n = 1000$ và $\varepsilon = 0.1$, và so sánh với bảng của @sec:dimr-keeps.
:::

::: exercise exr:dimr-sharp {level=2}
Hãy chỉ ra rằng cận $\varepsilon$ trong @prop:dimr-inner-product đạt được. Tìm một ánh xạ tuyến tính $f : \mathbb{R}^2 \to \mathbb{R}^2$ và các vectơ đơn vị trực giao $x, y$ thỏa mãn giả thiết với $\langle f(x), f(y) \rangle = \varepsilon$.
:::

::: exercise exr:dimr-angle-estimate {level=2}
Gọi $B$ là số các hàm trong $k$ hàm SimHash độc lập cho $x$ và $y$ các giá trị khác nhau, và đặt $\hat\theta = \pi B/k$.

1. Hãy chỉ ra rằng $\mathbb{E}[\hat\theta] = \theta$ và $\operatorname{Var}(\hat\theta) = \theta(\pi - \theta)/k$.
2. Cho $\theta = \pi/3$ và $k = 64$. Hãy chặn $\mathbb{P}(\lvert \hat\theta - \theta \rvert \ge \pi/12)$ bằng @thm:chebyshev-inequality, và so sánh với giá trị chính xác $0.1850$.
:::

::: exercise exr:dimr-minhash-rho {level=2}
Gọi hai tập là gần nếu $J \ge s_1$ và là xa nếu $J \le s_2$, trong đó $1 > s_1 > s_2 > 0$.

1. Hãy chỉ ra rằng MinHash có $p_1 = s_1$ và $p_2 = s_2$, và rằng $\rho \le (1 - s_1)/(1 - s_2)$.
2. Với $s_1 = 0.8$, $s_2 = 0.4$ và $n = 10^6$, hãy tính $\rho$, $k$ và $L$ của @thm:dimr-lsh.
:::

::: exercise exr:dimr-compute {level=2 compute=true}
Lấy $1000$ điểm của @sec:dimr-opening với hạt giống $(2026, 7)$. Hãy chiếu chúng bằng các ma trận Gauss với các số $k$ của @sec:dimr-keeps cho $n = 10^3$, với hạt giống $(2026, k)$. Với mỗi $k$, hãy báo cáo thay đổi tương đối nhỏ nhất và lớn nhất của một bình phương khoảng cách, và so sánh với $\varepsilon$.
:::

::: exercise exr:dimr-fourth-moment {level=2}
Cho $Q = r_1 x_1 + \dots + r_d x_d$ với các dấu ngẫu nhiên độc lập $r_j$ và một vectơ đơn vị $x$. Hãy chỉ ra rằng $\mathbb{E}[Q^4] = 3 - 2\sum_j x_j^4$. Hãy tính giá trị này với $x = \frac12(1, 1, 1, 1)$.
:::

::: exercise exr:dimr-tables {level=3}
Với $k$ cố định, một truy vấn của @thm:dimr-lsh cần khoảng $L = p_1^{-k}$ bảng để gặp một điểm gần, và mỗi bảng mang tới trung bình nhiều nhất $n p_2^k$ điểm xa. Vậy khối lượng công việc vào khoảng $W(k) = p_1^{-k}(1 + n p_2^k)$.

1. Hãy chỉ ra rằng $W(k) \ge n^\rho$ với mọi số thực $k \ge 0$. Xét riêng hai trường hợp $p_2^k \le 1/n$ và $p_2^k \ge 1/n$.
2. Hãy chỉ ra rằng $k = \log_{1/p_2} n$ cho $W(k) = 2n^\rho$. Bộ nhớ của các bảng là bao nhiêu?
:::

::: exercise exr:dimr-simplex-lower {level=3}
Cho $0 < \varepsilon < \frac13$ và $n \ge 2$. Giả sử một ánh xạ tuyến tính $f : \mathbb{R}^n \to \mathbb{R}^k$ thỏa mãn @eq:dimr-jl với $n + 1$ điểm $0, e_1, \dots, e_n$. Đặt $v_i = f(e_i)/\lVert f(e_i) \rVert$.

1. Hãy chỉ ra rằng $\lvert \langle v_i, v_j \rangle \rvert \le \delta = 2\varepsilon/(1 - \varepsilon) < 1$ với $i \ne j$.
2. Cho $A$ là một ma trận $n \times n$ đối xứng nửa xác định dương với $a_{ii} = 1$ và $\lvert a_{ij} \rvert \le \eta$ với $i \ne j$. Hãy chỉ ra rằng $\operatorname{rank} A \ge n/(1 + (n - 1)\eta^2)$. Dùng $(\operatorname{tr} A)^2 \le \operatorname{rank} A \cdot \operatorname{tr}(A^2)$.
3. Ma trận có các phần tử $\langle v_i, v_j \rangle^t$ là ma trận Gram của các tenxơ $v_i^{\otimes t}$, và các tenxơ này nằm trong một không gian có số chiều $\binom{k + t - 1}{t}$. Với $t = \lceil \ln n/(2 \ln(1/\delta)) \rceil$, hãy chỉ ra rằng $\binom{k + t - 1}{t} > n/2$.
4. Cho $\varepsilon = 1/10$ và $n = 10^6$. Phần 2 cho cận nào của $k$ khi áp dụng cho $A = (\langle v_i, v_j \rangle)$, và phần 3 cho cận nào?
5. Dùng $\binom{m}{t} \le (em/t)^t$ để chỉ ra rằng với mỗi $\varepsilon \le 1/6$ cố định, có $c > 0$ sao cho $k \ge c \ln n$ với mọi $n$ đủ lớn.
:::

::: exercise exr:dimr-sparse {level=3}
Cho $d = mk$. Rút một ánh xạ $\pi : \{1, \dots, d\} \to \{1, \dots, k\}$ ngẫu nhiên đều trong số các ánh xạ nhận mỗi giá trị đúng $m$ lần, và các dấu ngẫu nhiên độc lập $\sigma_1, \dots, \sigma_d$. Cho $R$ có phần tử $\sigma_j$ tại vị trí $(\pi(j), j)$ và số $0$ ở các chỗ khác, và đặt $f(x) = Rx$.

1. Hãy chỉ ra rằng $\mathbb{E}\lVert f(x) \rVert^2 = \lVert x \rVert^2$.
2. Cho $x = (e_1 + e_2)/\sqrt 2$. Hãy chỉ ra rằng $\lVert f(x) \rVert^2$ bằng $0$ hoặc $2$ với xác suất $(m - 1)/(d - 1)$. Hãy tính xác suất này với $d = 10^4$ và $k = 100$.
3. Gọi một vectơ đơn vị là trải đều nếu $\lvert x_j \rvert = 1/\sqrt d$ với mọi $j$. Hãy chỉ ra rằng với một $x$ như vậy, $\lVert f(x) \rVert^2$ có phân phối của $(Q_1^2 + \dots + Q_k^2)/k$ trong @sec:dimr-achlioptas, với một vectơ đơn vị của $\mathbb{R}^m$. Suy ra $\mathbb{P}(\lVert f(x) \rVert^2 \ge 1 + \varepsilon) \le ((1 + \varepsilon)e^{-\varepsilon})^{k/2}$.
:::

::: exercise exr:dimr-achlioptas-lower {level=4}
Hãy chứng minh đuôi dưới của @thm:dimr-achlioptas qua các bước sau, như Achlioptas đã làm [@achlioptas2003, Section 5].

1. Hãy chỉ ra rằng $e^{-y} \le 1 - y + y^2/2$ với $y \ge 0$. Cùng với @exr:dimr-fourth-moment, hãy suy ra $\mathbb{E}[e^{-tQ^2}] \le 1 - t + 3t^2/2$ với $t > 0$.
2. Hãy chỉ ra rằng $\mathbb{P}(Q_1^2 + \dots + Q_k^2 \le (1 - \varepsilon)k) \le \bigl((1 - t + 3t^2/2) e^{t(1 - \varepsilon)}\bigr)^k$.
3. Hãy chỉ ra rằng $\ln(1 + u) \le u - u^2/2 + u^3/3$ với $-1 < u \le 0$.
4. Cho $0 < s < \frac14$, $t = s$, $\varepsilon = 2s/(1 - 2s)$ và $u = -s + 3s^2/2$; khi đó $t = \varepsilon/(2(1 + \varepsilon))$. Hãy chỉ ra rằng
$$ (1 - 2s)^3
    \Bigl( \frac{\varepsilon^3}{6} - \frac{\varepsilon^2}{4} - t(1 -
    \varepsilon) - u + \frac{u^2}{2} - \frac{u^3}{3} \Bigr) = G(s) , $$
trong đó $G(s) = s^3\bigl(\frac16 + \frac{21}{8}s - \frac32 s^2 - \frac{235}{24}s^3 + \frac{147}{4}s^4 - \frac{63}{2}s^5 + 9s^6\bigr)$. Một hệ đại số máy tính có thể giúp ích.
5. Hãy chỉ ra rằng $G(s) > 0$ trên $(0, \frac14)$, và kết luận về đuôi dưới. Vì sao bước này thất bại nếu không có số hạng $u^3/3$?
:::

::: exercise exr:dimr-lean {level=2 lean=true}
Trong Lean, hãy chứng minh rằng $D = \varepsilon^2/2 - \varepsilon^3/3$ là dương với mọi số thực $\varepsilon$ thỏa mãn $0 < \varepsilon < 1$. Chỉ bất đẳng thức này được hình thức hóa, còn bổ đề dùng nó thì không.

```lean
import Mathlib

theorem dimr_D_pos (ε : ℝ) (h0 : 0 < ε) (h1 : ε < 1) :
    0 < ε ^ 2 / 2 - ε ^ 3 / 3 := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói rằng một ánh xạ từ $10^4$ chiều xuống $300$ chiều phải làm mất thông tin. Câu này đúng theo nghĩa nào, và vì sao nó không mâu thuẫn với @sec:dimr-opening?
- @thm:dimr-lsh chỉ thắng một phép tìm kiếm toàn bộ khi $n$ lớn. Với phép lấy mẫu bit và $c = 2$, khi nào $kL$ lớn hơn $n$?
- *Dạy lại cho người khác.* Hãy giải thích @prop:dimr-minhash trên bảng trong mười phút. Bắt đầu với hai tập nhỏ, và chỉ ra vì sao phần tử đầu tiên của hợp có phân phối đều.
- Dự án: lưu các tập từ của vài trăm văn bản ngắn bằng các bảng MinHash, và tìm các bản gần giống. Ghi lại $k$, $L$, các hạt giống và tỷ lệ các cặp gần giống tìm được.
