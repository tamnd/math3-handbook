---
title: "Phần đảo, và ba miền"
source: content/P5-information-theory/12-multiuser-channels/04-mbch-mac-converse.md
source_hash: "bfdd6d0b"
translator: agent
reviewed_by: ""
---

Một cặp mã khéo léo có thể ra khỏi tập $\mathcal{R}$ không? Với một bên gửi, bất đẳng thức Fano đã trả lời dứt điểm câu hỏi này. Ở đây bất đẳng thức đó cho ba cận, mỗi cận ứng với một cạnh của ngũ giác. Điểm mới là phải làm gì với $n$ ngũ giác, mỗi vị trí một ngũ giác.

::: theorem thm:mbch-mac-converse (Phần đảo cho hai bên gửi) {lean="none: chưa có trong Mathlib"}
Giả sử một mã $(n, M_1, M_2)$ cho một kênh rời rạc không nhớ với hai bên gửi có sai số trung bình $e$, và đặt $R_j = \frac1n \log M_j$. Khi đó điểm có các tọa độ
$$ r_j = \max\Big( (1 - e) R_j - \frac1n , \; 0 \Big) , \qquad j = 1, 2 , $$ {#eq:mbch-converse-point}
thuộc $\mathcal{R}$. Vậy miền dung lượng là $\mathcal{R}$.
:::

::: proof
Gọi $X_{1i}$ và $X_{2i}$ là các chữ cái của hai từ tại vị trí $i$. Chúng lần lượt là các hàm của $m_1$ và của $m_2$. Các thông điệp độc lập, nên $X_{1i}$ và $X_{2i}$ độc lập. Gọi $a_i$, $b_i$, $c_i$ là ba số trong @eq:mbch-three-bounds ứng với hai đầu vào này.

*Cận cho $m_1$.* Các thông điệp độc lập và có phân phối đều, nên $\log M_1 = H(m_1) = H(m_1 \mid m_2)$. Nếu cặp được giải mã đúng thì $m_1$ cũng được giải mã đúng. Bất đẳng thức Fano (@thm:cnvs-fano) và @thm:entr-conditioning cho $H(m_1 \mid Y^n, m_2) \le H(m_1 \mid Y^n) \le 1 + e \log M_1$. Với $M_1 = 1$ kết quả này cũng đúng, vì vế trái bằng 0. Do đó
$$ (1 - e) \log M_1 - 1 \le I(m_1; Y^n \mid m_2) = H(Y^n \mid m_2) - H(Y^n \mid m_1, m_2) . $$ {#eq:mbch-fano-one}
Dùng quy tắc dây chuyền (@thm:entr-chain-rule) cho cả hai entropy. Trong entropy thứ nhất, số hạng của vị trí $i$ là $H(Y_i \mid Y^{i-1}, m_2)$. Chữ cái $X_{2i}$ là một hàm của $m_2$, nên số hạng này không vượt quá $H(Y_i \mid X_{2i})$. Trong entropy thứ hai, số hạng đó là $H(Y_i \mid Y^{i-1}, m_1, m_2) = H(Y_i \mid X_{1i}, X_{2i})$, vì kênh không nhớ. Vậy
$$ (1 - e) \log M_1 - 1 \le \sum_{i=1}^n I(X_{1i}; Y_i \mid X_{2i}) = \sum_{i=1}^n a_i . $$ {#eq:mbch-converse-one}

*Hai cận còn lại.* Đổi vai trò, ta được $(1 - e) \log M_2 - 1 \le \sum_i b_i$. Bất đẳng thức Fano cho cặp $(m_1, m_2)$ và các bước như trên, không có điều kiện, cho
$$ (1 - e) \log (M_1 M_2) - 1 \le I(m_1, m_2; Y^n) \le \sum_{i=1}^n I(X_{1i}, X_{2i}; Y_i) = \sum_{i=1}^n c_i . $$ {#eq:mbch-converse-sum}

*Từ $n$ ngũ giác đến một điểm.* Gọi $a$, $b$ và $c$ là các trung bình của các $a_i$, $b_i$ và $c_i$. Chúng thỏa mãn $\max(a, b) \le c \le a + b$, vì mỗi bộ ba đều thỏa mãn. Ta chỉ ra rằng $(r_1, r_2)$ thuộc $\mathcal{P}(a, b, c)$. Theo @eq:mbch-converse-one, $r_1 \le a$, và tương tự $r_2 \le b$. Nếu $r_1$ và $r_2$ đều dương thì $r_1 + r_2 \le \frac1n (1 - e) \log(M_1 M_2) - \frac2n < c$. Nếu một trong hai số bằng 0 thì $r_1 + r_2 \le \max(a, b) \le c$. Theo phần 3 của @lem:mbch-pentagon, điểm này là trung bình của $n$ điểm của $n$ ngũ giác, tất cả với trọng số $\frac1n$. Vậy điểm này thuộc bao lồi $\mathcal{R}$.

*Miền.* Cho $(R_1, R_2)$ đạt được, với các sai số $e_n \to 0$. Ta có thể hạ các tốc độ của các mã xuống $R_1$ và $R_2$ trong @eq:mbch-converse-point, vì cùng với mỗi điểm, $\mathcal{R}$ chứa hình chữ nhật giữa điểm này và các trục. Mỗi ngũ giác có tính chất này, và đối với một trung bình của các điểm thuộc các ngũ giác, ta nhân các tọa độ của mọi điểm đó với cùng các thừa số. Các điểm này dần tới $(R_1, R_2)$, và $\mathcal{R}$ đóng theo @prop:mbch-region-compact. Vậy $(R_1, R_2) \in \mathcal{R}$. Kết hợp với @thm:mbch-mac-coding, ta được miền dung lượng là $\mathcal{R}$.
:::

Chứng minh không hề hỏi phân phối đầu vào nào là tốt nhất. Mỗi vị trí có ngũ giác riêng, và bao lồi gom các ngũ giác lại. Hãy so sánh với một bên gửi: ở đó, nhờ hàm lõm $I(p, W)$, ta thay được $n$ phân phối bằng một phân phối trung bình. Một trung bình của các phân phối tích nói chung không phải là một phân phối tích, nên với hai bên gửi con đường này bị chặn. Chia sẻ thời gian phải ở lại trong câu trả lời.

## Ba miền

::: example ex:mbch-adder-region (Kênh cộng)
Ta khẳng định rằng với $Y = X_1 + X_2$, ngũ giác của @fig:mbch-pentagon là toàn bộ miền. Luôn có $a \le H(X_1) \le 1$ và $b \le 1$. Còn phải chỉ ra rằng $H(Y) \le 1.5$ với các bit độc lập.

Gọi $\alpha$ và $\beta$ là các xác suất của chữ cái 1, đặt $r = \frac12 (\alpha + \beta)$, và gọi $s = \alpha + \beta - 2 \alpha \beta$ là xác suất của tổng 1. Với $0 < r < 1$, so sánh phân phối của $Y$ với phân phối $\big( (1 - r)^2, \, 2 r (1 - r), \, r^2 \big)$ trong bất đẳng thức Gibbs (@lem:entr-gibbs). Trung bình của $Y$ là $2r$, và khi cộng các số hạng lại, ta được
$$ H(Y) \le 2 h(r) - s . $$
Ngoài ra $\alpha \beta \le r^2$, nên $s \ge 2r - 2r^2$. Do đó $H(Y) \le f(r) = 2 h(r) - 2 r (1 - r)$. Đạo hàm cấp hai $4 - \frac{2}{r (1 - r) \ln 2}$ không vượt quá $4 - \frac8{\ln 2} < 0$, và $f(r) = f(1 - r)$. Vậy $f$ lớn nhất tại $r = \frac12$, với giá trị $2 - \frac12 = 1.5$. Với $r = 0$ và $r = 1$, ta có $H(Y) = 0$.
:::

::: example ex:mbch-product (Tích của hai bit)
Cho $Y = X_1 X_2$. Đầu ra là một bit, nên $c \le 1$, và mỗi ngũ giác nằm trong tam giác $r_1 + r_2 \le 1$. Nếu một bên gửi luôn gửi số 1 thì bên kia có thể gửi một bit ở mỗi bước. Vậy $(1, 0)$ và $(0, 1)$ thuộc $\mathcal{R}$, và $\mathcal{R}$ là tam giác đó. Ở đây, thay phiên nhau cũng tốt như mọi kế hoạch khác.

Kết quả này không có nghĩa là không có cách nào khác. Với $\alpha = \beta = \sqrt{1/2} = 0.707$, đầu ra là một bit cân đối. Các cận là $a = b = 0.617$ và $c = 1$. Vậy với các mã ngẫu nhiên, cả hai tốc độ có thể đến gần $\frac12$ tùy ý, trong khi cả hai bên gửi nói suốt thời gian.
:::

::: example ex:mbch-erasure-region (Hai bên gửi không gặp nhau)
Trong @ex:mbch-two-erasures, các cận là $a = 0.7 \, H(X_1)$ và $b = 0.5 \, H(X_2)$. Vậy miền là hình chữ nhật có các cạnh 0.7 và 0.5, tức là hai dung lượng. Không bên gửi nào gây nhiễu cho bên kia.
:::

Một máy tính có thể vẽ các miền như vậy. Với mỗi cặp phân phối trên một lưới, chương trình tìm năm đỉnh, rồi lấy bao lồi của mọi đỉnh. Hàm dưới đây tính ba cận của một cặp phân phối. Phần còn lại nằm trong `examples/P5/networks/`.

```go file=examples/P5/networks/networks.go region=bounds
// Bounds returns the numbers a, b and c of the channel w for independent
// inputs with the laws p1 and p2. Here w[x1][x2][y] is the chance of y.
func Bounds(w [][][]float64, p1, p2 []float64) (a, b, c float64) {
    size := len(w[0][0])
    out := make([]float64, size) // the law of Y
    given2 := make([][]float64, len(p2))
    for x2 := range p2 {
        given2[x2] = make([]float64, size)
    }
    var h1, h2, h12 float64 // H(Y|X1), H(Y|X2), H(Y|X1,X2)
    for x1, q1 := range p1 {
        given1 := make([]float64, size)
        for x2, q2 := range p2 {
            for y, v := range w[x1][x2] {
                given1[y] += q2 * v
                given2[x2][y] += q1 * v
                out[y] += q1 * q2 * v
            }
            h12 += q1 * q2 * Entropy(w[x1][x2])
        }
        h1 += q1 * Entropy(given1)
    }
    for x2, q2 := range p2 {
        h2 += q2 * Entropy(given2[x2])
    }
    return h2 - h12, h1 - h12, Entropy(out) - h12
}
```

Trên một lưới có bước 0.01, các bao lồi cho kênh cộng và cho kênh của @ex:mbch-clash khớp với các kết quả ở trên. Với một kênh khác, một bao lồi như vậy chỉ cho thấy một phần của miền, vì mọi điểm của bao lồi đều đạt được.

::: check chk:mbch-mac-converse
1. Chứng minh của @eq:mbch-converse-one dùng tính không nhớ của kênh ở chỗ nào?
2. Một mã cho tích của hai bit có $n = 100$, $e = 0.01$ và $M_1 = M_2$. @eq:mbch-converse-sum nói gì về $R_1$, nếu mọi $c_i \le 1$?
3. Trong một hệ vô tuyến hai chiều, cả hai bên gửi đều nghe thấy đầu ra $Y^{i-1}$ trước khi chọn chữ cái thứ $i$. Câu nào của chứng minh không còn đúng?
4. Với kênh cộng, cho $\alpha = \beta = 0.1$. So sánh $H(Y)$ với cận $2 h(r) - s$.
:::
