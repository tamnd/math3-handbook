---
title: Định lý Hurwitz
source: content/N5-complex-analysis/07-argument-principle/05-argp-hurwitz.md
source_hash: "b57723b1"
translator: agent
reviewed_by: ""
---

Theo @thm:cif-weierstrass, giới hạn đều địa phương của các hàm chỉnh hình là chỉnh hình. Định lý Hurwitz bổ sung rằng các không điểm của giới hạn là giới hạn của các không điểm. Giới hạn của các hàm không có không điểm thì không có không điểm, trừ khi nó bằng $0$, và giới hạn của các hàm đơn ánh là đơn ánh, trừ khi nó là hằng.

## Định lý

::: theorem thm:argp-hurwitz (Định lý Hurwitz) {lean="none: thư viện này chỉ có trường hợp không có không điểm, chưa có phép đếm các không điểm"}
Cho $U$ là một miền, và cho $f_n$ chỉnh hình trên $U$ với $f_n \to f$ đều địa phương trên $U$ (@def:cif-locally-uniform). Giả sử $f$ không đồng nhất bằng $0$.

1. Nếu $\bar D(a, r) \subseteq U$ và $f$ không có không điểm trên $C(a, r)$, thì có $N$ sao cho với $n \ge N$ các hàm $f_n$ và $f$ có cùng số không điểm trong $D(a, r)$, đếm theo cấp của chúng.
2. Nếu không $f_n$ nào có không điểm trong $U$, thì $f$ không có không điểm trong $U$.
:::

::: proof
Phần 1. Giới hạn $f$ chỉnh hình theo @thm:cif-weierstrass. Đường tròn là compact và $|f|$ liên tục và dương trên nó, nên $\delta = \min_{C(a, r)} |f| > 0$. Sự hội tụ là đều trên đường tròn, nên có $N$ với $|f_n(z) - f(z)| < \delta \le |f(z)|$ với $z \in C(a, r)$ và $n \ge N$. Theo @thm:argp-rouche, $f_n$ và $f$ có cùng số không điểm trong $D(a, r)$.

Phần 2. Giả sử $f(a) = 0$. Vì $f$ không đồng nhất bằng $0$ trên miền $U$, các không điểm của nó là cô lập (@prop:cif-zeros-isolated), nên có $r > 0$ với $\bar D(a, r) \subseteq U$ và $f$ không có không điểm nào trên $\bar D(a, r)$ ngoài $a$. Theo phần 1, $f_n$ có một không điểm trong $D(a, r)$ với $n$ lớn, mâu thuẫn.
:::

Ta gọi @thm:argp-hurwitz là **định lý Hurwitz về không điểm**. Phần 1 với $r$ nhỏ nói rằng các không điểm của $f_n$ hội tụ tới các không điểm của $f$, và mỗi không điểm của $f$ hút về số không điểm của $f_n$ bằng cấp của nó.

::: example ex:argp-hurwitz-examples (Các giả thiết là cần thiết)
Các hàm $f_n(z) = z^2 + 1/n$ có hai không điểm đơn $\pm i/\sqrt n$, và chúng hội tụ tới $z^2$, hàm có một không điểm cấp $2$ tại $0$. Cả hai không điểm của $f_n$ đều tiến tới $0$, như phần 1 nói. Các hàm $f_n(z) = e^{z}/n$ không có không điểm và hội tụ tới $0$, nên ngoại lệ $f = 0$ trong phần 2 là cần thiết. Trên đường thẳng thực định lý sai: $x^2 + 1/n$ không có không điểm thực, còn giới hạn $x^2$ của nó có một.
:::

## Giới hạn của các hàm đơn diệp

::: corollary cor:argp-univalent-limits (Giới hạn của các hàm đơn diệp) {lean="none: needs the theorem of Hurwitz on a region without one point and the connectedness of that region, which Mathlib does not have"}
Cho $U$ là một miền, và cho $f_n$ đơn diệp trên $U$ với $f_n \to f$ đều địa phương trên $U$. Khi đó $f$ đơn diệp hoặc là hằng.
:::

::: proof
Giả sử $f$ khác hằng và $f(z_1) = f(z_2)$ với $z_1 \ne z_2$. Các hàm $g_n = f_n - f_n(z_1)$ hội tụ đều địa phương tới $g = f - f(z_1)$, hàm này không đồng nhất bằng $0$ và triệt tiêu tại $z_2$. Chọn $r < |z_2 - z_1|$ với $\bar D(z_2, r) \subseteq U$ và $g$ không có không điểm trên $C(z_2, r)$. Theo @thm:argp-hurwitz, $g_n$ có một không điểm $w_n$ trong $D(z_2, r)$ với $n$ lớn. Khi đó $f_n(w_n) = f_n(z_1)$ và $w_n \ne z_1$, mâu thuẫn với tính đơn ánh của $f_n$.
:::

Trường hợp hằng có xảy ra: $f_n(z) = z/n$ đơn diệp trên $\mathbb{C}$ và hội tụ tới $0$. Chương 10 dùng @cor:argp-univalent-limits để chứng tỏ rằng giới hạn của các ánh xạ đơn diệp từ một miền vào đĩa đơn vị lại là đơn diệp, bước làm cho định lý ánh xạ Riemann thành công.

## Các tổng riêng của chuỗi mũ

Cho $s_n(z) = \sum_{k = 0}^{n} z^k/k!$. Theo định lý cơ bản của đại số, $s_n$ có $n$ không điểm. Các tổng riêng hội tụ tới $e^{z}$ đều trên mỗi đĩa, và $e^{z}$ không có không điểm. Cố định $R > 0$ và áp dụng phần 1 của @thm:argp-hurwitz cho $D(0, R)$: với $n$ lớn, $s_n$ không có không điểm trong $D(0, R)$. Vậy các không điểm của $s_n$ chạy ra vô cùng.

Chúng chạy ra vô cùng với tốc độ $n$. Viết các không điểm của $s_n$ dưới dạng $n z$. Năm 1924 Szegő chứng minh rằng các điểm $z$ tụ lại trên đường cong
$$ |z e^{1 - z}| = 1 , \qquad |z| \le 1 , $$ {#eq:argp-szego}
và mỗi điểm của đường cong này là một giới hạn như vậy. @fig:argp-szego cho thấy các không điểm đã co giãn với ba giá trị của $n$.

::: figure fig:argp-szego {fig=n5-argp-szego width=0.55}
Các không điểm của $s_n(nz)$ với $n = 10$, $20$ và $40$, và đường cong $|z e^{1 - z}| = 1$, $|z| \le 1$. Các không điểm đã co giãn nằm ngoài đường cong và đến gần nó hơn khi $n$ tăng: cách nó không quá $0.18$ với $n = 10$ và không quá $0.1$ với $n = 40$.
:::

Một lập luận phỏng đoán giải thích đường cong. Với $|z| < 1$, $s_n(nz)$ là $e^{nz}$ trừ đi một phần đuôi có độ lớn cỡ số hạng $(nz)^n/n!$. Theo công thức Stirling, tỉ số giữa phần đuôi và $|e^{nz}|$ vào khoảng $|z e^{1 - z}|^n$, nên hai đại lượng chỉ có thể triệt tiêu nhau ở nơi $|z e^{1 - z}|$ gần $1$. @exr:argp-szego làm chính xác điều này.

::: check chk:argp-hurwitz
1. Chứng tỏ rằng $f_n(z) = \cos(z/n)$ không có không điểm trong $D(0, R)$ với $n > 2R/\pi$, và giải thích điều này bằng @thm:argp-hurwitz.
2. Cho $f_n(z) = z^3 - 3z/n$ trên $\mathbb{D}$. Tìm các không điểm của $f_n$ và của giới hạn, và kiểm tra phần 1 của @thm:argp-hurwitz trên $D(0, 1/2)$.
3. Giới hạn của các hàm đơn diệp $f_n(z) = z + z^2/n$, $n \ge 2$, trên $\mathbb{D}$ có đơn diệp không?
:::
