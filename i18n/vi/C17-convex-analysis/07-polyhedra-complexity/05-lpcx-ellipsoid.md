---
title: "Phương pháp ellipsoid"
source: content/C17-convex-analysis/07-polyhedra-complexity/05-lpcx-ellipsoid.md
source_hash: "5d028adf"
translator: agent
reviewed_by: ""
---

Để tìm một điểm của một khoảng nằm trong $[-R, R]$, hãy thử trung điểm. Nếu trung điểm không thuộc khoảng đó, giữ lại nửa nằm về phía của khoảng và lặp lại. Mỗi phép thử chia đôi độ dài, nên sau $k$ phép thử, hoặc ta đã tìm được khoảng, hoặc khoảng tìm kiếm có độ dài $2^{1 - k} R$. Trong $\mathbb{R}^n$, một nửa của hình cầu không phải là một hình cầu. Thay vào đó, phương pháp ellipsoid giữ một ellipsoid, và nó thay mỗi nửa bằng một ellipsoid chứa nửa đó và có thể tích nhỏ hơn. @exr:lpcx-half-ball so sánh ellipsoid này với các ellipsoid khác chứa nửa đó.

## Nửa ellipsoid

Với $z \in \mathbb{R}^n$ và một ma trận xác định dương $Q$, đặt $E(z, Q) = \{ x : (x - z)^{\mathsf T} Q^{-1} (x - z) \le 1 \}$. Vậy $E(0, r^2 I) = B(0, r)$. Nếu $Q = M M^{\mathsf T}$, thì $E(z, Q) = \{ z + M y : \lVert y \rVert \le 1 \}$, và thể tích của nó là $\omega_n \sqrt{\det Q}$, trong đó $\omega_n$ là thể tích của hình cầu đơn vị $B$.

::: lemma lem:lpcx-half-ellipsoid (Nửa ellipsoid) {lean="none: Mathlib không có các ellipsoid cho bởi ma trận xác định dương ở dạng này"}
Cho $E = E(z, Q)$, cho $c \ne 0$, và đặt $b = Q c / \sqrt{c^{\mathsf T} Q c}$. Với $n \ge 2$, đặt
$$ z' = z - \frac{1}{n + 1} b , \qquad Q' = \frac{n^2}{n^2 - 1} \Bigl( Q - \frac{2}{n + 1} b b^{\mathsf T} \Bigr) , $$ {#eq:lpcx-update}
và với $n = 1$, đặt $z' = z - b/2$ và $Q' = Q/4$. Khi đó $Q'$ xác định dương, và $E' = E(z', Q')$ chứa $\{ x \in E : c^{\mathsf T} x \le c^{\mathsf T} z \}$. Với $n = 1$, $\operatorname{vol} E' / \operatorname{vol} E = 1/2$. Với $n \ge 2$,
$$ \frac{\operatorname{vol} E'}{\operatorname{vol} E} = \frac{n}{n + 1} \Bigl( \frac{n^2}{n^2 - 1} \Bigr)^{(n - 1)/2} < e^{-1/(2(n + 1))} . $$
:::

::: proof
Với $n = 1$, $E = [z - \sqrt Q, z + \sqrt Q]$ và $b = \pm \sqrt Q$ với dấu của $c$. Nửa cần xét là đoạn có hai đầu mút $z - b$ và $z$, và đó là $E'$.

Cho $n \ge 2$. Chọn $M_0$ với $M_0 M_0^{\mathsf T} = Q$, và một ma trận trực giao $U$ biến $M_0^{\mathsf T} c$ thành $-\lVert M_0^{\mathsf T} c \rVert e_1$. Đặt $M = M_0 U^{\mathsf T}$. Khi đó $M M^{\mathsf T} = Q$, $M^{\mathsf T} c = -\sqrt{c^{\mathsf T} Q c} \, e_1$, và $b = M M^{\mathsf T} c / \sqrt{c^{\mathsf T} Q c} = -M e_1$. Ánh xạ $T(y) = z + M y$ biến $B$ lên $E$, và $c^{\mathsf T} T(y) = c^{\mathsf T} z - \sqrt{c^{\mathsf T} Q c} \, y_1$. Vậy $T$ biến $B_+ = \{ y \in B : y_1 \ge 0 \}$ lên nửa của $E$.

Cho $w = e_1/(n + 1)$ và $D = \operatorname{diag}(n^2/(n + 1)^2, n^2/(n^2 - 1), \dots, n^2/(n^2 - 1))$. Với $y \in B_+$, dùng $\sum_{j \ge 2} y_j^2 \le 1 - y_1^2$:
$$ (y - w)^{\mathsf T} D^{-1} (y - w) \le \frac{(n + 1)^2}{n^2} \Bigl( y_1 - \frac{1}{n + 1} \Bigr)^2 + \frac{n^2 - 1}{n^2} (1 - y_1^2) = 1 + \frac{2n + 2}{n^2} y_1 (y_1 - 1) \le 1 , $$
vì $0 \le y_1 \le 1$. Vậy $B_+ \subseteq E(w, D)$. Ảnh $T(E(w, D))$ là $E(z + M w, M D M^{\mathsf T})$. Ở đây $z + M w = z'$, và vì $D = \frac{n^2}{n^2 - 1}(I - \frac{2}{n + 1} e_1 e_1^{\mathsf T})$, ta được $M D M^{\mathsf T} = Q'$. Ma trận này xác định dương, và $E' \supseteq T(B_+)$. Tỉ số các thể tích là $\sqrt{\det D}$, chính là tích trong bổ đề. Cuối cùng $\frac{n}{n + 1} = 1 - \frac{1}{n + 1} < e^{-1/(n + 1)}$ và $\frac{n^2}{n^2 - 1} = 1 + \frac{1}{n^2 - 1} < e^{1/(n^2 - 1)}$. Vậy tỉ số nhỏ hơn $e^{-1/(n + 1) + (n - 1)/(2(n^2 - 1))} = e^{-1/(2(n + 1))}$.
:::

Với $n = 1$, công thức @eq:lpcx-update chia cho $n^2 - 1 = 0$, và đó là lý do $n = 1$ là một trường hợp riêng. Cận $e^{-1/(2(n + 1))}$ cũng đúng với $n = 1$, vì $\frac12 < e^{-1/4}$.

```go file=examples/C17/polyhedra/ellipsoid.go region=cut
// Cut returns the ellipsoid of the half-ellipsoid lemma that contains
// {x in E : <c, x> <= <c, C>}. For n = 1 it is the half itself.
func (e Ellipsoid) Cut(c []float64) Ellipsoid {
    n := len(e.C)
    qc := make([]float64, n)
    for i := range qc {
        for j := range c {
            qc[i] += e.Q[i][j] * c[j]
        }
    }
    s := 0.0
    for i := range c {
        s += c[i] * qc[i]
    }
    s = math.Sqrt(s)
    b := make([]float64, n)
    for i := range b {
        b[i] = qc[i] / s
    }
    f := Ellipsoid{C: make([]float64, n), Q: make([][]float64, n)}
    nf := float64(n)
    for i := range f.C {
        f.C[i] = e.C[i] - b[i]/(nf+1)
        f.Q[i] = make([]float64, n)
        for j := range f.Q[i] {
            if n == 1 {
                f.Q[i][j] = e.Q[i][j] / 4
            } else {
                f.Q[i][j] = nf * nf / (nf*nf - 1) * (e.Q[i][j] - 2/(nf+1)*b[i]*b[j])
            }
        }
    }
    return f
}
```

## Quyết định tính chấp nhận được

Phương pháp áp dụng cho một hệ hữu tỉ $A x \le b$ với $n \ge 1$ ẩn và độ dài bit $L$. Nó bắt đầu với $E_0 = B(0, 2^L)$. Nếu tâm $z_k$ của $E_k$ thỏa mãn mọi hàng của $A x \le b + \varepsilon \mathbf{1}$, nó dừng. Trong trường hợp ngược lại, cho $i$ là hàng bị vi phạm đầu tiên. Nếu $a_i = 0$, nó dừng. Nếu $a_i \ne 0$, thì $E_{k + 1} = E'$ với $E = E_k$ và $c = a_i$. Đó là một bước. Một bước tốn $O(m n + n^2)$ phép cộng, phép nhân và phép chia các số thực, và một phép khai căn bậc hai. Hàm `Feasible` trong `ellipsoid.go` chạy các bước này bằng số dấu phẩy động.

Chứng minh có bốn phần. Bổ đề nới lỏng cho một hình cầu bán kính $2^{-3L}$ trong $P_\varepsilon \cap E_0$ nếu $P \ne \emptyset$. Mỗi $E_k$ chứa $P_\varepsilon \cap E_0$. Ở mỗi bước, thể tích co lại theo thừa số $e^{-1/(2(n + 1))}$. Sau $N$ bước, thể tích nhỏ hơn thể tích của hình cầu đó.

::: theorem thm:lpcx-khachiyan (Khachiyan) {lean="none: Mathlib không có các ellipsoid cho bởi ma trận xác định dương ở dạng này"}
Cho $A x \le b$ là một hệ hữu tỉ với $n \ge 1$ ẩn và độ dài bit $L$, cho $\varepsilon = 2^{-2L}$, và cho $N = 6 n (n + 1) L$. Dùng số học thực chính xác.

1. Nếu một trong các tâm $z_0, \dots, z_{N - 1}$ thỏa mãn $A x \le b + \varepsilon \mathbf{1}$, thì $A x \le b$ có nghiệm. Nếu phương pháp dừng tại một hàng bằng không, hoặc nếu không có tâm nào như vậy, thì $A x \le b$ vô nghiệm. Vậy $N$ bước quyết định được $P \ne \emptyset$ hay không.
2. Nếu $P \ne \emptyset$, có thể tìm được một điểm của $P$ có các thành phần hữu tỉ. Việc này cần nhiều nhất $m + 1$ lần chạy (1) trên các hệ có độ dài bit nhiều nhất $2L$, và phép khử Gauss trên nhiều nhất $m$ phương trình.
:::

::: proof
(1) Nếu $z_k$ thỏa mãn $A x \le b + \varepsilon \mathbf{1}$, thì phần (2) của @lem:lpcx-relaxation cho thấy $A x \le b$ có nghiệm. Một hàng bằng không bị vi phạm nghĩa là $0 > b_i + \varepsilon$, nên $P_\varepsilon = \emptyset$, và $P \subseteq P_\varepsilon$ là tập rỗng.

Bây giờ cho $P \ne \emptyset$, và giả sử cả $z_0, \dots, z_{N - 1}$ đều vi phạm hệ nới lỏng. Theo phần (1) của @lem:lpcx-relaxation, $P_\varepsilon \cap E_0$ chứa một hình cầu bán kính $r = 2^{-3L}$, nên không có hàng bằng không nào bị vi phạm. Ta chứng minh $P_\varepsilon \cap E_0 \subseteq E_k$ bằng quy nạp. Nếu bước $k$ cắt bằng hàng $i$, thì mỗi $x \in P_\varepsilon$ có $a_i^{\mathsf T} x \le b_i + \varepsilon < a_i^{\mathsf T} z_k$. Vậy $P_\varepsilon \cap E_k$ nằm trong nửa của $E_k$, và theo @lem:lpcx-half-ellipsoid nó nằm trong $E_{k + 1}$. Cũng bổ đề đó cho
$$ \omega_n 2^{-3 n L} \le \operatorname{vol} E_N < e^{-N/(2(n + 1))} \omega_n 2^{n L} \le e^{-3 n L} \omega_n 2^{n L} . $$
Vậy $2^{-4 n L} < e^{-3 n L}$. Nhưng $4 \ln 2 < 3$, nên $e^{-3 n L} < 2^{-4 n L}$. Đây là một mâu thuẫn, và có một $z_k$ với $k < N$ thỏa mãn hệ nới lỏng.

(2) Trước hết chạy (1) trên $A x \le b$. Sau đó lần lượt với $i = 1, \dots, m$, chạy (1) trên $A x \le b$ cùng với $-a_j^{\mathsf T} x \le -b_j$ với $j \in J \cup \{ i \}$, trong đó $J$ gồm các hàng đã thêm trước đó. Nếu hệ này có nghiệm, thêm $i$ vào $J$. Mỗi hệ thêm vào nhiều nhất một lần nữa các hàng của $A x \le b$ với dấu ngược lại, nên độ dài bit của nó nhiều nhất là $2L$. Ở cuối, $P_J = \{ x \in P : A_J x = b_J \}$ khác rỗng. Với $i \notin J$, phép thử của $i$ đã cho kết quả âm với $J' \cup \{ i \}$ cho một $J' \subseteq J$ nào đó, nên $P_{J \cup \{ i \}} \subseteq P_{J' \cup \{ i \}} = \emptyset$.

Cho $M = \{ y : A_J y = b_J \}$, và cho $x \in P_J$. Giả sử $y \in M \setminus P$, và cho $t^*$ là số $t \in [0, 1]$ lớn nhất với $x + t (y - x) \in P$. Tại $x + t^*(y - x)$, có một hàng $i$ với $a_i^{\mathsf T}(y - x) > 0$ là chặt. Hàng này không thuộc $J$, vì $a_j^{\mathsf T}(y - x) = 0$ với $j \in J$. Vậy $P_{J \cup \{ i \}} \ne \emptyset$, một mâu thuẫn. Do đó $M \subseteq P$, và phép khử Gauss trên $A_J y = b_J$ cho một điểm hữu tỉ của $M$.
:::

Trong (2), mỗi lần chạy tốn nhiều nhất $N' = 12 n (n + 1) L$ bước. Vậy cả quá trình tìm kiếm dùng $O((m + 1) n^2 L (m n + n^2))$ phép tính và phép khai căn, một đa thức theo $L$, vì $m, n \le L$.

::: example ex:lpcx-three-steps (Ba bước trong mặt phẳng)
Cho $P$ là tam giác $x_1 \ge 1$, $x_2 \ge 1$, $x_1 + x_2 \le 4$, và bắt đầu với $E_0 = B(0, 8)$, không nới lỏng (@fig:lpcx-half-ellipsoid). Tâm $0$ vi phạm $-x_1 \le -1$. Với $c = (-1, 0)$, ta được $b = (-8, 0)$, nên $z_1 = (\frac83, 0)$ và $Q_1 = \operatorname{diag}(\frac{256}{9}, \frac{256}{3})$. Tâm $z_1$ vi phạm $-x_2 \le -1$. Bây giờ $b = (0, -16/\sqrt3)$, nên $z_2 = (\frac83, \frac{16}{3\sqrt3}) = (2.667, 3.079)$ và $Q_2 = \frac{1024}{27} I$. Tâm này vi phạm $x_1 + x_2 \le 4$. Bây giờ $b = \frac{16\sqrt6}{9}(1, 1) = 4.355(1, 1)$, và $z_3 = (1.215, 1.628)$ nằm trong $P$. Ma trận $Q_3$ có các phần tử trên đường chéo bằng $\frac{8192}{243}$ và các phần tử khác bằng $-\frac{4096}{243}$. Các số $\sqrt{\det Q_k}$ là $64$, $49.27$, $37.93$ và $29.20$. Mỗi tỉ số bằng $\frac23 \sqrt{4/3} = 0.770$, nhỏ hơn cận $e^{-1/6} = 0.846$. Phép thử `TestEllipsoid` tính lại các số này.
:::

::: figure fig:lpcx-half-ellipsoid {fig=c17-lpcx-half-ellipsoid width=1}
Bên trái: hình tròn $E_0 = B(0, 8)$, nhát cắt $x_1 = 0$, nửa hình tròn chứa $P$, và elip $E_1$ chứa nửa hình tròn đó. Bên phải: $E_1$, $E_2$ và $E_3$ với các tâm của chúng, và tam giác $P$. Tâm $z_3$ nằm trong $P$.
:::

Việc nới lỏng là cần thiết. Cho $P = \{ x \in \mathbb{R} : x \le \frac13, \ -x \le -\frac13 \}$ và $E_0 = [-1, 1]$. Khi số chiều bằng $1$, mỗi bước chia đôi đoạn, nên mỗi tâm là một phân số $p/2^k$. Không tâm nào bằng $\frac13$, và $P = \{ \frac13 \}$ có độ dài $0$. Vậy nếu không có $\varepsilon$, phương pháp không bao giờ dừng. Với $\varepsilon > 0$, tập $P_\varepsilon = [\frac13 - \varepsilon, \frac13 + \varepsilon]$ có độ dài $2 \varepsilon$, và lập luận về thể tích buộc phương pháp phải dừng.

## Làm tròn và tối ưu hóa

Chứng minh chỉ dùng các hàng để tìm một nửa không gian chứa $P_\varepsilon$ và không chứa tâm. Vậy phương pháp áp dụng được cho mọi tập lồi có một thủ tục cho ra một nửa không gian như vậy. Với phép khai căn chính xác, các phần tử nói chung là số vô tỉ, nên một máy tính phải làm tròn chúng. Grötschel, Lovász và Schrijver làm tròn mỗi số, và họ phóng to mỗi ellipsoid một chút để bù cho sai số. Với $\delta \ge 0$, cho $S(K, \delta)$ là tập các điểm cách $K$ một khoảng nhiều nhất là $\delta$.

::: theorem thm:lpcx-rounded (Phương pháp ellipsoid có làm tròn, chỉ phát biểu) {lean="none: chỉ phát biểu, không chứng minh"}
Cho $K \subseteq B(0, R)$ là một tập lồi đóng trong $\mathbb{R}^n$, với $R$ hữu tỉ. Giả sử có một thủ tục mà với mỗi $y \in \mathbb{Q}^n$ và mỗi số hữu tỉ $\delta > 0$, hoặc khẳng định rằng $y \in S(K, \delta)$, hoặc tìm ra $c \in \mathbb{Q}^n$ với $\lVert c \rVert_\infty = 1$ và $c^{\mathsf T} x \le c^{\mathsf T} y + \delta$ với mỗi $x \in K$. Khi đó có một thuật toán với tính chất sau. Với mỗi số hữu tỉ $\varepsilon > 0$, nó tìm ra một vectơ $a \in S(K, \varepsilon)$, hoặc một ma trận hữu tỉ xác định dương $Q$ và một điểm $a \in \mathbb{Q}^n$ với $K \subseteq E(a, Q)$ và $\operatorname{vol} E(a, Q) \le \varepsilon$. Số bước của nó là một đa thức theo $n$ và theo độ dài của $R$ và $\varepsilon$, và mỗi lần gọi thủ tục được tính là một bước.
:::

Định lý này được phát biểu theo [@grotschellovaszschrijver1988, Theorem 3.2.1], và không được chứng minh ở đây. Trong chứng minh ở đó, phương pháp thực hiện nhiều nhất $N = \lceil 5 n \lvert \log \varepsilon \rvert + 5 n^2 \lvert \log (2R) \rvert \rceil$ bước, làm tròn mỗi số đến $p = 8N$ chữ số nhị phân sau dấu chấm, và gọi thủ tục với $\delta = 2^{-p}$. Mỗi bước nhân ma trận của @eq:lpcx-update với $(2n^2 + 3)/(2n^2)$ thay cho $n^2/(n^2 - 1)$.

Định lý biến số bước của @thm:lpcx-khachiyan thành thời gian đa thức với các số hữu tỉ. Lấy $K = P_\varepsilon \cap B(0, 2^L)$ với $\varepsilon = 2^{-2L}$, và yêu cầu độ chính xác $2^{-4 n L}$. Nếu một hàng bằng không bị vi phạm, thì $P = \emptyset$. Trong trường hợp ngược lại, một hàng bị vi phạm $a_i$, hoặc chính $y$ nếu $\lVert y \rVert > 2^L$, cho vectơ của thủ tục sau một phép co giãn. Nếu $P \ne \emptyset$, thì $K$ chứa một hình cầu bán kính $2^{-3L}$. Thể tích của hình cầu này lớn hơn $2^{-4 n L}$, vì $\omega_n \ge (2/\sqrt n)^n$ và $\sqrt n \le 2^L$. Vậy thuật toán tìm ra một điểm $x \in S(K, 2^{-4 n L})$, và $\lVert a_i \rVert < 2^L$ cho $A x \le b + 2 \varepsilon \mathbf{1}$. Chứng minh của phần (2) của @lem:lpcx-relaxation cũng đúng với $2 \varepsilon$ thay cho $\varepsilon$. Vậy $P \ne \emptyset$ khi và chỉ khi thuật toán tìm ra một điểm $x$ với $A x \le b + 2 \varepsilon \mathbf{1}$.

::: corollary cor:lpcx-optimization (Quy hoạch tuyến tính trong thời gian đa thức) {lean="none: Mathlib không có các ellipsoid cho bởi ma trận xác định dương ở dạng này"}
Cho $A \in \mathbb{Q}^{m \times n}$, $b \in \mathbb{Q}^m$ và $c \in \mathbb{Q}^n$ có độ dài bit $L$. Với một số phép tính và phép khai căn là đa thức theo $L$, phương pháp ellipsoid quyết định được bài toán $\max \{ c^{\mathsf T} x : A x \le b \}$ không chấp nhận được, không bị chặn, hay đạt được giá trị lớn nhất. Nếu giá trị lớn nhất đạt được, phương pháp tìm ra một nghiệm tối ưu $x$ và một nghiệm tối ưu $y$ của $\min \{ b^{\mathsf T} y : A^{\mathsf T} y = c, \ y \ge 0 \}$.
:::

::: proof
Bài toán $\min \{ b^{\mathsf T} y : A^{\mathsf T} y = c, \ y \ge 0 \}$ ở dạng chuẩn, và $\max \{ c^{\mathsf T} x : A x \le b \}$ là bài toán đối ngẫu của nó (@def:lpsx-dual). Nếu các phương trình phụ thuộc tuyến tính, việc bỏ một số phương trình không làm mất tính tổng quát. Trước hết, dùng @thm:lpcx-khachiyan để quyết định $A x \le b$ có nghiệm hay không. Nếu không, bài toán không chấp nhận được. Sau đó quyết định $A^{\mathsf T} y = c$, $y \ge 0$ có nghiệm hay không. Nếu không, bài toán đối ngẫu chấp nhận được còn bài toán gốc thì không, nên theo @prop:lpsx-four-cases bài toán không bị chặn. Nếu cả hai đều chấp nhận được, thì theo @prop:lpsx-four-cases cả hai có nghiệm tối ưu, và theo @thm:lpsx-duality các giá trị của chúng bằng nhau. Vậy hệ
$$ A x \le b , \quad A^{\mathsf T} y = c , \quad y \ge 0 , \quad c^{\mathsf T} x \ge b^{\mathsf T} y $$
với các ẩn $(x, y)$ có nghiệm. Theo @prop:lpsx-weak-duality, mỗi nghiệm có $c^{\mathsf T} x = b^{\mathsf T} y$, nên $x$ và $y$ tối ưu. Viết mỗi phương trình thành hai bất đẳng thức. Hệ có $2m + 2n + 1$ hàng và $m + n$ cột. Dữ liệu $A$, $b$ và $c$ xuất hiện nhiều nhất ba lần, và mỗi phần tử khác là $0$ hoặc $\pm 1$ và tốn nhiều nhất $4$. Vậy độ dài bit của hệ nhiều nhất là $3L + 4(2m + 2n + 1)(m + n + 1)$, một đa thức theo $L$. Phần (2) của @thm:lpcx-khachiyan tìm ra một nghiệm.
:::

::: check chk:lpcx-ellipsoid
1. Cho $n = 1$, $E = [-1, 3]$ và $c = 1$. Tìm $z'$ và $Q'$.
2. Tính tỉ số thể tích của @lem:lpcx-half-ellipsoid với $n = 2$ và $n = 3$.
3. Với đường thẳng $x_1 + x_2 = 1$ trong $\mathbb{R}^2$, viết thành hai bất đẳng thức, vì sao chứng minh của @thm:lpcx-khachiyan không còn đúng nếu không có $\varepsilon$?
:::
