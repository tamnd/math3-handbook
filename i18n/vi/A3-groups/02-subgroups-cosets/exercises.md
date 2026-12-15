---
title: Bài tập
source: content/A3-groups/02-subgroups-cosets/exercises.md
source_hash: "5b875de1"
translator: agent
reviewed_by: ""
---

::: exercise exr:cos-subgroups-z8 {level=1}
Liệt kê tất cả các nhóm con của $\mathbb{Z}/8$ và của $\mathbb{Z}/10$, kèm một phần tử sinh cho mỗi nhóm con, và vẽ dàn các nhóm con của chúng.
:::

::: exercise exr:cos-cosets-4z {level=1}
1. Viết ra các lớp kề của $4\mathbb{Z}$ trong $\mathbb{Z}$. $[\mathbb{Z} : 4\mathbb{Z}]$ bằng bao nhiêu?
2. Viết ra các lớp kề của $\langle 4 \rangle$ trong $\mathbb{Z}/12$, và kiểm tra rằng mỗi lớp kề có số phần tử bằng số phần tử của $\langle 4 \rangle$.
:::

::: exercise exr:cos-orders-u12 {level=1}
Tìm cấp của mỗi phần tử của $U(12) = \{1, 5, 7, 11\}$. Chứng minh rằng $U(12)$ không phải là nhóm cyclic, và nó đẳng cấu với $V_4$.
:::

::: exercise exr:cos-which-subgroups {level=1}
Tập nào sau đây là nhóm con? Hãy giải thích cho mỗi câu trả lời.

1. $\{0, 4, 8\}$ trong $\mathbb{Z}/12$.
2. $\{e, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$ trong $S_4$.
3. $\{e, (1\ 2), (1\ 3)\}$ trong $S_3$.
4. Các ma trận đường chéo có các phần tử trên đường chéo dương, trong $\mathrm{GL}_2(\mathbb{R})$.
5. Các số phức có môđun 2, với phép nhân, trong $\mathbb{C}^\times$.
:::

::: exercise exr:cos-cyclic-order {level=2}
Tìm cấp của mỗi nhóm con cyclic sau.

1. $\langle 8 \rangle$ trong $\mathbb{Z}/12$.
2. $\langle (1\ 2\ 3)(4\ 5) \rangle$ trong $S_5$.
3. $\langle 3 \rangle$ trong $U(7)$. $U(7)$ có phải là nhóm cyclic không?
4. $\langle r^2 \rangle$ trong $D_6$.
:::

::: exercise exr:cos-subgroups-z24 {level=2}
Liệt kê các nhóm con của $\mathbb{Z}/24$, kèm một phần tử sinh và cấp của mỗi nhóm con. Những nhóm con nào chứa $\langle 8 \rangle$? Những nhóm con nào nằm trong $\langle 4 \rangle$?
:::

::: exercise exr:cos-union {level=2}
Cho $H$ và $K$ là các nhóm con của một nhóm $G$. Chứng minh rằng $H \cup K$ là một nhóm con khi và chỉ khi $H \subseteq K$ hoặc $K \subseteq H$. *Gợi ý.* Nếu cả hai điều này đều không xảy ra, hãy lấy $h \in H \setminus K$ và $k \in K \setminus H$, và xét xem $hk$ nằm ở đâu.
:::

::: exercise exr:cos-cayley-z2-z4 {level=2}
Cho $G$ là tập các cặp $(a, b)$ với $a$ thuộc $\mathbb{Z}/2$ và $b$ thuộc $\mathbb{Z}/4$, với phép cộng theo từng tọa độ. Khi đó $G$ là một nhóm abel cấp 8.

1. Vẽ đồ thị Cayley của $G$ với các phần tử sinh $(1, 0)$ và $(0, 1)$.
2. Tìm cấp của mỗi phần tử. $G$ có phải là nhóm cyclic không? $G$ có đẳng cấu với $D_4$ không?
:::

::: exercise exr:cos-product-formula-s3 {level=2}
1. Trong $S_3$, đặt $H = \langle (1\ 2) \rangle$ và $K = \langle (1\ 2\ 3) \rangle$. Tìm $|HK|$ bằng công thức tích, rồi liệt kê $HK$.
2. Trong $D_4$, đặt $H = \langle s \rangle$ và $K = \langle rs \rangle$. Liệt kê $HK$ và $KH$. Chúng có bằng nhau không? Có tập nào trong hai tập đó là nhóm con không?
:::

::: exercise exr:cos-cosets-d4-right {level=2}
Trong $D_4$, đặt $H = \langle s \rangle = \{e, s\}$. Liệt kê các lớp kề phải $Hg$, dùng $sr = r^{-1}s$. Những lớp kề phải nào cũng là lớp kề trái? So sánh với @fig:cos-cosets-d4.
:::

::: exercise exr:cos-subgroups-s4 {level=2 compute=true}
Hãy dùng gói của @alg:cos-all-subgroups cho $S_4$, sinh bởi $(1\ 2\ 3\ 4)$ và $(1\ 2)$.

1. $S_4$ có bao nhiêu nhóm con? Có bao nhiêu nhóm con với mỗi cấp?
2. Kiểm tra rằng mỗi cấp đều là ước của 24. Những ước nào của 24 xuất hiện làm cấp của nhóm con?
3. Một nhóm con cấp 4 gồm $e$ và ba tích của hai chuyển vị rời nhau. Có bao nhiêu nhóm con cấp 4 là nhóm cyclic?
:::

::: exercise exr:cos-finite-order-test {level=3}
Cho $H$ là một tập con khác rỗng của một nhóm $G$, đóng với phép nhân.

1. Giả sử mọi phần tử của $H$ đều có cấp hữu hạn. Chứng minh rằng $H$ là một nhóm con.
2. Tìm một tập $H$ như vậy trong $\mathbb{Z}$ mà không phải là nhóm con, và chỉ ra phần tử nào của $H$ có cấp vô hạn.
:::

::: exercise exr:cos-finitely-many-subgroups {level=3}
Chứng minh rằng một nhóm chỉ có hữu hạn nhóm con là một nhóm hữu hạn. *Gợi ý.* Trước hết, xét một phần tử có cấp vô hạn. Sau đó giả sử mọi phần tử đều có cấp hữu hạn, và xét các nhóm con cyclic $\langle g \rangle$.
:::

::: exercise exr:cos-a4-second-proof {level=3}
Bài tập này cho một chứng minh thứ hai rằng $A_4$ không có nhóm con cấp 6.

1. Liệt kê cấp của 12 phần tử của $A_4$. Chứng minh rằng không có phần tử nào có cấp 6.
2. Giả sử $H \le A_4$ có cấp 6. Hãy dùng @exr:grp-cayley-1854 để chứng minh rằng $H \cong S_3$, do đó $H$ có ba phần tử cấp 2.
3. Chứng minh rằng ba phần tử này cùng với $e$ tạo thành một nhóm con cấp 4 bên trong $H$, và suy ra một mâu thuẫn.
:::

::: exercise exr:cos-even-order {level=3}
Cho $G$ là một nhóm hữu hạn có cấp chẵn. Chứng minh rằng $G$ có một phần tử cấp 2. *Gợi ý.* Ghép cặp mỗi phần tử với nghịch đảo của nó.
:::

::: exercise exr:cos-wilson {level=3}
Cho $p$ là một số nguyên tố.

1. Chứng minh rằng $1$ và $p - 1$ là các phần tử duy nhất của $U(p)$ bằng nghịch đảo của chính nó. *Gợi ý.* Nếu $x^2 \equiv 1$ thì $p$ chia hết $(x - 1)(x + 1)$.
2. Ghép cặp mỗi phần tử còn lại của $U(p)$ với nghịch đảo của nó, và chứng minh $(p - 1)! \equiv -1 \pmod p$. Đây là định lý Wilson.
:::

::: exercise exr:cos-q8-cosets {level=3}
1. Chứng minh rằng mọi nhóm con $H$ của $Q_8$ thỏa mãn $gH = Hg$ với mọi $g$ thuộc $Q_8$. *Gợi ý.* Hãy dùng @fig:cos-q8-lattice và chỉ số của các nhóm con.
2. Chứng minh rằng $D_4$ có một nhóm con mà với nó điều này không còn đúng.
:::

::: exercise exr:cos-finite-field-cyclic {level=4 source=dummitfoote2004}
Cho $F$ là một trường và $G$ là một nhóm con hữu hạn của nhóm nhân $F^\times$, có cấp $n$. Chứng minh rằng $G$ là nhóm cyclic. Bạn có thể dùng sự kiện rằng một đa thức bậc $d$ trên $F$ có nhiều nhất $d$ nghiệm trong $F$.

1. Với $d \mid n$, gọi $\psi(d)$ là số phần tử cấp $d$ trong $G$. Nếu $\psi(d) > 0$, lấy $g$ có cấp $d$. Chứng minh rằng mọi phần tử cấp $d$ đều là nghiệm của $x^d - 1$, và do đó nằm trong $\langle g \rangle$. Kết luận rằng $\psi(d) \le \varphi(d)$.
2. Hãy dùng @prop:cos-phi-sum để chứng minh rằng $\psi(d) = \varphi(d)$ với mỗi $d \mid n$, và nói riêng $\psi(n) \geq 1$.
3. Tìm một phần tử sinh của $U(11)$ và của $U(13)$.
:::

::: exercise exr:cos-lagrange-original {level=4 source=roth2001}
Lagrange chưa có khái niệm nhóm. Ông nghiên cứu một hàm $f$ của $n$ biến $x_1, \dots, x_n$, và các hàm nhận được khi hoán vị các biến. Kết quả của ông nói rằng số các hàm phân biệt nhận được là ước của $n!$.

1. Chứng minh rằng các hoán vị $\sigma$ trong $S_n$ với $f(x_{\sigma(1)}, \dots, x_{\sigma(n)}) = f(x_1, \dots, x_n)$ tạo thành một nhóm con $H$ của $S_n$.
2. Chứng minh rằng hai hoán vị cho cùng một hàm khi và chỉ khi chúng nằm trong cùng một lớp kề trái của $H$. Kết luận rằng số các hàm là $n!/|H|$.
3. Tìm ba hàm nhận được từ $f = x_1 x_2 + x_3 x_4$, và nhóm con $H$ cấp 8.
:::
