---
title: Đa tạp tôpô và bản đồ
source: content/G4-manifolds/01-smooth-manifolds/02-smf-charts.md
source_hash: "72d496d1"
translator: agent
reviewed_by: ""
---

Cuốn G1 định nghĩa một [[topological-manifold|đa tạp tôpô]] có số chiều $n$ (@def:ury-manifold). Đó là một không gian $M$ có ba tính chất:

1. $M$ là [[hausdorff-space|Hausdorff]]: hai điểm khác nhau có hai lân cận mở rời nhau;
2. $M$ [[second-countable|đếm được thứ hai]]: tôpô của nó có một cơ sở đếm được;
3. $M$ là Euclid địa phương có số chiều $n$: mỗi điểm $p$ có một lân cận mở $U$ cùng một phép đồng phôi $\varphi \colon U \to \varphi(U)$ lên một tập mở của $\mathbb{R}^n$.

Cặp $(U, \varphi)$ trong điều kiện 3 là một bản đồ, và $U$ là miền của nó. Ta viết $\varphi = (x^1, \dots, x^n)$ cho các tọa độ của một bản đồ, với chỉ số ở trên, và gọi các hàm $x^i \colon U \to \mathbb{R}$ là các hàm tọa độ. Một bản đồ với $p \in U$ là một bản đồ tại $p$, và nó có tâm tại $p$ khi $\varphi(p) = 0$. Một bản đồ tại $p$ cho một bản đồ có tâm tại $p$ sau một phép tịnh tiến của $\mathbb{R}^n$. Mục này xem xét các bản đồ của mặt cầu và lý do của các điều kiện 1 và 2.

## Các bản đồ chiếu nổi của mặt cầu

Cho $N = (0, 0, 1)$ và $S = (0, 0, -1)$ là hai cực của $S^2$. Phép chiếu nổi từ $N$ đưa một điểm $p \ne N$ của mặt cầu tới điểm mà đường thẳng từ $N$ qua $p$ cắt mặt phẳng $z = 0$ (@fig:smf-stereographic). Các điểm của đường thẳng này là $N + s(p - N)$, và tọa độ thứ ba $1 + s(z - 1)$ bằng $0$ tại $s = 1/(1 - z)$. Vậy
$$ \varphi_N(x, y, z) = \frac{(x, y)}{1 - z} , \qquad \varphi_S(x, y, z) = \frac{(x, y)}{1 + z} , $$ {#eq:smf-stereographic}
trong đó $\varphi_S$ là phép chiếu từ $S$, định nghĩa theo cùng cách trên $S^2 \setminus \{ S \}$.

::: figure fig:smf-stereographic {fig=g4-smf-stereographic width=1.0}
(a) Các phép chiếu nổi của một điểm $p$ của mặt cầu từ cực bắc $N$ và từ cực nam $S$ xuống mặt phẳng xích đạo. (b) Thiết diện cắt bởi mặt phẳng qua $N$, $S$ và $p$: hai ảnh nằm trên cùng một tia xuất phát từ $0$, ở các khoảng cách $r$ và $1/r$.
:::

::: example ex:smf-stereographic (Nghịch đảo của bản đồ chiếu nổi)
Ta kiểm tra rằng $\varphi_N$ là một phép đồng phôi từ $U_N = S^2 \setminus \{ N \}$ lên $\mathbb{R}^2$, với nghịch đảo
$$ \varphi_N^{-1}(\mathbf{u}) = \frac{\big( 2u^1, \ 2u^2, \ \lVert \mathbf{u} \rVert^2 - 1 \big)}{\lVert \mathbf{u} \rVert^2 + 1} . $$ {#eq:smf-stereo-inverse}
Gọi vế phải là $\sigma(\mathbf{u})$ và viết $s = \lVert \mathbf{u} \rVert^2$. Điểm $\sigma(\mathbf{u})$ nằm trên mặt cầu, vì $4s + (s - 1)^2 = (s + 1)^2$, và tọa độ thứ ba $(s - 1)/(s + 1)$ của nó nhỏ hơn $1$. Hai tọa độ đầu của nó là $2\mathbf{u}/(s + 1)$, và $1 - (s - 1)/(s + 1) = 2/(s + 1)$, nên $\varphi_N(\sigma(\mathbf{u})) = \mathbf{u}$.

Theo thứ tự ngược lại, cho $p = (x, y, z) \in U_N$ và $\mathbf{u} = \varphi_N(p)$. Khi đó $s = (x^2 + y^2)/(1 - z)^2 = (1 - z^2)/(1 - z)^2 = (1 + z)/(1 - z)$. Vậy $s + 1 = 2/(1 - z)$ và $s - 1 = 2z/(1 - z)$, và $\sigma(\mathbf{u}) = (x, y, z)$. Cả hai ánh xạ đều liên tục, vì chúng là thương của các đa thức với mẫu khác $0$. Vậy $\varphi_N$ là một phép đồng phôi. Cùng phép tính đó với $z$ thay bởi $-z$ áp dụng được cho $\varphi_S$. Cuốn G1 làm trường hợp đường tròn trong @prop:tmap-stereographic.
:::

Hai bản đồ $(U_N, \varphi_N)$ và $(U_S, \varphi_S)$ phủ $S^2$. Vậy $S^2$ là Euclid địa phương có số chiều $2$. Nó Hausdorff và đếm được thứ hai vì là một không gian con của $\mathbb{R}^3$. Vậy $S^2$ là một đa tạp tôpô có số chiều $2$. Tương tự, các phép chiếu nổi của $S^n \subseteq \mathbb{R}^{n+1}$ từ hai cực $(0, \dots, 0, \pm 1)$ là các bản đồ lên $\mathbb{R}^n$, cho bởi cùng các công thức với $(x^1, \dots, x^n)$ thay cho $(x, y)$.

## Vì sao cần Hausdorff

Mọi không gian con của $\mathbb{R}^N$ đều Hausdorff. Các không gian dựng bằng cách dán thì có thể không như vậy. Cuốn G1 dựng đường thẳng có hai gốc $L$ bằng cách dán hai bản sao của $\mathbb{R}$ tại mỗi điểm $x \ne 0$ (@prop:spq-two-origins). Viết $0_1$ và $0_2$ cho hai gốc. Các tập $U_1 = L \setminus \{ 0_2 \}$ và $U_2 = L \setminus \{ 0_1 \}$ là mở, và mỗi tập là một bản sao của $\mathbb{R}$. Vậy $L$ là Euclid địa phương có số chiều $1$, và nó đếm được thứ hai. Nhưng mỗi lân cận của $0_1$ đều giao mỗi lân cận của $0_2$, và dãy $1/n$ hội tụ về cả hai gốc (@fig:smf-two-origins).

::: figure fig:smf-two-origins {fig=g4-smf-two-origins width=0.85}
Đường thẳng có hai gốc. Các điểm $1, \frac12, \frac13, \dots$ hội tụ về $0_1$ và về $0_2$. Mỗi bản đồ $U_1$ và $U_2$ chứa một gốc, và cùng nhau chúng phủ đường thẳng.
:::

Một giới hạn không duy nhất phá hỏng nhiều điều của giải tích. Một hàm trên $L$ bằng $0$ tại $0_1$, bằng $1$ tại $0_2$ và liên tục ở những chỗ khác thì không thể liên tục tại cả hai gốc. Các chương sau dựng những đối tượng toàn cục, như một mêtric hay một tích phân, bằng cách dán các mảnh địa phương. Các phép dựng này cần giới hạn là duy nhất, và cần các tập compact là đóng. Theo G1, điều kiện 1 cho cả hai điều đó.

## Vì sao cần đếm được thứ hai

Đường thẳng dài của G1 (@prop:metz-long-line) là Hausdorff, và mỗi điểm của nó có một lân cận đồng phôi với một khoảng mở của $\mathbb{R}$. Nó quá dài để có một cơ sở đếm được. Cuốn G1 chứng minh rằng nó không khả mêtric và không paracompact. Một đa tạp tôpô, nhờ điều kiện 2, là paracompact, và nó có các phân hoạch đơn vị (@thm:ury-partition). Chương 4 dựng các phân hoạch đơn vị trơn trên mọi đa tạp trơn, và nhiều phép dựng của cuốn sách này cần đến chúng. Đường thẳng dài không có các phân hoạch như vậy, và điều kiện 2 loại nó ra.

Điều kiện 2 còn có một công dụng thứ hai. Một không gian đếm được thứ hai có nhiều nhất đếm được thành phần liên thông, và mỗi tập mở của nó cũng vậy. Một tập không đếm được với tôpô rời rạc là Euclid địa phương có số chiều $0$, Hausdorff và không đếm được thứ hai. Điều kiện 2 cũng loại nó ra, và vì thế loại ra hợp rời của không đếm được đường thẳng.

## Số chiều

Số $n$ trong điều kiện 3 là số chiều của $M$. Liệu một không gian khác rỗng có thể có các bản đồ lên các tập mở của $\mathbb{R}^n$ và của $\mathbb{R}^m$ với $m \ne n$ không? Một tập mở khác rỗng của $\mathbb{R}^n$ và một tập mở khác rỗng của $\mathbb{R}^m$ không bao giờ đồng phôi khi $m \ne n$. Đây là tính bất biến của số chiều, một định lý của Brouwer [@brouwer1911b]. Chứng minh của nó cho các tập mở cần các công cụ của tôpô đại số, và cuốn G5 chứng minh nó. Với đa tạp trơn, câu hỏi dễ hơn. Chương 2 chứng minh rằng một vi phôi giữa các tập mở của $\mathbb{R}^n$ và $\mathbb{R}^m$ buộc $m = n$, nhờ quy tắc dây chuyền. Vậy số chiều của một đa tạp trơn được định nghĩa đúng đắn, và ta viết $\dim M = n$. Ta gọi một đa tạp có số chiều $n$ là một $n$-đa tạp.

::: check chk:smf-charts
1. Tìm $\varphi_N(0, 0.6, 0.8)$ và $\varphi_S(0, 0.6, 0.8)$, và kiểm tra rằng điểm thứ hai bằng điểm thứ nhất chia cho bình phương độ dài của nó.
2. Tìm $\varphi_N^{-1}(1, 0)$ và $\varphi_N^{-1}(0, 0)$.
3. Hợp của hai trục tọa độ trong $\mathbb{R}^2$, với tôpô con, có là Euclid địa phương có số chiều $1$ không? Hãy xét gốc tọa độ.
:::
