---
title: "Sự tăng trưởng"
source: content/F14-monoidal-categories/12-deligne-theorem/04-dlgn-growth.md
source_hash: "5b7724df"
translator: agent
reviewed_by: ""
---

Lũy thừa $(K^d)^{\otimes n}$ có số chiều $d^n$. Trong một phạm trù abel tổng quát không có số chiều của không gian, nhưng ta có thể đếm các mảnh đơn. Nếu không có hàm tử Schur nào triệt tiêu $X$ thì $X^{\otimes n}$ phải có bao nhiêu mảnh?

Với $n = 3$, phân tích $X^{\otimes 3} \cong S_{(3)}(X) \oplus S_{(2, 1)}(X)^2 \oplus S_{(1^3)}(X)$ có $1 + 2 + 1 = 4$ phần. Với $n$ tổng quát, phân tích có $\sum_\lambda f^\lambda$ phần. Với $n = 1, \dots, 9$, các số này là $1, 2, 4, 10, 26, 76, 232, 764, 2620$. Chúng tăng nhanh hơn mỗi lũy thừa $N^n$ (@fig:dlgn-growth).

::: definition def:dlgn-growth (Tăng trưởng vừa phải)
Cho $\mathcal{C}$ là một phạm trù abel monoidal. Một vật $X$ có **tăng trưởng vừa phải** (moderate growth) nếu có một số tự nhiên $N$ sao cho với mọi $n \geq 0$, vật $X^{\otimes n}$ có độ dài hữu hạn và
$$ \operatorname{length}(X^{\otimes n}) \leq N^n . $$ {#eq:dlgn-moderate}
:::

Một biểu diễn $V$ của một nhóm có tăng trưởng vừa phải với $N = \dim V$, vì một xích các biểu diễn con là một xích các không gian con. Tổng quát, cho $F \colon \mathcal{C} \to \mathsf{sVect}_K$ là một hàm tử monoidal mạnh, khớp và trung thành đến các siêu không gian hữu hạn chiều. Theo @lem:rgpv-length, đối với $X$ ta có thể lấy $N = \dim F(X)$, trong đó ta đếm cả các vectơ cơ sở chẵn lẫn các vectơ cơ sở lẻ. Vậy để có một hàm tử đến các siêu không gian, điều kiện cần là mọi vật đều có tăng trưởng vừa phải.

::: proposition prop:dlgn-growth-schur (Tăng trưởng và hàm tử Schur)
Cho $K$ có đặc số 0. Cho $\mathcal{C}$ là một phạm trù abel monoidal đối xứng, tuyến tính trên $K$, và cho $X$ là một vật.

1. Nếu $S_\lambda(X) \neq 0$ với mọi phân hoạch $\lambda$ của $n$ thì $\operatorname{length}(X^{\otimes n}) \geq \sum_{\lambda \vdash n} f^\lambda \geq \sqrt{n!}$.
2. Nếu $X$ có tăng trưởng vừa phải thì có một $\lambda$ sao cho $S_\lambda(X) = 0$.
3. Nếu $S_\mu(X) = 0$ và biểu đồ của $\mu$ là một phần của biểu đồ của $\lambda$ thì $S_\lambda(X) = 0$.
:::

::: proof
*Phần 1.* Trong một phạm trù abel, các tổng trực tiếp tồn tại và mỗi lũy đẳng chẻ ra, nên ta dùng được @thm:dlgn-schur-decomposition. Định lý ấy viết $X^{\otimes n}$ thành một tổng trực tiếp của $\sum_\lambda f^\lambda$ vật khác $0$. Các tổng riêng lập thành một xích có độ dài này. Theo @prop:ytab-sum-squares, $\sum_\lambda (f^\lambda)^2 = n!$, và ta có $(\sum_\lambda f^\lambda)^2 \geq \sum_\lambda (f^\lambda)^2$.

*Phần 2.* Giả sử $S_\lambda(X) \neq 0$ với mọi $\lambda$. Trong @eq:dlgn-moderate ta có thể lấy $N \geq 1$. Theo phần 1 và @eq:dlgn-moderate, $n! \leq N^{2 n}$ với mọi $n$. Nhưng $n! / N^{2 n}$ được nhân với $(n + 1) / N^2$ khi $n$ tăng thêm 1, và nhân tử này ít nhất là $2$ khi $n + 1 \geq 2 N^2$. Vậy thương này không bị chặn. Đây là một mâu thuẫn.

*Phần 3.* Cho $\mu \vdash m$ và $\lambda \vdash n$. Ta dùng quy tắc rẽ nhánh của @sec:dlgn-schur $n - m$ lần: $S^\mu$ là một hạng tử trực tiếp của thu hẹp của $S^\lambda$ về $S_m$. Vậy $e_\mu \in K[S_m] \subseteq K[S_n]$ tác động lên $S^\lambda$ bằng một ma trận có một hệ số $a$ nào đó khác $0$, chẳng hạn ở hàng $i$ và cột $j$. Khi đó $E^\lambda_{1i} \, e_\mu \, E^\lambda_{j1} = a \, e_\lambda$. Lũy đẳng $P(e_\mu)$ trên $X^{\otimes n}$ có ảnh là $S_\mu(X) \otimes X^{\otimes (n - m)} = 0$. Vậy $P(e_\mu) = 0$, và $P(e_\lambda) = a^{-1} P(E^\lambda_{1i}) P(e_\mu) P(E^\lambda_{j1}) = 0$.
:::

::: figure fig:dlgn-growth {fig=f14-dlgn-growth width=0.95}
Số $\sum_\lambda f^\lambda$ (các điểm) và cận dưới $\sqrt{n!}$ (đường cong), cùng với các đường thẳng $2^n$ và $3^n$. Trục tung có thang lôgarit. Nếu không có hàm tử Schur nào triệt tiêu một vật $X$ thì các lũy thừa $X^{\otimes n}$ có độ dài nằm ở các điểm này hoặc ở phía trên chúng.
:::

Đường cong vượt qua $2^n$ tại $n = 9$, vì $9! = 362880 > 4^9 = 262144$, và vượt qua $3^n$ tại $n = 22$.

Phần 3 giải thích hình dạng trong @fig:dlgn-hook-shape. Tập các biểu đồ với $S_\lambda(X) \neq 0$ đóng với việc bỏ đi các ô. Nếu có một ô $(p + 1, q + 1)$ không nằm trong biểu đồ nào của tập ấy thì các biểu đồ ấy chỉ lấp nhiều nhất $p$ hàng và $q$ cột.

## Số chiều là số nguyên

::: corollary cor:dlgn-integer (Tăng trưởng vừa phải buộc số chiều là số nguyên)
Cho $K$ có đặc số 0. Cho $\mathcal{C}$ là một phạm trù abel, đồng thời là một phạm trù monoidal tuyến tính đóng compact trên $K$ với $\operatorname{End}(I) = K$. Nếu $\dim X$ không phải là số nguyên thì $\operatorname{length}(X^{\otimes n}) \geq \sqrt{n!}$ với mọi $n$, và $X$ không có tăng trưởng vừa phải.
:::

::: proof
Các nội dung là số nguyên. Vậy không có nhân tử $t + c(i, j)$ nào của @eq:dlgn-dimension bằng $0$, và $\dim S_\lambda(X) \neq 0$ với mọi $\lambda$. Do đó $S_\lambda(X) \neq 0$, và ta áp dụng @prop:dlgn-growth-schur.
:::

Một số chiều là số nguyên thì không chứng minh được gì: ta sẽ gặp một vật có số chiều $-1$ mà không phải là đường thẳng lẻ và không có tăng trưởng vừa phải (@prop:dlgn-no-fibre).

::: check chk:dlgn-growth
1. Tính $\sum_\lambda f^\lambda$ với $n = 4$ từ các độ dài móc, và so sánh nó với $\sqrt{4!}$.
2. Nếu $X^{\otimes n}$ có độ dài nhiều nhất là $2^n$ với mọi $n$ thì ta được những $\lambda$ nào có $S_\lambda(X) = 0$? Đưa ra một cận cho $\lvert \lambda \rvert$ từ các số ở đầu mục này.
3. Giả sử $S_\lambda(X) = 0$ với $\lambda = (2, 2)$ trong một phạm trù như trong @cor:dlgn-integer. Khi đó $\dim X$ có thể nhận những giá trị nào?
:::
