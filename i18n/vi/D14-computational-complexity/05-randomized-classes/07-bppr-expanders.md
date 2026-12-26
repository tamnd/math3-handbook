---
title: "Đồ thị giãn nở"
source: content/D14-computational-complexity/05-randomized-classes/07-bppr-expanders.md
source_hash: "c6c6369c"
translator: agent
reviewed_by: ""
---

Khe $1 - \frac{\lambda(G)}{d}$ có thể rất nhỏ, như với một chu trình dài. Những đồ thị nào có khe lớn? Đồ thị đầy đủ có thêm một khuyên tại mỗi đỉnh có $A(u, v) = 1$ với mọi $u$ và $v$, và mọi trị riêng khác với trị riêng thứ nhất đều là $0$. Nhưng bậc của đồ thị này là $n$. Ta muốn có cả hai: một khe không tiến tới $0$, và một bậc không tăng.

::: definition def:bppr-expander (Đồ thị giãn nở) {lean="none: Mathlib có đồ thị chính quy, nhưng chưa có khái niệm này"}
Cho $G$ là một đồ thị $d$-chính quy. Số $\lambda(G) / d$ là [[spectral-expansion|**độ giãn nở phổ**]] của $G$. Xét một dãy các đồ thị $d$-chính quy, với cùng một $d$ cho mọi đồ thị, mà các số đỉnh không bị chặn. Dãy này là một họ các [[expander-graph|**đồ thị giãn nở**]] nếu có một số $\sigma < 1$ với $\lambda(G) / d \leq \sigma$ cho mỗi đồ thị $G$ của dãy.
:::

Một độ giãn nở phổ *nhỏ* là tốt. Theo @lem:bppr-converge, một hành trình trong một đồ thị như vậy gần với phân phối đều sau $O(\log n)$ bước, chứ không phải sau $n^2$ bước như trên một chu trình. Không đồ thị liên thông nào có thể tốt hơn về cỡ: với bậc $d$, một hành trình gồm $t$ bước tới được không quá $(d + 1)^t$ đỉnh.

## Đếm cạnh

Cho $S$ và $T$ là các tập đỉnh, không nhất thiết rời nhau. Đặt
$$ e(S, T) = \sum_{u \in S} \sum_{v \in T} A(u, v) . $$
Số này đếm các cạnh từ $S$ tới $T$. Một cạnh có cả hai đầu mút trong $S \cap T$ và không phải là khuyên được tính hai lần, mỗi chiều một lần. Nếu $d |S|$ đầu cạnh đi ra từ $S$ rơi đều vào mọi đỉnh, thì $e(S, T)$ sẽ bằng $\frac{d |S| |T|}{n}$. Trong một đồ thị có $\lambda$ nhỏ, điều này gần đúng với mọi tập.

::: lemma lem:bppr-mixing (Bổ đề trộn của đồ thị giãn nở) {lean="none: Mathlib chưa có bổ đề trộn này"}
Cho $G$ là một đồ thị $d$-chính quy có $n$ đỉnh, và đặt $\lambda = \lambda(G)$. Với mọi tập đỉnh $S$ và $T$,
$$ \Bigl| e(S, T) - \frac{d \, |S| \, |T|}{n} \Bigr| \leq \lambda \sqrt{ |S| \, |T| \Bigl( 1 - \frac{|S|}{n} \Bigr) \Bigl( 1 - \frac{|T|}{n} \Bigr) } \leq \lambda \sqrt{|S| \, |T|} . $$
:::

Đây là [[expander-mixing-lemma|**bổ đề trộn của đồ thị giãn nở**]]. Ý tưởng: tách vectơ của mỗi tập thành trung bình của vectơ đó và một phần trực giao với các vectơ hằng.

::: proof
Gọi $\mathbf{1}_S$ là vectơ có $1$ tại các đỉnh của $S$ và $0$ tại mọi đỉnh khác, và viết $\mathbf{1}_S = \frac{|S|}{n} \mathbf{1} + f$ và $\mathbf{1}_T = \frac{|T|}{n} \mathbf{1} + g$. Khi đó $f$ và $g$ trực giao với $\mathbf{1}$, và
$$ \|f\|^2 = |S| - \frac{|S|^2}{n} = |S| \Bigl( 1 - \frac{|S|}{n} \Bigr) , \qquad \|g\|^2 = |T| \Bigl( 1 - \frac{|T|}{n} \Bigr) . $$
Vì $A \mathbf{1} = d \mathbf{1}$, các vectơ $A \mathbf{1}$ và $g$ trực giao, và $A f$ và $\mathbf{1}$ cũng vậy. Do đó
$$ e(S, T) = \langle A \mathbf{1}_S, \mathbf{1}_T \rangle = \frac{|S| \, |T|}{n^2} \, d n + \langle A f, g \rangle . $$
Trong cơ sở gồm các vectơ riêng, $f$ không có thành phần theo $\mathbf{1}$, nên $\|A f\| \leq \lambda \|f\|$. Theo bất đẳng thức Cauchy-Schwarz, $|\langle A f, g \rangle| \leq \lambda \|f\| \|g\|$. Đây là bất đẳng thức thứ nhất, và bất đẳng thức thứ hai là hiển nhiên.
:::

::: example ex:bppr-mixing (Hai mươi lăm đỉnh)
Mục tiếp theo đưa ra một đồ thị $8$-chính quy trên $25$ cặp $(x, y)$ theo modulo $5$ với $\lambda = 5.325\ldots$ (@fig:bppr-mixing). Gọi $S$ là tập năm đỉnh có $x = 0$. Bổ đề nói rằng $e(S, S)$ lệch khỏi $\frac{8 \cdot 5 \cdot 5}{25} = 8$ không quá $5.325 \cdot 5 \cdot \frac{20}{25} = 21.30$. Phép đếm cho $e(S, S) = 24$, tức là lệch $16$. Với $T$ là tập năm đỉnh có $x = 2$, phép đếm cho $e(S, T) = 4$.

Bây giờ gọi $S$ là khối gồm chín đỉnh có $x, y \in \{0, 1, 2\}$. Giá trị trung bình là $\frac{8 \cdot 81}{25} = 25.92$, phép đếm cho $e(S, S) = 48$, và bổ đề cho phép độ lệch $5.325 \cdot 9 \cdot \frac{16}{25} = 30.67$.
:::

::: figure fig:bppr-mixing {fig=d14-bppr-mixing width=0.95}
Đồ thị của @sec:bppr-gabber-galil trên $25$ cặp theo modulo $5$. Bên trái là các cạnh bên trong khối gồm chín đỉnh. Bên phải là các cạnh từ khối này tới các đỉnh khác. Hai hình có $e(S, S) = 48$ và $e(S, \overline{S}) = 24$. Một đường đậm là hai cạnh song song. Một khuyên là một vòng tròn nhỏ, với số khuyên ghi bên cạnh.
:::

## Biên lớn

::: corollary cor:bppr-edge-expansion (Độ giãn nở cạnh) {lean="none: dựa trên các trị riêng của một đồ thị có cạnh song song"}
Cho $G$ là một đồ thị $d$-chính quy có $n$ đỉnh. Với mỗi tập đỉnh $S$, ta có $e(S, \overline{S}) \geq (d - \lambda) \, \frac{|S| (n - |S|)}{n}$. Nếu $0 < |S| \leq \frac n2$, thì $e(S, \overline{S}) \geq \frac{d - \lambda}{2} |S|$.
:::

::: proof
Lấy $T = \overline{S}$ trong bổ đề trộn. Giá trị trung bình là $\frac{d |S| (n - |S|)}{n}$. Căn bậc hai là $\sqrt{|S| (n - |S|) \cdot \frac{n - |S|}{n} \cdot \frac{|S|}{n}} = \frac{|S| (n - |S|)}{n}$.
:::

Vậy $h(G) \geq \frac{d - \lambda}{2}$ với độ giãn nở cạnh $h(G)$ của D3. Đây là nửa đầu của bất đẳng thức Cheeger (@thm:gmx-cheeger), bây giờ cho các đồ thị có khuyên và cạnh song song.

::: remark rem:bppr-bipartite (Đồ thị giãn nở hai phía)
Các mã dùng những đồ thị hai phía trong đó mỗi tập nhỏ ở bên trái có nhiều đỉnh kề ở bên phải (@def:expc-expander). Một đồ thị giãn nở cho một đồ thị như vậy: lấy hai bản sao của $V$, và với mỗi cạnh $uv$, nối $u$ ở bên trái với $v$ ở bên phải. Với một tập $S$, gọi $N(S)$ là tập các đỉnh kề của $S$, và đặt $\sigma = \lambda / d$. Không có cạnh nào từ $S$ tới $T = V \setminus N(S)$. Với $e(S, T) = 0$, sau khi bình phương, bổ đề trộn cho
$$ |S| \, |T| \leq \sigma^2 (n - |S|)(n - |T|) , \qquad \text{do đó} \qquad |N(S)| \geq \frac{|S|}{\sigma^2 + (1 - \sigma^2) \frac{|S|}{n}} . $$
Vậy với một tập nhỏ, số đỉnh kề gấp gần $\sigma^{-2}$ lần số đỉnh của tập. Các mã của D5 cần một thừa số lớn hơn $\frac d2$. Cận này không thể cho một thừa số như vậy, vì với các đồ thị lớn, $\sigma^{-2}$ không vượt quá khoảng $\frac{d^2}{4(d - 1)}$ (@exr:bppr-lower-bound).
:::

## Mọi số đỉnh

Các đồ thị tường minh của mục tiếp theo có $n^2$ đỉnh. Trong Chương 11, ta cần một đồ thị cho mỗi số đỉnh. Ta được đồ thị đó khi dán các đỉnh lại với nhau.

::: corollary cor:bppr-expander-every-size (Một đồ thị giãn nở với mỗi số đỉnh) {lean="none: dựa trên các trị riêng của một đồ thị có cạnh song song"}
Với mỗi $n \geq 1$, cho $G_n$ là một đồ thị $d$-chính quy có $n^2$ đỉnh và $\lambda(G_n) \leq \lambda_0$, trong đó $\lambda_0 < d$. Khi đó với mỗi $N \geq 1$, có một đồ thị $4d$-chính quy $H_N$ có $N$ đỉnh và $\lambda(H_N) \leq 3d + \lambda_0$. Từ một danh sách các cạnh của $G_{\lceil \sqrt N \, \rceil}$, ta tính được một danh sách các cạnh của $H_N$ trong thời gian đa thức theo $N$.
:::

::: proof
*Đồ thị.* Đặt $n = \lceil \sqrt N \, \rceil$. Khi đó $n^2 \geq N$. Hơn nữa $n^2 \leq 4N$, vì $n < \sqrt N + 1 \leq 2 \sqrt N$. Đánh số các đỉnh của $G_n$ từ $0$ đến $n^2 - 1$, và dán hai đỉnh nếu số thứ tự của chúng bằng nhau theo modulo $N$. Cách này cho $N$ lớp, và lớp $i$ có $s_i$ đỉnh với $1 \leq s_i \leq 4$. Giữ lại mọi cạnh: một cạnh giữa hai lớp trở thành một cạnh của $H_N$. Một cạnh bên trong một lớp và không phải là khuyên có hai đầu mút trong lớp đó, và cạnh này trở thành hai khuyên. Một khuyên vẫn là một khuyên. Vậy lớp $i$ có bậc $d s_i$. Cuối cùng, thêm $d (4 - s_i)$ khuyên vào lớp này. Khi đó $H_N$ là $4d$-chính quy.

*Dạng toàn phương.* Gọi $B$ là ma trận kề của $H_N$ và $A$ là ma trận kề của $G_n$. Với một vectơ $f$ trên các lớp, gọi $F$ là vectơ trên các đỉnh của $G_n$ với $F_v = f_i$ cho mỗi đỉnh $v$ trong lớp $i$. Theo cách dựng,
$$ \langle B f, f \rangle = \langle A F, F \rangle + \sum_i d (4 - s_i) f_i^2 , \qquad \|F\|^2 = \sum_i s_i f_i^2 . $$

*Đầu trên.* Cho $f$ trực giao với $\mathbf{1}$ và $\|f\| = 1$. Viết $F = c \mathbf{1} + F'$ với $F'$ trực giao với $\mathbf{1}$. Khi đó $\langle A F, F \rangle \leq d \|c \mathbf{1}\|^2 + \lambda_0 \|F'\|^2 = d \|F\|^2 - (d - \lambda_0) \|F'\|^2$. Vậy
$$ \langle B f, f \rangle \leq 4d - (d - \lambda_0) \|F'\|^2 . $$
Chọn một đỉnh trong mỗi lớp. Tổng của $(F_v - c)^2$ trên $N$ đỉnh này là $\sum_i (f_i - c)^2 = 1 + N c^2 \geq 1$, vì $\sum_i f_i = 0$. Vậy $\|F'\|^2 \geq 1$, và $\langle B f, f \rangle \leq 3d + \lambda_0$.

*Đầu dưới.* Ta có $\langle A F, F \rangle \geq d \|c \mathbf{1}\|^2 - \lambda_0 \|F'\|^2 \geq - \lambda_0 \|F\|^2 \geq - 4 \lambda_0$. Vậy $\langle B f, f \rangle \geq - 4 \lambda_0 > - (3d + \lambda_0)$.

Mỗi trị riêng của $B$ khác với trị riêng thứ nhất là một giá trị $\langle B f, f \rangle$ thuộc loại này.
:::

Thêm khuyên không gây hại nhiều. Nếu ta thêm $\ell$ khuyên tại mỗi đỉnh của một đồ thị $d$-chính quy, thì mỗi trị riêng tăng thêm $\ell$. Bậc mới là $d + \ell$, và giá trị mới của $\lambda$ không vượt quá $\lambda + \ell$. Vậy hiệu $d - \lambda$ không giảm.

::: check chk:bppr-expanders
1. Bổ đề trộn nói gì nếu $T$ là tập mọi đỉnh?
2. Họ các chu trình có phải là một họ các đồ thị giãn nở không?
3. Trong @cor:bppr-expander-every-size, cho $N = 5$. Số $n$ và các số $s_i$ là gì?
:::
