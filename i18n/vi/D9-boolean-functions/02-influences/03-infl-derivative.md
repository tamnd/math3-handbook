---
title: "Đạo hàm và các công thức Fourier"
source: content/D9-boolean-functions/02-influences/03-infl-derivative.md
source_hash: "1b8116f4"
translator: agent
reviewed_by: ""
---

Phép đếm các tọa độ then chốt dùng được cho các hàm Boole. Với một hàm có giá trị thực, ta cần một con số cho biết giá trị thay đổi bao nhiêu khi $x_i$ đổi. Đạo hàm cho ta số đó, và khai triển Fourier của đạo hàm cho một công thức theo các hệ số.

::: definition def:infl-derivative (Đạo hàm và toán tử Laplace) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$ và $i \in [n]$. **Đạo hàm rời rạc trên hình lập phương Boole** của $f$ theo hướng $i$ là

$$ D_i f(x) = \frac{f(x^{i \to 1}) - f(x^{i \to -1})}{2} , $$

và toán tử Laplace theo hướng $i$ là $L_i f = f - \mathbb{E}_i f$. Với $f$ thực, độ ảnh hưởng của $i$ là $\operatorname{Inf}_i[f] = \mathbb{E}[(D_i f)^2]$, và $\mathbf{I}[f] = \sum_i \operatorname{Inf}_i[f]$.
:::

Hàm $D_i f$ không phụ thuộc vào $x_i$. Tại mỗi điểm, $\mathbb{E}_i f = \frac{1}{2}(f(x^{i \to 1}) + f(x^{i \to -1}))$, nên

$$ f = \mathbb{E}_i f + x_i D_i f , \qquad L_i f = x_i D_i f . $$

Hãy kiểm tra điều này tại một điểm có $x_i = 1$ và tại một điểm có $x_i = -1$. Vì $x_i^2 = 1$, ta có $(L_i f)^2 = (D_i f)^2$, và do đó cũng có $\operatorname{Inf}_i[f] = \mathbb{E}[(L_i f)^2]$.

Với $f$ là hàm Boole, hai định nghĩa của độ ảnh hưởng trùng nhau. Giá trị $D_i f(x)$ là $0$ khi $f(x^{i \to 1}) = f(x^{i \to -1})$, và là $\pm 1$ trong trường hợp ngược lại. Vậy $(D_i f)^2$ là hàm chỉ thị của các điểm mà tại đó $i$ là tọa độ then chốt, và trung bình của nó là xác suất trong @def:infl-influence.

::: pitfall pit:infl-zero-one (Các giá trị 0 và 1)
Với một hàm $g$ có các giá trị $0$ và $1$, giá trị $D_i g(x)$ là $0$ hoặc $\pm \frac{1}{2}$. Vậy $\mathbb{E}[(D_i g)^2]$ bằng một phần tư xác suất để $i$ là tọa độ then chốt đối với $g$. Nếu $f = 1 - 2g$ là cùng hàm đó viết theo các dấu, thì $\operatorname{Inf}_i[f] = 4 \, \mathbb{E}[(D_i g)^2]$. Mỗi chương sau đều nói nó dùng miền giá trị nào.
:::

## Các công thức theo hệ số

Trên các đặc trưng, đạo hàm có một công thức ngắn. Nếu $i \notin S$ thì $\chi_S$ không phụ thuộc vào $x_i$ và $D_i \chi_S = 0$. Nếu $i \in S$ thì $\chi_S = x_i \chi_{S \setminus \{i\}}$, và $D_i \chi_S = \frac{1}{2}(1 - (-1)) \chi_{S \setminus \{i\}} = \chi_{S \setminus \{i\}}$. Ánh xạ $D_i$ là tuyến tính, nên khai triển trong @thm:wcub-expansion cho

$$ D_i f = \sum_{S \ni i} \hat{f}(S) \, \chi_{S \setminus \{i\}} , \qquad L_i f = x_i D_i f = \sum_{S \ni i} \hat{f}(S) \, \chi_S . $$ {#eq:infl-derivative}

Công thức thứ hai phù hợp với @prop:wcub-averaging: $\mathbb{E}_i f$ giữ các tập không chứa $i$, và $L_i f$ giữ các tập còn lại.

::: proposition prop:infl-fourier (Độ ảnh hưởng từ các hệ số) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Với mỗi $f \colon \{-1, 1\}^n \to \mathbb{R}$ và $i \in [n]$,

$$ \operatorname{Inf}_i[f] = \mathbb{E}[(D_i f)^2] = \sum_{S \ni i} \hat{f}(S)^2 , \qquad \mathbf{I}[f] = \sum_{S \subseteq [n]} |S| \, \hat{f}(S)^2 = \sum_{k=0}^n k \, W^k[f] . $$
:::

::: proof
Các tập $S \setminus \{i\}$ với $S \ni i$ đôi một khác nhau, mỗi tập $T \subseteq [n] \setminus \{i\}$ xuất hiện một lần. Vậy @eq:infl-derivative là khai triển của $D_i f$, với hệ số $\hat{f}(T \cup \{i\})$ tại $T$. Đẳng thức Parseval (@thm:wcub-parseval) cho $\mathbb{E}[(D_i f)^2] = \sum_{T} \hat{f}(T \cup \{i\})^2 = \sum_{S \ni i} \hat{f}(S)^2$. Lấy tổng theo $i$. Một tập $S$ chứa đúng $|S|$ tọa độ, nên số hạng $\hat{f}(S)^2$ xuất hiện $|S|$ lần. Nhóm các tập theo kích thước, ta được các trọng lượng $W^k[f]$ trong @def:wcub-weight.
:::

@fig:infl-lattice cho thấy các tập mà độ ảnh hưởng của một tọa độ lấy tổng trên đó. Với $f$ là hàm Boole, các số $\hat{f}(S)^2$ là phân phối của tập ngẫu nhiên $\boldsymbol{S}$ trong @sec:wcub-parseval. Khi đó $\operatorname{Inf}_i[f] = \Pr[i \in \boldsymbol{S}]$, và $\mathbf{I}[f] = \mathbb{E}|\boldsymbol{S}|$ là kích thước trung bình của tập ngẫu nhiên này.

::: figure fig:infl-lattice {fig=d9-infl-lattice width=0.8}
Mười sáu tập con của $\{1, 2, 3, 4\}$, xếp theo kích thước. Tám tập được tô màu là các tập chứa $1$. Độ ảnh hưởng $\operatorname{Inf}_1[f]$ là tổng của $\hat{f}(S)^2$ trên các tập được tô màu.
:::

::: example ex:infl-majority-five-fourier (Đa số của năm bit, bằng các hệ số)
Theo @ex:wcub-majority-five, các trọng lượng của $\mathrm{Maj}_5$ là $W^1 = \frac{45}{64}$, $W^3 = \frac{10}{64}$ và $W^5 = \frac{9}{64}$. Vậy

$$ \mathbf{I}[\mathrm{Maj}_5] = 1 \cdot \frac{45}{64} + 3 \cdot \frac{10}{64} + 5 \cdot \frac{9}{64} = \frac{120}{64} = \frac{15}{8} , $$

đúng là số trong @ex:infl-majority-five. Với hàm chọn trong @ex:wcub-selector, các tập chứa $1$ là $\{1, 2\}$ và $\{1, 3\}$, với các hệ số $\pm \frac{1}{2}$. Vậy $\operatorname{Inf}_1[f] = \frac{1}{4} + \frac{1}{4} = \frac{1}{2}$, như trong @ex:infl-small.
:::

Chương trình tính mọi hệ số bằng phép biến đổi nhanh của Chương 1. Sau đó nó cộng các bình phương trên các tập chứa $i$. Ở đây `t[s]` là $2^n \hat{f}(S)$, và `den` là $4^n$, nên kết quả là chính xác.

```go file=examples/D9/influence/influence.go region=fourier
for i := range n {
    num := new(big.Int)
    for s, c := range t {
        if s&(1<<i) != 0 {
            num.Add(num, new(big.Int).Mul(big.NewInt(c), big.NewInt(c)))
        }
    }
    out[i] = new(big.Rat).SetFrac(num, den)
}
```

Các phép thử của nó so sánh tổng này với phép đếm cạnh trên 200 bảng Boole ngẫu nhiên, và với $\mathbb{E}[(D_i f)^2]$ trên 200 bảng ngẫu nhiên có các giá trị nguyên từ $-5$ đến $5$. Các số khớp nhau trong mọi trường hợp.

## Các hàm tăng

Nhắc lại từ @sec:wcub-cube rằng $f$ là tăng khi $f(x) \le f(y)$ mỗi khi $x_i \le y_i$ với mọi $i$. Theo các bit, tập mà trên đó một hàm Boole tăng là “đúng” là một [[up-set|tập trên]] (@def:corr-up-set). Với các hàm như vậy, một hệ số đã cho độ ảnh hưởng.

::: proposition prop:infl-monotone (Độ ảnh hưởng của một hàm tăng) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ là hàm tăng. Khi đó $\operatorname{Inf}_i[f] = \hat{f}(\{i\})$ với mỗi $i$. Với mọi hàm Boole $f$, $|\hat{f}(\{i\})| \le \operatorname{Inf}_i[f]$.
:::

::: proof
Theo @eq:infl-derivative, $\mathbb{E}[D_i f] = \hat{f}(\{i\})$, vì $\chi_{\emptyset} = 1$ là đặc trưng duy nhất có trung bình khác không. Với $f$ là hàm Boole, các giá trị của $D_i f$ là $-1$, $0$ và $1$, nên $|D_i f| = (D_i f)^2$. Khi đó $|\hat{f}(\{i\})| \le \mathbb{E}|D_i f| = \mathbb{E}[(D_i f)^2] = \operatorname{Inf}_i[f]$. Nếu $f$ là hàm tăng thì $f(x^{i \to 1}) \ge f(x^{i \to -1})$, nên $D_i f \ge 0$. Các giá trị của nó là $0$ và $1$, và $D_i f = (D_i f)^2$. Vậy $\hat{f}(\{i\}) = \mathbb{E}[D_i f] = \operatorname{Inf}_i[f]$.
:::

Với $\mathrm{Maj}_5$, hệ số $\hat{f}(\{1\}) = \frac{3}{8}$ trong @ex:wcub-majority-five là độ ảnh hưởng trong @ex:infl-majority-five. Với hàm chẵn lẻ $x_1 x_2$, hệ số tại $\{1\}$ là $0$, nhưng độ ảnh hưởng là $1$. Hàm chẵn lẻ này không tăng, và chứng minh không dùng được vì $D_1 f = x_2$ nhận giá trị $-1$.

::: check chk:infl-derivative

1. Tính $D_1 f$ và $D_2 f$ với $f = 3 x_1 + x_1 x_2$, và tìm $\operatorname{Inf}_1[f]$ và $\operatorname{Inf}_2[f]$.
2. Dùng @prop:infl-fourier để tìm $\mathbf{I}[\mathrm{AND}_2]$ từ khai triển trong @ex:wcub-and-two.
3. $\mathrm{AND}_3$ có tăng không? So sánh $\widehat{\mathrm{AND}_3}(\{1\})$ với $\operatorname{Inf}_1[\mathrm{AND}_3]$.
:::
