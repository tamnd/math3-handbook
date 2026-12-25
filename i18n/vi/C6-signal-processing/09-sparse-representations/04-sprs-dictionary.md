---
title: "Từ điển, spark và độ kết hợp"
source: content/C6-signal-processing/09-sparse-representations/04-sprs-dictionary.md
source_hash: "beaea817"
translator: agent
reviewed_by: ""
---

Một bản ghi có thể chứa cùng lúc vài tiếng tách và vài âm thuần. Cả các mẫu lẫn cơ sở Fourier đều không cho một mô tả ngắn của nó. Nhưng $2m$ vectơ của cả hai cơ sở gộp lại thì cho được.

::: definition def:sprs-dictionary (Từ điển)
Một từ điển của $\mathbb{K}^m$ là một ma trận $A = (a_1 \ \dots \ a_N)$ có các cột có chuẩn $1$ và sinh ra $\mathbb{K}^m$. Nó là một **từ điển dư thừa** nếu $N > m$. Một biểu diễn của $y \in \mathbb{K}^m$ là một vectơ $x \in \mathbb{K}^N$ với $Ax = y$. Các biểu diễn thưa nhất là các nghiệm của bài toán
$$ \text{cực tiểu hóa } \lVert x \rVert_0 \quad \text{với ràng buộc} \quad Ax = y . $$ {#eq:sprs-l0}
:::

::: lean def:sprs-dictionary
:::

Các cột của một từ điển còn được gọi là các *nguyên tử* của nó. Với $N > m$, không gian null của $A$ có số chiều $N - m > 0$, nên mỗi $y$ có vô số biểu diễn. Chẳng hạn, với các cột $(1, 0)$, $(0, 1)$ và $\frac{1}{\sqrt2}(1, 1)$, vectơ $(2, 2)$ có các biểu diễn $(2, 2, 0)$ và $(0, 0, 2\sqrt2)$, cùng nhiều biểu diễn khác. Biểu diễn thứ hai là thưa nhất.

Theo ngôn ngữ của @sec:tfrq-frames, một từ điển là một khung. Khung đối ngẫu chính tắc của nó cho biểu diễn có chuẩn Euclid nhỏ nhất, và biểu diễn này hiếm khi thưa.

## Khi nào một biểu diễn thưa là duy nhất?

Hai biểu diễn $x$ và $z$ của cùng một $y$ khác nhau một vectơ của không gian null. Vậy câu hỏi là một vectơ khác không của không gian null có thể thưa đến mức nào.

::: definition def:sprs-spark (Spark)
Cho $A$ là một ma trận $m \times N$ với $N > m$. Khi đó **spark của ma trận** $A$ là số nhỏ nhất các cột phụ thuộc tuyến tính của $A$. Nói cách khác, nó là $\lVert v \rVert_0$ nhỏ nhất của một vectơ $v \ne 0$ với $Av = 0$. Ta viết $\operatorname{spark}(A)$ cho số này.
:::

::: lean def:sprs-spark
:::

$m + 1$ cột bất kỳ đều phụ thuộc tuyến tính, nên $\operatorname{spark}(A) \le m + 1$. Nếu không có cột nào bằng $0$ thì $\operatorname{spark}(A) \ge 2$, và giá trị là $2$ đúng khi có hai cột cùng phương. Để tìm nó từ định nghĩa, ta phải kiểm tra mọi tập cột, và có quá nhiều tập như vậy. Số tiếp theo đây chỉ cần các tích vô hướng của từng cặp cột.

::: definition def:sprs-coherence (Độ kết hợp tương hỗ)
**Độ kết hợp tương hỗ** của một từ điển $A$ là
$$ \mu(A) = \max_{i \ne j} |\langle a_i, a_j \rangle| . $$ {#eq:sprs-coherence}
:::

::: lean def:sprs-coherence
:::

Ta viết $\mu$ khi từ điển đã cố định. Theo bất đẳng thức Cauchy-Schwarz (@thm:cip-cauchy-schwarz), $0 \le \mu \le 1$. Với $N > m$ ta có $\mu > 0$, vì $\mathbb{K}^m$ chứa nhiều nhất $m$ vectơ trực chuẩn. Các tích vô hướng của mọi cặp là các phần tử của $A^* A$, nên tính $\mu$ tốn khoảng $mN^2$ phép toán. Trong ví dụ với ba cột, $\operatorname{spark}(A) = 3$ và $\mu = \frac{1}{\sqrt2}$.

::: lemma lem:sprs-null-vector (Các vectơ của không gian null không tập trung vào một chỗ)
Cho $A$ là một từ điển có độ kết hợp $\mu$, và cho $Av = 0$. Khi đó với mỗi $i$
$$ |v_i| \le \frac{\mu}{1 + \mu} \, \lVert v \rVert_1 . $$ {#eq:sprs-null-vector}
:::

::: proof
Vì $\langle a_i, a_i \rangle = 1$,
$$ 0 = \langle a_i, Av \rangle = v_i + \sum_{j \ne i} \langle a_i, a_j \rangle v_j . $$
Vậy $|v_i| \le \mu \sum_{j \ne i} |v_j| = \mu (\lVert v \rVert_1 - |v_i|)$. Giải bất đẳng thức này theo $|v_i|$.
:::

::: lean lem:sprs-null-vector
:::

::: theorem thm:sprs-uniqueness (Tính duy nhất của biểu diễn thưa)
Cho $A$ là một từ điển dư thừa có độ kết hợp $\mu$.

1. Nếu $\lVert x \rVert_0 < \frac12 \operatorname{spark}(A)$ và $y = Ax$, thì mọi biểu diễn khác $z$ của $y$ có $\lVert z \rVert_0 > \lVert x \rVert_0$.
2. Nếu $2k \ge \operatorname{spark}(A)$, thì có hai vectơ $k$-thưa khác nhau có cùng ảnh qua $A$.
3. $\operatorname{spark}(A) \ge 1 + \frac1\mu$.

Vậy một biểu diễn có ít hơn $\frac12 \big( 1 + \frac1\mu \big)$ thành phần khác không là biểu diễn thưa nhất duy nhất.
:::

::: proof
Phần 1. Cho $Az = Ax$ và $z \ne x$. Khi đó $z - x$ là một vectơ khác không của không gian null, nên
$$ \operatorname{spark}(A) \le \lVert z - x \rVert_0 \le \lVert z \rVert_0 + \lVert x \rVert_0 < \lVert z \rVert_0 + \tfrac12 \operatorname{spark}(A) . $$
Do đó $\lVert z \rVert_0 > \frac12 \operatorname{spark}(A) > \lVert x \rVert_0$.

Phần 2. Cho $Av = 0$ với $v \ne 0$ và $\lVert v \rVert_0 = \operatorname{spark}(A) \le 2k$. Tách giá của $v$ thành hai tập rời nhau, mỗi tập có nhiều nhất $k$ phần tử, và cho $v = x - z$ với $x$ và $z$ có giá trong hai tập này. Khi đó $x \ne z$ và $Ax = Az$.

Phần 3. Cho $v \ne 0$ với $Av = 0$ và $s = \lVert v \rVert_0 = \operatorname{spark}(A)$. Cộng @eq:sprs-null-vector theo $s$ chỉ số của giá: $\lVert v \rVert_1 \le \frac{s \mu}{1 + \mu} \lVert v \rVert_1$. Vậy $s \ge \frac{1 + \mu}{\mu}$. Khẳng định cuối suy ra từ các phần 1 và 3.
:::

::: lean thm:sprs-uniqueness
:::

Với $N = m$ các cột của một từ điển là một cơ sở. Khi đó mọi biểu diễn là duy nhất, nên khẳng định cuối cũng đúng với $\mu > 0$.

Độ kết hợp có thể nhỏ đến đâu? Nhiều vectơ đơn vị không thể gần trực giao từng đôi một.

::: proposition prop:sprs-welch (Cận Welch) {lean="none: the Welch bound needs the trace and the Frobenius norm of the Gram matrix of a dictionary with a Cauchy-Schwarz bound for its eigenvalues, which has no short proof from Mathlib"}
Một từ điển có $N \ge 2$ cột trong $\mathbb{K}^m$ thỏa mãn **cận Welch**
$$ \mu(A) \ge \sqrt{\frac{N - m}{m (N - 1)}} . $$ {#eq:sprs-welch}
:::

Ý tưởng là tính vết của $G^2$ với ma trận $G = A^*A$ theo hai cách. Các phần tử của nó cho nhiều nhất $N + N(N - 1)\mu^2$. Ma trận này có nhiều nhất $m$ trị riêng khác không với tổng $N$, và điều đó cho ít nhất $\frac{N^2}{m}$. @exr:sprs-welch hỏi các chi tiết.

Cận này có thể đạt được (@exr:sprs-three-vectors). Với $m = 64$ và $N = 128$ nó là $\sqrt{\frac{1}{127}} = 0.0887$.

::: example ex:sprs-spikes-cosines (Xung và côsin)
Cho các cột là các vectơ đơn vị $e_0, \dots, e_{m-1}$ của $\mathbb{R}^m$ và các vectơ
$$ c_k(n) = \sqrt{\tfrac2m} \cos\!\Big( \frac{\pi k (n + \frac12)}{m} \Big) \quad (1 \le k < m) , \qquad c_0(n) = \tfrac{1}{\sqrt m} . $$ {#eq:sprs-cosines}
Các vectơ $c_k$ lập thành một cơ sở trực chuẩn của $\mathbb{R}^m$, cơ sở côsin mà @sec:imgp-jpeg dùng cho các bức ảnh. Cho $m$ là một lũy thừa của $2$. Khi đó tích vô hướng lớn nhất là $\mu = \sqrt{\frac2m} \cos \frac{\pi}{2m}$, đạt tại $n = 0$ và $k = 1$ cùng một số chỗ khác. @fig:sprs-coherence cho thấy trường hợp $m = 16$, với $\mu = 0.35185$.

Với $m = 64$, $\mu = 0.17672$ và $\frac12 (1 + \frac1\mu) = 3.33$. Vậy một biểu diễn có nhiều nhất $3$ thành phần khác không là biểu diễn thưa nhất duy nhất.
:::

::: figure fig:sprs-coherence {fig=c6-sprs-coherence width=0.62}
Các độ lớn $|\langle e_n, c_k \rangle|$ với các xung và các côsin trong $\mathbb{R}^{16}$. Một ô đậm là một tích vô hướng lớn. Không tích nào vượt quá $0.352$.
:::

::: check chk:sprs-dictionary
1. Một từ điển chứa $a$ và $-a$. Độ kết hợp và spark của nó là gì?
2. Vì sao @eq:sprs-l0 có thể có nghiệm không duy nhất mặc dù spark là $m + 1$?
3. Một từ điển có $\mu = 0.1$. @thm:sprs-uniqueness bảo đảm tính duy nhất đến $k$ nào?
4. $\mathbb{R}^{10}$ có thể có một từ điển với $100$ cột và $\mu = 0.2$ không?
:::
