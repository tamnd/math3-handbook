---
title: "Xác suất của một giây im lặng"
source: content/P7-mathematical-statistics/03-unbiased-estimation/01-unbi-opening.md
source_hash: "e898e670"
translator: agent
reviewed_by: ""
---

Cho $X_1, \ldots, X_{10}$ là các số đếm trong @eq:smod-counts, độc lập, có phân phối Poisson với trung bình $\lambda$. Tổng của chúng là $S = 36$. Xác suất để một giây không có hạt nào là $\psi(\lambda) = e^{-\lambda}$.

## Ba ước lượng

1. Tỉ lệ các giây không có hạt nào, với trung bình $e^{-\lambda}$.
2. [[maximum-likelihood-estimator|Ước lượng hợp lý cực đại]] $e^{-S/10}$.
3. Số $0.9^S$. Nó cũng có trung bình $e^{-\lambda}$.

Tổng $S$ có phân phối Poisson với trung bình $10 \lambda$, nên
$$ E_\lambda \, 0.9^S = \sum_{s=0}^\infty 0.9^s \, e^{-10 \lambda} \frac{(10 \lambda)^s}{s!} = e^{-10 \lambda} e^{9 \lambda} = e^{-\lambda} . $$ {#eq:unbi-silent-mean}

Phương sai của ước lượng thứ nhất là $\frac{1}{10} e^{-\lambda} (1 - e^{-\lambda})$. Phương sai của $0.9^S$ suy ra từ trung bình của $0.81^S$. Theo cùng phép tính tổng đó, trung bình này là $e^{-1.9 \lambda}$:
$$ \operatorname{Var}_\lambda 0.9^S = e^{-1.9 \lambda} - e^{-2\lambda} = e^{-2\lambda} ( e^{\lambda/10} - 1 ) . $$ {#eq:unbi-silent-variance}

Bảng sau cho các sai số bình phương trung bình tại $\lambda = 3.6$.

| ước lượng | giá trị | trung bình | sai số bình phương trung bình |
| --- | --- | --- | --- |
| tỉ lệ các giây im lặng | $0$ | $0.0273$ | $26.6 \cdot 10^{-4}$ |
| $e^{-S/10}$ | $0.0273$ | $0.0325$ | $4.35 \cdot 10^{-4}$ |
| $0.9^S$ | $0.0225$ | $0.0273$ | $3.24 \cdot 10^{-4}$ |

## Hai câu hỏi

*Có ước lượng không chệch nào tốt hơn không?* Không: theo @sec:unbi-umvu, không ước lượng không chệch nào có phương sai nhỏ hơn phương sai của $0.9^S$, với bất kỳ $\lambda$ nào.

*Một ước lượng có thể tốt đến mức nào?* Theo cận Cramér-Rao của P2 (@thm:mle-cramer-rao), không ước lượng không chệch nào có phương sai nhỏ hơn $\frac{\lambda}{10} e^{-2\lambda}$. Tại $\lambda = 3.6$, số này là $2.69 \cdot 10^{-4}$, nên cận là đúng, nhưng không ước lượng nào đạt được nó. Trong @sec:unbi-hcr, một cận không dùng đạo hàm cho đúng $3.24 \cdot 10^{-4}$.

Cả hai câu trả lời đều không nói gì về ước lượng thứ hai, vốn có độ chệch. Không cận nào tại một $\lambda$ đúng cho mọi ước lượng: hằng số $e^{-3.6}$ có sai số $0$ tại $\lambda = 3.6$. Trong @sec:unbi-van-trees, ta lấy trung bình theo $\lambda$.

::: check chk:unbi-opening
1. Mười số đếm có tổng $20$, và hai trong số đó bằng $0$. Tính ba ước lượng.
2. Với những số $a$ nào thì trung bình của $a^S$ bằng $e^{-2\lambda}$ với mọi $\lambda$? Khi nào ước lượng này có ích?
3. Chứng minh rằng cận $\frac{\lambda}{10} e^{-2\lambda}$ nhỏ hơn phương sai @eq:unbi-silent-variance với mọi $\lambda > 0$.
:::
