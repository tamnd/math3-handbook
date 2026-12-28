---
title: "Các nhóm con khi n = 2"
source: content/A15-finite-group-theory/08-projective-special-linear/07-pslq-subgroups.md
source_hash: "23bf7a8f"
translator: agent
reviewed_by: ""
---

Số điểm bất động trên đường thẳng xạ ảnh chia các phần tử của $\mathrm{PSL}_2(q)$ thành ba loại. Nhận xét đơn giản này cho ta một bức tranh về cả nhóm.

::: theorem thm:pslq-partition (Ba loại nhóm con) {lean="none: không có trong Mathlib"}
Cho $G = \mathrm{PSL}_2(q)$, cho $q$ là một lũy thừa của số nguyên tố $p$, và cho $d = \gcd(2, q - 1)$. Xét các nhóm con sau:

1. $q + 1$ $p$-nhóm con Sylow $U_x$ ứng với các điểm $x \in X$. Chúng đẳng cấu với nhóm cộng của $\mathbb{F}_q$. Các phần tử khác 1 của $U_x$ giữ cố định $x$ và không giữ cố định điểm nào khác.
2. $q(q + 1)/2$ nhóm con ổn định $G_{x,y}$ của hai điểm. Chúng là nhóm cyclic cấp $(q - 1)/d$. Các phần tử khác 1 của chúng giữ cố định $x$, $y$ và không giữ cố định điểm nào khác.
3. $q(q - 1)/2$ nhóm cyclic cấp $(q + 1)/d$. Các phần tử khác 1 của chúng không có điểm bất động.

Mỗi phần tử khác 1 của $G$ nằm trong đúng một trong các nhóm con này.
:::

Với $q = 2$ và $q = 3$, các nhóm trong mục 2 của danh sách đều tầm thường, và số lượng của chúng là số các cặp $\{x, y\}$.

::: proof
*Kế hoạch chứng minh.* Một phần tử có điểm bất động có thể được chuyển sao cho điểm ấy là $\infty$, và ở đó ta biết nhóm con ổn định. Một ma trận không có giá trị riêng trong $\mathbb{F}_q$ sinh ra một trường có $q^2$ phần tử, và trường này cho ta nhóm cyclic.

Cho $1 \ne g \in G$ là ảnh của $M \in \mathrm{SL}_2(q)$. Các điểm bất động của $g$ là các đường thẳng sinh bởi các vectơ riêng của $M$. Vì $M$ không phải là ma trận vô hướng, có nhiều nhất hai đường thẳng như thế.

*Một điểm bất động.* Vì $G$ bắc cầu, ta có thể giả sử điểm đó là $\infty$. Theo @eq:pslq-stabilizers, $g(x) = sx + b$. Nếu $s \ne 1$, thì $b/(1 - s)$ là điểm bất động thứ hai. Vậy $g(x) = x + b$ với $b \ne 0$. Ngược lại, các ánh xạ này chỉ giữ cố định $\infty$. Cùng với 1, chúng tạo thành nhóm $U_\infty$ cấp $q$. Nhóm này là ảnh của nhóm $A_\infty$ trong @eq:pslq-root-group. Nó là một $p$-nhóm con Sylow, vì $q$ là lũy thừa lớn nhất của $p$ chia hết $|G| = q(q^2 - 1)/d$. Với các điểm khác, lấy các nhóm con liên hợp.

*Hai điểm bất động.* Vì $G$ là 2-bắc cầu, ta có thể giả sử chúng là $0$ và $\infty$. Nhóm con ổn định $G_{0,\infty}$ gồm các ánh xạ $x \mapsto sx$ với $s \in S$, và nó là nhóm cyclic cấp $(q - 1)/d$. Với $s \ne 1$, không có điểm bất động thứ ba.

*Không có điểm bất động.* Đa thức đặc trưng $m$ của $M$ không có nghiệm trong $\mathbb{F}_q$, và nó có bậc 2. Vậy nó bất khả quy, và $K = \{a + bM : a, b \in \mathbb{F}_q\} \cong \mathbb{F}_q[x]/(m)$ là một trường có $q^2$ phần tử nằm trong vành các ma trận $2 \times 2$. Ta khẳng định $\det k = k^{q+1}$ với mỗi $k \in K$. Nếu $k$ là ma trận vô hướng $a$, thì $\det k = a^2 = a^{q+1}$. Nếu không, thì với mỗi $\lambda \in \mathbb{F}_q$, phần tử $k - \lambda \ne 0$ có nghịch đảo trong $K$. Vậy $k$ không có giá trị riêng trong $\mathbb{F}_q$, và đa thức đặc trưng của nó bất khả quy. Đa thức này có nghiệm $k$ trong $K$. Ánh xạ $y \mapsto y^q$ là một tự đẳng cấu của $K$ giữ cố định các phần tử của $\mathbb{F}_q$, nên $k^q$ cũng là một nghiệm. Nó khác $k$, vì $q$ nghiệm của $y^q - y$ là các ma trận vô hướng. Định thức là tích của hai nghiệm.

Vậy $K \cap \mathrm{SL}_2(q) = \{k \in K : k^{q+1} = 1\}$. Đây là một nhóm con của nhóm cyclic $K^\times$ cấp $q^2 - 1$, và nó có $q + 1$ phần tử. Nó chứa $d$ ma trận vô hướng $\lambda$ với $\lambda^2 = 1$. Ảnh $C_K$ của nó trong $G$ là nhóm cyclic cấp $(q + 1)/d$, và $g \in C_K$. Nếu $k \in K$ không phải là ma trận vô hướng, thì ta đã thấy rằng nó không có giá trị riêng trong $\mathbb{F}_q$, nên ảnh của nó không có điểm bất động. Trong trường hợp này ta cũng có $K = \{a + bk\}$, nên ảnh của $k$ xác định $K$. Do đó mỗi phần tử không có điểm bất động nằm trong đúng một nhóm $C_K$.

*Số các nhóm* $C_K$. Nó bằng số phần tử không có điểm bất động chia cho $(q + 1)/d - 1$. Số chia này khác 0, vì $q + 1 > d$. Số phần tử không có điểm bất động là
$$
\frac{q(q^2 - 1)}{d} - 1 - (q + 1)(q - 1) - \frac{q(q + 1)}{2}\Bigl(\frac{q - 1}{d} - 1\Bigr) = \frac{q(q - 1)}{2}\Bigl(\frac{q + 1}{d} - 1\Bigr) .
$$ {#eq:pslq-no-fixed}
Vậy có $q(q - 1)/2$ nhóm $C_K$.
:::

::: example ex:pslq-partition-seven (Trở lại nhóm cấp 168)
Với $q = 7$, có 8 nhóm cấp 7, 28 nhóm cấp 3 và 21 nhóm cyclic cấp 4. Ta đếm các phần tử khác 1 bằng
$$
8 \cdot 6 + 28 \cdot 2 + 21 \cdot 3 = 48 + 56 + 63 = 167 .
$$
Mỗi nhóm cyclic cấp 4 có một phần tử cấp 2 và hai phần tử cấp 4. Vậy có 21 phần tử cấp 2 và 42 phần tử cấp 4. Đây là các con số của $\mathrm{GL}_3(2)$ trong @ex:pslq-gl3. Với $q = 8$, ta được $9 \cdot 7 + 36 \cdot 6 + 28 \cdot 8 = 503$.
:::

@fig:pslq-partition minh họa phép đếm này.

::: figure fig:pslq-partition {fig=a15-pslq-partition width=0.95}
167 phần tử khác 1 của $\mathrm{PSL}_2(7)$. Mỗi khung là một nhóm con của phân hoạch, và mỗi chấm là một phần tử. Từ trái sang phải: các phần tử có một điểm bất động trên đường thẳng xạ ảnh, có hai điểm bất động, và không có điểm bất động nào. Trong loại cuối, các chấm sẫm hơn là các phần tử cấp 2.
:::

## Tất cả các nhóm con

Với phân hoạch này và một phép đếm cẩn thận, người ta có thể tìm mọi nhóm con. Ta phát biểu kết quả. Chứng minh có trong các cuốn sách của Huppert và Dickson.

::: theorem thm:pslq-dickson (Dickson, chỉ phát biểu) {lean="none: không có trong Mathlib"}
Cho $q = p^f$ và $d = \gcd(2, q - 1)$. Mỗi nhóm con của $\mathrm{PSL}_2(q)$ đẳng cấu với một trong các nhóm sau, và mỗi nhóm trong số đó đều xuất hiện:

1. một $p$-nhóm abel sơ cấp có cấp nhiều nhất là $q$;
2. một nhóm cyclic cấp $z$, trong đó $z$ chia hết $(q - 1)/d$ hoặc $(q + 1)/d$;
3. một nhóm nhị diện cấp $2z$ với $z \ge 2$ như trong 2;
4. $A_4$ nếu $p > 2$ hoặc $f$ chẵn, $S_4$ nếu $16$ chia hết $q^2 - 1$, và $A_5$ nếu $p = 5$ hoặc $5$ chia hết $q^2 - 1$;
5. nhóm các ánh xạ $x \mapsto sx + b$ với $s^t = 1$ và $b \in W$. Ở đây $1 \le m \le f$, và $t$ chia hết $p^m - 1$ và $(q - 1)/d$. Tập $W \subseteq \mathbb{F}_q$ là một nhóm con cấp $p^m$ của nhóm cộng sao cho $sW = W$ với mọi $s$ này;
6. $\mathrm{PSL}_2(p^m)$ nếu $m$ chia hết $f$, và $\mathrm{PGL}_2(p^m)$ nếu $2m$ chia hết $f$.
:::

Định lý này là [@huppert1967, Hauptsatz II.8.27], và nó cũng có trong [@dickson1901, § 260] bằng một ngôn ngữ cũ hơn. Nó không được chứng minh trong cuốn sách này, và không chứng minh nào ở đây dùng nó. Với $q = 7$, danh sách khớp với @exr:pslq-subgroups-seven, nơi ta tìm mọi nhóm con bằng tay.

## Một định lý của Galois

Nhóm $\mathrm{PSL}_2(p)$ tác động lên $p + 1$ điểm, nên nó có các nhóm con chỉ số $p + 1$. Chỉ số có thể nhỏ hơn không? Galois biết câu trả lời vào năm 1832. Ông viết nó, không kèm chứng minh, trong lá thư gửi Chevalier vào buổi tối trước cuộc đấu súng của mình [@galois1846].

::: theorem thm:pslq-galois (Galois) {lean="none: không có trong Mathlib"}
Cho $p \ge 5$ là một số nguyên tố và $G = \mathrm{PSL}_2(p)$.

1. Mỗi nhóm con khác $G$ của $G$ có chỉ số ít nhất là $p$.
2. $G$ có một nhóm con chỉ số $p$ khi và chỉ khi $p = 5$, $7$ hoặc $11$.
:::

::: proof
*Kế hoạch chứng minh.* Phần 1 là một nhận xét về giai thừa. Với phần 2, ta mở rộng đường thẳng xạ ảnh lên một trường lớn hơn. Ở đó, mỗi phần tử khác 1 của một nhóm con $H$ chỉ số $p$ có hai điểm bất động. Sau đó ta đếm các điểm bất động, như với các nhóm hữu hạn gồm các phép quay của một mặt cầu.

*Phần 1.* Cho $H$ có chỉ số $k > 1$. Khi đó $G$ tác động lên $k$ lớp kề của $H$ (@prop:act-coset-action). Vì $G$ là nhóm đơn theo @thm:pslq-simple, tác động này trung thành. Vậy $|G|$ chia hết $k!$. Vì $p$ chia hết $|G|$, ta được $k \ge p$.

*Phần 2, ba nhóm.* Với $p = 5$, nhóm $G \cong A_5$ chứa $A_4$ với chỉ số 5. Với $p = 7$, nhóm $G \cong \mathrm{GL}_3(2)$ bắc cầu trên 7 vectơ khác không, và nhóm con ổn định của một vectơ có chỉ số 7. Với $p = 11$, xem @ex:pslq-eleven.

*Phần 2, hai điểm bất động.* Bây giờ cho $H$ là một nhóm con chỉ số $p$. Cấp của nó là $N = (p^2 - 1)/2$, và số này không chia hết cho $p$. Cho $Y$ là đường thẳng xạ ảnh trên trường $L = \mathbb{F}_{p^2}$. Nó chứa $X$, và $G$ tác động lên $Y$, vì các phần tử của các ma trận nằm trong $\mathbb{F}_p \subset L$. Cho $1 \ne h \in H$. Vì $p$ không chia hết cấp của $h$, @thm:pslq-partition nói rằng $h$ có hai điểm bất động trong $X$ hoặc không có điểm nào. Trong trường hợp thứ nhất, đó là tất cả các điểm bất động của nó trong $Y$, vì một ma trận không vô hướng có nhiều nhất hai điểm bất động. Trong trường hợp thứ hai, đa thức đặc trưng của ma trận bất khả quy trên $\mathbb{F}_p$. Theo chứng minh của định lý ấy, nó có hai nghiệm khác nhau trong một trường có $p^2$ phần tử. Vậy mỗi $h \ne 1$ trong $H$ có đúng hai điểm bất động trong $Y$.

*Phần 2, các nhóm con ổn định đều nhỏ.* Ta chứng minh rằng $|H_y| \le (p + 1)/2$ với mỗi $y \in Y$. Nếu $y \in X$, thì $H_y \cap U_y = 1$, vì $p$ không chia hết $|H|$. Vậy $|H_y| \le |G_y : U_y| = (p - 1)/2$. Nếu $y \notin X$, cho $y$ được sinh bởi $v \in L^2$. Với một ma trận $M \in \mathrm{SL}_2(p)$ giữ cố định $y$, cho $Mv = \lambda(M)v$ với $\lambda(M) \in L$. Nếu ta lấy lũy thừa bậc $p$ của mọi tọa độ, ta được $M\bar{v} = \lambda(M)^p\bar{v}$. Vì $y \notin X$, các vectơ $v$ và $\bar{v}$ độc lập tuyến tính. Vậy $\lambda$ là một đồng cấu đơn ánh, và $1 = \det M = \lambda(M)^{p+1}$. Do đó có nhiều nhất $p + 1$ ma trận giữ cố định $y$. Trong đó có $1$ và $-1$, và vì vậy $|G_y| \le (p + 1)/2$.

*Phần 2, phép đếm.* Xét tập các điểm của $Y$ được ít nhất một $h \ne 1$ trong $H$ giữ cố định, và cho $O_1, \dots, O_r$ là các quỹ đạo của $H$ trên tập này. Cho $e_i \ge 2$ là cấp của nhóm con ổn định của một điểm trong $O_i$, nên $|O_i| = N/e_i$. Ta đếm các cặp $(h, y)$ với $1 \ne h \in H$ và $hy = y$ theo hai cách: $2(N - 1) = \sum_i (N/e_i)(e_i - 1)$. Vậy
$$
2 - \frac{2}{N} = \sum_{i=1}^{r}\Bigl(1 - \frac{1}{e_i}\Bigr) .
$$ {#eq:pslq-two-fixed}
Ở đây $N \ge 12$, nên vế trái lớn hơn 1 và nhỏ hơn 2. Mỗi số hạng ở vế phải ít nhất bằng $1/2$ và nhỏ hơn 1. Vậy $r = 2$ hoặc $r = 3$.

Nếu $r = 2$, thì $2/N = 1/e_1 + 1/e_2$ với $e_i \le N$. Vậy $e_1 = e_2 = N$. Nhưng $e_i \le (p + 1)/2 < N$, một mâu thuẫn.

Nếu $r = 3$, cho $e_1 \le e_2 \le e_3$. Bây giờ $1/e_1 + 1/e_2 + 1/e_3 = 1 + 2/N > 1$, nên $e_1 = 2$ và $e_2 \le 3$. Với $e_2 = 2$, ta được $N = 2e_3 \le p + 1$, nhưng $N = (p + 1)(p - 1)/2 \ge 2(p + 1)$. Vậy $e_2 = 3$ và $1/e_3 = 1/6 + 2/N$. Do đó $e_3 = 3, 4, 5$ và tương ứng $N = 12, 24, 60$. Khi đó $p^2 = 2N + 1 = 25, 49, 121$, và $p = 5, 7, 11$.
:::

Vậy với $p > 11$, chỉ số nhỏ nhất của một nhóm con khác $G$ là $p + 1$. Với $p = 11$, ta còn phải tìm một nhóm con.

::: example ex:pslq-eleven (Một nhóm con chỉ số mười một)
Cho $H$ được sinh bởi ảnh của hai ma trận
$$
R = \begin{pmatrix} 5 & 0 \\ 0 & 9 \end{pmatrix}, \qquad M = \begin{pmatrix} 1 & -2 \\ 1 & -1 \end{pmatrix}
$$
trong $G = \mathrm{PSL}_2(11)$, tức là bởi $r(x) = 3x$ và $t(x) = (x - 2)/(x - 1)$. Ta có $t = (\infty\,1)(0\,2)(3\,6)(4\,8)(5\,9)(7\,10)$. Các quỹ đạo của $r$ là $\{\infty\}$, $\{0\}$, tập $S = \{1, 3, 4, 5, 9\}$ các bình phương khác 0 và tập $\{2, 6, 7, 8, 10\}$ các số còn lại. Vậy $H$ bắc cầu trên 12 điểm.

Bây giờ dựng một đồ thị trên 12 điểm này. Nối $\infty$ với các bình phương khác 0, và nối $0$ với các số không phải là bình phương. Nối mỗi bình phương $x$ khác 0 với cả bốn số $5x, 6x, 8x, 9x$, và nối mỗi số $x$ không phải là bình phương với cả bốn số $2x, 5x, 7x, 9x$. Mỗi điểm có năm đỉnh kề. Đây là đồ thị gồm các đỉnh và các cạnh của một khối hai mươi mặt đều. Ánh xạ $r$ giữ nguyên đồ thị. Ánh xạ $t$ cũng vậy: chẳng hạn, các đỉnh kề $1, 3, 4, 5, 9$ của $\infty$ đi tới $\infty, 6, 8, 9, 5$, và đó là các đỉnh kề của $1$. Một phép kiểm thử của chương này kiểm tra cả 30 cạnh.

Một phần tử của $H_\infty$ biến tập các đỉnh kề của $\infty$ thành chính nó. Điểm $0$ là điểm duy nhất khác $\infty$ không kề với $\infty$ và không có đỉnh kề chung với $\infty$. Vậy $H_\infty$ giữ cố định $0$. Theo @eq:pslq-stabilizers, $G_{0,\infty}$ có cấp 5, nên $|H_\infty| = 5$ và $|H| = 12 \cdot 5 = 60$. Chỉ số của $H$ là $660/60 = 11$.

Ta cũng thấy $H$ là nhóm nào. Ma trận $R^2M$ có vết $-1$, nên $r^2t$ có cấp 3. Trong nhóm abel $H/H'$, ảnh của $r^2t$ có cấp chia hết cả 3 và 10, nên ảnh ấy là 1. Khi đó ảnh của $r^2$ và ảnh của $t$ bằng nhau, sai khác phép lấy nghịch đảo, và cấp của chúng là ước lần lượt của 5 và 2. Vậy cả hai ảnh đều là 1, và $H$ là nhóm hoàn hảo. Một nhóm thương của $H$ theo một nhóm con chuẩn tắc tối đại là một nhóm đơn không abel có cấp nhiều nhất là 60. Theo @thm:tnsf-below-168, nó là $A_5$, có 60 phần tử. Vậy nhóm con chuẩn tắc ấy là 1, và $H \cong A_5$.
:::

::: check chk:pslq-subgroups
1. $\mathrm{PSL}_2(9)$ có bao nhiêu nhóm con cyclic cấp 5? Chúng thuộc loại nào?
2. Định lý Galois không xét $p = 2$ và $p = 3$. Các nhóm này có nhóm con chỉ số $p$ không?
3. Trong trường hợp $r = 2$ ở @eq:pslq-two-fixed, chứng minh dùng việc $H$ có chỉ số $p$ ở chỗ nào?
:::
