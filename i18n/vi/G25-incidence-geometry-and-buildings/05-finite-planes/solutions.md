---
title: "Lời giải"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/solutions.md
source_hash: "5366c9d7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fnpl-opening
1. Một mặt phẳng cấp $12$ có $v = 144 + 12 + 1 = 157$ đường thẳng, và mỗi hàng có $13$ phần tử $1$. Vậy có $157 \cdot 13 = 2041$ phần tử $1$.
2. Hai đường thẳng có đúng một điểm chung, nên cả hai hàng có phần tử $1$ tại đúng $1$ cột. Mỗi hàng có $n + 1$ phần tử $1$, nên có $2 n$ cột tại đó đúng một trong hai hàng có phần tử $1$.
3. Đường thẳng $L_6 = \{6, 0, 2\}$ nối $2$ và $6$. Các đường thẳng $L_1 = \{1, 2, 4\}$ và $L_5 = \{5, 6, 1\}$ cắt nhau tại điểm $1$.
:::

::: answer chk:fnpl-matrix
1. Ở đây $v = 13$. Theo chứng minh của @prop:fnpl-matrix, các trị riêng là $(n + 1)^2 = 16$, một lần, và $n = 3$, mười hai lần.
2. Phép cộng tuyến này cố định $5$ đường thẳng, theo @cor:fnpl-orbits.
3. Các cấp $5$ và $7$ không phải là số chính phương, nên theo @thm:fnpl-absolute, có $6$ và $8$ điểm tuyệt đối.
:::

::: answer chk:fnpl-bruck-ryser
1. $15 = 9 + 4 + 1 + 1$ và $28 = 25 + 1 + 1 + 1$.
2. $45 \equiv 1 \pmod 4$ và $45 = 36 + 9$, nên $45$ không bị loại trừ. $49 \equiv 1 \pmod 4$ và $49 = 49 + 0$, nên $49$ không bị loại trừ. Ngoài ra $49 = 7^2$ là một lũy thừa của số nguyên tố, nên có một mặt phẳng cấp $49$. $62 \equiv 2 \pmod 4$ và $62 = 2 \cdot 31$ với $31 \equiv 3 \pmod 4$ xuất hiện một lần, nên $62$ không phải là tổng hai bình phương và bị loại trừ.
3. Ở Bước 1. Ở đó $n \equiv 1, 2 \pmod 4$ cho $v \equiv 3 \pmod 4$, để $v + 1$ biến có thể được nhóm thành các khối bốn biến.
:::

::: answer chk:fnpl-ovals
1. Một oval có $n + 1$ điểm. Mỗi cặp điểm của oval cho một cát tuyến, nên có $\binom{n + 1}{2} = n(n + 1)/2$ cát tuyến. Mỗi điểm nằm trên đúng một tiếp tuyến, nên có $n + 1$ tiếp tuyến. $n^2 + n + 1 - n(n + 1)/2 - (n + 1) = n(n - 1)/2$ đường thẳng còn lại là các đường thẳng ngoài.
2. Một siêu oval có $10$ điểm và không có tiếp tuyến nào. Siêu oval này có $\binom{10}{2} = 45$ cát tuyến và $73 - 45 = 28$ đường thẳng ngoài.
3. Theo @eq:fnpl-conic-tangent, tiếp tuyến tại $[1 : t : t^2]$ chứa $[0 : 1 : 0]$ khi và chỉ khi $-2 t = 0$, tức là $t = 0$. Vậy các tiếp tuyến đi qua $[0 : 1 : 0]$ là $z = 0$, tại $[1 : 0 : 0]$, và $x = 0$, tại $[0 : 0 : 1]$.
:::

::: answer chk:fnpl-segre
1. $1 \cdot 2 \cdot 3 \cdot 4 \cdot 5 \cdot 6 = 720 = 102 \cdot 7 + 6$, nên tích này bằng $6 = -1$ trong $\mathbb{F}_7$, như @lem:fnpl-wilson nói.
2. Bước 3. Ở đó ta chia cho $2$, nhưng $2 = 0$ trong $\mathbb{F}_8$.
3. Nhiều nhất một, theo @lem:fnpl-five-points.
:::

::: answer chk:fnpl-singer
1. Ở đây $n = 5$ và $v = 31$. Mười lăm hiệu $d_1 - d_2$ với $d_1 > d_2$ là $1, 3, 8, 12, 18, 2, 7, 11, 17, 5, 9, 15, 4, 10, 6$. Các số đối của chúng modulo $31$ là $30, 28, 23, 19, 13, 29, 24, 20, 14, 26, 22, 16, 27, 21, 25$. Gộp lại, đó là ba mươi phần tử khác $0$, mỗi phần tử một lần.
2. $2 D = \{0, 2, 6\}$, và $D + 6 = \{6, 0, 2\}$. Vậy $s = 6$.
3. $3^3 = 27 \equiv 1 \pmod{13}$, và $3 \not\equiv 1$. Vậy quỹ đạo của $0$ có kích thước $1$, và mười hai phần tử còn lại nằm trong bốn quỹ đạo có kích thước $3$.
:::

::: answer chk:fnpl-code
1. Số nguyên tố $5$ chia hết $n = 5$ đúng một lần, nên theo @thm:fnpl-code, số chiều là $\binom{6}{2} + 1 = 16$. Mã mở rộng có độ dài $31 + 1 = 32$.
2. $\sigma(c) = 1 - 1 = 0$. Từ $c$ khác $0$ tại đúng các điểm nằm trên một trong hai đường thẳng nhưng không nằm trên cả hai. Vậy $\mathrm{wt}(c) = 2 n$. Phần 1 của @thm:fnpl-weight đòi hỏi $\mathrm{wt}(c) \ge n + 2$, và $2 n \ge n + 2$ vì $n \ge 2$.
3. Trọng số của từ đó là $n + 1$, và $n + 1$ lẻ vì $n$ chẵn.
:::

::: answer chk:fnpl-ten
1. Theo @cor:fnpl-ten-code, một trọng số bằng $0$ hoặc $3$ modulo $4$ và ít nhất bằng $11$. Vậy các trọng số là $11, 12, 15, 16, 19, 20, 23, 24, 27, 28$.
2. Mỗi đường thẳng cắt $S$ tại một số $i$ điểm nào đó, nên $\sum_i a_i = 111$. Đếm các cặp $(P, L)$ với $P \in S \cap L$: mỗi điểm trong $19$ điểm nằm trên $11$ đường thẳng, nên $\sum_i i a_i = 209$. Đếm các bộ ba $(P, Q, L)$ với $P \ne Q$ trong $S \cap L$: mỗi cặp điểm có thứ tự nằm trên đúng một đường thẳng, nên $\sum_i i (i - 1) a_i = 19 \cdot 18 = 342$. Các số đếm của Hall cho $6 + 37 + 68 = 111$, $30 + 111 + 68 = 209$ và $6 \cdot 20 + 37 \cdot 6 = 342$. Vậy các số đếm đó thỏa các phương trình.
3. $\chi_L + \chi_M$ bằng $1$ tại $20$ điểm nằm trên đúng một trong hai đường thẳng. Trọng số $20$ của từ này bằng $0$ modulo $4$.
:::

::: answer chk:fnpl-small
1. Đường thẳng $EG$ là $\{E, G, X_{AC}, X_{BD}\}$. Đường thẳng này không chứa điểm nào trong $A, B, C, D$, nên là một đường thẳng ngoài của oval.
2. Cả hai cặp ghép đều chứa cặp $12$, nên đường thẳng cần tìm là cát tuyến $12$. Cát tuyến đó là $\{1, 2, \{12, 34, 56\}, \{12, 35, 46\}, \{12, 36, 45\}\}$.
3. Một đường thẳng ngoài có cả $5$ điểm của nó nằm ngoài $H$. Qua một điểm nằm ngoài $H$ có $5$ đường thẳng. Ba đường thẳng trong số đó là cát tuyến, mỗi cát tuyến ứng với một cặp của cặp ghép, nên $2$ đường thẳng còn lại là đường thẳng ngoài.
:::

## Bài tập

::: solution exr:fnpl-det-three
Theo @prop:fnpl-matrix, $|\det A| = (n + 1) n^{n(n + 1)/2}$. Với $n = 3$, số này là $4 \cdot 3^6 = 2916$, và các số nguyên tố $2$ và $3$ chia hết số này. Với $n = 4$, số này là $5 \cdot 4^{10} = 5 \cdot 2^{20} = 5242880$, và các số nguyên tố $2$ và $5$ chia hết số này. Trong cả hai trường hợp, các số nguyên tố đó là các số nguyên tố chia hết $n (n + 1)$.
:::

::: solution exr:fnpl-excluded-sixty
1. Định lý nói về các cấp $n \equiv 1, 2 \pmod 4$. Đến $60$, các cấp đó là $2, 5, 6, 9, 10, \dots, 57, 58$. Theo @lem:fnpl-two-squares, $n$ là tổng hai bình phương khi và chỉ khi mỗi số nguyên tố $p \equiv 3 \pmod 4$ chia hết $n$ một số chẵn lần. Điều này sai với
$$ 6 = 2 \cdot 3, \ 14 = 2 \cdot 7, \ 21 = 3 \cdot 7, \ 22 = 2 \cdot 11, \ 30 = 2 \cdot 3 \cdot 5, \ 33 = 3 \cdot 11, $$
$$ 38 = 2 \cdot 19, \ 42 = 2 \cdot 3 \cdot 7, \ 46 = 2 \cdot 23, \ 54 = 2 \cdot 3^3, \ 57 = 3 \cdot 19 . $$
Mười một cấp này bị loại trừ. Các cấp còn lại là tổng hai bình phương. Đến $40$, xem @cor:fnpl-excluded, và $41 = 25 + 16$, $45 = 36 + 9$, $49 = 49 + 0$, $50 = 49 + 1$, $53 = 49 + 4$, $58 = 49 + 9$.
2. Các lũy thừa của số nguyên tố đến $60$ là $2$, $3$, $4$, $5$, $7$, $8$, $9$, $11$, $13$, $16$, $17$, $19$, $23$, $25$, $27$, $29$, $31$, $32$, $37$, $41$, $43$, $47$, $49$, $53$, $59$. Các cấp khác mà phần 1 không loại trừ là
$$ 10, 12, 15, 18, 20, 24, 26, 28, 34, 35, 36, 39, 40, 44, 45, 48, 50, 51, 52, 55, 56, 58, 60 . $$
Chương này chỉ trả lời câu hỏi với $10$: không có mặt phẳng nào, theo @thm:fnpl-ten. Với $12$ và $15$, chương này chứng minh rằng một mặt phẳng, nếu tồn tại, thì không phải là cyclic.
:::

::: solution exr:fnpl-four-squares
1. $7 = 4 + 1 + 1 + 1$, $23 = 9 + 9 + 4 + 1$ và $2026 = 2025 + 1 = 45^2 + 1^2 + 0^2 + 0^2$.
2. Một bình phương bằng $0$, $1$ hoặc $4$ modulo $8$. Một tổng của ba giá trị như vậy bằng $0, 1, 2, 3, 4, 5$ hoặc $6$ modulo $8$. Chỉ với $0$ và $1$, các tổng là $0, 1, 2, 3$. Với một số $4$, các tổng là $4, 5, 6$. Với hai số $4$, các tổng là $0, 1$, và với ba số $4$, tổng là $4$. Vậy tổng không bao giờ bằng $7$. Nhưng $7$ và $23$ đều bằng $7$ modulo $8$.
:::

::: solution exr:fnpl-difference-31
1. Tập này có $6$ phần tử, và $31 = 5^2 + 5 + 1$, nên cấp phải là $5$. Mười lăm hiệu $d_1 - d_2$ với $d_1 > d_2$ là
$$ 4, 10, 23, 24, 26, 6, 19, 20, 22, 13, 14, 16, 1, 3, 2 , $$
và các số đối của chúng modulo $31$ là $27, 21, 8, 7, 5, 25, 12, 11, 9, 18, 17, 15, 30, 28, 29$. Đó là ba mươi phần tử khác $0$, mỗi phần tử một lần. Vậy $D$ là một tập hiệu phẳng cấp $5$.
2. $5 D = \{5, 25, 55, 120, 125, 135\} = \{5, 25, 24, 27, 1, 11\} = D$. Vậy $s = 0$. Điều này phù hợp với chứng minh của phần 2 của @thm:fnpl-multiplier: tổng các phần tử của $D$ là $93 = 3 \cdot 31 \equiv 0$.
:::

::: solution exr:fnpl-nucleus-four
1. Trong $\mathbb{F}_4$, các bình phương là $0^2 = 0$, $1^2 = 1$, $\omega^2 = \omega^2$ và $(\omega^2)^2 = \omega^4 = \omega$. Vậy theo @eq:fnpl-conic-points, các điểm là
$$ [1 : 0 : 0], \ [1 : 1 : 1], \ [1 : \omega : \omega^2], \ [1 : \omega^2 : \omega], \ [0 : 0 : 1] . $$
2. Trong đặc số $2$, ta có $-2 t = 0$, nên @eq:fnpl-conic-tangent cho tiếp tuyến $t^2 x + z = 0$ tại $[1 : t : t^2]$, và $x = 0$ là tiếp tuyến tại $[0 : 0 : 1]$. Đó là $z = 0$, $x + z = 0$, $\omega^2 x + z = 0$ và $\omega x + z = 0$, và $x = 0$. Không phương trình nào trong số đó chứa $y$, nên cả năm tiếp tuyến cùng đi qua $[0 : 1 : 0]$. Điểm này là hạch.
3. Theo @thm:fnpl-nucleus, siêu oval là $C_0 \cup \{[0 : 1 : 0]\}$, tập gồm sáu điểm ở trên.
:::

::: solution exr:fnpl-frobenius-fixed
1. Ánh xạ $a \mapsto a^2$ của $\mathbb{F}_4$ thỏa $(a + b)^2 = a^2 + b^2$, vì $2 = 0$, và $(a b)^2 = a^2 b^2$. Ánh xạ này là đơn ánh, vì $a^2 = b^2$ cho $(a - b)^2 = 0$. Vậy ánh xạ này là một tự đẳng cấu của trường. Khi đó $\phi$ được định nghĩa tốt, vì $(\lambda x)$ được biến thành $\lambda^2 (x_1^2, x_2^2, x_3^2)$, và $\phi$ là một song ánh trên các điểm. Nếu $u_1 x_1 + u_2 x_2 + u_3 x_3 = 0$, thì $u_1^2 x_1^2 + u_2^2 x_2^2 + u_3^2 x_3^2 = (u_1 x_1 + u_2 x_2 + u_3 x_3)^2 = 0$. Vậy $\phi$ biến đường thẳng có tọa độ $u$ vào đường thẳng có tọa độ $(u_1^2, u_2^2, u_3^2)$, và $\phi$ là một phép cộng tuyến.
2. Nhân $x$ với một vô hướng để tọa độ khác $0$ đầu tiên của $x$ bằng $1$. Khi đó $\phi[x] = [x]$ nghĩa là $x_i^2 = \lambda x_i$ với mọi $i$, với một $\lambda$ nào đó. Tọa độ khác $0$ đầu tiên cho $\lambda = 1$, nên $x_i^2 = x_i$, và mỗi $x_i$ bằng $0$ hoặc $1$. Vậy các điểm bất động là $7$ điểm có tọa độ trong $\mathbb{F}_2$. Theo phần 1, cùng phép tính cho các tọa độ $u$ cho $7$ đường thẳng bất động, là các đường thẳng có tọa độ trong $\mathbb{F}_2$. Các số đếm bằng nhau, như @cor:fnpl-orbits nói.
3. Một đường thẳng bất động $u$ với $u \in \mathbb{F}_2^3$ chứa các điểm $x \in \mathbb{F}_2^3$ với $u \cdot x = 0$. Các vectơ $x$ này tạo thành một không gian con số chiều $2$ của $\mathbb{F}_2^3$, nên $3$ vectơ trong số đó khác $0$. Đường thẳng đi qua hai điểm bất động là bất động, vì $\phi$ biến đường thẳng đó thành đường thẳng đi qua cùng hai điểm đó. Tương tự, điểm chung của hai đường thẳng bất động là điểm bất động. Bốn điểm $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$, $[1 : 1 : 1]$ là bất động, và không có ba điểm nào trong số đó cùng nằm trên một đường thẳng. Vậy các điểm bất động và các đường thẳng bất động tạo thành một mặt phẳng con theo nghĩa của @def:plax-subplane. Các đường thẳng của mặt phẳng con này có $3$ điểm, nên cấp của nó là $2$.
:::

::: solution exr:fnpl-cyclic-six
1. $2^7 = 128 = 2 \cdot 43 + 42 \equiv -1 \pmod{43}$. Vậy $2^{14} \equiv 1$. Cấp của $2$ chia hết $14$. Cấp đó không phải là $1$, $2$ hay $7$, vì $2 \ne 1$, $4 \ne 1$ và $2^7 \equiv -1$. Vậy cấp là $14$.
2. Quỹ đạo của $0$ là $\{0\}$. Vì $43$ là số nguyên tố, mỗi $i \ne 0$ khả nghịch, và $2^k i = i$ khi và chỉ khi $2^k \equiv 1$. Vậy mỗi quỹ đạo của một phần tử khác $0$ có $14$ phần tử, và $42$ phần tử khác $0$ chia thành $3$ quỹ đạo. Các kích thước là $1, 14, 14, 14$.
3. Ở đây $n = 6$, $v = 43$ và $p = 2$ chia hết $n$. Theo phần 2 của @thm:fnpl-multiplier, một bản tịnh tiến $E$ của $D$ là một hợp của các quỹ đạo. Nhưng $E$ có $7$ phần tử, và các hợp của các quỹ đạo có $0, 1, 14, 15, 28, 29, 42$ hoặc $43$ phần tử. Vậy $D$ không tồn tại. (@ex:fnpl-br-six cho thấy nhiều hơn: hoàn toàn không có mặt phẳng nào cấp $6$.)
:::

::: solution exr:fnpl-rank-coprime
1. Theo @prop:fnpl-matrix, $\det A = \pm (n + 1) n^{n(n + 1)/2}$. Nếu $p$ không chia hết $n (n + 1)$, thì $p$ không chia hết $\det A$. Vậy $\det A \ne 0$ trong $\mathbb{F}_p$, và $A$ có hạng $v$ trên $\mathbb{F}_p$.
2. Mỗi hàng của $A$ có $n + 1$ phần tử $1$, nên $A \mathbf{1} = (n + 1) \mathbf{1} = 0$ trên $\mathbb{F}_p$. Vậy hạng nhiều nhất là $v - 1$. Trên $\mathbb{F}_p$, cũng có $A^{\mathsf T} A = n I + J$. Ở đây $n \equiv -1 \ne 0$. Cho $x$ thuộc hạt nhân của $n I + J$. Nếu cũng có $J x = 0$, thì $n x = 0$, nên $x = 0$. Vậy giao của hạt nhân của $n I + J$ và hạt nhân của $J$ chỉ gồm $0$. Hạt nhân của $J$ có số chiều $v - 1$, nên hạt nhân của $n I + J$ có số chiều nhiều nhất là $1$, và $n I + J$ có hạng ít nhất là $v - 1$. Hạng của một tích nhiều nhất bằng hạng của mỗi thừa số, nên hạng của $A$ ít nhất là $v - 1$.
3. Với $\mathbf{P}^2(\mathbb{F}_2)$, ta có $n + 1 = 3$, nên hạng trên $\mathbb{F}_3$ là $6$. Với $\mathbf{P}^2(\mathbb{F}_3)$, ta có $n + 1 = 4$, nên hạng trên $\mathbb{F}_2$ là $12$. Chương trình tìm được cùng các số này.
:::

::: solution exr:fnpl-conic-seven
1. Viết các điểm thành các hàng của một ma trận. Ba điểm cùng nằm trên một đường thẳng khi và chỉ khi định thức của ba hàng của chúng bằng $0$. Ba vectơ đơn vị cho định thức $\pm 1$. Hai vectơ đơn vị cùng với $[1 : 1 : 1]$ hoặc $[1 : 2 : 3]$ cho $\pm$ một tọa độ của điểm thứ ba, và các tọa độ này khác $0$. Các bộ ba có một vectơ đơn vị cho
$$ \det \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 3 \end{pmatrix} = 1, \quad \det \begin{pmatrix} 0 & 1 & 0 \\ 1 & 1 & 1 \\ 1 & 2 & 3 \end{pmatrix} = -2, \quad \det \begin{pmatrix} 0 & 0 & 1 \\ 1 & 1 & 1 \\ 1 & 2 & 3 \end{pmatrix} = 1 , $$
và không định thức nào trong số đó bằng $0$ trong $\mathbb{F}_7$.
2. Các điểm $[1 : 0 : 0]$, $[0 : 1 : 0]$ và $[0 : 0 : 1]$ cho $a = b = c = 0$. Điểm $[1 : 1 : 1]$ cho $d + e + f = 0$, và $[1 : 2 : 3]$ cho $2 d + 3 e + 6 f = 0$. Thay $f = -d - e$ vào phương trình thứ hai: $-4 d - 3 e = 0$, nên $4 d = -3 e = 4 e$, và $d = e$. Khi đó $f = -2 e = 5 e$. Với $e = 3$, ta được $3 x y + 3 x z + y z = 0$, và mỗi nghiệm là một bội của nghiệm này. Ma trận đối xứng của dạng này có $0$ trên đường chéo và $3/2, 3/2, 1/2$ ngoài đường chéo, nên định thức của ma trận là $2 \cdot \frac{3}{2} \cdot \frac{3}{2} \cdot \frac{1}{2} = \frac{9}{4} \ne 0$. Tập các không điểm của dạng này khác rỗng, nên tập đó là một cônic xạ ảnh (@def:pmap-projective-conic), và theo @thm:pmap-conic-normal-form, tập đó là một cônic theo nghĩa của chương này.
3. Với $z = 0$, phương trình là $3 x y = 0$, với các điểm $[1 : 0 : 0]$ và $[0 : 1 : 0]$. Với $z = 1$, phương trình là $y (3 x + 1) = -3 x$. Với $x = 2$, ta được $3 x + 1 = 0$ nhưng $-3 x \ne 0$, nên không có điểm nào. Với các $x$ khác, ta được $y = -3 x / (3 x + 1)$:
$$ x = 0, 1, 3, 4, 5, 6 \quad \text{cho} \quad y = 0, 1, 4, 5, 3, 2 . $$
Sau khi nhân với vô hướng, cônic có $8$ điểm
$$ [1 : 0 : 0], \ [0 : 1 : 0], \ [0 : 0 : 1], \ [1 : 1 : 1], $$
và
$$ [1 : 6 : 5], \ [1 : 3 : 2], \ [1 : 2 : 3], \ [1 : 5 : 6] . $$
:::

::: solution exr:fnpl-polarity-odd
1. Cho $L$ là tuyệt đối, và đặt $P = \pi(L)$. Khi đó $P \in L$, và $\pi(P) = \pi(\pi(L)) = L$ chứa $P$, nên $P$ là tuyệt đối. Cho $Q \ne P$ là một điểm tuyệt đối trên $L$. Vì $Q \in L = \pi(P)$, phép đối cực cho $P = \pi(\pi(P)) \in \pi(Q)$. Vậy các đường thẳng $\pi(Q)$ và $L$ đều chứa $P$ và $Q$, và $\pi(Q) = L = \pi(P)$. Khi đó $Q = P$, một mâu thuẫn. Vậy $P$ là điểm tuyệt đối duy nhất trên $L$.
2. Cho $X \in L$. Nếu $\pi(X) = L$, thì $X = \pi(L)$ nằm trên $L$, và $L$ là tuyệt đối. Vậy $\pi(X) \ne L$, và $f(X)$ là một điểm của $L$. Đặt $Y = f(X)$. Khi đó $Y \in \pi(X)$, nên $X \in \pi(Y)$. Ngoài ra $X \in L$ và $\pi(Y) \ne L$, nên $f(Y) = L \cap \pi(Y) = X$. Cuối cùng, $f(X) = X$ khi và chỉ khi $X \in \pi(X)$, tức là khi và chỉ khi $X$ là tuyệt đối.
3. Cho $L$ là một đường thẳng không tuyệt đối. Theo phần 2, các điểm không tuyệt đối của $L$ chia thành các cặp $\{X, f(X)\}$. Vậy số điểm tuyệt đối trên $L$ có cùng tính chẵn lẻ với $n + 1$, và số này chẵn. Bây giờ cho $P$ là một điểm tuyệt đối. Đường thẳng $\pi(P)$ là tuyệt đối, vì $\pi(\pi(P)) = P \in \pi(P)$. Cho $M \ne \pi(P)$ là một đường thẳng đi qua $P$. Nếu $M$ là tuyệt đối, thì theo phần 1, điểm tuyệt đối duy nhất của $M$ là $\pi(M)$, nên $\pi(M) = P$ và $M = \pi(P)$. Vậy $M$ không tuyệt đối. Đường thẳng $M$ chứa $P$, nên chứa một số chẵn $\ge 2$ điểm tuyệt đối. $n$ đường thẳng $M$ chỉ cắt nhau tại $P$, và chỉ có $n$ điểm tuyệt đối ngoài $P$. Vậy mỗi đường thẳng $M$ chứa đúng một điểm trong số đó. Do đó một đường thẳng đi qua hai điểm tuyệt đối $P$ và $Q$ không chứa điểm tuyệt đối thứ ba nào. $n + 1$ điểm tuyệt đối là một cung có $n + 1$ điểm, tức là một oval.
:::

::: solution exr:fnpl-polarity-even
1. Nếu một đường thẳng là tuyệt đối, thì theo phần 1 của @exr:fnpl-polarity-odd, đường thẳng đó chứa đúng một điểm tuyệt đối. Nếu đường thẳng đó không tuyệt đối, thì theo phần 2 của bài tập đó, các điểm không tuyệt đối chia thành các cặp. Vì $n + 1$ lẻ, số điểm tuyệt đối trên đường thẳng đó là lẻ, nên ít nhất bằng $1$.
2. $\sum_i a_i = n^2 + n + 1$, là số đường thẳng. Đếm các cặp $(P, L)$ với một điểm tuyệt đối $P \in L$: mỗi điểm trong $n + 1$ điểm tuyệt đối nằm trên $n + 1$ đường thẳng, nên $\sum_i i a_i = (n + 1)^2$. Đếm các bộ ba $(P, Q, L)$ với $P \ne Q$ là các điểm tuyệt đối trên $L$: mỗi cặp có thứ tự nằm trên một đường thẳng, nên $\sum_i i (i - 1) a_i = (n + 1) n$.
3. Từ phần 2, $\sum_i i^2 a_i = n (n + 1) + (n + 1)^2 = (n + 1)(2 n + 1)$. Vậy
$$ \begin{aligned} \sum_i (i - 1)(n + 1 - i) a_i &= (n + 2) \sum_i i a_i - \sum_i i^2 a_i - (n + 1) \sum_i a_i \\ &= (n + 1) \bigl( (n + 2)(n + 1) - (2 n + 1) - (n^2 + n + 1) \bigr) = 0 . \end{aligned} $$
Theo phần 1, mỗi đường thẳng có $1 \le i \le n + 1$, nên mỗi số hạng $(i - 1)(n + 1 - i) a_i$ ít nhất bằng $0$. Tổng bằng $0$, nên mỗi đường thẳng có $i = 1$ hoặc $i = n + 1$. Ngoài ra $\sum_i (i - 1) a_i = (n + 1)^2 - (n^2 + n + 1) = n > 0$, nên có một đường thẳng có $i = n + 1$. Đường thẳng này chứa cả $n + 1$ điểm tuyệt đối.
:::

::: solution exr:fnpl-ovals-five
1. Cho $X_1, \dots, X_5$ là năm điểm không có ba điểm nào cùng nằm trên một đường thẳng. Một dạng $a x^2 + b y^2 + c z^2 + d x y + e x z + f y z$ bằng $0$ tại một điểm theo một phương trình tuyến tính theo $(a, \dots, f)$. Năm phương trình với sáu ẩn có một nghiệm $Q \ne 0$. Cho $S$ là ma trận đối xứng của $Q$, nên $Q(x) = x^{\mathsf T} S x$. Giả sử $S k = 0$ với một $k \ne 0$ nào đó, và đặt $K = [k]$. Với một không điểm $[x]$ của $Q$, ta được $Q(\lambda k + \mu x) = \lambda^2 k^{\mathsf T} S k + 2 \lambda \mu k^{\mathsf T} S x + \mu^2 Q(x) = 0$, nên toàn bộ đường thẳng $K X$ gồm các không điểm của $Q$. Mỗi đường thẳng đi qua $K$ chứa nhiều nhất hai trong các điểm $X_i$, nên có ít nhất ba đường thẳng đi qua $K$ gồm các không điểm. Một đường thẳng $M$ không đi qua $K$ cắt ba đường thẳng đó tại ba điểm đôi một khác nhau. Trên $M$, dạng $Q$ là một dạng toàn phương hai biến có ba không điểm, nên $Q$ bằng $0$ trên toàn bộ $M$. Vậy $Q$ bằng $0$ tại mọi điểm. Nhưng một đa thức khác $0$ có bậc nhiều nhất $2 < 5$ theo mỗi biến không bằng $0$ tại mọi điểm của $\mathbb{F}_5^3$. Vậy $S$ khả nghịch, và tập các không điểm của $Q$ là một cônic xạ ảnh. Theo @thm:pmap-conic-normal-form, tập đó là một cônic theo nghĩa của chương này. Theo @lem:fnpl-five-points, đó là cônic duy nhất đi qua năm điểm đó.

   Bây giờ ta đếm. Điểm thứ nhất có thứ tự có thể được chọn theo $31$ cách, điểm thứ hai theo $30$ cách, và điểm thứ ba nằm ngoài đường thẳng của hai điểm đầu theo $25$ cách. Điểm thứ tư phải nằm ngoài ba đường thẳng của ba điểm đầu, nên có $31 - 15 = 16$ lựa chọn. Sáu đường thẳng đi qua hai trong bốn điểm này phủ $6 \cdot 6 - 4 \cdot 2 - 3 = 25$ điểm: mỗi đỉnh nằm trên ba đường thẳng trong số đó, và mỗi điểm trong ba điểm chéo nằm trên hai đường thẳng. Vậy có $6$ lựa chọn cho điểm thứ năm. Điều này cho $31 \cdot 30 \cdot 25 \cdot 16 \cdot 6 = 2232000$ tập có thứ tự, và $2232000 / 120 = 18600$ tập. Mỗi cônic có $6$ điểm, nên chứa $6$ tập trong số này, và mỗi tập nằm trong đúng một cônic. Vậy có $18600 / 6 = 3100$ cônic.
2. Chương trình tìm được $3100$ oval. Theo @prop:fnpl-conic-oval, một cônic là một oval, và theo @thm:fnpl-segre, mỗi oval là một cônic. Vậy hai số này phải bằng nhau.
:::

::: solution exr:fnpl-lean-six
Bổ đề thứ nhất kiểm tra các bình phương modulo $3$. Trong `ZMod 3`, các bình phương là $0, 1, 1$, nên một tổng hai bình phương bằng $0$ chỉ khi cả hai bình phương đều bằng $0$; `decide` thử cả chín trường hợp. Định lý `six_sq` dùng quy nạp mạnh theo $|z|$. Ta viết $x = 3a$ và $y = 3b$. Khi đó $3(a^2 + b^2) = 2 z^2$, nên $3$ chia hết $z$, và $z = 3c$ cho $a^2 + b^2 = 6 c^2$ với $|c| < |z|$ nếu $z \ne 0$. Định lý `six_not_sum_two_sq` khử mẫu số và áp dụng `six_sq`. Tích các mẫu số khác $0$, và điều này cho mâu thuẫn. Tệp dưới đây đã được kiểm tra bằng Lean 4 và Mathlib, không có lỗi.

```lean
import Mathlib

theorem three_dvd_of_sq_add_sq (x y : ℤ) (h : (3 : ℤ) ∣ x ^ 2 + y ^ 2) :
    (3 : ℤ) ∣ x ∧ (3 : ℤ) ∣ y := by
  have key : ∀ a b : ZMod 3, a ^ 2 + b ^ 2 = 0 → a = 0 ∧ b = 0 := by decide
  have h' : ((x : ZMod 3)) ^ 2 + ((y : ZMod 3)) ^ 2 = 0 := by
    have := (ZMod.intCast_zmod_eq_zero_iff_dvd (x ^ 2 + y ^ 2) 3).2 h
    push_cast at this
    exact this
  obtain ⟨hx, hy⟩ := key _ _ h'
  exact ⟨(ZMod.intCast_zmod_eq_zero_iff_dvd x 3).1 hx,
    (ZMod.intCast_zmod_eq_zero_iff_dvd y 3).1 hy⟩

theorem six_sq (x y z : ℤ) (h : x ^ 2 + y ^ 2 = 6 * z ^ 2) : z = 0 := by
  induction' hn : z.natAbs using Nat.strong_induction_on with n ih
    generalizing x y z
  obtain ⟨⟨a, rfl⟩, ⟨b, rfl⟩⟩ :=
    three_dvd_of_sq_add_sq x y ⟨2 * z ^ 2, by rw [h]; ring⟩
  have h2 : 3 * (a ^ 2 + b ^ 2) = 2 * z ^ 2 := by linarith
  have h3 : (3 : ℤ) ∣ z := by
    have : (3 : ℤ) ∣ 2 * z ^ 2 := ⟨a ^ 2 + b ^ 2, h2.symm⟩
    have hp : Prime (3 : ℤ) := Int.prime_three
    rcases hp.dvd_or_dvd this with h4 | h4
    · norm_num at h4
    · exact hp.dvd_of_dvd_pow h4
  obtain ⟨c, rfl⟩ := h3
  have h5 : a ^ 2 + b ^ 2 = 6 * c ^ 2 := by linarith
  by_contra hz
  have hc : c ≠ 0 := by rintro rfl; simp at hz
  have hlt : c.natAbs < n := by
    rw [← hn, Int.natAbs_mul]
    have : 0 < c.natAbs := Int.natAbs_pos.2 hc
    simp; omega
  exact hc (ih _ hlt a b c h5 rfl)

theorem six_not_sum_two_sq (a b : ℚ) : a ^ 2 + b ^ 2 ≠ 6 := by
  intro h
  have ha := Rat.num_div_den a
  have hb := Rat.num_div_den b
  have hda : (a.den : ℚ) ≠ 0 := by exact_mod_cast a.den_nz
  have hdb : (b.den : ℚ) ≠ 0 := by exact_mod_cast b.den_nz
  have key : ((a.num * b.den : ℤ) : ℚ) ^ 2 + ((b.num * a.den : ℤ) : ℚ) ^ 2
      = 6 * ((a.den * b.den : ℤ) : ℚ) ^ 2 := by
    rw [← ha, ← hb] at h
    field_simp at h
    push_cast
    linear_combination h
  have key' : (a.num * b.den) ^ 2 + (b.num * a.den) ^ 2
      = 6 * ((a.den : ℤ) * b.den) ^ 2 := by
    exact_mod_cast key
  have := six_sq _ _ _ key'
  have : ((a.den : ℤ) * b.den) ≠ 0 := by
    have h1 : (a.den : ℤ) ≠ 0 := by exact_mod_cast a.den_nz
    have h2 : (b.den : ℤ) ≠ 0 := by exact_mod_cast b.den_nz
    exact mul_ne_zero h1 h2
  contradiction
```
:::

::: hint exr:fnpl-blocking
1. Đặt $s = |L \cap B|$. Vì $L$ không nằm trong $B$, có một điểm $X \in L \setminus B$. Mỗi đường thẳng trong $n$ đường thẳng khác đi qua $X$ cắt $B$ tại một điểm nằm ngoài $L$, và các điểm này đôi một khác nhau. Vậy $n + k = |B| \ge s + n$.
2. Cho $\tau_i$ là số đường thẳng cắt $B$ tại $i$ điểm, nên $1 \le i \le k$. Như trong @chk:fnpl-ten, $\sum_i \tau_i = n^2 + n + 1$, $\sum_i i \tau_i = (n + k)(n + 1)$ và $\sum_i i (i - 1) \tau_i = (n + k)(n + k - 1)$. Chứng minh rằng $\sum_i (i - 1)(k - i) \tau_i = n \bigl( (k - 1)^2 - n \bigr)$, và dùng sự kiện mỗi số hạng ít nhất bằng $0$.
3. Viết $\mathbb{F}_{q^2} = \mathbb{F}_q + \theta \mathbb{F}_q$. Một đường thẳng $u \cdot x = 0$ với $u = u' + \theta u''$ chứa mỗi $x \in \mathbb{F}_q^3$ với $u' \cdot x = u'' \cdot x = 0$, và một $x \ne 0$ như vậy tồn tại. Một đường thẳng chứa hai điểm của mặt phẳng con chỉ có $q + 1$ điểm trong mặt phẳng con, nhưng có tất cả $q^2 + 1$ điểm.
:::

::: hint exr:fnpl-unital
1. Điểm $[x]$ nằm trên đường thẳng có tọa độ $(x_1^s, x_2^s, x_3^s)$ khi và chỉ khi $\sum_i x_i^s x_i = 0$.
2. Vì $t^q = t$, ta được $N(t)^s = t^{s^2 + s} = t^{s + 1} = N(t)$, nên $N(t) \in \mathbb{F}_s$. Trên nhóm cyclic $\mathbb{F}_q^\times$ cấp $s^2 - 1$, ánh xạ $N$ là một đồng cấu có hạt nhân gồm $s + 1$ phần tử.
3. Cho $A(c)$ là số cặp $(x_1, x_2)$ với $N(x_1) + N(x_2) = c$. Chứng minh rằng $A(0) = 1 + (s^2 - 1)(s + 1)$. Phép nhân với $\lambda \in \mathbb{F}_q^\times$ nhân tổng với $N(\lambda)$, nên $A(c)$ như nhau với mọi $c \ne 0$. Từ $A(0) + (s - 1) A(c) = s^4$, suy ra $A(c) = s (s^2 - 1)$. Sau đó đếm các vectơ $x \ne 0$ với $x_3 = 0$ và với $x_3 \ne 0$, và chia cho $q - 1$.
:::

::: hint exr:fnpl-cyclic-twelve
Các số $157$, $211$ và $241$ là số nguyên tố. Vậy mỗi quỹ đạo khác $\{0\}$ của $i \mapsto p i$ có số phần tử bằng cấp của $p$. Các cấp này là $52$ với $p = 2$ và $78$ với $p = 3$ modulo $157$, $210$ với $p = 2$ và với $p = 7$ modulo $211$, và $120$ với $p = 3$ và $40$ với $p = 5$ modulo $241$. Để kiểm tra bằng tay một cấp $m$, tính $p^m$ và $p^{m / r}$ với mỗi số nguyên tố $r$ chia hết $m$. Không hợp nào của các quỹ đạo này có $n + 1 = 13$, $15$ hoặc $16$ phần tử. Chỉ cấp $14 = 2 \cdot 7$ bị @thm:fnpl-bruck-ryser loại trừ.
:::

::: hint exr:fnpl-order-three
1. $13 \cdot 12 \cdot 9 \cdot 4 = 5616$: điểm thứ ba nằm ngoài đường thẳng của hai điểm đầu, và điểm thứ tư nằm ngoài ba đường thẳng của ba điểm đầu.
2. Trong chứng minh của @thm:fnpl-small, mỗi điểm và mỗi đường thẳng của $\Pi$ nhận một tên từ $A, B, C, D$, và quan hệ liên thuộc giữa các tên được xác định duy nhất. Vậy một song ánh giữa hai bộ bốn mở rộng thành đúng một ánh xạ của các tên bảo toàn quan hệ liên thuộc.
3. Nhóm này tác động chính quy trên các bộ bốn có thứ tự, nên nhóm có $5616$ phần tử. $|\mathrm{PGL}_3(\mathbb{F}_3)| = (27 - 1)(27 - 3)(27 - 9) / 2 = 5616$.
:::
