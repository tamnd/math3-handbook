---
title: "Thuật toán Guruswami-Sudan"
source: content/D5-coding-theory/13-list-decoding/06-ldec-gs.md
source_hash: "e4ec693c"
translator: agent
reviewed_by: ""
---

Bây giờ ta đặt một không điểm bội $r$ tại mỗi điểm nhận được.

::: algorithm alg:ldec-parameters (Bậc và bán kính cho một bội)
1. đầu vào: $n$ và $k$ với $2 \le k \le n$, và một bội $r \ge 1$
2. $D \leftarrow 0$; khi $N_k(D) \le n r(r + 1)/2$: $D \leftarrow D + 1$
3. $t \leftarrow \lfloor D/r \rfloor + 1$, số nguyên nhỏ nhất với $rt > D$
4. đầu ra: $D$, $t$ và bán kính $n - t$
:::

::: lean alg:ldec-parameters
:::

Bán kính không bao giờ âm. Với $D' = rn - 1$, ta có $\ell \ge r$ trong @eq:ldec-count, và các số hạng $j \le r$ cho ít nhất
$$ \sum_{j=0}^{r} \bigl( rn - (k - 1)j \bigr) = \frac{nr(r + 1)}{2} + \frac{r(r + 1)}{2}(n - k + 1) > \frac{n r (r + 1)}{2} . $$
Vậy $D \le rn - 1$ và $t \le n$.

::: algorithm alg:ldec-interpolate (Nội suy có bội)
1. đầu vào: các điểm $\alpha_i$, một từ $y$, $k$, $r$, và $D$ lấy từ @alg:ldec-parameters
2. lấy một ẩn $q_{ij}$ cho mỗi đơn thức $x^i y^j$ có bậc có trọng số không quá $D$
3. với mỗi $l$ và mọi $u, v \ge 0$ mà $u + v < r$, viết phương trình $Q^{[u,v]}(\alpha_l, y_l) = 0$
4. giải hệ bằng phép khử Gauss; đầu ra: một nghiệm $Q \ne 0$
:::

Theo @prop:ldec-hasse-conditions, có $nr(r + 1)/2$ phương trình, và số ẩn nhiều hơn số đó. Vậy có một nghiệm $Q \ne 0$ theo @thm:rank-nullity-maps.

::: definition def:ldec-gs (Thuật toán Guruswami-Sudan) {lean="none: định nghĩa dùng đạo hàm Hasse của đa thức hai biến, mà Mathlib không có"}
Cho $2 \le k \le n$ và $r \ge 1$. **Thuật toán Guruswami-Sudan** với bội $r$ cho $\operatorname{RS}_q[n, k]$ là @alg:ldec-gs.
:::

::: algorithm alg:ldec-gs (Guruswami và Sudan)
1. đầu vào: các điểm phân biệt $\alpha_1, \dots, \alpha_n$, một số chiều $k \ge 2$, một bội $r \ge 1$ và một từ $y$
2. tìm $D$ và $t$ bằng @alg:ldec-parameters
3. tìm $Q \ne 0$ bằng @alg:ldec-interpolate
4. tìm mọi $f$ với $\deg f < k$ sao cho $y - f(x)$ là ước của $Q$, bằng @alg:ldec-roth-ruckenstein
5. đầu ra: các $f$ đó mà $f(\alpha_i) = y_i$ với ít nhất $t$ chỉ số $i$
:::

Với $r = 1$, đây là thuật toán Sudan. Với một số lỗi cho trước, ta cần $r$ nào?

::: proposition prop:ldec-parameters (Một bội đủ lớn)
Cho $2 \le k \le n$, và cho $t \le n$ là một số nguyên dương với $t^2 > n(k - 1)$. Đặt
$$ r = \Bigl\lceil \frac{n(k - 1)}{t^2 - n(k - 1)} \Bigr\rceil , \qquad D = rt - 1 . $$ {#eq:ldec-choice}
Khi đó $1 \le r \le n(k - 1)$ và $N_k(D) > nr(r + 1)/2$.
:::

::: proof
Viết $a = k - 1$. Số nguyên $t^2 - na$ ít nhất bằng 1, nên $1 \le r \le na$. Từ $r(t^2 - na) \ge na$, ta được $rt^2 \ge na(r + 1)$. Theo @eq:ldec-count,
$$ N_k(D) > \frac{(rt)^2}{2a} \ge \frac{r \cdot na(r + 1)}{2a} = \frac{nr(r + 1)}{2} . $$
:::

::: lean prop:ldec-parameters
:::

::: theorem thm:ldec-guruswami-sudan (Guruswami và Sudan) {lean="none: dựa trên prop:ldec-hasse-conditions"}
Cho $2 \le k \le n \le q$.

1. Với mọi $r \ge 1$ và $y \in \mathbb{F}_q^n$, thuật toán Guruswami-Sudan trả về đúng các đa thức $f$ bậc nhỏ hơn $k$ mà $f(\alpha_i) \ne y_i$ với nhiều nhất $n - t$ chỉ số $i$. Có nhiều nhất $\deg_y Q \le D/(k - 1)$ đa thức như vậy.
2. Với mọi số nguyên $e$ mà $0 \le e < n - \sqrt{n(k - 1)}$, có một bội $r \le n(k - 1)$ để bán kính $n - t$ ít nhất bằng $e$.
3. Với $r$ này, số phép toán trong $\mathbb{F}_q$ không quá một đa thức theo $n$ và $q$.
:::

::: proof
*Phần 1.* Cho $f(\alpha_i) \ne y_i$ với nhiều nhất $n - t$ chỉ số. Khi đó $f$ trùng với $y$ tại ít nhất $t$ vị trí, và $rt > D$. Theo @thm:ldec-multiplicity, $y - f$ là ước của $Q$, nên bước 4 tìm ra $f$ (@thm:ldec-roth-ruckenstein) và bước 5 giữ lại nó. Bước 5 loại bỏ mọi đa thức khác. Số các $f$ với $y - f \mid Q$ không quá $\deg_y Q$, như trong @thm:ldec-sudan, và $(k - 1)\deg_y Q \le D$.

*Phần 2.* Đặt $t_0 = n - e$. Khi đó $t_0 > \sqrt{n(k - 1)}$. @prop:ldec-parameters cho một $r \le n(k - 1)$ với $N_k(rt_0 - 1) > nr(r + 1)/2$. Vậy $D$ nhỏ nhất trong @alg:ldec-parameters thỏa mãn $D \le rt_0 - 1$. Khi đó $rt_0 > D$, và vì $t$ là số nguyên nhỏ nhất như vậy nên $t \le t_0$. Vậy $n - t \ge e$.

*Phần 3.* Đây là @prop:ldec-cost, vì $D \le rn$ và $r \le n(k - 1)$.
:::

Định lý này là cột mốc của cuốn sách. Bán kính ở đây chính là bán kính trong @prop:ldec-rs-johnson, nơi ta chỉ đếm các từ mã. Thuật toán thì tìm ra chúng. Nếu chỉ cần các từ có nhiều nhất $e$ lỗi, hãy dùng $n - e$ thay cho $t$ ở bước 5. Chia cho $n$, bán kính lớn hơn $1 - \sqrt{R}$ một chút, với tốc độ $R = k/n$. Số này lớn hơn $(1 - R)/2$ với mọi $R < 1$, vì hiệu của chúng là $(1 - \sqrt{R})^2/2$. Trong @fig:ldec-gs-radius, ta thấy bán kính tăng theo $r$ như thế nào.

::: figure fig:ldec-gs-radius {fig=d5-ldec-gs-radius width=0.8}
Bán kính cho $\operatorname{RS}_{256}[255, 32]$ theo bội $r$, trên thang lôgarit. Giải mã duy nhất sửa được 111 lỗi. Bán kính là 144 với $r = 1$, là 165 với $r = 27$ và là 166 với $r = 322$. Đường phía trên là $255 - \sqrt{7905} \approx 166.09$.
:::

::: example ex:ldec-gs-eleven (Mười một lỗi trong mười sáu chữ cái)
Mã $\operatorname{RS}_{16}[16, 2]$ có $16 - \sqrt{16} = 12$, nên được phép lấy $e = 11$. Bội 1 cho $D = 5$, $t = 6$ và bán kính 10. Bội 2 cho 48 phương trình. Vì $N_2(8) = 45$ và $N_2(9) = 55$, ta được $D = 9$, $t = 5$ và bán kính 11.

Chương trình gửi một thông điệp ngẫu nhiên và đổi 11 trong 16 chữ cái. Trong 100 lần chạy như vậy, đa thức được gửi luôn có trong danh sách. Danh sách có một phần tử trong 61 lần chạy, hai phần tử trong 35 lần và ba phần tử trong 4 lần.
:::

## Trở lại câu hỏi mở đầu

Với $\operatorname{RS}_{32}[32, 4]$ và 20 lỗi, bội 2 là đủ. Có 96 phương trình, $N_4(22) = 100$ ẩn, và nhiều nhất $\lfloor 22/3 \rfloor = 7$ câu trả lời. Trong một lần thử, chương trình đổi 20 chữ cái của một từ mã ngẫu nhiên. Thuật toán Berlekamp-Welch báo thất bại. Thuật toán mới trả về một đa thức, chính là đa thức được gửi. Điều tương tự xảy ra với 19 lỗi khi $r = 1$ và với 21 lỗi khi $r = 3$.

## Chọn bội nào

@prop:ldec-parameters có thể cho một bội lớn hơn mức cần thiết. Với $\operatorname{RS}_{256}[255, 32]$ và $e = 166$, nó cho $r = 495$, trong khi $r = 322$ là đủ. Lỗi cuối cùng là lỗi đắt nhất: từ 165 lên 166 lỗi, số phương trình tăng từ 96,390 lên 13,260,765. Chương trình của chương này tính bán kính với $r = 322$, nhưng không giải mã với bội này.

::: check chk:ldec-gs
1. Chạy @alg:ldec-parameters bằng tay với $n = 5$, $k = 2$ và $r = 2$. Bán kính là bao nhiêu?
2. Với $\operatorname{RS}_{64}[64, 4]$, giá trị $e$ lớn nhất trong phần 2 của @thm:ldec-guruswami-sudan là bao nhiêu? Giải mã duy nhất sửa được bao nhiêu lỗi?
3. Với $k = 1$, bậc có trọng số của $y$ sẽ bằng 0. Làm thế nào để liệt kê mọi đa thức hằng trùng với $y$ tại ít nhất $t$ vị trí?
:::
