---
title: "Lời giải"
source: content/A15-finite-group-theory/11-cfsg-classification/solutions.md
source_hash: "bc16f7e2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cfsg-opening
1. Cấp của nó là $127 \cdot (127^2 - 1)/2 = 1024128$, và số này lớn hơn 1000000.
2. Ta có $175560 = 2^3 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 19$, nên $q^N$ là $8, 3, 5, 7, 11$ hoặc $19$. Với $N = 1$, các nhóm $\mathrm{PSL}_2(q)$ có các cấp 504, 12, 60, 168, 660 và 3420. Với $N = 3$, ta có $q = 2$ với $|\mathrm{PSL}_3(2)| = 168$, còn nhóm $\mathrm{PSU}_3(2)$ cấp 72 không phải là nhóm đơn. Kiểu ${}^2G_2$ cần một lũy thừa của 3. Không nhóm thay phiên nào và không nhóm con hoán tử nào của một ngoại lệ có cấp 175560.
3. Giữa $\mathrm{PSL}_2(25)$ có cấp $25 \cdot 624/2 = 7800$ và $\mathrm{PSL}_2(27)$ có cấp $27 \cdot 728/2 = 9828$.
:::

::: answer chk:cfsg-statement
1. Chỉ có $\mathrm{PSL}_4(2) \cong A_8$. Các nhóm $A_4 \cong \mathrm{PSL}_2(3)$ và $\mathrm{Sz}(2) = {}^2B_2(2)$ giải được, còn $\mathrm{PSp}_4(2)$ có nhóm con hoán tử với chỉ số 2.
2. Cấp là $16 \cdot 20160 = 322560$. Một ví dụ là $\mathrm{AGL}_4(2)$, vì $\mathrm{GL}_4(2) = \mathrm{PSL}_4(2) \cong A_8$.
3. Định nghĩa không loại trừ điều đó. Các nhóm đơn có dạng $H/K$ với $H \le S_{100}$ có cấp nhỏ hơn $G$, nên chúng nằm trong danh sách. Đó là tất cả những gì mà từ *đã biết* đòi hỏi. Trong chứng minh, một nhóm $G$ như thế phải dẫn đến một mâu thuẫn, giống như mọi phản ví dụ khác.
:::

::: answer chk:cfsg-mathieu
1. Trong trường hợp thứ hai. Vì $G$ là 2-bắc cầu, $G_x$ bắc cầu trên $X \setminus \{x\}$, nên mỗi $a \in G$ nằm ngoài $G_x$ đều thuộc $G_x\,g\,G_x$. Không có điều này, các phần tử $hah$ có thể nằm ngoài tập hợp $D = G \cup GhG$ của chứng minh.
2. Có $95040/(12 \cdot 11) = 720$ phần tử. Chúng tạo thành một nhóm đẳng cấu với $M_{10}$.
3. Nhóm con ổn định của một điểm trong $M_{11}$ là $M_{10}$, và nó không phải là nhóm đơn. Nó có một nhóm con $\mathrm{PSL}_2(9)$ với chỉ số 2.
:::

::: answer chk:cfsg-involutions
1. Ví dụ $u = (1\ 2)(3\ 4)$ và $v = (2\ 3)(4\ 5)$. Khi đó $uv = (1\ 2\ 4\ 5\ 3)$.
2. Cận là $(8^2 - 1)! = 63!$.
3. Chứng minh dùng điều đó hai lần. Các liên hợp của $u$ là các phép đối hợp, nên $t \ge |G|/m$. Và bổ đề đếm các tích của hai phần tử cấp 2, vì những phần tử như thế biến tích của chúng thành nghịch đảo theo @eq:cfsg-invert.
:::

::: answer chk:cfsg-outline
1. Phần về kiểu đặc số 2. Với một nhóm như thế có 2-hạng (2-rank) lớn, người ta chứng minh rằng nó là một nhóm kiểu đặc số 2.
2. Không. Nhóm con $N_G(\langle z \rangle) = C_G(z)$ là 2-địa phương, và nó có một nhóm con chuẩn tắc $A_6$ trên các chữ cái $5, \dots, 10$. Đây là một thành phần, nên $F^*$ của nhóm con 2-địa phương này không phải là một 2-nhóm.
3. Định lý cấp lẻ. Các tập sách về nhóm tựa mảnh (quasithin) và các sự kiện cơ bản về các nhóm sporadic cũng là câu trả lời đúng.
:::

::: answer chk:cfsg-sporadic
1. $J_4$ và $\mathrm{Ly}$.
2. Số nguyên tố 19 chia hết $|J_1|$ và không chia hết $|M_{24}|$. Cấp của một thương của một nhóm con chia hết cấp của nhóm.
3. Không. Điều kiện về các cấp là cần và không đủ. Cấp của $J_1$ cũng chia hết $|M|$, mà $J_1$ là một nhóm ngoài lề (pariah).
:::

::: answer chk:cfsg-uses
1. Chỉ có 9. Theo phần 2 với $n = 2$, chỉ số là $q + 1 = 9$. Nhóm cấp 504 không có tên nào khác trong các phần 1 đến 5.
2. Chỉ có $A_{30}$ và $S_{30}$, theo @thm:cfsg-multiply.
3. Ở việc chọn một phản ví dụ có cấp nhỏ nhất. Một nhóm vô hạn không có cấp như thế, và một nhóm con thực sự hay một nhóm thương thực sự không nhất thiết nhỏ hơn theo bất kỳ nghĩa nào.
:::

::: answer chk:cfsg-research
1. Ba đặc trưng của $S_3$ có $\chi(1)/\chi(1) = 1$. Vậy có $6 \cdot 3 = 18$ cặp. Đó là các cặp $(x, y)$ với $xy = yx$.
2. Ba trong các bậc 1, 1, 2, 3, 3 không chia hết cho 3. Chuẩn hóa tử của một 3-nhóm con Sylow là $S_3$, với các bậc 1, 1 và 2. Lại có ba bậc.
3. Các số 1, 3 và 6. Phương trình $x^3 = 1$ có ba nghiệm, và chúng tạo thành $A_3$. Với $n = 2$ có bốn nghiệm.
:::

::: answer chk:cfsg-computing
1. Đó là $\mathrm{PSL}_3(3)$. Ở đây $q^N$ là 16, 27 hoặc 13. Với $N = 1$, các cấp là 4080, 9828 và 1092. Với $N = 2$, chỉ $\mathrm{Sz}(4)$ mới phù hợp, và 4 không phải là một lũy thừa của 2 với số mũ lẻ. Với $N = 3$, ta có $q = 3$, và $\mathrm{PSL}_3(3)$ có cấp $27 \cdot 8 \cdot 26 = 5616$. Nhóm $\mathrm{PSU}_3(3)$ có 6048 phần tử, còn ${}^2G_2(3)$ có 1512 phần tử và không phải là nhóm đơn. Với $N = 4$, ta có $q = 2$ và nhóm cấp 720. Không số $k!/2$ nào, không nhóm sporadic nào và không nhóm con hoán tử nào của một ngoại lệ có cấp này.
2. Câu trả lời "$\mathrm{PSL}_3(4)$". Một phần tử cấp 15 chứng minh câu trả lời "$A_8$".
3. Không nhất thiết. Nhóm $M_{10} \times \mathbb{Z}/11$ có $720 \cdot 11 = 7920$ phần tử.
:::

## Bài tập

::: solution exr:cfsg-below-1000
Trong bảng của Mục 11.1, các cấp nhỏ hơn 1000 là $60$ và $360$ với $A_5$ và $A_6$, và $|\mathrm{PSL}_2(q)| = 168, 504, 660$ với $q = 7, 8, 11$. Cấp tiếp theo là $|\mathrm{PSL}_2(13)| = 1092$. Các hàng khác bắt đầu với $|\mathrm{PSL}_3(3)| = 5616$. Vậy có năm nhóm, với các cấp 60, 168, 360, 504 và 660. Đó là các số in đậm của @eq:tnsf-survivors.

Cái sàng để lại 21 số. Nó không thể nói rằng 16 số kia không có nhóm đơn nào, và nó không nói rằng mỗi số in đậm chỉ có một nhóm. Định lý phân loại cho cả hai điều ấy. Với những cấp nhỏ này, ta không cần đến nó. Chúng đã được giải quyết bằng tay từ năm 1892 đến năm 1895, như Mục 4.7 cho biết.
:::

::: solution exr:cfsg-alternating-names
Theo bảng trong Mục 11.2, đó là $A_5 \cong \mathrm{PSL}_2(4) \cong \mathrm{PSL}_2(5)$, $A_6 \cong \mathrm{PSL}_2(9)$ và $A_8 \cong \mathrm{PSL}_4(2)$.

Với $A_7$, cấp là $2520 = 2^3 \cdot 3^2 \cdot 5 \cdot 7$. Như trong @ex:cfsg-7920, $q^N$ là $8$, $9$, $5$ hoặc $7$. Với $N = 1$, ta được các cấp 504, 360, 60 và 168. Với $N = 2$, ta sẽ cần $\mathrm{Sz}(3)$, và nhóm này không tồn tại. Với $N = 3$, ta có $q = 2$, với các cấp 168 và 72. Các nhóm con hoán tử đơn của các ngoại lệ có các cấp 360, 6048, 504 và 17971200. Vậy 2520 không xuất hiện.
:::

::: solution exr:cfsg-m24-order
Vì $M_{24}$ là 5-bắc cầu, có một phần tử biến năm điểm đầu thành năm điểm cho trước. Mọi phần tử như thế tạo thành một lớp kề của nhóm con giữ cố định $1, \dots, 5$. Vậy có 48 phần tử. Số cách chọn có thứ tự năm điểm khác nhau là $24 \cdot 23 \cdot 22 \cdot 21 \cdot 20 = 5100480$. Do đó $|M_{24}| = 5100480 \cdot 48 = 244823040$.
:::

::: solution exr:cfsg-an-involution
Trong $S_n$, các liên hợp của $z$ là các tích của hai chuyển vị rời nhau. Có $\frac12\binom{n}{2}\binom{n-2}{2} = \frac{n!}{8\,(n-4)!}$ tích như thế, nên $|C_{S_n}(z)| = 8\,(n - 4)!$. Hoán vị lẻ $(1\ 2)$ giao hoán với $z$. Vậy một nửa của $C_{S_n}(z)$ nằm trong $A_n$, và $|C_{A_n}(z)| = 4\,(n - 4)!$. Số các liên hợp trong $A_n$ là $\frac{n!/2}{4(n-4)!}$, bằng số các liên hợp trong $S_n$.

Cấp $4\,(n-4)!$ nhỏ nhất chỉ khi $n = 5$, và khi đó nó bằng 4. Với $n = 6$, nó bằng 8.
:::

::: solution exr:cfsg-psl2-centralizer
*Khi $q$ chẵn.* Khi đó $G = \mathrm{SL}_2(q)$ và $u$ là một ma trận $A \ne 1$ với $(A - 1)^2 = 0$. Trong một cơ sở thích hợp của $\mathbb{F}_q^2$, ma trận này là $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Các ma trận giao hoán với nó là các ma trận $\begin{pmatrix} a & s \\ 0 & a \end{pmatrix}$. Định thức 1 nghĩa là $a^2 = 1$, nên $a = 1$. Các ma trận với $a = 1$, có $q$ ma trận như thế, tạo thành một nhóm đẳng cấu với nhóm cộng của $\mathbb{F}_q$.

*Khi $q$ lẻ.* Cho $u$ là ảnh của $A \in \mathrm{SL}_2(q)$. Khi đó $A^2 = \pm 1$ và $A \ne \pm 1$. Nếu $A^2 = 1$, thì $A$ có các giá trị riêng $1$ và $-1$, và định thức là $-1$. Vậy $A^2 = -1$. Ma trận $A$ không phải là một ma trận vô hướng $c$, vì khi đó $c^2 = -1$ và định thức $c^2$ khác 1. Vậy đa thức đặc trưng của $A$ là $y^2 + 1$. Một phần tử $B \in \mathrm{SL}_2(q)$ cho một phần tử của $C_G(u)$ khi và chỉ khi $BA = AB$ hoặc $BA = -AB$.

Trước hết cho $BA = AB$. Vì $A$ không phải là một ma trận vô hướng, $B = c + dA$ với $c, d \in \mathbb{F}_q$, và $\det B = c^2 + d^2$. Cho $K$ là nhóm gồm các $B$ ấy với $c^2 + d^2 = 1$.

- Nếu $q \equiv 1 \pmod 4$, có một $i \in \mathbb{F}_q$ với $i^2 = -1$. Khi đó $c^2 + d^2 = (c + id)(c - id)$. Vậy $B \mapsto c + id$ là một đẳng cấu từ $K$ đến $\mathbb{F}_q^{*}$, và $|K| = q - 1$.
- Nếu $q \equiv 3 \pmod 4$, các ma trận $c + dA$ tạo thành một trường có $q^2$ phần tử, trong đó $A$ có bình phương là $-1$. Ở đó $B^q = c - dA$, nên $\det B = B^{q+1}$. Do đó $K$ là nhóm con cấp $q + 1$ của một nhóm cyclic cấp $q^2 - 1$.

Trong cả hai trường hợp, $K$ là nhóm cyclic. Nó chứa $-1$. Ảnh của nó trong $G$ là nhóm cyclic cấp $n = (q \mp 1)/2$ và chứa $u$.

Bây giờ cho $BA = -AB$. Các ma trận $A$ và $-A$ có cùng đa thức đặc trưng và không phải là ma trận vô hướng, nên có một ma trận khả nghịch $B_0$ với $B_0AB_0^{-1} = -A$. Các ma trận $c + dA$ nhận mọi phần tử khác không của $\mathbb{F}_q$ làm định thức: trong trường hợp thứ nhất, điều này rõ ràng từ tích ở trên, và trong trường hợp thứ hai, $B^{q+1}$ nhận mọi giá trị của $\mathbb{F}_q^{*}$. Vậy ta có thể nhân $B_0$ với một ma trận như thế và được $B_1$ với $\det B_1 = 1$ và $B_1A = -AB_1$. Tất cả những $B$ như thế tạo thành lớp kề $KB_1$. Với $k = c + dA \in K$, ta có $B_1kB_1^{-1} = c - dA = k^{-1}$. Ma trận $B_1^2$ giao hoán với $A$, nên $B_1^2 = c + dA$. Nó cũng giao hoán với $B_1$, nên $c + dA = c - dA$, và $B_1^2 = c$ với $c^2 = 1$. Do đó ảnh của $B_1$ trong $G$ có cấp 2. Vậy $C_G(u)$ là một nhóm cyclic cấp $n$ cùng với một phép đối hợp nằm ngoài nó, và phép đối hợp này biến mỗi phần tử của nó thành nghịch đảo. Đây là nhóm nhị diện có cấp $2n = q \mp 1$. Với $q = 5$, ta có $n = 2$, và nhóm là $V_4$.
:::

::: solution exr:cfsg-dihedral
Cho $x = uv$ và $H = \langle u, v \rangle = \langle x, u \rangle$. Theo @eq:cfsg-invert, $uxu^{-1} = x^{-1}$. Vậy $\langle x \rangle$ chuẩn tắc trong $H$, và $H = \langle x \rangle \cup \langle x \rangle u$.

Giả sử $u \in \langle x \rangle$. Khi đó $u$ giao hoán với $x$, nên $x = x^{-1}$ và $x^2 = 1$. Vì $u \ne 1$, điều này nghĩa là $u = x = uv$ và $v = 1$, một điều sai. Vậy $u \notin \langle x \rangle$ và $|H| = 2n$. Vì $u \ne v$, ta có $n \ge 2$. Các phần tử của $H$ là $x^k$ và $x^ku$ với $0 \le k < n$, và chúng nhân với nhau theo các quy tắc $x^n = u^2 = 1$ và $uxu = x^{-1}$. Với $n \ge 3$, đó là các quy tắc của @prop:grp-dihedral-relations, nên $H \cong D_n$. Với $n = 2$, nhóm có cấp 4 và ba phép đối hợp, nên nó là $V_4$.

Ta có $x^kux^{-k} = x^{2k}u$ và $v = u^{-1}x = ux = x^{-1}u$. Phép liên hợp bởi $x^ku$ lại cho $x^{2k}u$. Vậy $v$ liên hợp với $u$ khi và chỉ khi $2k \equiv -1 \pmod n$ có một nghiệm. Điều này đúng khi và chỉ khi $n$ lẻ.
:::

::: solution exr:cfsg-centralizer-two
Ở đây $m = 2$, và @thm:cfsg-brauer-fowler cho $|G| \le 3! = 6$. Các nhóm có cấp nhiều nhất là 5 đều abel. Một nhóm cấp 6 có một nhóm con cấp 3, và nhóm con này chuẩn tắc vì chỉ số của nó là 2. Vậy không nhóm nào như thế vừa không abel vừa là nhóm đơn.

*Chứng minh thứ hai.* Cho $P$ là một 2-nhóm con Sylow chứa $u$. Tâm của $P$ chứa một phép đối hợp $w$, và $\langle u, w \rangle \subseteq C_G(u)$. Vậy $w = u$, và $P \subseteq C_G(u)$. Do đó $|P| = 2$. Theo @cor:tnsf-smallest-prime, một nhóm hữu hạn có một 2-nhóm con Sylow cyclic $P \ne 1$ thì có một nhóm con chuẩn tắc với chỉ số $|P|$. Vậy $G$ có một nhóm con chuẩn tắc với chỉ số 2. Vì $G$ là nhóm đơn, $|G| = 2$, và $G$ abel.
:::

::: solution exr:cfsg-m11-involutions
1. Có đúng một $g \in M_{11}$ với $g(a) = b$, $g(b) = a$, $g(c) = d$ và $g(d) = c$. Phần tử $g^2$ giữ cố định bốn điểm này, nên $g^2 = 1$.
2. Một phần tử khác $1$ giữ cố định nhiều nhất ba điểm. Vậy một phép đối hợp di chuyển ít nhất 8 trong 11 điểm, và số điểm bị di chuyển là số chẵn. Nó có bốn hoặc năm chu trình độ dài 2. Các hoán vị chẵn trong $M_{11}$ tạo thành một nhóm con chuẩn tắc có chỉ số 1 hoặc 2. Vì $M_{11}$ là nhóm đơn có cấp lớn hơn 2, mọi phần tử của nó đều chẵn. Vậy có bốn chu trình.
3. Có $\binom{11}{4} \cdot 3 = 990$ cách viết $(a\ b)(c\ d)$. Theo phần 1, mỗi cách thuộc về đúng một phép đối hợp, và theo phần 2, mỗi phép đối hợp chứa $\binom{4}{2} = 6$ cách. Vậy có $990/6 = 165$ phép đối hợp. Cho $u$ và $u'$ là hai phép đối hợp trong số đó, với các chu trình $(a\ b)(c\ d)$ và $(a'\ b')(c'\ d')$. Lấy $g$ với $g(a) = a'$, $g(b) = b'$, $g(c) = c'$ và $g(d) = d'$. Khi đó $gug^{-1}$ có các chu trình $(a'\ b')(c'\ d')$, nên nó là $u'$ theo phần 1. Do đó mọi phép đối hợp đều liên hợp với nhau, và $|C(u)| = 7920/165 = 48$.
:::

::: solution exr:cfsg-m11-twice
1. Sau khi đổi tên, $\langle a, b, b' \rangle$ là một nhóm con của $M_{12}$ có 95040 phần tử, nên nó là $M_{12}$. Cả $a$ và $b$ đều giữ cố định điểm 12. Vậy $\langle a, b \rangle$ nằm trong nhóm con ổn định của một điểm. Nhóm con ổn định này có $95040/12 = 7920$ phần tử, và nó bằng $\langle a, b \rangle$. Mọi nhóm con ổn định của một điểm trong nhóm bắc cầu $M_{12}$ đều liên hợp với nhau, và một trong số đó là $M_{11}$.
2. Các thành phần thứ nhất của các cặp trong $D$ tạo thành nhóm $\langle a, b \rangle$, và các thành phần thứ hai tạo thành $\langle a^{-1}, b' \rangle = \langle a, b' \rangle$. Cả hai phép chiếu đều là đồng cấu từ $D$ lên một nhóm có 7920 phần tử. Vì $|D| = 7920$, cả hai là đẳng cấu. Vậy $\langle a, b' \rangle \cong \langle a, b \rangle \cong M_{11}$. Phần tử $a$ di chuyển các điểm $1, \dots, 11$ trong một chu trình, và $b'$ chuyển 12 đến 1. Vậy $\langle a, b' \rangle$ bắc cầu. Một liên hợp của $\langle a, b \rangle$ giữ cố định một điểm, nên hai nhóm này không liên hợp với nhau.

`TestTwoEleven` thực hiện các phép tính.
:::

::: solution exr:cfsg-m22-pairs
Cho hai điểm là $p$ và $q$. Nhóm $H$ hoán vị chúng, và điều này cho một đồng cấu $H \to S_2$. Hạt nhân là nhóm con giữ cố định $p$ và $q$, và đây là một liên hợp của $M_{22}$ theo @thm:cfsg-mathieu. Vì $M_{24}$ là 2-bắc cầu, có một phần tử nào đó đổi chỗ $p$ và $q$. Vậy chỉ số là 2, và $|H| = 2 \cdot 443520 = 887040$. Nhóm $M_{24}$ bắc cầu trên các tập hai điểm, nên chỉ số của $H$ là $\binom{24}{2} = 276$.
:::

::: solution exr:cfsg-four-three
Cho $G$ là một nhóm đơn hữu hạn không abel. Khi đó $G' = G \ne 1$, nên $G$ không giải được. Theo định lý cấp lẻ, $|G|$ chẵn. Theo @cor:tnsf-eight-or-twelve, $|G|$ chia hết cho 8 hoặc cho 12, nên nó chia hết cho 4. Nếu nhiều nhất hai số nguyên tố chia hết $|G|$, thì $|G| = p^aq^b$, và $G$ giải được theo định lý Burnside (@thm:bpq-burnside). Đây là một mâu thuẫn. Vậy ta dùng một kết quả của A8 và một kết quả của Chương 4. Chỉ khẳng định thứ nhất cần định lý cấp lẻ.
:::

::: solution exr:cfsg-solvable-maximal
Không. Cho $G = A_5$, và cho $M = A_4$ là nhóm con ổn định của chữ cái 5. Nó giải được, và nó tối đại vì chỉ số 5 của nó là một số nguyên tố. Nhưng $A_5$ không giải được.

Trong @thm:cfsg-two-generated, điều kiện là về *mọi* cặp của $G$. Các cặp trong $M$ sinh ra các nhóm con giải được, nhưng những cặp khác, chẳng hạn $(1\ 2\ 3)$ và $(3\ 4\ 5)$, sinh ra $A_5$.
:::

::: solution exr:cfsg-agl-no-extension
1. Nhờ một phép tịnh tiến, ta có thể giả sử một trong ba vectơ là $0$. Hai vectơ kia, $v$ và $w$, khác nhau và khác $0$, nên chúng độc lập trên $\mathbb{F}_2$. Một ánh xạ afin giữ cố định $0$ là tuyến tính. Nếu nó giữ cố định $v$ và $w$, thì nó giữ cố định bốn vectơ $0, v, w, v + w$. Cho $y$ là một vectơ khác. Khi đó $v, w, y$ là một cơ sở, và ánh xạ tuyến tính giữ cố định $v$ và $w$ và gửi $y$ tới $y + v$ thuộc nhóm con này. Vậy không vectơ nào khác được giữ cố định.
2. Theo @lem:prim-one-point-more, $G$ là 4-bắc cầu. Vậy với một tập $Y$ gồm bốn điểm, nhóm con $G_{(Y)}$ liên hợp với nhóm con giữ cố định $\infty$ và ba vectơ. Nhóm con đó có cấp 4, và nó giữ cố định đúng $\infty$ và bốn vectơ theo phần 1. Vậy $G_{(Y)}$ có một tập $Y'$ gồm đúng năm điểm cố định, và $Y \subset Y'$. Cho $Z$ là một tập bốn điểm trong $Y'$. Khi đó $G_{(Y)} \subseteq G_{(Z)}$, và cả hai có cấp 4. Vậy chúng bằng nhau, và $Z' = Y'$. Do đó $Z$ chỉ nằm trong một trong các tập năm điểm, đó là $Z'$.
3. Mỗi tập bốn điểm nằm trong đúng một trong các tập năm điểm, và mỗi tập năm điểm này chứa năm tập bốn điểm. Vậy số các tập năm điểm là $\binom{9}{4}/5 = 126/5$. Đây không phải là một số nguyên, một mâu thuẫn.
:::

::: solution exr:cfsg-m11-twelve
1. Theo chuỗi ổn định hóa, $H$ bắc cầu. Nhóm con ổn định của một điểm bắc cầu trên 11 điểm kia, và nhóm con ổn định của hai điểm bắc cầu trên 10 điểm còn lại. Vậy $H$ là 3-bắc cầu theo @lem:prim-one-point-more. Cấp của nó là $12 \cdot 11 \cdot 10 \cdot 6 = 7920$, và $|S| = 7920/12 = 660$.
2. Nhóm $S$ là 2-bắc cầu trên 11 điểm, nên nó nguyên thủy. Cho $P = \langle a \rangle$. Như trong chứng minh của @thm:cfsg-mathieu, $C_S(P) = P$, và $|N_S(P)|$ chia hết 110. Số các 11-nhóm con Sylow chia hết 60 và $\equiv 1$ modulo 11, nên nó là 1 hoặc 12. Nếu nó là 1, thì $|N_S(P)| = 660$, một điều sai. Vậy nó là 12. Cho $N \ne 1$ là một nhóm con chuẩn tắc của $S$. Nó bắc cầu trên 11 điểm (@thm:prim-normal-transitive), nên 11 chia hết $|N|$. Vậy $N$ chứa một 11-nhóm con Sylow của $S$, và khi đó chứa cả 12 nhóm con ấy. Số của chúng chia hết $|N|$. Do đó $132$ chia hết $|N|$, và $|N|$ là 132 hoặc 660. Giả sử nó là 132. Khi đó $N$ có $12 \cdot 10 = 120$ phần tử cấp 11 và 12 phần tử khác. Với mỗi điểm $y$ trong 11 điểm, nhóm con ổn định $N_y$ có $132/11 = 12$ phần tử, và không phần tử nào có cấp 11. Vậy $N_y$ là cùng một tập với mỗi $y$, và $N_y = 1$, một mâu thuẫn. Do đó $N = S$.
3. Các ánh xạ $a'$ và $v'$ có các ma trận $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 0 & -3 \\ 1 & 0 \end{pmatrix}$. Định thức thứ hai là $3 = 5^2$, một bình phương. Vậy cả hai ánh xạ nằm trong $\mathrm{PSL}_2(11)$, nhóm này có 660 phần tử. Nhóm sinh bởi các cặp được chiếu lên $\langle a, v \rangle = S$ với 660 phần tử, nên phép chiếu này là một đẳng cấu. Phép chiếu kia có một hạt nhân, là một nhóm con chuẩn tắc. Vì $S$ là nhóm đơn và $a' \ne 1$, hạt nhân này là $1$. Vậy $\langle a', v' \rangle$ có 660 phần tử, và nó là $\mathrm{PSL}_2(11)$.
4. Nhóm $H$ là 2-bắc cầu, nên nó nguyên thủy. Một nhóm con chuẩn tắc chính quy của một nhóm 2-bắc cầu có cấp là một lũy thừa nguyên tố (@thm:prim-regular-normal), và 12 không phải là một số như thế. Nhóm con ổn định $S$ là nhóm đơn. Vậy $H$ là nhóm đơn.
:::

::: solution exr:cfsg-blocks
1. Cả năm ánh xạ đều thuộc $M_{12}$, và chúng biến $B$ thành chính nó. Các công thức của @ex:cfsg-small-chain cho thấy chúng hoán vị $B$ như thế nào. Ánh xạ $1/y$ giữ cố định $1$ và $-1$, và $L$ và $y^3$ cũng vậy. Vậy $h_1$, $h_2$ và $h_3$ theo thứ tự đó cảm sinh các chuyển vị $(0\ \infty_1)$, $(\infty_1\ \infty_2)$ và $(\infty_2\ \infty_3)$. Ánh xạ $y \mapsto -y$ cảm sinh $(1\ {-1})$, và $y \mapsto y + 1$ cảm sinh chu trình độ dài 3 là $(0\ 1\ {-1})$, vì $1 + 1 = -1$. Các liên hợp của $(1\ {-1})$ bởi chu trình độ dài 3 này là $(0\ 1)$ và $(0\ {-1})$. Vậy ta có các chuyển vị nối cả sáu điểm thành một cây, và chúng sinh ra $\operatorname{Sym}(B)$.
2. Cho $K$ là nhóm con gồm các phần tử biến $B$ thành chính nó. Một phần tử của $K$ giữ cố định mọi điểm của $B$ thì giữ cố định nhiều hơn năm điểm, nên nó là $1$, vì $M_{12}$ là 5-bắc cầu chính xác. Vậy $|K| = 6! = 720$, và số khối là $95040/720 = 132$.
3. Nhóm này là 5-bắc cầu và biến các khối thành các khối. Vậy mỗi tập năm điểm nằm trong cùng một số $\lambda$ khối. Ta đếm các cặp gồm một khối và năm điểm trong khối đó. Số các cặp là $132 \cdot 6 = 792$, và nó cũng là $\lambda\binom{12}{5} = 792\,\lambda$. Vậy $\lambda = 1$.
:::

::: solution exr:cfsg-small-index
Cho $n$ là chỉ số nhỏ nhất của một nhóm con thực sự của $G$. Với $x \ne 1$, cho $C^{*}(x)$ là nhóm con trong bài tập. Nó chứa $C_G(x)$, với chỉ số 1 hoặc 2. Nó là một nhóm con thực sự. Nếu không, $C_G(x)$ sẽ có chỉ số nhiều nhất là 2 trong $G$, nên nó sẽ chuẩn tắc và bằng $G$. Nhưng tâm của $G$ là tầm thường.

Cho $K$ là một trong $k$ lớp của @lem:cfsg-pairs, và $x \in K$. Nếu $x$ là một phép đối hợp, thì $|K| = |G : C_G(x)| \ge n$. Nếu không, thì $x$ là một tích của hai phép đối hợp, và một trong hai phép ấy biến $x$ thành nghịch đảo theo @eq:cfsg-invert. Vì $x \ne x^{-1}$, chỉ số của $C_G(x)$ trong $C^{*}(x)$ là 2. Vậy $|K| = 2\,|G : C^{*}(x)| \ge 2n$.

Cho $j$ lớp trong số các lớp này gồm các phép đối hợp, và cho $l$ là số các lớp còn lại. Các lớp loại đầu có tổng cộng $t$ phần tử, và các lớp còn lại có tổng cộng nhiều nhất $|G| - 1 - t$ phần tử. Vậy $jn \le t$ và $2ln \le |G| - 1 - t$. Điều này cho
$$
j + l \le \frac{2t + |G| - 1 - t}{2n} = \frac{|G| + t - 1}{2n} < \frac{|G| + t}{2n} .
$$
Theo phần 3 của bổ đề, $t(t + 1) \le (j + l)\,|G|$. Cho $r = |G|/t$. Khi đó
$$
n < \frac{|G|\,(|G| + t)}{2t(t + 1)} = \frac{r(r + 1)}{2} \cdot \frac{t}{t + 1} < \frac{r(r + 1)}{2} \le \frac{m(m + 1)}{2} ,
$$
vì $r \le m$ như trong chứng minh của định lý.

Với $A_5$, ta có $m = 4$. Định lý cho một chỉ số nhiều nhất là 15, và bài tập cho một chỉ số nhiều nhất là 9. Chỉ số nhỏ nhất là 5.
:::

::: solution exr:cfsg-orders-computed
Với mỗi kiểu của @thm:liet-table, cho $q$ chạy qua các lũy thừa nguyên tố chừng nào cấp còn nhỏ hơn $10^8$. Sau đó thêm các nhóm thay phiên, các nhóm sporadic và nhóm Tits. Bỏ đi các tên thứ hai của Mục 11.2. Hàm `Below` của gói làm việc này.

Có 161 nhóm với 160 cấp khác nhau. Cấp duy nhất thuộc về hai nhóm là 20160, với $A_8$ và $\mathrm{PSL}_3(4)$. Điều này phù hợp với @thm:cfsg-orders, vì cặp nhỏ nhất của phần 2 có cấp 4585351680. Các nhóm $\mathrm{PSL}_2(q)$ chiếm phần lớn danh sách. Có 123 nhóm như thế, kể cả $A_5$ và $A_6$, và 38 nhóm khác. Tám trong 38 nhóm này là nhóm sporadic, và một nhóm là nhóm Tits.
:::

::: solution exr:cfsg-lean-dihedral
Chứng minh định nghĩa một đồng cấu $f$ từ nhóm nhị diện bằng $r^i \mapsto (uv)^i$ và $sr^i \mapsto u(uv)^i$. Quy tắc $u(uv)^iu = (uv)^{-i}$ cho thấy nó bảo toàn tích. Nó là đơn ánh: nếu $u(uv)^k = 1$, thì $u$ là một lũy thừa của $uv$ và giao hoán với $uv$, và điều này dẫn đến $u = 1$ hoặc $v = 1$ như trong @exr:cfsg-dihedral. Trường hợp $u = v$ cũng được bao gồm, với $n = 1$.

```lean
import Mathlib

/-- Two involutions generate a dihedral group. If `u * v` has infinite order,
then `orderOf (u * v) = 0`, and `DihedralGroup 0` is the infinite one. -/
theorem dihedral_of_involutions {G : Type*} [Group G] {u v : G}
    (hu : orderOf u = 2) (hv : orderOf v = 2) :
    Nonempty (DihedralGroup (orderOf (u * v)) ≃* Subgroup.closure {u, v}) := by
  have u1 : u ≠ 1 := fun h => by simp [h] at hu
  have v1 : v ≠ 1 := fun h => by simp [h] at hv
  have uu : u * u = 1 := by rw [← sq, ← hu, pow_orderOf_eq_one]
  have vv : v * v = 1 := by rw [← sq, ← hv, pow_orderOf_eq_one]
  -- The powers of `u * v`, with exponents in `ZMod n`.
  let p : ZMod (orderOf (u * v)) →+ Additive G :=
    ZMod.lift _ ⟨zmultiplesHom _ (Additive.ofMul (u * v)), by
      change (orderOf (u * v) : ℤ) • Additive.ofMul (u * v) = 0
      rw [natCast_zsmul, ← ofMul_pow, pow_orderOf_eq_one, ofMul_one]⟩
  let x (i : ZMod (orderOf (u * v))) : G := (p i).toMul
  have x_int (k : ℤ) : x k = (u * v) ^ k := by simp [x, p]
  have x_add (i j) : x (i + j) = x i * x j := by simp [x]
  have x_neg (i) : x (-i) = (x i)⁻¹ := by simp [x]
  have x_inj : Function.Injective x := by
    intro i j h
    obtain ⟨a, rfl⟩ := ZMod.intCast_surjective i
    obtain ⟨b, rfl⟩ := ZMod.intCast_surjective j
    rw [x_int, x_int, zpow_eq_zpow_iff_modEq] at h
    exact (ZMod.intCast_eq_intCast_iff _ _ _).2 h
  -- `u` inverts each power.
  have flip (i) : u * x i * u = (x i)⁻¹ := by
    obtain ⟨k, rfl⟩ := ZMod.intCast_surjective i
    have ui : u⁻¹ = u := inv_eq_of_mul_eq_one_left uu
    have vi : v⁻¹ = v := inv_eq_of_mul_eq_one_left vv
    have h : u * (u * v) * u⁻¹ = (u * v)⁻¹ := by
      rw [mul_inv_rev, ui, vi, ← mul_assoc, uu, one_mul]
    calc u * x k * u = u * (u * v) ^ k * u⁻¹ := by rw [x_int, ui]
      _ = (x k)⁻¹ := by rw [← conj_zpow, h, inv_zpow, x_int]
  have swap (i) : x i * u = u * (x i)⁻¹ := by
    rw [← flip i, ← mul_assoc, ← mul_assoc, uu, one_mul]
  let f : DihedralGroup (orderOf (u * v)) →* G := MonoidHom.mk'
    (fun | .r i => x i | .sr i => u * x i) (by
      rintro (i | i) (j | j)
      · simp [x_add]
      · simp only [DihedralGroup.r_mul_sr, sub_eq_neg_add, x_add, x_neg]
        rw [← mul_assoc, ← mul_assoc, swap]
      · simp [x_add, mul_assoc]
      · simp only [DihedralGroup.sr_mul_sr, sub_eq_neg_add, x_add, x_neg]
        rw [← flip i, mul_assoc, mul_assoc])
  -- No reflection goes to 1: else `u` is a power of `u * v` and inverts itself.
  have f_inj : Function.Injective f := by
    refine (injective_iff_map_eq_one f).2 ?_
    rintro (i | i) h
    · have : x i = x 0 := by rw [show x 0 = 1 by simp [x]]; exact h
      rw [x_inj this]; rfl
    · exfalso
      obtain ⟨k, rfl⟩ := ZMod.intCast_surjective i
      have hk : (u * v) ^ k = u := by
        have h' : u * (u * v) ^ k = 1 := by rw [← x_int]; exact h
        rw [← one_mul ((u * v) ^ k), ← uu, mul_assoc, h', mul_one]
      have c : Commute (u * v) ((u * v) ^ k) := Commute.self_zpow _ _
      rw [hk] at c
      have e : u * v * u = v := by rw [c.eq, ← mul_assoc, uu, one_mul]
      have two : (u * v) ^ (2 : ℤ) = 1 := by
        rw [zpow_two, ← mul_assoc, e, vv]
      obtain ⟨m, rfl | rfl⟩ := k.even_or_odd'
      · rw [zpow_mul, two, one_zpow] at hk
        exact u1 hk.symm
      · rw [zpow_add, zpow_mul, two, one_zpow, one_mul, zpow_one] at hk
        exact v1 (by simpa using hk)
  have f_range : f.range = Subgroup.closure {u, v} := by
    have x_one : x 1 = u * v := by simpa using x_int 1
    apply le_antisymm
    · have hu' : u ∈ Subgroup.closure {u, v} := Subgroup.subset_closure (by simp)
      have hv' : v ∈ Subgroup.closure {u, v} := Subgroup.subset_closure (by simp)
      have hx (i) : x i ∈ Subgroup.closure {u, v} := by
        obtain ⟨k, rfl⟩ := ZMod.intCast_surjective i
        rw [x_int]
        exact Subgroup.zpow_mem _ (Subgroup.mul_mem _ hu' hv') k
      rintro _ ⟨i | i, rfl⟩
      · exact hx i
      · exact Subgroup.mul_mem _ hu' (hx i)
    · rw [Subgroup.closure_le]
      rintro _ (rfl | rfl)
      · exact ⟨.sr 0, by simp [f, x]⟩
      · exact ⟨.sr 1, by change u * x 1 = _; rw [x_one, ← mul_assoc, uu, one_mul]⟩
  exact ⟨(MonoidHom.ofInjective f_inj).trans (MulEquiv.subgroupCongr f_range)⟩
```
:::
