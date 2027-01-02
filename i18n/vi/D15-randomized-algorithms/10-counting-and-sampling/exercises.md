---
title: "Bài tập"
source: content/D15-randomized-algorithms/10-counting-and-sampling/exercises.md
source_hash: "3b2b02de"
translator: agent
reviewed_by: ""
---

::: exercise exr:cntg-kmn {level=1}
Hãy đếm các cặp ghép của các đồ thị hai phía đầy đủ $K_{2,2}$ và $K_{3,3}$ theo kích thước của chúng. Hãy chỉ ra rằng $K_{m,n}$ có $\sum_{k \ge 0} \binom{m}{k} \binom{n}{k} k!$ cặp ghép.
:::

::: exercise exr:cntg-fibonacci {level=1}
Cho $P_n$ là đường đi có $n$ đỉnh. Hãy chỉ ra rằng $|\mathcal{M}(P_n)| = F_{n+1}$, trong đó $F_1 = F_2 = 1$ và $F_{r+1} = F_r + F_{r-1}$. Hãy chia các cặp ghép theo việc chúng có chứa cạnh cuối cùng hay không. Hãy cho các giá trị với $P_2, \dots, P_8$.
:::

::: exercise exr:cntg-p4-ratio {level=1}
Lấy đường đi $P_4$ với các cạnh $e_1 = 12$, $e_2 = 23$, $e_3 = 34$ theo thứ tự này.

1. Hãy tìm $|\mathcal{M}(G_i)|$ với $0 \le i \le 3$ và ba tỉ số của @prop:cntg-matching-ratios.
2. Mỗi $X_i$ là tỉ lệ của $s = 10$ mẫu chính xác của $\mathcal{M}(G_i)$ không chứa $e_i$. Hãy tìm giá trị chính xác của $\operatorname{Var} Y/(\mathbb{E} Y)^2$ với $Y = X_1 X_2 X_3$, và so sánh nó với cận của @thm:cntg-product-estimator với $c = 1$.
:::

::: exercise exr:cntg-log-estimate {level=1}
Cho $0 < \varepsilon \le 1$. Một thuật toán cho ra một số $L$ với $|L - \ln f(x)| \le \varepsilon/2$ với xác suất ít nhất là $1 - \delta$. Hãy chỉ ra rằng $e^L$ là một ước lượng $(\varepsilon, \delta)$ của $f(x)$.
:::

::: exercise exr:cntg-two-clauses {level=1}
Lấy công thức $(x_1 \wedge x_2) \vee (x_2 \wedge x_3)$ theo các biến $x_1, x_2, x_3$. Hãy tìm các tập $S_1$ và $S_2$ của @alg:cntg-karp-luby, số $W$, số nghiệm và xác suất $p$ của một lần trúng. Với $\varepsilon = \frac12$, hãy tìm số lần thử $N$ của @thm:cntg-karp-luby, và phương sai tương đối chính xác $\operatorname{Var} Z/|S|^2$ với $N$ này.
:::

::: exercise exr:cntg-variance-bound {level=2}
Chứng minh của @thm:cntg-product-estimator dùng $e^t \le 1 + t + (e - 2) t^2$ với $0 \le t \le 1$.

1. Hãy chứng minh bất đẳng thức này từ chuỗi của $e^t$.
2. Hãy chỉ ra rằng cận $\varepsilon^2/8$ của định lý lớn hơn giá trị thật nhiều nhất là hai lần: nếu $\operatorname{Var} X_i = c\mu_i^2/s$ với mọi $i$ và $s = 16 c\ell/\varepsilon^2$ thì $\operatorname{Var} Y/(\mathbb{E} Y)^2 \ge \varepsilon^2/16$.
:::

::: exercise exr:cntg-plain-monte-carlo {level=2}
Ước lượng Monte Carlo đơn giản cho một công thức có $n$ biến rút $N$ phép gán đều và cho ra $2^n$ nhân với tỉ lệ các phép gán thỏa mãn công thức.

1. Với công thức $x_1 \wedge \dots \wedge x_n$, hãy chỉ ra rằng ước lượng bằng $0$ với xác suất ít nhất là $1 - N 2^{-n}$.
2. Hãy kết luận rằng bộ ước lượng cần $N \ge 3 \cdot 2^{n-2}$ để có bảo đảm của @def:cntg-fpras trên công thức này, với mọi $\varepsilon < 1$.
3. Vì sao bộ ước lượng của Karp và Luby không gặp vấn đề này?
:::

::: exercise exr:cntg-independent-sets {level=2}
Cho $\mathcal{I}(H)$ là tập các tập độc lập của một đồ thị $H$.

1. Hãy chỉ ra rằng các tập độc lập là tự quy dẫn (@def:cntg-self-reducible): hãy cho các con của một nút và song ánh.
2. Cho $e = uv$ là một cạnh của $H$. Hãy chỉ ra rằng $|\mathcal{I}(H)| \ge \frac12 |\mathcal{I}(H - e)|$.
3. Với đường đi $P_3$ có các cạnh $12$ và $23$, hãy tìm $|\mathcal{I}(G_0)|$, $|\mathcal{I}(G_1)|$ và $|\mathcal{I}(G_2)|$. Hãy làm tương tự với chu trình $C_4$ có các cạnh $12, 23, 34, 41$.
4. Hãy giải thích cách @thm:cntg-jvv-counting biến một bộ lấy mẫu gần đều thời gian đa thức đầy đủ cho các tập độc lập thành một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho số lượng của chúng. Bạn dùng dạng nào trong hai dạng của định lý?
:::

::: exercise exr:cntg-exact-sampler {level=2}

1. Cho $\Omega$ là tự quy dẫn, và giả sử $f$ có thể được tính chính xác. Hãy chỉ ra rằng bước đi xuống cây, đi đến mỗi con với tỉ lệ chính xác của con đó, cho ra một phần tử đều của $\Omega(x)$ khi $\Omega(x) \ne \emptyset$.
2. Lấy các cặp ghép của đường đi $P_3$ với cây của @ex:cntg-self-reducible, và $\eta = \frac18$. Một bộ đếm cho $2e^{-\eta}$ với nút $P_3 - 1$ và cho số đếm chính xác tại mọi nút khác. Hãy tìm xác suất ước lượng $\tilde p$ của mỗi cặp ghép trong $3$ cặp ghép. Hãy tìm phân phối của đầu ra và khoảng cách của nó đến phân phối đều khi mọi lần thử đều chấp nhận.
3. Hãy làm tương tự với phép loại bỏ của bước 5 của @alg:cntg-jvv-sampler, trước tiên với $\beta = \frac13$ và sau đó với giá trị $\beta$ của bước 2, trong đó $d = 3$ và $\hat C = 3$.
:::

::: exercise exr:cntg-colouring-sharp {level=2}

1. Hãy chỉ ra rằng đẳng thức xảy ra trong @prop:cntg-colouring-ratios với $H = K_{\Delta + 1}$ và một cạnh $e$ bất kỳ, với mỗi $q \ge \Delta + 1$.
2. Lấy $K_3$ với các cạnh $12, 13, 23$ và $q = 3$. Hãy tìm kích thước của $\Omega_3(G_i)$ với $0 \le i \le 3$ và ba tỉ số.
3. Hãy chỉ ra rằng với $q = \Delta$, tỉ số có thể bằng $0$, nên cận $\frac12$ không còn đúng.
:::

::: exercise exr:cntg-grid {level=2 compute=true}
Hãy viết một chương trình đếm các cặp ghép của một đồ thị bằng phép đệ quy của @ex:cntg-self-reducible, và rút các cặp ghép đều chính xác bằng bước đi của @exr:cntg-exact-sampler.

1. Hãy tìm số cặp ghép của đồ thị lưới $4 \times 4$, với $24$ cạnh của nó.
2. Hãy chạy bộ ước lượng tích của @sec:cntg-product với các mẫu chính xác cho $\varepsilon = \frac12$, tức là với $s = \lceil 64 \cdot 24 \cdot 4 \rceil$ mẫu cho mỗi tỉ số, $20$ lần với các hạt giống cố định. Có bao nhiêu ước lượng nằm trong phạm vi $25\%$ quanh số đếm thật? Hãy so sánh với lời hứa của định lý.
:::

::: exercise exr:cntg-boxes {level=2}
Cho $R_1, \dots, R_n$ là các hình chữ nhật trong mặt phẳng có các cạnh song song với các trục. Hãy điều chỉnh @alg:cntg-karp-luby để ước lượng diện tích của hợp của chúng. Hãy chứng minh rằng ước lượng là không chệch, và rằng $N = \lceil 4n/\varepsilon^2 \rceil$ lần thử cho một sai số không quá $\varepsilon$ nhân với diện tích với xác suất ít nhất là $\frac34$. Cái giá của một lần thử là bao nhiêu?
:::

::: exercise exr:cntg-bias-constants {level=3}
Hãy thay đổi @thm:cntg-jvv-counting sao cho nó chỉ đòi $\rho_i \ge 1/k$ với một số nguyên $k \ge 2$.

1. Hãy chỉ ra rằng với dung sai $\eta = \varepsilon/(3k\ell)$, mỗi trung bình $\mu_i$ nằm giữa $(1 - \frac{\varepsilon}{3\ell}) \rho_i$ và $(1 + \frac{\varepsilon}{3\ell}) \rho_i$, và $\mu_i \ge 2/(3k)$.
2. Hãy chỉ ra rằng $\operatorname{Var} X_i \le c\mu_i^2/s$ với $c = \frac{3k}{2} - 1$.
3. Hãy kết luận rằng $s = \lceil 288 (3k - 2) \ell/\varepsilon^2 \rceil$ mẫu cho mỗi tỉ số cho cùng kết luận như định lý. Hãy kiểm tra rằng $k = 2$ cho các hằng số của định lý.
:::

::: exercise exr:cntg-bootstrap {level=3}
Bài tập này biến một bộ lấy mẫu có một dung sai cố định thành một bộ lấy mẫu có dung sai bất kỳ. Lấy các cặp ghép của một đồ thị $G$ có $n$ đỉnh và $m \ge 1$ cạnh. Giả sử một bộ lấy mẫu, với mỗi đồ thị $H$ có nhiều nhất $n$ đỉnh và nhiều nhất $m$ cạnh, cho ra một cặp ghép của $H$ có phân phối cách phân phối đều không quá $1/(24m(n + 1))$, trong thời gian $t$.

1. Hãy chỉ ra rằng chứng minh của @thm:cntg-jvv-sampling chỉ dùng sơ đồ với độ chính xác $\eta/2$, trong đó $\eta = 1/(2d + 2)$, và rằng độ sâu của cây của @ex:cntg-self-reducible cho $G$ thỏa mãn $d \le n$.
2. Hãy dùng @thm:cntg-jvv-counting để dựng, từ bộ lấy mẫu, một bộ đếm cho mỗi nút $H$ của cây, nằm trong phạm vi thừa số $1 \pm \frac{1}{4(n + 1)}$ của $|\mathcal{M}(H)|$ với xác suất ít nhất là $\frac34$.
3. Hãy kết luận rằng có một bộ lấy mẫu gần đều cho các cặp ghép của $G$ có thời gian chạy với dung sai $\delta$ không quá $t$ nhân với một đa thức theo $n$, $m$ và $\ln(1/\delta)$.
:::

::: exercise exr:cntg-cnf {level=3}
Một công thức ở dạng chuẩn hội là một hội của các mệnh đề tuyển, mỗi mệnh đề tuyển là một tuyển của các literal. Giả sử số phép gán thỏa mãn của nó có một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ. Hãy chỉ ra rằng tính thỏa được của các công thức này có một thuật toán ngẫu nhiên hóa chạy trong thời gian đa thức và không bao giờ sai trên một công thức không có nghiệm, theo các bước sau.

1. Hãy chỉ ra rằng một ước lượng nằm trong phạm vi thừa số $1 \pm \frac12$ là dương khi và chỉ khi công thức có một nghiệm.
2. Hãy cố định các biến lần lượt từng biến một: đặt $x_1 = 1$ nếu trung vị của các ước lượng cho công thức với $x_1 = 1$ là dương, và $x_1 = 0$ nếu ngược lại, và tiếp tục với $x_2, \dots, x_n$. Hãy dùng các trung vị với xác suất thất bại $\frac{1}{4n}$ cho mỗi lần gọi.
3. Chỉ cho ra "thỏa được" nếu phép gán cuối cùng thỏa mãn công thức. Hãy chỉ ra rằng thuật toán không bao giờ sai trên một công thức không có nghiệm, và rằng nó trả lời "thỏa được" với xác suất ít nhất là $\frac34$ trên một công thức có nghiệm. (D14 Chương 7 rút ra hệ quả NP $=$ RP.)
:::

::: exercise exr:cntg-volume {level=4}
Cho $K$ là một tập lồi trong mặt phẳng với $B(0, 1) \subseteq K \subseteq B(0, r)$, trong đó $B(0, t)$ là hình tròn bán kính $t$ tâm $0$ và $r > 1$. Đặt $k = \lceil 2 \log_2 r \rceil$ và $K_i = K \cap B(0, 2^{i/2})$ với $0 \le i \le k$.

1. Hãy chỉ ra rằng $K_0 = B(0, 1)$ và $K_k = K$.
2. Hãy chỉ ra rằng $K_i \subseteq \sqrt{2} \, K_{i-1}$ với $1 \le i \le k$. Hãy dùng việc $K$ lồi và chứa $0$. Hãy kết luận rằng $\mathrm{area}(K_{i-1}) \ge \frac12 \mathrm{area}(K_i)$.
3. Hãy viết $\mathrm{area}(K)$ dưới dạng $\pi$ nhân với một tích của $k$ tỉ số, mỗi tỉ số ít nhất là $1$.
4. Giả sử với mỗi $i$, một bộ lấy mẫu cho các điểm của $K_i$ có phân phối cách phân phối đều trên $K_i$ không quá $\eta = \varepsilon/(6k)$ theo khoảng cách biến phân toàn phần. Hãy chỉ ra rằng chứng minh của @thm:cntg-jvv-counting vẫn đúng với các diện tích thay cho các kích thước, và hãy cho ước lượng của $\mathrm{area}(K)$.
5. Với hình vuông $[-5, 5]^2$, hãy tìm $r$, $k$ và số mẫu cho mỗi tỉ số tại $\varepsilon = \frac12$.
:::

::: exercise exr:cntg-lean-median {level=2 lean=true}
Mẹo trung vị dựa trên một sự kiện về thứ tự. Cho $z_0, \dots, z_{2k}$ là các số thực, và cho $m$ là một trung vị: ít nhất $k + 1$ số $z_j$ không quá $m$, và ít nhất $k + 1$ số $z_j$ không nhỏ hơn $m$. Nếu ít nhất $k + 1$ số $z_j$ nằm trong khoảng $[a, b]$ thì $m \in [a, b]$. Hãy chứng minh điều này trên giấy, và sau đó trong Lean.

```lean
import Mathlib

theorem median_mem (k : ℕ) (z : Fin (2 * k + 1) → ℝ) (m a b : ℝ)
    (hle : k + 1 ≤ (Finset.univ.filter (fun j => z j ≤ m)).card)
    (hge : k + 1 ≤ (Finset.univ.filter (fun j => m ≤ z j)).card)
    (hin : k + 1 ≤ (Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b)).card) :
    a ≤ m ∧ m ≤ b := by
  sorry
```
:::
