---
title: Số chiều của các tập hút
source: content/N10-dynamical-systems/10-chaos/07-chao-dimension.md
source_hash: "e1a94299"
translator: agent
reviewed_by: ""
---

Tập hút Hénon có diện tích $0$, nhưng nó lại nhiều hơn một đường cong. Một số chiều nằm giữa $1$ và $2$ mô tả nó. Ý tưởng là đếm xem tập cần bao nhiêu hộp cạnh $\varepsilon$. Một đoạn thẳng cần khoảng $\varepsilon^{-1}$ hộp, một hình vuông khoảng $\varepsilon^{-2}$, và một tập có số chiều $D$ khoảng $\varepsilon^{-D}$.

::: definition def:chao-box-dimension (Số chiều đếm hộp)
Cho $X \subseteq \mathbb{R}^d$ bị chặn và khác rỗng, và cho $N(\varepsilon)$ là số nhỏ nhất các hình lập phương cạnh $\varepsilon$ phủ $X$. Nếu giới hạn
$$ \dim_B X = \lim_{\varepsilon \to 0} \frac{\log N(\varepsilon)}{\log (1/\varepsilon)} $$
tồn tại, nó là **số chiều đếm hộp** của $X$.
:::

Hai nhận xét làm cho định nghĩa dùng được. Thứ nhất, $N$ giảm khi $\varepsilon$ tăng, nên chỉ cần cho $\varepsilon$ chạy qua một dãy $r^k$ với $0 < r < 1$. Với $r^{k+1} < \varepsilon \le r^k$ thương số nằm giữa các giá trị của nó tại hai đầu, sai khác các thừa số $k/(k+1)$ và $(k+1)/k$. Thứ hai, một hình lập phương cạnh $\varepsilon$ gặp nhiều nhất $2^d$ hình lập phương của lưới $\varepsilon \mathbb{Z}^d$. Vậy số hình lập phương của lưới gặp $X$ nằm giữa $N(\varepsilon)$ và $2^d N(\varepsilon)$, và nó cho cùng giới hạn.

::: proposition prop:chao-box-cantor (Tập Cantor)
Tập Cantor bỏ một phần ba ở giữa $C$ của @def:cpt-cantor-set có $\dim_B C = \log 2 / \log 3 = 0.6309$.
:::

::: proof
Tập $C$ nằm trong $2^k$ khoảng độ dài $3^{-k}$ của bước thứ $k$ của phép dựng, nên $N(3^{-k}) \le 2^k$. Hai khoảng bất kỳ trong số này cách nhau một khe có độ dài ít nhất $3^{-k}$. Vậy một khoảng độ dài $3^{-k-1}$ gặp nhiều nhất một trong số chúng, và mỗi khoảng trong số chúng chứa các điểm của $C$. Do đó $N(3^{-k-1}) \ge 2^k$, và
$$ \frac{k \log 2}{(k + 1) \log 3} \le \frac{\log N(3^{-k-1})}{\log 3^{k+1}} \le \frac{(k + 1) \log 2}{(k + 1) \log 3} . $$
Cả hai cận đều tiến tới $\log 2 / \log 3$, và nhận xét thứ nhất hoàn tất chứng minh.
:::

Với một tập tính bằng máy, giới hạn được thay bằng một phép khớp trên một dải các kích thước.

::: algorithm alg:chao-box (Số chiều đếm hộp của một tập điểm)
1. đầu vào: một tập hữu hạn $P$ các điểm trong mặt phẳng và các kích thước $\varepsilon_1 > \cdots > \varepsilon_m$
2. với mỗi $j$: $N_j \leftarrow$ số các cặp khác nhau $(\lfloor x/\varepsilon_j \rfloor, \lfloor y/\varepsilon_j \rfloor)$ với $(x, y) \in P$
3. trả về hệ số góc của đường thẳng bình phương tối thiểu qua các điểm $(\log(1/\varepsilon_j), \log N_j)$
:::

Hàm `BoxDimension` của gói `chaos` làm theo thuật toán, với `BoxCount` cho bước 2.

```go file=examples/N10/chaos/chaos.go region=box
var sx, sy, sxx, sxy float64
for _, eps := range sizes {
    x := math.Log(1 / eps)
    y := math.Log(float64(BoxCount(pts, eps)))
    sx, sy, sxx, sxy = sx+x, sy+y, sxx+x*x, sxy+x*y
}
m := float64(len(sizes))
return (m*sxy - sx*sy) / (m*sxx - sx*sx)
```

@fig:chao-box-counting chỉ ra phép khớp cho cả hai tập. Với tập hút Hénon, $10^6$ điểm và các hộp cạnh từ $2^{-3}$ tới $2^{-10}$ cho các số đếm $63, 148, 349, 833, 1930, 4548, 10551, 25457$ và hệ số góc $1.23$.

::: figure fig:chao-box-counting {fig=n10-chao-box-counting panels=1 width=0.8}
$\log N(\varepsilon)$ theo $\log(1/\varepsilon)$. Đường dưới: tập Cantor, từ các đầu mút trái của $2^{14}$ khoảng của bước thứ $14$ của nó, với các hộp tam phân cạnh $3^{-k}$ với $k = 1, \ldots, 8$. Các số đếm là $2^k$, nằm trên một đường thẳng có hệ số góc $0.6309$. Đường trên: tập hút Hénon, từ $10^6$ điểm, với các hộp cạnh $2^{-k}$ với $k = 3, \ldots, 10$; hệ số góc khớp được là $1.23$.
:::

::: pitfall pit:chao-box-range
Một tập hữu hạn các điểm có số chiều đếm hộp bằng $0$. Phép khớp chỉ có nghĩa trên một dải kích thước mà ở đó các hộp lớn so với khoảng cách giữa các điểm và nhỏ so với tập. Với $10^6$ điểm, các số đếm tăng theo các hệ số $2.1$ và $1.7$ từ cạnh $2^{-12}$ tới $2^{-13}$ và tiếp tới $2^{-14}$, chứ không theo $2^{1.23} = 2.3$. Quỹ đạo chưa ghé thăm nhiều ô mà tập hút gặp, và hệ số góc giảm xuống.
:::

Kaplan và Yorke đã đề xuất một số chiều tính từ các số mũ Lyapunov [@kaplan1979]. Cho $\lambda_1 \ge \cdots \ge \lambda_d$, và cho $j$ là chỉ số lớn nhất với $\lambda_1 + \cdots + \lambda_j \ge 0$. Nếu $j = d$, thì $D_{KY} = d$. Ngược lại
$$ D_{KY} = j + \frac{\lambda_1 + \cdots + \lambda_j}{|\lambda_{j+1}|} . $$ {#eq:chao-kaplan-yorke}
Lý do trong mặt phẳng như sau. Một hình vuông nhỏ cạnh $\varepsilon$ trên tập hút sau $n$ bước trở thành một dải mảnh có chiều dài $e^{n\lambda_1} \varepsilon$ và chiều rộng $e^{n\lambda_2} \varepsilon$. Tập hút bất biến, nên phép phủ nó bằng $N(\varepsilon)$ hình vuông trở thành một phép phủ bằng các dải, và do đó bằng $N(\varepsilon) e^{n(\lambda_1 - \lambda_2)}$ hộp cạnh $e^{n\lambda_2} \varepsilon$. Nếu $N(\varepsilon) \approx \varepsilon^{-D}$, so sánh các số đếm cho $D = 1 + \lambda_1/|\lambda_2|$. Với tập hút Hénon $D_{KY} = 1 + 0.4195/1.6235 = 1.258$, gần với số đếm hộp. Với tập hút Lorenz $D_{KY} = 2 + 0.908/14.57 = 2.06$: tập hút gần như là một mặt. Hàm `KaplanYorke` tính @eq:chao-kaplan-yorke.

Các tập hút của N3 cũng khớp với bức tranh này. Cho $f_1, \ldots, f_m$ là một hệ hàm lặp với toán tử Hutchinson $H$ (@def:cmap-ifs). Theo @thm:cmap-hutchinson, $H$ là một ánh xạ co của không gian các tập compact khác rỗng với khoảng cách Hausdorff, và tập hút $F$ của nó hút mọi tập compact: $H^n(B) \to F$. Vậy $F$ là một điểm bất động hút của ánh xạ $H$, ở một tầng cao hơn các điểm. Tập Cantor là tập hút của $f_1(x) = x/3$ và $f_2(x) = x/3 + \frac23$. Tương tự, tập hút của $m$ phép đồng dạng tỉ số $r$ có các ảnh rời nhau có số chiều đếm hộp $\log m / \log(1/r)$.

::: check chk:chao-dimension
1. Tìm $\dim_B$ của một đoạn thẳng, của một hình vuông, và ước lượng $N(\varepsilon)$ với tập $\{ 0, 1, \frac12, \frac13, \ldots \}$ và $\varepsilon = 1/(k(k+1))$.
2. Tìm $D_{KY}$ với các số mũ $(0.5, 0, -2)$ và với các số mũ của ánh xạ con mèo.
3. Tập hút của bốn ánh xạ $f_i(x) = x/4 + i/4$, $i = 0, 1, 2, 3$, của $[0, 1]$ có số chiều bao nhiêu?
:::
