---
title: "Thể tích của không gian pha không đổi"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/05-hmec-liouville.md
source_hash: "948586c5"
translator: agent
reviewed_by: ""
---

Lấy một đĩa nhỏ gồm các trạng thái của con lắc, và cho mỗi trạng thái chuyển động trong thời gian $t$. Đĩa trở thành một dải dài và cong. @fig:hmec-liouville cho thấy nó tại bốn thời điểm. Dải này có diện tích của đĩa.

::: figure fig:hmec-liouville {fig=c8-hmec-liouville width=0.95}
Một đĩa gồm các trạng thái của con lắc $H = \frac12p^2 - \cos q$ tại các thời điểm $0$, $1.5$, $3$ và $5$. Tâm của nó là $(0, 1.4)$ và bán kính là $0.5$. Các đường cong mảnh là các mức của $H$, và đường đứt nét là đường phân lưu. Các trạng thái có nhiều năng lượng hơn cần nhiều thời gian hơn cho một vòng và tụt lại phía sau, nên miền bị kéo dài ra. Diện tích của nó là $\pi/4$ tại mọi thời điểm.
:::

## Thể tích Liouville

::: definition def:hmec-liouville-volume (Thể tích Liouville) {lean="none: math3-lean có định nghĩa này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $P$ là một không gian pha có số chiều $2n$. Dạng $\omega^n = \omega \wedge \dots \wedge \omega$ không triệt tiêu tại điểm nào, nên nó cho $P$ một định hướng. Khi đó **thể tích Liouville** của một miền compact $D \subseteq P$ là
$$ \operatorname{vol}(D) = \frac{1}{n!}\int_D \omega^n , $$ {#eq:hmec-volume}
với định hướng này, với mỗi $D$ mà tích phân của nó xác định. Trong một bản đồ tự nhiên của $T^*Q$ nó là thể tích $\int_D dq^1 \cdots dq^n\,dp_1 \cdots dp_n$.
:::

Khẳng định cuối là @eq:dfm-canonical: $\omega^n$ là $\pm n!\,dq^1 \wedge \dots \wedge dq^n \wedge dp_1 \wedge \dots \wedge dp_n$, và dấu chỉ cố định định hướng. Thể tích không phụ thuộc vào bản đồ tự nhiên. Một phép đổi $q$ kéo giãn các $p$ theo hệ số nghịch đảo. Với $n = 1$ thể tích là diện tích, và nó có đơn vị của một tác dụng, tức khối lượng nhân bình phương độ dài chia cho thời gian.

## Định lý Liouville

Nếu $H$ phụ thuộc $t$, thì một chuyển động phụ thuộc vào thời điểm nó xuất phát. Ta viết $\Phi_{t,s}(z)$ cho trạng thái tại thời điểm $t$ của chuyển động ở $z$ tại thời điểm $s$. Nếu $H$ không phụ thuộc $t$, thì $\Phi_{t,s} = \Phi_{t-s}$ là dòng. Các chuyển động có thể rời $P$ trong thời gian hữu hạn, nên $\Phi_{t,s}$ xác định trên một tập mở $P_{t,s} \subseteq P$. Nó là một vi phôi lên tập mở $P_{s,t}$, và $\Phi_{t,s} = \Phi_{t,r} \circ \Phi_{r,s}$ trên $P_{t,s}$ với $r$ nằm giữa $s$ và $t$ (@thm:vff-fundamental-flows cho trường $\partial_t + X_H$ trên $\mathbb{R} \times P$).

::: theorem thm:hmec-liouville (Định lý Liouville) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $H$ là một hàm trơn trên một không gian pha $P$ có số chiều $2n$, có thể phụ thuộc $t$. Khi đó

1. $\Phi_{t,s}^*\,\omega = \omega$ trên $P_{t,s}$;
2. $\operatorname{vol}(\Phi_{t,s}(D)) = \operatorname{vol}(D)$ với mỗi miền compact $D \subseteq P_{t,s}$ có thể tích.
:::

::: proof
1. Trên $\mathbb{R} \times P$ lấy trường $Y = \partial_t + X_H$ và $2$-dạng $\Omega = \omega + dH \wedge dt$. Ở đây $\omega$ được kéo lùi từ $P$, và $dH$ chứa số hạng $(\partial H/\partial t)\,dt$. Dòng của $Y$ trong thời gian $t - s$ đưa $(s, z)$ tới $(t, \Phi_{t,s}(z))$. Theo định nghĩa của $X_H$, $i_Y\omega = dH - (\partial H/\partial t)\,dt$. Ngoài ra $dH(Y) = \partial H/\partial t$, vì $dH(X_H) = \omega(X_H, X_H) = 0$. Vậy
    $$ i_Y\Omega = dH - \frac{\partial H}{\partial t}\,dt + \frac{\partial H}{\partial t}\,dt - dH = 0 . $$
    Vì $d\Omega = d\omega + ddH \wedge dt = 0$, công thức Cartan (@thm:dfm-cartan) cho $\mathcal{L}_Y\Omega = d(i_Y\Omega) + i_Yd\Omega = 0$. Theo @thm:tlie-invariance dòng của $Y$ giữ nguyên $\Omega$. Trên các vectơ tiếp xúc với các lát cắt $\{s\} \times P$ và $\{t\} \times P$, dạng $dt$ bằng $0$, và $\Omega$ là $\omega$. Điều này cho $\Phi_{t,s}^*\,\omega = \omega$.
2. Phép kéo lùi tương thích với tích của các dạng, nên $\Phi_{t,s}^*\,\omega^n = \omega^n$. Nói riêng, $\Phi_{t,s}$ bảo toàn định hướng. Theo @thm:stk-integral-well-defined, $\int_{\Phi_{t,s}(D)}\omega^n = \int_D\Phi_{t,s}^*\,\omega^n = \int_D\omega^n$.
:::

Nếu $H$ không chứa $t$, phần 1 là @thm:dfm-hamiltonian-flow. Theo ngôn ngữ ma trận nó được đọc như sau. Theo @eq:hmec-omega, $\omega(a, b) = a \cdot Jb$. Vậy đạo hàm $X = D\Phi_{t,s}(z)$ trong các bản đồ tự nhiên thỏa mãn
$$ X^{\mathsf T}JX = J . $$ {#eq:hmec-symplectic-matrix}
@exr:hmec-liouville chứng minh lại điều này trong $\mathbb{R}^{2n}$, từ phương trình biến phân.

Trong $\mathbb{R}^{2n}$ phần 2 có một chứng minh ngắn hơn. Trường này có [[divergence|độ phân kỳ]] là
$$ \sum_{i=1}^n \Bigl( \frac{\partial}{\partial q^i}\frac{\partial H}{\partial p_i} - \frac{\partial}{\partial p_i}\frac{\partial H}{\partial q^i} \Bigr) = 0 . $$ {#eq:hmec-divergence}
Vậy @prop:dep-volume cho khẳng định với một $H$ không chứa $t$. Chứng minh này cho ít hơn. Với $n > 1$ phần 1 mạnh hơn phần 2: ánh xạ tuyến tính $(q^1, q^2, p_1, p_2) \mapsto (2q^1, \frac12q^2, p_1, p_2)$ có định thức $1$, nhưng nó đưa $\omega$ thành $2\,dq^1 \wedge dp_1 + \frac12\,dq^2 \wedge dp_2$.

Định lý trả lời câu hỏi ở đầu chương này. Với $L = \frac12W(q)v^2$ trên đường thẳng, các chuyển động thỏa mãn $v' = -\frac12(W'/W)v^2$. Trong mặt phẳng của $q$ và $v$ độ phân kỳ là $-(W'/W)v$, nên các diện tích có thể thay đổi ở nơi $W' \ne 0$ và $v \ne 0$. Trong mặt phẳng của $q$ và $p = Wv$ chúng không bao giờ thay đổi.

## Ma sát làm co thể tích

::: proposition prop:hmec-damped (Các hệ tắt dần)
Cho $U$ là một hàm trơn trên một tập mở của $\mathbb{R}^n$, $m > 0$ và $c$ là các hằng số, và
$$ \frac{dq^i}{dt} = \frac{p_i}{m} , \qquad \frac{dp_i}{dt} = -\frac{\partial U}{\partial q^i} - cp_i . $$ {#eq:hmec-damped}
Nếu dòng $\Phi_t$ xác định trên một tập compact đo được Jordan $D$, thì thể tích theo các biến $(q, p)$ thỏa mãn $\operatorname{vol}(\Phi_t(D)) = e^{-nct}\operatorname{vol}(D)$.
:::

::: proof
Các số hạng đầu là các phương trình Hamilton của $\lvert p\rvert^2/(2m) + U$, với độ phân kỳ $0$. Các số hạng $-cp_i$ thêm $-c$ cho mỗi $i$. Vậy độ phân kỳ là hằng số $-nc$, và phần 2 của @prop:dep-volume cho khẳng định.
:::

::: lean prop:hmec-damped
:::

Ở đây $p = mq'$, và lực ma sát là $-cmq'$. Nếu viết nó là $-bq'$, thì $c = b/m$. Với $v = p/m$ thay cho $p$, mọi thể tích thay đổi theo cùng một hệ số $m^{-n}$, nên tỉ số vẫn là $e^{-nct}$. @fig:hmec-damped cho thấy một miền tại bốn thời điểm.

::: figure fig:hmec-damped {fig=c8-hmec-damped width=0.95}
Đĩa của @fig:hmec-liouville dưới các phương trình tắt dần $q' = p$ và $p' = -\sin q - 0.2p$, tại cùng các thời điểm. Diện tích là $e^{-0.2t}\pi/4$. Tại $t = 5$ nó là $e^{-1}\pi/4 = 0.288932$, khoảng $37$ phần trăm của lúc đầu.
:::

Trong @fig:hmec-damped các trạng thái xoắn ốc về phía trạng thái nghỉ, và diện tích dần tới $0$. Không hệ Hamilton nào làm được điều này. Nhưng @ex:hmec-time cho một hàm Hamilton cho cùng các chuyển động đó. Không có mâu thuẫn nào. Động lượng chính tắc ở đó là $e^{ct}mq'$, và theo các biến $(q, e^{ct}mq')$ diện tích không đổi. Theo các biến $(q, mq')$ nó nhỏ hơn theo hệ số $e^{-ct}$, đúng như mệnh đề nói.

## Tính diện tích

Biên của $\Phi_t(D)$ là ảnh của biên của $D$. Vậy chỉ cần mang đi một đường cong kín.

::: algorithm alg:hmec-phase-area (Diện tích của một miền được mang đi)
1. đầu vào: một đường cong kín $\gamma \colon [0, 1] \to \mathbb{R}^2$, một thủ tục cho $\Phi_t$, một số nguyên $N \ge 3$, và một khoảng cách $\delta > 0$
2. tính các điểm $z_i = \Phi_t(\gamma(i/N))$ với $i = 0, \dots, N$, chẳng hạn bằng @alg:foe-rk4
3. chừng nào hai điểm kề nhau còn cách nhau hơn $\delta$, tính ảnh của điểm của $\gamma$ ở chính giữa hai tham số của chúng, và đặt nó vào giữa chúng
4. trả về $\frac12\sum(q_ip_{i+1} - q_{i+1}p_i)$ theo mọi cặp điểm kề nhau trong đa giác khép kín
:::

Bước 4 là công thức dây giày của @prop:shoelace. Bước 3 kết thúc vì $\Phi_t \circ \gamma$ liên tục đều. Kết quả là diện tích của một đa giác, nên nó có sai số ngay cả khi các điểm là chính xác. Mã đặt $d = 0$ để không thêm điểm nào.

```go file=examples/C8/phaseflow/phaseflow.go region=area
var z []Point
var add func(s0, s1 float64, a, b Point)
add = func(s0, s1 float64, a, b Point) {
    if d > 0 && math.Hypot(a[0]-b[0], a[1]-b[1]) > d {
        s := (s0 + s1) / 2
        m := flow(c(s))
        add(s0, s, a, m)
        add(s, s1, m, b)
        return
    }
    z = append(z, a)
}
first := flow(c(0))
a := first
for i := 1; i <= n; i++ {
    b := first
    if i < n {
        b = flow(c(float64(i) / float64(n)))
    }
    add(float64(i-1)/float64(n), float64(i)/float64(n), a, b)
    a = b
}
return z, Shoelace(z)
```

::: example ex:hmec-disk (Một đĩa các trạng thái của con lắc)
Đĩa của @fig:hmec-liouville có diện tích $\pi/4 = 0.785398$. Ta mang $2000$ điểm trên biên của nó đi bằng các bước Runge-Kutta dài khoảng $0.01$. Bảng cho diện tích của đa giác và độ dài của nó.

| $t$ | diện tích | độ dài của biên |
|---|---|---|
| $0$ | $0.785397$ | $3.14$ |
| $1.5$ | $0.785397$ | $3.38$ |
| $3$ | $0.785396$ | $5.42$ |
| $5$ | $0.785394$ | $6.82$ |

Diện tích đúng đến $10^{-5}$, còn biên đã dài hơn gấp đôi. Với $40$ điểm và không làm mịn, diện tích tại $t = 5$ là $0.7744$. Với $\delta = 0.02$ thuật toán thêm điểm cho đến khi có $500$ điểm, và nó tìm được $0.7853$. Diện tích bằng nhau không có nghĩa là miền giữ nguyên hình dạng.
:::

::: check chk:hmec-liouville
1. Tìm dòng của $H = \frac12p^2$ trên mặt phẳng. Nó làm gì với hình vuông $[0, 1] \times [0, 1]$?
2. Dao động tử $mq'' + bq' + kq = 0$ có $m = 2$ và $b = 0.6$. Diện tích trong mặt phẳng của $q$ và $p = mq'$ thay đổi theo hệ số nào trong thời gian $10$?
3. Một ánh xạ tuyến tính của mặt phẳng giữ nguyên mọi diện tích và định hướng của nó. Nó có giữ nguyên $dq \wedge dp$ không?
:::
