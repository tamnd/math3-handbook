---
title: "Các phần có kích thước log n"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/05-esst-logarithm.md
source_hash: "06258dc5"
translator: agent
reviewed_by: ""
---

Trong @thm:esst-erdos-stone, kích thước $t$ của các phần là cố định. Nếu số cạnh được cố định ở mức $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ thì $t$ có thể tăng nhanh đến đâu theo $n$? Với $r = 1$, cận Kővári-Sós-Turán đã cho một câu trả lời. Một đồ thị có mật độ $p$ chứa $K_{t,t}$ khi $\frac{1}{2} (t-1)^{1/t} n^{2 - 1/t}$ nhỏ hơn $p \, n^2/2$ một khoảng nhỏ, và điều này đúng với $t$ đến khoảng $\log n / \log(1/p)$. Ta sẽ chỉ ra rằng $\log n$ là cấp đúng với mọi $r$.

Chứng minh ở @sec:esst-blowup không cho điều này. Nó dùng các siêu đồ thị, và ở đó các phần chỉ có kích thước $(\log n)^{1/r}$, như số mũ trong @thm:esst-erdos-partite cho thấy. Với các đồ thị ta có thể làm tốt hơn, vì một đỉnh kề với mọi đỉnh của một tập tạo thành một clique cùng với mỗi clique bên trong tập đó. Bổ đề sau đây dùng điều này, với một ý tưởng của Nikiforov [@nikiforov2008]: đồ thị đa phần đầy đủ được dựng quanh các clique rời nhau mà ta giữ lại.

Ta cần một từ mới. Cho $\mathcal{M}$ là một tập các clique có $s$ đỉnh trong một đồ thị $G$. Một $K_s(t)$ *được phủ* là một bản sao của $K_s(t)$ trong $G$ có tính chất sau. Các đỉnh của nó có thể chia thành $t$ thành viên rời nhau của $\mathcal{M}$, mỗi thành viên có đúng một đỉnh trong mỗi lớp của bản sao. Với $s = 1$, một clique là một đỉnh, và một bản sao của $K_1(t)$ là một tập gồm $t$ đỉnh.

::: lemma lem:esst-covered (Nhiều clique cho các phần lớn)
Cho $s \ge 1$ và $0 < \alpha \le 1$. Có $c > 0$ và $n_0$, phụ thuộc vào $s$ và $\alpha$, sao cho khẳng định sau đúng với mỗi đồ thị $G$ trên $n \ge n_0$ đỉnh. Nếu $\mathcal{M}$ là một tập gồm ít nhất $\alpha n^s$ clique có $s$ đỉnh trong $G$, thì $G$ có một $K_s(t)$ được phủ với $t \ge c \log n$.
:::

::: proof
Ta quy nạp theo $s$. Với $s = 1$, tập $\mathcal{M}$ có ít nhất $\alpha n$ đỉnh, và $\alpha n \ge \log n$ với $n$ lớn. Vậy có thể lấy $c = 1$.

Cho $s \ge 2$, và giả sử bổ đề đúng với $s - 1$ và $\alpha/2$, với hằng số $c'$. Một hằng số nhỏ hơn cũng dùng được, nên ta có thể giả sử $c' \le \frac{1}{3}$.

*Các clique có nhiều cách mở rộng.* Với một clique $R$ có $s - 1$ đỉnh, gọi $d(R)$ là số đỉnh $v$ với $R \cup \{v\} \in \mathcal{M}$. Khi đó $\sum_R d(R) = s \lvert \mathcal{M} \rvert \ge \alpha n^s$. Gọi $\mathcal{N}$ là tập các clique $R$ với $d(R) \ge \frac{\alpha}{2} n$. Các clique khác đóng góp tổng cộng không quá $n^{s-1} \cdot \frac{\alpha}{2} n$, và $d(R) \le n$ với mỗi $R$. Vậy $\lvert \mathcal{N} \rvert \, n \ge \frac{\alpha}{2} n^s$, tức là $\lvert \mathcal{N} \rvert \ge \frac{\alpha}{2} n^{s-1}$.

*Quy nạp.* Đặt $m = \lceil c' \log n \rceil$. Với $n$ lớn, giả thiết quy nạp cho một $K_{s-1}(t')$ được phủ đối với $\mathcal{N}$, với $t' \ge c' \log n$, nên $t' \ge m$. Giữ lại $m$ clique rời nhau của nó, $R_1, \dots, R_m$, và bỏ các đỉnh khác. Ta được một $K_{s-1}(m)$ được phủ.

*Các mở rộng chung.* Nối một chỉ số $i \in \{1, \dots, m\}$ với một đỉnh $v$ của $G$ nếu $R_i \cup \{v\} \in \mathcal{M}$. Có ít nhất $\frac{\alpha}{2} n m$ cặp như vậy. Gọi $L$ là tập các đỉnh $v$ được nối với ít nhất $\frac{\alpha}{4} m$ chỉ số. Các đỉnh khác nằm trong không quá $\frac{\alpha}{4} n m$ cặp, nên $\lvert L \rvert \, m \ge \frac{\alpha}{4} n m$ và $\lvert L \rvert \ge \frac{\alpha}{4} n$. Đặt $a = \lceil \frac{\alpha}{4} m \rceil$. Với mỗi $v \in L$, chọn một tập $I_v$ gồm $a$ chỉ số được nối với $v$. Có nhiều nhất $2^m \le 2 \cdot 2^{c' \log n} \le 2 n^{1/3}$ tập chỉ số. Vậy có một tập $I$ bằng $I_v$ với mọi $v$ trong một tập $W$ thỏa mãn
$$ \lvert W \rvert \ge \frac{\alpha n / 4}{2 n^{1/3}} = \frac{\alpha}{8} n^{2/3} \ge n^{1/2} \ge a $$ {#eq:esst-last-part}
với $n$ lớn.

*Lớp mới.* Chọn các đỉnh khác nhau $u_i \in W$ với $i \in I$. Mỗi $u_i$ kề với mọi đỉnh của $R_j$ với mọi $j \in I$, vì $R_j \cup \{u_i\}$ là một clique trong $\mathcal{M}$. Cũng vì lý do đó, $u_i$ không nằm trong $R_j$ nào với $j \in I$. Vậy các đỉnh của các $R_j$ với $j \in I$, trong $s - 1$ lớp của chúng, và lớp mới $\{u_i : i \in I\}$ tạo thành một bản sao của $K_s(a)$. Bản sao này chia được thành các clique rời nhau $R_i \cup \{u_i\} \in \mathcal{M}$, $i \in I$. Vậy nó được phủ, và $a \ge \frac{\alpha}{4} c' \log n$. Bổ đề đúng với $s$, với $c = \alpha c'/4$.
:::

::: theorem thm:esst-log (Bollobás và Erdős)
Cho $r \ge 1$ và $\varepsilon > 0$. Có $c > 0$ và $n_0$, phụ thuộc vào $r$ và $\varepsilon$, sao cho mọi đồ thị trên $n \ge n_0$ đỉnh có ít nhất $\left(1 - \frac{1}{r} + \varepsilon\right) \frac{n^2}{2}$ cạnh đều chứa $K_{r+1}(t)$ với một $t \ge c \log n$ nào đó.
:::

::: proof
Ta có $\pi(K_{r+1}) = 1 - \frac{1}{r}$ theo @thm:tur-turan và @prop:tur-edge-count, và $\frac{n^2}{2} \ge \binom{n}{2}$. Theo @thm:esst-supersaturation, đồ thị có ít nhất $\delta n^{r+1}$ bản sao của $K_{r+1}$ với $n$ lớn, trong đó $\delta > 0$ phụ thuộc vào $r$ và $\varepsilon$, và $\delta \le 1$. Áp dụng @lem:esst-covered với $s = r + 1$, $\alpha = \delta$ và tập $\mathcal{M}$ gồm tất cả các clique có $r + 1$ đỉnh.
:::

Một bản sao của $K_{r+1}(t)$ chứa $K_{r+1}(t')$ với mỗi $t' \le t$. Vậy định lý này bao hàm @thm:esst-erdos-stone, và chứng minh của nó không dùng @sec:esst-partite hay @sec:esst-blowup.

::: proposition prop:esst-log-sharp (Đây là cấp tốt nhất)
Cho $r \ge 1$ và $0 < \varepsilon < \frac{1}{r}$. Có $C$ và $n_0$, phụ thuộc vào $r$ và $\varepsilon$, với tính chất sau. Với mỗi $n \ge n_0$, có một đồ thị trên $n$ đỉnh có ít nhất $\left(1 - \frac{1}{r} + \varepsilon\right) \frac{n^2}{2}$ cạnh và không chứa $K_{r+1}(t)$ nào với $t \ge C \log n$.
:::

::: proof
Đặt $q = 1 - \frac{1}{r} + \varepsilon < 1$ và $p = \frac{1 + q}{2}$, nên $q < p < 1$. Ta lấy đồ thị ngẫu nhiên $G(n, p)$ và chỉ ra rằng nó có cả hai tính chất với xác suất tiến tới 1. Vì $r \ge 1$, một đồ thị chứa $K_{r+1}(t)$ thì chứa $K_{t,t}$. Vậy chỉ cần loại trừ $K_{t,t}$.

*Không có $K_{t,t}$ lớn.* Đặt $t = \lceil 3 \log n / \log(1/p) \rceil$. Một bản sao của $K_{t,t}$ được cho bởi hai tập rời nhau gồm $t$ đỉnh, nên có nhiều nhất $n^{2t}$ bản sao có thể có. Mỗi bản sao có $t^2$ cạnh. Số bản sao kỳ vọng không quá
$$ n^{2t} p^{t^2} = \exp\left( 2t \log n - t^2 \log \frac{1}{p} \right) \le \exp\left( - \frac{t^2}{3} \log \frac{1}{p} \right) , $$
vì $\log n \le \frac{t}{3} \log \frac{1}{p}$. Số này tiến tới 0, và theo bất đẳng thức Markov (@thm:markov-inequality), xác suất có một bản sao cũng tiến tới 0. Một đồ thị không chứa $K_{t,t}$ thì không chứa $K_{t',t'}$ nào với $t' \ge t$.

*Đủ cạnh.* Số cạnh có kỳ vọng $p \binom{n}{2}$ và phương sai $p(1-p) \binom{n}{2} \le n^2$. Kỳ vọng là $\frac{pn^2}{2} - \frac{pn}{2}$, lớn hơn $\frac{qn^2}{2}$ ít nhất $\frac{(p - q) n^2}{4}$ với $n$ lớn. Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality), số cạnh nhỏ hơn $\frac{qn^2}{2}$ với xác suất không quá $16/((p-q)^2 n^2)$, và xác suất này tiến tới 0.

Vậy với $n$ lớn, có một đồ thị có cả hai tính chất. Lấy $C = 4/\log(1/p)$, số này ít nhất là $t/\log n$ với $n$ lớn.
:::

Với $r = 1$ và mật độ $\frac{1}{2}$, ta có thể tính cả hai phía. @fig:esst-logarithm cho thấy $t$ lớn nhất mà @thm:tur-kst cho với mọi đồ thị. Hình đó cũng cho một $t$ mà có đồ thị tránh được, tính từ số bản sao trung bình trong $G(n, \frac{1}{2})$.

::: figure fig:esst-logarithm {fig=d7-esst-logarithm width=1}
Kích thước $t$ của các phần theo $\log_2 n$, với $n = 2^4, 2^6, \dots, 2^{40}$ và các đồ thị có ít nhất $\frac{1}{2} \binom{n}{2}$ cạnh. Các điểm phía dưới: số $t$ lớn nhất sao cho cận của @thm:tur-kst cho một $K_{t,t}$ trong mỗi đồ thị này. Các điểm phía trên: số $t$ nhỏ nhất sao cho $G(n, \frac{1}{2})$ có trung bình ít hơn $\frac{1}{2}$ bản sao của $K_{t,t}$, nên có một đồ thị trong số này không chứa bản sao nào.
:::

Số $c$ phụ thuộc vào $\varepsilon$ và $r$ như thế nào? Chứng minh ở trên cho một số nhỏ. Bollobás và Erdős đã chỉ ra cấp $\log n$ [@bollobaserdos1973]. Chvátal và Szemerédi đã chỉ ra rằng với $\varepsilon$ nhỏ, $c$ có thể là một hằng số chia cho $\log(1/\varepsilon)$, và hằng số này không phụ thuộc vào $r$ [@chvatalszemeredi1981]. Ta phát biểu điều này và không dùng nó.

::: pitfall pit:esst-log-hypergraph (Không đúng với siêu đồ thị)
@lem:esst-covered sai nếu $\mathcal{M}$ được thay bằng tập cạnh của một siêu đồ thị $s$-đều dày với $s \ge 3$. Khi đó $K^{(s)}(t)$ lớn nhất có thể chỉ có $t$ cấp $(\log n)^{1/(s-1)}$, theo phép đếm của @prop:esst-log-sharp trong một siêu đồ thị $s$-đều ngẫu nhiên. Chứng minh hỏng ở bước cuối cùng: một đỉnh mới tạo thành cạnh với mỗi $R_i$ không nhất thiết tạo thành cạnh với các tập hỗn hợp lấy đỉnh từ các $R_i$ khác nhau.
:::

::: check chk:esst-logarithm
1. Chứng minh của @lem:esst-covered dùng điều $\mathcal{M}$ gồm các clique ở đâu?
2. Chứng minh chọn $c' \le \frac{1}{3}$. Điều gì không ổn nếu $c' = 2$?
3. Vì sao @prop:esst-log-sharp cần $\varepsilon < \frac{1}{r}$?
:::
