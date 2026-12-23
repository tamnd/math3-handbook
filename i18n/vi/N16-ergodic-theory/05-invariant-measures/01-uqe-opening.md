---
title: "Các chữ số đầu của các lũy thừa với số mũ chính phương"
source: content/N16-ergodic-theory/05-invariant-measures/01-uqe-opening.md
source_hash: "332bd2c0"
translator: agent
reviewed_by: ""
---

Một số $y > 0$ có chữ số đầu $d$ khi và chỉ khi $d \cdot 10^k \le y < (d + 1) \cdot 10^k$ với một số nguyên $k$ nào đó, tức là phần lẻ của $\log_{10} y$ nằm trong $[\log_{10} d, \log_{10}(d + 1))$. Với $y = 2^{n^2}$ lôgarit này là $n^2 \alpha$, trong đó $\alpha = \log_{10} 2$. Vậy câu hỏi là các điểm $n^2 \alpha \bmod 1$ ghé thăm một khoảng thường xuyên đến mức nào.

Tính chính xác bằng số nguyên, ta được các số đếm với $n = 1, \dots, 1000$. Hàng cuối là dự đoán của [[benford-law|luật Benford]] (@def:erg-benford).

| Chữ số | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| số đếm | $303$ | $162$ | $117$ | $107$ | $81$ | $81$ | $60$ | $43$ | $46$ |
| luật | $301.0$ | $176.1$ | $124.9$ | $96.9$ | $79.2$ | $66.9$ | $58.0$ | $51.2$ | $45.8$ |

Với $2^n$ các điểm $n\alpha$ là một quỹ đạo của phép quay $R_\alpha$, và @prop:erg-benford trả lời câu hỏi. Các điểm $n^2 \alpha$ không phải là một quỹ đạo của phép quay nào. Nhưng $(n + 1)^2 = n^2 + 2n + 1$, nên ta có số chính phương tiếp theo từ $n^2$ và $n$. Điều này gợi ý một ánh xạ của xuyến $\mathbb{T}^2$.

::: example ex:uqe-squares (Các số chính phương trên một quỹ đạo)
Đặt $F(x, y) = (x + \alpha, y + 2x + \alpha)$ trên $\mathbb{T}^2$. Khi đó $F^n(0, 0) = (n\alpha, n^2 \alpha)$ modulo $1$. Điều này đúng với $n = 0$, và $F(n\alpha, n^2\alpha)$ có các tọa độ $(n + 1)\alpha$ và $n^2 \alpha + 2n\alpha + \alpha = (n + 1)^2 \alpha$. Ánh xạ $F$ là một [[skew-product|tích lệch]] của một phép quay với các phép quay, nên nó bảo toàn độ đo Lebesgue $m$ trên xuyến (@prop:mps-skew).
:::

Đặt $g(x, y) = 1$ nếu $\log_{10} d \le y < \log_{10}(d + 1)$, và $g(x, y) = 0$ nếu không. Không kể số hạng đầu tiên, tỉ lệ của chữ số $d$ là trung bình $A_N g$ dọc theo quỹ đạo của $(0, 0)$. Nếu $F$ là ergodic đối với $m$, thì @thm:bkh-birkhoff cho giới hạn $\int g \, dm = \log_{10}(1 + \frac1d)$ tại hầu mọi điểm. Định lý ấy không nói rằng $(0, 0)$ là một trong các điểm này.

Với ánh xạ nhân đôi, khoảng trống này có thật. Ánh xạ ấy ergodic đối với $m$, nhưng điểm $0$ đi theo một độ đo của riêng nó, [[dirac-measure|độ đo Dirac]] $\delta_0$. Tích lệch $F$ thì khác, vì nó không bảo toàn độ đo xác suất nào khác ngoài $m$.

Nhắc lại từ N10 rằng $T$ là [[uniquely-ergodic|ergodic duy nhất]] nếu nó có đúng một tích phân bất biến, và khi đó các trung bình của mỗi hàm liên tục hội tụ đều (@thm:erg-unique-uniform). @sec:uqe-skew chứng minh rằng $F$ thuộc loại này, và @sec:uqe-weyl chứng minh luật cho các chữ số đầu.

::: check chk:uqe-opening
1. Tìm một ánh xạ của xuyến $\mathbb{T}^2$ và một điểm mà quỹ đạo của nó có các tọa độ thứ hai là $\frac{n(n+1)}{2} \alpha \bmod 1$.
2. Các số $10^{n^2}$ đều bắt đầu bằng $1$. Lập luận trên cần một tính chất của số $2$ ở chỗ nào?
3. Cho $T$ là phép quay $R_{1/2}$ của đường tròn. Nêu hai độ đo xác suất khác nhau mà nó bảo toàn.
:::
