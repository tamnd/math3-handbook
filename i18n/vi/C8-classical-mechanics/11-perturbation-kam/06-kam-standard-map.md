---
title: "Rôto bị kích"
source: content/C8-classical-mechanics/11-perturbation-kam/06-kam-standard-map.md
source_hash: "35a83d4e"
translator: agent
reviewed_by: ""
---

Hệ đơn giản nhất mà trong đó ta thấy được định lý KAM là một bánh xe nhận một cú kích trong mỗi đơn vị thời gian. Chuyển động của nó từ cú kích này đến cú kích sau là một ánh xạ tường minh của mặt phẳng. Vài dòng mã cho thấy các xuyến, các đảo và hỗn loạn.

## Từ các cú kích đến một ánh xạ

::: definition def:kam-kicked-rotor (Rôto bị kích)
Ta gọi là **rôto bị kích** với độ mạnh của cú kích $K \ge 0$ hệ có góc $q$, động lượng $p$ và hàm Hamilton
$$ H = \frac{p^2}2 + K\cos q\sum_{m \in \mathbb{Z}}\delta(t - m) . $$ {#eq:kam-rotor-hamiltonian}
Giữa các cú kích $p$ không đổi và $q$ tăng với tốc độ $p$. Tại mỗi cú kích $p$ nhảy một lượng $K\sin q$.
:::

::: lean def:kam-kicked-rotor
:::

Cho $(q, p)$ là trạng thái ngay trước một cú kích. Khi đó trạng thái ngay trước cú kích tiếp theo là
$$ p' = p + K\sin q , \qquad q' = q + p' , $$ {#eq:kam-rotor}
với $q$ modulo $2\pi$. Trong mục này một dấu phẩy trên $q$ hoặc $p$ chỉ ảnh chứ không chỉ một đạo hàm. Với $K = 0$ mỗi đường tròn $p = \text{const}$ là bất biến, và các điểm trên nó quay một góc $p$. Vậy $p$ là tác dụng và cũng là tần số, còn nhiễu có cỡ $K$.

Ánh xạ @eq:kam-rotor không mới trong tập này. Với $p = \sqrt K\,P$ nó là phương pháp Euler symplectic của @def:cano-symplectic-euler với bước $\sqrt K$ cho con lắc $\frac12P^2 + \cos q$. Với $K$ nhỏ phương pháp bám sát con lắc. Ánh xạ cũng giao hoán với $p \mapsto p + 2\pi$. Vậy bức tranh lặp lại với chu kỳ $2\pi$ theo $p$.

::: algorithm alg:kam-rotor (Quỹ đạo của rôto bị kích)
*Đầu vào:* $K$, một điểm xuất phát $(q, p)$ và số cú kích $N$.

1. Đặt $M = \begin{pmatrix}1 & 0\\0 & 1\end{pmatrix}$ và $r = \lvert p\rvert$.
2. Lặp $N$ lần: nhân $M$ từ bên trái với $\begin{pmatrix}1 + K\cos q & 1\\K\cos q & 1\end{pmatrix}$. Sau đó cộng $K\sin q$ vào $p$, cộng $p$ mới vào $q$, và thay $r$ bằng $\max(r, \lvert p\rvert)$.

*Đầu ra:* điểm cuối cùng, đạo hàm $M$ của ánh xạ lặp $N$ lần trong các biến $(q, p)$, và $r$.
:::

```go file=examples/C8/kam/kam.go region=rotor
j := [2][2]float64{{1, 0}, {0, 1}}
top := math.Abs(p)
for i := 0; i < n; i++ {
    c := k * math.Cos(q)
    p += k * math.Sin(q)
    q = math.Mod(q+p, 2*math.Pi)
    for s := 0; s < 2; s++ {
        j[1][s] += c * j[0][s]
        j[0][s] += j[1][s]
    }
    top = math.Max(top, math.Abs(p))
}
return q, p, j, top
```

## Vì sao các lát cắt giữ nguyên diện tích

::: proposition prop:kam-section-area (Diện tích được giữ nguyên)
1. Ánh xạ @eq:kam-rotor có định thức $1$ tại mỗi điểm.
2. Cho $n = 1$, và cho $H(q, p, t)$ có chu kỳ $T$ theo $t$. Ánh xạ đưa trạng thái tại thời điểm $0$ đến trạng thái tại thời điểm $T$ giữ nguyên $dq \wedge dp$.
3. Cho $H(q, p)$ có hai bậc tự do. Trên mặt $q^2 = c$, $H = E$, tại các điểm có $\partial H/\partial p_2 > 0$, dùng các tọa độ $(q^1, p_1)$. Ánh xạ quay về của dòng trên mặt này giữ nguyên $dq^1 \wedge dp_1$, ở nơi nó xác định.
:::

::: lean prop:kam-section-area
:::

Bạn chứng minh điều này trong @exr:kam-section-area. Khẳng định 3 là lý do vì sao mặt cắt Poincaré, @def:pbt-poincare-map, lại hữu ích như vậy trong cơ học. Một mặt năng lượng có số chiều ba trở thành một ánh xạ của một miền phẳng, và một xuyến bất biến trở thành một đường cong bất biến.

## Các hình vẽ cho thấy gì

Các điểm bất động của @eq:kam-rotor trên mặt trụ có $p \in 2\pi\mathbb{Z}$ và $q = 0$ hoặc $q = \pi$. Tại $q = 0$ đạo hàm có vết $2 + K$, nên điểm này là một điểm yên ngựa với $K > 0$. Tại $q = \pi$ vết là $2 - K$, nên điểm này là eliptic với $0 < K < 4$. Bạn kiểm tra điều này trong @exr:kam-fixed-points.

Quanh điểm eliptic có các đường cong kín với $K$ nhỏ, và @fig:kam-rotor-small cho thấy chúng.

::: figure fig:kam-rotor-small {fig=c8-kam-rotor-small width=0.7}
Rôto bị kích với $K = 0.5$, với $40$ điểm xuất phát. Quanh $(\pi, 0)$ là các đường cong kín, tức đảo chính. Ở phía trên và phía dưới, các đường tròn đi vòng quanh mặt trụ. Các đảo nhỏ hơn nằm ở $p = \pm\pi$. Hai đường cong màu nhấn là các đường tròn có tần số vàng.
:::

::: example ex:kam-portraits (Ba độ mạnh của cú kích)
*Các cú kích yếu,* $K = 0.5$. Phần lớn các quỹ đạo nằm trên các đường cong, như trong @fig:kam-rotor-small. Quỹ đạo từ $(0.1, 0)$ xuất phát gần điểm yên ngựa. Trong $100\,000$ cú kích giá trị $\lvert p\rvert$ lớn nhất của nó ở giữa $1.44$ và $1.47$. Nó không thể cắt qua các đường tròn đi vòng quanh mặt trụ.

*Các cú kích vừa,* $K = 0.97$. Đây là @fig:kam-opening. Các dải hỗn loạn đã lớn lên quanh các điểm yên ngựa, và vài đường tròn vẫn ngăn cách chúng.

*Các cú kích mạnh,* $K = 2$. Đây là @fig:kam-rotor-large. Không đường tròn nào đi vòng quanh mặt trụ. Quỹ đạo từ $(0.1, 0)$ leo lên, và sau $100\,000$ cú kích giá trị $\lvert p\rvert$ lớn nhất của nó lớn hơn $50$ trong lần chạy của chúng tôi. Giá trị chính xác không có ý nghĩa, vì hai quỹ đạo xuất phát cách nhau $10^{-9}$ thì cách nhau hơn $1$ sau $40$ cú kích. Với $K = 0.5$ hai quỹ đạo ấy vẫn cách nhau không quá $10^{-6}$ sau $40$ cú kích.
:::

::: figure fig:kam-rotor-large {fig=c8-kam-rotor-large width=0.7}
Rôto bị kích với $K = 2$. Một quỹ đạo lấp đầy miền xám. Các đảo trắng là những miền mà nó không bao giờ đi vào, và vài quỹ đạo bên trong chúng được vẽ bằng màu nhấn. Động lượng trở nên lớn, và hình vẽ cho thấy nó modulo $2\pi$.
:::

Một đường tròn bất biến đi vòng quanh mặt trụ là một bức tường. Các bản sao của nó qua $p \mapsto p + 2\pi$ cũng là các bức tường. Ánh xạ liên tục và giữ đầu trên của mặt trụ ở phía trên, nên một quỹ đạo ở giữa hai bức tường thì ở lại đó. Với nhiều bậc tự do hơn lập luận này sai, và ta trở lại với nó trong @sec:kam-resonances.

## Định lý của Moser

::: theorem thm:kam-twist (Định lý xoắn) {lean="none: sách trích dẫn định lý mà không chứng minh, và Mathlib không có nó"}
Cho $\alpha \colon [a, b] \to \mathbb{R}$ trơn với $\alpha' \ne 0$, và cho
$$ f_\varepsilon(\theta, r) = \bigl( \theta + \alpha(r) + \varepsilon F(\theta, r) , \; r + \varepsilon G(\theta, r) \bigr) $$ {#eq:kam-twist}
với $F$ và $G$ trơn và có chu kỳ $2\pi$ theo $\theta$. Chúng cũng có thể phụ thuộc trơn vào $\varepsilon$. Giả sử mỗi đường cong kín đi vòng quanh hình vành khăn và gần một đường tròn $r = \text{const}$ gặp ảnh của nó qua $f_\varepsilon$. Cho $\beta$ nằm hẳn giữa $\alpha(a)$ và $\alpha(b)$, và cho $(\beta, 2\pi)$ là Diophantus. Khi đó với $\varepsilon > 0$ nhỏ tồn tại một đường cong kín bất biến đi vòng quanh hình vành khăn, gần $\alpha(r) = \beta$, mà trên đó $f_\varepsilon$ là một phép quay góc $\beta$ trong một góc thích hợp.
:::

Moser chứng minh điều này năm 1962 [@moser1962], và chỉ cần $F$ và $G$ có đủ nhiều đạo hàm. Ở đây ta không chứng minh nó. Điều kiện về các đường cong kín thay cho cấu trúc Hamilton. Nó đúng với rôto bị kích. Trung bình của $K\sin q$ là $0$, nên một đường cong đi vòng quanh mặt trụ và ảnh của nó có cùng diện tích ở phía dưới, và chúng phải gặp nhau. Với $\alpha(p) = p$ và $\varepsilon = K$ định lý cho vô hạn đường tròn bất biến với $K$ nhỏ.

::: example ex:kam-forced (Một rôto bị cưỡng bức vẫn bị chặn)
Cho $H = \frac12p^2 + \varepsilon U(q, t)$, trong đó $U$ trơn và có chu kỳ $2\pi$ theo $q$ và theo $t$. Ánh xạ của trạng thái từ thời điểm $0$ đến thời điểm $2\pi$ là
$$ q' = q + 2\pi p + O(\varepsilon) , \qquad p' = p + O(\varepsilon) . $$ {#eq:kam-forced}
Nó có dạng @eq:kam-twist với $\alpha(p) = 2\pi p$. Nó giữ nguyên diện tích theo @prop:kam-section-area. Động lượng thay đổi với tốc độ $-\varepsilon\,\partial U/\partial q$, và trung bình của tốc độ này theo $q$ là $0$. Cũng như với rôto bị kích, một đường cong đi vòng quanh mặt trụ có cùng diện tích ở phía dưới như ảnh của nó. Vậy với $\varepsilon$ nhỏ có các đường tròn bất biến trong mỗi dải $m \le p \le m + 1$ với $\lvert m\rvert \le M$. Một quỹ đạo xuất phát với $\lvert p\rvert \le M - 1$ ở lại giữa hai đường tròn như vậy, và $p$ bị chặn với mọi thời gian. Cận @eq:kam-trivial thì cho phép một sự tăng không giới hạn.
:::

$K$ có thể lớn đến đâu? Greene nghiên cứu đường tròn có tần số vàng. Bằng tính toán số ông tìm thấy rằng nó vỡ tại $K \approx 0.971635$, và không đường tròn nào khác tồn tại lâu hơn [@greene1979]. Đây không phải là một định lý. Người ta đã chứng minh rằng không có đường tròn nào đi vòng quanh mặt trụ với $K > 4/3$ [@mather1984], và với sự trợ giúp của máy tính thì với $K > 63/64$ [@mackay1985].

::: check chk:kam-standard-map
1. Tính ba cú kích đầu tiên từ $(q, p) = (\pi/2, 0)$ với $K = \pi/2$.
2. Vì sao $q = \pi$, $p = 2\pi$ là một điểm bất động trên mặt trụ nhưng không phải là một điểm nghỉ của bánh xe?
3. Với $K$ nào điểm bất động $(\pi, 0)$ có các trị riêng phức với góc $\pi/2$?
:::
