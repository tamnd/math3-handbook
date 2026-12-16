---
title: Định lý Picard-Lindelöf
source: content/N3-real-analysis/08-contractions/04-cmap-picard.md
source_hash: "a9ec3eaf"
translator: agent
reviewed_by: ""
---

N1 đã chứng minh định lý Picard-Lindelöf cho một phương trình, trên một đoạn có thể ngắn hơn nhiều so với đoạn mà $f$ được cho trên đó (@thm:picard-lindelof). Mục này chứng minh định lý cho các hệ, trên toàn bộ đoạn, như điểm bất động của một ánh xạ co.

Trên $\mathbb{R}^n$, ta dùng chuẩn max $|y| = \max_i |y_i|$. Mọi chuẩn trên $\mathbb{R}^n$ đều tương đương (@prop:nsp-norms-equivalent), nên một điều kiện Lipschitz với một chuẩn cho một điều kiện Lipschitz với mỗi chuẩn khác, với một hằng số khác. Cho $f \colon [a, b] \times \mathbb{R}^n \to \mathbb{R}^n$ liên tục, và cho $f$ thỏa mãn một [điều kiện Lipschitz]{.idx} theo $y$ với hằng số $L$:
$$ |f(t, y) - f(t, z)| \le L \, |y - z| \qquad \text{với mọi } t \in [a, b] \text{ và } y, z \in \mathbb{R}^n . $$ {#eq:cmap-lipschitz}
Bài toán giá trị ban đầu đòi một ánh xạ khả vi $y \colon [a, b] \to \mathbb{R}^n$ với
$$ y'(t) = f(t, y(t)) \quad (a \le t \le b) , \qquad y(a) = y_0 . $$ {#eq:cmap-ivp}

## Phương trình tích phân

Không gian $C([a, b], \mathbb{R}^n)$ các ánh xạ liên tục $[a, b] \to \mathbb{R}^n$, với chuẩn $\lVert y \rVert_\infty = \max_t |y(t)|$, là một không gian Banach. Một dãy trong đó hội tụ đều khi và chỉ khi mỗi tọa độ hội tụ đều, và $C[a, b]$ đầy đủ theo @thm:nsp-ck-banach. Tích phân của một ánh xạ $v \colon [a, b] \to \mathbb{R}^n$ là vectơ các tích phân của các tọa độ của nó. Với chuẩn max, $\big| \int_a^t v \big| \le \int_a^t |v|$, xét từng tọa độ.

Một ánh xạ liên tục $y$ là nghiệm của @eq:cmap-ivp khi và chỉ khi
$$ y(t) = y_0 + \int_a^t f(s, y(s)) \, ds \qquad (a \le t \le b) . $$ {#eq:cmap-ivp-integral}
Đây là @lem:ode-integral-equation của N1, áp dụng cho từng tọa độ. Vậy các nghiệm là các điểm bất động của toán tử Picard $\Phi$, toán tử này biến $y \in C([a, b], \mathbb{R}^n)$ thành ánh xạ
$$ \Phi y(t) = y_0 + \int_a^t f(s, y(s)) \, ds . $$
Ánh xạ $s \mapsto f(s, y(s))$ liên tục, nên $\Phi y$ liên tục theo @thm:ftc-first. Các bước lặp $\Phi^k y_0$ của ánh xạ hằng $y_0$ là các bước lặp Picard của N1.

Với hai ánh xạ $y$ và $z$, @eq:cmap-lipschitz cho
$$ |\Phi y(t) - \Phi z(t)| \le \int_a^t L \, |y(s) - z(s)| \, ds \le L (t - a) \lVert y - z \rVert_\infty . $$ {#eq:cmap-picard-difference}
Vậy $\Phi$ là một ánh xạ co với chuẩn max khi $L(b - a) < 1$. Trên một đoạn dài hơn, lập luận này không còn đúng, và cận @eq:cmap-picard-difference cho thấy lý do: hiệu của các ảnh tăng theo $t - a$. Một chuẩn tính các giá trị gần $b$ nhẹ hơn các giá trị gần $a$ sẽ hấp thụ sự tăng này.

## Một chuẩn có trọng

::: definition def:cmap-weighted-norm (Chuẩn có trọng)
Cho $K \ge 0$. **Chuẩn sup có trọng** trên $C([a, b], \mathbb{R}^n)$ với số mũ $K$ là
$$ \lVert y \rVert_K = \max_{a \le t \le b} e^{-K(t - a)} \, |y(t)| . $$
:::

Trọng dương và liên tục, nên $\lVert \cdot \rVert_K$ là một chuẩn. Trọng nằm giữa $e^{-K(b - a)}$ và $1$, nên
$$ e^{-K(b - a)} \lVert y \rVert_\infty \le \lVert y \rVert_K \le \lVert y \rVert_\infty . $$ {#eq:cmap-weighted-equivalent}
Hai chuẩn này tương đương (@def:nsp-equivalent-norms). Chúng có cùng các dãy Cauchy và cùng các giới hạn, nên $C([a, b], \mathbb{R}^n)$ cũng là một không gian Banach với $\lVert \cdot \rVert_K$. @fig:cmap-weighted-norm cho thấy trọng tác động thế nào lên một hàm tăng như một hàm mũ.

::: figure fig:cmap-weighted-norm {fig=n3-cmap-weighted-norm width=0.65}
Hàm $u(t) = e^t - 1 - t$ trên $[0, 2]$, trọng $e^{-2t}$ và tích $e^{-2t} u(t)$. Chuẩn max của $u$ là $e^2 - 3 \approx 4.39$, tại đầu mút $t = 2$. Chuẩn có trọng với $K = 2$ là giá trị lớn nhất $0.10$ của tích, gần $t = 1.26$. Trọng tính các giá trị gần $t = 2$ nhẹ hơn nhiều so với các giá trị gần $t = 0$.
:::

::: theorem thm:cmap-picard-lindelof (Định lý Picard-Lindelöf)
Cho $f \colon [a, b] \times \mathbb{R}^n \to \mathbb{R}^n$ liên tục và thỏa mãn điều kiện Lipschitz @eq:cmap-lipschitz. Khi đó với mỗi $y_0 \in \mathbb{R}^n$, bài toán giá trị ban đầu @eq:cmap-ivp có đúng một nghiệm trên $[a, b]$. Các bước lặp Picard hội tụ đều về nghiệm đó trên $[a, b]$.
:::

::: proof
Nếu $L = 0$, thì $f$ không phụ thuộc vào $y$, và $\Phi y$ là cùng một ánh xạ với mọi $y$. Ánh xạ này là nghiệm. Cho $L > 0$ và $K = 2L$. Với $y, z \in C([a, b], \mathbb{R}^n)$ và $a \le s \le b$, định nghĩa của chuẩn có trọng cho $|y(s) - z(s)| \le e^{K(s - a)} \lVert y - z \rVert_K$. Vậy với $a \le t \le b$,
$$ |\Phi y(t) - \Phi z(t)| \le L \lVert y - z \rVert_K \int_a^t e^{K(s - a)} \, ds \le \frac{L}{K} \, e^{K(t - a)} \lVert y - z \rVert_K . $$
Nhân với $e^{-K(t - a)}$ và lấy giá trị lớn nhất theo $t$: $\lVert \Phi y - \Phi z \rVert_K \le \tfrac12 \lVert y - z \rVert_K$. Vậy $\Phi$ là một ánh xạ co của một không gian đầy đủ, và @thm:cmap-banach cho đúng một điểm bất động $y$. Các bước lặp $\Phi^k y_0$ hội tụ về $y$ theo $\lVert \cdot \rVert_K$, và do đó hội tụ đều, theo @eq:cmap-weighted-equivalent. Các điểm bất động của $\Phi$ là các nghiệm của @eq:cmap-ivp.
:::

Chứng minh cho cận $\lVert \Phi^k y_0 - y \rVert_K \le 2^{1-k} \lVert \Phi y_0 - y_0 \rVert_K$ từ @eq:cmap-apriori. Theo @eq:cmap-weighted-equivalent, sai số đều nhiều nhất là $e^{2L(b - a)}$ nhân với cận này. Thừa số này lớn trên một đoạn dài, nhưng nó không phụ thuộc vào $k$.

Một hệ tuyến tính $y' = A(t) y + g(t)$, với các phần tử ma trận liên tục và $g$ liên tục, thỏa mãn @eq:cmap-lipschitz trên $[a, b]$ với $L = \max_t \lVert A(t) \rVert$. Vậy một hệ tuyến tính có nghiệm trên mỗi đoạn mà ở đó các hệ số của nó liên tục. Điều tương tự đúng với mỗi $f$ có đạo hàm riêng theo $y$ bị chặn, chẳng hạn vế phải $(y_2, -\sin y_1)$ của con lắc.

::: example ex:cmap-picard-gauss (Các bước lặp Picard của $y' = -2ty$)
Lấy $y' = -2ty$, $y(0) = 1$ trên $[0, \tfrac32]$, với $L = 3$. Các bước lặp từ $\varphi_0 = 1$ là
$$ \varphi_1(t) = 1 - t^2 , \qquad \varphi_2(t) = 1 - t^2 + \frac{t^4}{2} , \qquad \varphi_k(t) = \sum_{j=0}^{k} \frac{(-t^2)^j}{j!} , $$
theo quy nạp. Chúng hội tụ về $e^{-t^2}$, là nghiệm. @fig:cmap-picard-iterates cho thấy chúng tốt ở gần $0$ trước. Tại $t = \tfrac32$, các giá trị $\varphi_1, \dots, \varphi_6$ xấp xỉ $-1.25$, $1.28$, $-0.62$, $0.45$, $-0.03$ và $0.15$, trong khi $e^{-9/4} \approx 0.105$.
:::

::: figure fig:cmap-picard-iterates {fig=n3-cmap-picard-iterates width=0.65}
Các bước lặp Picard $\varphi_1, \dots, \varphi_5$ của $y' = -2ty$, $y(0) = 1$ trên $[0, \tfrac32]$, và nghiệm $e^{-t^2}$. Gần $t = 0$, các bước lặp khớp với nghiệm ngay lập tức. Gần $t = \tfrac32$, chúng dao động sang cả hai phía của nghiệm, và biên độ dao động co lại như các số hạng của chuỗi của $e^{-t^2}$.
:::

## Định lý địa phương

Điều kiện Lipschitz @eq:cmap-lipschitz với mọi $y \in \mathbb{R}^n$ là một đòi hỏi mạnh. Hàm $f(t, y) = y^2$ không thỏa mãn nó, và nghiệm $1/(1 - t)$ của $y' = y^2$, $y(0) = 1$ không tồn tại trên $[0, 1]$. N1 đã tìm ra phát biểu đúng: một điều kiện Lipschitz gần giá trị ban đầu cho một nghiệm trên một đoạn ngắn. Chuẩn có trọng chứng minh điều này trong vài dòng.

::: theorem thm:cmap-picard-local (Sự tồn tại và duy nhất địa phương)
Cho $\alpha, r > 0$, cho $B = \{ y \in \mathbb{R}^n : |y - y_0| \le r \}$, và cho $f \colon [a, a + \alpha] \times B \to \mathbb{R}^n$ liên tục. Cho $|f| \le M$ trên tập này với một số $M > 0$, và cho $f$ thỏa mãn @eq:cmap-lipschitz với $y, z \in B$. Đặt $h = \min(\alpha, r/M)$. Khi đó bài toán @eq:cmap-ivp có đúng một nghiệm $y$ trên $[a, a + h]$ với các giá trị trong $B$.
:::

::: proof
Cho $F$ là tập các ánh xạ liên tục $y \colon [a, a + h] \to B$. Giới hạn đều của các ánh xạ vào tập đóng $B$ có các giá trị trong $B$, nên $F$ là một tập đóng của $C([a, a + h], \mathbb{R}^n)$. Theo @thm:cmpl-closed-subspace, nó đầy đủ, cả với $\lVert \cdot \rVert_K$. Với $y \in F$, $|\Phi y(t) - y_0| \le M(t - a) \le Mh \le r$, nên $\Phi$ biến $F$ vào $F$. Ước lượng trong chứng minh của @thm:cmap-picard-lindelof, với $K = 2L$, cho thấy $\Phi$ là một ánh xạ co của $F$.
:::

Với phép đổi biến $t \mapsto 2a - t$, định lý cũng cho một nghiệm trên $[a - h, a]$. Cận $h \le r/M$ giữ các bước lặp trong $B$, nơi $f$ được xác định: một ánh xạ có tốc độ nhiều nhất là $M$ cần thời gian $r/M$ để rời khỏi $B$. Với $y' = y^2$, $y(0) = 1$, cách chọn $\alpha = r = 1$ cho $M = 4$, $L = 4$ và $h = \tfrac14$.

## Phép lặp Picard trên một lưới

Máy tính không lưu được một hàm, nhưng nó lưu được các giá trị của hàm trên một lưới, và công thức hình thang của N1 tính tích phân của chúng (@thm:trapezoidal-error). Thuật toán sau chạy phép lặp Picard trên một lưới. Nó dừng theo cận hậu nghiệm của @prop:cmap-a-posteriori trong chuẩn có trọng.

::: algorithm alg:cmap-picard (Phép lặp Picard trên một lưới)
1. cho $f$ với một hằng số Lipschitz $L > 0$ theo $y$, một đoạn $[a, b]$, một giá trị $y_0$, một số ô $m$ và một sai số cho phép $\tau$
2. đặt $h = (b - a)/m$, $t_i = a + ih$, $K = 2L$ và $q = \tfrac12 L h \coth(Lh)$, và dừng nếu $q \ge 1$
3. đặt $y_i = y_0$ với $i = 0, \dots, m$
4. lặp lại
5. | đặt $z_0 = y_0$ và $z_i = z_{i-1} + \tfrac{h}{2} \big( f(t_{i-1}, y_{i-1}) + f(t_i, y_i) \big)$ với $i = 1, \dots, m$
6. | đặt $\delta = \max_i e^{-K(t_i - a)} |z_i - y_i|$, rồi đặt $y_i = z_i$ với mọi $i$
7. cho đến khi $q \delta / (1 - q) \le \tau$
8. trả về $y_0, \dots, y_m$
:::

Bước 5 là một ánh xạ co của các vectơ $(y_0, \dots, y_m)$ với chuẩn max có trọng, với hằng số $q$. Tổng của $e^{K(t_j - a)}$ theo công thức hình thang lớn hơn tích phân của nó một thừa số $Lh \coth(Lh)$, và thừa số này cho $q$ thay cho $\tfrac12$ (@exr:cmap-grid-constant). Với $Lh \le \tfrac12$, nó cho $q < 0.55$. Khi trả về, khoảng cách có trọng từ $y$ tới điểm bất động của bước 5 nhiều nhất là $\tau$. Điểm bất động đó là phương pháp hình thang cho phương trình vi phân, và sai số của nó có cấp $h^2$.

```go file=examples/N3/picard/picard.go region=step
z := make([][]float64, m+1)
z[0] = append([]float64(nil), y0...)
prev := f(t[0], y[0])
delta := 0.0
for i := 1; i <= m; i++ {
    cur := f(t[i], y[i])
    z[i] = make([]float64, len(y0))
    for c := range y0 {
        z[i][c] = z[i-1][c] + h/2*(prev[c]+cur[c])
        w := math.Exp(-k * (t[i] - a))
        delta = math.Max(delta, w*math.Abs(z[i][c]-y[i][c]))
    }
    prev = cur
}
y = z
```

Với $y' = y$ trên $[0, 1]$, $m = 1000$ ô và $\tau = 10^{-10}$, chương trình dừng sau 13 bước, và giá trị của nó tại $1$ lệch khỏi $e$ một lượng $2.3 \times 10^{-7}$. Với hệ $y_1' = y_2$, $y_2' = -y_1$ và với $y' = -2ty$, các phép thử so sánh kết quả với các nghiệm chính xác.

::: check chk:cmap-picard
1. Tìm một hằng số Lipschitz theo $y$ cho $f(t, y) = t \sin y + \cos t$ trên $[0, 2] \times \mathbb{R}$. Phương trình $y' = f(t, y)$, $y(0) = 0$ có nghiệm trên $[0, 2]$ không?
2. Với $f(t, y) = y$ trên $[0, 3]$, $\Phi$ có là một ánh xạ co với chuẩn max không? Với $\lVert \cdot \rVert_2$ thì sao?
3. Tìm $\lVert y \rVert_1$ với $y(t) = e^t$ trên $[0, 1]$, và với $y(t) = t$ trên $[0, 2]$.
:::
