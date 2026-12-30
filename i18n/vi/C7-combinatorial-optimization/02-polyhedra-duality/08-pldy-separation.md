---
title: "Tối ưu hóa trên rất nhiều bất đẳng thức"
source: content/C7-combinatorial-optimization/02-polyhedra-duality/08-pldy-separation.md
source_hash: "f81ed074"
translator: agent
reviewed_by: ""
---

Cho $n = 20$, và xét các bất đẳng thức $x(S) \le 20 + 19 + \dots + (21 - |S|)$ với mọi tập khác rỗng $S$ các tọa độ. Có $2^{20} - 1$ bất đẳng thức như thế, hơn một triệu. Có bất đẳng thức nào bị vi phạm tại một điểm $y$ cho trước không? Ta không cần thử tất cả. Hãy sắp xếp các tọa độ của $y$. Trong mọi tập có $k$ phần tử, $k$ tọa độ lớn nhất có tổng lớn nhất. Vậy 20 phép thử là đủ.

Mục này cho thấy một câu trả lời ngắn như thế là đủ để tối ưu hóa.

## Bài toán tách

::: definition def:pldy-separation-problem (Bài toán tách)
Cho $K \subseteq \mathbb{R}^n$ là một tập lồi. **Bài toán tách** của $K$ là: cho một điểm $y \in \mathbb{R}^n$, hãy trả lời rằng $y \in K$, hoặc tìm một hàng $c$ với $cx < cy$ cho mọi $x \in K$. Một *thủ tục tách* của $K$ là một thuật toán giải bài toán này.
:::

::: lean def:pldy-separation-problem
:::

Với một tập lồi đóng, có một hàng như thế cho mỗi $y \notin K$ theo @thm:cvxs-separation. Với một tập đa diện cho bởi một họ bất đẳng thức, một bất đẳng thức bị vi phạm $ax \le \beta < ay$ của họ là một câu trả lời. Thủ tục này thường là một thuật toán tổ hợp. Chẳng hạn, lấy một điểm $x \ge 0$ và các ràng buộc “$x(\delta(U)) \ge 1$ với mỗi tập $U$ chứa $s$ và không chứa $t$”. Chỉ cần một lần tính lát cắt nhỏ nhất giữa $s$ và $t$, với các khả năng thông qua $x$, là tách được chúng.

## Một bước

**Phương pháp ellipsoid** tìm một điểm của $K$ mà chỉ dùng một thủ tục, không dùng gì khác. Nó giữ một ellipsoid chứa $K$ và hỏi thủ tục về tâm $z$ của ellipsoid đó. Nếu $z \notin K$, thì $K$ nằm trong nửa $\{x : cx \le cz\}$ của ellipsoid. Có một ellipsoid mới và nhỏ hơn chứa nửa này.

Cho $M$ là một ma trận đối xứng [[positive-definite|xác định dương]]. *Ellipsoid* có tâm $z$ và ma trận $M$ là
$$ E(z, M) = \{x \in \mathbb{R}^n : (x - z)^{\mathsf{T}} M^{-1} (x - z) \le 1\} . $$
Ta có $M = LL^{\mathsf{T}}$ với một ma trận khả nghịch $L$, và khi đó $E(z, M) = \{z + Lu : |u| \le 1\}$. Vậy một ellipsoid là ảnh của quả cầu đơn vị qua một ánh xạ afin. Quả cầu bán kính $R$ có $M = R^2 I$. @fig:pldy-ellipsoid cho thấy một bước.

::: figure fig:pldy-ellipsoid {fig=c7-pldy-ellipsoid width=0.95}
Một bước trong mặt phẳng. Bên trái: hình tròn đơn vị, nửa hình tròn với $u_1 \ge 0$ (màu nhạt), và elip của bước này (nét đậm) có tâm $(1/3, 0)$ và các bán trục $2/3$ và $2/\sqrt{3}$. Nó đi qua $(1, 0)$ và $(0, \pm 1)$. Bên phải: cũng hình đó sau một ánh xạ afin. Trong cả hai hình, đường nét đứt đi qua tâm cũ. Tam giác là tập $K$ mà ta tìm.
:::

::: lemma lem:pldy-ellipsoid-step (Một bước của phương pháp ellipsoid) {lean="none: không có trong Mathlib"}
Cho $E = E(z, M)$ là một ellipsoid trong $\mathbb{R}^n$ với $n \ge 2$, và cho $c \ne 0$ là một hàng. Đặt
$$ z' = z - \frac{1}{n + 1} \cdot \frac{Mc^{\mathsf{T}}}{\sqrt{cMc^{\mathsf{T}}}}, \qquad M' = \frac{n^2}{n^2 - 1} \left( M - \frac{2}{n + 1} \cdot \frac{Mc^{\mathsf{T}} cM}{cMc^{\mathsf{T}}} \right) . $$
Khi đó $E' = E(z', M')$ là một ellipsoid chứa $\{x \in E : cx \le cz\}$, và
$$ \frac{\operatorname{vol} E'}{\operatorname{vol} E} = \frac{n}{n + 1} \left( \frac{n^2}{n^2 - 1} \right)^{(n-1)/2} \le e^{-1/(2(n+1))} . $$
Với $n = 1$, nửa $\{x \in E : cx \le cz\}$ là một đoạn có độ dài bằng một nửa, và $1/2 \le e^{-1/4}$.
:::

::: proof
*Đưa về quả cầu đơn vị.* Cho $M = LL^{\mathsf{T}}$. Với một ma trận trực giao $U$, ta cũng có $M = (LU)(LU)^{\mathsf{T}}$. Vậy ta có thể xoay $L$ sao cho hàng $cL$ có hướng của $-e_1$: $cL = -\sigma e_1^{\mathsf{T}}$ với $\sigma = |cL| = \sqrt{cMc^{\mathsf{T}}} > 0$. Với $x = z + Lu$ ta có $c(x - z) = cLu = -\sigma u_1$. Vậy nửa của $E$ là ảnh của $\{u : |u| \le 1, \ u_1 \ge 0\}$.

*Ellipsoid cho nửa quả cầu.* Đặt $\alpha = n/(n+1)$ và $s = n/\sqrt{n^2 - 1}$. Lấy ellipsoid có tâm $e_1/(n+1)$, bán trục $\alpha$ theo hướng $e_1$, và các bán trục $s$ theo các hướng còn lại. Cho $|u| \le 1$ và $t = u_1 \ge 0$, nên $0 \le t \le 1$ và $u_2^2 + \dots + u_n^2 \le 1 - t^2$. Điểm $u$ nằm trong ellipsoid mới vì
$$ \begin{aligned} \frac{(n+1)^2}{n^2} \left( t - \frac{1}{n+1} \right)^2 + \frac{n^2 - 1}{n^2} (1 - t^2) &= \frac{((n+1)t - 1)^2 + (n^2 - 1)(1 - t^2)}{n^2} \\ &= 1 - \frac{2(n+1)\, t(1 - t)}{n^2} \le 1 . \end{aligned} $$

*Trở lại.* Ảnh qua $u \mapsto z + Lu$ có tâm $z + Le_1/(n+1)$. Từ $L^{\mathsf{T}} c^{\mathsf{T}} = -\sigma e_1$ ta được $Mc^{\mathsf{T}} = LL^{\mathsf{T}} c^{\mathsf{T}} = -\sigma L e_1$. Vậy $Le_1 = -Mc^{\mathsf{T}}/\sigma$, và tâm là $z'$. Ma trận của ảnh là $L D L^{\mathsf{T}}$, trong đó $D$ là ma trận đường chéo với các phần tử $\alpha^2, s^2, \dots, s^2$. Vì $\alpha^2/s^2 = (n-1)/(n+1) = 1 - 2/(n+1)$,
$$ LDL^{\mathsf{T}} = s^2 \left( LL^{\mathsf{T}} - \frac{2}{n+1} Le_1 (Le_1)^{\mathsf{T}} \right) = M' . $$

*Thể tích.* Ánh xạ này nhân mọi thể tích với $|\det L|$ (@thm:det-volume). Vậy thương cần tìm chính là thương trong trường hợp quả cầu, $\alpha s^{n-1}$. Dùng $1 + t \le e^t$ hai lần: $\alpha = 1 - \frac{1}{n+1} \le e^{-1/(n+1)}$, và $s^2 = 1 + \frac{1}{n^2 - 1} \le e^{1/(n^2-1)}$. Vậy
$$ \alpha\, (s^2)^{(n-1)/2} \le e^{-1/(n+1)} \, e^{1/(2(n+1))} = e^{-1/(2(n+1))} . $$
Với $n = 1$, khẳng định là $1/2 \le e^{-1/4} = 0.7788\dots$, và điều này đúng.
:::

Khi số chiều lớn, thừa số này gần bằng 1:

| $n$ | 1 | 2 | 3 | 10 | 100 |
| --- | --- | --- | --- | --- | --- |
| thừa số | 0.5000 | 0.7698 | 0.8438 | 0.9511 | 0.9950 |
| cận | 0.7788 | 0.8465 | 0.8825 | 0.9556 | 0.9951 |

Nó không phụ thuộc vào $K$, vào $c$ hay vào hình dạng của $E$.

## Phương pháp

::: algorithm alg:pldy-ellipsoid-method (Phương pháp ellipsoid) {lean="none: một chương trình tính với số thực"}
Đầu vào: một bán kính $R$, một giới hạn $N$, và một thủ tục trả lời $y \in K$ hoặc cho một hàng $c \ne 0$ với $cx \le cy$ cho mọi $x \in K$.
1. Đặt $z = 0$ và $M = R^2 I$.
2. Hỏi thủ tục về $z$. Nếu $z \in K$, trả về $z$.
3. Nếu đã làm $N$ bước, dừng lại với câu trả lời “không tìm thấy điểm nào”.
4. Thay $z$ và $M$ bằng $z'$ và $M'$ của @lem:pldy-ellipsoid-step, rồi quay lại bước 2. Với $n = 1$, lấy nửa đoạn.
:::

::: theorem thm:pldy-ellipsoid (Số bước của phương pháp ellipsoid) {lean="none: không có trong Mathlib"}
Cho $K \subseteq \mathbb{R}^n$ là một tập lồi nằm trong quả cầu tâm 0 bán kính $R$, và cho $K$ chứa một quả cầu bán kính $r > 0$. Khi đó @alg:pldy-ellipsoid-method, với phép tính chính xác trên số thực và không có giới hạn $N$, trả về một điểm của $K$ sau nhiều nhất $2n(n+1) \ln(R/r)$ bước.
:::

::: proof
Lúc đầu $K \subseteq E(0, R^2 I)$. Nếu $K \subseteq E$ và tâm $z$ không nằm trong $K$, thì thủ tục cho một hàng $c \ne 0$ với $cx \le cz$ trên $K$. Vậy $K$ nằm trong nửa của $E$, và theo bổ đề thì nằm trong $E'$. Sau $N$ bước, thể tích nhiều nhất bằng $e^{-N/(2(n+1))}$ lần thể tích của quả cầu đầu tiên. Nó ít nhất bằng thể tích của một quả cầu bán kính $r$. Thể tích của các quả cầu tỉ lệ với lũy thừa bậc $n$ của bán kính, nên
$$ r^n \le e^{-N/(2(n+1))} R^n, \qquad \text{do đó} \quad N \le 2n(n+1) \ln \frac{R}{r} . $$
Vậy phương pháp thực hiện nhiều nhất số bước này. Nó chỉ dừng khi có một điểm của $K$.
:::

Nếu ta không biết $K$ có khác rỗng hay không, hãy lấy giới hạn $N = \lfloor 2n(n+1) \ln(R/r) \rfloor$. Khi đó câu trả lời “không tìm thấy điểm nào” chứng minh rằng $K$ không chứa quả cầu nào bán kính $r$. Số bước phụ thuộc vào số chiều và vào $\ln(R/r)$, và *không phụ thuộc vào số bất đẳng thức*. Mỗi bước cần một lần gọi thủ tục và $O(n^2)$ phép tính.

::: example ex:pldy-ellipsoid-run (Bốn bước trong mặt phẳng)
Tìm một điểm của tam giác $x_1 \ge 2$, $x_2 \ge 1$, $2x_1 + x_2 \le 6$, bắt đầu từ hình tròn bán kính $R = 5$. Thủ tục trả về hàng đầu tiên bị vi phạm.

| bước | tâm | diện tích | hàng bị vi phạm |
| --- | --- | --- | --- |
| 0 | $(0, 0)$ | 78.54 | $x_1 \ge 2$ |
| 1 | $(1.667, 0)$ | 60.46 | $x_1 \ge 2$ |
| 2 | $(2.778, 0)$ | 46.54 | $x_2 \ge 1$ |
| 3 | $(2.778, 2.222)$ | 35.83 | $2x_1 + x_2 \le 6$ |
| 4 | $(2.131, 1.252)$ | 27.58 | không có |

Mỗi lần, diện tích giảm theo thừa số 0.7698. Hình tròn lớn nhất trong tam giác có bán kính 0.191, và định lý cho phép $\lfloor 12 \ln(5/0.191) \rfloor = 39$ bước. Phương pháp chỉ cần bốn bước.
:::

## Từ một điểm đến điểm tối ưu

Để tìm điểm tốt nhất của $K$, hãy làm tiếp khi tâm $z$ nằm trong $K$. Ghi lại nó, rồi cắt bằng hàm mục tiêu. Các điểm $x$ tốt hơn thỏa mãn $cx \ge cz$, nên hãy dùng hàng $-c$ cho bước tiếp theo. Thể tích tiếp tục giảm. Sau đủ nhiều bước, không còn phần nào của $K$ có giá trị lớn hơn nhiều so với giá trị tốt nhất đã ghi. Vậy ta được giá trị tối ưu với một sai số nhỏ.

Với dữ liệu hữu tỉ, ta muốn có giá trị tối ưu chính xác trong thời gian đa thức. Việc này cần bổ sung ba điều. Các căn bậc hai được làm tròn, và mỗi ellipsoid được phóng to một chút để nó vẫn chứa $K$. Phải xử lý các tập đa diện không có điểm trong, như tập đa diện của các cặp ghép hoàn hảo của bốn thị trấn. Và từ một xấp xỉ tốt, phải tìm ra giá trị tối ưu chính xác bằng cách làm tròn thành một phân số có mẫu số nhỏ. Cuốn sách của Grötschel, Lovász và Schrijver [@grotschellovaszschrijver1988, Chapters 3 and 6] làm công việc này, còn ta chỉ phát biểu kết quả. Kích thước của dữ liệu hữu tỉ là số bit, như trong Mục 1.2.

::: theorem thm:pldy-gls (Tách và tối ưu hóa, chỉ phát biểu) {lean="none: phát biểu kèm nguồn"}
Lấy một lớp tập đa diện hữu tỉ. Với mỗi $P \subseteq \mathbb{R}^n$ trong lớp, cho trước một số $\varphi$ sao cho $P$ có một mô tả bằng các bất đẳng thức hữu tỉ, mỗi bất đẳng thức có kích thước nhiều nhất $\varphi$. Khi đó các điều sau tương đương.

1. Bài toán tách của $P$ với các điểm hữu tỉ $y$ giải được trong thời gian đa thức theo $n$, $\varphi$ và kích thước của $y$.
2. Với các hàng hữu tỉ $c$, trong thời gian đa thức theo $n$, $\varphi$ và kích thước của $c$, ta tìm được một nghiệm tối ưu của $\max \{cx : x \in P\}$, hoặc trả lời được rằng $P$ rỗng, hoặc rằng giá trị lớn nhất là vô hạn.
:::

Các câu trả lời trong cả hai phần là chính xác. Số bất đẳng thức không đóng vai trò gì. Với đa diện lồi của một bài toán tổ hợp, có các góc với tọa độ 0 và 1, có một $\varphi$ như thế là đa thức theo $n$. Vậy với một lớp các bài toán như thế, *có một thuật toán nhanh tìm tập tốt nhất khi và chỉ khi có một thủ tục tách nhanh cho các đa diện lồi*.

Ta dùng định lý này để biết rằng một bài toán giải được trong thời gian đa thức. Khi một chứng minh của tập sách này phụ thuộc vào nó, bài viết nói rõ điều đó, như trong Mục 9.5. Các thuật toán mà nó cho thì chậm trong thực tế, và với hầu hết các bài toán của tập sách này, ta tìm được những thuật toán tốt hơn. @exr:pldy-polar chứng minh một chiều trong một trường hợp đặc biệt.

::: check chk:pldy-separation
1. Hãy cho một thủ tục tách của hình lập phương $[0, 1]^n$ và một thủ tục tách của quả cầu $|x| \le 1$. Thủ tục thứ hai trả về hàng nào?
2. Trong hình tròn đơn vị, cho $c = (0, 1)$. Tính $z'$ và $M'$ từ các công thức.
3. Tâm $z$ của ellipsoid thỏa mãn mỗi bất đẳng thức của một họ. Phương pháp làm gì, và sẽ ra sao nếu ta muốn cực đại hóa $cx$?
:::
