---
title: "Các họ không có phần tử chung"
source: content/D7-extremal-combinatorics/06-set-systems/05-sset-hilton-milner.md
source_hash: "d50aee1c"
translator: agent
reviewed_by: ""
---

Một hình sao là một họ giao nhau vì một lý do tầm thường: mọi thành viên có một phần tử chung. Một họ giao nhau có thể lớn đến đâu nếu không có lý do như vậy? Với $k = 2$, ta đã thấy câu trả lời trong @sec:sset-opening: ba cặp giao nhau đôi một và không có phần tử chung là một tam giác, nên kích thước là 3 với mỗi $n$. Với $k$ lớn hơn, đáp số tăng theo $n$, nhưng vẫn kém xa hình sao khi $n$ lớn.

Sau đây là một họ có tính chất này. Đặt $K = \{2, \dots, k + 1\}$, và lấy
$$ \mathcal{M} = \{ F \in \tbinom{[n]}{k} : 1 \in F, \; F \cap K \ne \emptyset \} \cup \{ K \} . $$ {#eq:sset-hm-family}
Các thành viên chứa 1 giao nhau tại 1, và chúng giao với $K$ theo định nghĩa. Không phần tử nào là chung cho tất cả: phần tử 1 không nằm trong $K$, và nếu $k \ge 2$ thì với mỗi $z \in K$ có một thành viên chứa 1 và không chứa $z$. Có $\binom{n-1}{k-1}$ tập chứa 1, và $\binom{n-k-1}{k-1}$ tập trong số đó rời với $K$.

::: theorem thm:sset-hilton-milner (Hilton và Milner)
Cho $k \ge 2$ và $n > 2k$. Cho $\mathcal{F}$ là một họ giao nhau khác rỗng gồm các tập $k$ phần tử trong $[n]$ sao cho không phần tử nào nằm trong mọi thành viên. Khi đó
$$ \lvert \mathcal{F} \rvert \le \binom{n-1}{k-1} - \binom{n-k-1}{k-1} + 1 . $$ {#eq:sset-hilton-milner}
Họ $\mathcal{M}$ cho thấy cận này là tốt nhất có thể.
:::

Với $k \ge 2$ và $n > 2k$, ta có $\binom{n-k-1}{k-1} \ge \binom{k}{k-1} = k \ge 2$. Vậy cận này nhỏ hơn $\binom{n-1}{k-1}$. Điều này cho một chứng minh thứ hai rằng chỉ các hình sao đạt được đẳng thức trong @thm:sset-ekr.

::: example ex:sset-hm-numbers (Kém hình sao bao nhiêu?)
Với $n = 7$ và $k = 3$, hình sao có $\binom{6}{2} = 15$ thành viên, và cận Hilton-Milner là $15 - \binom{3}{2} + 1 = 13$. Với $n = 8$ và $k = 3$, các số này là 21 và $21 - \binom{4}{2} + 1 = 16$. Với $n = 9$ và $k = 4$, chúng là 56 và $56 - \binom{4}{3} + 1 = 53$. Với $k = 3$ cố định, hình sao có khoảng $n^2/2$ thành viên, và cận này là $\binom{n-1}{2} - \binom{n-4}{2} + 1 = 3n - 8$. @fig:sset-hilton-milner cho thấy cả hai họ với $n = 7$ và $k = 3$.

Với $k = 3$ có một họ thứ hai có kích thước $3n - 8$: tất cả các bộ ba có ít nhất hai phần tử trong $\{1, 2, 3\}$. Đó là bộ ba $123$ và $3(n-3)$ bộ ba khác.
:::

::: figure fig:sset-hilton-milner {fig=d7-sset-hilton-milner width=1}
Hai họ giao nhau gồm các bộ ba trong $[7]$. Mỗi hàng là một bộ ba, với các điểm tô kín cho các phần tử của nó. (a) Hình sao của 1 có 15 thành viên, và mọi hàng có điểm 1. (b) Họ $\mathcal{M}$ có 13 thành viên. Nó sinh ra từ hình sao khi ta bỏ các bộ ba $156, 157, 167$ và thêm $K = 234$.
:::

## Chứng minh

Ta theo P. Frankl và Z. Füredi. Kế hoạch: ta áp dụng các phép dịch chừng nào họ đang xét còn tính chất không có phần tử chung. Cuối cùng, hai thành viên bất kỳ giao nhau bên trong một tập $Y$ chỉ có $2k$ phần tử. Sau đó ta đếm các thành viên theo vết của chúng trên $Y$. Các vết có kích thước $i < k$ là các họ giao nhau gồm những tập nhỏ hơn, nên ta có thể dùng quy nạp theo $k$.

Có một điều có thể trục trặc. Một phép dịch có thể tạo ra một phần tử chung. Điều này chỉ xảy ra trong một trường hợp đặc biệt, và ở đó ta dùng ít phép dịch hơn.

::: pitfall pit:sset-shift-trivial (Một phép dịch có thể tạo ra một phần tử chung)
Họ $123, 145, 246$ là họ giao nhau và không phần tử nào là chung cho cả ba bộ ba. Nhưng $S_{12}$ thay $246$ bằng $146$, và họ mới $123, 145, 146$ có phần tử chung 1. Vậy họ cuối cùng sau mọi phép dịch có thể là một phần của một hình sao, và khi đó nó không cho thông tin gì về @eq:sset-hilton-milner.
:::

::: proof {of=thm:sset-hilton-milner}
Ta dùng quy nạp theo $k$. Cho $k \ge 2$, và giả sử định lý đúng với mọi $i$ thỏa mãn $2 \le i < k$. Với $k = 2$, không có gì phải giả sử. Cho $\mathcal{F}$ có kích thước lớn nhất trong tất cả các họ giao nhau gồm các tập $k$ phần tử trong $[n]$ và không có phần tử chung.

*Bước 1: các phép dịch.* Ta áp dụng các phép dịch $S_{ij}$ với $i < j$ làm thay đổi họ này, chừng nào kết quả còn không có phần tử chung. Theo @prop:sset-shift, họ này vẫn là họ giao nhau, kích thước của nó không đổi, và quá trình dừng lại. Có hai trường hợp.

*Trường hợp 1.* Họ ở cuối quá trình ổn định dưới mọi phép dịch. Ta đặt $Y = [2k]$.

*Trường hợp 2.* Họ ở cuối quá trình, mà ta lại gọi là $\mathcal{F}$, không có phần tử chung, nhưng một họ $S_{ij}(\mathcal{F})$ nào đó có một phần tử chung $z$. Ta chứng minh rằng $z = i$. Nếu $z$ khác $i$ và $j$ thì $z$ nằm trong mọi thành viên của $\mathcal{F}$, vì một phép dịch chỉ thay đổi $i$ và $j$. Nếu $z = j$ thì không thành viên nào mất $j$, nên $S_{ij}(\mathcal{F}) = \mathcal{F}$. Cả hai điều đều không thể xảy ra. Vậy mọi thành viên của $S_{ij}(\mathcal{F})$ chứa $i$, và mỗi thành viên của $\mathcal{F}$ chứa $i$ hoặc $j$.

Ta vẫn dùng $\mathcal{F}$, và viết $x = i$ và $y = j$. Mọi thành viên giao với $\{x, y\}$. Vậy mỗi tập $k$ phần tử chứa cả $x$ và $y$ giao với mọi thành viên. Ta có thể thêm tất cả các tập này, và họ vẫn là họ giao nhau không có phần tử chung. Vì $\mathcal{F}$ có kích thước lớn nhất, tất cả các tập này đã thuộc $\mathcal{F}$.

Bây giờ ta chỉ áp dụng các phép dịch $S_{ab}$ với $a, b \notin \{x, y\}$. Chúng không thay đổi vết của một thành viên trên $\{x, y\}$. Tất cả các tập $k$ phần tử chứa $x$ và $y$ đều thuộc họ này, nên không tập nào trong số đó di chuyển. Các phần tử chung của chúng chỉ là $x$ và $y$, vì $n > k$. Có một thành viên không chứa $x$, và có một thành viên không chứa $y$, và điều này vẫn luôn đúng. Vậy không xuất hiện phần tử chung nào. Cuối cùng, họ này ổn định dưới mọi phép dịch này. Ta cho $Y$ gồm $x$, $y$ và $2k - 2$ phần tử nhỏ nhất của $[n] \setminus \{x, y\}$.

*Bước 2: mọi thành viên giao nhau bên trong $Y$.* Ta khẳng định rằng
$$ F \cap F' \cap Y \ne \emptyset \quad \text{với mọi } F, F' \in \mathcal{F} . $$ {#eq:sset-meet-in-y}
Giả sử điều này sai, và lấy $F, F'$ với $F \cap F' \cap Y = \emptyset$ sao cho $\lvert F \cap F' \rvert$ nhỏ nhất có thể. Ở đây cho phép $F = F'$. Họ này là họ giao nhau, nên có một phần tử $j \in F \cap F'$, và $j \notin Y$. Vậy mỗi tập trong hai tập $F$ và $F'$ có không quá $k - 1$ phần tử trong $Y$.

Ta tìm một phần tử $i \in Y$ với $i \notin F \cup F'$. Trong Trường hợp 1, phần tử này tồn tại vì $2(k-1) < 2k$. Trong Trường hợp 2, ta muốn $i$ nằm trong $Y \setminus \{x, y\}$, một tập có $2k - 2$ phần tử. Trong số các phần tử của $F$ nằm trong $Y$, có ít nhất một phần tử là $x$ hoặc $y$, và với $F'$ cũng vậy. Vậy có không quá $2(k-2)$ phần tử của $Y \setminus \{x, y\}$ nằm trong $F \cup F'$, và $i$ tồn tại.

Trong cả hai trường hợp, $i < j$, vì $Y$ được tạo từ các phần tử nhỏ nhất, và họ này ổn định dưới $S_{ij}$. Vậy $F'' = (F \setminus \{j\}) \cup \{i\}$ thuộc $\mathcal{F}$. Vì $i \notin F'$, ta có $F'' \cap F' = (F \cap F') \setminus \{j\}$. Tập này nhỏ hơn và không có phần tử nào trong $Y$. Điều này mâu thuẫn với cách chọn $F$ và $F'$.

*Bước 3: các vết.* Với $0 \le i \le k$, gọi $\mathcal{A}_i$ là họ các tập $F \cap Y$ với $F \in \mathcal{F}$ và $\lvert F \cap Y \rvert = i$. Theo @eq:sset-meet-in-y, hai tập bất kỳ trong $\mathcal{A}_0 \cup \dots \cup \mathcal{A}_k$ giao nhau. Ta cần ba cận.

- Ta có $\mathcal{A}_0 = \emptyset$ và $\mathcal{A}_1 = \emptyset$. Thật vậy, nếu $\{z\} \in \mathcal{A}_1$ thì $z$ nằm trong mọi vết, nên nằm trong mọi thành viên của $\mathcal{F}$.
- Ta có $\lvert \mathcal{A}_k \rvert \le \binom{2k-1}{k-1}$. Đây là @thm:sset-ekr cho các tập $k$ phần tử trong tập $Y$ có $2k$ phần tử.
- Với $2 \le i \le k - 1$, ta có $\lvert \mathcal{A}_i \rvert \le \binom{2k-1}{i-1} - \binom{k-1}{i-1}$.

Cận thứ ba có hai trường hợp, và nó hiển nhiên nếu $\mathcal{A}_i$ rỗng. Thứ nhất, giả sử không phần tử nào là chung cho mọi tập trong $\mathcal{A}_i$. Ta dùng giả thiết quy nạp cho các tập $i$ phần tử trong $Y$, tập có $2k > 2i$ phần tử, và được $\lvert \mathcal{A}_i \rvert \le \binom{2k-1}{i-1} - \binom{2k-i-1}{i-1} + 1$. Ở đây $2k - i - 1 \ge k$, và
$$ \binom{2k-i-1}{i-1} \ge \binom{k}{i-1} = \binom{k-1}{i-1} + \binom{k-1}{i-2} \ge \binom{k-1}{i-1} + 1 . $$
Thứ hai, giả sử $z$ là phần tử chung của mọi tập trong $\mathcal{A}_i$. Có một thành viên $F$ của $\mathcal{F}$ không chứa $z$. Đặt $T = F \cap Y$, nên $\lvert T \rvert \le k$. Mỗi tập trong $\mathcal{A}_i$ chứa $z$ và giao với $T$. Trong số các tập $i$ phần tử trong $Y$ chứa $z$, có ít nhất $\binom{2k - 1 - k}{i-1} = \binom{k-1}{i-1}$ tập không giao với $T$. Điều này cho cận cần tìm.

*Bước 4: tổng.* Một thành viên $F$ với $\lvert F \cap Y \rvert = i$ được cho bởi vết của nó và $k - i$ phần tử nằm ngoài $Y$. Cận thứ ba cũng cho $0$ với $i = 1$, và với $i = k$ ta có $\binom{2k-1}{k-1} = \binom{2k-1}{k-1} - \binom{k-1}{k-1} + 1$. Vậy
$$ \lvert \mathcal{F} \rvert \le \sum_{i=1}^{k} \lvert \mathcal{A}_i \rvert \binom{n-2k}{k-i} \le 1 + \sum_{i=1}^{k} \left( \binom{2k-1}{i-1} - \binom{k-1}{i-1} \right) \binom{n-2k}{k-i} . $$
Ta dùng đẳng thức Vandermonde hai lần. Nó cho $\sum_i \binom{2k-1}{i-1} \binom{n-2k}{k-i} = \binom{n-1}{k-1}$ và $\sum_i \binom{k-1}{i-1} \binom{n-2k}{k-i} = \binom{n-k-1}{k-1}$. Đây là @eq:sset-hilton-milner.
:::

## Nhiều hơn một phần tử chung

Điều gì xảy ra nếu hai thành viên bất kỳ phải có ít nhất $t$ phần tử chung? Một ứng viên tự nhiên là họ tất cả các tập $k$ phần tử chứa $[t]$. Họ này không phải lúc nào cũng tốt nhất. Với $0 \le r \le k - t$ thỏa mãn $t + 2r \le n$, đặt
$$ \mathcal{F}_r = \{ F \in \tbinom{[n]}{k} : \lvert F \cap [t + 2r] \rvert \ge t + r \} . $$ {#eq:sset-ak-family}
Hai thành viên của $\mathcal{F}_r$ có ít nhất $2(t + r) - (t + 2r) = t$ phần tử chung trong $[t + 2r]$. Ứng viên thứ nhất là $\mathcal{F}_0$.

::: theorem thm:sset-ahlswede-khachatrian (Ahlswede và Khachatrian, được phát biểu mà không chứng minh)
Cho $1 \le t \le k \le n$, và cho $\mathcal{F}$ là một họ các tập $k$ phần tử trong $[n]$ sao cho hai thành viên bất kỳ có ít nhất $t$ phần tử chung. Khi đó $\lvert \mathcal{F} \rvert$ không quá số lớn nhất trong các số $\lvert \mathcal{F}_r \rvert$ với $0 \le r \le k - t$ và $t + 2r \le n$.
:::

Chứng minh trong [@ahlswedekhachatrian1997] dùng các phép dịch và một lập luận đổi phần tử kiểu mới. Với $t < k < n$, họ $\mathcal{F}_0$ là tốt nhất khi và chỉ khi $n \ge (t+1)(k-t+1)$, và cận trong phạm vi này là của R. M. Wilson [@wilson1984]. Với $t = 1$, điều kiện này là $n \ge 2k$.

::: example ex:sset-ak (Hai phần tử chung)
Cho $n = 8$, $k = 4$ và $t = 2$. Họ $\mathcal{F}_0$ có $\binom{6}{2} = 15$ thành viên. Họ $\mathcal{F}_1$ gồm các tập 4 phần tử có ít nhất 3 phần tử trong $[4]$, và nó có $1 + 4 \cdot 4 = 17$ thành viên. Họ $\mathcal{F}_2$ gồm các tập 4 phần tử trong $[6]$, và nó có 15 thành viên. Vậy kích thước lớn nhất là 17. Ở đây $(t+1)(k-t+1) = 9$, nên $n = 8$ nằm dưới phạm vi của $\mathcal{F}_0$.
:::

::: check chk:sset-hilton-milner
1. Với $k = 2$, @eq:sset-hilton-milner cho biết điều gì?
2. Bước 1 dùng việc $\mathcal{F}$ có kích thước lớn nhất ở đâu?
3. Với $n = 9$, $k = 4$ và $t = 2$, tính $\lvert \mathcal{F}_0 \rvert$ và $\lvert \mathcal{F}_1 \rvert$.
:::
