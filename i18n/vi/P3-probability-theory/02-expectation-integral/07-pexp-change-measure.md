---
title: Đổi xác suất
source: content/P3-probability-theory/02-expectation-integral/07-pexp-change-measure.md
source_hash: "0751e810"
translator: agent
reviewed_by: ""
---

Một hàm mật độ trên không gian mẫu biến một xác suất thành một xác suất khác. Trường hợp đơn giản nhất biến một đồng xu cân đối thành một đồng xu lệch, và khi đó một mô phỏng các lần tung đồng xu cân đối tính được các kỳ vọng cho đồng xu lệch.

::: example ex:pexp-reweight-coin (Một đồng xu lệch từ các lần tung đồng xu cân đối)
Tung một đồng xu cân đối $10$ lần và gọi $H$ là số mặt ngửa. Gán cho kết quả trọng số
$$ Z = (2p)^H \, \big(2(1 - p)\big)^{10 - H} , \qquad p = 0.7 . $$
Mỗi dãy có $H$ mặt ngửa có xác suất $2^{-10}$, và $2^{-10} Z = p^H (1 - p)^{10 - H}$, đúng bằng xác suất của dãy đó với một đồng xu có $\mathbb{P}(\text{mặt ngửa}) = p$. Vậy trung bình có trọng số của một hàm của các lần tung chính là kỳ vọng của hàm đó với đồng xu lệch. Chương trình rút $200\,000$ lượt, mỗi lượt gồm $10$ lần tung đồng xu cân đối, với hạt giống $5$, rồi lấy trung bình có trọng số của $H$:

```go file=examples/P3/integrability/integrability.go region=tilt
for range m {
    h := 0
    for range n {
        h += int(rng.Uint64() >> 63)
    }
    z := math.Pow(2*p, float64(h)) * math.Pow(2*(1-p), float64(n-h))
    mean += f(h) * z
    avgZ += z
}
return mean / float64(m), avgZ / float64(m)
```

Kết quả là $7.0586$, còn kỳ vọng chính xác với đồng xu lệch là $10 \cdot 0.7 = 7$. Trọng số trung bình là $1.0062$, gần kỳ vọng chính xác $1$ của nó. Sai số chuẩn của trung bình có trọng số vào khoảng $0.037$. Một mô phỏng trực tiếp đồng xu lệch có sai số chuẩn $0.003$, vì trong trung bình có trọng số, một vài lượt có nhiều mặt ngửa mang trọng số lớn.
:::

## Xác suất có hàm mật độ

::: definition def:pexp-change-measure (Phép đổi xác suất)
Cho $Z \ge 0$ là một biến ngẫu nhiên trên $(\Omega, \mathcal{F}, \mathbb{P})$ với $\mathbb{E}[Z] = 1$. Xác suất $\mathbb{Q}$ có hàm mật độ $Z$ là
$$ \mathbb{Q}(A) = \mathbb{E}\big[Z \mathbf{1}_A\big] , \qquad A \in \mathcal{F} . $$
Ta viết $Z = d\mathbb{Q}/d\mathbb{P}$, và $\mathbb{E}_\mathbb{Q}$ cho kỳ vọng theo $\mathbb{Q}$. Việc chuyển từ $\mathbb{P}$ sang $\mathbb{Q}$ là một **phép đổi xác suất**.
:::

$\mathbb{Q}$ là một xác suất: $\mathbb{Q}(\Omega) = \mathbb{E}[Z] = 1$, và tính cộng tính đếm được suy ra từ định lý hội tụ đơn điệu cho chuỗi. Đây là độ đo có mật độ của N6 (@prop:mct-density-measure) trên một không gian xác suất. Nó có tính chất: $\mathbb{P}(A) = 0$ kéo theo $\mathbb{Q}(A) = 0$. Định lý của Radon và Nikodym (N6, @thm:radn-radon-nikodym) cho chiều ngược lại: mọi xác suất $\mathbb{Q}$ trên $\mathcal{F}$ có tính chất này đều có một hàm mật độ $Z$, duy nhất hầu chắc chắn.

::: proposition prop:pexp-change-law (Kỳ vọng sau một phép đổi xác suất)
Cho $\mathbb{Q}$ có hàm mật độ $Z$ đối với $\mathbb{P}$.

1. Với mọi biến ngẫu nhiên $Y \ge 0$, $\mathbb{E}_\mathbb{Q}[Y] = \mathbb{E}[YZ]$. Một biến ngẫu nhiên $Y$ là $\mathbb{Q}$-khả tích khi và chỉ khi $YZ$ là $\mathbb{P}$-khả tích, và khi đó công thức trên vẫn đúng.
2. Nếu $Z > 0$ hầu chắc chắn thì $\mathbb{P}$ có hàm mật độ $1/Z$ đối với $\mathbb{Q}$.
3. Nếu $X$ là một biến ngẫu nhiên thì phân phối của nó theo $\mathbb{Q}$ là $\mu_X^\mathbb{Q}(B) = \mathbb{E}[Z \mathbf{1}\{X \in B\}]$. Nếu $Z = h(X)$ với một hàm đo được $h \ge 0$ thì $\mu_X^\mathbb{Q}$ có hàm mật độ $h$ đối với phân phối $\mu_X$ của $X$ theo $\mathbb{P}$.
:::

::: proof
1. Với $Y = \mathbf{1}_A$, công thức chính là định nghĩa của $\mathbb{Q}$. Nó mở rộng cho các hàm đơn giản $Y \ge 0$ nhờ tính tuyến tính, và cho mọi $Y \ge 0$ nhờ quy trình chuẩn: lấy các hàm đơn giản $0 \le Y_k \uparrow Y$, rồi dùng định lý hội tụ đơn điệu theo $\mathbb{Q}$ và theo $\mathbb{P}$, vì $Y_k Z \uparrow YZ$. Trường hợp khả tích suy ra bằng cách xét $Y^+$ và $Y^-$.

2. Theo phần 1 với $Y = \mathbf{1}_A / Z$, một biến xác định hầu chắc chắn, ta có $\mathbb{E}_\mathbb{Q}[\mathbf{1}_A / Z] = \mathbb{E}[\mathbf{1}_A \mathbf{1}\{Z > 0\}] = \mathbb{P}(A)$.

3. Công thức thứ nhất là phần 1 với $Y = \mathbf{1}\{X \in B\}$. Nếu $Z = h(X)$ thì $\mathbb{E}[h(X) \mathbf{1}\{X \in B\}] = \int_B h \, d\mu_X$ theo @thm:pexp-change-variables.
:::

Trong @ex:pexp-reweight-coin, hàm mật độ là $Z = h(H)$ với $h(k) = (2p)^k (2(1 - p))^{10 - k}$. Theo phần 3, phân phối của $H$ theo $\mathbb{Q}$ có các trọng số $h(k) \binom{10}{k} 2^{-10} = \binom{10}{k} p^k (1 - p)^{10 - k}$, tức là phân phối nhị thức với tham số $p$. @fig:pexp-tilt vẽ hàm mật độ và hai phân phối.

::: figure fig:pexp-tilt {fig=p3-pexp-tilt width=1.0 panels=2}
Một đồng xu cân đối được gán lại trọng số để thành một đồng xu có $\mathbb{P}(\text{mặt ngửa}) = 0.7$, với mười lần tung. (a) Hàm mật độ $Z$ theo số mặt ngửa $H$, trên thang lôgarit: nó nằm dưới mức nét đứt $1$ khi $H \le 6$ và nằm trên mức đó khi $H \ge 7$. (b) Phân phối của $H$ theo $\mathbb{P}$, là phân phối nhị thức với $p = \frac12$, và theo $\mathbb{Q}$, là phân phối nhị thức với $p = 0.7$. Mỗi cột của phân phối thứ hai bằng cột tương ứng của phân phối thứ nhất nhân với $Z$.
:::

## Phép nghiêng mũ

Hàm mật độ trong @ex:pexp-reweight-coin có một dạng đặc biệt. Với $\theta = \log\frac{p}{1 - p}$, nó bằng $Z = e^{\theta H} / \mathbb{E}[e^{\theta H}]$, vì $\mathbb{E}[e^{\theta H}] = \big(\frac{1 + e^\theta}{2}\big)^{10}$. Tổng quát, cho $X$ là một biến ngẫu nhiên có hàm sinh mômen $M(\theta) = \mathbb{E}[e^{\theta X}]$ hữu hạn trong một lân cận của một $\theta$ nào đó. Phép nghiêng mũ của $\mathbb{P}$ theo $X$ là phép đổi xác suất với hàm mật độ
$$ Z_\theta = \frac{e^{\theta X}}{M(\theta)} . $$ {#eq:pexp-tilt}
Theo phần 1 của @prop:pexp-change-law, kỳ vọng của $X$ theo xác suất đã nghiêng là $\mathbb{E}[X e^{\theta X}] / M(\theta) = M'(\theta)/M(\theta)$, trong đó việc lấy đạo hàm dưới dấu tích phân hợp lệ nhờ định lý hội tụ bị trội ở gần một điểm trong. Vậy phép nghiêng dời kỳ vọng của $X$ tới một giá trị ta chọn. Chương 8 dùng ý tưởng này để chứng minh định lý Cramér: nó nghiêng xác suất sao cho một giá trị hiếm của trung bình mẫu trở thành giá trị điển hình, và trả giá cho điều đó bằng hàm mật độ.

::: pitfall pit:pexp-singular-sequences (Dãy vô hạn không có hàm mật độ)
Với $n$ lần tung, hàm mật độ là $Z_n = (2p)^{H_n} (2(1 - p))^{n - H_n}$, và nó là một hàm mật độ với mọi $n$. Với dãy vô hạn các lần tung thì không có hàm mật độ. Theo luật mạnh số lớn, $H_n/n \to \frac12$ hầu chắc chắn theo $\mathbb{P}$ và $H_n/n \to p$ hầu chắc chắn theo $\mathbb{Q}$, nên biến cố $\{H_n/n \to p\}$ có xác suất $0$ theo $\mathbb{P}$ và $1$ theo $\mathbb{Q}$. Hai phân phối này kỳ dị lẫn nhau. Các trọng số cho thấy điều này trong một mô phỏng: $\mathbb{E}[Z_n^2] = 1.16^n$, bằng $4.41$ khi $n = 10$ và khoảng $2.8 \times 10^6$ khi $n = 100$, nên trung bình có trọng số trở nên vô dụng với các lượt dài.
:::

::: check chk:pexp-change-measure
1. Cho $\mathbb{P}$ là phân phối đều trên $\{1, \ldots, 6\}$ và $Z(k) = k/3.5$. Hãy tìm $\mathbb{Q}(\{6\})$ và $\mathbb{E}_\mathbb{Q}[X]$, trong đó $X(k) = k$.
2. Cho $X$ có phân phối chuẩn tắc theo $\mathbb{P}$ và $Z = e^{\theta X - \theta^2/2}$. Hãy tìm phân phối của $X$ theo $\mathbb{Q}$.
3. Vì sao @def:pexp-change-measure phải đòi hỏi $\mathbb{E}[Z] = 1$?
:::
