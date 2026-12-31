---
title: Giá trị trung bình trên các ô của một phân hoạch
source: content/P3-probability-theory/09-conditional-expectations/01-cexp-partition.md
source_hash: "f8472a07"
translator: agent
reviewed_by: ""
---

Trên một không gian hữu hạn, một kỳ vọng có điều kiện là một bảng các giá trị trung bình. Mục này tính các bảng như vậy, rút ra tính chất định nghĩa chúng, và nhắc lại định nghĩa tổng quát từ N6.

## Một con xúc xắc và hai phân hoạch

Gieo một con xúc xắc cân đối, và cho $X$ là số chấm xuất hiện, nên $\Omega = \{1, \ldots, 6\}$ với xác suất $\frac16$ cho mỗi kết quả. Một người bạn chỉ cho bạn biết $X$ lẻ hay chẵn. Trên ô $\{1, 3, 5\}$, giá trị trung bình của $X$ là $3$, và trên ô $\{2, 4, 6\}$ nó là $4$. Đặt
$$ Y(\omega) = \begin{cases} 3 , & \omega \text{ lẻ} , \\ 4 , & \omega \text{ chẵn} . \end{cases} $$
Nếu thay vào đó người bạn cho biết $X \le 2$ hay không, thì các ô là $\{1, 2\}$ và $\{3, 4, 5, 6\}$, và các giá trị trung bình là $1.5$ và $4.5$. Trong cả hai trường hợp, dự đoán là một biến ngẫu nhiên không đổi trên mỗi ô. Nó là hằng số tốt nhất trên mỗi ô theo nghĩa bình phương trung bình, vì kỳ vọng $c$ làm cực tiểu $\sum_i (x_i - c)^2$.

Cho $\mathcal{G}$ là σ-đại số gồm các hợp của các ô. Khi đó $Y$ là $\mathcal{G}$-đo được, và với mỗi $G \in \mathcal{G}$
$$ \mathbb{E}[X \mathbf{1}_G] = \mathbb{E}[Y \mathbf{1}_G] . $$ {#eq:cexp-defining}
Với ô $G = \{1, 3, 5\}$, cả hai vế đều bằng $\frac16 (1 + 3 + 5) = \frac96$, và một hợp các ô thì cộng các ô lại. Dự đoán sai $Y$ không thỏa mãn @eq:cexp-defining cho phân hoạch kia: với $G = \{1, 2\}$, vế trái là $\frac12$ và vế phải là $\frac76$.

::: proposition prop:cexp-partition (Kỳ vọng có điều kiện trên một phân hoạch)
Cho $B_1, B_2, \ldots$ là một phân hoạch hữu hạn hoặc đếm được của $\Omega$ thành các biến cố với $\mathbb{P}(B_i) > 0$, và cho $\mathcal{G}$ là σ-đại số gồm mọi hợp của các $B_i$. Với $X$ khả tích, đặt
$$ Y = \sum_i \frac{\mathbb{E}[X \mathbf{1}_{B_i}]}{\mathbb{P}(B_i)} \, \mathbf{1}_{B_i} . $$
Khi đó $Y$ là $\mathcal{G}$-đo được, khả tích, và thỏa mãn @eq:cexp-defining. Một biến $\mathcal{G}$-đo được $Y'$ thỏa mãn @eq:cexp-defining thì bằng $Y$ tại mọi điểm.
:::

::: proof
Một biến $\mathcal{G}$-đo được thì không đổi trên mỗi $B_i$, vì nếu không thì $\{Y' \le c\}$ sẽ chia cắt một ô nào đó với một $c$ thích hợp. Vậy $Y'$ có một giá trị $y_i$ trên $B_i$, và @eq:cexp-defining với $G = B_i$ cho $y_i \mathbb{P}(B_i) = \mathbb{E}[X \mathbf{1}_{B_i}]$. Điều này xác định $y_i$, nên $Y' = Y$. Ngược lại, $Y$ thỏa mãn @eq:cexp-defining với mỗi ô, và với một hợp $G = \bigcup_{i \in I} B_i$, cả hai vế của @eq:cexp-defining là các tổng theo $i \in I$. Tổng cho $X$ hội tụ tuyệt đối, vì $\sum_i \mathbb{E}[\lvert X \rvert \mathbf{1}_{B_i}] = \mathbb{E}\lvert X \rvert$ theo định lý hội tụ đơn điệu, và do đó tổng cho $Y$ cũng vậy. Nói riêng, $\mathbb{E}\lvert Y \rvert \le \sum_i \lvert \mathbb{E}[X \mathbf{1}_{B_i}] \rvert \le \mathbb{E}\lvert X \rvert$.
:::

::: lean prop:cexp-partition
:::

@alg:cexp-partition tính $Y$ trên một không gian hữu hạn và đo xem một ứng viên cách @eq:cexp-defining bao xa. Với phân hoạch $\{1, 2\}, \{3, 4\}, \{5, 6\}$, các giá trị trung bình là $1.5$, $3.5$ và $5.5$. Phân hoạch thô hơn $\{1, 2\}, \{3, 4, 5, 6\}$ gộp hai ô lại, và trung bình của $3.5$ và $5.5$ là $4.5$, như ở trên. Lấy trung bình theo hai bước cho cùng kết quả như lấy trung bình một lần. Đây là quy tắc tháp, và các phép thử của gói kiểm tra quy tắc này.

::: algorithm alg:cexp-partition (Kỳ vọng có điều kiện theo một phân hoạch) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/condexp/condexp.go region=partition
// CondExp returns E[X | G] on a finite probability space. The outcome i has
// the probability p[i] and the value x[i], and lies in the cell cell[i] of the
// partition that generates G. The result has one value for each outcome: the
// average of X on its cell, weighted by p. Cells of probability 0 get 0.
func CondExp(p, x []float64, cell []int) []float64 {
    mass := map[int]float64{}
    sum := map[int]float64{}
    for i := range p {
        mass[cell[i]] += p[i]
        sum[cell[i]] += p[i] * x[i]
    }
    out := make([]float64, len(p))
    for i := range p {
        if m := mass[cell[i]]; m > 0 {
            out[i] = sum[cell[i]] / m
        }
    }
    return out
}

// Defect returns the largest value of |E[X 1_C] - E[Y 1_C]| over the cells C
// of the partition. It is 0 exactly when Y satisfies the defining property of
// E[X | G] on the generating sets of G.
func Defect(p, x, y []float64, cell []int) float64 {
    d := map[int]float64{}
    for i := range p {
        d[cell[i]] += p[i] * (x[i] - y[i])
    }
    worst := 0.0
    for _, v := range d {
        worst = math.Max(worst, math.Abs(v))
    }
    return worst
}

// Refines reports whether each cell of fine lies inside one cell of coarse,
// that is, whether the σ-algebra of coarse is contained in that of fine.
func Refines(fine, coarse []int) bool {
    of := map[int]int{}
    for i := range fine {
        if c, ok := of[fine[i]]; ok && c != coarse[i] {
            return false
        }
        of[fine[i]] = coarse[i]
    }
    return true
}
```
:::

Trong ví dụ mở đầu, các ô là các khoảng nhị phân có độ dài $2^{-k}$, mỗi khoảng có xác suất $2^{-k}$. Nếu $F$ là một nguyên hàm của $X$, thì giá trị trung bình trên $[a, b)$ là $(F(b) - F(a))/(b - a)$. Với $k = 1$, hàm sin có trung bình $0$ trên mỗi nửa, và các giá trị trung bình là $\frac14$ và $\frac34$. Với $k = 2$, chúng là $0.4433$, $0.0567$, $0.9433$ và $0.5567$, và @fig:cexp-opening vẽ các trường hợp $k = 1, 3, 5$.

## Định nghĩa tổng quát

Khi $\mathcal{G}$ không có ô, @eq:cexp-defining vẫn có nghĩa, và N6 lấy nó làm định nghĩa.

Nhắc lại (N6, @def:radn-conditional, @thm:radn-conditional-exists, @prop:radn-tower). Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất, cho $\mathcal{G} \subseteq \mathcal{F}$ là một σ-đại số, và cho $X$ khả tích. Một kỳ vọng có điều kiện của $X$ theo $\mathcal{G}$ là một biến khả tích $\mathcal{G}$-đo được $Y$ thỏa mãn @eq:cexp-defining với mọi $G \in \mathcal{G}$. Nó tồn tại, và hai kỳ vọng có điều kiện như vậy bằng nhau hầu chắc chắn. Ta viết $Y = \mathbb{E}[X \mid \mathcal{G}]$. Nếu $\mathcal{H} \subseteq \mathcal{G}$, thì $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal{G}] \bigm| \mathcal{H}\big] = \mathbb{E}[X \mid \mathcal{H}]$, và nếu $X$ là $\mathcal{G}$-đo được, thì $\mathbb{E}[X \mid \mathcal{G}] = X$.

Một xác suất là hữu hạn, nên điều kiện σ-hữu hạn trong N6 luôn được thỏa mãn ở đây. Mỗi $Y$ có các tính chất này là một phiên bản của $\mathbb{E}[X \mid \mathcal{G}]$. Các phát biểu về kỳ vọng có điều kiện đúng hầu chắc chắn, và ta thường bỏ qua cụm từ “hầu chắc chắn”.

σ-đại số $\mathcal{G}$ là thông tin. Một biến cố $G$ thuộc $\mathcal{G}$ khi bạn biết, từ thông tin đó, $G$ đã xảy ra hay chưa. Biến $\mathbb{E}[X \mid \mathcal{G}]$ là một dự đoán chỉ dùng thông tin này, và @eq:cexp-defining nói rằng nó đúng về trung bình trên mỗi biến cố mà bạn có thể quan sát.

Với một phần tử ngẫu nhiên $Z$, đặt $\mathbb{E}[X \mid Z] = \mathbb{E}[X \mid \sigma(Z)]$, với $\sigma(Z)$ như trong @def:pspace-generated. Theo bổ đề Doob-Dynkin (@thm:pspace-doob-dynkin), một biến $\sigma(Z)$-đo được là $g(Z)$ với một $g$ đo được, và các biến cố của $\sigma(Z)$ là các biến cố $\{Z \in B\}$. Vậy với $Z$ thực, định nghĩa này là định nghĩa của P1 (@def:ce-general), và $g(z)$ là một phiên bản của $\mathbb{E}[X \mid Z = z]$. P1 đã tính nó bằng tổng và bằng mật độ. Chỉ có thông tin là quan trọng: $\mathbb{E}[X \mid Z] = \mathbb{E}[X \mid 2Z + 1]$, vì $Z$ và $2Z + 1$ sinh ra cùng một σ-đại số.

::: check chk:cexp-partition
1. Với con xúc xắc, tìm $\mathbb{E}[X^2 \mid \mathcal{G}]$ cho phân hoạch $\{1, 3, 5\}, \{2, 4, 6\}$.
2. Trong ví dụ mở đầu, tìm $\mathbb{E}[\omega \mid \mathcal{G}_k]$, trong đó $\mathcal{G}_k$ là σ-đại số của các khoảng nhị phân có độ dài $2^{-k}$.
3. Cho $Z$ là số lần ra mặt ngửa trong hai lần tung một đồng xu cân đối, và $X$ là lần tung đầu tiên. Tìm $\mathbb{E}[X \mid Z]$.
:::
