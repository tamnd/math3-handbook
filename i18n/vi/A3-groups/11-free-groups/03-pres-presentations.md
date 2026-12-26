---
title: Phép trình bày nhóm
source: content/A3-groups/11-free-groups/03-pres-presentations.md
source_hash: "0d1da98a"
translator: agent
reviewed_by: ""
---

Trong $D_4$, phép quay $r$ và phép phản xạ $s$ thỏa $r^4 = e$, $s^2 = e$ và $(sr)^2 = e$. Trong đồ thị Cayley, mỗi quy tắc này là một đường đi khép kín. Từ một đỉnh bất kỳ, đường đi đọc $r r r r$ đi đúng một vòng quanh một hình vuông, và đường đi đọc $s r s r$ đi một vòng quanh một tứ giác, như trong @fig:pres-dihedral-relations. Ta chứng tỏ rằng ba quy tắc này nói lên mọi điều về $D_4$: mọi quy tắc khác đều suy ra từ chúng.

::: figure fig:pres-dihedral-relations {fig=a3-pres-dihedral-relations width=0.55}
Đồ thị Cayley của $D_4$ với $r$ (mũi tên) và $s$ (nét đứt). Hình vuông tô bóng là đường đi khép kín $r^4$ từ $e$, và tứ giác tô bóng đi qua $e$, $s$, $r^3 s$ và $r^3$ là đường đi khép kín $(sr)^2$. Quy tắc $s^2 = e$ là đường đi dọc theo một nan nét đứt rồi quay lại.
:::

## Bao đóng chuẩn tắc

Cho $G$ là một nhóm sinh bởi $T$, và cho $\varphi : F(T) \to G$ là đồng cấu của @prop:pres-every-group. Một từ $w$ với $\varphi(w) = e$ là một quy tắc đúng trong $G$. Các từ này tạo thành hạt nhân, một nhóm con chuẩn tắc. Để mô tả hạt nhân bằng một vài phần tử của nó, ta cần nhóm con chuẩn tắc nhỏ nhất chứa các phần tử đó.

::: definition def:pres-normal-closure (Bao đóng chuẩn tắc)
Cho $R$ là một tập con của một nhóm $F$. **Bao đóng chuẩn tắc** của $R$ trong $F$ là nhóm con sinh bởi tất cả các liên hợp $g r g^{-1}$ với $g \in F$ và $r \in R$. Ta viết nó là $\langle\langle R \rangle\rangle$.
:::

::: lean def:pres-normal-closure
:::

::: proposition prop:pres-normal-closure (Nhóm con chuẩn tắc nhỏ nhất)
$\langle\langle R \rangle\rangle$ là một nhóm con chuẩn tắc của $F$ chứa $R$, và nó nằm trong mọi nhóm con chuẩn tắc của $F$ chứa $R$.
:::

::: proof
Một phần tử của $\langle\langle R \rangle\rangle$ là một tích $c_1 \cdots c_m$ của các liên hợp $c_i = g_i r_i^{\pm 1} g_i^{-1}$. Với $h \in F$, liên hợp $h c_1 \cdots c_m h^{-1}$ bằng $(h c_1 h^{-1}) \cdots (h c_m h^{-1})$, và mỗi $h c_i h^{-1} = (h g_i) r_i^{\pm 1} (h g_i)^{-1}$ lại là một liên hợp. Vậy $\langle\langle R \rangle\rangle$ là chuẩn tắc. Nó chứa mỗi $r = e r e^{-1}$. Một nhóm con chuẩn tắc $N$ chứa $R$ thì chứa mọi $g r g^{-1}$, và do đó chứa nhóm con mà chúng sinh ra.
:::

::: lean prop:pres-normal-closure
:::

## Phép trình bày

::: definition def:pres-presentation (Phép trình bày)
Cho $S$ là một tập và $R$ là một tập con của $F(S)$. Nhóm có **phép trình bày nhóm** $\langle S \mid R \rangle$ là nhóm thương
$$ \langle S \mid R \rangle = F(S) / \langle\langle R \rangle\rangle . $$
Một nhóm $G$ có phép trình bày $\langle S \mid R \rangle$ khi $G \cong \langle S \mid R \rangle$. Phép trình bày là hữu hạn khi $S$ và $R$ hữu hạn.
:::

::: lean def:pres-presentation
:::

::: definition def:pres-relator (Từ quan hệ và hệ thức)
Trong một phép trình bày $\langle S \mid R \rangle$, các phần tử của $R$ là các **từ quan hệ**. Một hệ thức $u = v$ giữa hai từ đại diện cho từ quan hệ $u v^{-1}$. Ta viết phép trình bày bằng các hệ thức hay bằng các từ quan hệ, tùy cách nào ngắn hơn.
:::

::: lean def:pres-relator
:::

Như vậy $\langle r, s \mid r^4, s^2, (sr)^2 \rangle$ và $\langle r, s \mid r^4 = s^2 = e, srs = r^{-1} \rangle$ là cùng một phép trình bày, vì $srsr = e$ và $srs = r^{-1}$ nói cùng một điều. Ta viết ảnh của $s \in S$ trong $\langle S \mid R \rangle$ bằng cùng chữ cái. Trong $\langle S \mid R \rangle$, mọi từ quan hệ đều bằng $e$, và một từ bằng $e$ đúng khi nó là một tích các liên hợp của các từ quan hệ và nghịch đảo của chúng trong $F(S)$.

*Ví dụ.* $\langle a \mid a^n \rangle = F_1 / \langle a^n \rangle \cong \mathbb{Z}/n$, vì $F_1 \cong \mathbb{Z}$ là abel và bao đóng chuẩn tắc của $a^n$ là nhóm con $n\mathbb{Z}$. Nhóm tự do là $F(S) = \langle S \mid \ \rangle$, không có từ quan hệ nào.

## Định lý von Dyck

Định lý tiếp theo cho bạn biết cách ánh xạ một nhóm được trình bày tới một nhóm khác: gửi các phần tử sinh tới bất cứ đâu, miễn là mỗi từ quan hệ được gửi tới $e$.

::: theorem thm:pres-dyck (Định lý von Dyck)
Cho $P = \langle S \mid R \rangle$, cho $G$ là một nhóm, và cho $f : S \to G$ là một ánh xạ. Gọi $\varphi : F(S) \to G$ là đồng cấu với $\varphi(s) = f(s)$. Nếu $\varphi(r) = e$ với mọi $r \in R$, thì có đúng một đồng cấu $\bar\varphi : P \to G$ với $\bar\varphi(s) = f(s)$ với mọi $s \in S$. Nếu $f(S)$ sinh ra $G$, thì $\bar\varphi$ là toàn ánh, và $|P| \geq |G|$.
:::

::: proof
Hạt nhân của $\varphi$ là một nhóm con chuẩn tắc chứa $R$, nên nó chứa $\langle\langle R \rangle\rangle$ theo @prop:pres-normal-closure. Theo @prop:hom-universal, $\varphi$ phân tích qua một đồng cấu duy nhất $\bar\varphi : P \to G$. Ảnh của $\bar\varphi$ là ảnh của $\varphi$, tức nhóm con sinh bởi $f(S)$.
:::

::: lean thm:pres-dyck
:::

Để chứng tỏ rằng một nhóm $G$ có phép trình bày $\langle S \mid R \rangle$, bạn thường làm hai việc. Trước hết, bạn kiểm tra rằng các phần tử sinh của $G$ thỏa các từ quan hệ, để von Dyck cho một toàn ánh $P \to G$ và $|P| \geq |G|$. Sau đó, bạn dùng các từ quan hệ để chứng tỏ rằng mọi phần tử của $P$ có một trong $|G|$ dạng, để $|P| \leq |G|$. Với $G$ hữu hạn, toàn ánh khi đó là một song ánh.

::: proposition prop:pres-dihedral (Một phép trình bày của nhóm nhị diện) {lean="none: Lean chỉ chứng minh nhóm có biểu diễn này có toàn cấu lên D_n. Chưa chứng minh toàn cấu đó là một đẳng cấu"}
Với $n \geq 3$,
$$ D_n \cong \langle r, s \mid r^n, s^2, (sr)^2 \rangle . $$ {#eq:pres-dihedral}
:::

::: proof
Gọi $P$ là nhóm được trình bày, và viết $\rho$ và $\sigma$ cho ảnh của $r$ và $s$ trong $P$. Trong $D_n$, phép quay $r$ và một phép phản xạ $s$ thỏa $r^n = s^2 = e$ và $srs = r^{-1}$ (@prop:grp-dihedral-relations), nên $(sr)^2 = (srs) r = e$. Theo @thm:pres-dyck, có một đồng cấu toàn ánh $P \to D_n$, và $|P| \geq 2n$.

Trong $P$ ta có $\sigma^{-1} = \sigma$ và $\rho^{-1} = \rho^{n-1}$, và $(\sigma\rho)^2 = e$ cho $\sigma \rho \sigma = \rho^{-1}$, nên $\sigma \rho = \rho^{-1} \sigma$. Đặt $X = \{\rho^i \sigma^j : 0 \leq i < n,\ 0 \leq j \leq 1\}$. Nó chứa $e$. Nó đóng với phép nhân bên phải với $\rho$, vì $\rho^i \rho = \rho^{i+1}$ và $\rho^i \sigma \rho = \rho^{i-1} \sigma$, với các số mũ lấy theo mod $n$. Nó đóng với phép nhân bên phải với $\sigma$. Vì $\rho^{-1}$ và $\sigma^{-1}$ là tích của $\rho$ và $\sigma$, mọi từ theo các phần tử sinh đều nằm trong $X$, nên $P = X$ và $|P| \leq 2n$.
:::

Với $n = 4$, đây là khẳng định của @fig:pres-dihedral-relations. Một phép trình bày thứ hai, với hai phép phản xạ làm phần tử sinh, là $D_n \cong \langle a, b \mid a^2, b^2, (ab)^n \rangle$ (@exr:pres-two-reflections).

## Lưới và các nhóm thương của nó

Nhóm $\mathbb{Z}^2$ được sinh bởi $(1, 0)$ và $(0, 1)$, hai phần tử giao hoán với nhau. Trong đồ thị Cayley của nó, đường đi $a b a^{-1} b^{-1}$ đi một vòng quanh một ô vuông của lưới, như trong @fig:pres-z2-cells.

::: figure fig:pres-z2-cells {fig=a3-pres-z2-cells width=0.7}
Đồ thị Cayley của $\mathbb{Z}^2$ với $a = (1, 0)$ (mũi tên nằm ngang) và $b = (0, 1)$ (mũi tên thẳng đứng). Đỉnh $(i, j)$ là $a^i b^j$. Biên của mỗi ô vuông đọc ra $a b a^{-1} b^{-1}$, như ở ô vuông tô bóng tại $e$.
:::

::: proposition prop:pres-z2 (Một phép trình bày của lưới)
$\mathbb{Z}^2 \cong \langle a, b \mid a b a^{-1} b^{-1} \rangle$.
:::

::: proof
Gọi $P$ là nhóm được trình bày. Vì $(1, 0)$ và $(0, 1)$ giao hoán, von Dyck cho một đồng cấu toàn ánh $\bar\varphi : P \to \mathbb{Z}^2$ với $a \mapsto (1, 0)$ và $b \mapsto (0, 1)$. Trong $P$ các phần tử sinh giao hoán, nên mọi phần tử đều viết được dưới dạng $a^i b^j$ với $i, j \in \mathbb{Z}$. Khi đó $\bar\varphi(a^i b^j) = (i, j)$, và $\bar\varphi$ là đơn ánh.
:::

::: lean prop:pres-z2
:::

Thêm các từ quan hệ cho ta các nhóm thương. Nhóm $\langle a, b \mid a^3, b^3, a b a^{-1} b^{-1} \rangle$ là $\mathbb{Z}^2$ với $(3, 0)$ và $(0, 3)$ bị làm thành tầm thường, tức là $\mathbb{Z}/3 \times \mathbb{Z}/3$. Đồ thị Cayley của nó là lưới bị gập lại: đỉnh $(i, j)$ trở thành $(i \bmod 3, j \bmod 3)$, như trong @fig:pres-cayley-quotient. Một đường đi đọc $a^3$ đi đúng một vòng quanh nếp gập.

::: figure fig:pres-cayley-quotient {fig=a3-pres-cayley-quotient width=0.95}
(a) Lưới $\mathbb{Z}^2$ với mỗi đỉnh mang nhãn là các tọa độ của nó theo mod 3. Khối tô bóng chứa đúng một đỉnh của mỗi nhãn. (b) Đồ thị Cayley của $\mathbb{Z}/3 \times \mathbb{Z}/3$ với $a = (1, 0)$ và $b = (0, 1)$. Các mũi tên nét đứt rời khối ở bên phải sẽ quay lại ở bên trái, và các mũi tên rời khối ở phía trên sẽ quay lại ở phía dưới.
:::

## Nhóm quaternion và một điều bất ngờ

Nhóm quaternion có phép trình bày
$$ Q_8 \cong \langle i, j \mid i^4, \ i^2 = j^2, \ j i j^{-1} = i^{-1} \rangle , $$
mà bạn chứng minh trong @exr:pres-quaternion bằng phương pháp ở trên. Các dạng là $i^m j^n$ với $0 \leq m < 4$ và $0 \leq n < 2$.

Một phép trình bày có thể che giấu nhóm của nó rất kỹ. Đặt
$$ P = \langle a, b \mid a b a^{-1} = b^2, \ b a b^{-1} = a^2 \rangle . $$
Không có gì trong các hệ thức trông tầm thường, nhưng $P = \{e\}$. Các hệ thức nói rằng $ab = b^2 a$ và $ba = a^2 b$. Vậy
$$ ab = b (ba) = b a^2 b = (ba)(ab) = a^2 b a b . $$
Giản ước $a$ ở bên trái và $b$ ở bên phải: $e = a b a$, nên $ba = a^{-1}$. Khi đó $a^{-1} = ba = a^2 b$ cho $b = a^{-3}$, và $e = a b a = a \cdot a^{-3} \cdot a = a^{-1}$. Vậy $a = e$, rồi $b = a^{-3} = e$. Nói chung, việc quyết định một phép trình bày có cho nhóm tầm thường hay không là khó, và @sec:pres-word-problem sẽ trở lại vấn đề này.

::: check chk:pres-presentations
1. Vì sao $\langle a \mid a^4, a^6 \rangle$ là nhóm cyclic cấp 2?
2. Tìm một đồng cấu từ $\langle r, s \mid r^n, s^2, (sr)^2 \rangle$ lên $\mathbb{Z}/2$, và một đồng cấu lên $\mathbb{Z}/2 \times \mathbb{Z}/2$ khi $n$ chẵn.
3. Chứng minh rằng $\langle a, b \mid a b a^{-1} b^{-1} \rangle$ có một đồng cấu toàn ánh lên mọi nhóm sinh bởi hai phần tử giao hoán với nhau.
:::
