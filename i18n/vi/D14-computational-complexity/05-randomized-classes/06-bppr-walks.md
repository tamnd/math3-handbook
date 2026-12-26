---
title: "Bước ngẫu nhiên với ít bộ nhớ"
source: content/D14-computational-complexity/05-randomized-classes/06-bppr-walks.md
source_hash: "23acf860"
translator: agent
reviewed_by: ""
---

Trong một đồ thị có đường đi từ $s$ tới $t$ hay không? Với các đồ thị có hướng, bài toán này là $\mathrm{NL}$-đầy đủ (@thm:spcx-path-nl-complete), và vào ngày 25 tháng 12 năm 2026 chưa ai biết một máy nào giải bài toán này với $O(\log n)$ ô. Trong một đồ thị vô hướng, mỗi bước đều có thể đi ngược lại, và không hành trình nào bị kẹt. Khi đó một hành trình chọn các bước của mình bằng đồng xu sẽ tới mọi đỉnh mà hành trình có thể tới được. Câu hỏi là việc này mất bao lâu.

## Hành trình và ma trận của hành trình

Từ đây trở đi trong chương này, một *đồ thị* là hữu hạn và vô hướng, và có thể có khuyên và cạnh song song. *Ma trận kề* $A$ của đồ thị có phần tử $A(u, v)$ bằng số cạnh giữa $u$ và $v$. Một khuyên tại $v$ được tính một lần trong $A(v, v)$, và được tính một lần trong bậc của $v$. Đồ thị là $d$-chính quy nếu mỗi hàng của $A$ có tổng bằng $d$.

Trong một đồ thị $d$-chính quy, *hành trình* ở mỗi bước đi dọc theo một trong $d$ cạnh tại đỉnh hiện tại, được chọn theo phân phối đều. Đi theo một khuyên nghĩa là đứng yên. Nếu $p$ là vectơ gồm các xác suất ở thời điểm hiện tại, thì $\frac1d A p$ là vectơ này sau bước tiếp theo.

Ma trận $A$ là ma trận thực và đối xứng. Theo @thm:spectral-real, có một cơ sở trực chuẩn gồm các vectơ riêng của $A$. Một trong các vectơ này là vectơ hằng, với trị riêng $d$. Ta gọi đây là trị riêng *thứ nhất*. Không có trị riêng nào có giá trị tuyệt đối lớn hơn: tại một phần tử $f_v$ có giá trị tuyệt đối lớn nhất của một vectơ riêng, $|\mu f_v| = \bigl| \sum_u A(v, u) f_u \bigr| \leq d \, |f_v|$. Ta viết $\lambda(G)$ cho giá trị tuyệt đối lớn nhất của các trị riêng *khác với trị riêng thứ nhất*. Nếu trị riêng $d$ xuất hiện hai lần, thì $\lambda(G) = d$. Với một đồ thị có một đỉnh, ta đặt $\lambda(G) = 0$.

::: lemma lem:bppr-converge (Hành trình quên điểm xuất phát) {lean="none: Mathlib chưa có cận theo phổ cho một hành trình"}
Cho $G$ là một đồ thị $d$-chính quy có $n$ đỉnh. Với một hành trình xuất phát từ $u$, xác suất $p_t(v)$ để hành trình ở tại $v$ sau $t$ bước thỏa mãn
$$ \Bigl| p_t(v) - \frac1n \Bigr| \leq \Bigl( \frac{\lambda(G)}{d} \Bigr)^t . $$
:::

::: proof
Gọi $e_v$ là vectơ có $1$ tại $v$ và $0$ tại mọi đỉnh khác, và gọi $\mathbf{1}$ là vectơ có mọi phần tử bằng $1$. Đặt $f = e_u - \frac1n \mathbf{1}$. Vectơ này trực giao với $\mathbf{1}$, và $\|f\|^2 = 1 - \frac1n \leq 1$. Đặt $W = \frac1d A$. Khi đó $W^t e_u = \frac1n \mathbf{1} + W^t f$. Trong cơ sở gồm các vectơ riêng, $f$ chỉ có các thành phần mà trị riêng tương ứng của $W$ có giá trị tuyệt đối không vượt quá $\lambda(G)/d$. Vậy $\| W^t f \| \leq (\lambda(G)/d)^t$. Giá trị tuyệt đối của mỗi phần tử của $W^t f$ không vượt quá độ dài của vectơ này.
:::

Trên một đồ thị hai phía, chẳng hạn một cạnh không có khuyên, hành trình đi mãi từ phía này sang phía kia. Khi đó $-d$ là một trị riêng và $\lambda(G) = d$. Một khuyên là đủ để ngăn điều này.

::: lemma lem:bppr-walk-gap (Một khe cho mọi đồ thị liên thông) {lean="none: Mathlib chưa có cận này"}
Cho $G$ là một đồ thị $d$-chính quy liên thông có $n$ đỉnh và ít nhất một khuyên. Khi đó
$$ \frac{\lambda(G)}{d} \leq 1 - \frac{1}{d n^2} . $$
:::

Ý tưởng: viết $d - \mu$ và $d + \mu$ thành các tổng bình phương trên các cạnh. Một vectơ riêng có một phần tử lớn ở một đỉnh nào đó, và giá trị của vectơ phải thay đổi dọc theo một đường đi từ đỉnh ấy.

::: proof
Với $n = 1$ không có gì phải chứng minh. Cho $n \geq 2$, và cho $f$ là một vectơ riêng của $A$ với $\|f\| = 1$, trực giao với $\mathbf{1}$, ứng với trị riêng $\mu$. Gọi $a$ là một đỉnh mà $|f_a|$ lớn nhất. Khi đó $f_a^2 \geq \frac1n$. Ta có thể giả sử $f_a > 0$.

*Đầu trên.* Gọi $E'$ là tập các cạnh không phải là khuyên. Với mỗi cạnh $uv$ của $E'$ ta có $(f_u - f_v)^2 = f_u^2 + f_v^2 - 2 f_u f_v$, còn một khuyên tại $v$ đóng góp $f_v^2 - f_v^2 = 0$ vào cả hai vế dưới đây. Vậy
$$ d - \mu = \langle (d I - A) f, f \rangle = \sum_{uv \in E'} (f_u - f_v)^2 . $$ {#eq:bppr-dirichlet}
Các phần tử của $f$ có tổng bằng $0$, nên $f_b \leq 0$ với một đỉnh $b$ nào đó. Lấy một đường đi $a = v_0, v_1, \dots, v_l = b$ có $l \leq n - 1$ cạnh. Theo bất đẳng thức Cauchy-Schwarz (@thm:orth-cauchy-schwarz),
$$ \frac1n \leq (f_a - f_b)^2 = \Bigl( \sum_{i < l} (f_{v_i} - f_{v_{i+1}}) \Bigr)^2 \leq l \sum_{i < l} (f_{v_i} - f_{v_{i + 1}})^2 \leq (n - 1)(d - \mu) . $$
Do đó $d - \mu \geq \frac{1}{n(n-1)} > \frac{1}{n^2}$.

*Đầu dưới.* Gọi $\ell_v$ là số khuyên tại $v$. Theo cùng cách,
$$ d + \mu = \langle (d I + A) f, f \rangle = \sum_{uv \in E'} (f_u + f_v)^2 + 2 \sum_v \ell_v f_v^2 . $$
Lấy một đường đi $a = v_0, \dots, v_l$ có $l \leq n - 1$ cạnh tới một đỉnh $v_l$ có khuyên. Khi đó
$$ f_a = \sum_{i < l} (-1)^i (f_{v_i} + f_{v_{i+1}}) + (-1)^l f_{v_l} . $$
Có $l + 1 \leq n$ số hạng, và tổng bình phương của chúng không vượt quá $d + \mu$. Vậy $\frac1n \leq f_a^2 \leq n (d + \mu)$, và $d + \mu \geq \frac{1}{n^2}$.

Kết hợp lại, $|\mu| \leq d - \frac{1}{n^2}$ với mỗi trị riêng khác với trị riêng thứ nhất.
:::

::: example ex:bppr-cycles (Các chu trình)
Với chu trình có $n$ đỉnh, hành trình có $d = 2$, và trị riêng lớn thứ hai là $\lambda_2 = 2 \cos \frac{2 \pi}{n}$. Các số $2 - \lambda_2$ với $n = 16$, $64$ và $1024$ lần lượt là $0.1522$, $0.00963$ và $0.0000376$. Khi $n$ tăng $16$ lần, khe giảm $256$ lần. Nếu thêm một khuyên tại mỗi đỉnh, thì bậc là $3$, bổ đề áp dụng được, và hiệu $3 - \lambda_2$ vẫn là số trên. Các trị riêng khác ít nhất là $-1$. Vậy số mũ $2$ của $n$ trong bổ đề là đúng, và một hành trình trên một chu trình dài cần thời gian cỡ $n^2$.
:::

## Bài toán đường đi trong đồ thị vô hướng

::: definition def:bppr-rl (Lớp RL và các đường đi trong đồ thị vô hướng) {lean="none: Mathlib chưa có những lớp như vậy"}
Một tập $A$ thuộc $\mathrm{RL}$ nếu có một máy xác suất $M$ quyết định $A$ với sai số của $\mathrm{RP}$, và có một hằng số $c$ và một đa thức $p$ với tính chất sau. Trên mỗi đầu vào có độ dài $n \geq 2$ và với *mọi* dãy kết quả tung, $M$ dừng trong vòng $p(n)$ bước và đi tới không quá $c \log n$ ô của các băng làm việc.

[[undirected-connectivity-problem|**Bài toán đường đi trong đồ thị vô hướng**]] $\mathrm{UPATH}$ là tập các từ $\langle G, s, t \rangle$ sao cho đồ thị $G$ có một đường đi giữa hai đỉnh $s$ và $t$ của $G$. Ở đây $G$ không có khuyên và không có cạnh song song, và $G$ được cho bằng ma trận kề của nó.
:::

Điều kiện về thời gian là quan trọng. Nếu bỏ điều kiện này, một máy có thể tung đồng xu cho đến khi thấy $n$ mặt ngửa liên tiếp. Để làm vậy máy chỉ cần một bộ đếm, nhưng thời gian trung bình lớn hơn $2^n$. Cũng như với $\mathrm{RP}$ và $\mathrm{NP}$, ta có $\mathrm{L} \subseteq \mathrm{RL} \subseteq \mathrm{NL}$.

::: theorem thm:bppr-walk (Aleliunas, Karp, Lipton, Lovász và Rackoff) {lean="none: Mathlib chưa có các máy có không gian bị chặn"}
Ta có $\mathrm{UPATH} \in \mathrm{RL}$.
:::

Ý tưởng: các khuyên làm cho đồ thị trở thành chính quy, và khi đó các bổ đề áp dụng được cho phần đồ thị mà hành trình có thể tới. Các tác giả của [@aleliunas1979] tìm một cận cho thời gian của hành trình theo cách khác; chứng minh của chúng tôi dùng khe.

::: proof
*Hành trình.* Cho $G$ có các đỉnh $0, \dots, n - 1$. Với $n = 1$ máy chấp nhận, vì $s = t$. Cho $n \geq 2$, và gọi $D = 2^\tau$ là lũy thừa của hai thỏa mãn $2n \leq D < 4n$. Một bước của hành trình tại $v$ như sau: chọn $j \in \{ 0, \dots, D - 1 \}$ bằng $\tau$ đồng xu. Nếu $j < n$ và $j$ là một đỉnh kề của $v$, đi tới $j$. Trong mọi trường hợp khác, đứng yên tại $v$.

*Máy.* Trước hết máy kiểm tra rằng ma trận đối xứng và có các số $0$ trên đường chéo. Máy bắt đầu tại $v = s$ và thực hiện $2n \cdot k$ bước của hành trình, trong đó $k = D n^2 \tau$. Nếu hành trình ở tại $t$ sau một bước nào đó hoặc ngay lúc xuất phát, máy chấp nhận. Nếu việc này không bao giờ xảy ra, máy bác bỏ.

*Các băng.* Một băng làm việc giữ $v$, một băng giữ $j$, một băng giữ số bước đã đi, và một băng giữ các số cho vị trí trong ma trận. Mọi số này nhỏ hơn một lũy thừa cố định của $n$. Vậy máy đi tới $O(\log n)$ ô. Mỗi kết quả tung được ghi vào $j$ ngay khi đồng xu rơi, và máy không cần giá trị cũ nào của $j$. Để xem $j$ có phải là đỉnh kề của $v$ hay không, máy đưa đầu đọc trên băng đầu vào tới phần tử $(v, j)$. Với mọi kết quả tung, máy thực hiện không quá $2nk < 8 n^4 \log(4n)$ bước của hành trình, mỗi bước trong thời gian đa thức.

*Sai số.* Hành trình chỉ dùng các cạnh của $G$, nên hành trình không bao giờ tới $t$ nếu không có đường đi. Giả sử có một đường đi. Gọi $C$ là tập gồm $m$ đỉnh tới được từ $s$. Hành trình trên $C$ là hành trình trên một đồ thị $D$-chính quy: mỗi đỉnh $v \in C$ có các cạnh của nó trong $G$, và ít nhất $D - (n - 1) \geq 1$ khuyên. Đồ thị này liên thông. Theo @lem:bppr-walk-gap, giá trị $\lambda / D$ của đồ thị này không vượt quá $1 - \frac{1}{D m^2} \leq 1 - \frac{1}{D n^2}$. Theo @lem:bppr-converge, từ *mỗi* đỉnh của $C$, sau $k$ bước hành trình ở tại $t$ với xác suất ít nhất là
$$ \frac1m - \Bigl( 1 - \frac{1}{D n^2} \Bigr)^k \geq \frac1n - e^{-\tau} \geq \frac1n - 2^{-\tau} \geq \frac1n - \frac{1}{2n} = \frac{1}{2n} . $$
Cắt $2nk$ bước thành $2n$ khối, mỗi khối $k$ bước. Trong mỗi khối, dù bắt đầu từ đỉnh nào, xác suất để hành trình không ở tại $t$ khi kết thúc khối không vượt quá $1 - \frac{1}{2n}$. Vậy xác suất để hành trình không ở tại $t$ khi kết thúc bất kỳ khối nào không vượt quá $\bigl( 1 - \frac{1}{2n} \bigr)^{2n} \leq \frac1e < \frac12$.
:::

Có thể bỏ các đồng xu đi không? Với bài toán này thì có.

::: theorem thm:bppr-reingold (Reingold) {lean="none: chỉ phát biểu; chứng minh dài"}
Ta có $\mathrm{UPATH} \in \mathrm{L}$.
:::

Chúng tôi không chứng minh định lý này. Thuật toán của O. Reingold [@reingold2008] thay đổi đồ thị trong $O(\log n)$ vòng cho đến khi mỗi thành phần liên thông là một đồ thị có bậc hằng số như trong @sec:bppr-expanders. Trong một đồ thị như vậy, mọi đỉnh cách nhau một khoảng $O(\log n)$, và một máy có thể thử mọi đường đi ngắn.

Với các máy tổng quát, gọi $\mathrm{BPL}$ là lớp được định nghĩa như $\mathrm{RL}$ nhưng với sai số của $\mathrm{BPP}$. Trong một bản thảo ngày 23 tháng 9 năm 2026, OpenAI tuyên bố rằng $\mathrm{L} = \mathrm{RL} = \mathrm{BPL}$ [@openai2026am]; vào ngày 25 tháng 12 năm 2026, tuyên bố này chưa qua phản biện. Trong cuốn sách này chúng tôi không dùng kết quả đó.

::: check chk:bppr-walks
1. Cho $G$ là đồ thị có hai đỉnh, một cạnh giữa hai đỉnh ấy và một khuyên tại mỗi đỉnh. Số $\lambda(G)$ bằng bao nhiêu?
2. Chứng minh của @thm:bppr-walk dùng việc $G$ là đồ thị vô hướng ở chỗ nào?
3. Vì sao cận trong công thức tách dòng cuối cùng phải đúng từ mỗi đỉnh của $C$, chứ không chỉ từ $s$?
:::
