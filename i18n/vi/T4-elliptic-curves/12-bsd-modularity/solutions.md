---
title: "Lời giải"
source: content/T4-elliptic-curves/12-bsd-modularity/solutions.md
source_hash: "0c1c0f33"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bsdm-heuristic
1. $N_{13} = 13 + 1 - (-2) = 16$, nên nhân tử là $16/13 \approx 1.231$. 2. Cận Hasse cho $|N_2 - 3| \le 2\sqrt{2} \approx 2.83$, và $N_2 \ge 1$ vì có $O$. Vậy $N_2 \in \{1, 2, 3, 4, 5\}$, và nhân tử là $1/2$, $1$, $3/2$, $2$ hoặc $5/2$. 3. Từ $10^3$ đến $10^6$ số $\log X$ tăng gấp đôi, nên $(\log X)^2$ tăng gấp 4. Dự đoán là khoảng $5 \cdot 4 = 20$.
:::

::: answer chk:bsdm-l-function
1. Tại số nguyên tố tốt 5, $a_{25} = a_5a_5 - 5a_1 = 4 - 5 = -1$. Tại 3, $a_{27} = a_3a_9 - 3a_3 = (-3)(6) - 3(-3) = -18 + 9 = -9$. 2. Đường cong 11a3 có $\Delta = -11$ và $c_4 = 16$. Vì $11 \nmid 16$, rút gọn tại 11 là rút gọn nhân, nên $N = 11$ và đường cong nửa ổn định. Đường cong $y^2 = x^3 - x$ có rút gọn cộng tại 2, nên nó không nửa ổn định. 3. Số hạng đầu tiên là $a_1e^{-2\pi t/\sqrt{N}}$ với $a_1 = 1$. Phần còn lại là $e^{-2\pi t/\sqrt{N}}\sum_{n \ge 2} a_n e^{-2\pi(n - 1)t/\sqrt{N}}$, và vì $|a_n| \le n^2$ nên tổng này tiến về 0 khi $t \to \infty$.
:::

::: answer chk:bsdm-conjecture
1. Ở đây $r_{\mathrm{an}} = 0$, nên dạng yếu dự đoán hạng 0: $E(\mathbb{Q})$ hữu hạn. 2. $6.3460465214/25 = 0.2538418609$, đúng giá trị của $L(E, 1)$ trong bảng tới mười chữ số. 3. Mỗi số hạng mang nhân tử $e^{-2\pi n/\sqrt{N}}$, và tỉ số $e^{-2\pi/\sqrt{N}}$ giữa hai nhân tử liên tiếp nhỏ khi $N$ nhỏ. Với $N = 11$ tỉ số này là $0.15$.
:::

::: answer chk:bsdm-modular
1. Có: định thức của nó là $12 - 11 = 1$, và $11 \mid 11$. Với $\begin{pmatrix} 2 & 1 \\ 3 & 2 \end{pmatrix}$, hàng dưới cho $(3 : 2) = (1 : 2 \cdot 3^{-1}) = (1 : 8) = (1 : -3)$ trong $\mathbb{P}^1(\mathbb{F}_{11})$, vì $3^{-1} = 4$. Vậy phần tử đại diện là $ST^{-3}$. 2. $37 + 1 = 38$. 3. $b_2^2 - 2 = 4 - 2 = 2 = b_4$, và $b_2b_3 = (-2)(-1) = 2 = b_6$.
:::

::: answer chk:bsdm-fermat
1. $\Delta = 16(3 \cdot 5 \cdot 8)^2 = 16 \cdot 14400 = 230400$ và $c_4 = 16(9 + 15 + 25) = 784$. 2. Ba số này đôi một nguyên tố cùng nhau, nên có nhiều nhất một số chẵn. Nếu cả ba đều lẻ thì $a^p + b^p$ chẵn còn $c^p$ lẻ. 3. Mâu thuẫn sẽ biến mất. Ta sẽ cần thêm thông tin về dạng mà định lý Ribet cho ra, chẳng hạn các hệ số của nó, để loại trừ nó.
:::

::: answer chk:bsdm-known
1. @thm:bsdm-gross-zagier-kolyvagin. Số gốc là $-1$ và $L'(E, 1) = 0.306 \ne 0$, với cận sai số của @prop:bsdm-37-check, nên $r_{\mathrm{an}} = 1$. 2. Hạng giải tích của nó chẵn và khác 0, nên ít nhất là 2. Định lý không nói gì về nó. 3. Dạng mạnh giả thiết rằng Ш$(E)$ hữu hạn, điều chưa có chứng minh nào đã được bình duyệt với bất kỳ đường cong nào có $r_{\mathrm{an}} \ge 2$. Vậy sự tồn tại của $m$ chưa được chứng minh ở đây, và công thức chỉ dự đoán nó.
:::

## Bài tập

::: solution exr:bsdm-traces-37
Theo môđun 2, $x^3 - x$ bằng 0 tại $x = 0$ và $x = 1$, và $y^2 + y = 0$ có hai nghiệm $0$ và $1$. Thêm $O$ ta có 5 điểm, và $a_2 = 3 - 5 = -2$. Theo môđun 3, $x^3 - x = 0$ với mọi $x$ theo định lý Fermat nhỏ, và $y^2 + y = 0$ có các nghiệm $0$ và $2$. Ta được 6 điểm và $O$, nên $a_3 = 4 - 7 = -3$. Theo môđun 5, $x^3 - x$ nhận các giá trị $0, 0, 1, 4, 0$ tại $x = 0, \dots, 4$. Phương trình $y^2 + y = 0$ có các nghiệm $0$ và $4$. Phương trình $y^2 + y = 1$ có biệt thức $5 \equiv 0$ và một nghiệm duy nhất $y = 2$. Phương trình $y^2 + y = 4$ có biệt thức $17 \equiv 2$, không phải số chính phương, nên vô nghiệm. Ta được $3 \cdot 2 + 1 = 7$ điểm và $O$, nên $a_5 = 6 - 8 = -2$. Đây là các giá trị của Chương 6. Các nhân tử $N_p/p$ là $5/2$, $7/3$ và $8/5$.
:::

::: solution exr:bsdm-conductor-32
(a) Với $y^2 = x^3 + ax + b$, $\Delta = -16(4a^3 + 27b^2)$ và $c_4 = -48a$. Với $a = -1$, $b = 0$ ta được $\Delta = 64 = 2^6$ và $c_4 = 48$. Ước nguyên tố duy nhất của $\Delta$ là 2. (b) Một phép đổi biến với $u = 2$ sẽ cho một phương trình nguyên có biệt thức $2^{-12}\Delta = 1/64$, không phải số nguyên. Vậy phương trình tối tiểu tại 2. (c) Mục 12.2 đã chỉ ra rằng theo môđun 2 đường cong trở thành $(y + X)^2 = X^3$ với $x = X + 1$, có một điểm lùi. Vậy rút gọn là rút gọn cộng, và $E$ không nửa ổn định. (d) Rút gọn cộng tại $p = 2$, trong đó $f_2$ đến từ thuật toán Tate, ở đây $f_2 = 5$.
:::

::: solution exr:bsdm-frey-odd
$\Delta = 16(3 \cdot 5 \cdot 8)^2 = 230400 = 2^{10} \cdot 3^2 \cdot 5^2$ và $c_4 = 16(3^2 + 3 \cdot 5 + 5^2) = 16 \cdot 49 = 784$. Các số nguyên tố xấu lẻ là 3 và 5. Không số nào trong hai số đó chia hết $784 = 2^4 \cdot 7^2$. Vậy phương trình tối tiểu tại 3 và 5, và rút gọn tại đó là rút gọn nhân. Điều này khớp với phần (b): $3 \mid A$ cho $A^2 + AB + B^2 \equiv B^2 = 25 \equiv 1 \pmod 3$, và $5 \mid B$ cho $\equiv A^2 = 9 \equiv 4 \pmod 5$.
:::

::: solution exr:bsdm-lean-flt-four
Số hạng `fermatLastTheoremFour` có kiểu `FermatLastTheoremFor 4`, kiểu này khai triển thành phát biểu cho các số tự nhiên khác 0. Áp dụng nó cho $a$, $b$, $c$ và ba giả thiết, ta được khẳng định thứ nhất. Bổ đề `fermatLastTheoremFor_iff_int` chuyển phát biểu trên $\mathbb{N}$ thành phát biểu trên $\mathbb{Z}$. Điều này lo phần số mũ 4 trong chứng minh của @thm:bsdm-flt, và do đó mọi số mũ chia hết cho 4.

```lean
import Mathlib.NumberTheory.FLT.Four

example (a b c : ℕ) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    a ^ 4 + b ^ 4 ≠ c ^ 4 :=
  fermatLastTheoremFour a b c ha hb hc

example (a b c : ℤ) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    a ^ 4 + b ^ 4 ≠ c ^ 4 :=
  fermatLastTheoremFor_iff_int.mp fermatLastTheoremFour a b c ha hb hc
```
:::

::: solution exr:bsdm-gamma0-cosets
(a) Theo lập luận của Mục 12.4 với $p = 2$, các lớp kề tương ứng với ba điểm $(0 : 1)$, $(1 : 0)$, $(1 : 1)$ của $\mathbb{P}^1(\mathbb{F}_2)$. Các ma trận $I$, $S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ và $ST = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix}$ có các hàng dưới $(0, 1)$, $(1, 0)$ và $(1, 1)$. (b) Hàng dưới $(4, 1)$ cho $(4 : 1) = (1 : 4^{-1}) = (1 : 3)$, vì $4 \cdot 3 = 12 \equiv 1 \pmod{11}$. Vậy phần tử đại diện là $ST^3$. Để kiểm tra, $\begin{pmatrix} 1 & 0 \\ 4 & 1 \end{pmatrix}(ST^3)^{-1} = \begin{pmatrix} 1 & 0 \\ 4 & 1 \end{pmatrix}\begin{pmatrix} 3 & 1 \\ -1 & 0 \end{pmatrix} = \begin{pmatrix} 3 & 1 \\ 11 & 4 \end{pmatrix}$, nằm trong $\Gamma_0(11)$.
:::

::: solution exr:bsdm-parity
Tại $s = 1$ phương trình hàm trở thành $\Lambda(E, 1) = -\Lambda(E, 1)$, nên $\Lambda(E, 1) = 0$. Vì $\Lambda(E, 1) = (\sqrt{N}/2\pi)\Gamma(1)L(E, 1)$ và $\Gamma(1) = 1$, ta có $L(E, 1) = 0$. Vậy $r_{\mathrm{an}} \ge 1$, và dạng yếu dự đoán rằng hạng ít nhất là 1. Khi đó $E(\mathbb{Q})$ vô hạn.
:::

::: solution exr:bsdm-local-37
(a) Số nguyên tố 37 là xấu với $a_{37} = -1$ theo @eq:bsdm-bad-ap, nên nhân tử là $1/(1 - a_{37}37^{-s}) = 1/(1 + 37^{-s})$, và $a_{37^k} = a_{37}^k = (-1)^k$. (b) Theo tính nhân, $a_{74} = a_2a_{37} = (-2)(-1) = 2$ và $a_{111} = a_3a_{37} = (-3)(-1) = 3$. (c) Trong trường hợp không tách, các điểm không kỳ dị tạo thành một nhóm có $p + 1 = 38$ phần tử, kể cả $O$. Thêm điểm nút ta được 39 điểm, và quả thật $37 + 1 - a_{37} = 39$.
:::

::: solution exr:bsdm-level-eleven-ten
(a) Làm việc theo môđun $q^{10}$ và nhân $\prod_{n \le 9}(1 - q^n)$ từng bước:

- $(1 - q)(1 - q^2) = 1 - q - q^2 + q^3$.
- Nhân với $1 - q^3$: $1 - q - q^2 + q^4 + q^5 - q^6$.
- Nhân với $1 - q^4$: $1 - q - q^2 + 2q^5 - q^8 - q^9$.
- Nhân với $1 - q^5$: $1 - q - q^2 + q^5 + q^6 + q^7 - q^8 - q^9$.
- Nhân với $1 - q^6$: $1 - q - q^2 + q^5 + 2q^7 - q^9$.
- Nhân với $1 - q^7$: $1 - q - q^2 + q^5 + q^7 + q^8$.
- Nhân với $1 - q^8$: $1 - q - q^2 + q^5 + q^7 + q^9$.
- Nhân với $1 - q^9$: $P = 1 - q - q^2 + q^5 + q^7$.

Bây giờ bình phương $P$. Các hệ số của $q^0, \dots, q^9$ trong $P^2$ là $1$, $-2$, $1 - 2 = -1$, $2$, $1$, $2$, $-2$, $2 - 2 = 0$, $-2$, $-2$. Nhân với $q$ dời chúng thành $b_1, \dots, b_{10}$, như đã khẳng định.

(b) $a_4 = a_2^2 - 2 = 2$, $a_6 = a_2a_3 = 2$, $a_8 = a_2a_4 - 2a_2 = -4 + 4 = 0$, $a_9 = a_3^2 - 3 = -2$, $a_{10} = a_2a_5 = -2$. Với $a_1 = 1$ danh sách là $1, -2, -1, 2, 1, 2, -2, 0, -2, -2$, giống như ở (a).
:::

::: solution exr:bsdm-frey-disc
Ở đây $a_1 = a_3 = a_6 = 0$, $a_2 = B - A$ và $a_4 = -AB$. Vậy $b_2 = 4a_2 = 4(B - A)$, $b_4 = 2a_4 = -2AB$, $b_6 = 4a_6 = 0$ và $b_8 = 4a_2a_6 - a_4^2 = -A^2B^2$. Khi đó
$$ \Delta = 16(B - A)^2A^2B^2 + 64A^3B^3 = 16A^2B^2\bigl((B - A)^2 + 4AB\bigr) = 16A^2B^2(A + B)^2 . $$
Với $A + B = C$ và $ABC = (abc)^p$, biểu thức này bằng $16(abc)^{2p}$.
:::

::: solution exr:bsdm-root-number-six
(a) $(-3)^3 - 36(-3) = -27 + 108 = 81 = 9^2$. Hệ số góc tiếp tuyến là $\lambda = (3 \cdot 9 - 36)/(2 \cdot 9) = -1/2$, nên $x(2P) = \lambda^2 - 2(-3) = 1/4 + 6 = 25/4$. Theo định lý Nagell-Lutz (@thm:tors-nagell-lutz), một điểm có cấp hữu hạn có tọa độ nguyên. Vậy $2P$ có cấp vô hạn, và $P$ cũng vậy. (b) Dạng yếu cho $r_{\mathrm{an}} = 1$, và @eq:bsdm-parity cho $w = (-1)^1 = -1$. (c) Có. Giá trị $w = -1$ của chương trình khớp, và $L'(E_6, 1) \ne 0$ cho thấy $r_{\mathrm{an}} = 1$, bằng hạng. Vì $6 \equiv 6 \pmod 8$, @thm:cnum-parity cũng cho số gốc $-1$.
:::

::: solution exr:bsdm-compute
Gọi `Partial` một lần cho mỗi đường cong với 61 cận, lấy lôgarit, và dùng công thức hệ số góc $\sum(u_i - \bar{u})(v_i - \bar{v})/\sum(u_i - \bar{u})^2$ với $u_i = \log\log X_i$ và $v_i = \log P_E(X_i)$. Trên $10^3 \le X \le 10^6$ các hệ số góc là $-0.027$, $1.042$, $1.970$ và $3.089$. Trên 9 cận từ 10 tới $10^3$, với các giá trị của @fig:bsdm-opening, chúng là $0.093$, $1.129$, $2.440$ và $3.839$. Khoảng lớn hơn cho các hệ số góc gần với hạng hơn. Với $X$ nhỏ, vài nhân tử đầu tiên chiếm ưu thế, và hằng số $C_E$ làm nhòe hệ số góc.
:::

::: solution exr:bsdm-l-eleven
Đặt $x = 0.1504008$. Các số hạng $2(a_n/n)x^n$ với $n = 1, \dots, 7$ là $0.3008016$, $-0.0452408$, $-0.0022681$, $0.0005117$, $0.0000308$, $0.0000077$ và $-0.0000010$. Các tổng riêng là $0.3008016$, $0.2555608$, $0.2532927$, $0.2538044$, $0.2538352$, $0.2538429$ và $0.2538419$. Tổng cuối khớp với $\Omega_E/25 = 0.2538419$ tới sáu chữ số thập phân, còn tổng thứ sáu thì không, nên cần bảy số hạng. Số hạng $n = 8$ bằng 0, vì $a_8 = 0$.
:::

::: solution exr:bsdm-convergence-product
(a) Chỉ có hữu hạn $p$ thỏa $|x_p| \ge 1/2$. Với $|x| < 1/2$, chuỗi của $\log(1 + x)$ cho $|\log(1 + x)| \le |x| + |x|^2 + \dots \le 2|x|$. Vậy $\sum_p \log(1 + x_p)$, lấy trên các $p$ có $|x_p| < 1/2$, hội tụ tuyệt đối tới một $\ell$ nào đó. Các tích riêng trên các $p$ này là $\exp$ của các tổng riêng, nên chúng tiến về $e^\ell \ne 0$. Hữu hạn nhân tử còn lại khác 0, vì $x_p \ne -1$.

(b) Nhân tử địa phương là $\sum_{k \ge 0} a_{p^k}p^{-ks}$, nên $x_p(s) = \sum_{k \ge 1} a_{p^k}p^{-ks}$. Đặt $u = p^{1/2 - \sigma}$, khi đó $u < p^{-1} \le 1/2$. Tại một số nguyên tố tốt, cận của @prop:bsdm-local-factor cho
$$ |x_p(s)| \le \sum_{k \ge 1}(k + 1)u^k = \frac{1}{(1 - u)^2} - 1 = \frac{u(2 - u)}{(1 - u)^2} \le \frac{2u}{1/4} = 8u . $$
Tại một số nguyên tố xấu, $|x_p(s)| \le \sum_{k \ge 1}p^{-k\sigma} \le 2p^{-\sigma} \le 8u$. Mỗi nhân tử khác 0, nên $x_p \ne -1$. Vì $1/2 - \sigma < -1$, $\sum_p 8p^{1/2 - \sigma} < \infty$. Theo (a), tích hội tụ. Giới hạn của nó là $L(E, s)$ theo @prop:bsdm-convergence.

(c) Theo (a), giới hạn khác 0.
:::

::: solution exr:bsdm-frey-two
(a) Với $x = 4X$ và $y = 8Y + 4X$, vế trái là $64Y^2 + 64XY + 16X^2$ và vế phải là $64X^3 + 16(B - A)X^2 - 4ABX$. Chia cho 64 và chuyển $X^2/4$ sang vế phải ta được phương trình đã nêu. Vì $A \equiv 3$ và $B \equiv 0 \pmod 4$, $B - A - 1 \equiv 0 \pmod 4$. Vì $32 \mid B$, $16 \mid AB$. Vậy các hệ số là số nguyên.

(b) Phép đổi biến có $u = 2$, nên $\Delta' = 2^{-12}\Delta = 2^{-12} \cdot 16(abc)^{2p} = (abc)^{2p}/2^8$ và $c_4' = 2^{-4}c_4 = A^2 + AB + B^2$, theo @prop:glaw-delta-scale và quy tắc tương tự cho $c_4$. Ở đây $v_2(\Delta') = 2p\,v_2(b) - 8 \ge 10 - 8 = 2$, nên $\Delta'$ là một số nguyên chia hết cho 4.

(c) $c_4' = A^2 + AB + B^2$ lẻ, vì $A$ lẻ và $B$ chẵn. Phương trình mới có hệ số nguyên, $2 \mid \Delta'$ và $2 \nmid c_4'$. Vậy nó tối tiểu tại 2, như trong phần (b) của mệnh đề, và rút gọn tại 2 là rút gọn nhân. Cùng với phần (b), mọi số nguyên tố xấu đều chia hết $abc$ với số mũ 1, và mọi số nguyên tố chia hết $abc$ đều xấu, vì $2 \mid b$. Vậy $N = \prod_{q \mid abc} q$.
:::

::: solution exr:bsdm-local-factor-roots
(a) So sánh hệ số, $\alpha + \beta = a_p$ và $\alpha\beta = p$. Chúng là nghiệm của $z^2 - a_pz + p$, có biệt thức $a_p^2 - 4p$ âm theo cận Hasse, vì $4p$ không phải số chính phương. Vậy chúng là hai số phức liên hợp, và $|\alpha|^2 = \alpha\bar{\alpha} = \alpha\beta = p$.

(b) $\frac{1}{(1 - \alpha T)(1 - \beta T)} = \sum_i \alpha^iT^i \cdot \sum_j \beta^jT^j$. Hệ số của $T^k$ là $\sum_{i + j = k}\alpha^i\beta^j$, và theo @eq:bsdm-local-factor nó bằng $a_{p^k}$. Tổng có $k + 1$ số hạng, mỗi số hạng có giá trị tuyệt đối $p^{k/2}$.

(c) Vì $\alpha \ne \beta$, tổng cấp số nhân cho $\sum_{i = 0}^{k}\alpha^i\beta^{k - i} = (\alpha^{k + 1} - \beta^{k + 1})/(\alpha - \beta)$. Viết $\alpha = \sqrt{p}e^{i\theta}$ và $\beta = \sqrt{p}e^{-i\theta}$, với $\cos\theta = a_p/(2\sqrt{p})$. Khi đó $a_{p^k} = p^{k/2}\sin((k + 1)\theta)/\sin\theta$, chính là công thức trong chứng minh của @prop:bsdm-local-factor.
:::

::: solution exr:bsdm-deduce-flt
(a) Đặt $g = \gcd(x, y, z)$. Khi đó $(x/g, y/g, z/g)$ vẫn là một nghiệm. Nếu một số nguyên tố $q$ chia hết hai số hạng của nó thì $q^p$ chia hết lũy thừa bậc $p$ của số hạng thứ ba, nên $q$ chia hết cả ba, điều này không thể xảy ra. Vậy các số hạng đôi một nguyên tố cùng nhau, và có nhiều nhất một số chẵn. Nếu cả ba đều lẻ thì $x^p + y^p$ chẵn còn $z^p$ lẻ. Vậy có đúng một số chẵn.

(b) Vì $p$ lẻ, $(-z)^p = -z^p$ và $x^p + y^p + (-z)^p = 0$. Sắp $x$, $y$, $-z$ thành $u_1, u_2, u_3$ với $u_2$ chẵn. Khi đó $u_1^p + u_2^p = (-u_3)^p$, nên $(a, b, c) = (u_1, u_2, -u_3)$ là một nghiệm với $b$ chẵn. Nếu $a \equiv 1 \pmod 4$, thay $(a, b, c)$ bằng $(-a, -b, -c)$, vẫn là một nghiệm vì $p$ lẻ. Bây giờ $a \equiv 3 \pmod 4$. Khi đó $A = a^p \equiv a \equiv 3 \pmod 4$, vì $a^2 \equiv 1 \pmod 8$, và $2^5 \mid b^5 \mid B$.

(c) Chứng minh của @prop:bsdm-frey-discriminant chỉ dùng $A + B = C$, tính nguyên tố cùng nhau, $A \equiv 3 \pmod 4$ và $32 \mid B$. Biệt thức là một số chính phương nhân 16, và tính chia hết không phụ thuộc vào dấu.

(d) Từ nghiệm, sang nghiệm chuẩn hóa theo (a) và (b). Rồi tới đường cong Frey, nửa ổn định với độ dẫn $\prod_{q \mid abc} q$ theo @prop:bsdm-frey-discriminant. Nó là modula theo @thm:bsdm-modularity, trong trường hợp nửa ổn định của [@wiles1995] và [@taylorwiles1995]. Khi đó tồn tại một dạng khác 0 mức 2 theo @thm:bsdm-ribet, từ [@ribet1990]. Nhưng $S_2(\Gamma_0(2)) = 0$ theo @eq:bsdm-small-levels, từ [@diamond2005]. Các trường hợp $n = 4$ và $p = 3$ đến từ @prop:dio-flt4 và [@euler1770].
:::

::: solution exr:bsdm-birch1965
(a) Với $p \equiv 3 \pmod 4$, $-1$ không phải số chính phương theo môđun $p$, nên $\left(\frac{-1}{p}\right) = -1$. Viết $f(x) = x^3 - Dx$, một hàm lẻ. Phép đếm điểm cho $N_p = 1 + \sum_x\bigl(1 + \bigl(\frac{f(x)}{p}\bigr)\bigr) = p + 1 + \sum_x\bigl(\frac{f(x)}{p}\bigr)$. Với $x \ne 0$, $\bigl(\frac{f(-x)}{p}\bigr) = \bigl(\frac{-1}{p}\bigr)\bigl(\frac{f(x)}{p}\bigr) = -\bigl(\frac{f(x)}{p}\bigr)$, nên các số hạng ứng với $x$ và $-x$ triệt tiêu nhau. Số hạng ứng với $x = 0$ bằng 0. Vậy $N_p = p + 1$. (b) Khi đó $N_p/p = 1 + 1/p$, không phụ thuộc vào $D$. (c) $0.6555143886/5.2441151086 = 0.1250000$, nên $L(E, 1)/\Omega_E = 1/8$. Ở đây $r = 0$, $R_E = 1$ và $N = 32$, nên @eq:bsdm-strong trở thành $L(E, 1)/\Omega_E = m \cdot c_2/4^2 = m/8$. Nó dự đoán $m = 1$: Ш tầm thường.
:::

::: solution exr:bsdm-frey1986
(a) Ở đây $A \equiv 3 \pmod 4$ và $32 \mid B$, nên @exr:bsdm-frey-two áp dụng được với $ABC$ thay cho $(abc)^p$. Nó cho $\Delta' = (3 \cdot 32 \cdot 35)^2/2^8 = 3360^2/256 = 210^2 = 44100$ và $c_4' = 9 + 96 + 1024 = 1129$. Vì $1129$ lẻ và có số dư 1, 4, 2 theo môđun 3, 5, 7, rút gọn là rút gọn nhân tại 2, 3, 5 và 7. Vậy $N = 210$, và $\log|\Delta'|/\log N = \log(210^2)/\log 210 = 2$.

(b) Lấy $x$, $y$, $z$ dương với $x^p + y^p = z^p$. Nếu $x = 1$ thì $z > y \ge 1$ và $z^p - y^p \ge z^p - (z - 1)^p \ge z^{p - 1} \ge 2$, mâu thuẫn. Vậy $x$, $y$, $z \ge 2$, đôi một nguyên tố cùng nhau, và $|abc| = xyz \ge 2 \cdot 3 \cdot 5 = 30$. Đặt $\ell = \log|abc|$. Khi đó $\log|\Delta'| = 2p\ell - 8\log 2$ và $\log N \le \ell$, vì $N = \prod_{q \mid abc} q \le |abc|$. Vậy $\log|\Delta'|/\log N \ge 2p - 8\log 2/\ell \ge 2p - 8\log 2/\log 6$.

(c) Lấy $\varepsilon = 1$. Cận $8\log 2/\log 6$ xấp xỉ $3.1$, nên (b) cho $|\Delta'| \ge N^{2p - 3.1}$, trong khi cận Szpiro cho $|\Delta'| \le C_1N^7$. Do đó $N^{2p - 10.1} \le C_1$. Vì $x, y, z \ge 2$ đôi một nguyên tố cùng nhau, $abc$ có ít nhất ba ước nguyên tố, nên $N \ge 2 \cdot 3 \cdot 5 = 30$, và bất đẳng thức này sai khi $p$ đủ lớn. Vậy nếu có nghiệm với vô hạn $p$ thì điều đó mâu thuẫn với giả thuyết.
:::
