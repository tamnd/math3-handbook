---
title: "Lời giải"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/solutions.md
source_hash: "027003bf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cyfd-opening
1. $x^3 + y^3 = (x + y)(x + \zeta_3 y)(x + \zeta_3^2 y)$. Với $x = 2$, $y = 1$, nhân tử thứ nhất là $3$, và tích của hai nhân tử kia là $4 - 2 + 1 = 3$. Tích là $9 = 8 + 1$.
2. Với $T = -x/y$, ta được $T^p - 1 = -\frac{x^p}{y^p} - 1$ chỉ khi $p$ lẻ. Công thức $x^p - y^p = \prod_i(x - \zeta^i y)$ đúng với mọi $p$.
3. Số $-4$ là $-1 \cdot 2^2$, và đơn vị $-1$ không phải một bình phương trong $\mathbb{Z}$. Kết luận đúng là mỗi nhân tử là một đơn vị nhân một bình phương.
:::

::: answer chk:cyfd-integers
1. Với $n = 16$, nó là $\frac{16^8}{2^8} = 2^{24} = 16777216$. Với $n = 20$, nó là $\frac{20^8}{2^8 \cdot 5^2} = 4000000$. Cả hai dấu là $+$, vì $\varphi(n)/2 = 4$.
2. Có. $\zeta_5 + \zeta_5^4 = 2\cos\frac{2\pi}{5} = \frac{\sqrt5 - 1}{2}$, nên số này là $1 + \zeta_5 + \zeta_5^4$.
3. Bổ đề cần một trong các hệ số bằng $0$. Ở đây tất cả là $1$, và tổng là $0$.
:::

::: answer chk:cyfd-splitting
1. Với $p = 2$: $e = 2$, $f = 4$, $g = 1$. Với $p = 3$ và $p = 7$: $e = 1$, $f = 4$, $g = 2$. Với $p = 5$: $e = 4$, $f = 1$, $g = 2$.
2. Trường này ứng với $H = \{1, -1\}$. Vậy đó là các số nguyên tố $p \equiv \pm1 \pmod 7$.
3. Cấp của $7$ modulo $5$ là $4$, nên nguyên tố duy nhất trên $7$ có chuẩn $7^4$. Một phần tử có chuẩn $7$ sẽ sinh ra một nguyên tố có chuẩn $7$.
:::

::: answer chk:cyfd-units
1. $u/\bar u = \zeta_7$, và $2r \equiv 1 \pmod 7$ cho $r = 4$. Khi đó $\varepsilon = \zeta_7^{-4} + \zeta_7^{-3} = \zeta_7^3 + \zeta_7^4 = 2\cos\frac{6\pi}{7}$.
2. Không. Thương $\lambda/\bar\lambda$ là $-\zeta$, và đây không phải một lũy thừa của $\zeta$. Bổ đề nói về các đơn vị, còn $\lambda$ không phải một đơn vị.
3. $u = \zeta_5(1 + \zeta_5)$ và $u/\bar u = \zeta_5^3$. Vậy $r = 4$ và $\varepsilon = \zeta_5^{-3} + \zeta_5^{-2} = \zeta_5^2 + \zeta_5^3 = -\frac{1 + \sqrt5}{2}$.
:::

::: answer chk:cyfd-regular
1. Thương $\frac{5 + \zeta_3}{3}$ gần $2$, và phần dư là $5 + \zeta_3 - 6 = -\lambda$. Vì $\lambda$ chia hết $3$, một ước chung lớn nhất là $\lambda = 1 - \zeta_3$.
2. Cấp của lớp của $\mathfrak{a}$ chia hết $23$ và $3$, nên nó là $1$.
3. Trong bước cuối. Iđêan $\mathfrak{p}^{11}$ là iđêan chính khi và chỉ khi cấp $3$ của lớp của nó chia hết $11$.
:::

::: answer chk:cyfd-first-case
1. Theo định lý nhỏ Fermat, $x^p \equiv x \pmod p$, nên đồng dư modulo $p$ là $x + y \equiv z$. Nó có nghiệm $1 + 1 \equiv 2$ với $p \nmid xyz$.
2. Trong Bước 1, để thấy ba số không cùng bằng nhau modulo $p$ và $p \nmid x + y$, và trong Bước 5 với $k = 0$ và $k \geq 2$.
3. Với $x = y = 1$, các số $1 + \zeta^i$ có $i \neq 0$ là các đơn vị, nên không có ước chung. Với $x = 2$, $y = 3$, ta có $2 + 3\zeta^i = 5 - 3(1 - \zeta^i)$, và cả năm số chia hết cho $\lambda$.
:::

::: answer chk:cyfd-exponent-three
1. $x + y = 9$ có $v = 4$. Chuẩn của $1 + 8\omega$ là $1 - 8 + 64 = 57 = 3 \cdot 19$, nên $v = 1$, và điều này cũng đúng với liên hợp $1 + 8\omega^2$. Tổng là $6 = v(513)$, vì $513 = 27 \cdot 19$.
2. Phép xuống thang dẫn từ $u = 1$ tới một phương trình với một đơn vị $u_1$ khác. Nếu định lý chỉ nói về $u = 1$ thì phương trình mới sẽ không phải một phản ví dụ của nó.
3. Modulo $9$, vế trái là $0$ hoặc $\pm2$, và vế phải là $\pm3$. Các hiệu là $\pm3$, $\pm1$ và $\pm5$, và $9$ không chia hết số nào trong đó.
:::

::: answer chk:cyfd-criterion
1. Modulo $7$, ta có $B_1 = -\frac12 = 3$. Với $k = 2$, phương trình là $1 + 3B_1 + 3B_2 = 0$, nên $3B_2 = -10 = 4$ và $B_2 = 6$. Với $B_3 = 0$, phương trình cho $k = 4$ là $1 + 5B_1 + 10B_2 + 5B_4 = 0$. Vậy $5B_4 = -76 = 1$ và $B_4 = 3$. Không lớp nào là $0$, nên $7$ là chính quy.
2. Nó không chính quy, vì $16 \leq 3617 - 3$.
3. Với $11$, ta cần $B_2, \dots, B_8$, có các tử số là $\pm1$. Với $13$, ta cần thêm $B_{10}$ có tử số $5$. Số $B_{12}$ không cần tới.
:::

::: answer chk:cyfd-jacobi
1. Các lũy thừa $3^0, \dots, 3^5$ là $1, 3, 2, 6, 4, 5$. Vậy $\chi = 1$ tại $1, 6$, $\chi = \omega$ tại $3, 4$ và $\chi = \omega^2$ tại $2, 5$. Các tích $\chi(t)\chi(1 - t)$ với $t = 2, 3, 4, 5, 6$ là $\omega^2, 1, \omega^2, 1, \omega^2$. Tổng là $2 + 3\omega^2 = -1 - 3\omega$, với chuẩn $1 - 3 + 9 = 7$.
2. $244 = 1^2 + 27 \cdot 3^2$ và $1 \equiv 1 \pmod 3$. Vậy $A = 1$ và $\lvert B \rvert = 3$, và có $61 - 2 + 1 = 60$ điểm.
3. $11 \equiv 2 \pmod 3$, nên có $11$ điểm.
:::

::: answer chk:cyfd-after
1. Các số mũ $\lfloor 2a/5 \rfloor$ là $0, 0, 1, 1$. Ta có $\sigma_3^{-1} = \sigma_2$ và $\sigma_4^{-1} = \sigma_4$. Vậy iđêan là $\sigma_2(\mathfrak{a})\sigma_4(\mathfrak{a})$.
2. Các số mũ là $0$ và $1$, nên đó là $\sigma_2(\mathfrak{a}) = \bar{\mathfrak{a}}$. Mọi iđêan của $\mathbb{Z}[\zeta_3]$ là iđêan chính, nên đây không phải thông tin mới.
3. Các chỉ số là $k = 62$ và $k = 110$, nên các nhóm là $C_{95}$ và $C_{47}$. Định lý không nói gì về $C_i$ với $i$ chẵn.
:::

## Bài tập

::: solution exr:cyfd-norm-seven
Các liên hợp của $1 - \zeta_7$ là $1 - \zeta_7^a$ với $1 \leq a \leq 6$, và đây là các số $1 - r$ với các nghiệm $r$ của $\Phi_7(x) = 1 + x + \dots + x^6$. Vậy chuẩn là $\Phi_7(1) = 7$. Mỗi thương $\frac{1 - \zeta_7^a}{1 - \zeta_7}$ là một đơn vị theo @eq:cyfd-ratio. Vậy $7 = \prod_a(1 - \zeta_7^a)$ là một đơn vị nhân $(1 - \zeta_7)^6$.
:::

::: solution exr:cyfd-disc-fifteen
Ở đây $\varphi(15) = 8$. Công thức cho $\frac{15^8}{3^{8/2} \cdot 5^{8/4}} = \frac{3^8 \cdot 5^8}{3^4 \cdot 5^2} = 3^4 \cdot 5^6 = 81 \cdot 15625 = 1265625$ với dấu $(-1)^4 = 1$. Cách thứ hai dùng $\mathbb{Q}(\zeta_3)$ có biệt thức $-3$ và bậc $2$, và $\mathbb{Q}(\zeta_5)$ có biệt thức $125$ và bậc $4$. Vậy biệt thức là $(-3)^4 \cdot 125^2 = 81 \cdot 15625$. Các số nguyên tố phân nhánh là $3$ và $5$.
:::

::: solution exr:cyfd-split-five
Cấp của $2$ modulo $5$ là $4$, nên $2$ là trơ, và nguyên tố duy nhất trên nó là $(2)$ có chuẩn $16$. Vì $11 \equiv 1 \pmod 5$, số nguyên tố $11$ phân rã hoàn toàn, thành bốn nguyên tố có chuẩn $11$. Theo @ex:cyfd-factor-five, phần tử $2 + \zeta_5$ có chuẩn $11$. Vậy các liên hợp $2 + \zeta_5$, $2 + \zeta_5^2$, $2 + \zeta_5^3$ và $2 + \zeta_5^4$ của nó sinh ra các nguyên tố có chuẩn $11$. Nhóm Galois tác động bắc cầu lên bốn nguyên tố, nên mỗi nguyên tố xuất hiện một lần.
:::

::: solution exr:cyfd-forty-nine
Ta có $1 + 2^7 = 129 = 2 \cdot 49 + 31$ và $3^7 = 2187 = 44 \cdot 49 + 31$. Vậy phương trình $x^7 + y^7 = z^7$ có nghiệm $(1, 2, 3)$ modulo $49$, và $7 \nmid 1 \cdot 2 \cdot 3$. Do đó một đồng dư modulo $49$ không thể cho một mâu thuẫn, như nó làm được modulo $9$ và $25$ với các số mũ $3$ và $5$.
:::

::: solution exr:cyfd-one-plus-zeta
Cho $\zeta = \zeta_n$. Ta có $1 + \zeta = \frac{1 - \zeta^2}{1 - \zeta}$. Vì $n$ lẻ, $\zeta = (\zeta^2)^{(n+1)/2}$. Vậy nghịch đảo $\frac{1 - \zeta}{1 - \zeta^2} = 1 + \zeta^2 + \dots + \zeta^{2 \cdot \frac{n-1}{2}}$ cũng nằm trong $\mathbb{Z}[\zeta]$.

Cho $r = \frac{n+1}{2}$. Khi đó $1 + \zeta = \zeta^r(\zeta^{-r} + \zeta^{1-r})$, và $1 - r \equiv r \pmod n$. Vậy nhân tử thứ hai là $\zeta^r + \zeta^{-r}$, một số thực.

Với $n$ chẵn, ta viết $1 + \zeta_n = 1 - (-\zeta_n)$. Nếu $4 \mid n$ thì $-\zeta_n$ có cấp $n$. Nếu $n = 2m$ với $m$ lẻ thì nó có cấp $m$. Theo @lem:cyfd-lambda và @exr:cyfd-one-minus-zeta, số $1 - \xi$ với một căn của đơn vị $\xi$ có cấp $j > 1$ là một đơn vị khi và chỉ khi $j$ không phải lũy thừa của một số nguyên tố. Vậy $1 + \zeta_n$ không phải một đơn vị đúng với $n = 2$ (khi đó nó là $0$), với $n = 2^k$ có $k \geq 2$, và với $n = 2q$ có một lũy thừa $q > 1$ của một số nguyên tố lẻ.
:::

::: solution exr:cyfd-one-minus-zeta
Ta có $\frac{x^n - 1}{x - 1} = \prod_{d \mid n,\, d > 1}\Phi_d(x)$, và với $x = 1$ điều này cho $n = \prod_{d \mid n,\, d > 1}\Phi_d(1)$. Nếu $d = p^i$ là lũy thừa của một số nguyên tố thì $\Phi_d(1) = p$. Với mỗi số nguyên tố $p$ chia hết $n$ đúng $a$ lần, có $a$ ước như vậy là $d = p, \dots, p^a$. Vậy các lũy thừa của số nguyên tố cùng nhau cho nhân tử $n$. Do đó tích của $\Phi_d(1)$ trên mọi ước khác là $1$. Các số này là số nguyên, nên mỗi số là $\pm1$. Nếu $n$ không phải lũy thừa của một số nguyên tố thì $\operatorname{N}(1 - \zeta_n) = \Phi_n(1) = \pm1$, và $1 - \zeta_n$ là một đơn vị theo @prop:nrmd-units.
:::

::: solution exr:cyfd-discriminant
1. Theo @thm:cyfd-integers và @prop:nrmd-power-basis, giá trị tuyệt đối của biệt thức là $\lvert\operatorname{N}(\Phi_q'(\zeta_q))\rvert$. Phương trình cho $\lvert\operatorname{N}(\Phi_q'(\zeta_q))\rvert = \frac{q^m}{\lvert\operatorname{N}(\zeta_q^{q/p} - 1)\rvert}$. Số $\zeta_q^{q/p} = \zeta_p$ là một căn nguyên thủy bậc $p$ của đơn vị. Trường $\mathbb{Q}(\zeta_p)$ của nó có bậc $p - 1$, và chuẩn của $\zeta_p - 1$ từ trường này là $\pm p$. Bậc của $\mathbb{Q}(\zeta_q)$ trên nó là $\frac{m}{p-1} = \frac qp$. Vậy chuẩn từ $\mathbb{Q}(\zeta_q)$ là $\pm p^{q/p}$.
2. Theo phần 1 và $\frac qp = \frac{\varphi(q)}{p-1}$, giá trị tuyệt đối đúng với các lũy thừa của số nguyên tố $q > 2$. Nó cũng đúng với $q = 2$, khi cả hai vế là $1$. Bây giờ cho $n = qm$ như trong chứng minh của @thm:cyfd-integers. Biệt thức là $d_K^{\varphi(m)}d_L^{\varphi(q)}$. Với $\varphi(q)\varphi(m) = \varphi(n)$, giá trị tuyệt đối của nó là
$$ \frac{q^{\varphi(n)}}{p^{\varphi(n)/(p-1)}} \cdot \frac{m^{\varphi(n)}}{\prod_{\ell \mid m}\ell^{\varphi(n)/(\ell-1)}} = \frac{n^{\varphi(n)}}{\prod_{\ell \mid n}\ell^{\varphi(n)/(\ell-1)}} , $$
trong đó $\ell$ chạy trên các số nguyên tố. Với $n \geq 3$, trường không có phép nhúng thực nào, vì không liên hợp nào của $\zeta_n$ là số thực. Vậy $r_2 = \frac{\varphi(n)}{2}$, và @prop:nrmd-sign cho dấu.
:::

::: solution exr:cyfd-small-units
1. Bốn số $\lvert\sigma_a(x)\rvert^2$ dương, và tích của chúng là $\operatorname{N}(x)^2 \geq 1$. Trung bình cộng ít nhất là trung bình nhân, nên $\frac{T(x)}{4} \geq 1$.
2. Theo Mục 4, các đơn vị là $u = \pm\zeta_5^j\gamma^k$ với $\gamma = \frac{1 + \sqrt5}{2}$. Các liên hợp $\sigma_1, \sigma_4$ giữ cố định $\gamma$, còn $\sigma_2, \sigma_3$ đưa nó tới $-\gamma^{-1}$. Vậy $T(u) = 2(\gamma^{2k} + \gamma^{-2k})$. Với $k = 0$, số này là $4$. Với $k = \pm1$, nó là $2 \cdot 3 = 6$, vì $\gamma^2 + \gamma^{-2} = (\gamma - \gamma^{-1})^2 + 2 = 3$. Với $k = \pm2$, nó là $2(3^2 - 2) = 14$, và với $\lvert k \rvert$ lớn hơn, nó lớn hơn. Vậy các đơn vị với $T(u) < 14$ là $\pm\zeta_5^j$, $\pm\zeta_5^j\gamma$ và $\pm\zeta_5^j\gamma^{-1}$. Có $30$ đơn vị như vậy.
:::

::: solution exr:cyfd-eleven
1. Nếu $11 \nmid a$ thì $(a^5)^2 = a^{10} \equiv 1 \pmod{11}$, nên $a^5 \equiv \pm1$. Giả sử $11 \nmid xyz$. Khi đó $x^5 + y^5$ là $0$ hoặc $\pm2$ modulo $11$, và $z^5$ là $\pm1$. Điều này là không thể.
2. Nếu $29 \nmid a$ thì $a^7$ là một nghiệm của $t^4 = 1$ trong $\mathbb{F}_{29}$. Vì $12^2 = 144 \equiv -1$, các nghiệm là $\pm1$ và $\pm12$. Các tổng của hai số trong đó là $0$, $\pm2$, $\pm11$, $\pm13$ và $\pm24$, và $24 \equiv -5$. Không số nào trong đó là $\pm1$ hay $\pm12$ modulo $29$.
:::

::: solution exr:cyfd-b32
1. $37 \cdot 208360028141 = 7709321041217$, và $32 \leq 37 - 3$. Theo tiêu chuẩn Kummer, $37$ không chính quy.
2. Với $17$, ta cần các tử số của $B_2, \dots, B_{14}$, là $\pm1$, $5$, $-691$ và $7$. Ta có $691 = 40 \cdot 17 + 11$, nên $17$ không chia hết số nào trong đó. Với $19$, ta cần thêm $3617 = 190 \cdot 19 + 7$, và $691 = 36 \cdot 19 + 7$. Với $23$, ta cần các tử số tới $B_{20}$. Các phần dư của $691$, $3617$, $43867$ và $174611$ modulo $23$ là $1$, $6$, $6$ và $18$. Không số nào là $0$, nên cả ba số nguyên tố là chính quy.
3. Tiêu chuẩn dùng các chỉ số tới $p - 3 = 34$. Với $k = p - 1 = 36$, hệ số $k + 1 = 37$ trong @eq:cyfd-bernoulli là $0$ modulo $37$, và theo định lý von Staudt và Clausen, $37$ chia hết mẫu số của $B_{36}$.
:::

::: solution exr:cyfd-euclidean-five
1. Nếu ta thêm số hạng $a = 0$ thì $\sum_{a=0}^{4}\bigl\lvert\sum_i x_i\zeta_5^{ai}\bigr\rvert^2 = \sum_{i,j}x_ix_j\sum_{a=0}^{4}\zeta_5^{a(i-j)} = 5\sum_i x_i^2$. Số hạng với $a = 0$ là $(\sum_i x_i)^2$. Vậy $T(x) = 5\sum x_i^2 - (\sum x_i)^2$. Trong biểu thức này, mỗi $x_i^2$ có hệ số $4$ và mỗi $x_ix_j$ với $i < j$ có hệ số $-2$. Đây là $\sum_{i<j}(x_i - x_j)^2$.
2. Đặt phần lẻ của các $x_i$ lên một đường tròn có độ dài $1$. Năm điểm chia đường tròn thành năm cung, và một cung có độ dài ít nhất là $\frac15$. Cắt đường tròn tại cung này. Khi đó mọi điểm nằm trong một khoảng có độ dài nhiều nhất là $\frac45$ trên đường thẳng, và chúng sai khác các $x_i$ những số nguyên.
3. Một thay đổi các $x_i$ bằng các số nguyên làm $x$ thay đổi một phần tử $\kappa$ của $\mathbb{Z}[\zeta_5]$. Hàm $\sum_{i<j}(x_i - x_j)^2$ lồi theo từng biến, nên trên khoảng này nó lớn nhất khi mỗi $x_i$ là một trong hai đầu. Với $k$ điểm ở một đầu, tổng là $k(5 - k)\frac{16}{25} \leq 6 \cdot \frac{16}{25} = \frac{96}{25}$. Theo bất đẳng thức giữa trung bình cộng và trung bình nhân
$$ \lvert\operatorname{N}(x - \kappa)\rvert = \Bigl(\prod_{a=1}^{4}\lvert\sigma_a(x - \kappa)\rvert^2\Bigr)^{1/2} \leq \Bigl(\frac{T(x - \kappa)}{4}\Bigr)^2 \leq \Bigl(\frac{24}{25}\Bigr)^2 < 1 . $$
Mọi phần tử của $\mathbb{Q}(\zeta_5)$ có dạng $\sum x_i\zeta_5^i$. Vậy với $\alpha, \beta \in \mathbb{Z}[\zeta_5]$ có $\beta \neq 0$, ta lấy $x = \alpha/\beta$ và nhân với $\lvert\operatorname{N}(\beta)\rvert$. Đây là phép chia có dư.
:::

::: solution exr:cyfd-jacobi
(a) $J(\chi_0, \chi_0) = \sum_t 1 = p$, và $J(\chi_0, \chi) = \sum_t\chi(1 - t) = 0$. Tổng $J(\chi, \chi_0)$ là $\sum_t\chi(t) = 0$.

(b) Số hạng với $t = 1$ là $0$. Với $t \neq 1$, ta có $\chi(t)\bar\chi(1 - t) = \chi\bigl(\frac{t}{1 - t}\bigr)$. Ánh xạ $t \mapsto s = \frac{t}{1-t}$ là một song ánh từ $\mathbb{F}_p \setminus \{1\}$ tới $\mathbb{F}_p \setminus \{-1\}$, với ánh xạ ngược $s \mapsto \frac{s}{1+s}$. Vậy tổng là $\sum_{s \neq -1}\chi(s) = 0 - \chi(-1)$.

Với (c) và (d), cho $\chi$ và $\psi$ không tầm thường. Khi đó
$$ g(\chi)g(\psi) = \sum_{r \in \mathbb{F}_p}\Bigl(\sum_{s \in \mathbb{F}_p}\chi(s)\psi(r - s)\Bigr)\zeta_p^r . $$
Với $r \neq 0$, ta đặt $s = rt$, và tổng bên trong là $\chi(r)\psi(r)J(\chi, \psi)$. Với $r = 0$, nó là $\psi(-1)\sum_{s \neq 0}\chi(s)\psi(s)$.

(c) Cho $\psi = \bar\chi$. Với $r \neq 0$, tổng bên trong là $J(\chi, \bar\chi) = -\chi(-1)$, và với $r = 0$, nó là $\chi(-1)(p - 1)$. Vì $\sum_{r \neq 0}\zeta_p^r = -1$, tích là $\chi(-1) + \chi(-1)(p - 1) = \chi(-1)p$. Hơn nữa $\overline{g(\chi)} = \sum_t\bar\chi(t)\zeta_p^{-t} = \chi(-1)g(\bar\chi)$, theo phép thế $t \mapsto -t$. Vậy $\lvert g(\chi)\rvert^2 = \chi(-1)^2p = p$.

(d) Nếu $\chi\psi \neq \chi_0$ thì tổng bên trong với $r = 0$ là $0$. Vậy $g(\chi)g(\psi) = J(\chi, \psi)\sum_{r \neq 0}\chi(r)\psi(r)\zeta_p^r = J(\chi, \psi)g(\chi\psi)$. Theo (c), cả ba tổng Gauss có giá trị tuyệt đối $\sqrt p$, nên $\lvert J(\chi, \psi)\rvert = \sqrt p$.
:::

::: solution exr:cyfd-quadratic-subfield
1. Nhóm Galois là cyclic có cấp chẵn $p - 1$. Vậy nó có đúng một nhóm con chỉ số $2$, và có đúng một trường con bậc hai $E = \mathbb{Q}(\sqrt d)$ với $d \neq 1$ không có nhân tử bình phương. Một số nguyên tố $\ell \neq p$ không phân nhánh trong $\mathbb{Q}(\zeta_p)$, nên nó không phân nhánh trong $E$. Theo @thm:ramk-discriminant, chỉ $p$ chia hết $d_E$. Vậy $d_E$ lẻ, và $d_E = d \equiv 1 \pmod 4$. Ước nguyên tố duy nhất của $d$ là $p$, nên $d = p$ hoặc $d = -p$. Đúng một trong hai số này bằng $1$ modulo $4$, và đó là $p^*$.
2. Nhóm $(\mathbb{Z}/8\mathbb{Z})^\times$ là tích của hai nhóm cấp $2$, nên nó có ba nhóm con chỉ số $2$. Chỉ $2$ có thể phân nhánh trong các trường con. Vậy $d$ không có ước nguyên tố lẻ, và $d$ là $-1$, $2$ hoặc $-2$. Vì có ba trường con, cả ba số đều xuất hiện. Các trường con là $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt2)$ và $\mathbb{Q}(\sqrt{-2})$.
:::

::: solution exr:cyfd-two-forms
1. Ta có $\operatorname{N}(x - y\omega) = x^2 + xy + y^2$. Modulo $3$, đây là $(x - y)^2$, nên nó là $0$ hoặc $1$. Vậy một số nguyên tố có dạng này là $3$ hoặc bằng $1$ modulo $3$. Ngược lại, $3 = 1 + 1 + 1$. Nếu $p \equiv 1 \pmod 3$ thì $p$ phân rã hoàn toàn trong $\mathbb{Q}(\omega)$, và một nguyên tố trên $p$ có chuẩn $p$. Nó là iđêan chính theo @prop:cyfd-euclidean. Phần tử sinh $x - y\omega$ của nó có chuẩn $p$.
2. Nếu $p = x^2 + 3y^2$ thì $p \equiv x^2 \pmod 3$. Vậy $p = 3$ hoặc $p \equiv 1 \pmod 3$. Ngược lại, $3 = 0^2 + 3 \cdot 1^2$. Với $p \equiv 1 \pmod 3$, cho $\alpha = a + b\omega$ có chuẩn $p$. Khi đó $\omega\alpha = -b + (a - b)\omega$ và $\omega^2\alpha = (b - a) - a\omega$. Các hệ số của $\omega$ là $b$, $a - b$ và $-a$. Tổng của chúng là $0$, nên chúng không cùng lẻ. Do đó một trong ba số là $c + 2e\omega = (c - e) + e\sqrt{-3}$ với các số nguyên $c$ và $e$. Chuẩn của nó là $p = (c - e)^2 + 3e^2$.
:::

::: solution exr:cyfd-infinitely-many
1. Với $n = 2k$, công thức cho $\lvert B_n \rvert = \frac{2 \cdot n!}{(2\pi)^n}\zeta(n) \geq \frac{2 \cdot n!}{(2\pi)^n}$, trong đó $\zeta$ là hàm zeta. Vậy $\left\lvert\frac{B_n}{n}\right\rvert \geq \frac{2(n-1)!}{(2\pi)^n}$, và số này tiến tới vô cực, vì giai thừa tăng nhanh hơn mọi lũy thừa.
2. Cho $M = 2(p_1 - 1)\cdots(p_s - 1)$. Theo phần 1, có một bội $n$ của $M$ với $\left\lvert\frac{B_n}{n}\right\rvert > 1$. Tử số của $\frac{B_n}{n}$ ở dạng tối giản khác $\pm1$ và khác $0$. Vậy nó có một ước nguyên tố $p$. Nếu $p - 1$ chia hết $n$ thì $p$ chia hết mẫu số của $B_n$ theo định lý von Staudt và Clausen, và nó không thể chia hết tử số của $\frac{B_n}{n}$. Vậy $p - 1 \nmid n$. Điều này loại $p_1, \dots, p_s$, và cả $2$ và $3$, vì $n$ chẵn. Cho $m$ là phần dư của $n$ modulo $p - 1$. Nó chẵn và khác $0$, nên $2 \leq m \leq p - 3$. Theo đồng dư Kummer, $\frac{B_m}{m} \equiv \frac{B_n}{n} \equiv 0 \pmod p$. Vậy $p$ chia hết tử số của $B_m$, và $p$ không chính quy theo tiêu chuẩn. Nó không có trong danh sách. Vậy không danh sách hữu hạn nào chứa mọi số nguyên tố không chính quy.
:::

::: solution exr:cyfd-class-number-one
1. Cho $L = \mathbb{Q}(\zeta_n)$ và $K = \mathbb{Q}(\sqrt{-23}) \subseteq \mathbb{Q}(\zeta_{23}) \subseteq L$. Cho $\mathfrak{p}$ là một nguyên tố của $K$ trên $2$. Giả sử $\mathfrak{p}\mathcal{O}_L = (\alpha)$. Mỗi $\sigma \in \operatorname{Gal}(L/K)$ đưa $\mathfrak{p}\mathcal{O}_L$ tới chính nó. Vậy $\beta = \prod_\sigma\sigma(\alpha)$ nằm trong $\mathcal{O}_K$, và $\beta\mathcal{O}_L = \mathfrak{p}^h\mathcal{O}_L$ với $h = [L : K] = \varphi(n)/2$. Theo @lem:idfn-extension, $\mathfrak{p}^h = (\beta)$. Vậy $3$ chia hết $h$, trái với $3 \nmid \varphi(n)$. Iđêan $\mathfrak{p}\mathcal{O}_L$ không phải iđêan chính.
2. Ta có $-47 \equiv 1 \pmod 8$, nên $(2) = \mathfrak{p}\mathfrak{p}'$ trong $K = \mathbb{Q}(\sqrt{-47})$. Phương trình $a^2 + 47b^2 = 8$ vô nghiệm, nên $\mathfrak{p}$ không phải iđêan chính. Số $\frac{9 + \sqrt{-47}}{2}$ có chuẩn $\frac{81 + 47}{4} = 32$ và không chia hết cho $2$. Vậy nó sinh ra $\mathfrak{p}^5$ hoặc $\mathfrak{p}'^5$, và lớp của $\mathfrak{p}$ có cấp $5$. Bậc của $\mathbb{Q}(\zeta_{47})$ trên $K$ là $23$, và $5 \nmid 23$. Như trong phần 1, $\mathfrak{p}\mathcal{O}_L$ không phải iđêan chính.
3. Trong $K = \mathbb{Q}(\sqrt{-31})$, các nguyên tố trên $2$ có lớp cấp $3$, vì $a^2 + 31b^2 = 8$ vô nghiệm và $\frac{1 + \sqrt{-31}}{2}$ có chuẩn $8$. Nhưng bậc của $\mathbb{Q}(\zeta_{31})$ trên $K$ là $15$, một bội của $3$. Vậy lập luận với chuẩn không cho mâu thuẫn nào. Theo định lý của Masley và Montgomery, vành này không có tính phân tích duy nhất, nhưng điều đó cần một chứng minh khác.
4. Phần này là một bài đọc. Hãy tìm một cận dưới cho số lớp, hoặc cho một nhân tử của nó, tăng theo $n$, và cách xử lý danh sách hữu hạn còn lại. Công thức số lớp của Chương 10 là kiến thức nền.
:::

::: solution exr:cyfd-compute-irregular
Dùng @alg:cyfd-irregular cho $167$ số nguyên tố lẻ dưới $1000$. Có $64$ số nguyên tố không chính quy.

| Khoảng | Các số nguyên tố không chính quy |
|---|---|
| từ $0$ tới $250$ | $37$, $59$, $67$, $101$, $103$, $131$, $149$, $157$, $233$ |
| từ $250$ tới $500$ | $257$, $263$, $271$, $283$, $293$, $307$, $311$, $347$, $353$, $379$, $389$, $401$, $409$, $421$, $433$, $461$, $463$, $467$, $491$ |
| từ $500$ tới $750$ | $523$, $541$, $547$, $557$, $577$, $587$, $593$, $607$, $613$, $617$, $619$, $631$, $647$, $653$, $659$, $673$, $677$, $683$, $691$, $727$ |
| từ $750$ tới $1000$ | $751$, $757$, $761$, $773$, $797$, $809$, $811$, $821$, $827$, $839$, $877$, $881$, $887$, $929$, $953$, $971$ |

Các số nguyên tố có ba chỉ số là $491$ với $292, 336, 338$, rồi $617$ với $20, 174, 338$, và $647$ với $236, 242, 554$. Có hai chỉ số là mười một số nguyên tố $157$, $353$, $379$, $467$, $547$, $587$, $631$, $673$, $691$, $809$ và $929$. Chẳng hạn $691$ có $12$ và $200$. Trong $166$ số nguyên tố từ $5$ trở đi, $102$, $50$, $11$ và $3$ số có $0$, $1$, $2$ và $3$ chỉ số. Các tỉ lệ là $0.614$, $0.301$, $0.066$ và $0.018$. Phân phối Poisson có $0.607$, $0.303$, $0.076$ và $0.013$.
:::

::: solution exr:cyfd-lean
Khẳng định `cube` là một phép kiểm tra chín lớp: trong $\mathbb{Z}/9\mathbb{Z}$, hoặc $3a = 0$ hoặc $a^3 = \pm 1$. Trong `key`, nếu $3a$, $3b$ hoặc $3c$ là $0$ thì $3abc = 0$. Nếu không, $a^3 + b^3 = c^3$ là một hệ thức $\pm 1 \pm 1 = \pm 1$, và nó sai modulo $9$. Vậy $9 \mid 3xyz$, và $3 \mid xyz$.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

theorem first_case_three (x y z : ℤ) (h : ¬ (3 : ℤ) ∣ x * y * z) :
    x ^ 3 + y ^ 3 ≠ z ^ 3 := by
  intro e
  have cube : ∀ a : ZMod 9, 3 * a = 0 ∨ a ^ 3 = 1 ∨ a ^ 3 = -1 := by
    decide
  have key : ∀ a b c : ZMod 9, a ^ 3 + b ^ 3 = c ^ 3 →
      3 * (a * b * c) = 0 := by
    intro a b c e
    rcases cube a with ha | ha | ha
    · linear_combination (b * c) * ha
    all_goals rcases cube b with hb | hb | hb
    any_goals linear_combination (a * c) * hb
    all_goals rcases cube c with hc | hc | hc
    any_goals linear_combination (a * b) * hc
    all_goals
      rw [ha, hb, hc] at e
      exact absurd e (by decide)
  have e9 : (x : ZMod 9) ^ 3 + (y : ZMod 9) ^ 3 = (z : ZMod 9) ^ 3 := by
    exact_mod_cast congrArg (Int.cast : ℤ → ZMod 9) e
  have h9 : ((3 * (x * y * z) : ℤ) : ZMod 9) = 0 := by
    push_cast
    exact key x y z e9
  have d : (9 : ℤ) ∣ 3 * (x * y * z) :=
    (ZMod.intCast_zmod_eq_zero_iff_dvd _ 9).mp h9
  omega
```
:::
