---
title: "Tính toán"
source: content/N13-harmonic-analysis/06-multipliers/09-hml-computing.md
source_hash: "070c94b9"
translator: agent
reviewed_by: ""
---

Máy tính có thể cho một cận dưới của một chuẩn trong $\mathcal{M}_p$: mỗi hàm $f$ cho thương $\lVert T_m f \rVert_p / \lVert f \rVert_p$. Phương pháp lũy thừa (@alg:hip-norm) tìm các hàm có thương lớn. Ta chạy nó trên một lưới của hình xuyến với $M^n$ điểm $x = \frac jM$, ở đó chuẩn trong $L^p$ được tính theo trung bình trên lưới. Với $y \ne 0$ gọi $D_p(y)$ là hàm $u = c \, |y|^{p-2} y$ với $c > 0$ và $\lVert u \rVert_{p'} = 1$. Hàm này cho dấu bằng trong bất đẳng thức Hölder.

::: algorithm alg:hml-lower-bound (Cận dưới cho một chuẩn nhân tử)
1. đầu vào: một số nguyên chẵn $p \ge 2$, các số $m(k)$ bằng $0$ trừ khi $|k_i| \le N$ với mọi $i$, một cỡ lưới $M > pN$, một hàm ban đầu $x$ trên lưới với $Tx \ne 0$, và số bước $s$
2. gọi $T$ là toán tử trên lưới nhân biến đổi Fourier rời rạc của $x$ với $m(k)$, $-\frac M2 \le k_i < \frac M2$, và gọi $T^*$ là toán tử tương tự với $\overline{m(k)}$
3. lặp lại $s$ lần: đặt $u = D_p(Tx)$ rồi $x = D_{p'}(T^* u)$
4. gọi $D$ là số nguyên lớn nhất với $pD < M$, và đặt $P = \sum_k c_k e_k$ với các hệ số $c_k$ của biến đổi rời rạc của $x$ khi $|k_i| \le D$
5. trả về $\lVert TP \rVert_p / \lVert P \rVert_p$, tính trên lưới
:::

```go file=examples/N13/multipliers/multipliers.go region=lower
y := g.Apply(m, x)
for s := 0; s < steps; s++ {
    u := Dual(y, p)
    x = Dual(g.Apply(adj, u), q)
    y = g.Apply(m, x)
}
```

Con số này chặn cái gì? Các thương trong bước 3 là các cận dưới của chuẩn của $T$ trên lưới, và theo @prop:hip-power chúng không bao giờ giảm. Nhưng chuẩn trên lưới không phải là chuẩn trên hình xuyến, và có thể lớn hơn. Bước 4 và bước 5 khắc phục điều này.

::: proposition prop:hml-lower-bound (Kết quả là một cận dưới thật sự) {lean="none: new; Mathlib has no multipliers on Lp"}
Cho $p$ là một số nguyên chẵn, và cho $P \ne 0$ là một đa thức lượng giác có các tần số $|k_i| \le D$, ở đó $pD < M$ và $N \le D$. Khi đó các trung bình của $|P|^p$ và $|\tilde T_m P|^p$ trên lưới là các tích phân của chúng trên $\mathbb{T}^n$. Vậy kết quả của @alg:hml-lower-bound không quá chuẩn của $\tilde T_m$ trên $L^p(\mathbb{T}^n)$. Giả sử các $m(k)$ là các giá trị của một hàm $m \in \mathcal{M}_p(\mathbb{R}^n)$ liên tục tại các điểm của $\mathbb{Z}^n$. Khi đó kết quả không quá $\lVert m \rVert_{\mathcal{M}_p(\mathbb{R}^n)}$.
:::

::: proof
Vì $p$ chẵn, $|P|^p = (P \overline P)^{p/2}$ là một đa thức lượng giác, và các tần số của nó thỏa mãn $|k_i| \le pD < M$. Trung bình của $e_k$ trên lưới là $1$ nếu mọi $k_i$ chia hết cho $M$, và là $0$ trong các trường hợp khác. Trong miền của ta chỉ $k = 0$ chia hết cho $M$. Vậy trung bình của $|P|^p$ trên lưới là hệ số của nó tại $0$, tức là tích phân của nó. Điều này cũng đúng với $\tilde T_m P$. Khẳng định cuối là @thm:hml-transference.
:::

Ta lấy $n = 2$, $p = 4$, và các tổng trên hình vuông $|k_i| \le N$ và trên hình tròn $|k| \le N$. Bảng sau có các kết quả sau $20$ bước, với $M = 16N$ và $D = 4N - 1$.

| $N$ | thương cuối, hình vuông | kết quả, hình vuông | thương cuối, hình tròn | kết quả, hình tròn |
| --- | --- | --- | --- | --- |
| $2$ | $1.2301$ | $1.2009$ | $1.2025$ | $1.1971$ |
| $4$ | $1.3198$ | $1.3062$ | $1.3409$ | $1.3336$ |
| $8$ | $1.4041$ | $1.3889$ | $1.4883$ | $1.4790$ |

Thương cuối của bước 3 chỉ là một cận dưới của chuẩn trên lưới. Với hình vuông mọi kết quả nằm dưới $N_4^2 = \cot^2 \frac\pi8 = 5.8284$ theo @cor:hml-square-sums. Với hình tròn gọi $m$ là hàm chỉ thị của $|\xi|^2 < N^2 + \frac12$, là hàm liên tục tại các điểm nguyên. Theo quy tắc 4 chuẩn của $m$ này trong $\mathcal{M}_4(\mathbb{R}^2)$ không phụ thuộc vào $N$. Vậy mọi kết quả với hình tròn là các cận dưới của cùng một số, là chuẩn ứng với hình tròn đơn vị. Theo @fig:hml-lower-bound chúng vẫn còn tăng tại $N = 32$. Không kể sai số làm tròn, bảng chỉ cho thấy rằng số này ít nhất là $1.479$. Fefferman chứng minh rằng nó vô hạn [@fefferman1971], và Chương 12 có chứng minh của ông.

::: figure fig:hml-lower-bound {fig=n13-hml-lower-bound width=0.7}
Các kết quả của @alg:hml-lower-bound với $p = 4$ trong mặt phẳng, cho các tổng riêng trên hình tròn và trên hình vuông, theo $N$ trên thang lôgarit. Các giá trị của hình tròn tăng một lượng gần như nhau mỗi khi $N$ tăng gấp đôi.
:::

::: pitfall
Một cận dưới tăng dần không phải là một chứng minh rằng một chuẩn là vô hạn. Phương pháp cũng có thể dừng ở một giá trị thấp hơn chuẩn nhiều, vì thương có thể có nhiều cực đại địa phương. Với các cận trên ta cần các định lý.
:::

::: check chk:hml-computing
1. Vì sao $p$ phải chẵn trong @prop:hml-lower-bound? Điều kiện $pD < M$ được dùng ở đâu?
2. Cho $p = 2$. Phương pháp lũy thừa tìm được số nào, và nó thất bại với những hàm ban đầu nào?
3. Với số chiều $n$ và biến đổi Fourier nhanh, một bước cần bao nhiêu phép toán?
:::
