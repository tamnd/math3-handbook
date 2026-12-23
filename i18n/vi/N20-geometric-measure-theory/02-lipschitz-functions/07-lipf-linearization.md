---
title: "Cắt một ánh xạ thành các mảnh gần như tuyến tính"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/07-lipf-linearization.md
source_hash: "97f4e1ac"
translator: agent
reviewed_by: ""
---

Ở gần một điểm mà tại đó $Df$ tồn tại, một ánh xạ $f$ trông như ánh xạ tuyến tính $Df(x)$. Để đo ảnh của $f$ ta cần nhiều hơn: những mảnh lớn của không gian nguồn mà trên đó một ánh xạ tuyến tính dùng được cho mọi cặp điểm. Nhân tử của sai số là một số $t > 1$ bất kỳ do bạn chọn. Bổ đề này là chỗ dựa cho chứng minh công thức diện tích ở Chương 3.

## Ánh xạ tuyến tính sai khác một phép đẳng cự

Cho $1 \le m \le N$, và cho $M$ là một ma trận có $N$ hàng và $m$ cột, là đơn ánh khi xem như một ánh xạ từ $\mathbb{R}^m$ vào $\mathbb{R}^N$. Ma trận $M^{\mathsf T} M$ đối xứng, và $\langle v, M^{\mathsf T} M v \rangle = |Mv|^2 > 0$ với $v \ne 0$. Theo @thm:spec-square-root, nó có một căn bậc hai dương $S$, một ma trận đối xứng cấp $m$ với $S^2 = M^{\mathsf T} M$. Vậy
$$ |Sv|^2 = \langle v, S^2 v \rangle = \langle v, M^{\mathsf T} M v \rangle = |Mv|^2 \qquad \text{với mọi } v \in \mathbb{R}^m , $$ {#eq:lipf-square-root}
và $S$ xác định dương. Về độ dài, ánh xạ $M$ cũng tốt như ánh xạ $S$ từ $\mathbb{R}^m$ vào chính nó. Các ma trận đối xứng xác định dương có các phần tử hữu tỉ là một tập đếm được và trù mật các ánh xạ như vậy, và ta dùng chúng làm mô hình.

## Bổ đề

::: lemma lem:lipf-linearization (Các mảnh gần như tuyến tính)
Cho $1 \le m \le N$, cho $f \colon \mathbb{R}^m \to \mathbb{R}^N$ Lipschitz, và cho $t > 1$. Tập $E$ các điểm mà tại đó $f$ khả vi với đạo hàm đơn ánh là một tập Borel. Nó là hợp của một số đếm được các tập Borel rời nhau $E_1, E_2, \dots$ có tính chất sau. Với mỗi $i$ có một ma trận đối xứng xác định dương $T_i$ cấp $m$ thỏa mãn
$$ \tfrac1t \, |T_i x - T_i y| \le |f(x) - f(y)| \le t \, |T_i x - T_i y| \qquad \text{với mọi } x, y \in E_i , $$ {#eq:lipf-linearization}
$$ \tfrac1t \, |T_i v| \le |Df(x) v| \le t \, |T_i v| \qquad \text{với mọi } x \in E_i \text{ và } v \in \mathbb{R}^m . $$ {#eq:lipf-linearization-derivative}
Nói riêng, $f$ là đơn ánh trên mỗi $E_i$.
:::

::: proof
Theo @lem:lipf-borel, tập $D$ các điểm mà tại đó $f$ khả vi là một tập Borel, và ánh xạ $Df$ là một ánh xạ Borel. Các ma trận đơn ánh tạo thành một tập mở. Vậy $E$ là một tập Borel.

Chọn $\delta > 0$ với $\frac1t + \delta < 1 < t - \delta$. Cho $\mathcal{T}$ là tập đếm được các ma trận đối xứng xác định dương cấp $m$ có các phần tử hữu tỉ. Với $T \in \mathcal{T}$ và $k \in \mathbb{N}$, cho $E(T, k)$ là tập các điểm $x \in E$ thỏa mãn
$$ \big( \tfrac1t + \delta \big) |Tv| \le |Df(x) v| \le (t - \delta) |Tv| \qquad \text{với mọi } v \in \mathbb{R}^m , $$ {#eq:lipf-model-derivative}
$$ |f(y) - f(x) - Df(x)(y - x)| \le \delta \, |T(y - x)| \qquad \text{với mọi } y \text{ có } |y - x| < \tfrac1k . $$ {#eq:lipf-model-remainder}
Do tính liên tục, chỉ cần đòi hỏi cả hai điều kiện với các vectơ $v$ và các điểm $y$ có tọa độ hữu tỉ. Với $v$ và $y$ cố định, mỗi điều kiện mô tả một tập Borel. Vậy $E(T, k)$ là một tập Borel.

*Các tập này phủ $E$.* Cho $x \in E$ và $M = Df(x)$, và cho $S$ là căn bậc hai trong @eq:lipf-square-root. Với $T \in \mathcal{T}$ ta có $\big| |Mv| - |Tv| \big| = \big| |Sv| - |Tv| \big| \le |S - T| \, |T^{-1}| \, |Tv|$. Nếu $T$ tiến tới $S$, thì $T^{-1}$ tiến tới $S^{-1}$, và nhân tử $|S - T| \, |T^{-1}|$ tiến tới $0$. Vậy @eq:lipf-model-derivative đúng với một $T \in \mathcal{T}$ nào đó. Hãy cố định nó. Vì $|y - x| \le |T^{-1}| \, |T(y - x)|$, định nghĩa của đạo hàm cho @eq:lipf-model-remainder với $k$ lớn.

*Các mảnh.* Chia $\mathbb{R}^m$ thành một số đếm được các hình lập phương nửa mở rời nhau $W$ có đường kính nhỏ hơn $\frac1k$. Cho $x, y \in E(T, k) \cap W$. Khi đó @eq:lipf-model-remainder áp dụng được, và cùng với @eq:lipf-model-derivative cho $v = y - x$ ta được
$$ |f(y) - f(x)| \le |Df(x)(y - x)| + \delta |T(y - x)| \le t \, |T(y - x)| , $$
$$ |f(y) - f(x)| \ge |Df(x)(y - x)| - \delta |T(y - x)| \ge \tfrac1t \, |T(y - x)| . $$
Vậy các tập $E(T, k) \cap W$ có cả hai tính chất. Có một số đếm được các tập này, và chúng phủ $E$. Đánh số chúng là $E_1', E_2', \dots$ và đặt $E_i = E_i' \setminus (E_1' \cup \dots \cup E_{i-1}')$. Vì $T_i$ là đơn ánh, @eq:lipf-linearization cho thấy $f$ là đơn ánh trên $E_i$.
:::

Vậy ảnh $f(E_i)$ là một bản sao của tập phẳng $T_i(E_i) \subset \mathbb{R}^m$, với sai số không quá nhân tử $t$ trong mỗi khoảng cách. Các mảnh là các tập Borel có hình dạng bất kỳ. Còn lại tập các điểm mà tại đó $Df$ không là đơn ánh. Ở Chương 3 ta chứng minh rằng ảnh của tập này có độ đo $0$ theo số chiều $m$.

::: example ex:lipf-bowl (Một cái bát chia thành mười sáu mảnh)
Cho $f(x) = \big( x_1, x_2, \frac12 |x|^2 \big)$ trên hình vuông đơn vị, với giá trị trong $\mathbb{R}^3$. Với hàm $h(x) = \frac12 |x|^2$, ta có đúng $h(x) - h(y) = p \cdot (x - y)$ với trung điểm $p = \frac12(x + y)$. Vậy
$$ |f(x) - f(y)|^2 = |x - y|^2 + \big( p \cdot (x - y) \big)^2 , \qquad |Df(p) v|^2 = |v|^2 + (p \cdot v)^2 . $$
Chia hình vuông thành $16$ ô bằng nhau, và với một ô có tâm $c$, cho $T_c$ là căn bậc hai của $Df(c)^{\mathsf T} Df(c) = I + c c^{\mathsf T}$. Trung điểm của hai điểm của một ô nằm trong ô đó. Vậy cả hai điều kiện của bổ đề đòi hỏi cùng một bất đẳng thức:
$$ \tfrac1t |T_c v| \le \big( |v|^2 + (p \cdot v)^2 \big)^{1/2} \le t \, |T_c v| \qquad \text{với mọi } p \text{ trong ô và mọi } v . $$
Chương trình trong @sec:lipf-computing cho $1.092$ (đã làm tròn) là số $t$ nhỏ nhất đối với $16$ ô, nên $t = 1.1$ là đủ. Với $4$ ô, chương trình cho $1.190$. @fig:lipf-linearization cho thấy các ô.
:::

::: figure fig:lipf-linearization {fig=n20-lipf-linearization width=0.95}
(a) Hình vuông đơn vị chia thành $16$ ô. (b) Mặt $x_3 = \frac12 (x_1^2 + x_2^2)$ trên các ô. Trên mỗi ô, ánh xạ trùng với một ánh xạ tuyến tính, sai khác nhân tử $t = 1.1$ trong mọi khoảng cách. Các mảnh phẳng (tô bóng) là ảnh của các ô qua các ánh xạ tuyến tính tại các tâm.
:::

Với một ánh xạ chỉ là Lipschitz, đạo hàm có thể nhảy trên một tập trù mật. Bổ đề vẫn tìm được các mảnh, nhưng chúng không còn là các ô nữa.

::: check chk:lipf-linearization
1. Cho $f \colon \mathbb{R} \to \mathbb{R}^2$ Lipschitz. Các ma trận $T_i$ là gì, và @eq:lipf-linearization-derivative nói gì về $|f'|$?
2. Vì sao $\delta$ phải thỏa mãn cả $\frac1t + \delta < 1$ lẫn $1 < t - \delta$ với dấu ngặt?
3. Bổ đề có đúng khi $m > N$ không? Khi đó $E$ là gì?
:::
