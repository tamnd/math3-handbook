---
title: "Vết và các cạnh của hình lập phương"
source: content/D7-extremal-combinatorics/06-set-systems/08-sset-traces.md
source_hash: "d8b7c5c4"
translator: agent
reviewed_by: ""
---

Các phép dịch $S_{ij}$ bảo toàn kích thước của mỗi thành viên. Trong mục này ta dùng một phép nén đơn giản hơn, phép nén này bỏ bớt phần tử. Nó cho một định lý về vết và một định lý về các cạnh của hình lập phương.

## Tập bị tách hoàn toàn

*Vết* của một họ $\mathcal{F}$ trên một tập $T$ là họ $\{ F \cap T : F \in \mathcal{F} \}$. Nó cho biết bạn nhìn thấy bao nhiêu phần của $\mathcal{F}$ qua cửa sổ $T$.

::: definition def:sset-shattered (Tập bị tách hoàn toàn)
Một họ $\mathcal{F}$ *tách hoàn toàn* một tập hữu hạn $T$ nếu vết của nó trên $T$ gồm tất cả $2^{\lvert T \rvert}$ tập con của $T$. Khi đó $T$ là một *tập bị tách hoàn toàn* bởi $\mathcal{F}$.
:::

Mọi họ khác rỗng đều tách hoàn toàn $\emptyset$. Nếu $\mathcal{F}$ tách hoàn toàn $T$, thì nó tách hoàn toàn mỗi tập con của $T$. Một họ có ít hơn $2^d$ thành viên không tách hoàn toàn tập $d$ phần tử nào. Cần bao nhiêu thành viên để buộc có một tập bị tách hoàn toàn với kích thước này?

::: definition def:sset-down-shift (Phép dịch xuống)
Cho $\mathcal{F}$ là một họ các tập con của $[n]$ và $x \in [n]$. *Phép dịch xuống* $D_x(\mathcal{F})$ là họ mà ta thu được khi thay mỗi $A \in \mathcal{F}$ với $x \in A$ và $A \setminus \{x\} \notin \mathcal{F}$ bằng $A \setminus \{x\}$.
:::

::: lemma lem:sset-down-shift
Cho $\mathcal{F}$ là một họ các tập con của $[n]$ và $x \in [n]$.

1. Ta có $\lvert D_x(\mathcal{F}) \rvert = \lvert \mathcal{F} \rvert$.
2. Nếu $D_x(\mathcal{F})$ tách hoàn toàn một tập $T$, thì $\mathcal{F}$ tách hoàn toàn $T$.
3. Xét số các cặp $\{A, A \cup \{y\}\}$ với $y \notin A$ và cả hai tập đều thuộc họ. Số này của $D_x(\mathcal{F})$ không nhỏ hơn số này của $\mathcal{F}$.
:::

::: proof
Với một tập $B$ không chứa $x$, ta gọi $B$ và $B \cup \{x\}$ là một đôi. Phép dịch xuống không làm thay đổi số thành viên trong mỗi đôi. Nếu đôi có một thành viên, thì thành viên đó trở thành $B$. Điều này chứng minh phần 1.

*Phần 2.* Nếu $x \notin T$, hai tập của một đôi có cùng vết trên $T$, nên hai họ có cùng vết. Cho $x \in T$, và cho $U \subseteq T$ với $x \in U$. Có một tập $A \in D_x(\mathcal{F})$ với $A \cap T = U$. Tập này chứa $x$, nên cả hai tập trong đôi của nó đều thuộc $\mathcal{F}$. Vết của chúng là $U$ và $U \setminus \{x\}$. Mọi tập con của $T$ đều có một trong hai dạng này, nên $\mathcal{F}$ tách hoàn toàn $T$.

*Phần 3.* Các cặp với $y = x$ là các đôi có hai thành viên, và số các đôi này không đổi. Bây giờ cố định $y \ne x$ và một tập $B$ không chứa $x$ và $y$. Gọi $c$ là số thành viên trong đôi của $B$, và $c'$ là số thành viên trong đôi của $B \cup \{y\}$. Giữa hai đôi này có thể có hai cặp ứng với phần tử $y$. Họ $\mathcal{F}$ có không quá $\min(c, c')$ cặp trong số đó. Họ $D_x(\mathcal{F})$ có đúng $\min(c, c')$ cặp, vì trong mỗi đôi, tập không chứa $x$ được chọn trước.
:::

Ta áp dụng các phép dịch xuống $D_1, \dots, D_n$ lặp đi lặp lại, chừng nào họ còn thay đổi. Mỗi lần thay đổi làm giảm tổng kích thước của các thành viên, nên quá trình này dừng lại. Khi kết thúc, $A \setminus \{x\} \in \mathcal{F}$ với mọi $x \in A \in \mathcal{F}$. Vậy họ cuối cùng là một [[down-set|tập dưới]] của $\mathcal{P}([n])$: khi chứa một tập, nó chứa mọi tập con của tập đó. Một tập dưới tách hoàn toàn mỗi thành viên của nó.

::: theorem thm:sset-sauer-shelah (Sauer; Shelah; Vapnik và Chervonenkis)
Cho $\mathcal{F}$ là một họ các tập con của $[n]$. Khi đó $\mathcal{F}$ tách hoàn toàn ít nhất $\lvert \mathcal{F} \rvert$ tập. Vậy nếu $0 \le d \le n$ và
$$ \lvert \mathcal{F} \rvert > \sum_{i=0}^{d-1} \binom{n}{i} , $$ {#eq:sset-sauer}
thì $\mathcal{F}$ tách hoàn toàn một tập $d$ phần tử. Cận trong @eq:sset-sauer là tốt nhất có thể.
:::

::: proof
Gọi $\mathcal{D}$ là họ cuối cùng của các phép dịch xuống. Nó có $\lvert \mathcal{F} \rvert$ thành viên và tách hoàn toàn tất cả các thành viên này. Theo phần 2 của @lem:sset-down-shift, $\mathcal{F}$ cũng tách hoàn toàn chúng. Đây là khẳng định thứ nhất.

Tổng trong @eq:sset-sauer là số tập con của $[n]$ có ít hơn $d$ phần tử. Vậy một trong các tập bị tách hoàn toàn có ít nhất $d$ phần tử, và các tập con $d$ phần tử của nó cũng bị tách hoàn toàn. Họ gồm mọi tập có ít hơn $d$ phần tử không tách hoàn toàn tập $T$ nào có $d$ phần tử, vì $T$ không thuộc vết trên $T$. Vậy cận này không thể nhỏ hơn.
:::

Đây là bổ đề của Sauer và Shelah. Kích thước lớn nhất của một tập bị tách hoàn toàn được gọi là *số chiều Vapnik-Chervonenkis* của họ.

::: example ex:sset-twelve (Mười hai tập con của một tập có bốn phần tử)
Lấy 12 tập con bất kỳ của $[4]$. Vì $1 + 4 = 5 < 12$, có một cặp bị tách hoàn toàn. Vì $1 + 4 + 6 = 11 < 12$, có một bộ ba bị tách hoàn toàn: ba phần tử sao cho cả 8 tập con đều xuất hiện trong vết. Với 11 tập con, điều này có thể không đúng, chẳng hạn với họ gồm mọi tập có không quá hai phần tử. Một họ có ít hơn 16 tập thì không tách hoàn toàn $[4]$.
:::

## Các cạnh bên trong một tập đỉnh

Hình lập phương $n$ chiều là đồ thị có các đỉnh là các tập con của $[n]$, trong đó hai tập được nối với nhau nếu chúng khác nhau ở một phần tử. Đồ thị này chính quy bậc $n$. Với một tập đỉnh $\mathcal{A}$, gọi $e(\mathcal{A})$ là số cạnh có cả hai đầu trong $\mathcal{A}$. Với một số đỉnh cho trước, $e(\mathcal{A})$ có thể lớn đến đâu? Theo phần 3 của @lem:sset-down-shift, ta chỉ cần xét các tập dưới. Một bước như vậy được vẽ trong @fig:sset-cube.

::: figure fig:sset-cube {fig=d7-sset-cube width=1}
Một phép dịch xuống trong hình lập phương 3 chiều. Các đỉnh là các tập con của $\{1, 2, 3\}$, và phần tử 3 ứng với hướng lên trên. (a) Tập đỉnh $\emptyset, 3, 12, 13, 23$ có 3 cạnh bên trong, được vẽ nét đậm. (b) Sau $D_3$, tập đỉnh là $\emptyset, 1, 2, 3, 12$ với 5 cạnh bên trong. Các đỉnh $13$ và $23$ đã đi xuống. Đỉnh $3$ ở nguyên chỗ cũ, vì $\emptyset$ thuộc tập này.
:::

::: theorem thm:sset-edge-isoperimetry (Các cạnh bên trong một tập)
Cho $n \ge 1$, và cho $\mathcal{A}$ là một tập đỉnh khác rỗng của hình lập phương $n$ chiều. Khi đó
$$ e(\mathcal{A}) \le \tfrac{1}{2} \lvert \mathcal{A} \rvert \log_2 \lvert \mathcal{A} \rvert . $$ {#eq:sset-edges}
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 1$, các kích thước 1 và 2 cho $0 \le 0$ và $1 \le 1$. Cho $n \ge 2$. Gọi $\mathcal{A}_0$ là họ các tập trong $\mathcal{A}$ không chứa $n$, và $\mathcal{A}_1$ là họ các tập trong $\mathcal{A}$ có chứa $n$. Cả hai nằm trong các hình lập phương $n - 1$ chiều. Gọi $a$ và $b$ là kích thước của hai họ này, và giả sử $a \ge b$. Trường hợp còn lại cũng như vậy sau khi đổi tên. Mỗi đỉnh của $\mathcal{A}_1$ có không quá một đỉnh kề trong $\mathcal{A}_0$, nên
$$ e(\mathcal{A}) \le e(\mathcal{A}_0) + e(\mathcal{A}_1) + b \le \tfrac{1}{2} a \log_2 a + \tfrac{1}{2} b \log_2 b + b . $$
Ở đây $b \log_2 b$ có nghĩa là 0 khi $b = 0$. Chỉ cần chứng minh rằng
$$ g(b) = (a + b) \log_2 (a + b) - a \log_2 a - b \log_2 b - 2b \ge 0 \quad \text{với } 0 \le b \le a . $$ {#eq:sset-entropy}
Ta có $g(0) = 0$ và $g(a) = 2a (1 + \log_2 a) - 2a \log_2 a - 2a = 0$. Hàm $g$ liên tục, và với $0 < b < a$, đạo hàm cấp hai của nó là $\frac{1}{\ln 2} \left( \frac{1}{a+b} - \frac{1}{b} \right) < 0$. Vậy $g$ là hàm lõm, và nó không âm giữa hai không điểm của nó.
:::

Nếu $\lvert \mathcal{A} \rvert = 2^r$, thì cận là $r 2^{r-1}$. Đây là số cạnh của một hình lập phương $r$ chiều, nên một hình lập phương con $r$ chiều đạt được cận. Với năm đỉnh trong @fig:sset-cube, cận là $\frac{5}{2} \log_2 5 \approx 5.8$, nên 5 cạnh là số lớn nhất.

Các bậc cho một cận đối với các cạnh đi ra khỏi $\mathcal{A}$. Tổng các bậc là $n \lvert \mathcal{A} \rvert$, và mỗi cạnh bên trong được đếm hai lần. Vậy số cạnh nối $\mathcal{A}$ với phần bù của nó là
$$ n \lvert \mathcal{A} \rvert - 2 e(\mathcal{A}) \ge \lvert \mathcal{A} \rvert \, (n - \log_2 \lvert \mathcal{A} \rvert) . $$ {#eq:sset-edge-boundary}
Với một nửa tổng số đỉnh, cận là $2^{n-1}$, tức số cạnh theo một hướng.

Cũng có một cận cho các đỉnh. Cho $N(\mathcal{A})$ gồm $\mathcal{A}$ và mọi đỉnh kề của các thành viên của nó.

::: theorem thm:sset-harper (Harper, được phát biểu mà không chứng minh)
Cho $0 \le r < n$, và cho $\mathcal{A}$ là một tập đỉnh của hình lập phương $n$ chiều có ít nhất $\sum_{i=0}^{r} \binom{n}{i}$ thành viên. Khi đó $N(\mathcal{A})$ có ít nhất $\sum_{i=0}^{r+1} \binom{n}{i}$ thành viên.
:::

Họ gồm mọi tập có không quá $r$ phần tử cho thấy cận này là tốt nhất có thể. L. H. Harper chứng minh một dạng mạnh hơn cho mọi kích thước [@harper1966].

::: check chk:sset-traces
1. Họ $\{\emptyset, 1, 12, 123\}$ tách hoàn toàn những tập nào? So sánh số các tập này với số thành viên.
2. Cần bao nhiêu tập con của $[10]$ để buộc có một tập 3 phần tử bị tách hoàn toàn?
3. Đối với một tập gồm 6 đỉnh, @eq:sset-edges nói gì? Tìm 6 đỉnh của hình lập phương 3 chiều có 7 cạnh bên trong.
:::
