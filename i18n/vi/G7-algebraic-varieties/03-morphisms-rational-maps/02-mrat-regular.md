---
title: "Hàm chính quy"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/02-mrat-regular.md
source_hash: "ab69f502"
translator: agent
reviewed_by: ""
---

## Đa tạp tựa xạ ảnh

Đường thẳng afin, đường thẳng xạ ảnh và mặt phẳng bỏ đi gốc tọa độ nên cùng thuộc về một lý thuyết. Cả ba là các tập con mở của các đa tạp xạ ảnh.

::: definition def:mrat-quasi-projective (Đa tạp tựa xạ ảnh)
Một **đa tạp tựa xạ ảnh** là một tập con mở $X$ của một đa tạp xạ ảnh $Z \subseteq \mathbb{P}^n$, với tôpô Zariski mà nó có với tư cách một tập con của $\mathbb{P}^n$.
:::

::: lean def:mrat-quasi-projective
:::

Các đa tạp xạ ảnh là tựa xạ ảnh. Ta coi $\mathbb{A}^n$ là mảnh afin chuẩn $U_0$ của $\mathbb{P}^n$. Khi đó một đa tạp $X \subseteq \mathbb{A}^n$ là tập con mở $\overline{X} \cap U_0$ của bao đóng xạ ảnh của nó, nên nó là tựa xạ ảnh. Một tập con mở của một đa tạp tựa xạ ảnh là tựa xạ ảnh, và một tập con đóng cũng vậy. Như trong Chương 1, các đa tạp có thể khả quy. Khi một mệnh đề cần một đa tạp bất khả quy, chúng tôi nói rõ điều đó.

Thương $G/H$ của hai dạng cùng bậc có một giá trị tại mỗi điểm $p = [a]$ với $H(a) \ne 0$, vì một nhân tử $\lambda$ trong các tọa độ được giản ước. Đó là những hàm mà ta cho phép, gần mỗi điểm.

::: definition def:mrat-regular (Hàm chính quy)
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp tựa xạ ảnh. Một hàm $f : X \to k$ là một **hàm chính quy** nếu điều sau đúng với mỗi $p \in X$. Có một lân cận mở $U \subseteq X$ của $p$ và hai dạng $G$ và $H$ cùng bậc sao cho $H$ không có không điểm nào trong $U$ và $f = G/H$ trên $U$. Các hàm chính quy trên một tập mở $U \subseteq X$ lập thành tập $\mathcal{O}_X(U)$.
:::

::: lean def:mrat-regular
:::

Tổng và tích của các hàm chính quy là chính quy, nên $\mathcal{O}_X(U)$ là một $k$-đại số. Nếu một hàm chính quy $f$ không có không điểm nào thì $1/f = H/G$ là chính quy. Định nghĩa mang tính địa phương: một hàm là chính quy trên $U$ ngay khi nó chính quy trên mỗi tập của một phủ mở của $U$.

Trên một tập con của $\mathbb{A}^n = U_0$ ta có thể dùng các đa thức thay cho các dạng. Ở đó $G/H$ có giá trị của thương $G(1, x_1, \dots, x_n)/H(1, x_1, \dots, x_n)$. Ngược lại, một thương $g/h$ của các đa thức trở thành một thương của các dạng cùng bậc khi ta thuần nhất hóa và nhân với một lũy thừa của $x_0$. Điều tương tự đúng trong các mảnh khác $U_i$.

::: lemma lem:mrat-continuous (Không điểm và sự bằng nhau của các hàm chính quy) {lean="none: Mathlib has no regular functions on quasi-projective varieties, so their zero sets and their equality on dense sets have no statement there"}
Cho $X$ là một đa tạp tựa xạ ảnh và $f, g \in \mathcal{O}_X(X)$. Tập không điểm của $f$ là đóng trong $X$. Nếu $f = g$ trên một tập con trù mật của $X$ thì $f = g$.
:::

::: proof
Một tập con của $X$ là đóng nếu giao của nó với mỗi tập của một phủ mở là đóng trong tập đó. Trên một tập $U$ mà $f = G/H$, tập không điểm là $V(G) \cap U$, và nó đóng trong $U$. Với phần thứ hai hãy áp dụng phần thứ nhất cho $f - g$. Tập không điểm của nó là đóng và trù mật.
:::

## Hàm trên các đa tạp afin

Với một đa tạp afin $X$ bây giờ ta có hai loại hàm: các hàm đa thức của Chương 1, lập thành $k[X]$, và các hàm chính quy. Định nghĩa của một hàm chính quy cho phép nhiều thương khác nhau. Định lý tiếp theo nói rằng cộng lại chúng không cho điều gì mới.

::: theorem thm:mrat-affine-regular (Hàm chính quy trên một đa tạp afin) {lean="none: Mathlib has no regular functions on a principal open set of an affine variety as sets of points, so their description by b/a^m is not there"}
Cho $X \subseteq \mathbb{A}^n$ là một đa tạp afin và $a \in k[X]$. Một hàm trên tập mở chính $D(a)$ là chính quy khi và chỉ khi nó có dạng $b/a^m$ với $b \in k[X]$ và $m \ge 0$. Vậy $\mathcal{O}_X(D(a)) = k[X]_a$, và nói riêng $\mathcal{O}_X(X) = k[X]$.
:::

::: proof
Một hàm $b/a^m$ là một thương của các đa thức mà mẫu không có không điểm nào trong $D(a)$, nên nó là chính quy. Ngược lại cho $f$ chính quy trên $D(a)$.

*Một mẫu gần mỗi điểm.* Cho $p \in D(a)$. Có một lân cận $U \subseteq D(a)$ của $p$ và $g, h \in k[X]$ sao cho $h$ không có không điểm nào trong $U$ và $f = g/h$ trên $U$. Các tập mở chính là một cơ sở của tôpô, nên có một $e \in k[X]$ với $p \in D(e) \subseteq U$. Đặt $g_p = eg$ và $h_p = eh$. Khi đó $h_p(p) \ne 0$, và ta khẳng định rằng
$$ f\,h_p = g_p \quad \text{tại mọi điểm của } D(a) . $$ {#eq:mrat-one-denominator}
Trong $D(e)$ điều này đúng vì ở đó $f = g/h$. Ngoài $D(e)$ ta có $e = 0$, nên cả hai vế bằng $0$.

*Hữu hạn điểm là đủ.* Các hàm $h_p$ với mọi $p \in D(a)$ không có không điểm chung trong $D(a)$. Vậy $a$ triệt tiêu tại mọi không điểm chung của các $h_p$ trong $X$. Theo Nullstellensatz (@thm:avar-dictionary) một lũy thừa của $a$ nằm trong iđêan mà các $h_p$ sinh ra:
$$ a^m = c_1h_{p_1} + \dots + c_rh_{p_r} , \qquad c_i \in k[X] . $$
Tổng này là hữu hạn, và các tập $D(h_{p_1}), \dots, D(h_{p_r})$ đã phủ $D(a)$.

*Dán lại.* Ta nhân với $f$ và dùng @eq:mrat-one-denominator. Trên $D(a)$ ta được
$$ a^mf = c_1h_{p_1}f + \dots + c_rh_{p_r}f = c_1g_{p_1} + \dots + c_rg_{p_r} . $$
Vế phải là một phần tử $b$ của $k[X]$, nên $f = b/a^m$. Với $a = 1$ đây là khẳng định cuối cùng. Các phần tử khác nhau của $k[X]_a$ là các hàm khác nhau trên $D(a)$ (@prop:avar-principal).
:::

Chứng minh không dùng giả thiết $X$ bất khả quy. Bước nhân với $e$ là lý do: nó làm cho cả hai vế của @eq:mrat-one-denominator triệt tiêu trên những phần của $X$ mà ở đó ta không biết gì về $g/h$.

## Một hàm không có công thức toàn cục

Trên một tập mở không là tập mở chính, một thương có thể không đủ.

::: example ex:mrat-two-formulas (Hai thương, một hàm)
Cho $X = V(xw - yz) \subseteq \mathbb{A}^4$. Các điểm của $X$ là các ma trận với các hàng $(x, y)$ và $(z, w)$ và định thức $0$. Trên tập mở $U = D(y) \cup D(w)$ đặt
$$ f = \frac{x}{y} \ \text{ nếu } y \ne 0 , \qquad f = \frac{z}{w} \ \text{ nếu } w \ne 0 . $$
Nếu cả hai khác $0$ thì hai giá trị bằng nhau, vì $xw = yz$ (@fig:mrat-local). Vậy $f$ là chính quy trên $U$. Giá trị của nó là số $\lambda$ sao cho cột thứ nhất của ma trận bằng $\lambda$ nhân với cột thứ hai.

Không có một thương $g/h$ duy nhất nào với $g, h \in k[X]$ cho $f$ trên toàn bộ $U$. Giả sử có một thương như vậy, và $h$ không có không điểm nào trong $U$. Với $\lambda \in k$ cho $E_\lambda \subseteq X$ là mặt phẳng các ma trận có cột thứ nhất bằng $\lambda$ nhân với cột thứ hai. Nó có các tọa độ $y$ và $w$, và nó gặp phần bù của $U$ chỉ tại ma trận không $0$. Trên $E_\lambda$ đa thức $h$ có nhiều nhất một không điểm. Một đa thức khác hằng theo hai biến có vô hạn không điểm, nên $h$ là hằng số $h(0)$ trên $E_\lambda$, và $h(0) \ne 0$. Điều này đúng với mọi $\lambda$, và mọi điểm của $U$ nằm trong một $E_\lambda$ nào đó. Do đó $f = g/h(0)$ trên $U$ là một hàm đa thức. Trên $E_\lambda$ bỏ đi điểm $0$ nó có giá trị $\lambda$, nên nó cũng có giá trị $\lambda$ tại $0$. Nhưng $0$ nằm trong mọi mặt phẳng $E_\lambda$, mâu thuẫn.
:::

::: figure fig:mrat-local {fig=g7-mrat-local width=0.8}
Hàm $f$ của @ex:mrat-two-formulas. Trên $D(y)$ nó là $x/y$, trên $D(w)$ nó là $z/w$, và ở chỗ hai tập chồng lên nhau các thương bằng nhau. Ngoài cả hai tập, nơi $y = w = 0$, hàm không có giá trị.
:::

## Vành địa phương của một điểm

Đôi khi chỉ dáng điệu gần một điểm là quan trọng. Hai hàm chính quy, mỗi hàm được cho trên một lân cận mở của $p$, là *bằng nhau gần $p$* nếu chúng trùng nhau trên một lân cận nào đó của $p$. Các lớp của các hàm gần $p$ lập thành một vành $\mathcal{O}_{X,p}$. Các lớp có giá trị $0$ tại $p$ lập thành một iđêan $\mathfrak{m}_p$. Mọi lớp ngoài $\mathfrak{m}_p$ là một phần tử khả nghịch, vì $1/f$ là chính quy ở nơi $f \ne 0$. Vậy $\mathcal{O}_{X,p}$ là một [[local-ring|vành địa phương]] với iđêan tối đại $\mathfrak{m}_p$, và phép lấy giá trị tại $p$ cho $\mathcal{O}_{X,p}/\mathfrak{m}_p \cong k$. Ta gọi nó là *vành địa phương* của $X$ tại $p$. Nó không thay đổi khi ta thay $X$ bằng một lân cận mở của $p$.

::: proposition prop:mrat-local-ring (Vành địa phương của một đa tạp afin) {lean="none: Mathlib has no local ring of a variety at a point as germs of regular functions, so its identification with the localization is not there"}
Cho $X$ là một đa tạp afin, $p \in X$, và $M \subseteq k[X]$ là iđêan tối đại gồm các hàm triệt tiêu tại $p$. Khi đó $\mathcal{O}_{X,p}$ là địa phương hóa $k[X]_M$ của A7, @def:lclz-at-prime.
:::

::: proof
Một phân thức $g/h$ với $h(p) \ne 0$ cho một lớp trong $\mathcal{O}_{X,p}$, và mọi lớp sinh ra theo cách này theo @def:mrat-regular. Giả sử $g/h$ cho lớp $0$. Khi đó $g$ triệt tiêu trên một $D(e)$ nào đó với $e(p) \ne 0$. Vậy $eg = 0$ trong $k[X]$, và $g/h = 0$ trong $k[X]_M$.
:::

::: check chk:mrat-regular
1. Trên đường tròn $C$ trong $\mathbb{A}^2$ với $\operatorname{char} k \ne 2$, tìm một thương cho $f = (1 - x)/y$ xác định tại $(1, 0)$. $f(1, 0)$ là gì?
2. Những hàm nào là chính quy trên $\mathbb{A}^1 \setminus \{ 0, 1 \}$?
3. Cho $X = V(xy) \subseteq \mathbb{A}^2$ và $p = (1, 0)$. Chứng tỏ rằng $y$ là $0$ trong $\mathcal{O}_{X,p}$.
:::
