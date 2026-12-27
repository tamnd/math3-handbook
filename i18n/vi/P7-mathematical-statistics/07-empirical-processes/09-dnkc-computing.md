---
title: "Tính toán"
source: content/P7-mathematical-statistics/07-empirical-processes/09-dnkc-computing.md
source_hash: "f7b0a6d6"
translator: agent
reviewed_by: ""
---

Chuỗi trong @eq:dnkc-kolmogorov hội tụ nhanh khi $x$ lớn và hội tụ chậm ở gần $0$. Một chuỗi thứ hai hội tụ nhanh ở gần $0$.

::: algorithm alg:dnkc-kolmogorov (Hàm phân phối Kolmogorov)
Đầu vào: $x > 0$. Đầu ra: $K(x)$ với sai số nhỏ hơn $10^{-20}$, không kể sai số làm tròn.

1. Với $x \ge 1$, lấy $1 - 2 \sum_{j=1}^4 (-1)^{j+1} e^{-2 j^2 x^2}$.
2. Với $x < 1$, lấy $\frac{\sqrt{2\pi}}{x} \sum_{j=1}^4 e^{-(2j-1)^2 \pi^2 / (8 x^2)}$.
:::

::: proof
Tổng đầy đủ trong bước 1 là $\sum_{j \in \mathbb{Z}} (-1)^j e^{-2 j^2 x^2}$. Theo công thức tổng Poisson, tổng này bằng tổng trên mọi số nguyên $m$ của biến đổi Fourier của $t \mapsto e^{-2 t^2 x^2}$ tại các tần số $m + \frac12$. Biến đổi đó là $\xi \mapsto \sqrt{\pi/2} \, x^{-1} e^{-\pi^2 \xi^2 / (2 x^2)}$. Các số hạng ứng với $m$ và $-m - 1$ bằng nhau, và ta được tổng đầy đủ trong bước 2. Với $x \ge 1$, số hạng đầu tiên bị bỏ đi không vượt quá $2 e^{-50}$, và các số hạng giảm dần về giá trị tuyệt đối và đổi dấu luân phiên. Với $x < 1$, tổng các số hạng bị bỏ đi nhỏ hơn $10^{-40}$.
:::

Xác suất đuôi chính xác cho hai mẫu cỡ $n$ cần các số nguyên có khoảng $2n$ chữ số nhị phân.

```go file=examples/P7/empproc/empproc.go region=two-samples
sum := new(big.Int)
for j := int64(1); j*k <= n; j++ {
    c := new(big.Int).Binomial(2*n, n+j*k)
    if j%2 == 0 {
        c.Neg(c)
    }
    sum.Add(sum, c)
}
sum.Lsh(sum, 1)
return new(big.Rat).SetFrac(sum, new(big.Int).Binomial(2*n, n))
```

::: example ex:dnkc-band (Một dải cho một hàm phân phối)
Với $n = 100$, bất đẳng thức Dvoretzky, Kiefer và Wolfowitz [@dvoretzky1956] với hằng số Massart [@massart1990] (@thm:desc-dkw) cho $P(\sup_t \lvert F_n(t) - F(t) \rvert > \varepsilon) \le 2 e^{-200 \varepsilon^2}$ với mọi $F$. Cận này bằng $0.05$ khi $\varepsilon = \sqrt{\ln 40 / 200}$. Vậy dải $F_n \pm 0.1358$ chứa $F$ với xác suất ít nhất $0.95$. Phân phối giới hạn cho $1.3581/10$, trùng với số trên đến bốn chữ số. Nhưng bất đẳng thức đúng với mỗi $n$.
:::

::: example ex:dnkc-normality (Một kiểm định với các tham số được ước lượng)
Liệu $20$ giá trị có đến từ một phân phối chuẩn nào đó không? Gọi $\hat D$ là khoảng cách lớn nhất giữa $F_n$ và hàm phân phối chuẩn có kỳ vọng và độ lệch chuẩn bằng trung bình và độ lệch chuẩn (với $n - 1$) của dữ liệu. Khi đó dùng bảng của $K$ là sai (@pit:perm-ks-estimated). Phân phối của $\hat D$ không phụ thuộc vào kỳ vọng và phương sai, nên ta có thể mô phỏng phân phối này với $N(0, 1)$. Trong $100{,}000$ mẫu mô phỏng (hạt giống $20$, $7$), điểm 5 phần trăm của $\hat D$ là $0.1918$, với sai số chuẩn $0.0003$. Một bảng đã công bố ghi $0.1920$ [@abdimolin2007]. Khi biết kỳ vọng và phương sai, điểm này là $0.2946$ trong cùng các mẫu đó (giá trị chính xác là $0.2941$). Nếu dùng điểm này với các tham số được ước lượng, kiểm định bác bỏ một phân phối chuẩn trong khoảng $1$ trên $10{,}000$ trường hợp, chứ không phải trong $5$ trên $100$ trường hợp. Lilliefors [@lilliefors1967] đã lập một bảng như vậy bằng mô phỏng.
:::

::: check chk:dnkc-computing
1. Tính $K(0.5)$ đến bốn chữ số bằng một số hạng của chuỗi thứ hai.
2. Vì sao phân phối của $\hat D$ không phụ thuộc vào kỳ vọng và phương sai?
3. Bất đẳng thức cho nửa độ rộng nào với $n = 400$ và $95$ phần trăm?
:::
