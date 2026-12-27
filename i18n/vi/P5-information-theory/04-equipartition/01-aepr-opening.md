---
title: "Một nghìn đồng xu lệch"
source: content/P5-information-theory/04-equipartition/01-aepr-opening.md
source_hash: "421a1925"
translator: agent
reviewed_by: ""
---

Lấy đồng xu cho $1$ với xác suất $0.1$ và cho $0$ với xác suất $0.9$, rồi tung nó $1000$ lần. Ta chờ đợi từ nào?

Từ có xác suất lớn nhất là $00 \ldots 0$. Mỗi chữ số $1$ thay cho một chữ số $0$ làm xác suất bị chia cho $9$, nên không từ nào khác có xác suất lớn như vậy. Xác suất của từ này là $0.9^{1000} = 1.7 \cdot 10^{-46}$, tức là $2^{-152.0}$. Nhưng không ai chờ đợi sẽ thấy nó. Nếu một người bạn kể rằng $1000$ lần tung không cho một chữ số $1$ nào, thì ta nghĩ rằng đồng xu ấy không phải là đồng xu mà người ta đã hứa với ta.

Một từ có $k$ chữ số $1$ có xác suất $0.1^k \cdot 0.9^{1000 - k}$. Với $k = 100$, số này là $2^{-469.0}$. Vậy từ gồm toàn chữ số $0$ có xác suất gấp $9^{100} = 2^{317}$ lần xác suất của mỗi từ có $100$ chữ số $1$. Tuy vậy, số chữ số $1$ bằng $100$ thường xuyên hơn nhiều so với bằng $0$. Lý do là có rất nhiều từ có $100$ chữ số $1$: số các từ này là $\binom{1000}{100}$, khoảng $2^{464.4}$.

Bảng sau cho thấy cả hai hiệu ứng. Mọi lôgarit đều có cơ số $2$.

| Số chữ số $1$ | $\log$ của số từ | $\log$ của xác suất của một từ | Xác suất của tất cả các từ này |
| --- | --- | --- | --- |
| $0$ | $0$ | $-152.0$ | $1.7 \cdot 10^{-46}$ |
| $50$ | $282.3$ | $-310.5$ | $3.2 \cdot 10^{-9}$ |
| $85$ | $415.1$ | $-421.4$ | $0.0122$ |
| $100$ | $464.4$ | $-469.0$ | $0.0420$ |
| $115$ | $510.2$ | $-516.5$ | $0.0119$ |
| $150$ | $605.0$ | $-627.5$ | $1.7 \cdot 10^{-7}$ |

Từ hàng này sang hàng sau, số từ tăng lên và xác suất của mỗi từ giảm xuống. Gần $100$ chữ số $1$, hai hiệu ứng cân bằng nhau. Các số mũ $464.4$ và $469.0$ chênh nhau chưa đến $5$, mặc dù cả hai đều lớn.

## Một danh sách ngắn

Bây giờ ta muốn có một danh sách từ chứa kết quả với xác suất cao. Danh sách tất cả các từ có $2^{1000}$ mục, và ta cần $1000$ bit để chỉ ra một mục. Hãy chỉ lấy các từ có từ $85$ đến $115$ chữ số $1$. Số các từ này và xác suất của chúng là
$$ \sum_{k=85}^{115} \binom{1000}{k} \approx 2^{510.4} , \qquad \sum_{k=85}^{115} \binom{1000}{k} \, 0.1^k \, 0.9^{1000 - k} \approx 0.898 . $$ {#eq:aepr-band}
Vậy $511$ bit là đủ trong $898$ trên $1000$ trường hợp. Ta tiết kiệm được gần một nửa số bit. Danh sách này chỉ chứa phần $2^{-489.6}$ của tất cả các từ.

Chương trình tính cả hai tổng bằng số nguyên chính xác, nên việc làm tròn không thể làm hỏng kết quả. Xác suất của chữ số $1$ là phân số `a/b`, và mọi từ có mẫu số chung $b^n$.

```go file=examples/P5/typical/typical.go region=band
// Band returns the logarithm of the number of words of n bits with lo to hi
// ones, and their probability if a bit is 1 with the chance a/b.
func Band(n, lo, hi, a, b int64) (logSize, prob float64) {
    size, weight := new(big.Int), new(big.Int)
    for k := lo; k <= hi; k++ {
        c := new(big.Int).Binomial(n, k)
        size.Add(size, c)
        weight.Add(weight, c.Mul(c, wordWeight(n, k, a, b)))
    }
    prob, _ = new(big.Rat).SetFrac(weight, power(b, n)).Float64()
    return Log2(size), prob
}
```

Số $469.0$ là $1000 \cdot h(0.1)$, trong đó $h$ là hàm entropy nhị phân của Chương 1. Vậy ở đây entropy xuất hiện như một số mũ. Một từ có $100$ chữ số $1$ có xác suất $2^{-1000 \, h(0.1)}$, và các từ xuất hiện có số mũ gần bằng số này. Phần còn lại của chương giải thích ba điều về bức tranh này:

1. vì sao số mũ của từ xuất hiện ở gần $nH$, với mỗi phân phối chứ không chỉ với đồng xu;
2. ta cần bao nhiêu từ để đạt một xác suất cho trước, chẳng hạn $0.99$;
3. cái gì thay thế $H$ nếu các chữ cái phụ thuộc lẫn nhau.

::: check chk:aepr-opening
1. Trong $1000$ lần tung đồng xu này, từ nào có xác suất lớn hơn: từ $00 \ldots 0$, hay một từ cố định có chữ số $1$ ở các vị trí $1, \ldots, 100$ và chữ số $0$ ở các vị trí khác? Số chữ số $1$ nào có xác suất lớn hơn, $0$ hay $100$?
2. Bức tranh này trông như thế nào với một đồng xu cân đối? Khi đó cần bao nhiêu từ cho xác suất $0.898$?
3. Ở hàng $100$ chữ số $1$, các số mũ trong bảng có tổng $464.4 - 469.0 = -4.6$. Số $2^{-4.6}$ có nghĩa là gì?
:::
