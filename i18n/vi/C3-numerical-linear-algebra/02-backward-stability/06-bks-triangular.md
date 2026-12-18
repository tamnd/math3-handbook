---
title: Hệ tam giác
source: content/C3-numerical-linear-algebra/02-backward-stability/06-bks-triangular.md
source_hash: "8b56278b"
translator: agent
reviewed_by: ""
---

Phép thế là bước cuối của mọi bộ giải trực tiếp: LU, Cholesky và QR đều kết thúc bằng một hoặc hai hệ tam giác. C1 đã chứng minh rằng phép thế xuôi là ổn định ngược theo nghĩa mạnh nhất (@thm:dls-triangular-backward): nghiệm tính được $\hat{x}$ thỏa
$$ (T + \Delta T) \hat{x} = b , \qquad \lvert \Delta T \rvert \le \gamma_n \lvert T \rvert , $$ {#eq:bks-triangular-backward}
với một ma trận tam giác dưới $T$, và điều tương tự đúng cho phép thế ngược. Trong ngôn ngữ của @sec:bks-backward-error, $\omega_{\lvert T \rvert, 0}(\hat{x}) \le \gamma_n$. Thay đổi $\Delta T$ là tương đối với từng phần tử, và $b$ hoàn toàn không thay đổi.

## Sai số thuận

Một sai số ngược theo thành phần đòi hỏi các số điều kiện theo thành phần của Chương 1 (@def:cond-skeel). Với $\Delta b = 0$, thừa số 2 của @eq:cond-componentwise-bound biến mất.

::: proposition prop:bks-triangular-componentwise (Sai số thuận của phép thế) {lean="none: the rounding model is an assumption about the hardware, as in A2"}
Cho $T$ là một ma trận tam giác khả nghịch cấp $n$, và cho $\hat{x}$ là nghiệm của $Tx = b$ được tính bằng phép thế theo mô hình chuẩn. Nếu $\gamma_n \operatorname{cond}(T) < 1$, thì
$$ \frac{\lVert x - \hat{x} \rVert_\infty}{\lVert x \rVert_\infty} \le \frac{\gamma_n \operatorname{cond}(T, x)}{1 - \gamma_n \operatorname{cond}(T)} . $$ {#eq:bks-triangular-forward}
:::

::: proof
Theo @eq:bks-triangular-backward, $T \hat{x} = b - \Delta T \hat{x} = T x - \Delta T \hat{x}$, nên $x - \hat{x} = T^{-1} \Delta T \, \hat{x}$. Lấy môđun theo từng phần tử và dùng $\lvert \hat{x} \rvert \le \lvert x \rvert + \lvert x - \hat{x} \rvert$:
$$ \lvert x - \hat{x} \rvert \le \gamma_n \lvert T^{-1} \rvert \, \lvert T \rvert \, \lvert x \rvert + \gamma_n \lvert T^{-1} \rvert \, \lvert T \rvert \, \lvert x - \hat{x} \rvert . $$
Lấy chuẩn $\infty$, chuẩn này đơn điệu. Điều này cho $\lVert x - \hat{x} \rVert_\infty \le \gamma_n \operatorname{cond}(T, x) \lVert x \rVert_\infty + \gamma_n \operatorname{cond}(T) \lVert x - \hat{x} \rVert_\infty$. Giải ra $\lVert x - \hat{x} \rVert_\infty$.
:::

## Chính xác hơn mức $\kappa$ dự đoán

Cận @eq:bks-triangular-forward chứa $\operatorname{cond}(T, x)$, số này có thể nhỏ hơn rất nhiều so với $\kappa_\infty(T)$. Khi đó phép thế chính xác hơn rất nhiều so với mức mà quy tắc theo chuẩn $\kappa_\infty(T) u$ dự đoán. N. Higham đã chỉ ra rằng điều này thường xảy ra trong thực hành [@higham2002, Chapter 8]. Điều này đúng cho các nhân tử tam giác của một số phân tích có chọn trụ, chẳng hạn $R$ của QR với chọn trụ theo cột hoặc nhân tử của Cholesky với chọn trụ toàn phần. Với chúng, $\operatorname{cond}(T, x)$ thường nhỏ ngay cả khi $\kappa(T)$ rất lớn.

Phép thử `TestTriangular` cho thấy hiệu ứng này với các ma trận tam giác dưới có các phần tử chuẩn độc lập. Các ma trận này có điều kiện xấu, và điều kiện của chúng tăng nhanh theo $n$. Với mỗi $n$, phép thử tính $\kappa_\infty(L)$, $\operatorname{cond}(L)$ và $\operatorname{cond}(L, x)$ bằng một ma trận nghịch đảo trong số học 512 bit, và sai số tương đối của phép thế xuôi trong độ chính xác kép.

| $n$ | $\kappa_\infty(L)$ | $\operatorname{cond}(L)$ | $\operatorname{cond}(L, x)$ | sai số |
| --- | --- | --- | --- | --- |
| 10 | $1.77 \cdot 10^3$ | 413 | 13.8 | $2.46u$ |
| 20 | $5.19 \cdot 10^{11}$ | $6.92 \cdot 10^9$ | 36.7 | $2.86u$ |
| 40 | $1.81 \cdot 10^{12}$ | $6.58 \cdot 10^{10}$ | 214 | $24.9u$ |
| 60 | $6.89 \cdot 10^{19}$ | $2.50 \cdot 10^{18}$ | 133 | $13.2u$ |

Với $n = 60$, quy tắc theo chuẩn dự đoán không có chữ số đúng nào, vì $\kappa_\infty(L) u \approx 7600$. Thế nhưng sai số là $13.2u$, khoảng $10^{-1}$ lần $\operatorname{cond}(L, x) u$. Với $n \le 40$, cận @eq:bks-triangular-forward áp dụng được, và phép thử kiểm tra nó. Với $n = 60$ nó không áp dụng được, vì $\gamma_{60} \operatorname{cond}(L) \approx 1.7 \cdot 10^4$. Tử số $\gamma_n \operatorname{cond}(L, x) \approx 8 \cdot 10^3 u$ của nó vẫn là một ước lượng trên của sai số trong phép thử này.

Bài học vượt ra ngoài các hệ tam giác. Số điều kiện theo chuẩn mô tả thay đổi tệ nhất của dữ liệu. Phép thế không bao giờ tạo ra một thay đổi như vậy, vì sai số ngược của nó là theo thành phần. Vì vậy số điều kiện đúng cho nó là số điều kiện theo thành phần.

::: check chk:bks-triangular
1. Cho $T$ có các hàng $(1, 0)$ và $(10^6, 1)$. Hãy tính $\kappa_\infty(T)$, $\operatorname{cond}(T)$, và $\operatorname{cond}(T, x)$ với $x = (1, -10^6)$.
2. Vì sao @eq:bks-triangular-forward không có thừa số 2, trong khi @eq:cond-componentwise-bound có?
3. Trong bảng, với $n$ nào thì @prop:bks-triangular-componentwise cho một cận, và cận đó có được thỏa không?
:::
