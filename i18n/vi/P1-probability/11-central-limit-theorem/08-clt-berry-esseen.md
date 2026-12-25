---
title: Sự hội tụ nhanh đến mức nào
source: content/P1-probability/11-central-limit-theorem/08-clt-berry-esseen.md
source_hash: "9ce258bc"
translator: agent
reviewed_by: ""
---

Định lý giới hạn trung tâm là một khẳng định về giới hạn: nó không nói $n$ phải lớn đến mức nào. Để có một khẳng định cho một $n$ cố định, ta cần một cận cho sai số
$$ D_n = \sup_{x \in \mathbb{R}} \big| \mathbb{P}(Z_n \le x) - \Phi(x) \big| . $$
Các ví dụ của chương này gợi ý rằng $D_n$ giảm như $\frac{1}{\sqrt n}$ và hằng số phụ thuộc vào độ lệch của phân phối. Năm 1941 và 1942, Andrew Berry và Carl-Gustav Esseen chứng minh điều này, độc lập với nhau [@berry1941] [@esseen1942].

## Cận Berry-Esseen

::: proposition prop:berry-esseen (Cận Berry-Esseen) {lean="none: thư viện này chỉ có sự hội tụ đều về luật chuẩn, chưa có cận trên cho tốc độ hội tụ"}
Cho $X_1, X_2, \ldots$ là i.i.d. với kỳ vọng $\mu$, phương sai $\sigma^2 > 0$ và mômen trung tâm tuyệt đối bậc ba hữu hạn $\rho = \mathbb{E}\big[|X_1 - \mu|^3\big]$. Đặt $Z_n = \frac{S_n - n\mu}{\sigma\sqrt n}$. Khi đó với mọi $n \ge 1$,
$$ \sup_{x \in \mathbb{R}} \big| \mathbb{P}(Z_n \le x) - \Phi(x) \big| \le \frac{C \rho}{\sigma^3 \sqrt n} \qquad \text{với } C = 0.4748 . $$ {#eq:clt-berry-esseen}
:::

Chứng minh so sánh các hàm đặc trưng của $Z_n$ và $Z$, và một bất đẳng thức của Esseen biến khoảng cách giữa chúng thành một cận cho các hàm phân phối. Nó nằm trong Tập P3. Giá trị của hằng số có một lịch sử dài. Esseen chứng minh cận với $C = 7.59$, và nhiều tác giả đã làm hằng số nhỏ hơn. Giá trị $0.4748$ là của Irina Shevtsova năm 2011 [@shevtsova2011]. Esseen cũng chứng minh rằng không hằng số nào dưới $0.4097$ đúng với mọi phân phối. Tỉ số $\frac{\rho}{\sigma^3}$ không phụ thuộc vào đơn vị đo, và nó ít nhất bằng 1, theo bất đẳng thức Jensen (@thm:jensen) áp dụng cho $|X_1 - \mu|^2$ và hàm lồi $y \mapsto y^{3/2}$.

Cận đúng với mọi $n$, không cần thêm điều kiện nào. Một vài giá trị của $\frac{\rho}{\sigma^3}$:

| phân phối | $\frac{\rho}{\sigma^3}$ | cận $\frac{0.4748 \rho}{\sigma^3 \sqrt n}$ tại $n = 100$ |
|:---|---:|---:|
| đồng xu cân đối, Bernoulli $\frac12$ | 1 | 0.047 |
| xúc xắc cân đối | 1.280 | 0.061 |
| mũ | 2.415 | 0.115 |
| Bernoulli $0.1$ | 2.733 | 0.130 |

Với một phân phối Bernoulli có tham số $p$, $\frac{\rho}{\sigma^3} = \frac{p^2 + q^2}{\sqrt{pq}}$, tăng không bị chặn khi $p \to 0$. Điều này khớp với @pit:clt-small-p: một $p$ nhỏ cần một $n$ lớn.

## Cận có sắc không

@fig:clt-berry-esseen so sánh khoảng cách thật $D_n$ với cận cho ba phân phối. Cả ba khoảng cách đều giảm như $\frac{1}{\sqrt n}$, nên lũy thừa $\frac12$ trong @eq:clt-berry-esseen là đúng.

::: figure fig:clt-berry-esseen {fig=p1-berry-esseen width=1}
Khoảng cách $D_n = \sup_x |\mathbb{P}(Z_n \le x) - \Phi(x)|$ theo $n$, trên thang lôgarit, cho phân phối Bernoulli với $p = 0.1$, đồng xu cân đối và phân phối mũ. Các đường nét đứt là các cận Berry-Esseen $\frac{0.4748 \rho}{\sigma^3\sqrt n}$. Mọi đường đều có hệ số góc $-\frac12$. Tại $n = 1000$, $\sqrt n \, D_n$ bằng $0.841$, $0.399$ và $0.133$; các cận cho $1.298$, $0.475$ và $1.146$.
:::

Với đồng xu cân đối, cận gần như đạt được. Sai số lớn nhất ở bước nhảy tại kỳ vọng: với $n$ chẵn, $D_n$ xấp xỉ một nửa của $\mathbb{P}(S_n = \frac n2)$, tức là $\frac12\sqrt{\frac{2}{\pi n}} = \frac{0.399}{\sqrt n}$ theo dạng địa phương của @thm:de-moivre-laplace. Cận là $\frac{0.4748}{\sqrt n}$. Vậy với các phân phối trên một lưới, riêng các bước nhảy đã buộc sai số có bậc $\frac{1}{\sqrt n}$, và không thể có cận tốt hơn.

Với phân phối mũ, sai số thật nhỏ hơn cận nhiều. Phân phối này có mật độ, nên không có bước nhảy, và sai số đến từ độ lệch. Một phân tích tinh hơn, khai triển Edgeworth, cho
$$ \mathbb{P}(Z_n \le x) = \Phi(x) - \frac{\gamma}{6\sqrt n}(x^2 - 1)\varphi(x) + o\Big(\frac{1}{\sqrt n}\Big) $$
với một phân phối có mật độ và $\gamma = \mathbb{E}[Y^3]$, độ lệch của @sec:clt-statement. Giá trị lớn nhất của $|x^2 - 1|\varphi(x)$ là $\varphi(0) = 0.399$, tại $x = 0$. Với phân phối mũ $\gamma = 2$, nên $\sqrt n \, D_n \to \frac{2 \cdot 0.399}{6} = 0.133$, giá trị trong hình.

## Đo khoảng cách bằng mô phỏng

Khi phân phối của $S_n$ không có công thức, ta có thể ước lượng $D_n$ bằng mô phỏng. Sinh $m$ bản sao độc lập của $Z_n$, và so sánh hàm phân phối thực nghiệm của chúng với $\Phi$. Hàm Go `StandardizedSums` của `examples/P1/galton` sinh các bản sao:

```go file=examples/P1/galton/galton.go region=standardize
z := make([]float64, reps)
scale := sigma * math.Sqrt(float64(n))
for j := range z {
    s := 0.0
    for i := 0; i < n; i++ {
        s += draw(rng)
    }
    z[j] = (s - float64(n)*mu) / scale
}
return z
```

Hàm `SupDistance` tính khoảng cách lớn nhất giữa hàm phân phối thực nghiệm của một mẫu và một hàm $F$ cho trước. Hàm thực nghiệm nhảy tại mỗi giá trị đã sắp xếp $x_{(i)}$ từ $\frac{i - 1}{m}$ lên $\frac im$, còn $F$ liên tục và tăng. Vậy khoảng cách lớn nhất nằm tại một trong các bước nhảy này, ở bên này hoặc bên kia:

```go file=examples/P1/galton/galton.go region=sup
xs := slices.Clone(samples)
slices.Sort(xs)
m := float64(len(xs))
d := 0.0
for i, x := range xs {
    // The empirical function jumps at x from i/m (or less, at ties) to (i+1)/m.
    d = max(d, float64(i+1)/m-F(x), F(x)-float64(i)/m)
}
return d
```

Với $m = 100000$ bản sao, phép kiểm thử của gói tìm được các khoảng cách sau. Mô phỏng thêm vào một nhiễu bậc $\frac{1}{\sqrt m} \approx 0.003$, nên với các giá trị nhỏ hơn chỉ hai chữ số đầu có ý nghĩa.

| $n$ | xúc xắc: khoảng cách | xúc xắc: cận | mũ: khoảng cách | mũ: cận |
|---:|---:|---:|---:|---:|
| 1 | 0.1450 | 0.6077 | 0.1587 | 1.1464 |
| 5 | 0.0526 | 0.2718 | 0.0586 | 0.5127 |
| 20 | 0.0277 | 0.1359 | 0.0307 | 0.2563 |
| 100 | 0.0129 | 0.0608 | 0.0144 | 0.1146 |

Mỗi khoảng cách nằm dưới cận của nó, nhỏ hơn từ 4 đến 9 lần. Từ $n = 5$ đến $n = 100$, $n$ tăng 20 lần, và các khoảng cách giảm $4.1$ lần, gần với $\sqrt{20} = 4.5$.

::: pitfall pit:clt-rule-of-thirty (Quy tắc ba mươi)
Một quy tắc thông dụng nói rằng xấp xỉ chuẩn là tốt khi $n \ge 30$. Ở phần giữa của phân phối, điều này thường đúng. Ở các đuôi, nó sai với các phân phối lệch. Với trung bình của 30 biến mũ, xấp xỉ chuẩn cho $\mathbb{P}(Z_{30} > 2.326) \approx 0.0100$. Giá trị thật là $0.0170$, và đuôi dưới $\mathbb{P}(Z_{30} < -2.326)$ bằng $0.0034$. Sai số cỡ này có ý nghĩa trong một phép kiểm định ở mức 1 phần trăm. Cận Berry-Esseen tại $n = 30$ là $0.21$, không nói được gì về các xác suất cỡ $0.01$. Cận kiểm soát sai số tuyệt đối, và một xác suất nhỏ có thể có sai số tương đối lớn.
:::

::: check chk:clt-berry-esseen
1. Tính $\frac{\rho}{\sigma^3}$ cho phân phối đều trên $[0, 1]$.
2. $n$ phải lớn đến mức nào để cận Berry-Esseen của đồng xu cân đối nhỏ hơn $0.01$?
3. Vì sao khoảng cách $D_n$ của một phân phối trên các số nguyên không thể nhỏ hơn khoảng một nửa bước nhảy lớn nhất của hàm phân phối của $Z_n$?
:::
