---
title: "Dây nghiệm"
source: content/A9-lie-algebras/06-root-space-decomposition/07-rtsp-strings.md
source_hash: "eb9edc76"
translator: agent
reviewed_by: ""
---

Chứng minh cuối cùng dùng các bội của một nghiệm $\alpha$. Bây giờ ta lấy một nghiệm thứ hai $\beta$ và đi từ nó theo các bước $\alpha$.

## Dây qua một nghiệm

::: definition def:rtsp-string (Dây nghiệm)
Cho $\alpha, \beta \in \Phi$ với $\beta \neq \pm\alpha$. **Dây nghiệm** của $\beta$ dọc theo $\alpha$ là tập các nghiệm có dạng $\beta + i\alpha$ với $i \in \mathbb{Z}$.
:::

::: lean def:rtsp-string
:::

Theo @thm:rtsp-dim-one không có $\beta + i\alpha$ nào bằng $0$, vì $\beta$ không phải là một bội của $\alpha$.

::: proposition prop:rtsp-string (Các dây không có chỗ trống)
Cho $\alpha, \beta \in \Phi$ với $\beta \neq \pm\alpha$.

1. Có các số nguyên $r, q \geq 0$ sao cho $\beta + i\alpha$ là một nghiệm khi và chỉ khi $-r \leq i \leq q$.
2. $\beta(h_\alpha) = r - q$. Nói riêng $\beta(h_\alpha)$ là một số nguyên.
3. $[L_\alpha, L_\beta] = L_{\alpha + \beta}$ khi $\alpha + \beta$ là một nghiệm.
:::

::: proof
Cho $K$ là tổng của các không gian $L_{\beta + i\alpha}$ với $i \in \mathbb{Z}$. Theo @prop:rtsp-additive nó là một môđun của $S_\alpha$ dưới $\operatorname{ad}$. Trên $L_{\beta + i\alpha}$ phần tử $h_\alpha$ tác động bằng $(\beta + i\alpha)(h_\alpha) = \beta(h_\alpha) + 2i$. Không hàm nào trong các hàm $\beta + i\alpha$ bằng $0$. Vậy mỗi hạng tử khác không là một không gian nghiệm, và có số chiều $1$ (@thm:rtsp-dim-one). Vậy các trị riêng của $h_\alpha$ trên $K$ có bội $1$. Chúng là các số nguyên có cùng tính chẵn lẻ. Vậy nhiều nhất một trong hai số $0$ và $1$ là một trị riêng. Theo @cor:sltw-count tổng các bội của $0$ và $1$ là số các hạng tử bất khả quy của $K$, nên số này nhiều nhất là $1$. Vì $K \neq 0$, $K$ bất khả quy, và $K \cong V(m)$ với một $m \geq 0$ nào đó.

1. Các trị riêng của $h_\alpha$ trên $V(m)$ là mọi số $m, m - 2, \dots, -m$. Vậy các $i$ mà $\beta + i\alpha$ là một nghiệm lập thành một khoảng $-r \leq i \leq q$ không có chỗ trống. Nó chứa $i = 0$, nên $r, q \geq 0$.

2. Trị riêng lớn nhất là $\beta(h_\alpha) + 2q = m$, và trị riêng nhỏ nhất là $\beta(h_\alpha) - 2r = -m$. Tổng của hai phương trình là $2\beta(h_\alpha) + 2q - 2r = 0$.

3. Lấy một trị riêng của $h$ trên $V(m)$ khác $m$. Theo @eq:sltw-action phần tử $e$ đưa không gian riêng của nó lên toàn bộ không gian riêng của trị riêng lớn hơn kế tiếp, vì thừa số ở đó khác $0$. Nếu $\alpha + \beta$ là một nghiệm, thì trị riêng của $L_\beta$ không phải là trị riêng lớn nhất. Vậy $\operatorname{ad} e_\alpha$ đưa $L_\beta$ lên toàn bộ $L_{\alpha + \beta}$.
:::

::: lean prop:rtsp-string
:::

Số các nghiệm trong dây là $r + q + 1 = m + 1$. Với $\mathfrak{sl}_3$, $\alpha = \varepsilon_1 - \varepsilon_2$ và $\beta = \varepsilon_2 - \varepsilon_3$, dây là $\beta, \alpha + \beta$. Vậy $r = 0$, $q = 1$ và $\beta(h_\alpha) = -1$, đây là giá trị của $h_2 - h_3$ tại $\operatorname{diag}(1, -1, 0)$.

@fig:rtsp-string cho thấy một dây dài hơn. Nó xuất hiện trong một đại số Lie có số chiều $14$, gọi là $G_2$. Trong hình các nghiệm của nó có hai nghiệm $\alpha_1$ và $\alpha_2$ sao cho dây của $\alpha_2$ dọc theo $\alpha_1$ có bốn nghiệm.

::: figure fig:rtsp-string {fig=a9-rtsp-string width=0.85}
Dây của $\alpha_2$ dọc theo $\alpha_1$ trong $G_2$, được xem như môđun $V(3)$. Dưới mỗi nghiệm là giá trị của nó tại $h_{\alpha_1}$. Các mũi tên phía trên là $\operatorname{ad} e_{\alpha_1}$ và các mũi tên phía dưới là $\operatorname{ad} f_{\alpha_1}$.
:::

::: corollary cor:rtsp-reflection-closed (Các số nguyên và các nghiệm phản xạ)
Cho $\alpha, \beta \in \Phi$. Khi đó $\beta(h_\alpha) \in \mathbb{Z}$, và $\beta - \beta(h_\alpha)\alpha \in \Phi$.
:::

::: proof
Với $\beta = \pm\alpha$ số này là $\pm2$, và $\beta - \beta(h_\alpha)\alpha = -\beta$ là một nghiệm. Với $\beta \neq \pm\alpha$ số này là $r - q$, và $\beta - (r - q)\alpha$ nằm trong dây, vì $-r \leq q - r \leq q$.
:::

::: lean cor:rtsp-reflection-closed
:::

Trong dây, nghiệm $\beta + i\alpha$ đi đến $\beta + (q - r - i)\alpha$. Vậy ánh xạ $\gamma \mapsto \gamma - \gamma(h_\alpha)\alpha$ đảo ngược mỗi dây. Trong $V(m)$ đây là tính đối xứng giữa các trị riêng $k$ và $-k$.

## Các dây của một nghiệm trong $G_2$

Các nghiệm của $G_2$ là $12$ hàm $\pm\alpha_1$, $\pm\alpha_2$, $\pm(\alpha_1 + \alpha_2)$, $\pm(2\alpha_1 + \alpha_2)$, $\pm(3\alpha_1 + \alpha_2)$, $\pm(3\alpha_1 + 2\alpha_2)$. Chương 9 dựng đại số này. Ở đây ta dùng danh sách như dữ liệu cho một phép tính, và chương trình của mục này tính các dây. Các dây dọc theo $\alpha_1$ là các hàng của @fig:rtsp-g2-strings. Độ dài của chúng là $1, 4, 4, 1$, và cùng với hai nghiệm $\pm\alpha_1$ điều này cho $10 + 2 = 12$.

::: figure fig:rtsp-g2-strings {fig=a9-rtsp-g2-strings width=0.7}
$12$ nghiệm của $G_2$ xếp thành các hàng song song với $\alpha_1$. Bốn hàng là các dây dọc theo $\alpha_1$, với $1, 4, 4, 1$ nghiệm. Hàng ở giữa chứa $-\alpha_1, 0, \alpha_1$. Nó không phải là một dây nghiệm, vì $0$ không phải là một nghiệm.
:::

Hàng ở giữa là lý do cho điều kiện $\beta \neq \pm\alpha$ trong định nghĩa. Môđun của nó là $H \oplus L_\alpha \oplus L_{-\alpha}$, trong đó trọng $0$ có bội $\dim H$. Môđun này là chủ đề của mục trước.

::: algorithm alg:rtsp-strings (Dây nghiệm)
Đầu vào: một tập hữu hạn $\Phi$ các nghiệm, và $\alpha, \beta \in \Phi$ với $\beta \neq \pm\alpha$. Đầu ra: $r$ và $q$.

1. Đặt $r = 0$. Trong khi $\beta - (r + 1)\alpha \in \Phi$, tăng $r$ thêm $1$.
2. Đặt $q = 0$. Trong khi $\beta + (q + 1)\alpha \in \Phi$, tăng $q$ thêm $1$.
3. Trả về $r$ và $q$.
:::

Các vòng lặp dừng vì $\Phi$ hữu hạn, và chúng tìm được cả dây vì dây không có chỗ trống. Đầu ra cho $\beta(h_\alpha) = r - q$ mà không cần ma trận nào. Trong đoạn mã `phi` là tập các nghiệm, và `plus(alpha, s)` cộng thêm $s\alpha$.

```go file=examples/A9/roots/roots.go region=string
for phi[beta.plus(alpha, -(r+1)).key()] {
    r++
}
for phi[beta.plus(alpha, q+1).key()] {
    q++
}
return r, q
```

::: example ex:rtsp-string-matrix (Các số nguyên từ các dây)
Trong $\mathfrak{sl}_4$ cho $\alpha = \varepsilon_2 - \varepsilon_3$. Với $\beta = \varepsilon_1 - \varepsilon_2$, hàm $\beta + \alpha = \varepsilon_1 - \varepsilon_3$ là một nghiệm, còn $\beta + 2\alpha$ và $\beta - \alpha$ thì không. Vậy $r = 0$, $q = 1$ và $\beta(h_\alpha) = -1$. Với $\beta = \varepsilon_1 - \varepsilon_4$, cả $\beta + \alpha$ và $\beta - \alpha$ đều không phải là nghiệm, nên $\beta(h_\alpha) = 0$. Cả hai khớp với $h_\alpha = \operatorname{diag}(0, 1, -1, 0)$.
:::

::: check chk:rtsp-strings
1. Một dây có các số $r = 2$ và $q = 1$. Nó là môđun $V(m)$ nào, và các nghiệm của nó có những giá trị nào tại $h_\alpha$?
2. Cho $\alpha, \beta \in \Phi$ với $\beta \neq \pm\alpha$ và $\beta(h_\alpha) < 0$. Chứng tỏ rằng $\alpha + \beta$ là một nghiệm.
3. Trong $G_2$, tìm dây của $\alpha_1$ dọc theo $\alpha_2$ từ danh sách các nghiệm, và số nguyên $\alpha_1(h_{\alpha_2})$.
:::
