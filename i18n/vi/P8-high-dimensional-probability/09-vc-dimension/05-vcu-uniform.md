---
title: "Luật đều"
source: content/P8-high-dimensional-probability/09-vc-dimension/05-vcu-uniform.md
source_hash: "76b4c80f"
translator: agent
reviewed_by: ""
---

Phép đối xứng hóa thay sai số bằng các tổng có dấu trên mẫu. Hàm tăng trưởng cho biết rằng có ít tổng khác nhau, và giá trị lớn nhất của ít biến dưới Gauss thì nhỏ.

::: theorem thm:vcu-uniform (Luật đều cho một lớp tập hợp) {lean="none: Mathlib không có phép đối xứng hóa và không có cận cho kỳ vọng của một giá trị lớn nhất"}
Cho $\mathcal{A}$ là một lớp tập hợp thỏa mãn quy tắc về cận trên đúng, có hàm tăng trưởng $\Pi$. Khi đó với mọi phân phối $P$ và mọi $N \ge 1$
$$ \mathbb{E} \sup_{A \in \mathcal{A}} \lvert P_N(A) - P(A) \rvert \le 2 \sqrt{\frac{2 \log(2 \Pi(N))}{N}} . $$ {#eq:vcu-uniform}
Nếu $\mathcal{A}$ có số chiều VC $d$ và $N \ge d \ge 1$ thì $\log(2 \Pi(N)) \le \log 2 + d \log(eN/d)$.
:::

::: proof
Theo @thm:vcu-symmetrization, chỉ cần chứng tỏ rằng
$$ \mathbb{E} \sup_{A \in \mathcal{A}} \Big\lvert \frac1N \sum_{i=1}^N \varepsilon_i \mathbf{1}_A(X_i) \Big\rvert \le \sqrt{\frac{2 \log(2\Pi(N))}{N}} . $$
Các dấu độc lập với mẫu, nên ta có thể giữ mẫu cố định và lấy kỳ vọng theo các dấu trước. Với một mẫu cố định, tập $T$ gồm các vectơ $t = (\mathbf{1}_A(X_1), \ldots, \mathbf{1}_A(X_N))$ là hữu hạn, có nhiều nhất $\Pi(N)$ phần tử. Đặt $V_t = \frac1N \sum_i \varepsilon_i t_i$. Vì $\cosh u \le e^{u^2/2}$ và $t_i \in \{0, 1\}$, ta có
$$ \mathbb{E} e^{\lambda V_t} = \prod_{i=1}^N \cosh\Big( \frac{\lambda t_i}{N} \Big) \le e^{\lambda^2/(2N)} \qquad (\lambda \in \mathbb{R}) . $$
Vậy phần thứ hai của @prop:sgv-maximum với $\sigma = 1/\sqrt N$ cho $\mathbb{E} \max_{t \in T} \lvert V_t \rvert \le \sqrt{2 \log(2\Pi(N))/N}$. Cận này đúng với mọi mẫu, và lấy kỳ vọng theo mẫu, ta được @eq:vcu-uniform. Khẳng định cuối là @eq:vcu-sauer.
:::

Nhân tử $2$ bên trong lôgarit đến từ giá trị tuyệt đối. Khi không có giá trị tuyệt đối, phần thứ nhất của @prop:sgv-maximum cho
$$ R_N(\mathcal{A}) \le \sqrt{\frac{2 \log \Pi(N)}{N}} , $$ {#eq:vcu-one-sided}
trong đó $R_N(\mathcal{A})$ là độ phức tạp Rademacher của các hàm chỉ.

::: example ex:vcu-ten-thousand (Nửa mặt phẳng và 10000 điểm)
Cho $P$ là một phân phối trên $\mathbb{R}^2$ có hàm mật độ, và $N = 10000$. Tổng trong @eq:vcu-sauer với $d = 3$ là $1.67 \cdot 10^{11}$, và @eq:vcu-uniform cho $0.146$. Với xác suất $1$, mẫu ở vị trí tổng quát. Vậy trong chứng minh, ta có thể dùng $c(N) = 99990002$ từ @eq:vcu-count thay cho $\Pi(N)$, và cận trở thành $0.124$. Với phân phối Gauss chuẩn tắc và $N = 1000$, cận dùng $c(N)$ là $0.341$. Trung bình trên $20$ mẫu mô phỏng là $0.0425$, nhỏ hơn tám lần.
:::

Không thể bỏ nhân tử $\sqrt{d/N}$: với $N \ge d \ge 2$, có một phân phối $P$ sao cho kỳ vọng của sai số lớn nhất ít nhất là $\frac{1}{2\sqrt{10}} \sqrt{d/N}$ (@exr:vcu-lower).

Theo @prop:vcu-tail, khi cộng thêm $\sqrt{2 \log(1/\delta)/N}$ vào cận trên của định lý, ta được một cận cho chính sai số lớn nhất, với xác suất ít nhất là $1 - \delta$. Lấy $\delta = N^{-2}$. Khi đó bổ đề Borel-Cantelli thứ nhất (@thm:borel-cantelli-first) chứng tỏ rằng sai số tiến tới $0$ hầu chắc chắn, với mỗi lớp có số chiều VC hữu hạn và thỏa mãn quy tắc về cận trên đúng. Với các nửa đường thẳng, ta lại được định lý Glivenko-Cantelli.

## Lớp nào có một luật đều?

Cận @eq:vcu-uniform không chứa phân phối $P$. Ta lấy tính chất này làm định nghĩa. Một lớp $\mathcal{A}$ thỏa mãn một **luật số lớn đều** nếu
$$ \sup_P \, \mathbb{E} \sup_{A \in \mathcal{A}} \lvert P_N(A) - P(A) \rvert \to 0 \qquad (N \to \infty) , $$ {#eq:vcu-uniform-law}
trong đó cận trên đúng thứ nhất lấy trên mọi độ đo xác suất trên $S$. Vậy có một tốc độ chung cho mọi $P$.

::: theorem thm:vcu-characterization (Số chiều hữu hạn và luật đều) {lean="none: Mathlib không có luật đều cho một lớp tập hợp"}
Cho $\mathcal{A}$ là một lớp tập hợp thỏa mãn quy tắc về cận trên đúng. Lớp này thỏa mãn một luật số lớn đều khi và chỉ khi số chiều VC của lớp là hữu hạn. Nếu số chiều này là vô cực thì cận trên đúng theo $P$ trong @eq:vcu-uniform-law bằng $1$ với mọi $N$.
:::

::: proof
Cho số chiều $d$ hữu hạn. Nếu $d \ge 1$ thì vế phải của @eq:vcu-uniform không vượt quá $2 \sqrt{2(\log 2 + d \log(eN/d))/N}$ với $N \ge d$ và với mọi $P$, và số này tiến tới $0$. Nếu $d = 0$ thì $\Pi(N) = 1$, và vế phải của @eq:vcu-uniform cũng tiến tới $0$.

Cho số chiều là vô cực. Cố định $N$ và một số $M > N$. Có một tập $F$ gồm $M$ điểm bị tách hoàn toàn. Cho $P$ là phân phối đều trên $F$. Với một mẫu từ $P$, cho $D \subset F$ là tập các giá trị $X_1, \ldots, X_N$. Lớp $\mathcal{A}$ cắt ra $D$, nên có $A \in \mathcal{A}$ với $A \cap F = D$. Khi đó $P_N(A) = 1$ và $P(A) = \lvert D \rvert / M \le N/M$. Vậy sai số lớn nhất ít nhất là $1 - N/M$ với mọi mẫu, và $M$ là tùy ý.
:::

Nếu chỉ xét một phân phối $P$ thì lớp có thể lớn hơn. Cho $\mathcal{A}$ gồm mọi tập con của $S = \{1, 2, \ldots\}$. Lớp này có số chiều vô cực, và thỏa mãn quy tắc về cận trên đúng với lớp con đếm được là các tập hữu hạn. Với một phân phối $P$ có các khối lượng $p_k$, sai số lớn nhất là $\frac12 \sum_k \lvert P_N(\{k\}) - p_k \rvert$, và kỳ vọng của số hạng thứ $k$ không vượt quá $\min(2p_k, \sqrt{p_k/N})$. Vậy kỳ vọng của sai số lớn nhất tiến tới $0$ với mỗi $P$, theo định lý hội tụ bị trội cho tổng theo $k$. Nhưng tốc độ phụ thuộc vào $P$, và không có tốc độ nào đúng cho mọi phân phối.

::: check chk:vcu-uniform
1. Trong chứng minh của @thm:vcu-uniform, ở những bước nào việc $\Pi(N)$ đếm các vectơ tại $N$ điểm, chứ không đếm các tập của $\mathcal{A}$, là quan trọng?
2. Một lớp có số chiều VC là $10$. Hãy chặn kỳ vọng của sai số lớn nhất với $N = 10^6$.
3. Cho $\mathcal{A}$ là lớp trong @ex:vcu-sine. Từ @thm:vcu-characterization, có suy ra được luật đều cho một phân phối $P$ cố định có hàm mật độ là đúng hay là sai không?
:::
