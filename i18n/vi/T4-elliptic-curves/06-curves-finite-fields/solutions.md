---
title: Lời giải
source: content/T4-elliptic-curves/06-curves-finite-fields/solutions.md
source_hash: "ec4a7ff6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ecff-counting
1. Lập phương của $x = 0, 1, 2, 3, 4$ modulo 5 là $0, 1, 3, 2, 4$, nên $x^3 + 2$ nhận các giá trị $2, 3, 0, 4, 1$. Các số chính phương modulo 5 là 1 và 4, nên các ký hiệu là $-1, -1, 0, 1, 1$, có tổng bằng 0. Do đó $\#E(\mathbb{F}_5) = 6$. 2. Chứng minh chia cho 2 khi bổ sung bình phương, mà 2 bằng 0 trong $\mathbb{F}_2$. Hơn nữa mọi phần tử của $\mathbb{F}_2$ có đúng một căn bậc hai, nên số đếm $1 + \left(\frac{f(x)}{p}\right)$ không có nghĩa. 3. $\#E(\mathbb{F}_5) = 8$, nên $a_5 = 6 - 8 = -2$, và $|-2| \le 2\sqrt{5} \approx 4.47$.
:::

::: answer chk:ecff-frobenius
1. Với $m \ge 1$, phần (b) của @prop:ecff-frobenius-hom và quy nạp cho $\varphi(mP) = \varphi((m - 1)P) + \varphi(P) = m\varphi(P)$. Ngoài ra $\varphi(O) = O$, và $\varphi(-P) = -\varphi(P)$ vì $\varphi$ là một đồng cấu. Vậy $\varphi[m] = [m]\varphi$ với mọi số nguyên $m$. 2. Không. Điểm $(2, 1)$ nằm trên đường cong, vì $8 + 2 + 1 = 11 \equiv 1$. Ảnh $(4, 1)$ của nó thì không, vì $64 + 4 + 1 = 69 \equiv 4 \ne 1$. 3. $a = 7 + 1 - 8 = 0$.
:::

::: answer chk:ecff-hasse
1. $|8 - N| \le 2\sqrt{7} \approx 5.29$, nên $N \in \{3, 4, \dots, 13\}$. 2. Theo @lem:ecff-char-poly với $r = s = 1$, $\deg(1 + \varphi) = 1 + a + q$. Số này bằng $\#E(\mathbb{F}_q) + 2a$, nên nó bằng số điểm chỉ khi $a = 0$. 3. Ở đây $a = 0$, nên $\varphi^2 + 7 = 0$.
:::

::: answer chk:ecff-structure
1. Trên $\mathbb{F}_5$: không, vì khi đó $n_1 = 3$ phải chia hết $5 - 1 = 4$. Trên $\mathbb{F}_7$: có, $y^2 = x^3 + 2$ cho nhóm đó. 2. $2\sqrt{10007} \approx 200.07$, nên $W = 200$ và $2W + 1 = 401$. Vì $20^2 = 400 < 401 \le 441 = 21^2$, $m = 21$. 3. Với $N = n_1n_2$ và $n_1 \mid n_2$, bình phương $n_1^2$ chia hết $N$. Một số $N$ không có ước chính phương buộc $n_1 = 1$.
:::

::: answer chk:ecff-supersingular
1. Trên $\mathbb{F}_{11}$: có, vì $11 \equiv 2 \pmod 3$, theo @prop:ecff-x3-plus-1, với 12 điểm. Trên $\mathbb{F}_{13}$: không, bảng cho 12 điểm, nên $a_{13} = 2$ và $13 \nmid 2$. 2. Một đường cong siêu kỳ dị trên $\mathbb{F}_3$ có $3 \mid a$ và $|a| \le 2\sqrt{3} \approx 3.46$, nên $a \in \{-3, 0, 3\}$ và số điểm là 7, 4 hoặc 1. Cả ba đều xuất hiện: $y^2 = x^3 + 2x + 1$, $y^2 = x^3 + x$ và $y^2 = x^3 + 2x + 2$. 3. $17 = 1^2 + 4^2$ với $B = 4$ chẵn và $A + B = 5 \equiv 1 \pmod 4$, nên $A = 1$ và $a_{17} = 2$. Bảng cho 16 điểm, và $18 - 16 = 2$.
:::

::: answer chk:ecff-zeta
1. $a = 6 - 8 = -2$, nên $t_3 = a^3 - 3qa = -8 + 30 = 22$ và $\#E(\mathbb{F}_{125}) = 126 - 22 = 104$. 2. $a = \alpha + \bar{\alpha} = 4$ và $\alpha\bar{\alpha} = 5$, nên đường cong có $5 + 1 - 4 = 2$ điểm trên $\mathbb{F}_5$. Khi đó $t_2 = 16 - 10 = 6$ và $\#E(\mathbb{F}_{25}) = 26 - 6 = 20$. 3. $a = -3$, nên $Z(E/\mathbb{F}_5, T) = (1 + 3T + 5T^2)/((1 - T)(1 - 5T))$.
:::

## Bài tập

::: solution exr:ecff-x3-plus-1-f7
Các lập phương modulo 7 là $0^3 = 0$, $1^3 = 2^3 = 4^3 = 1$ và $3^3 = 5^3 = 6^3 = 6$. Vậy $x^3 + 1$ bằng 1 tại $x = 0$, bằng 2 tại $x = 1, 2, 4$, và bằng 0 tại $x = 3, 5, 6$. Các số chính phương modulo 7 là 1, 2 và 4, với $1 = 1^2 = 6^2$ và $2 = 3^2 = 4^2$. Vậy $x = 0$ cho $(0, 1)$ và $(0, 6)$. Mỗi giá trị $x = 1, 2, 4$ cho $y = 3$ và $y = 4$, tổng cộng sáu điểm. Mỗi giá trị $x = 3, 5, 6$ cho $y = 0$, tổng cộng ba điểm. Thêm $O$, ta có $2 + 6 + 3 + 1 = 12$ điểm, và $a_7 = 8 - 12 = -4$.
:::

::: solution exr:ecff-a5
Các giá trị của $x^3 + x + 1$ tại $x = 0, 1, 2, 3, 4$ là $1, 3, 1, 1, 4$. Vì $1 = 1^2 = 4^2$ và $4 = 2^2 = 3^2$, các điểm afin là $(0, 1)$, $(0, 4)$, $(2, 1)$, $(2, 4)$, $(3, 1)$, $(3, 4)$, $(4, 2)$, $(4, 3)$. Giá trị 3 không là số chính phương, nên $x = 1$ không cho điểm nào. Thêm $O$, ta có 9 điểm, và $a_5 = 6 - 9 = -3$. Trong @eq:ecff-legendre-count các ký hiệu là $1, -1, 1, 1, 1$, có tổng bằng 3, và $6 + 3 = 9$.
:::

::: solution exr:ecff-x3-minus-x-f7
Các giá trị của $x^3 - x$ tại $x = 0, \dots, 6$ là $0, 0, 6, 3, 4, 1, 0$ modulo 7. Các số chính phương modulo 7 là 1, 2 và 4. Vậy $x = 0, 1, 6$ cho $(0, 0)$, $(1, 0)$, $(6, 0)$. Tiếp theo $x = 4$ cho $(4, 2)$ và $(4, 5)$, và $x = 5$ cho $(5, 1)$ và $(5, 6)$. Các giá trị 6 và 3 không là số chính phương. Thêm $O$, ta có 8 điểm, nên $a_7 = 0$ và $7 \mid a_7$: đường cong là siêu kỳ dị, đúng như @prop:ecff-x3-minus-x dự đoán với $7 \equiv 3 \pmod 4$.
:::

::: solution exr:ecff-lean-nine
Kiểu hữu hạn `ZMod 5 × ZMod 5` có 25 phần tử, và đẳng thức trong `ZMod 5` là quyết định được, nên `decide` kiểm tra 25 cặp.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Prod

example : (Finset.univ.filter
    (fun p : ZMod 5 × ZMod 5 => p.2 ^ 2 = p.1 ^ 3 + p.1 + 1)).card = 8 := by
  decide
```

8 cặp này là các điểm afin của @exr:ecff-a5.
:::

::: solution exr:ecff-no-twenty
Theo @thm:ecff-hasse, $|12 - N| \le 2\sqrt{11} \approx 6.63$, nên $|12 - N| \le 6$ và $6 \le N \le 18$. Số 20 nằm ngoài khoảng này, nên không có đường cong nào trên $\mathbb{F}_{11}$ có 20 điểm. Các số điểm được phép là $6, 7, \dots, 18$.
:::

::: solution exr:ecff-char-two
Tại $x = 0$, phương trình là $y^2 + y = 0$, với các nghiệm $y = 0$ và $y = 1$. Tại $x = 1$, nó là $y^2 + y = 1$, nhưng $y^2 + y = 0$ với cả hai $y \in \mathbb{F}_2$. Vậy $E(\mathbb{F}_2) = \{O, (0, 0), (0, 1)\}$ có 3 điểm, và $a = 2 + 1 - 3 = 0$. Vì $2 \mid 0$, đường cong là siêu kỳ dị. Khi đó $t_2 = a^2 - 2q = -4$ và $\#E(\mathbb{F}_4) = 4 + 1 + 4 = 9$.
:::

::: solution exr:ecff-group-x3-plus-2
(a) Theo @prop:glaw-formulas, tiếp tuyến tại $P = (0, 3)$ có hệ số góc $3x^2/(2y) = 0$, nên nó là đường thẳng $y = 3$. Nó cắt đường cong tại nơi $x^3 + 2 = 9$, tức là $x^3 = 0$, một nghiệm bội ba tại $x = 0$. Vậy giao điểm thứ ba của tiếp tuyến chính là $P$, và $2P = -P = (0, 4)$. Do đó $3P = O$.

(b) Tại $Q = (3, 1)$, hệ số góc là $3 \cdot 9/2 = 27/2 \equiv 6 \cdot 4 = 24 \equiv 3$, nên tiếp tuyến là $y = 3x - 8 \equiv 3x + 6$. Thay vào, ta được $9x^2 + 36x + 36 = x^3 + 2$, tức là $x^3 - 2x^2 + 6x + 1 = 0$ modulo 7. Đây là $(x - 3)^3$, vì $27 \equiv 6$ và $-27 \equiv 1$. Vậy $Q$ cũng là một điểm uốn, và $3Q = O$. Các bội của $P$ là $O$, $(0, 3)$ và $(0, 4)$, không chứa $Q$.

(c) Các nhóm con $\langle P \rangle$ và $\langle Q \rangle$ có cấp 3 và chỉ giao nhau tại $O$. Vậy 9 điểm $iP + jQ$ với $0 \le i, j \le 2$ là phân biệt, và chúng là toàn bộ $E(\mathbb{F}_7)$, nhóm có 9 điểm. Do đó $(i, j) \mapsto iP + jQ$ là một đẳng cấu $\mathbb{Z}/3 \times \mathbb{Z}/3 \to E(\mathbb{F}_7)$.
:::

::: solution exr:ecff-extension-2x-plus-1
Ở đây $a = 5 + 1 - 7 = -1$. Các nghiệm của $T^2 + T + 5$ là $\alpha, \bar{\alpha} = (-1 \pm i\sqrt{19})/2$, vì $1 - 20 = -19$. Khi đó $t_2 = a^2 - 2q = 1 - 10 = -9$, nên $\#E(\mathbb{F}_{25}) = 26 + 9 = 35$. Và $t_3 = a^3 - 3qa = -1 + 15 = 14$, nên $\#E(\mathbb{F}_{125}) = 126 - 14 = 112$. Đếm trực tiếp trên $\mathbb{F}_{25}$ và $\mathbb{F}_{125}$ cũng cho các số này.
:::

::: solution exr:ecff-order-0-1
Bước 1 cho $W = 20$, $L = 82$ và $m = 7$. Bước 2 lưu $jP$ với $j = 0, \dots, 6$. Tại $k = 0$, điểm $Q = 82P = -2P$ có $-Q = 2P$ trong bảng, nên $M = 82 + 0 + 2 = 84$. Bước 7 chạy qua $84 = 2 \cdot 2 \cdot 3 \cdot 7$. Trước hết $42P = 2 \cdot 21P = O$, nên $M = 42$. Rồi $21P = O$, nên $M = 21$. Rồi $7P = (28, 8) \ne O$ và $3P = (72, 5) \ne O$, nên $M$ vẫn là 21. Cấp của $P$ là 21. Vì $21 < 4\sqrt{101}$, giá trị 84 không nhất thiết bằng $\#E(\mathbb{F}_{101})$; thực vậy, số điểm là 105.
:::

::: solution exr:ecff-all-f5
Đường cong kỳ dị khi $4a^3 + 27b^2 \equiv 4a^3 + 2b^2 \equiv 0 \pmod 5$. Điều này xảy ra với 5 cặp $(0, 0)$, $(2, 2)$, $(2, 3)$, $(3, 1)$, $(3, 4)$. Với 20 cặp còn lại, @eq:ecff-legendre-count cho các số điểm sau:

| $a \backslash b$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| 0 | kỳ dị | 6 | 6 | 6 | 6 |
| 1 | 4 | 9 | 4 | 4 | 9 |
| 2 | 2 | 7 | kỳ dị | kỳ dị | 7 |
| 3 | 10 | kỳ dị | 5 | 5 | kỳ dị |
| 4 | 8 | 8 | 3 | 3 | 8 |

Chặn Hasse cho phép $|6 - N| \le 2\sqrt{5} \approx 4.47$, tức là $2 \le N \le 10$. Cả chín giá trị đều xuất hiện: 2 một lần, 3 hai lần, 4 ba lần, 5 hai lần, 6 bốn lần, 7 hai lần, 8 ba lần, 9 hai lần và 10 một lần. Điều này phù hợp với @thm:ecff-deuring.
:::

::: solution exr:ecff-37a-compute
`TestHasse37a` trong `examples/T4/ecfp/ecfp_test.go` chạy phép tính này. Có 9591 số nguyên tố $p < 10^5$ khác 37, và $|a_p| \le 2\sqrt{p}$ tại mỗi số. Giá trị lớn nhất của $a_p/(2\sqrt{p})$ là khoảng $0.99756$, tại $p = 26699$ với $a_p = 326$. Giá trị nhỏ nhất là khoảng $-0.99750$, tại $p = 49531$ với $a_p = -444$. Có đúng 31 số nguyên tố với $a_p = 0$, bốn số đầu tiên là 17, 19, 257 và 311. Số lượng trong mười ô từ $-1$ đến $1$ là
$$ 496, \ 862, \ 1092, \ 1110, \ 1231, \ 1245, \ 1193, \ 1006, \ 847, \ 509 . $$
Nửa đường tròn dự đoán khoảng $499, 866, 1054, 1163, 1213, 1213, 1163, 1054, 866, 499$. Hai danh sách khớp nhau trong khoảng 5 phần trăm ở mỗi ô.
:::

::: solution exr:ecff-degree-form
(a) Áp dụng @lem:ecff-char-poly cho $-s + r\varphi$: bậc bằng $(-s)^2 + a(-s)r + qr^2 = qr^2 - ars + s^2$.

(b) Theo (a), $Q(x, y) = qx^2 - axy + y^2$ là một bậc, nên $Q(r, s) \ge 0$ với các số nguyên $r$ và $s$. Với các số hữu tỉ $x = r/d$ và $y = s/d$, ta có $Q(x, y) = Q(r, s)/d^2 \ge 0$. Các số hữu tỉ trù mật trong các số thực và $Q$ liên tục, nên $Q \ge 0$ trên $\mathbb{R}^2$.

(c) Với $y = 1$, đa thức $qx^2 - ax + 1$ không có hai nghiệm thực phân biệt, vì nó không bao giờ nhận giá trị âm. Vậy biệt thức $a^2 - 4q$ của nó nhiều nhất bằng 0, và đó chính là chặn Hasse.
:::

::: solution exr:ecff-families
(a) Biệt thức của $x^3 + Ax$ là $-4A^3 \ne 0$, nên đường cong là eliptic với $p$ lẻ. Đặt $f(x) = x^3 + Ax$. Khi đó $f(-x) = -f(x)$, và $\left(\frac{-1}{p}\right) = -1$ với $p \equiv 3 \pmod 4$ theo @thm:qres-supplements. Như trong chứng minh của @prop:ecff-x3-minus-x, tổng $S$ của các $\left(\frac{f(x)}{p}\right)$ thỏa mãn $S = -S$. Vậy $S = 0$ và số điểm là $p + 1$.

(b) Biệt thức của $x^3 + B$ là $-27B^2 \ne 0$ với $p \ge 5$. Vì $\gcd(3, p - 1) = 1$, ánh xạ $x \mapsto x^3$ là một song ánh của $\mathbb{F}_p$, như trong chứng minh của @prop:ecff-x3-plus-1. Vậy $x^3 + B$ chạy khắp $\mathbb{F}_p$ đúng một lần. Tổng các ký hiệu bằng 0 theo @prop:qres-half, và số điểm là $p + 1$.
:::

::: solution exr:ecff-fp2-torsion
Theo @prop:ecff-x3-minus-x, vết bằng 0, nên @eq:ecff-char-poly trở thành $\varphi^2 + p = 0$, tức là $\varphi^2 = -p$. Theo @prop:ecff-frobenius-hom (c), $E(\mathbb{F}_{p^2})$ là hạt nhân của $\varphi^2 - 1 = -(p + 1)$. Một điểm bị $-(p + 1)$ triệt tiêu đúng khi nó bị $p + 1$ triệt tiêu, nên $E(\mathbb{F}_{p^2}) = E[p + 1]$. Vì $p \nmid p + 1$, @prop:ecff-degree (d) cho $E[p + 1] \cong \mathbb{Z}/(p + 1) \times \mathbb{Z}/(p + 1)$. Với $p = 7$, điều này dự đoán $64$ điểm. @thm:ecff-extension-count cũng cho kết quả đó: $\alpha = i\sqrt{7}$, $t_2 = -14$ và $49 + 1 + 14 = 64$.
:::

::: solution exr:ecff-fp-structure
Theo @prop:ecff-x3-minus-x, $\#E(\mathbb{F}_p) = p + 1$. Viết $E(\mathbb{F}_p) \cong \mathbb{Z}/n_1 \times \mathbb{Z}/n_2$ như trong @thm:ecff-structure, với $n_1 \mid n_2$, $n_1n_2 = p + 1$ và $n_1 \mid p - 1$. Các điểm $O$, $(0, 0)$, $(1, 0)$, $(-1, 0)$ thỏa mãn $2P = O$. Một nhóm cyclic có nhiều nhất hai phần tử với $2P = O$, nên $n_1 \ne 1$. Mỗi phần tử của $\mathbb{Z}/n_1 \times \mathbb{Z}/n_2$ bị 2 triệt tiêu có cả hai tọa độ bị 2 triệt tiêu, và có 4 phần tử như vậy chỉ khi $n_1$ chẵn. Tiếp theo, $n_1^2$ chia hết $n_1n_2 = p + 1$, nên $n_1$ chia hết cả $p + 1$ lẫn $p - 1$, do đó chia hết hiệu của chúng là 2. Vậy $n_1 = 2$ và $n_2 = (p + 1)/2$.
:::

::: solution exr:ecff-supersingular-counts
Với $p \ge 5$, một đường cong siêu kỳ dị có $a_p = 0$, như đã chỉ ra sau @def:ecff-supersingular. Vậy các nghiệm của $T^2 + p$ là $\alpha = i\sqrt{p}$ và $\bar{\alpha} = -i\sqrt{p}$. Với $n$ lẻ, $\bar{\alpha}^n = -\alpha^n$, nên $t_n = 0$ và $\#E(\mathbb{F}_{p^n}) = p^n + 1$. Với $n = 2k$ chẵn, $\alpha^n = \bar{\alpha}^n = (-p)^k$, nên
$$ \#E(\mathbb{F}_{p^n}) = p^n + 1 - 2(-p)^{n/2} . $$
Vết trên $\mathbb{F}_{p^n}$ là $t_n$, và chặn ở đó là $2p^{n/2}$. Với $n$ lẻ, $|t_n| = 0 < 2p^{n/2}$. Với $n$ chẵn, $|t_n| = 2p^{n/2}$, nên đẳng thức xảy ra.
:::

::: solution exr:ecff-hasse1936
(a) Theo @thm:ecff-extension-count, $\alpha^n + \beta^n = q^n + 1 - \#E(\mathbb{F}_{q^n})$, nên $|\alpha^n + \beta^n| \le Cq^{n/2}$. Chứng minh của @thm:ecff-extension-count chỉ dùng $\alpha + \beta = a$ và $\alpha\beta = q$, không dùng chặn Hasse. Do đó các số hạng của chuỗi bị chặn bởi $C(\sqrt{q}\,|T|)^n$, và chuỗi hội tụ khi $|T| < q^{-1/2}$, bằng cách so sánh với một chuỗi hình học.

(b) Với $|T| < \min(1/|\alpha|, 1/|\beta|)$, lấy tổng hai chuỗi hình học: $\sum_n \alpha^n T^n = \alpha T/(1 - \alpha T)$, và tương tự với $\beta$. Vậy chuỗi của (a), vốn chỉnh hình trên đĩa $|T| < q^{-1/2}$, trùng với hàm hữu tỉ $R(T) = \alpha T/(1 - \alpha T) + \beta T/(1 - \beta T)$ ở gần 0. Theo định lý đồng nhất, $R$ thác triển chỉnh hình lên toàn bộ đĩa. Nếu $\alpha \ne \beta$ thì $R$ có một cực điểm tại $1/\alpha$, vì số hạng thứ hai hữu hạn tại đó. Nếu $\alpha = \beta$ thì $R = 2\alpha T/(1 - \alpha T)$ cũng có một cực điểm tại $1/\alpha$. Vậy $|1/\alpha| \ge q^{-1/2}$, tức là $|\alpha| \le \sqrt{q}$, và tương tự với $\beta$.

(c) $|\alpha||\beta| = q$ và cả hai thừa số đều nhiều nhất bằng $\sqrt{q}$, nên cả hai đều bằng $\sqrt{q}$. Khi đó $|a| = |\alpha + \beta| \le 2\sqrt{q}$, nên $a^2 \le 4q$.
:::

::: solution exr:ecff-deuring1941
(a) Số hạng $x = 0$ bằng 0 với $k \ge 1$. Nhóm $\mathbb{F}_p^\times$ là cyclic cấp $p - 1$; cho $g$ là một phần tử sinh của nó. Nếu $(p - 1) \mid k$ thì mọi $x^k = 1$, và tổng bằng $p - 1 \equiv -1$. Trong trường hợp còn lại $g^k \ne 1$, và tổng $S$ trên $\mathbb{F}_p^\times$ thỏa mãn $g^kS = S$, vì $x \mapsto gx$ hoán vị $\mathbb{F}_p^\times$. Vậy $S = 0$.

(b) Đặt $m = (p - 1)/2$. Theo tiêu chuẩn Euler (@thm:qres-euler-criterion), $\left(\frac{f(x)}{p}\right) \equiv f(x)^m \pmod p$, kể cả khi $f(x) = 0$. Viết $f^m = \sum_k c_kx^k$, có bậc $3m < 2(p - 1)$. Số hạng $k = 0$ đóng góp $pc_0 \equiv 0$. Theo (a), trong các $k \ge 1$ chỉ có $k = p - 1$ đóng góp, với $-c_{p-1} = -c$. Vậy $\sum_x \left(\frac{f(x)}{p}\right) \equiv -c$, và $a_p = -\sum_x \left(\frac{f(x)}{p}\right) \equiv c \pmod p$ theo @eq:ecff-legendre-count. Do đó $p \mid a_p$ đúng khi $c = 0$.

(c) Với $f = x^3 - x$, $f^m = x^m(x^2 - 1)^m$, và $c$ là hệ số của $x^{2m - m} = x^m$ trong $(x^2 - 1)^m$. Đa thức này chỉ có các lũy thừa chẵn. Với $p \equiv 3 \pmod 4$, $m$ lẻ, nên $c = 0$. Khi đó $p \mid a_p$, và $|a_p| \le 2\sqrt{p} < p$ buộc $a_p = 0$. Với $p = 13$, $m = 6$ và $c = \binom{6}{3}(-1)^3 = -20 \equiv 6 \pmod{13}$. Thực vậy, $a_{13} = 6$.
:::
