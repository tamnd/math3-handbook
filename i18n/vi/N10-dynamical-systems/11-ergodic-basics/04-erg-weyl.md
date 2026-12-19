---
title: Sự phân bố đều
source: content/N10-dynamical-systems/11-ergodic-basics/04-erg-weyl.md
source_hash: "0423902b"
translator: agent
reviewed_by: ""
---

Lấy $x = 0$ trong @thm:erg-rotation. Các điểm $n\alpha \bmod 1$ lấp đầy đường tròn một cách đều đặn, như @fig:erg-rotation cho thấy với $\alpha$ vàng. Mười điểm cắt đường tròn thành các cung có ba độ dài $0.0557$, $0.0902$ và $0.1459$, và độ dài lớn nhất là tổng của hai độ dài kia. Hai trăm điểm để lại các cung dài $0.0031$, $0.0050$ và $0.0081$. Không cung nào dài hơn nhiều so với các cung khác, và mỗi cung của đường tròn nhận được phần điểm của nó.

::: figure fig:erg-rotation {fig=n10-erg-rotation panels=2 width=1.0}
Các điểm $k\alpha \bmod 1$, $\alpha = \frac{\sqrt5 - 1}{2}$, trên đường tròn. (a)~$k = 0, \ldots, 9$, ghi nhãn theo $k$; các cung giữa các điểm kề nhau có ba độ dài $0.0557$, $0.0902$ và $0.1459$. (b)~$k = 0, \ldots, 199$; các cung có độ dài $0.0031$, $0.0050$ và $0.0081$.
:::

::: definition def:erg-equidistributed (Dãy phân bố đều)
Một dãy $x_1, x_2, \ldots$ trong $[0, 1)$ là **phân bố đều** khi với mọi $0 \le a < b \le 1$
$$ \frac{\#\{ n \le N : a \le x_n < b \}}{N} \to b - a \qquad (N \to \infty) . $$
Một dãy thực là phân bố đều modulo $1$ khi các phần lẻ của nó phân bố đều.
:::

::: theorem thm:erg-weyl (Tiêu chuẩn Weyl)
Với một dãy $x_1, x_2, \ldots$ trong $[0, 1)$, các điều sau là tương đương.
1. Dãy phân bố đều.
2. $\frac1N \sum_{n=1}^N \varphi(x_n) \to \int_0^1 \varphi \, dx$ với mọi $\varphi \in C(\mathbb{S})$.
3. $\frac1N \sum_{n=1}^N e^{2\pi i k x_n} \to 0$ với mọi số nguyên $k \ne 0$.
:::

::: proof
(1) kéo theo (2). Theo @thm:heine-cantor, $\varphi$ liên tục đều trên $[0, 1]$. Cho $\varepsilon > 0$, chọn $m$ sao cho $|\varphi(x) - \varphi(y)| < \varepsilon$ khi $|x - y| \le 1/m$. Hàm bậc thang $g$ bằng $\varphi(j/m)$ trên $[j/m, (j+1)/m)$ thỏa mãn $|\varphi - g| < \varepsilon$. Theo (1) và tính tuyến tính, các trung bình của $g$ dọc theo dãy dần tới $\int_0^1 g \, dx$, số này cách $\int_0^1 \varphi \, dx$ không quá $\varepsilon$. Vậy từ một lúc nào đó, các trung bình của $\varphi$ cách $\int_0^1 \varphi \, dx$ không quá $2\varepsilon$.

(2) kéo theo (3). Áp dụng (2) cho $\cos 2\pi k x$ và $\sin 2\pi k x$, các hàm có tích phân bằng $0$.

(3) kéo theo (1). Theo (3) và tính tuyến tính, (2) đúng với mọi đa thức lượng giác. Lập luận trù mật của @thm:erg-rotation mở rộng nó cho mọi $\varphi \in C(\mathbb{S})$. Bây giờ cố định $0 \le a < b \le 1$ và $\delta > 0$. Trên đường tròn có các hàm liên tục $g^- \le \mathbf{1}_{[a, b)} \le g^+$, tuyến tính trên các cung ngắn, như sau. Cho $g^+ = 1$ trên $[a, b]$ và bằng $0$ tại khoảng cách $\ge \delta$ tới đoạn đó. Cho $g^- = 1$ trên $[a + \delta, b - \delta]$ và bằng $0$ ngoài $(a, b)$. Lấy $g^- = 0$ khi $b - a \le 2\delta$. Khi đó $\int g^+ \le b - a + \delta$ và $\int g^- \ge b - a - 2\delta$. Tỉ số đếm của (1) nằm giữa các trung bình của $g^-$ và của $g^+$, nên các giới hạn của nó nằm trong $[b - a - 2\delta, b - a + \delta]$, với mọi $\delta$.
:::

Theo @eq:erg-rotation-sum, các tổng trong (3) với $x_n = n\alpha$ có giá trị tuyệt đối không quá $1/(N |\sin \pi k \alpha|)$. Vậy $n\alpha$ phân bố đều modulo $1$ với mọi $\alpha$ vô tỉ, đó là định lý của Bohl, Sierpiński và Weyl. Với $\alpha = p/q$ hữu tỉ thì không: mọi điểm đều nằm trong $\{0, \frac1q, \ldots, \frac{q-1}q\}$.

Một dãy hữu hạn lấp đầy $[0, 1)$ đều đến mức nào? Độ lệch sao của $x_1, \ldots, x_N$ là
$$ D_N^* = \sup_{0 < t \le 1} \Bigl| \frac{\#\{ n \le N : x_n < t \}}{N} - t \Bigr| . $$ {#eq:erg-discrepancy}
Một dãy phân bố đều đúng khi $D_N^* \to 0$. Hàm đếm đơn điệu theo $t$, nên chỉ cần kiểm soát $t = j/m$ với một $m$ cố định, với cái giá $1/m$. Việc sắp xếp tính được $D_N^*$. Cho $x_{(1)} \le \cdots \le x_{(N)}$ là các điểm đã sắp xếp. Giữa hai điểm, số đếm không đổi còn $t$ tăng, nên cận trên đúng được tiến tới tại chính các điểm:
$$ D_N^* = \max_{1 \le i \le N} \max\Bigl( \frac iN - x_{(i)} , \ x_{(i)} - \frac{i - 1}N \Bigr) . $$ {#eq:erg-sorted}
Mỗi giá trị lớn nhất bên trong ít nhất bằng $\frac1{2N}$, nên luôn có $D_N^* \ge \frac1{2N}$, với dấu bằng khi các điểm là các trung điểm $x_{(i)} = \frac{2i - 1}{2N}$.

::: algorithm alg:erg-discrepancy (Độ lệch sao bằng cách sắp xếp)
1. đầu vào: các điểm $x_1, \ldots, x_N$ trong $[0, 1)$
2. sắp xếp chúng thành $x_{(1)} \le \cdots \le x_{(N)}$
3. $D \leftarrow 0$; với $i = 1, \ldots, N$: $D \leftarrow \max\bigl(D, \frac iN - x_{(i)}, x_{(i)} - \frac{i-1}N\bigr)$
4. trả về $D$
:::

Hàm `Discrepancy` của gói `ergodic` làm theo thuật toán, trong $O(N \log N)$ bước.

```go file=examples/N10/ergodic/ergodic.go region=discrepancy
s := append([]float64(nil), xs...)
sort.Float64s(s)
n := float64(len(s))
d := 0.0
for i, x := range s { // x is x_(i+1)
    d = math.Max(d, math.Max(float64(i+1)/n-x, x-float64(i)/n))
}
return d
```

Một khoảng trống dài buộc độ lệch phải lớn. Nếu không có điểm nào nằm trong một cung có độ dài $g$ giữa $x_{(i)}$ và $x_{(i+1)}$, thì hiệu trong @eq:erg-discrepancy thay đổi một lượng $g$ qua cung đó, nên nó ít nhất bằng $g/2$ tại một đầu mút. Cung đi qua $0$ cho cùng chặn này, vì $D_N^* \ge \max(x_{(1)}, 1 - x_{(N)})$. Vậy $D_N^* \ge g_{\max}/2$. Theo định lý ba khoảng cách (@prop:rotn-three-distance), các điểm $k\alpha$, $k = 0, \ldots, N - 1$, cắt đường tròn thành các cung có nhiều nhất ba độ dài. Với $\alpha$ vàng và mọi $N \le 3000$, các phép thử kiểm tra định lý này và $D_N^* \ge g_{\max}/2$. Chúng cũng kiểm tra @eq:erg-sorted với định nghĩa, cho $\alpha = \sqrt2$.

Với $\alpha$ vàng và $k = 0, \ldots, N - 1$, mã cho $D_N^* = 0.10983$, $0.020776$, $0.0013475$, $0.00029076$ và $0.000026133$ tại $N = 10, 10^2, \ldots, 10^5$. Tỉ số $N D_N^* / \log N$ nằm giữa $0.19$ và $0.48$. Với $\alpha = \sqrt2$ và $N = 10^5$, độ lệch là $0.000028207$. @fig:erg-weyl bắt đầu tại $n = 1$ thay vì $0$, điều này cho $3.01 \times 10^{-5}$ với $\alpha$ vàng tại $N = 10^5$. Chặn $D_N^* \le C \log N / N$ đúng với mọi $\alpha$ có liên phân số với các thương riêng bị chặn [@kuipers1974, Chapter 2].

::: figure fig:erg-weyl {fig=n10-erg-weyl panels=1 width=1.0}
Độ lệch sao $D_N^*$ của $x_1, \ldots, x_N$ theo $N$ trên các trục logarit. Các dãy là $n\alpha$ và $n^2\alpha$ modulo $1$ với $\alpha = \frac{\sqrt5 - 1}2$, và các phần lẻ của $\sqrt n$. Các đường nét đứt là $1/N$ và $1/\sqrt N$. Tại $N = 10^5$ ba giá trị là $3.01 \times 10^{-5}$, $0.0016006$ và $0.00316$.
:::

@fig:erg-weyl so sánh ba dãy. Dãy $n^2 \alpha$ phân bố đều modulo $1$ với $\alpha$ vô tỉ, và ta phác thảo lý do. Bất đẳng thức van der Corput chặn $|\frac1N \sum_{n \le N} u_n|^2$, với $|u_n| \le 1$, bởi các trung bình theo $h \le H$ của $\frac1N \sum_n u_{n+h} \overline{u_n}$, cộng thêm một số hạng cỡ $1/H$. Với $u_n = e^{2\pi i k n^2 \alpha}$, các tích là $e^{2\pi i k (2hn\alpha + h^2 \alpha)}$, một dãy tuyến tính theo $n$. Các trung bình của chúng dần tới $0$ theo trường hợp của $n\alpha$, và (3) của @thm:erg-weyl được suy ra. Chi tiết có trong [@kuipers1974, Chapter 1].

Các phần lẻ của $\sqrt n$ cũng phân bố đều, bằng một phép đếm giữa các số chính phương liên tiếp (@exr:erg-sqrt-n). Trong @fig:erg-weyl độ lệch của chúng giảm như $1/\sqrt N$, với $\sqrt N D_N^*$ nằm giữa $0.8$ và $1.1$, chậm hơn nhiều so với $n\alpha$. Các giá trị của $\sqrt n - m$ với $m^2 \le n < (m + 1)^2$ quét qua $[0, 1)$ một lần, nhưng mỗi lần quét đều bắt đầu tại $0$. $\lfloor \sqrt N \rfloor$ số chính phương cho các điểm tại $0$, nên $D_N^* \ge \lfloor \sqrt N \rfloor / N$, và $D_N^*$ tính được bằng đúng chặn này tại $N = 10, 10^2, \ldots, 10^5$. Sự phân bố đều không nói gì về tốc độ.

::: check chk:erg-weyl
1. Tính $D_3^*$ cho các điểm $0$, $\frac13$, $\frac23$ bằng @eq:erg-sorted.
2. Dãy $x_n = \frac1n$ có phân bố đều không? Kiểm tra điều kiện 3 của @thm:erg-weyl.
3. Vì sao @eq:erg-sorted không cần các điểm phân biệt?
:::
