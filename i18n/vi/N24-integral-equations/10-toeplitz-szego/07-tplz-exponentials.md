---
title: "Định thức của bốn hàm mũ"
source: content/N24-integral-equations/10-toeplitz-szego/07-tplz-exponentials.md
source_hash: "63115063"
translator: agent
reviewed_by: ""
---

Mục này nói về hai toán tử bị chặn $X$ và $Y$ trên một không gian Hilbert phức khả li $H$, và về tích $e^{-X} e^{Y} e^{X} e^{-Y}$. Nếu $X$ và $Y$ giao hoán, thì tích này là $I$. Nếu chúng không giao hoán, thì tích đo xem chúng khác trường hợp giao hoán bao nhiêu. Ta tính định thức của tích này. Trong mục tiếp theo, $X$ và $Y$ là các toán tử Toeplitz, và định thức ấy là hằng số trong định lý giới hạn mạnh.

Như trong @sec:fdet-trace-class, một toán tử lớp vết là một tích $UV$ của hai toán tử Hilbert-Schmidt, trong đó không gian ở giữa hai nhân tử có thể là một không gian khác. Một tổng hữu hạn của các tích như vậy lại là một tích như vậy. Nếu $T$ là một toán tử lớp vết và $C$ bị chặn, thì $CT$ và $TC$ là các toán tử lớp vết, và $\operatorname{tr} CT = \operatorname{tr} TC$.

Với các ma trận, định thức của $e^{-X} e^{Y} e^{X} e^{-Y}$ bằng 1, vì các định thức của $e^X$ và $e^{-X}$ triệt tiêu nhau. Vết của $YX - XY$ bằng 0. Trong một không gian vô hạn chiều, vết này có thể khác 0, ngay cả khi $YX - XY$ có hạng hữu hạn (@pit:fdet-commutator).

::: theorem thm:tplz-exponentials (Định thức của bốn hàm mũ) {lean="none: thư viện không có định thức của toán tử trên không gian vô hạn chiều"}
Cho $X$ và $Y$ là các toán tử bị chặn trên $H$, và giả sử $YX - XY$ là một tổng hữu hạn của các tích của hai toán tử Hilbert-Schmidt. Khi đó $e^{-X} e^{Y} e^{X} e^{-Y} - I$ là một tích của hai toán tử Hilbert-Schmidt, và
$$ \det \big( e^{-X} e^{Y} e^{X} e^{-Y} \big) = e^{\operatorname{tr} (YX - XY)} . $$ {#eq:tplz-exponentials}
:::

J. William Helton và Roger Howe đã nghiên cứu các định thức và các vết như vậy [@heltonhowe1973], và Torsten Ehrhardt đã mở rộng công thức này [@ehrhardt2003]. Ý tưởng của chứng minh là đặt một tham số $t$ trước $X$. Khi đó lôgarit của định thức hóa ra là tuyến tính theo $t$. Để dùng quy tắc cho đạo hàm của một định thức, ta cần các nhân tử phụ thuộc vào $t$ một cách khả vi. Đó là nội dung của bổ đề sau.

::: lemma lem:tplz-commutator (Hoán tử với một hàm mũ) {lean="none: thư viện không có iđêan các toán tử lớp vết"}
Cho $W$ và $X$ là các toán tử bị chặn trên $H$ sao cho $WX - XW = UV$ với các toán tử Hilbert-Schmidt $V : H \to H'$ và $U : H' \to H$. Khi đó có một không gian Hilbert $K$, một toán tử Hilbert-Schmidt $\mathcal{V} : H \to K$ và các toán tử Hilbert-Schmidt $\mathcal{U}(t) : K \to H$ với $t \in \mathbb{R}$ sao cho
$$ W e^{tX} - e^{tX} W = \mathcal{U}(t) \, \mathcal{V} , $$ {#eq:tplz-commutator}
và $\mathcal{U}(t)$ khả vi theo chuẩn Hilbert-Schmidt.
:::

::: proof
Với $n \ge 1$, ta chuyển $W$ lần lượt qua từng nhân tử của $X^n$:
$$ W X^n - X^n W = \sum_{i + j = n - 1} X^i (WX - XW) X^j = \sum_{i + j = n - 1} X^i \, U V X^j . $$
Ta nhân với $\frac{t^n}{n!}$ rồi lấy tổng theo $n$. Ta được
$$ W e^{tX} - e^{tX} W = \sum_{i, j \ge 0} \frac{t^{i+j+1}}{(i+j+1)!} \, X^i \, U V X^j . $$ {#eq:tplz-commutator-series}
Gọi $K$ là tổng trực tiếp của đếm được bản sao của $H'$, mỗi cặp $(i, j)$ ứng với một bản sao. Ta chia nhân tử $\frac{1}{(i+j+1)!}$ cho hai toán tử:
$$ \mathcal{V} x = \Big( \frac{1}{\sqrt{i! \, j!}} \, V X^j x \Big)_{i, j} , \qquad \mathcal{U}(t) (y_{ij}) = \sum_{i, j} t^{i+j+1} \, \frac{\sqrt{i! \, j!}}{(i+j+1)!} \, X^i U y_{ij} . $$
Tích của chúng là vế phải của @eq:tplz-commutator-series. Bình phương của các chuẩn Hilbert-Schmidt của các khối được cộng lại với nhau. Với $\mathcal{V}$, ta được một số không vượt quá $\lVert V \rVert_{\mathrm{HS}}^2 \sum_{i, j} \frac{\lVert X \rVert^{2j}}{i! \, j!} < \infty$.

Với $\mathcal{U}(t)$, ta gom các khối có $i + j + 1 = n$. Ta được $\mathcal{U}(t) = \sum_{n \ge 1} t^n \, \mathcal{U}_n$. Đặt $c = \max(1, \lVert X \rVert)$. Có $n$ khối, và $i! \, j! \le (n-1)!$. Vậy
$$ \lVert \mathcal{U}_n \rVert_{\mathrm{HS}}^2 \le n \cdot \frac{(n-1)!}{(n!)^2} \, c^{2n} \, \lVert U \rVert_{\mathrm{HS}}^2 = \frac{c^{2n}}{n!} \, \lVert U \rVert_{\mathrm{HS}}^2 . $$
Chuỗi lũy thừa $\sum_n t^n \, \mathcal{U}_n$ và chuỗi các đạo hàm của nó hội tụ theo chuẩn Hilbert-Schmidt với mỗi $t$. Các toán tử Hilbert-Schmidt từ $K$ đến $H$ với chuẩn này lập thành một không gian Hilbert, nên tổng tồn tại, và ta có thể lấy đạo hàm từng số hạng.
:::

::: proof (Chứng minh của @thm:tplz-exponentials)
*Bước 1: một hàm của $t$.* Ta dùng bổ đề với $Y$ ở vị trí của $X$ và $X$ ở vị trí của $W$. Hoán tử $XY - YX$ là một toán tử lớp vết. Vậy với $s \in \mathbb{R}$,
$$ X e^{sY} - e^{sY} X = \mathcal{U}_1(s) \, \mathcal{V}_1 $$ {#eq:tplz-step-one}
trong đó $\mathcal{U}_1$ khả vi. Nói riêng, $R = e^Y X - X e^Y$ là một toán tử lớp vết. Bây giờ ta dùng bổ đề cho $W = e^Y$ và $X$. Ta được $e^Y e^{tX} - e^{tX} e^Y = \mathcal{U}(t) \mathcal{V}$. Vậy
$$ A(t) = e^{-tX} e^{Y} e^{tX} e^{-Y} = I + e^{-tX} \, \mathcal{U}(t) \cdot \mathcal{V} \, e^{-Y} . $$
Cả hai nhân tử đứng sau $I$ đều là toán tử Hilbert-Schmidt. Nhân tử thứ nhất khả vi theo $t$, và nhân tử thứ hai không phụ thuộc vào $t$. Với $t = 1$, đây là khẳng định thứ nhất.

*Bước 2: đạo hàm.* Đặt $f(t) = \det A(t)$, nên $f(0) = 1$. Toán tử $A(t)$ khả nghịch, nên $f(t) \ne 0$, và theo phần 5 của @thm:fdet-trace-class-determinant,
$$ \frac{f'(t)}{f(t)} = \operatorname{tr} \big( A(t)^{-1} A'(t) \big) . $$
Vì $X$ giao hoán với $e^{tX}$, quy tắc đạo hàm của tích cho
$$ A'(t) = e^{-tX} \big( e^Y X - X e^Y \big) e^{tX} e^{-Y} = e^{-tX} R \, e^{tX} e^{-Y} . $$
Với $A(t)^{-1} = e^{Y} e^{-tX} e^{-Y} e^{tX}$, ta được
$$ A(t)^{-1} A'(t) = \big( e^{Y} e^{-tX} \big) \, e^{-Y} R \, \big( e^{tX} e^{-Y} \big) . $$
Toán tử $e^{-Y} R$ là một toán tử lớp vết, còn hai toán tử trong ngoặc bị chặn và là nghịch đảo của nhau. Vậy vết là $\operatorname{tr}(e^{-Y} R)$. Vết này không phụ thuộc vào $t$. Do đó $f(t) = e^{t \operatorname{tr}(e^{-Y} R)}$, và
$$ \det \big( e^{-X} e^{Y} e^{X} e^{-Y} \big) = f(1) = e^{\operatorname{tr} (X - e^{-Y} X e^{Y})} . $$

*Bước 3: vết.* Còn phải chỉ ra rằng $\operatorname{tr} (X - e^{-Y} X e^{Y}) = \operatorname{tr}(YX - XY)$. Đặt $g(s) = X - e^{-sY} X e^{sY}$. Theo @eq:tplz-step-one, $g(s) = - e^{-sY} \, \mathcal{U}_1(s) \cdot \mathcal{V}_1$. Nhân tử thứ nhất khả vi theo chuẩn Hilbert-Schmidt. Theo cận cho vết trong @prop:fdet-trace, $\operatorname{tr} g(s)$ khả vi, và đạo hàm của nó là vết của $g'(s)$. Quy tắc đạo hàm của tích cho
$$ g'(s) = e^{-sY} (YX - XY) \, e^{sY} , \qquad \operatorname{tr} g'(s) = \operatorname{tr} (YX - XY) . $$
Vì $g(0) = 0$, ta có $\operatorname{tr} g(1) = \operatorname{tr}(YX - XY)$.
:::

Trong bước 2, quy tắc $\operatorname{tr} CT = \operatorname{tr} TC$ được áp dụng cho toán tử lớp vết $e^{-Y} R$ và các toán tử bị chặn. Ta không thể dùng quy tắc này cho chính $\operatorname{tr}(YX - XY)$ để kết luận rằng vết này bằng 0, vì $X$ và $Y$ chỉ bị chặn.

::: example ex:tplz-four-shifts (Hàm mũ của hai toán tử dịch)
Cho $X = S$ là toán tử dịch phải trên $H^2$ và $Y = S^*$. Khi đó $YX - XY = S^* S - S S^*$ là phép chiếu lên các hàm hằng. Đây là một toán tử có hạng 1 với vết 1. Định lý cho
$$ \det \big( e^{-S} e^{S^*} e^{S} e^{-S^*} \big) = e . $$
Nếu ta thay $S$ bằng góc $S_n = T_n(z)$ của nó, thì định thức bằng 1 với mỗi $n$. Hoán tử $S_n^* S_n - S_n S_n^*$ có các phần tử trên đường chéo là $1, 0, \dots, 0, -1$. Phần tử đầu tiên là phần tử của toán tử vô hạn. Phần tử cuối cùng $-1$ sinh ra do việc cắt, và nó làm cho vết bằng 0. Khi $n$ tăng, phần tử này lùi ra xa, và trong giới hạn thì nó bị mất.
:::

Vậy ta không được cắt riêng từng nhân tử trong bốn nhân tử. Nếu trước hết ta nhân bốn toán tử vô hạn rồi mới cắt, thì các định thức hội tụ tới $e$ theo phần 1 của @thm:fdet-trace-class-determinant. Mục tiếp theo chỉ ra rằng các số này là các định thức Toeplitz của ký hiệu $e^{z + 1/z}$.

::: check chk:tplz-exponentials
1. Định lý nói gì về định thức của $e^{-Y} e^{X} e^{Y} e^{-X}$? Hãy kiểm tra rằng điều này phù hợp với các phần 2 và 3 của @thm:fdet-trace-class-determinant.
2. Tính định thức với $X = xS$ và $Y = yS^*$, trong đó $x$ và $y$ là các số phức.
3. Cho $X$ và $Y$ là các toán tử Hilbert-Schmidt. Chỉ ra rằng định thức bằng 1.
:::
