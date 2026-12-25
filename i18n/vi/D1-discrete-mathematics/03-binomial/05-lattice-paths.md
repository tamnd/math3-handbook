---
title: Đường đi trên lưới và bài toán lá phiếu
source: content/D1-discrete-mathematics/03-binomial/05-lattice-paths.md
source_hash: "908899e4"
translator: agent
reviewed_by: ""
---

Hai ứng cử viên tham gia một cuộc bầu cử. Ứng cử viên $A$ được 6 phiếu và ứng cử viên $B$ được 4 phiếu. Các phiếu được kiểm lần lượt từng phiếu một, theo một thứ tự ngẫu nhiên. Xác suất để $A$ dẫn trước trong suốt quá trình kiểm phiếu là bao nhiêu? Đó là **bài toán lá phiếu**, do J. Bertrand đặt ra năm 1887. Đáp số của nó, $(6 - 4)/(6 + 4) = 1/5$, đến từ phép đếm các đường đi trên lưới nằm về một phía của một đường thẳng.

## Đường đi trên lưới

Chương 2 đã đếm các đường đi trên lưới xuất phát từ $(0, 0)$ qua các từ gồm E và N của chúng. Ở đây ta cần các đường đi xuất phát từ một điểm bất kỳ, và ta cần đến các điểm của chúng.

::: definition def:lattice-path (Đường đi trên lưới)
Cho $(a, b)$ và $(c, d)$ là các điểm có tọa độ nguyên, với $a \le c$ và $b \le d$. Một **đường đi trên lưới** từ $(a, b)$ tới $(c, d)$ là một dãy điểm $P_0 = (a, b), P_1, \dots, P_r = (c, d)$ trong đó mỗi bước $P_i - P_{i-1}$ là $(1, 0)$, một bước E, hoặc $(0, 1)$, một bước N. Đường đi chạm một đường thẳng $L$ nếu có một điểm $P_i$ nằm trên $L$.
:::

::: lean def:lattice-path
:::

Số bước là $r = (c - a) + (d - b)$, vì mỗi bước cộng thêm 1 vào một tọa độ. Phép tịnh tiến theo $(-a, -b)$ biến các đường đi từ $(a, b)$ tới $(c, d)$ một đối một lên các đường đi từ $(0, 0)$ tới $(c - a, d - b)$. Vậy theo @prop:sel-lattice-paths, số đường đi trên lưới từ $(a, b)$ tới $(c, d)$ là
$$ \binom{(c - a) + (d - b)}{c - a} . $$ {#eq:bin-paths-count}
Khi $c < a$ hoặc $d < b$ thì không có đường đi nào như thế, và ta đếm được 0.

## Nguyên lý phản xạ

Cố định một số nguyên $t$ và đường thẳng $L$ có phương trình $y = x + t$. Ảnh đối xứng của một điểm $(x, y)$ qua $L$ là $\sigma(x, y) = (y - t, x + t)$. Áp dụng $\sigma$ hai lần thì được lại điểm ban đầu, và $\sigma$ giữ nguyên đúng các điểm của $L$. Một điểm nằm phía trên $L$ khi $y - x > t$ và nằm phía dưới $L$ khi $y - x < t$, và $\sigma$ đổi chỗ hai phía này. Ảnh đối xứng của một bước E là một bước N, và ngược lại, nên $\sigma$ biến một đường đi trên lưới thành một đường đi trên lưới.

::: theorem thm:reflection-principle (Nguyên lý phản xạ)
Cho $L$ là đường thẳng $y = x + t$, và cho $A$ và $B$ là các điểm có tọa độ nguyên nằm phía dưới $L$. Cho $A' = \sigma(A)$ là ảnh đối xứng của $A$ qua $L$. Số đường đi trên lưới từ $A$ tới $B$ chạm $L$ bằng số tất cả các đường đi trên lưới từ $A'$ tới $B$.
:::

::: proof
Cho $P_0, \dots, P_r$ là một đường đi từ $A$ tới $B$ chạm $L$, và cho $P_j$ là điểm đầu tiên của nó nằm trên $L$. Thay phần trước $P_j$ bằng ảnh đối xứng của nó: đường đi mới là $\sigma(P_0), \dots, \sigma(P_j), P_{j+1}, \dots, P_r$. Vì $\sigma(P_j) = P_j$ và $\sigma$ biến bước thành bước, đây là một đường đi trên lưới từ $A'$ tới $B$. Gọi ánh xạ này là $\Phi$.

Bây giờ lấy một đường đi trên lưới bất kỳ $Q_0, \dots, Q_r$ từ $A'$ tới $B$. Mỗi bước làm $y - x$ thay đổi đúng 1. Đường đi bắt đầu phía trên $L$ và kết thúc ở phía dưới, nên trên đường đi $y - x$ phải qua giá trị $t$: đường đi chạm $L$. Cho $Q_j$ là điểm đầu tiên của nó trên $L$, và lấy đối xứng phần trước $Q_j$. Ta được một đường đi từ $A$ tới $B$ chạm $L$; gọi ánh xạ này là $\Psi$.

Các điểm trước lần chạm đầu tiên nằm ngoài $L$, và $\sigma$ giữ chúng ở ngoài $L$. Vậy lần chạm đầu tiên của $\Phi(P)$ vẫn là $P_j$, và $\Psi(\Phi(P)) = P$ vì $\sigma$ là ánh xạ ngược của chính nó. Tương tự, $\Phi(\Psi(Q)) = Q$. Vậy $\Phi$ là một song ánh, và hai tập có cùng số phần tử.
:::

::: lean thm:reflection-principle
:::

@fig:reflection minh họa song ánh này. **Nguyên lý phản xạ** biến một câu hỏi về các đường đi tránh một đường thẳng thành hiệu của hai số đếm các đường đi bất kỳ, và số tất cả các đường đi được cho bởi @eq:bin-paths-count.

::: figure fig:reflection {fig=d1-reflection width=0.85}
Nguyên lý phản xạ với đường thẳng $L$: $y = x + 1$. Một đường đi từ $A = (0, 0)$ tới $B = (7, 5)$ chạm $L$ lần đầu tại $P = (1, 2)$. Phần của nó từ $A$ tới $P$, vẽ nét liền, có ảnh đối xứng đi từ $A' = (-1, 1)$ tới $P$, vẽ nét đứt. Phần còn lại của đường đi là chung.
:::

::: corollary cor:bin-paths-below (Các đường đi nằm dưới đường chéo)
Cho $m \ge n \ge 0$. Số đường đi trên lưới từ $(0, 0)$ tới $(m, n)$ mà mọi điểm đều thỏa mãn $y \le x$ là
$$ \binom{m+n}{n} - \binom{m+n}{n-1} = \frac{m - n + 1}{m + 1} \binom{m+n}{n} . $$
:::

::: proof
Một điểm có tọa độ nguyên có $y > x$ khi và chỉ khi $y \ge x + 1$, và một đường đi chứa một điểm như thế thì chạm đường thẳng $L$: $y = x + 1$. Lý do là $y - x$ thay đổi từng bước 1 đơn vị, bắt đầu từ giá trị 0. Vậy các đường đi ta cần là tất cả các đường đi trừ đi những đường đi chạm $L$. Cả $(0, 0)$ và $(m, n)$ đều nằm phía dưới $L$. Theo @thm:reflection-principle, các đường đi chạm $L$ tương ứng với các đường đi từ $\sigma(0, 0) = (-1, 1)$ tới $(m, n)$, gồm $m + 1$ bước E và $n - 1$ bước N, và @eq:bin-paths-count cho số đường đi đó là $\binom{m+n}{n-1}$. Với dạng thứ hai, $\binom{m+n}{n-1} = \frac{n}{m+1}\binom{m+n}{n}$ theo @eq:bin-factorial-formula.
:::

::: lean cor:bin-paths-below
:::

Với $m = n$, hệ quả đếm các đường đi từ $(0, 0)$ tới $(n, n)$ không bao giờ đi lên phía trên đường chéo: có $\frac{1}{n+1}\binom{2n}{n}$ đường đi như thế. Đó là các số Catalan $1, 1, 2, 5, 14, 42, \dots$, chủ đề của Chương 7. @exr:bin-catalan-paths liệt kê năm đường đi với $n = 3$.

## Bài toán lá phiếu

::: theorem thm:ballot (Định lý lá phiếu)
Cho $a > b \ge 0$ là các số nguyên. Trong một cuộc bầu cử, ứng cử viên $A$ được $a$ phiếu và ứng cử viên $B$ được $b$ phiếu. Trong $\binom{a+b}{a}$ thứ tự kiểm phiếu có thể có, có đúng
$$ \frac{a - b}{a + b} \binom{a + b}{a} $$
thứ tự trong đó $A$ dẫn trước hẳn sau mỗi phiếu.
:::

::: proof
Một thứ tự kiểm phiếu là một từ độ dài $a + b$ gồm $a$ chữ A và $b$ chữ B. Ta đọc nó như một đường đi trên lưới từ $(0, 0)$ tới $(a, b)$, với một bước E cho mỗi chữ A và một bước N cho mỗi chữ B. Sau $i$ phiếu, đường đi ở tại $(x, y)$, trong đó $x$ và $y$ là số phiếu của $A$ và của $B$ tính đến lúc đó. Vậy ta phải đếm các đường đi mà mọi điểm sau điểm xuất phát đều thỏa mãn $x > y$, tức là nằm phía dưới đường thẳng $L$: $y = x$.

Một đường đi như thế phải bắt đầu bằng E, tới điểm $(1, 0)$. Sau đó nó là một đường đi từ $(1, 0)$ tới $(a, b)$ không chạm $L$. Cả hai điểm đều nằm phía dưới $L$, vì $b < a$. Theo @thm:reflection-principle với $t = 0$, các đường đi từ $(1, 0)$ tới $(a, b)$ chạm $L$ tương ứng với tất cả các đường đi từ $\sigma(1, 0) = (0, 1)$ tới $(a, b)$. Theo @eq:bin-paths-count, số cần tìm là
$$ \binom{a + b - 1}{a - 1} - \binom{a + b - 1}{a} = \frac{a}{a+b}\binom{a+b}{a} - \frac{b}{a+b}\binom{a+b}{a} = \frac{a - b}{a + b}\binom{a+b}{a} , $$
trong đó đẳng thức ở giữa dùng @eq:bin-factorial-formula.
:::

::: lean thm:ballot
:::

Khi mọi thứ tự kiểm phiếu đồng khả năng, xác suất để $A$ dẫn trước từ đầu đến cuối là $(a - b)/(a + b)$. Trong cuộc bầu cử ở đầu mục, xác suất này là $2/10 = 1/5$, và trong $\binom{10}{6} = 210$ thứ tự có 42 thứ tự giữ $A$ luôn dẫn trước. Đáp số chỉ phụ thuộc vào cách biệt tính theo tỉ lệ trên tổng số phiếu: 60 phần trăm so với 40 phần trăm cho $1/5$, dù có 10 cử tri hay mười triệu cử tri. @fig:ballot-paths vẽ năm thứ tự tốt với $a = 4$ và $b = 2$, khi đó $\frac{2}{6} \binom{6}{4} = 5$.

::: figure fig:ballot-paths {fig=d1-ballot-paths width=0.95}
Năm thứ tự kiểm 4 phiếu cho $A$ và 2 phiếu cho $B$ trong đó $A$ luôn dẫn trước hẳn, vẽ thành các đường đi trên lưới từ $(0, 0)$ tới $(4, 2)$. Một bước sang phải là một phiếu cho $A$, một bước lên trên là một phiếu cho $B$. Sau điểm xuất phát, mỗi đường đi luôn nằm hẳn phía dưới đường chéo nét đứt $y = x$. Dưới mỗi đường đi là từ của nó.
:::

Các phép kiểm thử của `examples/D1/binomial` kiểm tra @thm:ballot bằng cách liệt kê mọi thứ tự với $a \le 12$, và kiểm tra số đường đi chạm $y = x + 1$ trong @cor:bin-paths-below với $m \le 10$.

::: check chk:bin-paths
1. Có bao nhiêu đường đi trên lưới từ $(2, 1)$ tới $(5, 4)$?
2. Ảnh đối xứng của $(3, 0)$ qua đường thẳng $y = x + 2$ là điểm nào?
3. Trong một cuộc bầu cử có 5 phiếu cho $A$ và 3 phiếu cho $B$, có bao nhiêu thứ tự kiểm phiếu trong đó $A$ luôn dẫn trước hẳn?
:::
