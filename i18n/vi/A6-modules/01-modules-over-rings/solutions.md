---
title: Lời giải
source: content/A6-modules/01-modules-over-rings/solutions.md
source_hash: "0d1cc487"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lmod-concrete
1. Không: $3 \cdot 1 = 3 \neq 0$ trong $\mathbb{Z}/6$, nên $3$ không triệt tiêu $\mathbb{Z}/6$. Có: $3$ triệt tiêu $\mathbb{Z}/3 \oplus \mathbb{Z}/3$, nên đó là một $\mathbb{Z}/3$-môđun, một mặt phẳng trên $\mathbb{F}_3$.
2. Trị riêng duy nhất là $2$, và các vectơ riêng của nó sinh ra $\langle e_1 \rangle$. Vậy các môđun con là $0$, $\langle e_1 \rangle$ và $\mathbb{Q}^2$.
3. Không. Các tích là $\begin{pmatrix} 1 & 2 \\ 0 & 2 \end{pmatrix}$ và $\begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$, nên hai ma trận không giao hoán.
:::

::: answer chk:lmod-left
1. $1 - g + g^2 + g - g^2 + g^3 = 1 + g^3 = 2$, vì $g^3 = 1$.
2. Các đường thẳng của $\mathbb{F}_2^2$ là $\langle e_1 \rangle$, $\langle e_2 \rangle$ và $\langle e_1 + e_2 \rangle$. Ma trận $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ biến $e_2$ thành $e_1 + e_2$, và $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ biến $e_1 + e_2$ thành $e_1$. Vậy chỉ có $\langle e_1 \rangle$ là môđun con, và các môđun con là $0$, $\langle e_1 \rangle$ và $\mathbb{F}_2^2$.
3. Một đồng cấu $D$ sẽ phải thỏa $D(x \cdot 1) = x D(1)$. Nhưng $D(x) = 1$ còn $xD(1) = 0$.
:::

::: answer chk:lmod-right
1. $\begin{pmatrix} a & b \\ 0 & 0 \end{pmatrix}\begin{pmatrix} p & q \\ r & s \end{pmatrix} = \begin{pmatrix} ap + br & aq + bs \\ 0 & 0 \end{pmatrix}$, nên tập này đóng với phép nhân bên phải. Nhưng $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} a & b \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ a & b \end{pmatrix}$, nên nó không phải là một iđêan trái.
2. $i * j = ji = -k$.
3. Một môđun trái trên $M_2(k)$, qua $AX$, và một môđun phải trên $M_3(k)$, qua $XB$. Tích $BX$ với $B \in M_3(k)$ không xác định.
:::

::: answer chk:lmod-carry-over
1. $\operatorname{Ann}(e_1)$ là tập các ma trận $\begin{pmatrix} 0 & b \\ 0 & d \end{pmatrix}$, và $\operatorname{Ann}(e_2)$ là tập các ma trận $\begin{pmatrix} a & 0 \\ 0 & 0 \end{pmatrix}$.
2. Không. Với $\varphi = \mathrm{id}$ trên $M = k^2$ và $r = E_{11}$, ánh xạ $m \mapsto E_{11}m$ không phải là đồng cấu, vì $E_{11}(E_{12}e_2) = e_1$ trong khi $E_{12}(E_{11}e_2) = 0$.
3. Ánh xạ là một đồng cấu khi và chỉ khi $r$ giao hoán với mọi phần tử của $\mathbb{H}$, tức là $r \in \mathbb{R}$, tâm của $\mathbb{H}$.
:::

::: answer chk:lmod-endomorphisms
1. $\operatorname{End}_\mathbb{Z}(\mathbb{Z}/12) \cong \mathbb{Z}/12$, theo @thm:lmod-end-of-r. Các phần tử lũy đẳng của nó là $0$, $1$, $4$ và $9$.
2. $M_2(k)^{\mathrm{op}}$, vành này đẳng cấu với $M_2(k)$ qua phép chuyển vị.
3. Tâm hóa tử là tập các ma trận khối $\operatorname{diag}(B, c)$ với $B \in M_2(k)$ và $c \in k$. Một ma trận như vậy lũy đẳng khi $B^2 = B$ và $c \in \{0, 1\}$. Vậy $B$ là $0$, $I$, hoặc một phép chiếu hạng $1$ lên một đường thẳng dọc theo một đường thẳng khác, và $c$ là $0$ hoặc $1$.
:::

::: answer chk:lmod-quivers
1. Ma trận có hạng $1$, nên biểu diễn là $P_1 \oplus S_1 \oplus S_2$.
2. Các đường đi là $e_1$, $e_2$, $e_3$, $a : 1 \to 2$, $b : 2 \to 3$ và $ba$. Vậy $\dim kQ = 6$.
3. $kA_2e_1$ có cơ sở $e_1$ và $a$. Khi đó $V_1 = e_1(kA_2e_1) = ke_1$ và $V_2 = ka$, và mũi tên biến $e_1$ thành $a$. Vậy đó là $P_1$.
:::

::: answer chk:lmod-free
1. Một đẳng cấu $\mathbb{Z}^2 \cong \mathbb{Z}^3$ sẽ cho các ma trận với $AB = I_2$ và $BA = I_3$. Rút gọn modulo $2$ cho điều tương tự trên $\mathbb{F}_2$, nên $\mathbb{F}_2^2 \cong \mathbb{F}_2^3$, điều này sai.
2. $v_5 = v_{2 \cdot 2 + 1}$ có chỉ số lẻ. Vậy $s_1t_1(v_5) = s_1(0) = 0$ và $s_2t_2(v_5) = s_2(v_2) = v_5$.
3. $A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & s_1 & s_2 \end{pmatrix}$ và $B = \begin{pmatrix} 1 & 0 \\ 0 & t_1 \\ 0 & t_2 \end{pmatrix}$. Khi đó $AB = I_2$ và $BA = I_3$ theo @eq:lmod-cuntz.
:::

## Bài tập

::: solution exr:lmod-z6-z4
1. $n = \operatorname{lcm}(6, 4) = 12$. Vậy $M$ là một $\mathbb{Z}/12$-môđun.
2. $2M = \{0, 2, 4\} \oplus \{0, 2\}$, có $6$ phần tử.
3. $2a = 0$ trong $\mathbb{Z}/6$ cho $a \in \{0, 3\}$, và $2b = 0$ trong $\mathbb{Z}/4$ cho $b \in \{0, 2\}$. Vậy có $4$ phần tử như vậy.
:::

::: solution exr:lmod-nilpotent
1. $A^2 = \begin{pmatrix} 1 - 1 & -1 + 1 \\ 1 - 1 & -1 + 1 \end{pmatrix} = 0$.
2. $A(x, y) = (x - y, x - y)$, nên $\ker A = \operatorname{im} A = \langle (1, 1) \rangle$. Một môđun con là đường thẳng thì được sinh bởi một vectơ riêng, và trị riêng duy nhất là $0$. Vậy các môđun con là $0$, $\langle (1, 1) \rangle$ và $\mathbb{Q}^2$.
3. Lấy $b_2 = e_1$ và $b_1 = Ab_2 = (1, 1)$, và cho $Q$ là ma trận có các cột $b_1$, $b_2$. Khi đó $Q^{-1}AQ = N$. Vậy $P = Q^{-1} = \begin{pmatrix} 0 & 1 \\ 1 & -1 \end{pmatrix}$, và $m \mapsto Pm$ là một đẳng cấu $V_A \to V_N$, vì $PA = NP$.
:::

::: solution exr:lmod-left-ideals
1. Các hàng của $BA$ là các tổ hợp tuyến tính của các hàng của $A$, nên chúng nằm trong $W$. Mỗi hàng trong hai hàng có thể là một vectơ bất kỳ của $W$, nên $\dim L_W = 2\dim W$.
2. Cho $L$ là một iđêan trái và $W$ là bao tuyến tính của các hàng của mọi ma trận của nó, khi đó $L \subseteq L_W$. Nếu $A \in L$ có hàng $w$ ở vị trí hàng thứ $i$, thì $E_{1i}A$ có hàng thứ nhất là $w$ và hàng thứ hai là $0$, còn $E_{2i}A$ có hàng thứ hai là $w$ và hàng thứ nhất là $0$. Các ma trận này nằm trong $L$, và tổng của chúng cho toàn bộ $L_W$. Vậy $L = L_W$, và $\dim L = 2$ buộc $\dim W = 1$.
3. Mỗi đường thẳng của $\mathbb{F}_2^2$ cho một iđêan, nên có $3$ iđêan.
:::

::: solution exr:lmod-matrices-bimodule
Các tiên đề là các quy tắc của đại số ma trận, và $(AX)B = A(XB)$ là tính kết hợp. Tập các ma trận có cột cuối bằng $0$ là một môđun con trái, vì cột cuối của $AX$ bằng $A$ nhân với cột cuối của $X$. Với $n \geq 2$, nó không phải là một song môđun con: nếu $B$ đổi chỗ cột đầu và cột cuối, thì cột cuối của $XB$ là cột đầu của $X$.
:::

::: solution exr:lmod-transpose-op
1. Phép chuyển vị có tính cộng, là song ánh và giữ nguyên $I$. Phần tử ở vị trí $(i, j)$ của $(BA)^{\mathsf{T}}$ là $\sum_k b_{jk}a_{ki}$, và phần tử ở vị trí $(i, j)$ của tích của $A^{\mathsf{T}}$ và $B^{\mathsf{T}}$ trong $M_n(R^{\mathrm{op}})$ là $\sum_k a_{ki} * b_{jk} = \sum_k b_{jk}a_{ki}$. Vậy $(A * B)^{\mathsf{T}} = A^{\mathsf{T}}B^{\mathsf{T}}$ trong $M_n(R^{\mathrm{op}})$.
2. $k^{\mathrm{op}} = k$ vì $k$ giao hoán.
3. Đặt $A \cdot u = uA^{\mathsf{T}}$. Khi đó $(AB) \cdot u = uB^{\mathsf{T}}A^{\mathsf{T}} = A \cdot (B \cdot u)$. Ánh xạ $u \mapsto u^{\mathsf{T}}$ biến $uA^{\mathsf{T}}$ thành $Au^{\mathsf{T}}$, nên nó là một đẳng cấu lên môđun các cột.
:::

::: solution exr:lmod-end-zn
1. Các $\mathbb{Z}$-đồng cấu của $\mathbb{Z}/n$ chính là các $\mathbb{Z}/n$-đồng cấu của nó, nên @thm:lmod-end-of-r cho $(\mathbb{Z}/n)^{\mathrm{op}} = \mathbb{Z}/n$. Trực tiếp hơn, $\varphi$ là $m \mapsto ma$ với $a = \varphi(1)$.
2. $e^2 = e$ nghĩa là $n \mid e(e - 1)$. Vì $\gcd(e, e - 1) = 1$, đặt $a = \gcd(n, e)$ và $b = \gcd(n, e - 1)$; khi đó $n = ab$ với $\gcd(a, b) = 1$. Ngược lại, với $n = ab$ và $\gcd(a, b) = 1$, định lý phần dư Trung Hoa cho đúng một $e$ với $e \equiv 0 \bmod a$ và $e \equiv 1 \bmod b$. Mỗi lũy thừa nguyên tố của $n$ thuộc về $a$ hoặc thuộc về $b$, nên có $2^r$ phần tử lũy đẳng.
3. $60 = 4 \cdot 3 \cdot 5$ cho $8$ phần tử lũy đẳng: $0, 1, 16, 21, 25, 36, 40, 45$. Hạng tử $e\mathbb{Z}/60$ là $\mathbb{Z}/b$, trong đó $b$ là tích của các lũy thừa nguyên tố mà theo modulo chúng ta có $e \equiv 1$. Vậy $16$ cho $\mathbb{Z}/15 \oplus \mathbb{Z}/4$, $21$ cho $\mathbb{Z}/20 \oplus \mathbb{Z}/3$, $25$ cho $\mathbb{Z}/12 \oplus \mathbb{Z}/5$, còn $36$, $40$ và $45$ cho đúng ba phân tích đó với các hạng tử theo thứ tự ngược lại, và $0$ và $1$ cho $0 \oplus \mathbb{Z}/60$ và $\mathbb{Z}/60 \oplus 0$.
:::

::: solution exr:lmod-c2-modules
1. $v_+ = \frac12(v + Tv)$ có $Tv_+ = v_+$, và $v_- = \frac12(v - Tv)$ có $Tv_- = -v_-$, vì $T^2 = I$. Vậy $V$ là tổng của các không gian riêng ứng với $1$ và $-1$, và tổng này là trực tiếp.
2. $T$ đồng dạng với $I$, với $-I$ hoặc với $\operatorname{diag}(1, -1)$, tùy theo số chiều của hai không gian riêng. Đây là ba môđun không đẳng cấu với nhau.
3. $T^2 = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} = I$ trên $\mathbb{F}_2$. Đường thẳng bất biến duy nhất của nó là $\langle e_1 \rangle$, vì $Te_2 = e_1 + e_2$ và $T(e_1 + e_2) = e_2$. Vậy $V$ không phải là tổng của hai đường thẳng. Phần 1 không còn đúng vì $\frac12$ không tồn tại trong $\mathbb{F}_2$.
:::

::: solution exr:lmod-quaternion-op
Phép liên hợp có tính cộng, là song ánh, giữ nguyên $1$, và $\overline{pq} = \bar q\,\bar p = \bar p * \bar q$. Vậy nó là một đẳng cấu $\mathbb{H} \to \mathbb{H}^{\mathrm{op}}$. Với một môđun phải, $(pq) \cdot m = m\bar q\,\bar p = p \cdot (q \cdot m)$. Trên môđun phải $\mathbb{H}$, $i \cdot m = m\bar i = -mi$; chẳng hạn $i \cdot j = -ji = k$.
:::

::: solution exr:lmod-ibn-op
Theo @prop:lmod-iso-matrices, $R^m \cong R^n$ cho các ma trận trên $R$ với $AB = I_m$ và $BA = I_n$. Phép tính của @exr:lmod-transpose-op vẫn đúng cho ma trận chữ nhật, nên trên $R^{\mathrm{op}}$ các ma trận chuyển vị thỏa $B^{\mathsf{T}}A^{\mathsf{T}} = I_m$ và $A^{\mathsf{T}}B^{\mathsf{T}} = I_n$. Vậy $(R^{\mathrm{op}})^n \cong (R^{\mathrm{op}})^m$. Cùng bước đó, đi từ $R^{\mathrm{op}}$ trở về $(R^{\mathrm{op}})^{\mathrm{op}} = R$, cho chiều ngược lại. Các $R$-môđun phải là các $R^{\mathrm{op}}$-môđun trái, nên số cơ sở bất biến cho môđun phải là cùng một điều kiện.
:::

::: solution exr:lmod-rotation-c3
1. Một môđun con khác $0$ và $\mathbb{R}^2$ là một đường thẳng mà $T$ biến vào chính nó, tức là một đường thẳng sinh bởi một vectơ riêng thực. Đa thức đặc trưng của $T$ là $x^2 + x + 1$, và đa thức này không có nghiệm thực.
2. Các trị riêng là $\omega = e^{2\pi i/3}$ và $\bar\omega$, với các vectơ riêng $(1, -i)$ và $(1, i)$. Các môđun con là $0$, $\mathbb{C}(1, -i)$, $\mathbb{C}(1, i)$ và $\mathbb{C}^2$.
3. Các tự đồng cấu là các ma trận giao hoán với $T$. Vì $T$ không phải là một ma trận vô hướng, chúng là các ma trận $aI + bT$, và $\mathbb{R}[T] \cong \mathbb{R}[x]/(x^2 + x + 1) \cong \mathbb{C}$, một trường.
:::

::: solution exr:lmod-compute-pairs
Hàm `CommutingPairClasses(2)` của gói chương trình trả về $88$ cặp và $28$ lớp. Bằng tay: hai ma trận vô hướng giao hoán với cả $16$ ma trận, và mỗi ma trận trong $14$ ma trận còn lại có tâm hóa tử số chiều $2$, gồm $4$ phần tử. Vậy có $2 \cdot 16 + 14 \cdot 4 = 88$ cặp. Ta cũng có thể đếm các lớp bằng tay. Cố định $A_1$ sai khác một phép liên hợp, trong số $0$, $I$, $N$, $I + N$, $\operatorname{diag}(1, 0)$ và ma trận đồng hành $C$ của $x^2 + x + 1$. Với $A_1 = 0$ và $A_1 = I$, $A_2$ là một ma trận bất kỳ sai khác một phép liên hợp, nên mỗi trường hợp cho $6$ lớp. Với bốn ma trận còn lại, tâm hóa tử có $4$ phần tử, và các phần tử khả nghịch của tâm hóa tử giữ cố định từng phần tử đó qua phép liên hợp, nên mỗi trường hợp cho $4$ lớp. Tổng cộng có $6 + 6 + 4 \cdot 4 = 28$ lớp.
:::

::: solution exr:lmod-lean-units
Các tích là $E_{12}E_{21} = E_{11}$ và $E_{21}E_{12} = E_{22}$, và chúng khác nhau ở phần tử tại vị trí $(1, 1)$. Cả hai ma trận đều có các phần tử trong $\mathbb{Z}$ và chỉ có bốn phần tử, nên Lean có thể tính chúng, và `decide` đóng mục tiêu:

```lean
example : Matrix.single (0 : Fin 2) (1 : Fin 2) (1 : ℤ) * Matrix.single 1 0 1 ≠
    Matrix.single 1 0 1 * Matrix.single 0 1 1 := by
  decide
```

Một chứng minh chỉ rõ phần tử đó: giả sử hai tích bằng nhau, lấy phần tử tại vị trí $(0, 0)$ của cả hai vế, rồi rút gọn. Vế trái cho $1$ còn vế phải cho $0$.

```lean
example : Matrix.single (0 : Fin 2) (1 : Fin 2) (1 : ℤ) * Matrix.single 1 0 1 ≠
    Matrix.single 1 0 1 * Matrix.single 0 1 1 := by
  intro h
  have := congrFun (congrFun h 0) 0
  simp [Matrix.mul_apply, Matrix.single] at this
```

Cả hai chứng minh đã được kiểm tra với Mathlib.
:::

::: solution exr:lmod-end-right
Cho $\varphi$ là một tự đồng cấu của $R_R$, và đặt $a = \varphi(1)$. Khi đó $\varphi(r) = \varphi(1 \cdot r) = \varphi(1)r = ar$, nên $\varphi = \lambda_a$, và mỗi $\lambda_a$ là một đồng cấu vì $\lambda_a(rs) = ars = \lambda_a(r)s$. Lại có $\lambda_a\lambda_b(r) = abr = \lambda_{ab}(r)$, nên thứ tự được giữ nguyên. Các tự đồng cấu tác động từ bên trái còn các vô hướng tác động từ bên phải, nên chúng không vướng vào nhau; với một môđun trái, cả hai đều tác động từ bên trái, và sự đảo thứ tự xuất hiện. Nếu $R$ giao hoán thì $R^{\mathrm{op}} = R$ và cả hai định lý đều nói rằng $\operatorname{End}_R(R) \cong R$.
:::

::: solution exr:lmod-t2-summands
1. Với $e = \begin{pmatrix} a & b \\ 0 & d \end{pmatrix}$, điều kiện $e^2 = e$ cho $a^2 = a$, $d^2 = d$ và $b(a + d) = b$. Vậy các phần tử lũy đẳng là $0$, $I$, $\begin{pmatrix} 1 & b \\ 0 & 0 \end{pmatrix}$ và $\begin{pmatrix} 0 & b \\ 0 & 1 \end{pmatrix}$ với $b$ bất kỳ.
2. $Re_{11}$ là tập các ma trận $\begin{pmatrix} a & 0 \\ 0 & 0 \end{pmatrix}$, một bản sao của môđun con $\langle e_1 \rangle$ của môđun các cột. $Re_{22}$ là tập các ma trận $\begin{pmatrix} 0 & b \\ 0 & d \end{pmatrix}$, một bản sao của toàn bộ môđun các cột $k^2$. Vì $e_{11} + e_{22} = 1$, ta có ${}_RR = Re_{11} \oplus Re_{22}$.
3. Theo @thm:lmod-end-of-r, các phần tử lũy đẳng của $\operatorname{End}_R(R)$ là các ánh xạ $r \mapsto re$ với $e$ là các phần tử lũy đẳng của $R$. Với $e = \begin{pmatrix} 1 & b \\ 0 & 0 \end{pmatrix}$, $N = Re$ là tập các ma trận $\begin{pmatrix} x & xb \\ 0 & 0 \end{pmatrix}$ và $K = R(1 - e) = Re_{22}$. Vậy các cách phân tích là ${}_RR = Re \oplus Re_{22}$, mỗi cách ứng với một $b \in k$. Phép nhân bên phải với $e_{11}$ là một đẳng cấu $Re \to Re_{11}$, nên các hạng tử luôn đẳng cấu với $Re_{11}$ và $Re_{22}$, dù môđun con $Re$ thay đổi theo $b$.
:::

::: solution exr:lmod-double-commutant
1. Với $Je_1 = 0$, $Je_2 = e_1$ và $Je_3 = e_2$, vectơ $e_3$ là một vectơ cyclic. Nếu $XJ = JX$, viết $Xe_3 = ae_3 + be_2 + ce_1 = p(J)e_3$ với $p = a + bx + cx^2$. Khi đó $X$ và $p(J)$ trùng nhau trên $e_3$, $Je_3$ và $J^2e_3$, một cơ sở, nên $X = p(J)$. Các ma trận $I$, $J$, $J^2$ độc lập tuyến tính, nên số chiều là $3$.
2. Một ma trận giao hoán với mọi $a + bJ + cJ^2$ khi và chỉ khi nó giao hoán với $J$. Vậy $\{J\}'' = \{J\}'$.
3. Phép thử trong gói chương trình với $J_3(0)$ cho ra số chiều $3$.
:::

::: solution exr:lmod-weyl-charp
1. Phép nhân với $x$ biến $(x^p)$ vào chính nó. Đạo hàm cũng vậy, vì $(x^pg)' = px^{p-1}g + x^pg' = x^pg'$. Vậy cả hai tác động trên $k[x]/(x^p)$, và @eq:lmod-weyl đúng ở đó vì nó đúng trên $k[x]$. Thương này có số chiều $p$.
2. Lấy vết, ta được $0 = \operatorname{tr}(PQ - QP) = \operatorname{tr}(I) = n \cdot 1$ trong $k$, nên $p \mid n$.
3. Bằng quy nạp, $\partial X^n - X^n\partial = nX^{n-1}$: khi đi từ $n$ sang $n + 1$, $\partial X^{n+1} = (X^n\partial + nX^{n-1})X = X^n(X\partial + 1) + nX^n = X^{n+1}\partial + (n + 1)X^n$. Với $n = p$, vế phải bằng $0$. Tương tự, $X\partial^n - \partial^nX = -n\partial^{n-1}$. Vậy $X^p$ và $\partial^p$ giao hoán với cả hai phần tử sinh, do đó giao hoán với toàn bộ $A_1$.
:::

::: solution exr:lmod-kronecker
1. Một đẳng cấu là một cặp vô hướng khác không $(f_1, f_2)$ với $f_2a = a'f_1$ và $f_2b = b'f_1$, nên $(a', b') = (f_2/f_1)(a, b)$.
2. $(0, 0) = (k \rightrightarrows 0) \oplus (0 \rightrightarrows k)$. Một cách tách $(a, b)$ thành các hạng tử khác không phải tách vectơ số chiều $(1, 1)$ thành $(1, 0) + (0, 1)$, và khi đó cả hai ánh xạ đều bằng $0$. Vậy $(a, b) \neq (0, 0)$ không phân tích được, và theo phần 1, các lớp là các điểm $(a : b)$ của đường thẳng xạ ảnh.
3. Trên một trường vô hạn, đường thẳng xạ ảnh có vô hạn điểm. Đồ thị của quiver Kronecker có một cạnh kép, nên nó không phải là một sơ đồ Dynkin [@gabriel1972].
:::

::: solution exr:lmod-hamilton
1. Một môđun con khác không chứa một phần tử $q \neq 0$ nào đó, do đó chứa $q^{-1}q = 1$, do đó chứa toàn bộ $\mathbb{H}$.
2. $\operatorname{End}_\mathbb{H}(\mathbb{H}) \cong \mathbb{H}^{\mathrm{op}} \cong \mathbb{H}$.
3. Với $w \in \mathbb{C}$, ta có $wj = j\bar w$. Vậy $q = z + wj$ biến $1$ thành $1 \cdot z + j\bar w$ và biến $j$ thành $zj + wj^2 = 1 \cdot (-w) + j\bar z$. Ma trận của nó là $\begin{pmatrix} z & -w \\ \bar w & \bar z \end{pmatrix}$. Vậy $i$, $j$ và $k = ij$ cho $\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}$, $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ và $\begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix}$. Tích của hai ma trận đầu là ma trận thứ ba, và bình phương của ma trận thứ ba là $-I$, nên $ijk = k^2 = -1$.
4. Một $\mathbb{H}$-môđun $M$ có số chiều hữu hạn trên $\mathbb{R}$ được sinh trên $\mathbb{H}$ bởi hữu hạn phần tử. Chứng minh của A1 rằng một tập sinh chứa một cơ sở chỉ dùng nghịch đảo của các vô hướng khác không, nên nó vẫn đúng trên $\mathbb{H}$, và $M \cong \mathbb{H}^d$. Vậy $\dim_\mathbb{R} M = 4d$, không bao giờ bằng $3$.
:::
