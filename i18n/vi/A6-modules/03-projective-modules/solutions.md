---
title: Lời giải
source: content/A6-modules/03-projective-modules/solutions.md
source_hash: "713cfc64"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:proj-free
1. Một ánh xạ nâng là một đồng cấu $g: \mathbb{Z} \to \mathbb{Z}$ với $g(1) \equiv 5 \pmod 6$. Vậy các ánh xạ nâng là các phép nhân với $5 + 6t$, mỗi phép ứng với một $t \in \mathbb{Z}$.
2. Lấy các phần tử sinh $e_1$, $e_2$ và quan hệ $4e_1 = 0$. Dãy $\mathbb{Z} \xrightarrow{A} \mathbb{Z}^2 \to \mathbb{Z}/4 \oplus \mathbb{Z} \to 0$ với $A = \begin{pmatrix} 4 \\ 0 \end{pmatrix}$ là khớp.
3. $ae_2$ là cột thứ hai của $a$, và mọi cột đều là cột thứ hai của một ma trận nào đó, nên ánh xạ là toàn ánh. Hạt nhân của nó là tập các ma trận có cột thứ hai bằng $0$, tức là $Se_{11}$.
:::

::: answer chk:proj-lifting
1. Một lát cắt $s$ của $\mathbb{Z} \to \mathbb{Z}/3$ sẽ thỏa $3s(1) = s(0) = 0$, nên $s(1) = 0$, và khi đó $p(s(1)) = 0 \neq 1$. Vậy $0 \to \mathbb{Z} \xrightarrow{3} \mathbb{Z} \to \mathbb{Z}/3 \to 0$ không chẻ ra, và $\mathbb{Z}/3$ không xạ ảnh theo dạng 2.
2. $Q$ là một hạng tử trực tiếp của một môđun tự do, nên nó xạ ảnh theo dạng 3.
3. Một $k$-môđun là một không gian vectơ, nên nó có một cơ sở và là tự do. Môđun tự do thì xạ ảnh.
:::

::: answer chk:proj-examples
1. Các phần tử lũy đẳng là $0$, $1$, $5$ và $6$, vì $25 \equiv 5$ và $36 \equiv 6 \pmod{10}$. Với $R = \mathbb{Z}/10$, ta có $R = 5R \oplus 6R$, trong đó $5R = \{0, 5\} \cong \mathbb{Z}/2$ và $6R = \{0, 2, 4, 6, 8\} \cong \mathbb{Z}/5$. Một $R$-môđun tự do có $10^n$ phần tử, nên không hạng tử nào là tự do.
2. Mỗi $Se_{jj}$ đẳng cấu với không gian cột $k^3$, nên tổng có số chiều $6$. Một $S$-môđun tự do có số chiều là bội của $9$, nên tổng không tự do.
3. Không. $\mathbb{Q}$ được sinh bởi $1$, và $\mathbb{Q}[x]$ là một miền iđêan chính, nên nếu $\mathbb{Q}$ xạ ảnh thì nó sẽ tự do theo @thm:proj-pid-free. Một $\mathbb{Q}[x]$-môđun tự do khác không có số chiều vô hạn trên $\mathbb{Q}$, còn $\mathbb{Q}$ có số chiều $1$.
:::

::: answer chk:proj-ideal
1. Theo @eq:proj-ideal: $4$ và $6$ thuộc $I$ ($b = 0$), $3 + \sqrt{-5}$ thuộc $I$, còn $1 + 2\sqrt{-5}$ thì không, vì $1 \not\equiv 2 \pmod 2$.
2. $\varphi(2) = (-2, 1 - \sqrt{-5})$ và $\varphi(1 + \sqrt{-5}) = \bigl(-1 - \sqrt{-5}, \tfrac{(1 - \sqrt{-5})(1 + \sqrt{-5})}{2}\bigr) = (-1 - \sqrt{-5}, 3)$. Đây chính là hai cột của @eq:proj-ideal-idempotent.
3. $(r, s) = (-1 - \sqrt{-5}, 2)$, vì $2(-1 - \sqrt{-5}) + (1 + \sqrt{-5}) \cdot 2 = 0$.
:::

::: answer chk:proj-idempotents
1. $e^2 = \begin{pmatrix} 4 - 2 & -4 + 2 \\ 2 - 1 & -2 + 1 \end{pmatrix} = e$, và $\operatorname{tr} e = 1$. Trên các cột, ảnh là đường thẳng sinh bởi $(2, 1)$ và hạt nhân là đường thẳng sinh bởi $(1, 1)$.
2. Không. Phép liên hợp giữ nguyên hạng, ma trận đơn vị có hạng $2$, và một phần tử lũy đẳng có vết $1$ trong $M_2(\mathbb{Q})$ có hạng $1$ theo @prop:proj-trace-rank.
3. $ue = (3u_1, u_2)$, nên ảnh là $3R \oplus R$, với $2 \cdot 6 = 12$ phần tử. Nó xạ ảnh, và nó không tự do, vì một $R$-môđun tự do có $6^n$ phần tử.
:::

::: answer chk:proj-stably-free
1. Có: $2 \cdot (-1) + 3 \cdot 1 = 1$. Hạt nhân có cơ sở $(-3, 2)$, theo @exr:proj-length-two.
2. $K \oplus R \cong R^3$ theo @prop:proj-sphere, nên $R \oplus R \oplus K \cong R \oplus R^3 = R^4$.
3. Không. Nếu $3R \oplus R^m \cong R^n$, thì đếm số phần tử cho $2 \cdot 6^m = 6^n$, điều này không thể xảy ra, vì vế trái bằng $2^{m + 1}3^m$.
:::

::: answer chk:proj-resolutions
1. $0 \to \mathbb{Z}^2 \xrightarrow{D} \mathbb{Z}^2 \to \mathbb{Z}/4 \oplus \mathbb{Z}/6 \to 0$ với $D = \operatorname{diag}(4, 6)$.
2. $d_1(y, -x) = xy - yx = 0$. Vì $d_2(r) = (-yr, xr)$, phần tử $r = -1$ cho $(y, -x)$.
3. Dãy là khớp, nhưng nó không phải là một giải thức tự do, vì $kx$ có số chiều $1$ trên $k$, còn một $R$-môđun tự do có số chiều chẵn.
:::

## Bài tập

::: solution exr:proj-z2-z4
1. $p(n) = 0$ khi và chỉ khi $n$ chẵn, nên $\ker p = \{0, 2\}$. Ánh xạ $\mathbb{Z}/2 \to 2R$, $1 \mapsto 2$, là một song ánh, và nó $R$-tuyến tính, vì $r \cdot 2 = 2(r \bmod 2)$ trong $R$.
2. Cho $s$ là một đồng cấu và $x = s(1)$. Khi đó $2x = s(2 \cdot 1) = s(0) = 0$, nên $x \in \{0, 2\}$, và $p(x) = 0 \neq 1$.
3. Theo 2, dãy $0 \to 2R \to R \xrightarrow{p} \mathbb{Z}/2 \to 0$ không chẻ ra, nên $\mathbb{Z}/2$ không xạ ảnh theo dạng 2 của @thm:proj-equivalent. Theo 1, nó đẳng cấu với môđun con $2R$ của $R$.
:::

::: solution exr:proj-z2-z6
1. Đặt $s(n \bmod 2) = 3n \bmod 6$. Ánh xạ này xác định tốt, vì $3 \cdot 2 = 0$ trong $R$, nó $R$-tuyến tính, và $p(3) = 1$. Vậy phép rút gọn chẻ ra, $\mathbb{Z}/2$ là một hạng tử trực tiếp của $R$, và nó xạ ảnh. Theo ký hiệu của @prop:proj-crt-summands, $s$ là đẳng cấu $\mathbb{Z}/2 \cong 3R$.
2. $9^2 = 81 = 6 \cdot 12 + 9$, nên $9$ là một phần tử lũy đẳng. Môđun $9R = \{0, 9, 6, 3\}$ là cyclic cấp $4$, và ánh xạ $R \to 9R$, $r \mapsto 9r$, có hạt nhân $\{0, 4, 8\} = 4R$, nên $9R \cong R/4R \cong \mathbb{Z}/4$. Nó là một hạng tử trực tiếp của $R$ theo @eq:proj-ring-split, nên $\mathbb{Z}/4$ xạ ảnh trên $\mathbb{Z}/12$.
3. Không. Như trong @exr:proj-z2-z4, một lát cắt $s$ của phép rút gọn $R \to \mathbb{Z}/2$ có $2s(1) = 0$, nên $s(1) \in \{0, 6\}$ là số chẵn. Vậy dãy không chẻ ra.
:::

::: solution exr:proj-zn-not-projective
1. Một lát cắt $s$ của $\mathbb{Z} \to \mathbb{Z}/n$ có $ns(1) = s(0) = 0$ trong $\mathbb{Z}$, nên $s(1) = 0$, và khi đó $p(s(1)) = 0 \neq 1$. Dãy không chẻ ra.
2. $\mathbb{Z}/n$ được sinh bởi $1$. Nếu nó xạ ảnh, nó sẽ tự do theo @thm:proj-pid-free, nên đẳng cấu với $\mathbb{Z}^r$. Nhưng $\mathbb{Z}/n$ hữu hạn và khác không, còn $\mathbb{Z}^r$ hoặc bằng $0$ hoặc vô hạn.
3. Với $f: \mathbb{Z}/n \to \mathbb{Z}$, ta có $nf(1) = f(0) = 0$, nên $f = 0$. Một ánh xạ nâng $g$ của ánh xạ đồng nhất sẽ có $pg = \mathrm{id}$, nhưng $g = 0$ và $\mathrm{id} \neq 0$.
:::

::: solution exr:proj-trace-rank
1. Các hàng của $e^2$ là $(1, 0, 2)e = (1, 0, 2)$, $(0, 1, 3)e = (0, 1, 3)$ và $0$. Vậy $e^2 = e$, $\operatorname{tr} e = 2$ và $e$ có hạng $2$, đúng như @prop:proj-trace-rank dự đoán.
2. Các cột $(1, 0, 0)$, $(0, 1, 0)$ và $(2, 3, 0)$ sinh ra mặt phẳng $v_3 = 0$, và đó là ảnh. Hạt nhân được cho bởi $v_1 + 2v_3 = 0$ và $v_2 + 3v_3 = 0$, nên nó là đường thẳng sinh bởi $(-2, -3, 1)$.
3. Cho $g$ là ma trận có các cột $(1, 0, 0)$, $(0, 1, 0)$ và $(-2, -3, 1)$, tức là một cơ sở của ảnh rồi đến một cơ sở của hạt nhân. Định thức của nó bằng $1$, và $eg$ có các cột $(1, 0, 0)$, $(0, 1, 0)$ và $0$, chính là $g \operatorname{diag}(1, 1, 0)$.
4. Ma trận rút gọn là $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{pmatrix}$. Rút gọn $e^2 = e$ modulo $2$ cho thấy nó lũy đẳng. Vết của nó là $2 = 0$ trong $\mathbb{F}_2$ và hạng của nó là $2$.
:::

::: solution exr:proj-sum-projective
1. Theo @prop:proj-crt-summands, $3R \oplus 4R = R$, là môđun tự do hạng $1$.
2. Theo @prop:proj-direct-sum, điều đó đòi hỏi $\mathbb{Z}/2$ xạ ảnh, nhưng nó không xạ ảnh, theo @exr:proj-zn-not-projective.
3. Theo @prop:proj-columns, $S \cong V^2 = V \oplus V$.
:::

::: solution exr:proj-rank-one-q
1. Nếu $e$ lũy đẳng hạng $1$, thì $\operatorname{tr} e = 1$ theo @prop:proj-trace-rank, nên $d = 1 - a$, và $\det e = 0$, vì hạng nhỏ hơn $2$. Vậy $a(1 - a) - bc = 0$. Ngược lại, nếu $d = 1 - a$ và $a(1 - a) = bc$, thì $\operatorname{tr} e = 1$ và $\det e = 0$, và đẳng thức trong gợi ý cho $e^2 - e = 0$. Vì $\det e = 0$ và $e \neq 0$, hạng của nó bằng $1$.
2. Với $a = 0$: $d = 1$ và $bc = 0$. Vậy các phần tử lũy đẳng là $\begin{pmatrix} 0 & b \\ 0 & 1 \end{pmatrix}$ với $b \in \mathbb{Q}$ và $\begin{pmatrix} 0 & 0 \\ c & 1 \end{pmatrix}$ với $c \in \mathbb{Q}$.
3. Chúng có cùng hạng, nên chúng liên hợp theo @prop:proj-trace-rank. Với $f = \begin{pmatrix} 0 & 1 \\ 0 & 1 \end{pmatrix}$, ảnh sinh bởi $(1, 1)$ và hạt nhân sinh bởi $(1, 0)$. Với $g = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$, ma trận $fg$ có các cột $(1, 1)$ và $0$, nên $fg = g\operatorname{diag}(1, 0)$.
:::

::: solution exr:proj-q-not-projective
Giả sử $F = i(\mathbb{Q}) \oplus Q'$ với $F$ tự do với cơ sở $(b_j)$ và $i$ là đơn ánh. Khi đó $i(1) = \sum c_j b_j \neq 0$, nên có một $c_j \in \mathbb{Z}$ khác $0$. Với mỗi $t$, ta có $i(1) = 2^t i(2^{-t})$, và các tọa độ của $i(2^{-t})$ là số nguyên, nên $2^t$ chia hết $c_j$ với mọi $t$. Điều này không thể xảy ra khi $c_j \neq 0$. Vậy $\mathbb{Q}$ không phải là hạng tử trực tiếp của một môđun tự do, và nó không xạ ảnh theo @thm:proj-equivalent.
:::

::: solution exr:proj-triangular
1. $e_{11}$ và $e_{22}$ là các phần tử lũy đẳng với $e_{11} + e_{22} = 1$, nên @eq:proj-ring-split với $e = e_{11}$ cho $R = Re_{11} \oplus Re_{22}$. Tích $ae_{jj}$ giữ lại cột $j$ của $a$. Cột $1$ của một ma trận tam giác trên chỉ có phần tử ở vị trí $(1, 1)$, nên $Re_{11}$ là tập các ma trận $\begin{pmatrix} x & 0 \\ 0 & 0 \end{pmatrix}$, có số chiều $1$, và $Re_{22}$ là tập các ma trận $\begin{pmatrix} 0 & y \\ 0 & z \end{pmatrix}$, có số chiều $2$.
2. $R$ có số chiều $3$, nên một môđun tự do có số chiều là bội của $3$. Cả $1$ lẫn $2$ đều không phải. Hai hạng tử có số chiều khác nhau, nên chúng không đẳng cấu.
3. Đặt $q\begin{pmatrix} 0 & y \\ 0 & z \end{pmatrix} = z$. Vì $\begin{pmatrix} a & b \\ 0 & d \end{pmatrix}\begin{pmatrix} 0 & y \\ 0 & z \end{pmatrix} = \begin{pmatrix} 0 & ay + bz \\ 0 & dz \end{pmatrix}$, ánh xạ $q$ là $R$-tuyến tính, và nó là toàn ánh. Giả sử $s$ là một lát cắt. Khi đó $v = s(1)$ có $q(v) = 1$, nên $v = \begin{pmatrix} 0 & y \\ 0 & 1 \end{pmatrix}$ với một $y$ nào đó. Ma trận $e_{12} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ có $d = 0$, nên nó tác động trên $S_2$ như $0$, và $e_{12}v = s(e_{12} \cdot 1) = 0$. Nhưng $e_{12}v = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} \neq 0$. Vậy $q$ không có lát cắt, và $S_2$ không xạ ảnh.
:::

::: solution exr:proj-length-two
1. $(a_1\ a_2)(-a_2, a_1) = 0$. Cho $a_1u + a_2v = 0$ và $t = b_1v - b_2u$. Khi đó $ta_1 = a_1b_1v - b_2a_1u = a_1b_1v + a_2b_2v = v$, và $-ta_2 = -b_1a_2v + a_2b_2u = a_1b_1u + a_2b_2u = u$. Vậy $(u, v) = t(-a_2, a_1)$. Nếu $t(-a_2, a_1) = 0$, thì $t = t(a_1b_1 + a_2b_2) = 0$. Vậy $(-a_2, a_1)$ là một cơ sở.
2. Định thức của nó là $a_1b_1 + a_2b_2 = 1$, một phần tử khả nghịch, nên ma trận khả nghịch.
3. $(1 + x) \cdot 1 + x \cdot (-1) = 1$, nên $b = (1, -1)$. Hạt nhân có cơ sở $(-x, 1 + x)$, và hàng đã cho là hàng đầu tiên của $\begin{pmatrix} 1 + x & x \\ 1 & 1 \end{pmatrix}$, có định thức $1$.
:::

::: solution exr:proj-resolve-z4
1. Phép nhân với $2$ trên $\mathbb{Z}/4$ có hạt nhân $\{0, 2\}$ và ảnh $\{0, 2\}$, và hạt nhân của phép rút gọn $R \to \mathbb{Z}/2$ cũng là $\{0, 2\}$. Vậy dãy khớp tại mọi vị trí.
2. Giả sử $0 \to R^{n_t} \to \cdots \to R^{n_0} \to \mathbb{Z}/2 \to 0$ là khớp. Các cấp là $4^{n_i}$ và $2$, và @lem:exsq-alternating-product nói rằng tích đan dấu của chúng bằng $1$. Tích này có dạng $2^{\pm 1} \cdot 4^c = 2^{2c \pm 1}$ với $c \in \mathbb{Z}$, và nó không bao giờ bằng $1$, vì $2c \pm 1$ lẻ.
:::

::: solution exr:proj-compute-ideal
1. Nếu $v = c + d\sqrt{-5}$, thì $3u + (1 + \sqrt{-5})v$ có $a - b = 3(u_1 - u_2) - 6d$ với $u = u_1 + u_2\sqrt{-5}$, nên $a \equiv b \pmod 3$. Ngược lại, $a + b\sqrt{-5} = b(1 + \sqrt{-5}) + (a - b)$ với $3 \mid a - b$.
2. Với $x = 3u + (1 + \sqrt{-5})v$, ta có $\tfrac{-1 + \sqrt{-5}}{3}x = (-1 + \sqrt{-5})u - 2v \in R$, vì $(1 + \sqrt{-5})(-1 + \sqrt{-5}) = -6$. Khi đó $\psi\varphi(x) = 3x + (1 + \sqrt{-5})\tfrac{-1 + \sqrt{-5}}{3}x = 3x - 2x = x$.
3. Các cột là $\varphi(3) = (3, -1 + \sqrt{-5})$ và $\varphi(1 + \sqrt{-5}) = (1 + \sqrt{-5}, -2)$, nên $e = \begin{pmatrix} 3 & 1 + \sqrt{-5} \\ -1 + \sqrt{-5} & -2 \end{pmatrix}$. Các phần tử của $e^2$ là $9 - 6 = 3$, $(3 - 2)(1 + \sqrt{-5})$, $(3 - 2)(-1 + \sqrt{-5})$ và $-6 + 4 = -2$, nên $e^2 = e$, và $\operatorname{tr} e = 1$. `TestIdealThree` kiểm tra các điều này và hạng $1$.
4. $e = 1 - e_I$, trong đó $e_I$ là ma trận của @eq:proj-ideal-idempotent. Vậy ảnh của $e$, tức là $\varphi(Q) \cong Q$, là ảnh của $1 - e_I$, tức là hạt nhân của ánh xạ $\psi$ của @eq:proj-psi-phi, đẳng cấu với $I$ theo @thm:proj-ideal-not-free. Vậy $Q \cong I$, như @exr:proj-ideal-three chứng minh bằng tay.
:::

::: solution exr:proj-lean-projective
Tích của hai môđun tự do là tự do, và Mathlib có điều này dưới dạng một instance. Khi đó instance `Module.Projective.of_free` làm cho tích này xạ ảnh, và `infer_instance` tìm ra chuỗi suy luận đó.

```lean
example : Module.Projective ℤ (ℤ × ℤ) := by
  infer_instance
```
:::

::: solution exr:proj-dual-basis
Giả sử $P$ xạ ảnh. Chọn một môđun tự do $F$ với cơ sở $(b_j)_{j \in J}$ và một toàn ánh $\psi: F \to P$, và cho $\varphi$ là một lát cắt, tồn tại theo dạng 2 của @thm:proj-equivalent. Đặt $x_j = \psi(b_j)$ và cho $f_j(x)$ là tọa độ thứ $j$ của $\varphi(x)$. Mỗi $f_j$ là một đồng cấu, chỉ có hữu hạn tọa độ của $\varphi(x)$ khác không, và $x = \psi\varphi(x) = \psi\bigl(\sum f_j(x)b_j\bigr) = \sum f_j(x)x_j$.

Ngược lại, cho $\psi: R^{(J)} \to P$ gửi $b_j$ tới $x_j$, và đặt $\varphi(x) = \sum f_j(x)b_j$. Khi đó $\varphi$ là một đồng cấu và $\psi\varphi(x) = x$, nên $P$ là một hạng tử trực tiếp của một môđun tự do, và nó xạ ảnh.

Với $I$, @eq:proj-psi-phi cho $x_1 = 2$, $x_2 = 1 + \sqrt{-5}$, $f_1(x) = -x$ và $f_2(x) = \tfrac{1 - \sqrt{-5}}{2}x$, và quả thật $-2x + 3x = x$.
:::

::: solution exr:proj-ideal-three
1. Một phần tử sinh $\alpha$ sẽ chia hết $3$ và $1 + \sqrt{-5}$, nên chuẩn của nó chia hết $N(3) = 9$ và $N(1 + \sqrt{-5}) = 6$, do đó chia hết $3$. Không có phần tử nào có chuẩn $a^2 + 5b^2 = 3$, và một phần tử có chuẩn $1$ là $\pm 1$, không thuộc $Q$ theo @exr:proj-compute-ideal, vì $1 \not\equiv 0 \pmod 3$.
2. Đặt $\lambda = \tfrac{1 + \sqrt{-5}}{2}$. Khi đó $\lambda \cdot 2 = 1 + \sqrt{-5}$ và $\lambda(1 + \sqrt{-5}) = \tfrac{-4 + 2\sqrt{-5}}{2} = -2 + \sqrt{-5}$, và cả hai đều thuộc $Q$. Vậy $\lambda I = (1 + \sqrt{-5}, -2 + \sqrt{-5})$, iđêan này nằm trong $Q$ và chứa $(1 + \sqrt{-5}) - (-2 + \sqrt{-5}) = 3$, nên $\lambda I = Q$. Phép nhân với $\lambda \neq 0$ trong trường $\mathbb{Q}(\sqrt{-5})$ là đơn ánh và $R$-tuyến tính, nên $I \cong Q$.
3. $Q \cong I$, là một môđun xạ ảnh và không tự do theo @thm:proj-ideal-not-free.
:::

::: solution exr:proj-not-projective-m
1. $R^n/\mathfrak{m}R^n = (R/\mathfrak{m})^n = k^n$. Trên $k$, iđêan $\mathfrak{m}$ được sinh bởi các đơn thức $x^iy^j$ với $i + j \geq 1$, và $\mathfrak{m}^2 = (x^2, xy, y^2)$ được sinh bởi các đơn thức với $i + j \geq 2$. Vậy ảnh của $x$ và $y$ là một cơ sở của $\mathfrak{m}/\mathfrak{m}^2$.
2. $\mathfrak{m}(M \oplus N) = \mathfrak{m}M \oplus \mathfrak{m}N$, và ánh xạ thương tác động trên từng thành phần.
3. Theo @thm:proj-koszul, $0 \to R \xrightarrow{d_2} R^2 \xrightarrow{d_1} \mathfrak{m} \to 0$ là khớp, vì $d_1$ ánh xạ lên $\ker \varepsilon = \mathfrak{m}$. Nếu $\mathfrak{m}$ xạ ảnh, dãy này sẽ chẻ ra theo dạng 2, nên $R^2 \cong \mathfrak{m} \oplus R$. Theo 1 và 2, so sánh số chiều sau khi rút gọn sẽ cho $2 = 2 + 1$. Vậy $\mathfrak{m}$ không xạ ảnh.
:::

::: solution exr:proj-conjugate
1. Cho $\alpha: R^n e \to R^n f$ và $\beta: R^n(1 - e) \to R^n(1 - f)$ là các đẳng cấu, và đặt $\theta(u) = \alpha(ue) + \beta(u(1 - e))$. Theo phần 2 của @thm:proj-idempotent, $R^n = R^n e \oplus R^n(1 - e) = R^n f \oplus R^n(1 - f)$, nên $\theta$ là song ánh. Nó là một tự đồng cấu của môđun trái $R^n$, nên $\theta(u) = ug$ với một $g \in M_n(R)$ nào đó (@thm:lmod-end-free), và tương tự $\theta^{-1}(u) = uh$. Khi đó $ugh = uhg = u$ với mọi $u$, nên $gh = hg = 1$.
2. $ueg = \theta(ue) = \alpha(ue)$ nằm trong $R^n f$, nên $uegf = ueg$. Và $u(1 - e)g = \beta(u(1 - e))$ nằm trong $R^n(1 - f)$, nên $u(1 - e)gf = 0$. Cộng lại, ta được $ugf = ueg$ với mọi $u$, nên $gf = eg$ và $f = g^{-1}eg$.
3. Trên một trường, các phần tử lũy đẳng $e$ và $f$ hạng $r$ có ảnh số chiều $r$ và phần bù số chiều $n - r$, và các không gian vectơ cùng số chiều thì đẳng cấu với nhau. Vậy $e$ và $f$ liên hợp theo 2. Các ma trận liên hợp có cùng hạng.
:::

::: solution exr:proj-kaplansky
1. Giả sử $M \neq 0$ và lấy các phần tử sinh $m_1, \dots, m_n$ với $n \geq 1$ nhỏ nhất có thể. Vì $m_1 \in \mathfrak{m}M$ và mọi phần tử của $M$ là một tổ hợp của các $m_i$, ta có $m_1 = r_1m_1 + \cdots + r_nm_n$ với mọi $r_i \in \mathfrak{m}$. Nếu $1 - r_1$ không khả nghịch, nó sẽ nằm trong $\mathfrak{m}$, và khi đó $1 = r_1 + (1 - r_1)$ cũng vậy. Vậy $1 - r_1$ khả nghịch, và $m_1 = (1 - r_1)^{-1}(r_2m_2 + \cdots + r_nm_n)$. Khi đó $m_2, \dots, m_n$ sinh ra $M$, trái với cách chọn $n$.
2. Đặt $N = Rx_1 + \cdots + Rx_n$. Vì ảnh của các $x_i$ sinh ra $P/\mathfrak{m}P$, ta có $P = N + \mathfrak{m}P$. Vậy $M = P/N$ hữu hạn sinh với $M = \mathfrak{m}M$, và $M = 0$ theo 1.
3. $p$ là toàn ánh theo 2, nên nó chẻ ra theo dạng 2 của @thm:proj-equivalent, và $R^n \cong P \oplus K$ với $K = \ker p$. Khi đó $K$ hữu hạn sinh, vì nó là một thương của $R^n$. Rút gọn modulo $\mathfrak{m}$ cho $k^n \cong P/\mathfrak{m}P \oplus K/\mathfrak{m}K$, nên $n = n + \dim_k K/\mathfrak{m}K$. Vậy $K = \mathfrak{m}K$, $K = 0$ theo 1, và $p$ là một đẳng cấu.
4. Trong $\mathbb{Z}/4$, các phần tử không khả nghịch là $0$ và $2$, và chúng lập thành iđêan $2\mathbb{Z}/4$. Trong $k[x]/(x^2)$, phần tử $a + bx$ với $a \neq 0$ có nghịch đảo $a^{-1} - a^{-2}bx$, nên các phần tử không khả nghịch là các phần tử $bx$, và chúng lập thành iđêan $kx$. $\mathbb{Z}/2$ được sinh bởi một phần tử, nên nếu nó xạ ảnh trên $\mathbb{Z}/4$, nó sẽ tự do, với $4^n$ phần tử. Nhưng nó có $2$ phần tử.
:::

::: solution exr:proj-unimodular-completion
1. Ta cho ma trận tác động trên các cột. Tọa độ đầu tiên của $gv$ là $a_1v_1 + \cdots + a_nv_n$, nên $\ker a = \{v : gv \in Re_2 \oplus \cdots \oplus Re_n\} = g^{-1}(Re_2 \oplus \cdots \oplus Re_n)$. Vì $g^{-1}$ là một đẳng cấu, $\ker a$ là tự do với cơ sở $g^{-1}e_2, \dots, g^{-1}e_n$.
2. Theo 1, môđun $K$ của @prop:proj-sphere sẽ tự do, nhưng nó không tự do.
3. Khai triển theo hàng cuối: định thức bằng $a_1b_1 - a_2(-b_2) = a_1b_1 + a_2b_2 = 1$.
4. Cho $a \cdot b = 1$. Khi đó $R^n = \ker a \oplus Rb$ theo @eq:proj-unimodular. Vậy $\ker a$ hữu hạn sinh và xạ ảnh, và nó tự do theo @thm:proj-quillen-suslin, có hạng $n - 1$ vì vành giao hoán có số cơ sở bất biến (@cor:lmod-ibn-commutative). Cho $v_2, \dots, v_n$ là một cơ sở, và cho $h$ là ma trận có các cột $b, v_2, \dots, v_n$. Các cột này lập thành một cơ sở của $R^n$, nên $h$ khả nghịch, và $ah = (1, 0, \dots, 0)$. Vậy $a$ là hàng đầu tiên của $h^{-1}$.
:::
