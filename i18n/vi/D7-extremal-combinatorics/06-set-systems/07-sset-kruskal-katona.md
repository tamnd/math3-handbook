---
title: "Định lý Kruskal-Katona"
source: content/D7-extremal-combinatorics/06-set-systems/07-sset-kruskal-katona.md
source_hash: "d9a0233a"
translator: agent
reviewed_by: ""
---

Họ gồm $m$ tập đầu tiên theo thứ tự colex có bóng nhỏ, vì các tập này dùng ít phần tử. J. B. Kruskal và G. O. H. Katona, độc lập với nhau, đã tìm ra rằng không họ nào khác tốt hơn.

::: theorem thm:sset-kruskal-katona (Kruskal; Katona)
Cho $k \ge 1$ và $m \ge 0$, và cho $\mathcal{F}$ là một họ gồm $m$ tập có kích thước $k$. Khi đó
$$ \lvert \partial \mathcal{F} \rvert \ge \partial_k(m) . $$ {#eq:sset-kk}
Họ gồm $m$ tập đầu tiên có kích thước $k$ theo thứ tự colex đạt được cận này.
:::

Đây là **định lý Kruskal-Katona**. Ta theo một chứng minh ngắn của P. Frankl. Kế hoạch như sau. Các phép dịch về phía phần tử 1 không làm bóng lớn lên. Khi các phép dịch dừng lại, bóng của họ gồm các thành viên không chứa 1 đã có mặt trong các thành viên chứa 1. Khi đó ta tách họ theo phần tử 1 và dùng quy nạp.

## Phép dịch và bóng

::: lemma lem:sset-shift-shadow
Cho $\mathcal{F}$ là một họ các tập $k$ phần tử, với $k \ge 1$ và $i < j$. Khi đó $\partial(S_{ij}(\mathcal{F})) \subseteq S_{ij}(\partial \mathcal{F})$. Vậy $\lvert \partial(S_{ij}(\mathcal{F})) \rvert \le \lvert \partial \mathcal{F} \rvert$.
:::

::: proof
Như trong @eq:sset-shift-rule, $A^*$ là tập $A$ sau khi đổi chỗ $i$ và $j$. Nếu $A$ là $F$ bỏ đi một phần tử, thì $A^*$ là $F^*$ bỏ đi một phần tử.

Cho $A \in \partial(S_{ij}(\mathcal{F}))$, nên $A = G \setminus \{x\}$ với $G \in S_{ij}(\mathcal{F})$ và $x \in G$. Theo @eq:sset-shift-rule, ít nhất một trong hai tập $G$ và $G^*$ thuộc $\mathcal{F}$, nên $A \in \partial\mathcal{F}$ hoặc $A^* \in \partial \mathcal{F}$.

*Nếu $i \in A$ và $j \notin A$*, điều này đủ để suy ra $A \in S_{ij}(\partial \mathcal{F})$.

*Nếu $A$ chứa cả $i$ và $j$ hoặc không chứa phần tử nào trong hai phần tử này*, thì $A = A^*$, nên $A \in \partial\mathcal{F}$, và như vậy là đủ.

*Nếu $j \in A$ và $i \notin A$*, ta cần cả $A$ và $A^*$ thuộc $\partial \mathcal{F}$. Nếu $x \ne i$, thì $j \in G$ và $i \notin G$. Vậy $G$ và $G^*$ đều thuộc $\mathcal{F}$, và $A, A^* \in \partial \mathcal{F}$. Nếu $x = i$, thì $G = A \cup \{i\}$ chứa $i$ và $j$. Vậy $G = G^* \in \mathcal{F}$, và cả $A = G \setminus \{i\}$ lẫn $A^* = G \setminus \{j\}$ đều thuộc $\partial \mathcal{F}$.

Khẳng định cuối đúng vì phép dịch không làm thay đổi số các tập.
:::

Bây giờ cho $\mathcal{F}$ là một họ các tập $k$ phần tử, với $k \ge 2$, ổn định dưới mọi phép dịch $S_{1j}$ với $j \ge 2$. Ta tách nó thành
$$ \mathcal{F}_0 = \{ F \in \mathcal{F} : 1 \notin F \} \quad \text{và} \quad \mathcal{F}_1 = \{ F \setminus \{1\} : 1 \in F \in \mathcal{F} \} . $$ {#eq:sset-split}

::: lemma lem:sset-stable-split
Nếu $\mathcal{F}$ ổn định dưới mọi $S_{1j}$, thì $\partial \mathcal{F}_0 \subseteq \mathcal{F}_1$ và $\lvert \partial \mathcal{F} \rvert = \lvert \mathcal{F}_1 \rvert + \lvert \partial \mathcal{F}_1 \rvert$.
:::

::: proof
Cho $F \in \mathcal{F}_0$ và $j \in F$. Vì $\mathcal{F}$ ổn định dưới $S_{1j}$, tập $(F \setminus \{j\}) \cup \{1\}$ thuộc $\mathcal{F}$. Vậy $F \setminus \{j\} \in \mathcal{F}_1$. Đây là khẳng định thứ nhất.

Các tập không chứa 1 trong $\partial \mathcal{F}$ là các tập của $\mathcal{F}_1$ và của $\partial \mathcal{F}_0$, nên chúng là các tập của $\mathcal{F}_1$. Các tập chứa 1 trong $\partial \mathcal{F}$ là các tập $H \cup \{1\}$ với $H \in \partial \mathcal{F}_1$.
:::

## Chứng minh

Ta viết $\mathcal{I}$ cho họ gồm $m$ tập đầu tiên có kích thước $k$ theo thứ tự colex. Theo @prop:sset-first-sets, bóng của họ này có $\partial_k(m)$ tập. Nếu ta thêm tập vào một họ, bóng của họ này không nhỏ đi. Vậy $\partial_k(m)$ không giảm khi $m$ tăng. Ta sẽ dùng điều này vài lần.

Họ $\mathcal{I}$ ổn định dưới mọi $S_{1j}$: một tập chuyển lên trước theo thứ tự colex khi một phần tử lớn hơn 1 được thay bằng 1. Vậy @lem:sset-stable-split đúng cho $\mathcal{I}$, và ta viết $\mathcal{I}_0$ và $\mathcal{I}_1$ cho hai phần của nó. Lấy một danh sách theo thứ tự colex gồm các tập chứa phần tử 1. Nếu ta bỏ 1 khỏi mọi tập trong đó, thứ tự không đổi. Ta xét thứ tự colex trên tập nền $\{2, 3, \dots\}$. Khi đó $\mathcal{I}_1$ gồm $\lvert \mathcal{I}_1 \rvert$ tập đầu tiên có kích thước $k - 1$, và $\mathcal{I}_0$ gồm $\lvert \mathcal{I}_0 \rvert$ tập đầu tiên có kích thước $k$. Cận trong định lý cũng đúng cho tập nền này, vì chỉ có tên của các phần tử thay đổi.

::: proof {of=thm:sset-kruskal-katona}
Ta dùng quy nạp theo $k$, và với $k$ cố định thì theo $m$. Với $m = 0$, cận bằng 0. Với $k = 1$ và $m \ge 1$, bóng là $\{\emptyset\}$ và $\partial_1(m) = 1$. Cho $k \ge 2$ và $m \ge 1$.

*Bước rút gọn.* Ta có thể đặt lại tên các phần tử, nên $\mathcal{F}$ nằm trong một $\mathcal{P}([n])$ nào đó. Ta áp dụng các phép dịch $S_{1j}$ làm thay đổi họ, chừng nào còn có phép dịch như vậy. Theo @prop:sset-shift, quá trình này dừng lại, và số các tập vẫn là $m$. Theo @lem:sset-shift-shadow, bóng không lớn lên. Vậy chỉ cần chứng minh cận cho một họ $\mathcal{F}$ ổn định dưới mọi $S_{1j}$. Vì $m \ge 1$, có một thành viên chứa 1, nên $\lvert \mathcal{F}_1 \rvert \ge 1$.

*Trường hợp 1: $\lvert \mathcal{F}_1 \rvert \ge \lvert \mathcal{I}_1 \rvert$.* Theo giả thiết quy nạp cho $k - 1$, ta có $\lvert \partial \mathcal{F}_1 \rvert \ge \partial_{k-1}(\lvert \mathcal{F}_1 \rvert) \ge \partial_{k-1}(\lvert \mathcal{I}_1 \rvert) = \lvert \partial \mathcal{I}_1 \rvert$. Dùng @lem:sset-stable-split cho cả hai họ, ta được
$$ \lvert \partial \mathcal{F} \rvert = \lvert \mathcal{F}_1 \rvert + \lvert \partial \mathcal{F}_1 \rvert \ge \lvert \mathcal{I}_1 \rvert + \lvert \partial \mathcal{I}_1 \rvert = \lvert \partial \mathcal{I} \rvert = \partial_k(m) . $$

*Trường hợp 2: $\lvert \mathcal{F}_1 \rvert < \lvert \mathcal{I}_1 \rvert$.* Ta chứng minh rằng điều này không thể xảy ra. Cả hai họ đều có $m$ thành viên, nên $\lvert \mathcal{F}_0 \rvert \ge \lvert \mathcal{I}_0 \rvert + 1$. Cho $\mathcal{J}$ gồm $\mathcal{I}_0$ và thêm một tập $G$, là tập $k$ phần tử kế tiếp trong $\{2, 3, \dots\}$ theo thứ tự colex. Ta khẳng định rằng
$$ \mathcal{I}_1 \subseteq \partial \mathcal{J} . $$ {#eq:sset-next-shadow}
Cho $H \in \mathcal{I}_1$, và gọi $y \ge 2$ là số nhỏ nhất với $y \notin H$. Khi đó $H \cup \{y\}$ là một tập $k$ phần tử không chứa 1. Ta so sánh nó với $G$, tập không thuộc $\mathcal{I}$. Vì $H \cup \{1\}$ thuộc $\mathcal{I}$ còn $G$ thì không, ta có $H \cup \{1\} < G$. Gọi $z$ là phần tử lớn nhất mà tại đó hai tập này khác nhau. Nó nằm trong $G$, nên $z \notin H$ và $z \ne 1$. Vậy $z \ge y$. Nếu $z > y$, thì $z$ cũng là phần tử lớn nhất mà tại đó $H \cup \{y\}$ và $G$ khác nhau, nên $H \cup \{y\} < G$. Bây giờ cho $z = y$. Khi đó $G$ chứa $y$, và $G$ trùng với $H \cup \{y\}$ ở các phần tử lớn hơn $y$. Các phần tử nhỏ hơn $y$ mà $G$ có thể có chỉ là $2, \dots, y - 1$. Hai tập có cùng kích thước và $H$ chứa tất cả các số $2, \dots, y - 1$, nên $G = H \cup \{y\}$. Trong cả hai trường hợp, $H \cup \{y\} \in \mathcal{J}$, nên $H \in \partial \mathcal{J}$. Khẳng định được chứng minh.

Họ $\mathcal{F}_0$ có ít hơn $m$ thành viên, vì $\mathcal{F}_1$ khác rỗng. Vậy ta có thể dùng giả thiết quy nạp cho $\mathcal{F}_0$. Họ $\mathcal{J}$ gồm $\lvert \mathcal{I}_0 \rvert + 1$ tập đầu tiên, nên
$$ \lvert \partial \mathcal{F}_0 \rvert \ge \lvert \partial \mathcal{J} \rvert \ge \lvert \mathcal{I}_1 \rvert > \lvert \mathcal{F}_1 \rvert . $$
Nhưng $\partial \mathcal{F}_0 \subseteq \mathcal{F}_1$. Đây là một mâu thuẫn.
:::

Cận này là chính xác với mỗi $m$, nhưng không dễ dùng $\partial_k(m)$ trong một công thức. L. Lovász đưa ra một cận yếu hơn nhưng dễ dùng. Với $x$ thực và một số nguyên $k \ge 0$, đặt $\binom{x}{k} = \frac{x (x-1) \cdots (x-k+1)}{k!}$. Với $k \ge 1$, hàm này tăng từ 0 đến vô cùng trên $x \ge k - 1$. Vậy với mỗi $m \ge 1$ có đúng một số thực $x \ge k$ sao cho $m = \binom{x}{k}$.

::: corollary cor:sset-lovasz-form (Dạng của Lovász)
Cho $k \ge 1$, cho $x \ge k$ là một số thực, và cho $\mathcal{F}$ là một họ gồm $\binom{x}{k}$ tập có kích thước $k$. Khi đó $\lvert \partial \mathcal{F} \rvert \ge \binom{x}{k-1}$.
:::

::: proof
Ta dùng cùng phép quy nạp đó, theo $k$ rồi theo $m = \binom{x}{k}$. Với $k = 1$, bóng có $1 = \binom{x}{0}$ thành viên. Cho $k \ge 2$. Như trước, ta có thể giả sử $\mathcal{F}$ ổn định dưới mọi $S_{1j}$. Theo quy tắc Pascal, vốn đúng với $x$ thực, ta có $\binom{x}{k} = \binom{x-1}{k} + \binom{x-1}{k-1}$.

*Trường hợp 1: $\lvert \mathcal{F}_1 \rvert \ge \binom{x-1}{k-1}$.* Viết $\lvert \mathcal{F}_1 \rvert = \binom{x'}{k-1}$ với $x' \ge k - 1$. Khi đó $x' \ge x - 1$, và $\lvert \partial \mathcal{F}_1 \rvert \ge \binom{x'}{k-2} \ge \binom{x-1}{k-2}$ theo giả thiết quy nạp. Vậy $\lvert \partial \mathcal{F} \rvert \ge \binom{x-1}{k-1} + \binom{x-1}{k-2} = \binom{x}{k-1}$.

*Trường hợp 2: $\lvert \mathcal{F}_1 \rvert < \binom{x-1}{k-1}$.* Khi đó $\lvert \mathcal{F}_0 \rvert > \binom{x-1}{k}$. Vì $\mathcal{F}_0$ có một thành viên, ta có $\lvert \mathcal{F}_0 \rvert = \binom{x'}{k}$ với $x' \ge k$. Hơn nữa $x' > x - 1$: với $x - 1 < k$, điều này suy ra từ $x' \ge k$, còn trong trường hợp ngược lại, điều đó đúng vì hàm này tăng. Họ $\mathcal{F}_0$ có ít hơn $m$ thành viên, nên theo giả thiết quy nạp cho họ này, $\lvert \partial \mathcal{F}_0 \rvert \ge \binom{x'}{k-1} \ge \binom{x-1}{k-1} > \lvert \mathcal{F}_1 \rvert$. Điều này mâu thuẫn với $\partial \mathcal{F}_0 \subseteq \mathcal{F}_1$.
:::

::: example ex:sset-seven-triples (Bảy bộ ba)
Cho $k = 3$ và $m = 7$. Biểu diễn thác là $7 = \binom{4}{3} + \binom{3}{2}$, nên bóng có ít nhất $\binom{4}{2} + \binom{3}{1} = 9$ cặp. Với dạng của Lovász, ta giải $\binom{x}{3} = 7$ và được $x \approx 4.572$. Khi đó $\binom{x}{2} \approx 8.17$, và vì số cặp trong bóng là số nguyên, cận lại là 9. Với $m = 5$, cận chính xác là 8. Ở đây $x \approx 4.214$ và $\binom{x}{2} \approx 6.77$, nên dạng của Lovász chỉ cho 7.
:::

Trong @fig:sset-kruskal-katona, ta so sánh hai cận với mọi $m \le 35$.

::: figure fig:sset-kruskal-katona {fig=d7-sset-kruskal-katona width=1}
Bóng nhỏ nhất của một họ gồm $m$ bộ ba, với $0 \le m \le 35$. Các điểm là các giá trị chính xác $\partial_3(m)$. Đường cong là cận của Lovász, tức $\binom{x}{2}$ với $m = \binom{x}{3}$. Nó đi qua các điểm tại $m = 1, 4, 10, 20, 35$, nơi $x$ là số nguyên. Tại $m = 4, 10, 20, 35$, một bậc nằm ngang kết thúc, và bộ ba kế tiếp cần một phần tử mới.
:::

## Một chứng minh thứ hai cho các họ giao nhau

Cận trong @thm:sset-ekr suy ra từ định lý Kruskal-Katona. D. E. Daykin đã nhận ra điều này. Cho $\mathcal{F}$ là một họ giao nhau gồm các tập $k$ phần tử trong $[n]$ với $n \ge 2k$. Giả sử $\lvert \mathcal{F} \rvert \ge \binom{n-1}{k-1} + 1$. Phần bù của các thành viên tạo thành một họ $\mathcal{G}$ gồm các tập $(n-k)$ phần tử, có ít nhất $\binom{n-1}{n-k}$ thành viên. Hai thành viên của $\mathcal{F}$ luôn có giao khác rỗng, nên không thành viên nào của $\mathcal{F}$ là tập con của một thành viên của $\mathcal{G}$.

Ta lấy bóng $n - 2k$ lần và đi từ kích thước $n - k$ đến kích thước $k$. Một họ có ít nhất $\binom{n-1}{r}$ tập kích thước $r$ có bóng gồm ít nhất $\binom{n-1}{r-1}$ tập, theo @cor:sset-lovasz-form với $x = n - 1$ cho một phần của họ này. Cuối cùng ta có ít nhất $\binom{n-1}{k}$ tập kích thước $k$, và không tập nào trong số đó thuộc $\mathcal{F}$. Cùng với $\mathcal{F}$, có ít nhất
$$ \binom{n-1}{k} + \binom{n-1}{k-1} + 1 = \binom{n}{k} + 1 $$
tập kích thước $k$ trong $[n]$. Đây là một mâu thuẫn.

::: check chk:sset-kruskal-katona
1. Một đồ thị có 12 tam giác thì có ít nhất bao nhiêu cạnh?
2. Bóng của họ gồm 6 bộ ba đầu tiên theo thứ tự colex có 9 cặp. Hãy tìm 6 bộ ba khác trong $[5]$ có cùng bóng đó, sao cho hai họ vẫn khác nhau khi không phân biệt tên của các phần tử.
3. Chứng minh của định lý dùng điều kiện $\mathcal{F}_1$ khác rỗng ở đâu?
:::
