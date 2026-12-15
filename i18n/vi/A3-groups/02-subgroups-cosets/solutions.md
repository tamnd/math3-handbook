---
title: Lời giải
source: content/A3-groups/02-subgroups-cosets/solutions.md
source_hash: "3b453f5b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cos-subgroups
1. Không. Tập này chứa $s$ và $rs$, nhưng không chứa tích của chúng $s \cdot rs = srs = r^{-1} = r^3$.
2. $\{0, 3, 6, 9\}$ là một nhóm con: nó hữu hạn và đóng với phép cộng modulo 12, nên ta áp dụng được @prop:cos-finite-subgroup. $\{0, 3, 6\}$ thì không, vì nó thiếu $3 + 6 = 9$.
3. Có. Tích của các ma trận có phần tử phía trên là $a$ và $b$ là ma trận có phần tử phía trên là $a + b$, phần tử đơn vị có $a = 0$, và nghịch đảo của ma trận có phần tử $a$ là ma trận có phần tử $-a$.
:::

::: answer chk:cos-cyclic
1. $\langle 6 \rangle = \{0, 6, 12, 3, 9\}$ và $\langle 9 \rangle = \{0, 9, 3, 12, 6\}$. Chúng là cùng một nhóm con cấp 5, vì $\gcd(6, 15) = \gcd(9, 15) = 3$.
2. $1$, $3$, $5$ và $7$, tức là các thặng dư nguyên tố cùng nhau với 8 (@cor:cos-generators).
3. Có. Các lũy thừa của $2$ modulo 9 là $2, 4, 8, 7, 5, 1$, nên $2$ có cấp 6 và sinh ra $U(9)$.
:::

::: answer chk:cos-cayley-graphs
1. Các mũi tên ứng với $2$ tạo thành hai tam giác $0 \to 2 \to 4 \to 0$ và $1 \to 3 \to 5 \to 1$. Các đoạn thẳng ứng với $3$ nối $0$ với $3$, $2$ với $5$ và $4$ với $1$. Đồ thị là một hình lăng trụ, và nó liên thông, vì $\{2, 3\}$ sinh ra $\mathbb{Z}/6$: $3 - 2 = 1$.
2. Đường đi qua $r$, $r^2$, $r^2 s$ và kết thúc tại $r^2 s r = r^2 r^{-1} s = rs$.
3. $ij = k$, $ji = -k$ và $(ij)^2 = k^2 = -1$.
:::

::: answer chk:cos-cosets
1. Các lớp kề là $\{a, a + 6\}$ với $a = 0, 1, \dots, 5$. Có 6 lớp kề, nên chỉ số là 6.
2. $r\langle s \rangle = \{r, rs\}$ và $\langle s \rangle r = \{r, sr\} = \{r, r^3 s\}$. Chúng khác nhau.
3. Không. Một lớp kề chứa $1$ là $1 + \langle 3 \rangle = \{1, 4\}$.
:::

::: answer chk:cos-lagrange
1. Không có phần tử cấp 8, vì 8 không chia hết 20. Định lý Lagrange không loại trừ một nhóm con cấp 10, và $\mathbb{Z}/20$ có một nhóm con như vậy, $\langle 2 \rangle$.
2. $\varphi(15) = 8$, nên $7^8 \equiv 1$ và $7^{100} = (7^8)^{12} \cdot 7^4 \equiv 7^4$. Vì $7^2 = 49 \equiv 4$ và $4^2 = 16 \equiv 1$, đáp số là $1$.
3. Cấp là ước của 35, nên nó là 1, 5, 7 hoặc 35. Các điều kiện loại trừ 1, 5 và 7, nên $g$ có cấp 35 và nhóm là nhóm cyclic.
:::

::: answer chk:cos-converse
1. Phép đồng nhất và các phép quay một góc 120 và 240 độ quanh trục đi qua đỉnh 4 và tâm của mặt đối diện. Chúng cho $e$, $(1\ 2\ 3)$ và $(1\ 3\ 2)$, tùy theo chiều quay.
2. Có: $\{e\}$, $\langle s \rangle$, $\langle r \rangle$ và $D_4$ có cấp lần lượt là 1, 2, 4 và 8.
3. $6$, $5$ và $30$, và $30 = 6 \cdot 5$ đúng như quy tắc tháp khẳng định.
:::

::: answer chk:cos-lattice
1. Các nhóm con của $\mathbb{Z}/8$ tạo thành một xích $\{0\} < \langle 4 \rangle < \langle 2 \rangle < \mathbb{Z}/8$. Dàn của $V_4$ có $\{e\}$ ở dưới cùng, ba nhóm con $\{e, a\}$, $\{e, b\}$, $\{e, c\}$ ở giữa và $V_4$ ở trên cùng.
2. $s \cdot r^2 s = s r^2 s = r^{-2} = r^2$, nên cận trên đúng của $\langle s \rangle$ và $\langle r^2 s \rangle$ là $\{e, r^2, s, r^2 s\}$. Vì $s \cdot rs = r^3$, cận trên đúng của $\langle s \rangle$ và $\langle rs \rangle$ chứa $r^3$ và $s$, nên nó là toàn bộ $D_4$.
3. $|H| = 3$, $|K| = 2$ và $H \cap K = \{0\}$, nên $|H + K| = 6$. Thật vậy, $H + K = \{0, 4, 8, 6, 10, 2\} = \langle 2 \rangle$.
:::

::: answer chk:cos-subspaces
1. Có năm nhóm con: $\{0\}$, ba đường thẳng sinh bởi $(1, 0)$, $(0, 1)$ và $(1, 1)$, và toàn bộ nhóm. Tất cả chúng đều là không gian con, giống như mọi nhóm con trên $\mathbb{Z}/p$.
2. Nó có $3^2 = 9$ phần tử và $27/9 = 3$ lớp kề.
3. $\mathbb{Q}$ là một nhóm con của $(\mathbb{R}, +)$. Nó không phải là không gian con trên $\mathbb{R}$, vì $\sqrt 2 \cdot 1$ không phải là số hữu tỉ.
:::

## Bài tập

::: solution exr:cos-subgroups-z8
Theo @thm:cos-cyclic-subgroups, mỗi ước cho đúng một nhóm con. Trong $\mathbb{Z}/8$: $\{0\}$, $\langle 4 \rangle = \{0, 4\}$, $\langle 2 \rangle = \{0, 2, 4, 6\}$ và $\langle 1 \rangle$, một xích gồm bốn nhóm con. Trong $\mathbb{Z}/10$: $\{0\}$, $\langle 5 \rangle = \{0, 5\}$, $\langle 2 \rangle = \{0, 2, 4, 6, 8\}$ và $\langle 1 \rangle$. Dàn của nó có dạng hình thoi: $\langle 5 \rangle$ và $\langle 2 \rangle$ nằm cạnh nhau giữa $\{0\}$ và $\mathbb{Z}/10$, giống như các ước 2 và 5 nằm giữa 1 và 10.
:::

::: solution exr:cos-cosets-4z
1. $4\mathbb{Z}$, $1 + 4\mathbb{Z}$, $2 + 4\mathbb{Z}$ và $3 + 4\mathbb{Z}$, tức là các lớp thặng dư modulo 4. Chỉ số là 4.
2. $\{0, 4, 8\}$, $\{1, 5, 9\}$, $\{2, 6, 10\}$ và $\{3, 7, 11\}$. Mỗi lớp kề có 3 phần tử, giống như $\langle 4 \rangle$.
:::

::: solution exr:cos-orders-u12
$1$ có cấp 1. Vì $5^2 = 25$, $7^2 = 49$ và $11^2 = 121$ đều bằng $1$ modulo 12, ba phần tử còn lại có cấp 2. Không có phần tử nào có cấp 4, nên $U(12)$ không phải là nhóm cyclic. Các tích là $5 \cdot 7 = 35 \equiv 11$, $5 \cdot 11 = 55 \equiv 7$ và $7 \cdot 11 = 77 \equiv 5$. Vậy tích của hai phần tử bất kỳ trong $5$, $7$, $11$ là phần tử thứ ba, và đây là bảng của $V_4$ (@def:grp-klein-four) với $a = 5$, $b = 7$, $c = 11$.
:::

::: solution exr:cos-which-subgroups
1. Có, đó là $\langle 4 \rangle$.
2. Có. Tập này hữu hạn, và tích của hai phần tử bất kỳ của nó nằm trong nó: $(1\ 2)(3\ 4)$ là tích của $(1\ 2)$ và $(3\ 4)$, và tích của $(1\ 2)(3\ 4)$ với $(1\ 2)$ cho $(3\ 4)$. Vậy ta áp dụng được @prop:cos-finite-subgroup.
3. Không. $(1\ 2)(1\ 3) = (1\ 3\ 2)$ không nằm trong tập này.
4. Có. Tích của hai ma trận như vậy là ma trận đường chéo với các phần tử dương, và nghịch đảo của $\mathrm{diag}(a, b)$ là $\mathrm{diag}(1/a, 1/b)$.
5. Không. $2 \cdot 2 = 4$ có môđun 4, và tập này không chứa $1$.
:::

::: solution exr:cos-cyclic-order
1. $\langle 8 \rangle = \{0, 8, 4\}$ có cấp $12/\gcd(12, 8) = 3$.
2. Cấp của $(1\ 2\ 3)(4\ 5)$ là bội chung nhỏ nhất của 3 và 2, tức là 6.
3. Các lũy thừa của 3 modulo 7 là $3, 2, 6, 4, 5, 1$, nên $\langle 3 \rangle = U(7)$ có cấp 6, và $U(7)$ là nhóm cyclic.
4. $r$ có cấp 6, nên $r^2$ có cấp $6/\gcd(6, 2) = 3$ theo @prop:grp-order-of-power: $\langle r^2 \rangle = \{e, r^2, r^4\}$.
:::

::: solution exr:cos-subgroups-z24
Các ước của 24 là 1, 2, 3, 4, 6, 8, 12 và 24. Nhóm con cấp $d$ là $\langle 24/d \rangle$:

| Cấp | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Phần tử sinh | $0$ | $12$ | $8$ | $6$ | $4$ | $3$ | $2$ | $1$ |

Với các ước $a$ và $b$ của 24, $\langle b \rangle \subseteq \langle a \rangle$ khi và chỉ khi $a \mid b$. Vậy $\langle 8 \rangle$ nằm trong $\langle 1 \rangle$, $\langle 2 \rangle$, $\langle 4 \rangle$ và $\langle 8 \rangle$. Các nhóm con nằm trong $\langle 4 \rangle$ là $\langle 4 \rangle$, $\langle 8 \rangle$, $\langle 12 \rangle$ và $\{0\}$.
:::

::: solution exr:cos-union
Nếu $H \subseteq K$ thì $H \cup K = K$ là một nhóm con, và tương tự khi $K \subseteq H$. Giả sử cả hai điều này đều không xảy ra, và lấy $h \in H \setminus K$ và $k \in K \setminus H$. Nếu $hk \in H$ thì $k = h^{-1}(hk) \in H$, điều này sai. Nếu $hk \in K$ thì $h = (hk)k^{-1} \in K$, điều này sai. Vậy $hk \notin H \cup K$, và $H \cup K$ không đóng với phép nhân.
:::

::: solution exr:cos-cayley-z2-z4
1. Các mũi tên ứng với $(0, 1)$ tạo thành hai hình vuông, $(0, 0) \to (0, 1) \to (0, 2) \to (0, 3) \to (0, 0)$ và hình vuông tương tự với tọa độ thứ nhất bằng 1. Các đoạn thẳng ứng với $(1, 0)$ nối $(0, b)$ với $(1, b)$. Đồ thị là một hình lăng trụ đáy vuông, được vẽ giống như một hình lập phương.
2. $(0, 0)$ có cấp 1. $(1, 0)$, $(0, 2)$ và $(1, 2)$ có cấp 2. Bốn phần tử $(a, b)$ với $b$ lẻ có cấp 4. Không có phần tử nào có cấp 8, nên $G$ không phải là nhóm cyclic. $G$ là nhóm abel còn $D_4$ thì không, nên $G \not\cong D_4$. Số phần tử cấp 2 cũng khác nhau: ở đây là 3, còn trong $D_4$ là 5.
:::

::: solution exr:cos-product-formula-s3
1. $H \cap K = \{e\}$, nên $|HK| = 2 \cdot 3/1 = 6$ và $HK = S_3$. Các tích là $e$, $(1\ 2\ 3)$, $(1\ 3\ 2)$, $(1\ 2)$, $(1\ 2)(1\ 2\ 3) = (2\ 3)$ và $(1\ 2)(1\ 3\ 2) = (1\ 3)$.
2. $HK = \{e, rs, s, s \cdot rs\} = \{e, s, rs, r^3\}$, vì $srs = r^{-1}$. $KH = \{e, s, rs, rs \cdot s\} = \{e, s, rs, r\}$. Chúng khác nhau. Không tập nào là nhóm con: $r^3 \cdot r^3 = r^2$ không nằm trong $HK$, và $r \cdot r = r^2$ không nằm trong $KH$. Cả hai tập đều có $2 \cdot 2/1 = 4$ phần tử, đúng như công thức tích khẳng định.
:::

::: solution exr:cos-cosets-d4-right
$Hg = \{g, sg\}$. Với $sr^k = r^{-k} s$, các lớp kề phải là $H = \{e, s\}$, $Hr = \{r, r^3 s\}$, $Hr^2 = \{r^2, r^2 s\}$ và $Hr^3 = \{r^3, rs\}$. Các lớp kề trái là $\{e, s\}$, $\{r, rs\}$, $\{r^2, r^2 s\}$ và $\{r^3, r^3 s\}$. Vậy $H$ và $Hr^2 = r^2 H$ vừa là lớp kề trái vừa là lớp kề phải, còn hai lớp kề phải kia không phải là lớp kề trái.
:::

::: solution exr:cos-subgroups-s4
Hãy dựng bảng bằng `cayley.Closure` từ các phần tử sinh, như trong tệp kiểm thử của gói, và gọi `subgroups.All`. Số nhóm con theo từng cấp là:

| Cấp | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số nhóm con | 1 | 9 | 4 | 7 | 4 | 3 | 1 | 1 |

1. Có 30 nhóm con. 9 nhóm con cấp 2 được sinh bởi 6 chuyển vị và 3 tích của hai chuyển vị rời nhau. 4 nhóm con cấp 3 được sinh bởi các chu trình độ dài 3, mỗi nhóm con chứa hai chu trình như vậy.
2. Mọi ước của 24 đều xuất hiện. 4 nhóm con cấp 6 giữ cố định một trong bốn điểm. 3 nhóm con cấp 8 là các bản sao của $D_4$, mỗi bản sao ứng với một cách đặt 1, 2, 3, 4 vào các đỉnh của một hình vuông. Nhóm con cấp 12 là $A_4$.
3. Ba trong bảy nhóm con là nhóm cyclic, được sinh bởi sáu chu trình độ dài 4, mỗi nhóm con chứa hai chu trình như vậy. Bốn nhóm con còn lại không phải là nhóm cyclic: nhóm con trong câu hỏi, và ba nhóm con có dạng $\{e, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$.
:::

::: solution exr:cos-finite-order-test
1. Cho $h \in H$ có cấp $n$. Khi đó $e = h^n \in H$, và $h^{-1} = h^{n-1} \in H$, ở đây $h^0 = e$. Vậy $H$ chứa $e$ và các nghịch đảo, và nó là một nhóm con theo @prop:cos-subgroup-test.
2. $H = \{1, 2, 3, \dots\}$ đóng với phép cộng nhưng không phải là nhóm con. Mọi phần tử của nó đều có cấp vô hạn.
:::

::: solution exr:cos-finitely-many-subgroups
Trước hết giả sử $g$ có cấp vô hạn. Các nhóm con $\langle g^k \rangle$ với $k = 1, 2, 3, \dots$ đôi một khác nhau. Thật vậy, nếu $0 < k < m$ và $g^k \in \langle g^m \rangle$ thì $g^k = g^{mj}$ với một số nguyên $j$ nào đó, và $k - mj \neq 0$, vì $m$ không chia hết $k$. Khi đó $g$ sẽ có cấp hữu hạn. Vậy nhóm có vô hạn nhóm con. Tiếp theo giả sử mọi phần tử đều có cấp hữu hạn. Khi đó $G$ là hợp của các tập hữu hạn $\langle g \rangle$. Nếu chỉ có hữu hạn tập như vậy thì $G$ hữu hạn. Trong cả hai trường hợp, một nhóm chỉ có hữu hạn nhóm con là nhóm hữu hạn.
:::

::: solution exr:cos-a4-second-proof
1. $A_4$ chứa $e$, ba phần tử $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$, $(1\ 4)(2\ 3)$ cấp 2, và tám chu trình độ dài 3 có cấp 3. Không có phần tử nào có cấp 6.
2. Theo @exr:grp-cayley-1854, $H \cong \mathbb{Z}/6$ hoặc $H \cong S_3$. Trường hợp thứ nhất cần một phần tử cấp 6, nên $H \cong S_3$, và nhóm này có ba phần tử cấp 2.
3. Các phần tử cấp 2 duy nhất trong $A_4$ là ba tích của hai chuyển vị, nên cả ba đều nằm trong $H$. Cùng với $e$, chúng tạo thành một nhóm con $V$ cấp 4: tích của hai phần tử bất kỳ trong chúng là phần tử thứ ba. Khi đó $V \le H$, và định lý Lagrange cho $4 \mid 6$, điều này sai.
:::

::: solution exr:cos-even-order
Ghép cặp mỗi $g$ với $g^{-1}$. Mỗi cặp $\{g, g^{-1}\}$ với $g \ne g^{-1}$ có hai phần tử, nên số phần tử thỏa mãn $g = g^{-1}$ có cùng tính chẵn lẻ với $|G|$, tức là số chẵn. Các phần tử này là $e$ và các phần tử cấp 2. Vì $e$ là một trong số đó, còn có ít nhất một phần tử nữa, và phần tử đó có cấp 2.
:::

::: solution exr:cos-wilson
1. Nếu $x^2 \equiv 1 \pmod p$ thì $p \mid (x - 1)(x + 1)$. Vì $p$ là số nguyên tố, nó chia hết $x - 1$ hoặc $x + 1$ (@thm:euclid-lemma), nên $x \equiv 1$ hoặc $x \equiv -1 \equiv p - 1$.
2. $(p - 1)!$ là tích của mọi phần tử của $U(p)$. Mỗi phần tử khác $1$ và $p - 1$ được ghép cặp với nghịch đảo của nó, là một phần tử khác nó, và mỗi cặp có tích bằng $1$. Vậy $(p - 1)! \equiv 1 \cdot (p - 1) \equiv -1 \pmod p$. Với $p = 2$, cả hai vế đều bằng $1$.
:::

::: solution exr:cos-q8-cosets
1. Các nhóm con là $\{1\}$, $\{1, -1\}$, $\langle i \rangle$, $\langle j \rangle$, $\langle k \rangle$ và $Q_8$ (@fig:cos-q8-lattice). Với $\{1\}$ và $Q_8$, khẳng định là hiển nhiên. Phần tử $-1$ giao hoán với mọi phần tử, nên $g\{1, -1\} = \{g, -g\} = \{1, -1\}g$. Ba nhóm con còn lại có chỉ số 2. Với một nhóm con $H$ như vậy và $g \in H$, ta có $gH = H = Hg$. Với $g \notin H$, hai lớp kề trái là $H$ và $gH$, nên $gH$ là phần bù của $H$, và tương tự $Hg$ là phần bù của $H$.
2. Với $\langle s \rangle$ trong $D_4$, $r\langle s \rangle = \{r, rs\}$ nhưng $\langle s \rangle r = \{r, r^3 s\}$.
:::

::: solution exr:cos-finite-field-cyclic
1. Cho $g$ có cấp $d$. Cả $d$ phần tử của $\langle g \rangle$ đều thỏa mãn $x^d = 1$. Đa thức $x^d - 1$ có nhiều nhất $d$ nghiệm, nên các nghiệm của nó chính là các phần tử của $\langle g \rangle$. Mọi phần tử cấp $d$ đều là nghiệm, nên nó nằm trong $\langle g \rangle$. Một nhóm cyclic cấp $d$ có $\varphi(d)$ phần tử cấp $d$ (@cor:cos-generators). Vậy $\psi(d)$ bằng $0$ hoặc $\varphi(d)$.
2. Theo định lý Lagrange, mỗi phần tử có một cấp $d$ là ước của $n$. Vậy tổng của $\psi(d)$ trên các ước $d$ của $n$ bằng $n$. Theo @prop:cos-phi-sum, tổng của $\varphi(d)$ cũng bằng $n$. Vì $\psi(d) \le \varphi(d)$ với mỗi $d$, đẳng thức xảy ra với mỗi $d$. Nói riêng $\psi(n) = \varphi(n) \geq 1$, nên $G$ có một phần tử cấp $n$.
3. Các lũy thừa của 2 modulo 11 là $2, 4, 8, 5, 10, 9, 7, 3, 6, 1$, và modulo 13 chúng là $2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7, 1$. Vậy $2$ sinh ra cả hai nhóm.
:::

::: solution exr:cos-lagrange-original
Viết $\sigma f$ để chỉ hàm $f(x_{\sigma(1)}, \dots, x_{\sigma(n)})$. Đặt $x_{\sigma(i)}$ vào chỗ của $x_i$, rồi đặt $x_{\tau(j)}$ vào chỗ của $x_j$, thì $x_{\tau(\sigma(i))}$ được đặt vào chỗ của $x_i$, nên $\tau(\sigma f) = (\tau\sigma) f$.

1. $e f = f$. Nếu $\sigma f = f$ và $\tau f = f$ thì $(\tau\sigma) f = \tau(\sigma f) = \tau f = f$, và $\sigma^{-1} f = \sigma^{-1}(\sigma f) = e f = f$.
2. $\sigma f = \tau f$ khi và chỉ khi $(\tau^{-1}\sigma) f = f$, tức là khi $\tau^{-1}\sigma \in H$, hay $\sigma H = \tau H$. Vậy các hàm phân biệt tương ứng với các lớp kề trái của $H$, và có $[S_n : H] = n!/|H|$ hàm như vậy.
3. Các hàm là $x_1 x_2 + x_3 x_4$, $x_1 x_3 + x_2 x_4$ và $x_1 x_4 + x_2 x_3$, mỗi hàm ứng với một cách chia $\{1, 2, 3, 4\}$ thành hai cặp. $H$ gồm các hoán vị giữ nguyên cách chia $\{1, 2\}$, $\{3, 4\}$: $e$, $(1\ 2)$, $(3\ 4)$, $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$, $(1\ 4)(2\ 3)$, $(1\ 3\ 2\ 4)$ và $(1\ 4\ 2\ 3)$. Khi đó $24/8 = 3$.
:::
