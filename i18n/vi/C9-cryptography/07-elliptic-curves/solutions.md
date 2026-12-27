---
title: "Lời giải"
source: content/C9-cryptography/07-elliptic-curves/solutions.md
source_hash: "a5ee4d79"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eccp-opening
1. Ta có $166^2 = 27556 = 27 \cdot 1019 + 43$, và $2^3 - 3 \cdot 2 + 41 = 43$.
2. Điểm $Q = (0, 0)$ có cấp 2, nên $kQ = O$ với $k$ chẵn. Khi đó bên nhận trả lời $O$, và kẻ tấn công biết được $k \equiv 0 \pmod 2$.
3. Phần 4 của @prop:eccp-invalid-curve dùng tính chất nhóm của $E$ có cấp nguyên tố. Với đối thừa số 4, nhóm $E(\mathbb{F}_p)$ có cấp $4n$, và một điểm thỏa mãn phương trình có thể có cấp 2 hoặc 4. Khi đó câu trả lời $kQ$ cho điểm đó cho biết $k \bmod 2$ hoặc $k \bmod 4$. Bên nhận cũng phải kiểm tra $nQ = O$, như phép kiểm tra đầy đủ đối với khóa công khai đã làm, hoặc chỉ dùng các khóa là bội của 4.
:::

::: answer chk:eccp-edwards
1. Ta có $1^2 + 0^2 = 1 = 1 + d \cdot 1 \cdot 0$. Theo @eq:eccp-edwards-add, ta có $2(1, 0) = \bigl(0/1, (0 - 1)/1\bigr) = (0, -1)$, và $4(1, 0) = (0, -1) + (0, -1) = \bigl(0/1, (1 - 0)/1\bigr) = (0, 1)$. Vậy điểm $(1, 0)$ có cấp 4.
2. Với $y = 1$, phương trình cho $x^2 + 1 = 1 + 34x^2$, nên $33x^2 = 0$. Vì $33 \ne 0$ trong $\mathbb{F}_{1019}$, ta có $x = 0$. Trong trường hợp tổng quát, cùng bước này chỉ cần $d \ne 1$.
3. Mỗi chữ số tốn một phép nhân đôi của @eq:eccp-xdbl và một phép cộng của @eq:eccp-xadd-proj, dù chữ số đó có giá trị nào. Bắt đầu từ $R_0 = O$ và $R_1 = P$, một số vô hướng 255 bit tốn 255 phép nhân đôi và 255 phép cộng.
:::

::: answer chk:eccp-endomorphisms
1. Quy tắc @eq:eccp-wnaf cho, từ phải sang trái, các chữ số $0, 0, 0, -3, 0, 0, 0, 0, 0, 0, 1$. Vậy $1000 = 2^{10} - 3 \cdot 2^3$, như với $w = 3$. Bảng chứa $P, 3P, 5P, 7P$. Vòng lặp gặp hai chữ số khác 0: vòng lặp bắt đầu với $P$ cho chữ số cao nhất, rồi thực hiện một phép trừ $3P$. Một vòng lặp bắt đầu từ $O$ sẽ đếm hai phép cộng.
2. Một phần tử $\beta \ne 1$ với $\beta^3 = 1$ có cấp 3 trong $\mathbb{F}_p^\times$, nên 3 chia hết $p - 1$. Với $p \equiv 2 \pmod 3$, ánh xạ $x \mapsto x^3$ là một song ánh của $\mathbb{F}_p$, vì $\gcd(3, p - 1) = 1$. Khi đó $\beta = 1$ là căn bậc ba duy nhất của 1, và ánh xạ $(x, y) \mapsto (\beta x, y)$ là ánh xạ đồng nhất.
3. Các giá trị $c_1 = 37 \cdot 500/1039 \approx 17.8$ và $c_2 = 15 \cdot 500/1039 \approx 7.2$ được làm tròn thành 18 và 7. Khi đó $(k_1, k_2) = (500, 0) - 18(22, -15) - 7(15, 37) = (-1, 11)$. Thật vậy, $-1 + 11 \cdot 140 = 1539 = 1039 + 500$, và chương trình tìm được $500G = -G + 11\,\phi(G) = (741, 317)$.
:::

::: answer chk:eccp-anomalous
1. Đẳng thức $p + 1 - t = p$ đúng khi và chỉ khi $t = 1$. Vậy điều kiện cố định một giá trị của $t$, và $t = 1$ nằm trong khoảng Hasse $\lvert t \rvert \le 2\sqrt{p}$.
2. Trước bước cuối, thuật toán nhân đôi các điểm $j\tilde{P}$ với $1 \le j < p$ và cộng $\tilde{P}$ vào $j\tilde{P}$ với $2 \le j \le p - 2$. Vì $\tilde{P}$ có cấp $p$, các điểm này không phải là $O$ hay $\pm\tilde{P}$, và không điểm nào có $\tilde{y} = 0$, vì cấp $p$ là số lẻ. Vậy các mẫu số $x_2 - x_1$ và $2y_1$ nguyên tố cùng nhau với $p$. Bước tới $pP$ cộng $P$ vào $S$ với $\tilde{S} = -\tilde{P}$. Ở bước đó, hiệu $x_S - x_1$ chia hết cho $p$, và phần 3 đọc $t(pP)$ từ hiệu này thay cho một phép chia.
3. Nếu $pP \in E(p^2)$, thì $v_p(t(pP)) \ge 2$, nên $p^2$ chia hết $x_S - x_1$ và $\psi_P = 0$. Theo phần 1, ta có $t(pQ) \equiv k\,t(pP) \equiv 0 \pmod{p^2}$, nên cũng có $\psi_Q = 0$. Thương $0/0$ không cho kết quả, và bước 6 lấy một phép nâng mới.
:::

::: answer chk:eccp-mov
1. Ta có $13 \equiv -1 \pmod 7$, nên $13 \not\equiv 1$ và $13^2 \equiv 1$, và $k = 2$. Định lý áp dụng được, vì $7 \ne 13$ và $7 \nmid 12$. Tiếp theo, ta có $11 \equiv 1 \pmod 5$, nên $k = 1$. Định lý không áp dụng được, vì $5 \mid 10$. Phần 2 sẽ khẳng định $E[5] \subseteq E(\mathbb{F}_{11})$, nhưng $E[5]$ có 25 điểm còn $E(\mathbb{F}_{11})$ có 10 điểm.
2. Giả thiết này được dùng hai lần. Trong phần 1, giả thiết loại trừ $E[n] \subseteq E(\mathbb{F}_p)$ thông qua @prop:isog-roots-of-unity. Trong phần 2, giả thiết cho phép ta giải $s(p - 1) \equiv c \pmod n$. Để có một ví dụ, lấy đường cong $y^2 = x^3 - x$ trên $\mathbb{F}_7$ và $n = 2$, với $P = (0, 0)$. Khi đó $E[2] = \{O, (0, 0), (1, 0), (-1, 0)\}$ nằm trong $E(\mathbb{F}_7)$, nên $E[2] \cap E(\mathbb{F}_7)$ không phải là $\langle P \rangle$.
3. Phần tử $\zeta$ nằm trong $\mu_{17}$, và $1019 = 60 \cdot 17 - 1$, nên $\zeta^{1019} = \zeta^{-1}$. Ánh xạ $z \mapsto z^{1019}$ giữ cố định $\mathbb{F}_{1019}$ và biến $i$ thành $i^{1019} = -i$, vì $1019 \equiv 3 \pmod 4$. Vậy $\zeta^{-1}$ là số liên hợp $498 - 885i = 498 + 134i$. Thật vậy, $498^2 + 885^2 \equiv 1 \pmod{1019}$.
:::

::: answer chk:eccp-pairings
1. Viết $Q = aP$ và $R = bP$. Tính song tuyến tính cho $\hat{e}(Q, R) = \hat{e}(P, P)^{ab} = \hat{e}(R, Q)$.
2. Trên $\langle P \rangle$, mọi giá trị đều là $e_n(aP, bP) = e_n(P, P)^{ab} = 1$. Vậy phép kiểm tra $e_n(X, Y) = e_n(P, Z)$ đúng với mọi bộ ba, và câu trả lời của phép kiểm tra không mang thông tin.
3. Mỗi bên sẽ cần một ánh xạ $e$ của bốn điểm với $e(aP, bP, cP, dP) = e(P, P, P, P)^{abcd}$, và sẽ nâng giá trị tại ba điểm của các bên khác lên lũy thừa bằng số bí mật của mình. Một cặp ghép chỉ kết hợp hai điểm. Từ $\hat{e}(bP, cP)$ và $dP$, một bên vẫn cần $\hat{e}(P, P)^{bcd}$, và cặp ghép không cho một ánh xạ từ $\mathbb{G}_T \times \mathbb{G}$ vào $\mathbb{G}_T$ để tính giá trị này.
:::

::: answer chk:eccp-ibe
1. Ta có $d_{bob} = 50P$, và $50 = 2 \cdot 17 + 16$ với $16 \equiv -1 \pmod{17}$, nên $d_{bob} = -P = (568, -136) = (568, 883)$. Mặt nạ là $V \oplus m$, và hai byte đầu của mặt nạ là $\texttt{5438} \oplus \texttt{6869} = \texttt{3c51}$.
2. Khóa của tên đó là $s \cdot \beta(bP) = \beta(abP)$. Để đưa ra khóa này, thuật toán $\mathcal{B}$ sẽ cần $abP$, giá trị Diffie-Hellman tính toán của $aP$ và $bP$. Với $abP$, thuật toán $\mathcal{B}$ có thể tìm ngay $\hat{e}(abP, cP) = \hat{e}(P, P)^{abc}$, nhưng $\mathcal{B}$ không biết $abP$.
3. Theo @eq:eccp-bls12, ta có $p - \chi = (\chi - 1)^2(\chi^4 - \chi^2 + 1)/3 = \frac{(\chi - 1)^2}{3} \cdot r = hr$. Vì $\chi \equiv 1 \pmod 3$, số $h$ là một số nguyên.
:::

::: answer chk:eccp-isogenies
1. Ở đây $a = -1$, $b = 0$ và $x_0 = 1$, nên $v = 3 - 1 = 2$. Đường cong ảnh là $E' : y^2 = x^3 - 11x - 14$. Khi đó $4 \cdot (-11)^3 + 27 \cdot (-14)^2 = -5324 + 5292 = -32$, và $j = 1728 \cdot (-5324)/(-32) = 287496 = 66^3$. Modulo 1019, giá trị này là 138, tức là giá trị $H(0)$ của @ex:eccp-cgl.
2. Một đường cong có ba nhóm con cấp 2. Một trong ba nhóm con đó là hạt nhân của đẳng giống đối ngẫu của bước cuối, và bước có hạt nhân đó là bước quay lui. Vậy còn lại hai lựa chọn, và một bit chọn giữa hai lựa chọn này. Hạt nhân của bước quay lui được sinh bởi điểm $(r_0, 0)$, trong đó $r_0 = X(x_1)$ là ảnh của nghiệm tiếp theo $x_1$ của đường cong cũ.
3. Một số nguyên $[m_0]$ có bậc $m_0^2$ (@prop:isog-deg-n), là một số chính phương. Nhưng $\deg \alpha = 2^{3 + 4} = 2^7$ không phải là số chính phương, vì 7 là số lẻ.
:::

## Bài tập

::: solution exr:eccp-double
Trước hết, ta có $166^2 = 27556 = 27 \cdot 1019 + 43$ và $2^3 - 3 \cdot 2 + 41 = 43$, nên $G$ nằm trên đường cong. Hệ số góc của tiếp tuyến là $\lambda = (3 \cdot 2^2 - 3)/(2 \cdot 166) = 9/332$. Thuật toán Euclid cho $1019 = 3 \cdot 332 + 23$, $332 = 14 \cdot 23 + 10$, $23 = 2 \cdot 10 + 3$ và $10 = 3 \cdot 3 + 1$. Phép thế ngược cho
$$ 1 = 7 \cdot 10 - 3 \cdot 23 = 7 \cdot 332 - 101 \cdot 23 = 310 \cdot 332 - 101 \cdot 1019 , $$
nên $1/332 = 310$, và $\lambda = 9 \cdot 310 = 2790 \equiv 752$. Khi đó $x_3 = 752^2 - 2 \cdot 2 = 565504 - 4$. Vì $565504 = 554 \cdot 1019 + 978$, ta có $x_3 = 974$. Tiếp theo, $y_3 = 752(2 - 974) - 166$. Ở đây $-972 \equiv 47$ và $752 \cdot 47 = 35344 = 34 \cdot 1019 + 698$, nên $y_3 = 698 - 166 = 532$. Để kiểm tra, ta có $532^2 = 283024 \equiv 761$. Với $974 \equiv -45$, vế phải là $-91125 + 135 + 41 = -90949 \equiv 761$, vì $90 \cdot 1019 = 91710$.
:::

::: solution exr:eccp-edwards-identity
Ta dùng tổng của @eq:eccp-edwards-add ở những chỗ tổng này xác định. Với $d$ không chính phương, tổng luôn xác định, theo @thm:eccp-edwards-complete. Với $(0, 1) + (x, y)$, cả hai mẫu số đều bằng $1 + 0 = 1$, và tổng là $(0 \cdot y + 1 \cdot x, 1 \cdot y - 0 \cdot x) = (x, y)$. Với $(x, y) + (-x, y)$, tọa độ thứ nhất là $(xy - yx)/(1 - dx^2y^2) = 0$. Tọa độ thứ hai là $(y^2 + x^2)/(1 + dx^2y^2)$, và giá trị này bằng 1 theo @eq:eccp-edwards. Vậy tổng là $(0, 1)$.

Điểm gấp đôi của $(x, y)$ là $\bigl(2xy/(1 + dx^2y^2), (y^2 - x^2)/(1 - dx^2y^2)\bigr)$. Điểm này bằng $(0, 1)$ chỉ khi $xy = 0$. Nếu $x = 0$, thì $y^2 = 1$; điểm $(0, 1)$ là phần tử trung hòa, và $2(0, -1) = (0, 1/1) = (0, 1)$. Nếu $y = 0$, thì $x = \pm 1$ và $2(\pm 1, 0) = (0, -1) \ne (0, 1)$. Vậy $(0, -1)$ là điểm duy nhất có cấp 2.
:::

::: solution exr:eccp-degree-1021
Bậc nhúng là cấp $k$ của $1019 \equiv -2$ trong $(\mathbb{Z}/1021)^\times$, và $k$ chia hết $1020$. Phương pháp bình phương lặp, mà chương trình thực hiện lại, cho
$$ (-2)^{20} = 2^{20} = 1048576 \equiv 9 , \qquad (-2)^{68} \equiv 802 , \qquad (-2)^{170} \equiv 1020 \equiv -1 , $$
và do đó $(-2)^{340} = \bigl((-2)^{170}\bigr)^2 \equiv 1$. Vì vậy $k$ chia hết $340 = 2^2 \cdot 5 \cdot 17$. Nếu $k$ là một ước thật sự của 340, thì $k$ chia hết $340/2 = 170$, $340/5 = 68$ hoặc $340/17 = 20$. Ba giá trị ở trên đều khác 1, nên $k = 340$. Ta đã cần các lũy thừa với số mũ 20, 68, 170 và 340.
:::

::: solution exr:eccp-invalid-count
(a) Tập $\{3, 5, 7, 11\}$ có tổng 26 và tích $1155 \ge 1021$. Ta chứng minh rằng một tập có tổng không vượt quá 25 có tích nhỏ hơn 1021. Gọi $q$ là số nguyên tố lớn nhất của tập, nên $q \le 23$. Phần còn lại là một tập các số nguyên tố nhỏ hơn $q$ có tổng không vượt quá $25 - q$.

- Trường hợp $q = 23$: phần còn lại có tổng không vượt quá 2, và tích không vượt quá $23 \cdot 2 = 46$.
- Trường hợp $q = 19$: phần còn lại có tổng không vượt quá 6, và tập tốt nhất là $\{2, 3\}$, với tích $114$.
- Trường hợp $q = 17$: phần còn lại có tổng không vượt quá 8, và tập tốt nhất là $\{3, 5\}$, với tích $255$.
- Trường hợp $q = 13$: phần còn lại có tổng không vượt quá 12, và tập tốt nhất là $\{2, 3, 7\}$, với tích $546$.
- Trường hợp $q = 11$: phần còn lại có tổng không vượt quá 14, và tập tốt nhất là $\{2, 5, 7\}$, với tích $770$.
- Trường hợp $q \le 7$: tích không vượt quá $2 \cdot 3 \cdot 5 \cdot 7 = 210$.

Vậy tổng nhỏ nhất là 26. Một lần tìm kiếm của chương trình xác nhận rằng $\{3, 5, 7, 11\}$ là tập duy nhất có tổng 26 và tích ít nhất là 1021. Các đường cong của @ex:eccp-invalid-curve có các điểm với bốn cấp này.

(b) Điểm này cho $r = k \bmod 1001$. Vì $0 \le k < 1021$, khóa là $r$ hoặc $r + 1001$, và trường hợp thứ hai chỉ xảy ra khi $r < 20$. Một phép nhân $rG$, đem so sánh với $K$, sẽ quyết định khóa là số nào. Với khóa 437, chỉ có một ứng viên, vì $437 + 1001 > 1020$.
:::

::: solution exr:eccp-montgomery-proof
Viết $D = (u_1 - u_2)^2$, $s = u_1 + u_2$ và $q = u_1u_2$. Vì $P \ne \pm Q$, hai điểm có tọa độ $u$ khác nhau, nên $D \ne 0$.

(a) Hệ số góc của dây cung là $\lambda = (v_2 - v_1)/(u_2 - u_1)$, và $Bv_j^2 = f(u_j)$. Vậy $B\lambda^2 = \bigl(f(u_1) + f(u_2) - 2Bv_1v_2\bigr)/D$, và @eq:eccp-montgomery-add cho $u(P + Q) = B\lambda^2 - A - s = (S - 2Bv_1v_2)/D$. Với $P - Q = P + (-Q)$, ta thay $v_2$ bằng $-v_2$.

(b) Ta có $u_1^3 + u_2^3 = s^3 - 3qs$ và $u_1^2 + u_2^2 = s^2 - 2q$, nên $f(u_1) + f(u_2) = s^3 - 3qs + As^2 - 2Aq + s$. Ngoài ra $(A + s)D = (A + s)(s^2 - 4q) = As^2 - 4Aq + s^3 - 4qs$. Hiệu của hai biểu thức là $S = qs + 2Aq + s = s(q + 1) + 2Aq$. Tiếp theo,
$$ (u_1^2 + Au_1 + 1)(u_2^2 + Au_2 + 1) = q^2 + Aqs + s^2 - 2q + A^2q + As + 1 , $$
và $f(u_1)f(u_2)$ bằng $q$ nhân với biểu thức này. Khai triển $S^2 = s^2(q + 1)^2 + 4Aqs(q + 1) + 4A^2q^2$. Trong $S^2 - 4f(u_1)f(u_2)$, các số hạng chứa $A$ triệt tiêu, và
$$ S^2 - 4f(u_1)f(u_2) = s^2\bigl((q + 1)^2 - 4q\bigr) - 4q(q^2 - 2q + 1) = (q - 1)^2(s^2 - 4q) = (u_1u_2 - 1)^2 D . $$
Theo (a), ta có $u(P + Q)\,u(P - Q) = (S^2 - 4B^2v_1^2v_2^2)/D^2 = \bigl(S^2 - 4f(u_1)f(u_2)\bigr)/D^2 = (u_1u_2 - 1)^2/D$, và đó là @eq:eccp-xadd.

(c) Vì $2P \ne O$, ta có $v \ne 0$. Hệ số góc của tiếp tuyến là $\lambda = f'(u)/(2Bv)$, nên $B\lambda^2 = f'(u)^2/(4Bv^2) = f'(u)^2/(4f(u))$. Khi đó $u(2P) = B\lambda^2 - A - 2u = \bigl(f'(u)^2 - 4(A + 2u)f(u)\bigr)/(4f(u))$. Bây giờ $f'(u)^2 = 9u^4 + 12Au^3 + (4A^2 + 6)u^2 + 4Au + 1$ và $4(A + 2u)f(u) = 8u^4 + 12Au^3 + (4A^2 + 8)u^2 + 4Au$. Hiệu là $u^4 - 2u^2 + 1 = (u^2 - 1)^2$, và $4f(u) = 4u(u^2 + Au + 1)$.

(d) Trên đường cong của @fig:eccp-ladder, ta có $A = -33$ và $u(P) = 72$. Chương trình tìm được $(72^2 - 1)^2/\bigl(4 \cdot 72(72^2 - 33 \cdot 72 + 1)\bigr) \equiv 503 = u(2P)$. Với $2P + P = 3P$ và $2P - P = P$, chương trình tìm được $u(3P)\,u(P) = 310 \cdot 72 \equiv 921$ và $\bigl((503 \cdot 72 - 1)/(503 - 72)\bigr)^2 \equiv 921$. Cả hai công thức đều không chứa $B$.
:::

::: solution exr:eccp-supersingular-proof
Gọi $a = p + 1 - \#E(\mathbb{F}_p)$ là vết. Theo @def:ecff-supersingular, ta có $p \mid a$, và theo @thm:ecff-hasse, ta có $\lvert a \rvert \le 2\sqrt{p}$. Với $p \ge 5$, ta có $2\sqrt{p} < p$, vì $p > 4$. Vậy $\lvert a \rvert < p$, do đó $a = 0$ và $\#E(\mathbb{F}_p) = p + 1$.

Cho $n > 2$ là một số nguyên tố với $n \mid p + 1$. Khi đó $n \ne p$, vì $p \nmid p + 1$. Nếu $n \mid p - 1$, thì $n$ chia hết $(p + 1) - (p - 1) = 2$, và điều này sai. Vậy bậc nhúng khác 1. Vì $n$ chia hết $(p - 1)(p + 1) = p^2 - 1$, bậc nhúng bằng 2.
:::

::: solution exr:eccp-ddh-pairing
Với đầu vào $(P, X, Y, Z)$, bộ phân biệt $\mathcal{D}$ tính $\hat{e}(X, Y)$ và $\hat{e}(P, Z)$, trả về 1 nếu hai giá trị này bằng nhau và trả về 0 trong trường hợp ngược lại. Đặt $g = \hat{e}(P, P)$, có cấp $n$. Viết $X = aP$, $Y = bP$ và $Z = cP$. Theo tính song tuyến tính, hai giá trị là $g^{ab}$ và $g^c$, và hai giá trị bằng nhau khi và chỉ khi $c \equiv ab \pmod n$.

Trong thế giới thật, $c = ab$, nên $\mathcal{D}$ trả về 1 với xác suất 1. Trong thế giới ngẫu nhiên, $c$ có phân phối đều trong $\mathbb{Z}/n$ và độc lập với $a$ và $b$. Với mỗi cặp $a, b$ cố định, có đúng một giá trị của $c$ cho kết quả 1, nên $\mathcal{D}$ trả về 1 với xác suất $1/n$. Lợi thế của @def:dlgc-ddh là hiệu $1 - 1/n$. Bộ phân biệt tính hai cặp ghép, mỗi cặp ghép tốn $O(\log n)$ phép toán trong $\mathbb{F}_{p^k}$ theo thuật toán Miller.
:::

::: solution exr:eccp-joux-proof
Phần 1. Theo tính song tuyến tính, ta có $\hat{e}(bP, cP)^a = (\hat{e}(P, P)^{bc})^a = \hat{e}(P, P)^{abc}$. Cùng phép tính đó cho $\hat{e}(aP, cP)^b$ và $\hat{e}(aP, bP)^c$.

Phần 2. Thuật toán $\mathcal{B}$ nhận $(q, \mathbb{G}, \mathbb{G}_T, P, \hat{e}, aP, bP, cP)$, chạy $\mathcal{E}$ trên đúng đầu vào này, và trả về kết quả của $\mathcal{E}$. Trong cuộc trao đổi khóa, thuật toán $\mathrm{Gen}$ tạo ra nhóm, và các bên lấy $a, b, c$ độc lập và phân phối đều trong $\mathbb{Z}/q$. Những gì $\mathcal{E}$ thấy là kết quả của $\mathrm{Gen}$ cùng với $aP, bP, cP$. Vậy đầu vào của $\mathcal{B}$ trong @def:eccp-bdh có cùng phân phối với những gì $\mathcal{E}$ thấy, và các câu trả lời đúng trùng nhau: $K = \hat{e}(P, P)^{abc}$. Do đó $\mathrm{Adv}_{\mathrm{BDH}}(\mathcal{B}) = \varepsilon$. Thời gian chạy của $\mathcal{B}$ bằng thời gian chạy của $\mathcal{E}$, cộng với thời gian sao chép đầu vào.
:::

::: solution exr:eccp-bf-malleable
(a) Kẻ tấn công lấy một tên $id^*$ tùy ý và hai thông điệp khác nhau $m_0, m_1$, và nhận được $c^* = (U, V)$. Gọi $\Delta$ là một xâu $n$ bit khác 0. Kẻ tấn công hỏi bản giải mã của $(U, V \oplus \Delta)$ dưới tên $id^*$. Bản mã này khác $c^*$. Câu trả lời là $V \oplus \Delta \oplus H_2(\hat{e}(d_{id^*}, U)) = m_b \oplus \Delta$. Kẻ tấn công cộng thêm $\Delta$, được $m_b$, và trả về số $b'$ với $m_{b'} = m_b$. Khi đó $\Pr[b' = b] = 1$, và lợi thế là $\lvert 1 - \frac12 \rvert = \frac12$.

(b) Mặt nạ là $\texttt{3c51}$, theo câu hỏi tự kiểm tra của @sec:eccp-ibe. Vậy Bob đọc được $\texttt{5439} \oplus \texttt{3c51} = \texttt{6868}$, tức là `hh`. Một bit bị lật của $V$ làm lật bit cuối của `i`.

(c) Nhờ tính đối xứng và tính song tuyến tính, ta có $\hat{e}(U, Q_{id})^s = \hat{e}(rP, Q_{id})^s = \hat{e}(Q_{id}, sP)^r = g_{id}^r$. Vậy cơ quan cấp khóa tìm được phần tử mặt nạ từ $U$, $H_1(id)$ và $s$, và đọc được $m = V \oplus H_2(g_{id}^r)$.
:::

::: solution exr:eccp-square-d
(a) Vì $c^2 = d$, ta có
$$ x_2^2 + y_2^2 = \frac{1}{dy_1^2} + \frac{1}{dx_1^2} = \frac{x_1^2 + y_1^2}{dx_1^2y_1^2} = \frac{1 + dx_1^2y_1^2}{dx_1^2y_1^2} , $$
theo @eq:eccp-edwards cho $(x_1, y_1)$. Ngoài ra $1 + dx_2^2y_2^2 = 1 + d/(d^2x_1^2y_1^2) = (dx_1^2y_1^2 + 1)/(dx_1^2y_1^2)$. Hai vế bằng nhau, nên $(x_2, y_2) \in E_d$. Khi đó $dx_1x_2y_1y_2 = d x_1y_1 \cdot \bigl(-1/(c^2x_1y_1)\bigr) = -1$, và $1 + dx_1x_2y_1y_2 = 0$.

(b) Điểm $(1/(cy_1), 1/(cx_1))$ nằm trên $E_d$ theo cùng phép tính, vì chỉ có bình phương của các tọa độ xuất hiện. Với điểm này, ta có $dx_1x_2y_1y_2 = +1$, nên $1 - dx_1x_2y_1y_2 = 0$.

(c) Lấy $c = 2$. Chương trình kiểm tra rằng $(2, 605)$ nằm trên $E_4$. Ở đây $2 \cdot 605 = 1210 \equiv 191$ và $1/191 = 1003$, vì $191 \cdot 1003 = 188 \cdot 1019 + 1$. Ngoài ra $1/4 = 255$, vì $4 \cdot 255 = 1020$. Vậy hai điểm là $(1003, 764)$ và $(1003, 255)$. Chương trình tìm được $dx_1x_2y_1y_2 = 1018 = -1$ với điểm thứ nhất và $1$ với điểm thứ hai.

(d) Chứng minh đã đi tới $d = \bigl((x_1 + \varepsilon y_1)/(x_1y_1(x_2 + y_2))\bigr)^2$, hoặc cùng biểu thức đó với các dấu trừ, tức là một số chính phương. Với $d$ không chính phương, đây là một mâu thuẫn. Với $d = c^2$, đây hoàn toàn không phải là một mâu thuẫn, và (a) và (b) cho thấy các cặp điểm như vậy tồn tại.
:::

::: solution exr:eccp-glv-proof
Dàn $\Lambda$ chứa $(n, 0)$ và $(0, n)$, nên dàn có hạng 2, và một hình cầu chỉ chứa hữu hạn điểm của dàn. Vậy $v_1$ và $v_2$ tồn tại.

(a) Các vectơ $v_2 \pm v_1$ không phải là bội của $v_1$, nên $\lvert v_2 \pm v_1 \rvert \ge \lvert v_2 \rvert$. Bình phương lên, ta được $\pm 2 v_1 \cdot v_2 + \lvert v_1 \rvert^2 \ge 0$ với cả hai dấu, nên $2\lvert v_1 \cdot v_2 \rvert \le \lvert v_1 \rvert^2$. Giả sử có $w \in \Lambda$ không phải là một tổ hợp nguyên của $v_1, v_2$. Viết $w = xv_1 + yv_2$ với $x, y$ thực. Trừ đi các bội nguyên của $v_1$ và $v_2$, ta được $w' \in \Lambda$ với $\lvert x \rvert, \lvert y \rvert \le \frac12$, và $w' \ne 0$. Nếu $y = 0$, thì $w' = xv_1$ ngắn hơn $v_1$, và điều này sai. Nếu $y \ne 0$, thì $w'$ không phải là bội của $v_1$, nên $\lvert w' \rvert \ge \lvert v_2 \rvert$. Nhưng
$$ \lvert w' \rvert \le \lvert x \rvert \lvert v_1 \rvert + \lvert y \rvert \lvert v_2 \rvert \le \tfrac12(\lvert v_1 \rvert + \lvert v_2 \rvert) \le \lvert v_2 \rvert , $$
trong đó bất đẳng thức thứ nhất là ngặt nếu $x \ne 0$, vì $v_1$ và $v_2$ không song song. Nếu $x = 0$ thì $\lvert w' \rvert \le \frac12 \lvert v_2 \rvert$. Trong cả hai trường hợp, $\lvert w' \rvert < \lvert v_2 \rvert$. Đây là một mâu thuẫn, nên $v_1, v_2$ là một cơ sở. Chỉ số của một dàn trong $\mathbb{Z}^2$ là giá trị tuyệt đối của định thức của một cơ sở, nên $\lvert v_1 \rvert \lvert v_2 \rvert \sin\theta = n$, trong đó $\theta$ là góc giữa hai vectơ. Vì $\lvert \cos\theta \rvert = \lvert v_1 \cdot v_2 \rvert/(\lvert v_1 \rvert \lvert v_2 \rvert) \le \lvert v_1 \rvert/(2\lvert v_2 \rvert) \le \frac12$, ta được $\sin\theta \ge \sqrt{3}/2$ và $\lvert v_1 \rvert \lvert v_2 \rvert \le 2n/\sqrt{3}$.

(b) Với $(a, b) \in \Lambda$, ta có $a \equiv -b\lambda \pmod n$, nên $a^2 - ab + b^2 \equiv b^2(\lambda^2 + \lambda + 1) \equiv 0 \pmod n$. Với $(a, b) \ne 0$, ta có $a^2 - ab + b^2 = (a - b/2)^2 + 3b^2/4 > 0$, nên giá trị này ít nhất là $n$. Ngoài ra $\lvert ab \rvert \le (a^2 + b^2)/2$, nên $a^2 - ab + b^2 \le \frac32(a^2 + b^2)$. Do đó $\lvert v \rvert^2 \ge 2n/3$ với mọi $v \in \Lambda$ khác 0, nói riêng với $v_1$.

(c) Theo (a) và (b), ta có $\lvert v_2 \rvert \le (2n/\sqrt{3})/\sqrt{2n/3} = 2n/\sqrt{2n} = \sqrt{2n}$, và $\lvert v_1 \rvert \le \lvert v_2 \rvert$. Phép làm tròn để lại $(k_1, k_2) = (c_1 - \lfloor c_1 \rceil)v_1 + (c_2 - \lfloor c_2 \rceil)v_2$, trong đó $\lfloor c \rceil$ là số nguyên gần nhất. Độ dài của vectơ này không vượt quá $(\lvert v_1 \rvert + \lvert v_2 \rvert)/2 \le \sqrt{2n}$, và $\lvert k_1 \rvert$ và $\lvert k_2 \rvert$ không vượt quá độ dài đó. Trong @ex:eccp-glv-toy, ta có $v_1 \cdot v_2 = -225$ và $2 \cdot 225 \le 709$. Các cận trở thành $709 \ge 2 \cdot 1039/3 \approx 692.7$ và $\sqrt{709 \cdot 1594} \approx 1063.1 \le 2 \cdot 1039/\sqrt{3} \approx 1199.7$.
:::

::: solution exr:eccp-modified-pairing-proof
(a) Vì $i \in \mathbb{F}_{p^2}$, ánh xạ $\phi$ biến các điểm có tọa độ trong $\mathbb{F}_{p^2}$ thành các điểm như vậy, và điểm $\phi(x, y)$ nằm trên $E$ theo phép tính trước @prop:eccp-modified-pairing. Ánh xạ $(x, y) \mapsto (-x, iy)$ tuyến tính và khả nghịch, nên ánh xạ này biến đường thẳng thành đường thẳng. Cùng với $\phi(O) = O$, ánh xạ biến các đường thẳng đứng đi qua $O$ thành các đường thẳng đứng. Một đường thẳng cắt $E$ tại ba điểm, tính cả bội, và $\phi$ giữ nguyên các giao điểm này, vì $\phi$ biến đường cong lên chính nó. Theo luật dây cung và tiếp tuyến, $P_1 + P_2 + P_3 = O$ khi và chỉ khi ba điểm nằm trên một đường thẳng. Vậy $\phi(P_1 + P_2) = \phi(P_1) + \phi(P_2)$, và $\phi$ có ánh xạ ngược là $\phi^3$. Cuối cùng, $\phi(\phi(x, y)) = \phi(-x, iy) = (x, i^2y) = (x, -y) = -(x, y)$.

(b) Điểm $P = (x, y)$ có cấp lẻ $n > 2$, nên $y \ne 0$, vì các điểm có $y = 0$ có cấp 2. Nếu $iy$ nằm trong $\mathbb{F}_p$, thì $i = iy/y$ sẽ nằm trong $\mathbb{F}_p$, nhưng $-1$ không phải là số chính phương modulo $p \equiv 3 \pmod 4$. Vậy $\phi(P) \notin E(\mathbb{F}_p)$, và nói riêng $\phi(P) \notin \langle P \rangle$. Ngoài ra $n\phi(P) = \phi(nP) = O$. Vì $n \mid p + 1$, ta có $n \ne p$. Vì $\gcd(p - 1, p + 1) = 2$ và $n$ lẻ, ta có $n \nmid p - 1$. Ngoài ra $p > 3$, vì $3 + 1 = 4$ không có ước nguyên tố lẻ. Vậy $\phi$ là một ánh xạ biến dạng, và @thm:eccp-mov áp dụng được cho $P$.

(c) Với $a, b \in \mathbb{Z}$, ta có $\hat{e}(aP, bP) = e_n(aP, b\,\phi(P)) = e_n(P, \phi(P))^{ab}$, theo tính song tuyến tính của $e_n$ và vì $\phi$ là một đồng cấu. Biểu thức này song tuyến tính theo cả hai đối số và đối xứng theo hai đối số đó. Theo (b), điểm $T = \phi(P)$ nằm trong $E[n] \setminus \langle P \rangle$. Vậy theo phần 3 của @thm:eccp-mov, ánh xạ $R \mapsto e_n(R, T)$ là đơn ánh trên $\langle P \rangle$, và $\hat{e}(P, P) \ne 1$. Cấp của $\hat{e}(P, P)$ chia hết số nguyên tố $n$, nên cấp đó bằng $n$. Vì $n \nmid p - 1$ và $n \mid p^2 - 1$, bậc nhúng bằng 2, và phần 3 của định lý cho $\mu_n \subseteq \mathbb{F}_{p^2}^\times$.
:::

::: solution exr:eccp-degree-count
(a) Ta có $n_{\min} = p - 2\sqrt{p} + 1 = (\sqrt{p} - 1)^2$. Vậy $n_{\min}^{k + 1} > p^k$ có nghĩa là $p(1 - x)^{2(k + 1)} > 1$ với $x = 1/\sqrt{p}$. Vì $0 < 1 - x < 1$ và $2(k + 1) \le 14$, bất đẳng thức Bernoulli cho $(1 - x)^{2(k + 1)} \ge (1 - x)^{14} \ge 1 - 14x$. Vậy vế trái ít nhất là $p - 14\sqrt{p} = \sqrt{p}(\sqrt{p} - 14) \ge 15 > 1$, vì $\sqrt{p} \ge 15$.

(b) Một số nguyên tố $n \ne p$ của khoảng có bậc $k$ thì chia hết $p^k - 1$. Nếu $p^k - 1$ có $k + 1$ ước nguyên tố có cỡ ít nhất là $n_{\min}$, tính cả bội, thì $p^k - 1 \ge n_{\min}^{k + 1} > p^k$. Vậy $p^k - 1$ có nhiều nhất là $k$ ước như vậy. Với $k = 1$, số nguyên tố $n$ sẽ chia hết $p - 1$ với $n \ge n_{\min} > (p - 1)/2$. Bất đẳng thức cuối tương đương với $(\sqrt{p} - 1)(\sqrt{p} - 3) > 0$. Khi đó $n = p - 1$, là số chẵn lớn hơn 2, nên không phải là số nguyên tố. Với $k = 2, \dots, 6$, ta được nhiều nhất là $2 + 3 + 4 + 5 + 6 = 20$ số nguyên tố.

(c) Với $p = 1019$, khoảng là $957 \le n \le 1083$. Không ước nguyên tố nào trong danh sách nằm trong khoảng này: các ước đó nhỏ hơn hoặc bằng 509, hoặc lớn hơn hoặc bằng 1301. Vậy không số nguyên tố nào của khoảng có bậc không vượt quá 6. Điều này phù hợp với @fig:eccp-degrees, trong đó bậc nhỏ nhất là 12, với $n = 1033$. Ở đây cận 20 của (b) còn xa mới chặt.
:::

::: solution exr:eccp-cgl-mirror
Thứ tự của chương trình cho $r_1 = 1$ và $r_2 = -1$ ở điểm xuất phát. Vậy bước đầu của một xâu bắt đầu bằng 0 có hạt nhân $\{O, (1, 0)\}$, và bước đầu của một xâu bắt đầu bằng 1 có hạt nhân $\{O, (-1, 0)\}$.

(a) Theo phần 1 của @prop:eccp-cgl, hạt nhân $K$ của một đường đi $\phi = \phi_s \cdots \phi_1$ là nhóm cyclic cấp $2^s$. Nhóm $K$ chứa hạt nhân của $\phi_1$, có cấp 2, nên hạt nhân này là nhóm con cấp 2 duy nhất của $K$. Hạt nhân này là $\{O, (x_0, 0)\}$ với $x_0 = \pm 1$.

(b) Theo @prop:isog-deg-n, ta có $E_0[2^s] \cong (\mathbb{Z}/2^s)^2$. Cố định một điểm $e$ cấp 2. Ánh xạ $R \mapsto 2^{s - 1}R$ biến $E_0[2^s]$ lên $E_0[2]$, nên $e = 2^{s - 1}h$ với một điểm $h$ nào đó có cấp $2^s$. Trong tọa độ, $h = (a, b)$ với $a$ hoặc $b$ lẻ, chẳng hạn $a$. Khi đó $h$ và $h' = (0, 1)$ tạo thành một cơ sở, vì định thức $a$ khả nghịch modulo $2^s$. Một điểm $g = xh + yh'$ thỏa mãn $2^{s - 1}g = e$ khi và chỉ khi $x$ lẻ và $y$ chẵn. Có $2^{s - 1} \cdot 2^{s - 1} = 4^{s - 1}$ điểm như vậy, và tất cả đều có cấp $2^s$. Một nhóm con cyclic cấp $2^s$ chứa điểm $e$ có $2^{s - 1}$ phần tử sinh, tất cả đều thuộc tập này, và hai nhóm con như vậy không có chung phần tử sinh. Vậy có $4^{s - 1}/2^{s - 1} = 2^{s - 1}$ nhóm con như vậy.

(c) Theo (a) và (b), các hạt nhân nằm trong một tập gồm $2 \cdot 2^{s - 1} = 2^s$ nhóm con. Theo phần 1 của @prop:eccp-cgl, $2^s$ xâu có độ dài $s$ cho $2^s$ hạt nhân khác nhau. Vậy mỗi nhóm con của tập là hạt nhân của đúng một đường đi.

(d) Gọi $\phi : E_0 \to E$ là đường đi của xâu $0w$, có độ dài $s$ và hạt nhân $K$. Tự đẳng cấu $[i](x, y) = (-x, iy)$ biến $(1, 0)$ thành $(-1, 0)$, nên $[i]K$ là nhóm cyclic cấp $2^s$ có điểm cấp 2 là $(-1, 0)$. Theo (c), nhóm này là hạt nhân của đường đi $\psi : E_0 \to E'$ của một xâu $m'$, và $m'$ bắt đầu bằng 1. Đẳng giống $\phi[i]^{-1}$ có hạt nhân $[i]K = \ker \psi$. Mọi bước đều tách được, vì mỗi hạt nhân có số điểm bằng bậc. Theo @lem:isog-factor, ta có $\phi[i]^{-1} = \lambda\psi$ với một đẳng giống $\lambda : E' \to E$. So sánh bậc, ta được $\deg \lambda = 1$, nên $\hat{\lambda}\lambda = [1]$ và $\lambda$ là một đẳng cấu. Do đó $j(E) = j(E')$, tức là $H(0w) = H(1w')$ với $m' = 1w'$.
:::

::: solution exr:eccp-sidh-torsion
(a) Vì $\alpha$ tách được, $\ker \alpha$ có $D$ điểm (@thm:isog-kernel-degree). Một điểm của $E[N] \cap \ker \alpha$ có cấp chia hết cả $N$ và $D$, nên điểm đó là $O$. Ngoài ra $N\alpha(R) = \alpha(NR) = O$ với $R \in E[N]$. Vậy $\alpha$ biến $E[N]$ một cách đơn ánh vào $E_A[N]$. Theo @prop:isog-deg-n, cả hai nhóm đều có $N^2$ điểm, nên ánh xạ là một song ánh, và ảnh của một cơ sở là một cơ sở. Với $R = xP_B + yQ_B$, ta có $\alpha(R) = x\,\alpha(P_B) + y\,\alpha(Q_B)$.

(b) Theo phần 5 của @thm:isog-weil-properties và phần 1 của @thm:isog-dual, ta có
$$ e_N(\alpha P_B, \alpha Q_B) = e_N(P_B, \hat{\alpha}\alpha Q_B) = e_N(P_B, DQ_B) = e_N(P_B, Q_B)^D . $$

(c) Đặt $\beta = \alpha - \alpha'$, một phần tử của $\operatorname{Hom}(E, E_A)$, và giả sử $\beta \ne 0$. Đồng cấu $\beta$ triệt tiêu $E[N]$, là hạt nhân của ánh xạ tách được $[N]$. Theo @lem:isog-factor, ta có $\beta = \lambda[N]$ với $\lambda \ne 0$, nên $\deg \beta = N^2 \deg \lambda \ge N^2$. Theo @prop:isog-deg-quadratic, ta có $\deg \beta = \deg \alpha + \deg \alpha' + B(\alpha, -\alpha')$, và $B(\alpha, -\alpha')^2 \le 4D^2$. Vậy $\deg \beta \le 4D$, trái với $N^2 > 4D$. Do đó $\beta = 0$.

(d) Trong SIDH, hai số $D = \ell_A^{e_A}$ và $N = \ell_B^{e_B}$ nguyên tố cùng nhau, và có cỡ xấp xỉ nhau. Vậy $N^2 > 4D$ đúng, và các điểm được công bố xác định đẳng giống bí mật $\alpha$ trong số mọi đẳng giống bậc $D$ từ $E$ tới $E_A$. Khi đó các điểm này cũng xác định hạt nhân $\langle R_A \rangle$ của $\alpha$. Phần (c) không cho một phương pháp hiệu quả để tìm $\alpha$. Việc khôi phục có thể làm hiệu quả là kết quả của năm 2022 [@nistir8545, Mục 3.4].
:::

::: solution exr:eccp-fermat-quotient
(a) Theo định lý Fermat, $a^{p - 1} \equiv 1 \pmod p$, nên $q(a)$ được xác định. Nếu $a \equiv a' \pmod{p^2}$, thì $a^{p - 1} \equiv a'^{p - 1} \pmod{p^2}$, và $q(a) = q(a')$. Viết $a^{p - 1} \equiv 1 + p\,q(a)$ và $b^{p - 1} \equiv 1 + p\,q(b) \pmod{p^2}$. Tích của hai lũy thừa này là $1 + p(q(a) + q(b)) \pmod{p^2}$, nên $q(ab) \equiv q(a) + q(b) \pmod p$.

(b) Theo định lý nhị thức, $(a + pc)^{p - 1} \equiv a^{p - 1} + (p - 1)a^{p - 2}pc \equiv a^{p - 1} - pca^{p - 2} \pmod{p^2}$. Vì $a^{p - 2} \equiv 1/a \pmod p$, ta được $q(a + pc) \equiv q(a) - c/a$. Khi $c$ chạy qua $0, \dots, p - 1$, giá trị này nhận mọi giá trị modulo $p$. Với $p = 5$, ta có $q(2) = 3$ và $q(7) = 0$. Với $p = 1019$, chương trình tìm được $q(2) = 724$ và $q(1021) = 214 = 724 - 1/2$.

(c) Cố định đường cong nâng $E$, và cho $P$ và $P'$ là hai phép nâng của $\tilde{P}$ trên đường cong đó. Khi đó $R = P' - P$ nằm trong $E(p)$, và $t(pR) \equiv p\,t(R) \pmod{p^5}$ có định giá ít nhất là 2. Theo @thm:tors-filtration, ta có $t(pP') \equiv t(pP) + t(pR) \equiv t(pP) \pmod{p^2}$, nên $\psi_P$ chỉ phụ thuộc vào $\tilde{P}$. Cấp $p$ của nhóm được dùng hai lần. Lần thứ nhất, phép nhân với $p$ đưa mọi phép nâng vào $E(p)$. Lần thứ hai, cùng phép nhân đó triệt tiêu $E(p)/E(p^2)$, một nhóm cấp $p$, nên cách chọn phép nâng không còn ảnh hưởng. Với $\mathbb{F}_p^\times$, hạt nhân của phép rút gọn là $1 + p\mathbb{Z}$ modulo $p^2$, và ánh xạ $1 + pc \mapsto c$ đồng nhất hạt nhân này với nhóm cộng của $\mathbb{F}_p$. Để đưa $a$ vào hạt nhân này, ta nâng $a$ lên lũy thừa bậc $p - 1$, bằng cấp của nhóm. Trên hạt nhân, phép nâng lũy thừa này tác động như $(1 + pc)^{p - 1} \equiv 1 - pc$, một song ánh, vì $p - 1$ nguyên tố cùng nhau với $p$. Vậy sự mơ hồ của phép nâng vẫn còn, như (b) cho thấy.

(d) Cho $h$ là một đồng cấu như vậy. Với mọi $a$, ta có $(p - 1)h(a) = h(a^{p - 1}) = h(1) = 0$ trong $\mathbb{F}_p$. Vì $p - 1 \equiv -1$ khả nghịch trong $\mathbb{F}_p$, ta có $h(a) = 0$. Vậy không có phép chuyển cộng tính kiểu này cho $\mathbb{F}_p^\times$. Trên một đường cong, phép chuyển như vậy cần một nhóm cấp $p$, và đó là trường hợp dị thường.
:::

::: solution exr:eccp-anomalous-compute
Phép thử `TestSmartExercise` của gói tính lại các số này. Modulo $1019^2$, @eq:eccp-lift cho $A \equiv 156931$ và $B \equiv 767340$, và hai số này rút gọn thành 5 và 33. Chương trình tìm được $S \equiv (358690, 85389)$ và $T \equiv (606834, 730108)$. Khi đó $x_S - x_1 = 358688 = 352 \cdot 1019$ và $y_1 - y_S \equiv 414$, nên $\psi_P = 352/414 = 55$. Ngoài ra $x_T - x_2 = 606305 = 595 \cdot 1019$ và $y_2 - y_T \equiv 11$, nên $\psi_Q = 595/11 = 332$. Vậy $k = 332/55 = 321$ trong $\mathbb{F}_{1019}$, và `Mul` xác nhận $321\tilde{P} = (529, 515)$.

Đường cong nâng không phải là đường cong của @ex:eccp-anomalous, vì $A$ bằng $156931$ chứ không phải $63183$. Trên mỗi đường cong nâng, $\psi$ là một đồng cấu từ $\tilde{E}(\mathbb{F}_{1019}) \cong \mathbb{Z}/1019$ vào $\mathbb{F}_{1019}$, theo (c) của @exr:eccp-fermat-quotient. Hai đồng cấu khác 0 như vậy sai khác nhau một thừa số trong $\mathbb{F}_{1019}^\times$, ở đây là $364/55 = 266$. Thừa số này triệt tiêu trong thương $\psi_Q/\psi_P$. Trong cả hai trường hợp, ta có $y_1 - y_S \equiv 414 = 2 \cdot 207$, vì $\tilde{S} = -\tilde{P}$.
:::

::: solution exr:eccp-lean
```lean
example {F : Type*} [Field F] [DecidableEq F] (W : WeierstrassCurve.Affine F)
    (h : Nat.card W.Point = 1021) : IsAddCyclic W.Point := by
  have : Fact (Nat.Prime 1021) := ⟨by norm_num⟩
  exact isAddCyclic_of_prime_card h
```
Dòng đầu tiên chứng minh 1021 là số nguyên tố bằng `norm_num` và đưa kết quả này thành một instance. Bổ đề `isAddCyclic_of_prime_card` nói rằng một nhóm cộng có lực lượng là một số nguyên tố thì là nhóm cyclic. Bổ đề tìm cấu trúc nhóm của `W.Point` từ Mathlib, và giả thiết `h` cho lực lượng. Chứng minh đã được kiểm tra bằng Lean và Mathlib. Một chứng minh thứ hai dùng `isAddCyclic_of_card_dvd_prime` với `h ▸ dvd_rfl`.
:::
