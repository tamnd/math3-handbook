---
title: "Rút gọn dàn"
source: content/C9-cryptography/10-learning-with-errors/03-latw-lll.md
source_hash: "6e0b9d90"
translator: agent
reviewed_by: ""
---

Đưa cho một máy tính cơ sở xấu $(23, 14)$, $(37, 23)$ của dàn xuyên suốt. Máy có tìm ra được cơ sở tốt $(1, 3)$, $(3, -2)$ không? Trong mặt phẳng, câu trả lời là một phương pháp mà Lagrange và Gauss đã biết: trừ một bội của vectơ ngắn hơn khỏi vectơ dài hơn, đổi chỗ hai vectơ khi thứ tự thay đổi, và lặp lại. Năm 1982, A. K. Lenstra, H. W. Lenstra và L. Lovász làm cho phương pháp này chạy được trong mọi số chiều, trong thời gian đa thức, với cái giá là một hệ số $2^{(n-1)/2}$ [@lenstralenstralovasz1982]. Mục này chứng minh định lý của họ, giải bài toán vectơ gần nhất với cùng hệ số đó, và dùng cả hai để phá một lược đồ chữ ký đồ chơi có các số dùng một lần quá ngắn.

## Các vectơ Gram-Schmidt

Cho $b_1, \ldots, b_n$ là một cơ sở của một dàn $L$ có hạng đầy đủ trong $\mathbb{R}^n$. Quá trình Gram-Schmidt của @alg:gram-schmidt, bỏ đi bước chia cho độ dài ở cuối, cho các vectơ
$$ b_1^* = b_1, \qquad b_i^* = b_i - \sum_{j < i} \mu_{ij} b_j^*, \qquad \mu_{ij} = \frac{\langle b_i, b_j^* \rangle}{\langle b_j^*, b_j^* \rangle} \quad (j < i). $$ {#eq:latw-gram-schmidt}
Theo @thm:gram-schmidt, các vectơ $b_1^*, \ldots, b_n^*$ trực giao với nhau, và với mỗi $i$, các vectơ $b_1^*, \ldots, b_i^*$ sinh ra cùng một không gian như $b_1, \ldots, b_i$. Vectơ $b_i^*$ là phần của $b_i$ trực giao với $b_1, \ldots, b_{i-1}$. Nói chung nó không phải là một vectơ của $L$.

Đặt $\mu_{ii} = 1$ và $\mu_{ij} = 0$ khi $j > i$. Khi đó $b_i = \sum_j \mu_{ij} b_j^*$, nên $B = M B^*$, trong đó $M = (\mu_{ij})$ là ma trận tam giác dưới với các số 1 trên đường chéo, và $B^*$ có các hàng $b_i^*$. Từ đó có ba điều.

1. $\det L = \lvert b_1^* \rvert \lvert b_2^* \rvert \cdots \lvert b_n^* \rvert$. Thật vậy, $\det M = 1$, nên $\lvert \det B \rvert = \lvert \det B^* \rvert$, và các hàng của $B^*$ trực giao với nhau, nên $(\det B^*)^2 = \det (B^* B^{*T}) = \prod_i \lvert b_i^* \rvert^2$.
2. $\lambda_1(L) \ge \min_i \lvert b_i^* \rvert$. Cho $v = \sum_i a_i b_i$ là một vectơ khác 0 của $L$, và cho $k$ là chỉ số lớn nhất với $a_k \ne 0$. Các vectơ $b_i$ với $i < k$ nằm trong không gian sinh bởi $b_1^*, \ldots, b_{k-1}^*$, nên chúng trực giao với $b_k^*$, và $\langle b_k, b_k^* \rangle = \lvert b_k^* \rvert^2$. Do đó $\langle v, b_k^* \rangle = a_k \lvert b_k^* \rvert^2$. Theo bất đẳng thức Cauchy-Schwarz, $\lvert v \rvert \lvert b_k^* \rvert \ge \lvert a_k \rvert \lvert b_k^* \rvert^2 \ge \lvert b_k^* \rvert^2$, nên $\lvert v \rvert \ge \lvert b_k^* \rvert$.
3. Nếu $j < k$ và $c$ là một số nguyên thì việc thay $b_k$ bằng $b_k - c b_j$ giữ nguyên mọi $b_i^*$. Phép thay này chỉ đổi $\mu_{kl}$ với $l \le j$, thành $\mu_{kl} - c \mu_{jl}$.

Với dàn xuyên suốt, cơ sở tốt có $b_1^* = (1, 3)$, $\mu_{21} = -\frac{3}{10}$ và $b_2^* = (3, -2) + \frac{3}{10}(1, 3) = (\frac{33}{10}, -\frac{11}{10})$. Các độ dài là $\sqrt{10}$ và $\sqrt{12.1}$, và tích của chúng là $11 = \det L$. Cơ sở xấu có $b_1^* = (23, 14)$, $\mu_{21} = \frac{1173}{725}$ và $b_2^* = \frac{1}{725}(-154, 253)$. Các độ dài của nó là $26.93$ và $0.4085$, với cùng tích $11$. Khi đó điều 2 chỉ cho biết $\lambda_1 \ge 0.4085$. Một cơ sở là tốt khi các độ dài Gram-Schmidt của nó không giảm nhanh, và phép rút gọn làm cho chúng giảm chậm.

## Thuật toán LLL

Một cơ sở được gọi là rút gọn LLL, với tham số $\delta = \frac34$, khi hai điều kiện sau thỏa mãn.

- Điều kiện kích thước: $\lvert \mu_{ij} \rvert \le \frac12$ với mọi $j < i$.
- Điều kiện Lovász: $\lvert b_k^* \rvert^2 \ge (\delta - \mu_{k,k-1}^2) \lvert b_{k-1}^* \rvert^2$ với $k = 2, \ldots, n$.

Điều kiện Lovász nói rằng $b_k^* + \mu_{k,k-1} b_{k-1}^*$, phần của $b_k$ trực giao với $b_1, \ldots, b_{k-2}$, không ngắn hơn $b_{k-1}^*$ quá nhiều. Nếu nó ngắn hơn nhiều, việc đổi chỗ $b_{k-1}$ và $b_k$ sẽ đưa một vectơ ngắn hơn lên trước. **Thuật toán LLL** làm cho điều kiện kích thước thỏa mãn bằng các phép trừ, và làm cho điều kiện Lovász thỏa mãn bằng các phép đổi chỗ.

::: algorithm alg:latw-lll (Rút gọn LLL)
1. đầu vào: một cơ sở $b_1, \ldots, b_n$ gồm các vectơ nguyên, và $\delta = \frac34$
2. tính các $b_i^*$ và các $\mu_{ij}$ theo @eq:latw-gram-schmidt, và đặt $k := 2$
3. khi $k \le n$:
4. $\quad$ với $j = k - 1, k - 2, \ldots, 1$: nếu $\lvert \mu_{kj} \rvert > \frac12$, đặt $c := \lfloor \mu_{kj} \rceil$, thay $b_k$ bằng $b_k - c b_j$, và thay $\mu_{kl}$ bằng $\mu_{kl} - c \mu_{jl}$ với $l \le j$
5. $\quad$ nếu $\lvert b_k^* \rvert^2 \ge (\delta - \mu_{k,k-1}^2) \lvert b_{k-1}^* \rvert^2$, đặt $k := k + 1$
6. $\quad$ nếu không, đổi chỗ $b_{k-1}$ và $b_k$, tính lại các $b_i^*$ và các $\mu_{ij}$, và đặt $k := \max(k - 1, 2)$
7. trả về $b_1, \ldots, b_n$
:::

Ở đây $\lfloor x \rceil = \lfloor x + \frac12 \rfloor$ là số nguyên gần nhất. Bước 4 đi từ $j = k - 1$ xuống, vì bước ứng với $j$ chỉ đổi $\mu_{kl}$ với $l \le j$. Khi bước 4 kết thúc, $\lvert \mu_{kj} \rvert \le \frac12$ với mọi $j < k$. Khi $k$ vượt qua $n$, mỗi $k$ đã qua được phép kiểm tra của bước 5 sau bước rút gọn kích thước của nó, và từ đó không có gì ở phía trước thay đổi, nên đầu ra là rút gọn LLL. Mã Go giữ các phân số chính xác bằng `math/big`.

```go file=examples/C9/lattices/lattice.go region=lll
// LLL reduces the basis b, whose rows are linearly independent vectors of
// integers, with the parameter delta, which the text takes to be 3/4. It
// returns the reduced basis and the number of swaps.
func LLL(b [][]int64, delta *big.Rat) ([][]int64, int) {
    b = clone(b)
    n := len(b)
    _, mu, bb := GramSchmidt(b)
    half := big.NewRat(1, 2)
    swaps := 0
    for k := 1; k < n; {
        // Size reduction: make |mu[k][j]| <= 1/2 for j = k-1, ..., 0.
        for j := k - 1; j >= 0; j-- {
            if new(big.Rat).Abs(mu[k][j]).Cmp(half) <= 0 {
                continue
            }
            c := round(mu[k][j])
            for l := range b[k] {
                b[k][l] -= c * b[j][l]
            }
            mu[k][j].Sub(mu[k][j], rat(c))
            for l := 0; l < j; l++ {
                mu[k][l].Sub(mu[k][l], new(big.Rat).Mul(rat(c), mu[j][l]))
            }
        }
        // The Lovasz condition: bb[k] >= (delta - mu[k][k-1]^2) bb[k-1].
        bound := new(big.Rat).Mul(mu[k][k-1], mu[k][k-1])
        bound.Sub(delta, bound)
        bound.Mul(bound, bb[k-1])
        if bb[k].Cmp(bound) >= 0 {
            k++
            continue
        }
        b[k], b[k-1] = b[k-1], b[k]
        swaps++
        _, mu, bb = GramSchmidt(b)
        k = max(k-1, 1)
    }
    return b, swaps
}
```

Các chỉ số trong Go bắt đầu từ $0$, nên `k` chạy từ $1$ đến $n - 1$. Tính lại toàn bộ Gram-Schmidt sau mỗi lần đổi chỗ thì chậm nhưng đơn giản. Một phép đổi chỗ chỉ thay đổi $b_{k-1}^*$, $b_k^*$ và vài $\mu_{ij}$, và các chương trình nhanh chỉ cập nhật những giá trị đó.

::: example ex:latw-lll-plane (LLL trên cơ sở xấu)
Bắt đầu với $b_1 = (23, 14)$, $b_2 = (37, 23)$. Ở đây $\mu_{21} = \frac{1173}{725} = 1.618$, nên $c = 2$ và $b_2 = (37, 23) - 2(23, 14) = (-9, -5)$. Bây giờ $\mu_{21} = -\frac{277}{725}$ và $\lvert b_2^* \rvert^2 = \frac{121}{725}$, thấp hơn nhiều so với $(\frac34 - \mu_{21}^2) \cdot 725$, nên ta đổi chỗ.

Với $b_1 = (-9, -5)$, $b_2 = (23, 14)$, ta được $\mu_{21} = -\frac{277}{106} = -2.613$, nên $c = -3$ và $b_2 = (-4, -1)$. Lại đổi chỗ. Với $b_1 = (-4, -1)$, $b_2 = (-9, -5)$, ta được $\mu_{21} = \frac{41}{17} = 2.412$, nên $c = 2$ và $b_2 = (-1, -3)$. Bây giờ $\mu_{21} = \frac{7}{17}$ và $\lvert b_2^* \rvert^2 = \frac{121}{17} = 7.12$, thấp hơn $(\frac34 - \frac{49}{289}) \cdot 17 = 9.87$. Đổi chỗ lần thứ ba.

Với $b_1 = (-1, -3)$, $b_2 = (-4, -1)$, ta được $\mu_{21} = \frac{7}{10}$, nên $c = 1$ và $b_2 = (-3, 2)$, với $\mu_{21} = -\frac{3}{10}$. Phép kiểm tra $\frac{121}{10} \ge (\frac34 - \frac{9}{100}) \cdot 10 = \frac{33}{5}$ qua được, và thuật toán dừng với $(-1, -3)$, $(-3, 2)$. Sai khác về dấu, đây là cơ sở tốt. Có 3 lần đổi chỗ, và bình phương độ dài của $b_1$ lần lượt là $725, 106, 17, 10$.
:::

Trong mặt phẳng, với $\delta = 1$ thay cho $\frac34$, thuật toán chính là phương pháp của Lagrange và Gauss, và đầu ra của nó đạt $\lambda_1$ và $\lambda_2$. Với $\delta = \frac34$, và trong các số chiều cao hơn, đầu ra có thể bỏ lỡ vectơ ngắn nhất. Ví dụ tiếp theo trình bày từng bước trong không gian $3$ chiều.

::: example ex:latw-lll-three (LLL trong không gian 3 chiều)
Lấy $b_1 = (1, 1, 1)$, $b_2 = (-1, 0, 2)$, $b_3 = (3, 5, 6)$, một cơ sở của một dàn có định thức $3$. Viết $\beta_i = \lvert b_i^* \rvert^2$.

1. $k = 2$: $\mu_{21} = \frac13$ không cần bước rút gọn kích thước, và $\beta_2 = \frac{14}{3} \ge (\frac34 - \frac19) \cdot 3 = \frac{23}{12}$. Đặt $k = 3$.
2. $k = 3$: $\mu_{32} = \frac{13}{14}$, nên $c = 1$ và $b_3 = (4, 5, 4)$. Khi đó $\mu_{31}$ trở thành $\frac{14}{3} - \frac13 = \frac{13}{3}$, nên $c = 4$ và $b_3 = (0, 1, 0)$, với $\mu_{32} = -\frac{1}{14}$. Bây giờ $\beta_3 = \frac{9}{14}$, thấp hơn $(\frac34 - \frac{1}{196}) \cdot \frac{14}{3} = \frac{73}{21}$. Đổi chỗ $b_2$ và $b_3$, ta được $(1, 1, 1)$, $(0, 1, 0)$, $(-1, 0, 2)$ với $\beta = 3, \frac23, \frac92$. Đặt $k = 2$.
3. $k = 2$: $\mu_{21} = \frac13$, và $\frac23 < \frac{23}{12}$. Đổi chỗ, ta được $(0, 1, 0)$, $(1, 1, 1)$, $(-1, 0, 2)$ với $\beta = 1, 2, \frac92$. Đặt $k = \max(1, 2) = 2$.
4. $k = 2$: $\mu_{21} = 1$, nên $c = 1$ và $b_2 = (1, 0, 1)$. Phép kiểm tra $2 \ge \frac34 \cdot 1$ qua được. Đặt $k = 3$.
5. $k = 3$: $\mu_{32} = \frac12$ và $\mu_{31} = 0$ không cần bước rút gọn kích thước, và $\frac92 \ge (\frac34 - \frac14) \cdot 2 = 1$. Dừng.

Đầu ra là $(0, 1, 0)$, $(1, 0, 1)$, $(-1, 0, 2)$, sau 2 lần đổi chỗ. Vectơ đầu tiên của nó có độ dài $1$, và đó là $\lambda_1$, vì mọi vectơ đều là vectơ nguyên.
:::

@fig:latw-lll cho thấy LLL làm gì với một cơ sở lớn hơn, có hạng 10. Trước LLL, bình phương các độ dài Gram-Schmidt giảm mạnh theo $i$, và sau LLL chúng nằm trong phạm vi một bậc độ lớn.

::: figure fig:latw-lll {fig=c9-latw-lll width=0.86}
Bình phương các độ dài Gram-Schmidt $\lvert b_i^* \rvert^2$ trên thang lôgarit, trước (màu mực) và sau (màu nhấn) LLL, cho một cơ sở xấu có hạng 10: một cơ sở ngẫu nhiên với các phần tử trong $\{-3, \dots, 3\}$, bị làm hỏng bởi 60 phép biến đổi hàng ngẫu nhiên. Trước LLL, các độ dài giảm nhiều bậc độ lớn từ $i = 1$ đến $i = 10$. Sau LLL, mỗi độ dài ít nhất bằng một nửa độ dài đứng trước, như @eq:latw-lll-decay khẳng định, và tích vẫn là $(\det L)^2$.
:::

## Những gì LLL đạt được

::: theorem thm:latw-lll (Định lý LLL)
Cho $b_1, \ldots, b_n$ là một cơ sở gồm các vectơ nguyên có độ dài không vượt quá $X \ge 2$, và cho $L$ là dàn của nó.

(a) @alg:latw-lll dừng sau không quá $n(n+1) \log_{4/3} X$ lần đổi chỗ, và đầu ra của nó là một cơ sở rút gọn LLL của $L$.

(b) Mọi cơ sở rút gọn LLL của $L$ thỏa mãn $\lvert b_1 \rvert \le 2^{(n-1)/2} \lambda_1(L)$ và $\lvert b_1 \rvert \le 2^{(n-1)/4} (\det L)^{1/n}$.
:::

::: proof
(a) Thuật toán chỉ thay đổi cơ sở bằng cách trừ một bội nguyên của một vectơ khỏi một vectơ khác và bằng cách đổi chỗ hai vectơ. Cả hai bước đều có định thức $\pm 1$, nên theo @prop:latw-bases đầu ra là một cơ sở của $L$. Ta đã chỉ ra ở trên rằng đầu ra là rút gọn, nếu thuật toán dừng.

Với $i = 1, \ldots, n$, cho $L_i$ là dàn sinh bởi $b_1, \ldots, b_i$, và đặt $d_i = \prod_{j \le i} \lvert b_j^* \rvert^2$. Theo điều 1, áp dụng trong không gian sinh bởi $b_1, \ldots, b_i$, số $d_i$ bằng $(\det L_i)^2$, tức là định thức của ma trận Gram $(\langle b_j, b_l \rangle)_{j, l \le i}$. Ma trận đó có các phần tử nguyên và xác định dương, nên $d_i$ là một số nguyên dương. Đặt $D = d_1 d_2 \cdots d_n \ge 1$.

Theo điều 3, một bước rút gọn kích thước không thay đổi các $b_j^*$, nên nó giữ nguyên $D$. Một phép đổi chỗ $b_{k-1}$ và $b_k$ giữ nguyên tập $\{b_1, \ldots, b_i\}$ với mọi $i \ne k - 1$, nên nó chỉ thay đổi $d_{k-1}$. Vectơ Gram-Schmidt thứ $k-1$ mới là phần của $b_k$ trực giao với $b_1, \ldots, b_{k-2}$, tức là $b_k^* + \mu_{k,k-1} b_{k-1}^*$. Bình phương độ dài của nó là $\lvert b_k^* \rvert^2 + \mu_{k,k-1}^2 \lvert b_{k-1}^* \rvert^2$, nhỏ hơn $\delta \lvert b_{k-1}^* \rvert^2$ vì phép kiểm tra Lovász không qua được. Vậy phép đổi chỗ nhân $d_{k-1}$, và do đó nhân $D$, với một hệ số nhỏ hơn $\delta = \frac34$.

Lúc bắt đầu, $\lvert b_j^* \rvert \le \lvert b_j \rvert \le X$, nên $d_i \le X^{2i}$ và $D \le X^{2(1 + 2 + \cdots + n)} = X^{n(n+1)}$. Sau $s$ lần đổi chỗ, $1 \le D < (\frac34)^s X^{n(n+1)}$, nên $s < n(n+1) \log_{4/3} X$. Mỗi vòng lặp hoặc đổi chỗ và giảm $k$ đi không quá $1$, hoặc tăng $k$ lên $1$. Vậy số vòng lặp không vượt quá $n - 1 + 2s$, và thuật toán dừng.

(b) Điều kiện kích thước cho $\mu_{k,k-1}^2 \le \frac14$, nên điều kiện Lovász cho $\lvert b_k^* \rvert^2 \ge (\frac34 - \frac14) \lvert b_{k-1}^* \rvert^2 = \frac12 \lvert b_{k-1}^* \rvert^2$. Bằng quy nạp,
$$ \lvert b_j^* \rvert^2 \le 2^{i - j} \lvert b_i^* \rvert^2 \qquad \text{với } j \le i . $$ {#eq:latw-lll-decay}
Với $j = 1$ và $b_1^* = b_1$, điều này cho $\lvert b_1 \rvert^2 \le 2^{i-1} \lvert b_i^* \rvert^2 \le 2^{n-1} \lvert b_i^* \rvert^2$ với mọi $i$. Vậy theo điều 2, $\lvert b_1 \rvert^2 \le 2^{n-1} \min_i \lvert b_i^* \rvert^2 \le 2^{n-1} \lambda_1(L)^2$. Với cận thứ hai, nhân $n$ bất đẳng thức $\lvert b_1 \rvert^2 \le 2^{i-1} \lvert b_i^* \rvert^2$ với nhau:
$$ \lvert b_1 \rvert^{2n} \le 2^{0 + 1 + \cdots + (n-1)} \prod_i \lvert b_i^* \rvert^2 = 2^{n(n-1)/2} (\det L)^2 $$
theo điều 1. Lấy căn bậc $2n$.
:::

Định lý đếm các lần đổi chỗ, không đếm các phép toán trên bit. Mỗi vòng lặp dùng một số phép toán số học đa thức theo $n$. Lenstra, Lenstra và Lovász cũng chứng minh rằng mọi số $\mu_{ij}$ và $\lvert b_i^* \rvert^2$ luôn là các số hữu tỉ có kích thước đa thức, nên toàn bộ thuật toán chạy trong thời gian đa thức theo $n$ và $\log X$ [@lenstralenstralovasz1982]. Ta không nhắc lại phần đó của chứng minh.

Với dàn xuyên suốt, $X = \sqrt{37^2 + 23^2} = 43.57$, và cận trong (a) là $6 \log_{4/3} 43.57 = 78.7$ lần đổi chỗ. Số lần thật là 3. Cận còn xa mới chặt, và trong thực nghiệm, đầu ra của LLL cũng ngắn hơn nhiều so với điều (b) hứa hẹn. Nhưng tỉ số với vectơ ngắn nhất vẫn tăng theo hàm mũ của $n$, và trong các số chiều của các lược đồ trong chương này, tỉ số đó quá lớn để phá được chúng.

## Thuật toán mặt phẳng gần nhất

Babai biến một cơ sở đã rút gọn thành một thuật toán cho bài toán vectơ gần nhất [@babai1986]. Ý tưởng là làm tròn từng tọa độ một, từ hướng Gram-Schmidt cuối cùng xuống đến hướng đầu tiên.

::: algorithm alg:latw-babai (Mặt phẳng gần nhất)
1. đầu vào: một cơ sở $b_1, \ldots, b_n$ của $L$ và một điểm đích $t \in \mathbb{R}^n$
2. tính các $b_i^*$ theo @eq:latw-gram-schmidt, và đặt $u := t$
3. với $i = n, n - 1, \ldots, 1$:
4. $\quad$ $c_i := \lfloor \langle u, b_i^* \rangle / \lvert b_i^* \rvert^2 \rceil$ và $u := u - c_i b_i$
5. trả về $w = c_1 b_1 + \cdots + c_n b_n = t - u$
:::

Cái tên đến từ các mặt phẳng. Dàn nằm trên các siêu phẳng song song $c\, b_n + \operatorname{span}(b_1, \ldots, b_{n-1})$, $c \in \mathbb{Z}$, cách nhau $\lvert b_n^* \rvert$. Bước đầu tiên chọn mặt phẳng gần $t$ nhất, và phần còn lại của thuật toán giải cùng bài toán đó trong mặt phẳng này, với số chiều thấp hơn một. **Thuật toán mặt phẳng gần nhất** có hai loại bảo đảm.

::: proposition prop:latw-babai (Bảo đảm của Babai)
Cho $w$ là đầu ra của @alg:latw-babai.

(a) $t - w = \sum_i \theta_i b_i^*$ với $\lvert \theta_i \rvert \le \frac12$ với mọi $i$. Vậy $\lvert t - w \rvert^2 \le \frac14 \sum_i \lvert b_i^* \rvert^2$.

(b) Nếu có $v \in L$ với $\lvert t - v \rvert < \frac12 \min_i \lvert b_i^* \rvert$ thì $w = v$.
:::

::: proof
(a) Viết $u_i$ cho giá trị của $u$ sau bước ứng với $i$. Bước đó cho $\langle u_i, b_i^* \rangle = \langle u_{i+1}, b_i^* \rangle - c_i \lvert b_i^* \rvert^2$, vì $\langle b_i, b_i^* \rangle = \lvert b_i^* \rvert^2$. Vậy $\theta_i = \langle u_i, b_i^* \rangle / \lvert b_i^* \rvert^2$ là hiệu giữa một số và số nguyên gần nó nhất, và $\lvert \theta_i \rvert \le \frac12$. Các bước sau trừ đi các vectơ $b_j$ với $j < i$, là các vectơ trực giao với $b_i^*$, nên $u = t - w$ cuối cùng cũng có $\langle u, b_i^* \rangle = \theta_i \lvert b_i^* \rvert^2$. Các $b_i^*$ tạo thành một cơ sở trực giao của $\mathbb{R}^n$, nên $u = \sum_i \theta_i b_i^*$, và $\lvert u \rvert^2 = \sum_i \theta_i^2 \lvert b_i^* \rvert^2$.

(b) Giả sử $w \ne v$, viết $w - v = \sum_i a_i b_i$, và cho $k$ là chỉ số lớn nhất với $a_k \ne 0$. Như trong điều 2, $\langle w - v, b_k^* \rangle = a_k \lvert b_k^* \rvert^2$, và $\lvert a_k \rvert \ge 1$. Mặt khác $w - v = (t - v) - (t - w)$, nên theo (a)
$$ \lvert a_k \rvert \lvert b_k^* \rvert^2 \le \lvert \langle t - v, b_k^* \rangle \rvert + \lvert \theta_k \rvert \lvert b_k^* \rvert^2 < \tfrac12 \lvert b_k^* \rvert^2 + \tfrac12 \lvert b_k^* \rvert^2 , $$
ở đây ta dùng $\lvert \langle t - v, b_k^* \rangle \rvert \le \lvert t - v \rvert \lvert b_k^* \rvert$. Vậy $\lvert a_k \rvert < 1$, mâu thuẫn.
:::

Phần (a) nói rằng $t - w$ nằm trong hộp $\{\sum \theta_i b_i^* : \lvert \theta_i \rvert \le \frac12\}$, với các cạnh có độ dài $\lvert b_i^* \rvert$. Thể tích của hộp là $\det L$, và các bản sao của hộp quanh các điểm của dàn lát kín không gian. Với một cơ sở rút gọn LLL, sự suy giảm @eq:latw-lll-decay cho $\lvert t - w \rvert \le 2^{n/2} \operatorname{dist}(t, L)$; đây là @exr:latw-babai. Phần (b) nói rằng thuật toán giải được $\mathrm{BDD}_d$ với $d < \frac12 \min_i \lvert b_i^* \rvert$, và Mục 10.8 dùng thuật toán theo cách này.

```go file=examples/C9/lattices/lattice.go region=babai
// NearestPlane runs Babai's nearest plane algorithm on the basis b and the
// target t. It returns the coefficients c and the lattice point
// w = c[0] b[0] + ... + c[n-1] b[n-1].
func NearestPlane(b [][]int64, t []*big.Rat) ([]int64, []*big.Rat) {
    star, _, bb := GramSchmidt(b)
    u := make([]*big.Rat, len(t))
    for l := range t {
        u[l] = new(big.Rat).Set(t[l])
    }
    c := make([]int64, len(b))
    for i := len(b) - 1; i >= 0; i-- {
        c[i] = round(new(big.Rat).Quo(dot(u, star[i]), bb[i]))
        for l := range u {
            u[l].Sub(u[l], rat(c[i]*b[i][l]))
        }
    }
    w := make([]*big.Rat, len(t))
    for l := range t {
        w[l] = new(big.Rat).Sub(t[l], u[l])
    }
    return c, w
}
```

::: example ex:latw-babai (Mặt phẳng gần nhất với một cơ sở tốt và một cơ sở xấu)
Lấy điểm đích $t = (6, 4)$ trong dàn xuyên suốt.

Với cơ sở tốt, $b_2^* = (\frac{33}{10}, -\frac{11}{10})$ và $\lvert b_2^* \rvert^2 = \frac{121}{10}$. Bước $i = 2$ cho $\langle t, b_2^* \rangle / \lvert b_2^* \rvert^2 = \frac{154}{121} = 1.27$, nên $c_2 = 1$ và $u = (6, 4) - (3, -2) = (3, 6)$. Bước $i = 1$ cho $\frac{21}{10}$, nên $c_1 = 2$ và $u = (1, 0)$. Đầu ra là $w = 2(1, 3) + (3, -2) = (5, 4)$, ở khoảng cách $1$. Vì $1 < \frac12 \sqrt{10}$, phần (b) nói rằng $(5, 4)$ là điểm gần nhất.

Với cơ sở xấu, $b_2^* = \frac{1}{725}(-154, 253)$ và $\lvert b_2^* \rvert^2 = \frac{121}{725}$. Bước $i = 2$ cho $\frac{88}{121} = 0.73$, nên $c_2 = 1$ và $u = (-31, -19)$. Bước $i = 1$ cho $-\frac{979}{725} = -1.35$, nên $c_1 = -1$. Đầu ra là $w = -(23, 14) + (37, 23) = (14, 9)$, với bình phương khoảng cách $89$. Hộp của cơ sở tốt có kích thước khoảng $3.16 \times 3.48$, còn hộp của cơ sở xấu là $26.9 \times 0.41$. @fig:latw-babai vẽ cả hai.
:::

::: figure fig:latw-babai {fig=c9-latw-babai width=0.86}
Thuật toán mặt phẳng gần nhất trên dàn xuyên suốt với điểm đích $t = (6, 4)$ (dấu chéo). Bên trái: cơ sở tốt, hộp của nó với các cạnh $3.16$ và $3.48$ quanh đầu ra $(5, 4)$, và các đường $c\, b_2 + \mathbb{R} b_1$. Bên phải: cơ sở xấu, với hộp có các cạnh $26.9$ và $0.41$, dài và mảnh, và đầu ra $(14, 9)$, ở xa $t$.
:::

## Phá chữ ký có số dùng một lần ngắn

ECDSA, @def:eccr-ecdsa, ký một giá trị băm $h$ với một số dùng một lần mới $k$: $r = x(kG) \bmod N$ và $s = k^{-1}(h + rd) \bmod N$. Theo @prop:eccr-nonce-reuse, một số dùng một lần bị lặp lại làm lộ khóa $d$. Ở đây các số dùng một lần không bao giờ lặp lại, nhưng người ký rút chúng từ một khoảng quá nhỏ: $0 \le k < K$ với $K$ nhỏ hơn $N$ rất nhiều. Khi đó mỗi chữ ký làm lộ khoảng $\log_2(N/K)$ bit của $d$, và một dàn gom các bit đó lại [@howgravegraham2001].

Giải phương trình ký theo $k$: $k_i \equiv t_i d + h_i s_i^{-1}$ với $t_i = r_i s_i^{-1} \bmod N$. Kẻ tấn công biết $t_i$ và $h_i s_i^{-1}$, và biết rằng $k_i$ nhỏ. Việc căn giữa cả hai ẩn sẽ có ích. Đặt $c = (N - 1)/2$ và
$$ u_i = h_i s_i^{-1} + c\, t_i - \tfrac{K}{2} \bmod N, \qquad\text{nên}\qquad k_i - \tfrac{K}{2} \equiv t_i (d - c) + u_i \pmod N . $$ {#eq:latw-nonce}
Bây giờ $\lvert k_i - \frac{K}{2} \rvert \le \frac{K}{2}$ và $\lvert d - c \rvert \le \frac{N-1}{2}$. Chọn trọng số $W = 2 \lceil N/K \rceil$ và đặt $M = WK/2$, để $m$ phần tử đầu tiên dưới đây có độ lớn xấp xỉ hai phần tử cuối. Cho $L$ là dàn sinh bởi $m + 2$ hàng
$$ W N e_1, \ \ldots, \ W N e_m, \qquad (W t_1, \ldots, W t_m, 1, 0), \qquad (W u_1, \ldots, W u_m, 0, M) , $$
trong đó $e_i$ là vectơ chính tắc thứ $i$ có độ dài $m + 2$.

::: proposition prop:latw-nonce-attack (Vectơ ngắn ẩn)
Cho $(r_i, s_i)$ là các chữ ký trên $h_i$ với khóa $d$ và các số dùng một lần $0 \le k_i < K$, với $i = 1, \ldots, m$. Khi đó vectơ
$$ z = \bigl( W(k_1 - \tfrac{K}{2}), \ldots, W(k_m - \tfrac{K}{2}),\ d - c,\ M \bigr) $$
nằm trong $L$, và $\lvert z \rvert^2 \le (m + 1) M^2 + (\frac{N-1}{2})^2 < (m + 2) M^2$. Định thức của $L$ là $(WN)^m M$.
:::

::: proof
Theo @eq:latw-nonce, có các số nguyên $\ell_i$ với $k_i - \frac{K}{2} = t_i(d - c) + u_i - \ell_i N$. Vậy
$$ z = (d - c)(W t_1, \ldots, W t_m, 1, 0) + (W u_1, \ldots, W u_m, 0, M) - \sum_i \ell_i\, W N e_i \in L . $$
Mỗi phần tử trong $m$ phần tử đầu tiên có giá trị tuyệt đối không vượt quá $WK/2 = M$, và điều này cho cận. Bất đẳng thức cuối đúng vì $M = K \lceil N/K \rceil \ge N > \frac{N-1}{2}$. Ma trận của các hàng là tam giác dưới với đường chéo $WN, \ldots, WN, 1, M$, nên định thức của nó là $(WN)^m M$.
:::

::: algorithm alg:latw-nonce-attack (Số dùng một lần ngắn)
1. đầu vào: $G$ có cấp nguyên tố $N$, khóa công khai $Q$, các chữ ký $(r_i, s_i)$ trên $h_i$ với $i = 1, \ldots, m$, và cận $K$ của các số dùng một lần
2. tính $W$, $M$, $c$, các $t_i$ và các $u_i$, và cơ sở của $L$
3. chạy @alg:latw-lll trên cơ sở đó
4. với mỗi vectơ đầu ra $y$:
5. $\quad$ nếu $y_{m+2} = \pm M$, đặt $d' := \pm y_{m+1} + c \bmod N$, và nếu $d' G = Q$, trả về $d'$
6. trả về thất bại
:::

Phép so sánh với $Q$ ở bước 5 làm cho một câu trả lời sai không thể xảy ra. Thuật toán chỉ có thể thất bại. Vì sao phải xem mọi vectơ đầu ra, chứ không chỉ $b_1$? Vì $L$ chứa một vectơ còn ngắn hơn $z$: tổ hợp $N (W t_1, \ldots, W t_m, 1, 0) - \sum_i t_i\, W N e_i = (0, \ldots, 0, N, 0)$ có độ dài $N$, và $\lvert z \rvert$ lớn hơn. Vectơ đó không mang thông tin gì, và LLL thường trả nó về đầu tiên.

```go file=examples/C9/lattices/nonce.go region=nonce
// NonceLattice returns the basis of the lattice of the attack, for
// signatures whose nonces satisfy 0 <= k < K. Row i < m is W N e_i, row m is
// (W t_1, ..., W t_m, 1, 0) and row m+1 is (W u_1, ..., W u_m, 0, M), where
// t_i = r_i/s_i, u_i = h_i/s_i + c t_i - K/2 mod N and c = (N-1)/2. The
// vector (W(k_1 - K/2), ..., W(k_m - K/2), d - c, M) lies in the lattice.
func (c Curve) NonceLattice(sigs []Signature, K int64) (basis [][]int64, M int64) {
    m := len(sigs)
    w := 2 * ((c.N + K - 1) / K) // W = 2 ceil(N/K), so that W K/2 is about N
    M = w * K / 2
    half := (c.N - 1) / 2
    rowT := make([]int64, m+2)
    rowU := make([]int64, m+2)
    for i, sg := range sigs {
        e := make([]int64, m+2)
        e[i] = w * c.N
        basis = append(basis, e)
        t := mod(inv(sg.S, c.N)*sg.R, c.N)
        u := mod(inv(sg.S, c.N)*sg.H+half*t-K/2, c.N)
        rowT[i], rowU[i] = w*t, w*u
    }
    rowT[m], rowU[m+1] = 1, M
    return append(basis, rowT, rowU), M
}
```

::: example ex:latw-nonce (Một đường cong đồ chơi với các số dùng một lần 8 bit)
Gói Go dùng đường cong $y^2 = x^3 - 3x + 41$ trên $\mathbb{F}_{1019}$. Đường cong có $1021$ điểm, một số nguyên tố, nên điểm $G = (2, 166)$ có cấp $N = 1021$. Người ký rút các số dùng một lần với $0 < k < K = 256$, nên hai bit cao nhất trong mười bit của $k$ luôn bằng 0. Khi đó $W = 8$ và $M = 1024$. Mỗi lần thử rút một khóa $d$ mới, ký $m$ giá trị băm ngẫu nhiên, và chạy @alg:latw-nonce-attack. Trong 1000 lần thử cho mỗi $m$ (hạt giống 1021), số lần tìm được khóa như sau:

| số chữ ký $m$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| số khóa tìm được | 340 | 698 | 909 | 973 | 991 | 999 | 1000 |
:::

Bảng khớp với một phép đếm thông tin. Mỗi chữ ký làm lộ khoảng $\log_2(1021/256) = 2.0$ bit, và khóa có $\log_2 1021 = 10.0$ bit, nên ta cần khoảng $5$ chữ ký. Một phép đếm chính xác hơn: một khóa sai $d'$ làm cho cả $m$ số dùng một lần cùng nhỏ hơn $K$ với xác suất khoảng $(K/N)^m$, nên khoảng $1020 (256/1021)^m$ khóa sai khớp với dữ liệu. Con số đó là $4.0$ với $m = 4$, $1.0$ với $m = 5$ và $0.25$ với $m = 6$. Khi có nhiều khóa khớp, vectơ ngắn nhất không nhất thiết thuộc về khóa thật, và tấn công thường thất bại. Không có phép căn giữa của @eq:latw-nonce, tấn công yếu hơn nhiều: trong một phép thử bằng Python với $m = 10$, nó chỉ tìm được 56 khóa trong 100 lần.

Ở kích thước này, việc tìm qua cả $1020$ khóa nhanh hơn mọi dàn. Phương pháp dàn có ý nghĩa vì nó mở rộng được. Với một đường cong $256$ bit, việc tìm vét cạn là vô vọng. Nhưng nếu mỗi số dùng một lần làm lộ vài bit, một dàn có số chiều xấp xỉ số chữ ký vẫn tìm ra khóa, như Howgrave-Graham và Smart đã chỉ ra cho DSA [@howgravegraham2001]. Bài học cho người ký là bài học của @prop:eccr-nonce-reuse, ở dạng mạnh hơn: mọi bit của số dùng một lần phải có phân phối đều và được giữ bí mật.

::: pitfall pit:latw-lll-exact (LLL tìm một vectơ ngắn, không phải vectơ ngắn nhất)
@thm:latw-lll hứa hẹn một vectơ sai khác vectơ ngắn nhất không quá hệ số $2^{(n-1)/2}$. Điều đó đủ cho tấn công ở trên, vì vectơ ẩn ngắn khác thường so với phần còn lại của $L$. Điều đó không đủ để giải $\mathrm{SVP}$ hay $\mathrm{SVP}_\gamma$ với một hệ số $\gamma$ đa thức theo $n$. Các lược đồ của các mục sau chọn tham số sao cho không có vectơ nào ngắn khác thường theo nghĩa này.
:::

::: check chk:latw-lll
1. Tìm các vectơ Gram-Schmidt của cơ sở $(2, 0)$, $(1, 3)$, và kiểm tra rằng tích các độ dài của chúng bằng định thức.
2. Cơ sở $(1, 0)$, $(0, 1)$ có rút gọn LLL không? Còn cơ sở $(1, 0)$, $(1, 1)$?
3. Chạy @alg:latw-babai trên cơ sở $(1, 0)$, $(0, 1)$ của $\mathbb{Z}^2$ với điểm đích $(2.4, -0.7)$. Thuật toán trả về điểm nào?
:::
