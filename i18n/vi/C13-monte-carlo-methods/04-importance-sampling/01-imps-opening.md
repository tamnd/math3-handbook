---
title: "Năm độ lệch chuẩn"
source: content/C13-monte-carlo-methods/04-importance-sampling/01-imps-opening.md
source_hash: "e4b2ba8f"
translator: agent
reviewed_by: ""
---

Một biến cố hiếm khó ước lượng vì hầu như không mẫu nào trúng nó. Lấy mẫu quan trọng rút các mẫu từ một phân phối khác, dưới phân phối đó biến cố là thường gặp, và hiệu chỉnh mỗi mẫu bằng một trọng số. Mục này cho thấy phần lợi trên một đuôi của phân phối chuẩn.

## Một đuôi mà Monte Carlo thô không nhìn thấy

Cho $Z$ là một biến chuẩn tắc, với mật độ $\varphi(x) = (2\pi)^{-1/2} e^{-x^2/2}$. Trong công thức này, và trong mọi mật độ chuẩn của chương này, $\pi$ là số $3.14159\ldots$; ở mọi chỗ khác, $\pi$ là phân phối mục tiêu. Ta muốn tính

$$ p = \mathbb{P}(Z > 5) = 2.86651572 \cdot 10^{-7} . $$

Chương trình trong examples/C13/impsamp tính $p$ từ hàm sai số bù. @sec:mcin-cost đã tìm ra cái giá của ước lượng thô, tức là tỉ lệ các lần trúng trong $n$ lần rút $Z$. Sai số tương đối của nó là $\sqrt{(1 - p)/(np)}$ theo @eq:mcin-relative-error, nên sai số tương đối $0.1$ cần $3.49 \cdot 10^8$ lần rút. Với $n = 10^6$ lần rút, xác suất không có lần trúng nào là $(1 - p)^{10^6} = 0.75$. Chương trình đã rút $10^6$ giá trị với hạt giống $(2026, 4)$ của bộ sinh PCG của Go, và không giá trị nào lớn hơn 5. Giá trị ước lượng bằng 0 và phương sai mẫu của nó bằng 0, nên lần chạy báo cáo 0 với một thanh sai số có độ rộng 0 (@pit:mcin-zero-hits).

## Rút ở nơi có biến cố

Thay vào đó, hãy rút $X$ từ phân phối chuẩn $\mathcal{N}(5, 1)$, với mật độ $\varphi(x - 5)$ (@fig:imps-opening). Bây giờ một nửa số lần rút rơi vào phía trên 5. Các lần rút này đến từ một phân phối sai, nên ta hiệu chỉnh mỗi lần rút bằng tỉ số của hai mật độ,

$$ w(x) = \frac{\varphi(x)}{\varphi(x - 5)} = e^{-5x + 25/2} . $$

Với mỗi hàm bị chặn $g$, trọng số xóa bỏ phép đổi phân phối:

$$ \mathbb{E}[g(X) w(X)] = \int g(x) \frac{\varphi(x)}{\varphi(x - 5)} \varphi(x - 5) \, dx = \mathbb{E}[g(Z)] . $$

Với $g = \mathbf{1}_{(5, \infty)}$, trung bình của $n$ số hạng $w(X_i) \mathbf{1}\{X_i > 5\}$ là một ước lượng không chệch của $p$. Chương trình chạy ước lượng này với hạt giống $(2026, 4)$. Sai số chuẩn là $s_n/\sqrt{n}$, với $s_n$ là độ lệch chuẩn mẫu của các số hạng.

| $n$ | giá trị ước lượng | sai số chuẩn | sai số chuẩn chia cho giá trị ước lượng | sai số chia cho sai số chuẩn |
| --- | --- | --- | --- | --- |
| $10^2$ | $2.893489 \cdot 10^{-7}$ | $6.542 \cdot 10^{-8}$ | $0.226$ | $0.04$ |
| $10^4$ | $3.000162 \cdot 10^{-7}$ | $7.014 \cdot 10^{-9}$ | $0.0234$ | $1.91$ |
| $10^6$ | $2.879810 \cdot 10^{-7}$ | $6.853 \cdot 10^{-10}$ | $0.00238$ | $1.94$ |

Một trăm lần rút đã cho đúng bậc độ lớn, và $10^4$ lần rút cho hai chữ số. Tại $n = 10^4$, sai số là $4.7\%$, khoảng hai lần sai số chuẩn. Một sai số cỡ này hoặc lớn hơn xảy ra trong khoảng $6\%$ số lần chạy. Khoảng của @thm:mcin-clt-interval với $z = 1.96$ phủ $p$ trong cả ba lần chạy, sát nút tại $n = 10^4$ và $n = 10^6$.

Ta có thể tính chính xác phương sai. Một số hạng có mômen bậc hai $\mathbb{E}[w(X)^2 \mathbf{1}\{X > 5\}] = e^{25} \, \mathbb{P}(Z > 10) = 5.486667 \cdot 10^{-13}$, theo @exr:imps-shift-variance. Vậy phương sai của một số hạng chia cho $p^2$ là $5.486667 \cdot 10^{-13}/p^2 - 1 = 5.6773$. Với ước lượng thô, cùng tỉ số đó là $(1 - p)/p = 3.4886 \cdot 10^6$. Sai số tương đối $0.1$ cần $5.6773/0.01 = 568$ lần rút dịch chuyển, so với $3.49 \cdot 10^8$ lần rút thô. Ta tiết kiệm được một thừa số $6 \cdot 10^5$.

::: check chk:imps-opening

1. Với phân phối đề xuất dịch chuyển, bao nhiêu lần rút cho sai số chuẩn tương đối $0.01$ đối với $p$?
2. Trọng số $w(x) = e^{-5x + 25/2}$ vượt quá 1 ở đâu? Những điểm như vậy có đóng góp vào giá trị ước lượng của $p$ không?
3. Vì sao phân phối đề xuất $\mathcal{N}(10, 1)$ lại tồi hơn $\mathcal{N}(5, 1)$? Hãy nêu lý do bằng lời.
:::
