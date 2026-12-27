---
title: "Khi không có hàm tử thớ trên trường cơ sở"
source: content/F14-monoidal-categories/11-tannakian-categories/08-tnag-tannakian.md
source_hash: "95f2d29e"
translator: agent
reviewed_by: ""
---

Các quaternion $\mathbb{H}$ lập thành một đại số chia trên $\mathbb{R}$, có số chiều 4. Giả sử một vật $X$ của một phạm trù trên $\mathbb{R}$ có $\operatorname{End}(X) = \mathbb{H}$. Khi đó $\mathbb{H}$ tác động lên $\omega(X)$ với mỗi hàm tử $\mathbb{R}$-tuyến tính $\omega$ đến các không gian thực, nên $\dim \omega(X)$ là một bội của 4. Điều gì xảy ra nếu phạm trù nói rằng $X$ có số chiều 2?

## Một phạm trù thực

Gọi $\mathcal{T}$ là phạm trù sau đây. Một vật là một không gian vectơ phức hữu hạn chiều $V = \bigoplus_n V^n$, phân bậc theo $\mathbb{Z}$, cùng với một ánh xạ $J \colon V \to V$ sao cho $J(V^n) \subseteq V^n$ và
$$ J(v + w) = J(v) + J(w) , \qquad J(zv) = \bar{z} J(v) \quad (z \in \mathbb{C}) , \qquad J^2 = (-1)^n \text{ trên } V^n . $$ {#eq:tnag-real-structure}
Một cấu xạ là một ánh xạ tuyến tính phức tương thích với các bậc và giao hoán với $J$. Tích tensor được lấy trên $\mathbb{C}$, với $J(v \otimes w) = J(v) \otimes J(w)$, và phép đối xứng là phép đổi chỗ không có dấu. Tích tensor này là một vật của $\mathcal{T}$, vì $J \otimes J$ có bình phương $(-1)^m (-1)^n = (-1)^{m + n}$ trên $V^m \otimes W^n$.

Ở bậc 0, một ánh xạ $J$ như thế là một phép liên hợp phức: $V^0$ là phức hóa của không gian thực $\{ v : Jv = v \}$. Ở bậc 1, không có vectơ nào khác $0$ thỏa mãn $Jv = zv$, vì $J^2 v = \bar{z} z v$ khác $-v$. Vậy vật nhỏ nhất bậc 1 có số chiều phức là 2 (@fig:tnag-real). Đó là
$$ X = \mathbb{C}^2 , \qquad J(a, b) = (-\bar{b}, \bar{a}) . $$ {#eq:tnag-quaternion-object}

::: figure fig:tnag-real {fig=f14-tnag-real width=0.95}
Ánh xạ $J$ trên hai bậc. Bên trái: ở bậc 0, đó là một phép phản xạ của đường thẳng phức, và $J^2 = 1$. Bên phải: ở bậc 1, một vectơ $v$ và các ảnh $Jv$, $-v$, $-Jv$ của nó lập thành một chu trình có độ dài 4. Các vectơ $v$ và $Jv$ độc lập trên $\mathbb{C}$.
:::

::: definition def:tnag-tannakian (Phạm trù Tannaka)
Cho $K$ là một trường. Một **phạm trù Tannaka** trên $K$ là một phạm trù abel $K$-tuyến tính $\mathcal{C}$ với một cấu trúc monoidal đối xứng và cứng thỏa mãn mục thứ nhất của @def:tnag-neutral. Ngoài ra, phải có một trường $L \supseteq K$ và một hàm tử khớp, trung thành, $K$-tuyến tính, monoidal mạnh và đối xứng $\mathcal{C} \to \mathsf{Vect}_L$, gọi là một *hàm tử thớ trên $L$*.
:::

Vậy phạm trù là trung hòa nếu ta có thể lấy $L = K$.

::: proposition prop:tnag-real (Một phạm trù Tannaka không trung hòa)
Phạm trù $\mathcal{T}$ là một phạm trù Tannaka trên $\mathbb{R}$ với một hàm tử thớ trên $\mathbb{C}$. Nó không có hàm tử thớ nào trên $\mathbb{R}$.
:::

::: proof
*Bước 1: $\mathcal{T}$ là một phạm trù Tannaka.* Các ánh xạ tuyến tính phức giao hoán với $J$ lập thành một không gian vectơ thực, nên $\mathcal{T}$ là $\mathbb{R}$-tuyến tính. Các hạt nhân và các ảnh của các cấu xạ là phân bậc và ổn định dưới $J$, nên $\mathcal{T}$ là phạm trù abel. Vật đơn vị là $\mathbb{C}$ ở bậc 0 với $J(z) = \bar{z}$, và các tự đồng cấu của nó là các số $z$ với $\bar{z} = z$, tức là $\mathbb{R}$. Vật đối ngẫu của $V$ là không gian đối ngẫu phức $V^*$ với $(V^*)^{-n} = (V^n)^*$ và $(J \xi)(v) = \overline{\xi(J^{-1} v)}$. Ánh xạ $J$ này là nửa tuyến tính, và $(J^2 \xi)(v) = \xi(J^{-2} v) = (-1)^n \xi(v)$. Phép lấy giá trị giao hoán với $J$, vì $(J \xi)(J v) = \overline{\xi(v)}$. Nếu $e_i$ là một cơ sở của $V$ với cơ sở đối ngẫu $e^i$ thì $J e_i$ là một cơ sở với cơ sở đối ngẫu $J e^i$. Vậy $\sum_i J e_i \otimes J e^i = \sum_i e_i \otimes e^i$, và phép đối lấy giá trị giao hoán với $J$. Hàm tử $\mathcal{T} \to \mathsf{Vect}_{\mathbb{C}}$ quên phân bậc và quên $J$ là khớp, trung thành, $\mathbb{R}$-tuyến tính, monoidal mạnh và đối xứng.

*Bước 2: các tự đồng cấu của $X$.* Một ma trận phức giao hoán với $J$ được xác định bởi ảnh $(a, b)$ của $e_1$, vì $e_2 = J e_1$ được đưa đến $J(a, b)$. Vậy
$$ \operatorname{End}(X) = \left\{ \begin{pmatrix} a & -\bar{b} \\ b & \bar{a} \end{pmatrix} : a, b \in \mathbb{C} \right\} = \mathbb{H} . $$ {#eq:tnag-quaternions}
Thật vậy, một ma trận như thế giao hoán với $J$ trên $e_1$ và trên $e_2$. Đại số này có số chiều 4 trên $\mathbb{R}$. Một ma trận khác $0$ trong đại số này có định thức $\lvert a \rvert^2 + \lvert b \rvert^2 \neq 0$, và nghịch đảo của ma trận đó lại có dạng này. Vậy đây là một đại số chia.

*Bước 3: số chiều của $X$.* Gọi $\dim X = \operatorname{ev}_X \circ \sigma_{X, X^*} \circ \operatorname{coev}_X \in \operatorname{End}(I)$ là [[categorical-dimension|số chiều phạm trù]]. Theo @prop:rgpv-functor-dual, một hàm tử monoidal mạnh đưa $\operatorname{ev}$ và $\operatorname{coev}$ đến một phép lấy giá trị và một phép đối lấy giá trị, và một hàm tử đối xứng đưa $\sigma$ đến phép đối xứng. Đối với các không gian, đó là số chiều thông thường. Vậy hàm tử thớ trên $\mathbb{C}$ cho ta $\dim X = 2$ trong $\operatorname{End}(I) = \mathbb{R}$.

*Bước 4: không có hàm tử thớ thực.* Giả sử $\omega' \colon \mathcal{T} \to \mathsf{Vect}_{\mathbb{R}}$ là một hàm tử thớ. Theo bước 3, không gian thực $\omega'(X)$ có số chiều 2. Hàm tử này cho ta một đồng cấu đại số thực $\mathbb{H} \to \operatorname{End}(\omega'(X))$, nên $\omega'(X)$ là một không gian vectơ trên đại số chia $\mathbb{H}$, và số chiều thực của nó là một bội của 4. Đây là một mâu thuẫn.
:::

Vectơ $e_1 \otimes e_2 - e_2 \otimes e_1$ của $X \otimes X$ được $J$ giữ cố định. Vectơ này sinh ra một đường thẳng bậc 2 với $J^2 = 1$, đó là bình phương ngoài của $X$.

## Mọi hàm tử thớ cùng một lúc

Khi không có hàm tử thớ trên $K$, người ta xét mọi hàm tử thớ cùng một lúc: với mỗi đại số giao hoán $R \neq 0$ trên $K$, ta lấy các hàm tử khớp, $K$-tuyến tính, monoidal mạnh và đối xứng đến các $R$-môđun xạ ảnh hữu hạn sinh. Hai hàm tử như thế trở thành đẳng cấu với nhau sau một mở rộng phẳng trung thành của $R$. Một hệ như thế là một *gerbe afin*, và phạm trù Tannaka là phạm trù các biểu diễn của gerbe này. Xem Định lý 1.12 trong [@deligne1990] và Mục 3 của [@delignemilne1982].

## Khi nào có một hàm tử thớ?

Cho $K$ có đặc số 0, và cho $\mathcal{C}$ như trong mục thứ nhất của @def:tnag-neutral, không kèm theo hàm tử nào. Phép đối xứng cho ta một tác động của $S_n$ lên $X^{\otimes n}$. *Lũy thừa ngoài* $\Lambda^n X$ là ảnh của toán tử phản đối xứng hóa
$$ \frac{1}{n!} \sum_{w \in S_n} \operatorname{sgn}(w) \, w \colon X^{\otimes n} \to X^{\otimes n} . $$ {#eq:tnag-antisymmetrizer}
Một hàm tử thớ $\omega$ trên một trường $L$ cho ta $\omega(\Lambda^n X) = \Lambda^n \omega(X)$, và không gian này bằng $0$ khi $n > \dim \omega(X)$. Vậy trong một phạm trù Tannaka, mỗi vật có một lũy thừa ngoài bằng $0$. Deligne đã chứng minh chiều ngược lại (Định lý 7.1 trong [@deligne1990]).

::: theorem thm:tnag-exterior (Tiêu chuẩn Deligne)
Cho $K$ là một trường có đặc số 0. Cho $\mathcal{C}$ là một phạm trù abel $K$-tuyến tính với một cấu trúc monoidal đối xứng và cứng thỏa mãn mục thứ nhất của @def:tnag-neutral. Khi đó $\mathcal{C}$ là một phạm trù Tannaka khi và chỉ khi với mỗi vật $X$, có một số $n \geq 1$ với $\Lambda^n X = 0$.
:::

Ta phát biểu định lý này không kèm chứng minh.

::: example ex:tnag-super-line (Một đường thẳng lẻ)
Gọi $\mathcal{C}$ là phạm trù các [[super-vector-space|siêu không gian vectơ]] hữu hạn chiều trên $K$, và $L$ là đường thẳng bậc lẻ. Phép đối xứng trên $L \otimes L$ là $-1$. Vậy $w \in S_n$ tác động lên $L^{\otimes n}$ bởi $\operatorname{sgn}(w)$, toán tử phản đối xứng hóa là ánh xạ đồng nhất, và $\Lambda^n L = L^{\otimes n} \neq 0$ với mọi $n$. Phạm trù này không phải là một phạm trù Tannaka. Chương 12 sẽ trở lại với phạm trù này.
:::

::: check chk:tnag-tannakian
1. Cho $V$ là một vật của $\mathcal{T}$. Chỉ ra rằng số chiều phức của $V^n$ là chẵn với $n$ lẻ.
2. Với vật $X$ của @eq:tnag-quaternion-object, $\Lambda^3 X$ là gì?
3. Tìm số chiều phạm trù của đường thẳng lẻ $L$ trong @ex:tnag-super-line. Từ đó bạn có chứng minh thứ hai nào cho việc phạm trù này không có hàm tử thớ?
:::
