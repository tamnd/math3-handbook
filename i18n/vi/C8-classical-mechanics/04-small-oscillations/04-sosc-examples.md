---
title: "Các con lắc, một chuỗi và một phân tử"
source: content/C8-classical-mechanics/04-small-oscillations/04-sosc-examples.md
source_hash: "99ad1050"
translator: agent
reviewed_by: ""
---

Trong mỗi hệ của bốn hệ, ta viết $T_0$ và $U_0$, giải $U_0s = \lambda T_0s$, và đọc ra chuyển động.

## Con lắc kép

::: example ex:sosc-double-pendulum (Hai dao động chuẩn của con lắc kép)
Trong các đơn vị của @ex:lagm-double-pendulum các năng lượng là
$$ T = \theta_1'^2 + \tfrac12\theta_2'^2 + \theta_1'\theta_2'\cos(\theta_1 - \theta_2) , \qquad U = -2\cos\theta_1 - \cos\theta_2 . $$
Tại $\theta_1 = \theta_2 = 0$ ta đặt $\cos(\theta_1 - \theta_2) = 1$ trong $T$, và lấy các đạo hàm bậc hai của $U$:
$$ T_0 = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \qquad U_0 = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix} . $$ {#eq:sosc-double-matrices}
Phương trình @eq:sosc-secular là $(2 - 2\lambda)(1 - \lambda) - \lambda^2 = \lambda^2 - 4\lambda + 2 = 0$. Vậy $\lambda = 2 \mp \sqrt2$, cho $\nu_1 = \sqrt{2 - \sqrt2} = 0.765367$ và $\nu_2 = \sqrt{2 + \sqrt2} = 1.847759$.

Với $s = (u, w)$ hàng thứ hai của $U_0s = \lambda T_0s$ nói rằng $w = \lambda(u + w)$. Nó cho $w/u = \lambda/(1 - \lambda)$, bằng $\sqrt2$ với $\lambda = 2 - \sqrt2$ và bằng $-\sqrt2$ với $\lambda = 2 + \sqrt2$. Đây là các kiểu chuyển động của @fig:sosc-opening.

Tỉ số của các tần số là $\nu_2/\nu_1 = 1 + \sqrt2$, một số vô tỉ. Vậy một chuyển động tuyến tính có cả hai dao động chuẩn trong nó không bao giờ lặp lại.
:::

## Hai con lắc và một lò xo yếu

Các hệ có các phần tác động lên nhau là **các dao động tử ghép**. Sự ghép thể hiện ở các phần tử của $T_0$ hoặc $U_0$ nằm ngoài đường chéo.

::: example ex:sosc-beats (Hai con lắc nối bằng một lò xo yếu)
Hai con lắc như nhau có độ dài $\ell$ và khối lượng $m$ treo cạnh nhau trong một mặt phẳng. Một lò xo có độ cứng $k$ nối hai quả nặng, và nó có độ dài tự nhiên khi cả hai hướng thẳng xuống. Với các góc nhỏ $q_1, q_2$, nó bị giãn $\ell(q_2 - q_1)$ đến bậc nhất, nên $U_2 = \frac12mg\ell(q_1^2 + q_2^2) + \frac12k\ell^2(q_2 - q_1)^2$. Ta chia cho $m\ell^2$ và viết $\eta = k/m$. Khi đó $T_0 = I$ và
$$ U_0 = \begin{pmatrix} g/\ell + \eta & -\eta \\ -\eta & g/\ell + \eta \end{pmatrix} , \qquad \nu_1 = \sqrt{g/\ell} , \qquad \nu_2 = \sqrt{g/\ell + 2\eta} , $$
với các hình dạng $(1, 1)$ và $(1, -1)$.

Bây giờ chỉ kéo con lắc thứ nhất đến góc $A$ rồi thả ra. Khi đó $q = \frac{A}{2}(1, 1)\cos\nu_1t + \frac{A}{2}(1, -1)\cos\nu_2t$. Các tổng của cosin trở thành các tích:
$$ q_1 = A\cos\frac{(\nu_2 - \nu_1)t}{2}\cos\frac{(\nu_1 + \nu_2)t}{2} , \qquad q_2 = A\sin\frac{(\nu_2 - \nu_1)t}{2}\sin\frac{(\nu_1 + \nu_2)t}{2} . $$ {#eq:sosc-beats}
Với một lò xo yếu $\nu_2 - \nu_1$ nhỏ. Vậy mỗi con lắc dao động với tần số $\frac12(\nu_1 + \nu_2)$, và biên độ của nó thay đổi chậm.
:::

Những thay đổi chậm này của biên độ là **hiện tượng phách**. Tại thời điểm $\pi/(\nu_2 - \nu_1)$ con lắc thứ nhất gần như đứng yên và con lắc thứ hai đã nhận lấy chuyển động của nó. Sau thời gian $2\pi/(\nu_2 - \nu_1)$, chu kỳ của phách, chuyển động trở lại con lắc thứ nhất. Với $g/\ell = 1$ và $\eta = 0.1$ ta có $\nu_2 = \sqrt{1.2} = 1.095445$. Một lần dao động mất khoảng $6.00$ đơn vị thời gian, và một phách mất $65.83$. @fig:sosc-beats cho thấy năng lượng di chuyển thế nào.

::: figure fig:sosc-beats {fig=c8-sosc-beats width=0.95}
Hai con lắc với một lò xo yếu, $g/\ell = 1$ và $\eta = 0.1$. Chỉ con lắc thứ nhất xuất phát, với $A = 1$. (a) Góc $q_1$ và đường bao chậm của nó. (b) Các năng lượng $\frac12(q_i'^2 + q_i^2)$ của hai con lắc, không có năng lượng của lò xo. Chu kỳ phách là $65.83$.
:::

Năng lượng di chuyển giữa các con lắc, nhưng không di chuyển giữa các dao động chuẩn. Mỗi dao động chuẩn giữ năng lượng của nó, như Mục 4.3 đã cho thấy.

## Một chuỗi khối lượng

Đặt $n$ khối lượng $m$ bằng nhau trên một đường thẳng giữa hai bức tường. Các lò xo có độ cứng $k$ nối các khối lượng kề nhau, và cũng nối khối lượng đầu và khối lượng cuối với các bức tường. Cho $q_j$ là độ dời của khối lượng $j$, và đặt $q_0 = q_{n+1} = 0$. Khi đó
$$ U = \tfrac12k\sum_{j=0}^{n}(q_{j+1} - q_j)^2 , \qquad mq_j'' = k(q_{j-1} - 2q_j + q_{j+1}) . $$ {#eq:sosc-chain}

::: proposition prop:sosc-chain (Chuỗi có hai đầu cố định)
Các tần số chuẩn của chuỗi là
$$ \nu_j = 2\sqrt{\frac{k}{m}}\,\sin\frac{j\pi}{2(n + 1)} , \qquad j = 1, \dots, n , $$ {#eq:sosc-chain-frequencies}
và hình dạng của dao động chuẩn $j$ có các phần tử $\sin\frac{ij\pi}{n + 1}$, $i = 1, \dots, n$.
:::

::: lean prop:sosc-chain
:::

Bạn chứng minh điều này trong @exr:sosc-chain. Các hình dạng là các sóng sin, lấy mẫu tại các khối lượng. Mọi tần số nằm dưới $2\sqrt{k/m}$. Với $j$ cố định và $n$ lớn, chúng gần với $\sqrt{k/m}\,j\pi/(n + 1)$, như đối với một sợi dây đàn.

::: example ex:sosc-chain-five (Năm khối lượng)
Với $n = 5$ và $k/m = 1$ các góc là bội của $\pi/12$, và $\nu_j = 2\sin(j\pi/12)$:

| $j$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| $\nu_j$ | $0.517638$ | $1$ | $1.414214$ | $1.732051$ | $1.931852$ |

Trong dao động chuẩn $2$ các phần tử tỉ lệ với $1, 1, 0, -1, -1$, nên khối lượng ở giữa đứng yên. @fig:sosc-chain cho thấy các tần số với $5$ và với $20$ khối lượng.
:::

::: figure fig:sosc-chain {fig=c8-sosc-chain width=0.85}
Các tần số chuẩn của chuỗi có hai đầu cố định với $k/m = 1$, tính bằng @alg:sosc-normal-modes (các chấm), theo $j/(n + 1)$. Với $n = 5$ và $n = 20$ các chấm nằm trên đường cong $2\sin(\pi x/2)$ (đường liền).
:::

## Một phân tử trên một đường thẳng

::: example ex:sosc-co2 (Cacbon đioxit)
Trong phân tử cacbon đioxit ba nguyên tử nằm trên một đường thẳng, với nguyên tử cacbon ở giữa. Ta chỉ cho phép các chuyển động dọc theo đường thẳng này. Cho các nguyên tử oxy có khối lượng $m$ và nguyên tử cacbon có khối lượng $rm$, với $r = \frac{12}{16}$ từ các số khối. Hai lò xo như nhau có độ cứng $k$ thay cho các liên kết. Theo các độ dời $q_1, q_2, q_3$ và với $k/m = 1$,
$$ T_0 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & r & 0 \\ 0 & 0 & 1 \end{pmatrix} , \qquad U_0 = \begin{pmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{pmatrix} . $$ {#eq:sosc-co2}
Phương trình $\det(U_0 - \lambda T_0) = 0$ là $\lambda(1 - \lambda)(r\lambda - r - 2) = 0$. Vậy $\lambda_1 = 0$, $\lambda_2 = 1$ và $\lambda_3 = 1 + \frac2r = \frac{11}{3}$. Các hình dạng là $(1, 1, 1)$, $(1, 0, -1)$ và $(1, -\frac2r, 1) = (1, -\frac83, 1)$. Tỉ số của hai tần số là $\nu_3/\nu_2 = \sqrt{1 + 2 \cdot 16/12} = 1.914854$. @fig:sosc-co2 cho thấy các dao động này.
:::

::: figure fig:sosc-co2 {fig=c8-sosc-co2 width=0.8}
Ba dao động của mô hình cacbon đioxit trên một đường thẳng, với bình phương $\lambda$ của tần số khi $k/m = 1$. Các đĩa lớn là các nguyên tử oxy và đĩa nhỏ là nguyên tử cacbon. Các mũi tên cho thấy các hình dạng, tất cả với cùng một thang năng lượng $s \cdot T_0s = 1$. Dao động đầu tiên là dao động không.
:::

Dao động không trong @fig:sosc-co2 là chuyển động của cả phân tử dọc theo đường thẳng. Không gì kéo nó trở lại, vì $U$ chỉ phụ thuộc vào các hiệu của các $q_i$. Trong hai dao động còn lại khối tâm đứng yên: $s \cdot T_0(1, 1, 1) = 0$ theo @eq:sosc-orthogonal, và với $s = (u_1, u_2, u_3)$ điều này nói rằng $u_1 + ru_2 + u_3 = 0$. Chương 5 nối những chuyển động như vậy với các hằng số của chuyển động.

::: check chk:sosc-examples
1. Trong dao động chuẩn chậm của con lắc kép, thanh dưới nghiêng nhiều hơn thanh trên. Một chu kỳ dài bao nhiêu giây nếu $\ell = 1$ m và $g = 9.81$ m/s$^2$?
2. Trong @ex:sosc-beats cho cả hai con lắc xuất phát từ trạng thái nghỉ ở cùng một góc $A$. Bạn có thấy phách không?
3. Vì sao chuỗi có hai đầu cố định không có dao động không?
:::
