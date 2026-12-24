---
title: "Bốn đa tạp"
source: content/G9-differential-topology/06-morse-theory/07-mrse-examples.md
source_hash: "bda5c6b9"
translator: agent
reviewed_by: ""
---

Một hàm duy nhất với một công thức ngắn có thể cho ta đồng điều của một đa tạp có số chiều lớn. Ta tính với các hàm bậc hai trên các không gian xạ ảnh, với một vết trên $SO(3)$ và với một hàm độ cao trên các phân thớ mặt cầu.

## Các không gian xạ ảnh

::: example ex:mrse-cpn (Không gian xạ ảnh phức)
Trên $\mathbb{C}P^n$ ta dùng các đại diện $z = (z_0, \dots, z_n)$ với $\sum |z_j|^2 = 1$. Hàm
$$ f([z]) = \sum_{j=0}^{n} j \, |z_j|^2 $$ {#eq:mrse-cpn}
không phụ thuộc vào đại diện. Tại những điểm có $z_k \neq 0$, ta có thể chọn đại diện với $z_k > 0$. Khi đó các $z_j$ với $j \neq k$ là $n$ tọa độ phức trên tập mở $z_k \neq 0$, với các giá trị trong quả cầu đơn vị mở. Từ $|z_k|^2 = 1 - \sum_{j \neq k} |z_j|^2$ ta được
$$ f = k + \sum_{j \neq k} (j - k) \, |z_j|^2 . $$ {#eq:mrse-cpn-chart}
Trong bản đồ này, điểm tới hạn duy nhất là gốc tọa độ, tức là điểm $p_k$ với $z_k = 1$. Điểm này không suy biến, và $k$ tọa độ với $j < k$ cho $2k$ hướng âm. Các bản đồ phủ $\mathbb{C}P^n$. Vậy $f$ là một hàm Morse với $n + 1$ điểm tới hạn, có các chỉ số $0, 2, \dots, 2n$. Theo @cor:mrse-lacunary
$$ H_{2k}(\mathbb{C}P^n; \mathbb{Z}) \cong \mathbb{Z} \quad \text{với } 0 \leq k \leq n , $$
và mọi nhóm đồng điều khác bằng $0$. Điều này phù hợp với @prop:cell-cpn, nhưng ở đây ta không xét một ánh xạ dán nào. @fig:mrse-cp2 cho thấy trường hợp $n = 2$.
:::

::: figure fig:mrse-cp2 {fig=g9-mrse-cp2 width=0.62}
Ảnh của $\mathbb{C}P^2$ qua $(|z_0|^2, |z_1|^2, |z_2|^2)$ là một tam giác, và $f = |z_1|^2 + 2|z_2|^2$ là một hàm afin trên tam giác đó. Các đường nét chấm là các mức của nó. Chỉ số tại một đỉnh gấp đôi số cạnh đi xuống từ đỉnh này.
:::

::: example ex:mrse-rpn (Không gian xạ ảnh thực)
Cũng các công thức đó, với các số thực $x_j$ thay cho $z_j$, cho một hàm Morse trên $\mathbb{R}P^n$. Bây giờ các tọa độ với $j < k$ cho $k$ hướng âm. Vậy có một điểm tới hạn với mỗi chỉ số $0, 1, \dots, n$, và nguyên lý lỗ hổng không cho biết gì. Mọi $c_k$ đều bằng $1$.

Lấy $n = 2$. Trên $\mathbb{Z}/2$, các số Betti của $\mathbb{R}P^2$ là $1, 1, 1$ (@prop:coh-rp2), nên $f$ là hàm hoàn hảo. Trên $\mathbb{Q}$, theo @prop:cell-rpn các số này là $1, 0, 0$, và
$$ (1 + t + t^2) - 1 = (1 + t) \, t . $$
Vậy biên của ô $2$ chiều bằng $0$ theo modulo $2$ nhưng khác $0$ trên $\mathbb{Q}$: nó chạy hai lần qua ô $1$ chiều. Không có hàm Morse nào trên $\mathbb{R}P^2$ là hoàn hảo trên $\mathbb{Q}$, vì mỗi hàm như thế có ít nhất ba điểm tới hạn.
:::

Trong cả hai ví dụ, ta có thể thay các hệ số $0, 1, \dots, n$ bằng các số thực khác nhau bất kỳ $a_0, \dots, a_n$. Khi đó chỉ số của $p_k$ là số các $j$ với $a_j < a_k$, và gấp đôi số đó trong trường hợp phức.

## Nhóm quay

::: example ex:mrse-so3 (Một vết trên SO(3))
Cho $D = \operatorname{diag}(1, 2, 3)$ với các phần tử $d_1, d_2, d_3$, và cho $f(X) = \operatorname{tr}(DX)$ trên $SO(3)$. Với một ma trận phản đối xứng $A$, đường cong $X\exp(tA)$ nằm trong $SO(3)$, và mỗi vectơ tiếp xúc tại $X$ là vận tốc $XA$ của một đường cong như thế.

*Các điểm tới hạn.* Đạo hàm $\operatorname{tr}(DXA)$ bằng $0$ với mọi ma trận phản đối xứng $A$ khi và chỉ khi $S = DX$ đối xứng. Khi đó $S^2 = SS^T = DXX^TD = D^2$. Vậy $S$ giao hoán với $D^2 = \operatorname{diag}(1, 4, 9)$, và do đó $S$ là ma trận đường chéo. Vì thế $X = D^{-1}S = \operatorname{diag}(e_1, e_2, e_3)$ với $e_i = \pm 1$ và $e_1e_2e_3 = 1$. Có bốn ma trận như thế.

*Các chỉ số.* Tại một $X$ như thế, @eq:mrse-second-derivative với đường cong $X\exp(tA)$, trong đó $A = (a_{ij})$, cho
$$ \operatorname{Hess}_X f(XA, XA) = \operatorname{tr}(DXA^2) = -\sum_{i < j} (d_ie_i + d_je_j) \, a_{ij}^2 . $$ {#eq:mrse-so3}
Với $i < j$, dấu của $d_ie_i + d_je_j$ là $e_j$, vì $d_j > d_i$. Vậy chỉ số là số các cặp $i < j$ với $e_j = 1$.

| $(e_1, e_2, e_3)$ | $(1, -1, -1)$ | $(-1, 1, -1)$ | $(-1, -1, 1)$ | $(1, 1, 1)$ |
| --- | --- | --- | --- | --- |
| Giá trị | $-4$ | $-2$ | $0$ | $6$ |
| Chỉ số | $0$ | $1$ | $2$ | $3$ |

Vậy $SO(3)$ tương đương đồng luân với một phức có một ô trong mỗi số chiều $0, 1, 2, 3$.

*Vẫn là hàm đó.* Theo @thm:lgp-su2-so3, các quaternion đơn vị $q = q_0 + q_1i + q_2j + q_3k$ được ánh xạ lên $SO(3)$, và $q$ và $-q$ có cùng ảnh. Các phần tử trên đường chéo của ma trận quay là $q_0^2 + q_1^2 - q_2^2 - q_3^2$ và hai biểu thức tương tự. Vậy
$$ f = 6q_0^2 - 4q_1^2 - 2q_2^2 + 0 \cdot q_3^2 . $$
Đây là hàm của @ex:mrse-rpn trên $\mathbb{R}P^3 = SO(3)$ với bốn hệ số khác nhau. Theo @prop:cell-rpn, đồng điều trong các bậc từ $0$ đến $3$ lần lượt là $\mathbb{Z}$, $\mathbb{Z}/2$, $0$, $\mathbb{Z}$.
:::

## Các phân thớ mặt cầu trên mặt cầu 4 chiều

Gọi $\mathbb{H}$ là tập các quaternion và $S^3 \subset \mathbb{H}$ là tập các quaternion đơn vị. Với các số nguyên $h$ và $j$, lấy hai bản sao của $\mathbb{H} \times S^3$ và dán chúng tại các điểm có $u \neq 0$ bằng
$$ (u, v) \sim (u', v') = \left( \frac{u}{|u|^2} , \ \frac{u^h v u^j}{|u|^{h+j}} \right) . $$ {#eq:mrse-milnor-bundle}
Các tọa độ thứ nhất cho $S^4$, tức là hai bản sao của $\mathbb{R}^4$ với phép đổi tọa độ $u \mapsto u/|u|^2$. Vậy kết quả $M_{h,j}$ là một phân thớ trên $S^4$ với thớ $S^3$, và là một đa tạp đóng $7$ chiều. Chương 10 nghiên cứu trường hợp $h + j = 1$.

::: example ex:mrse-s3-bundles (Trường hợp $h + j = 0$)
Bây giờ $v' = u^hvu^{-h}$ có cùng phần thực với $v$. Vậy
$$ f = 2\operatorname{Re}(v) + \frac{1 - |u|^2}{1 + |u|^2} = 2\operatorname{Re}(v') - \frac{1 - |u'|^2}{1 + |u'|^2} $$ {#eq:mrse-bundle-function}
là một hàm trơn trên $M_{h,-h}$. Trong mỗi bản sao, nó là tổng của một hàm của $u$ và một hàm của $v$. Độ cao $\operatorname{Re}(v)$ trên $S^3$ có các điểm tới hạn là $-1$ với chỉ số $0$ và $1$ với chỉ số $3$. Trong mỗi bản sao, số hạng thứ hai có điểm tới hạn duy nhất là gốc tọa độ, là một điểm cực đại không suy biến trong bản sao thứ nhất và một điểm cực tiểu không suy biến trong bản sao thứ hai. Vậy có bốn điểm tới hạn.

| Điểm | $u' = 0$, $v' = -1$ | $u = 0$, $v = -1$ | $u' = 0$, $v' = 1$ | $u = 0$, $v = 1$ |
| --- | --- | --- | --- | --- |
| Giá trị | $-3$ | $-1$ | $1$ | $3$ |
| Chỉ số | $0$ | $4$ | $3$ | $7$ |

Các chỉ số $3$ và $4$ hơn kém nhau $1$, nên ta phải tìm ánh xạ biên $\partial_4 \colon \mathbb{Z} \to \mathbb{Z}$. Điểm chỉ số $4$ có giá trị thấp hơn. Vậy ô của nó được dán vào khi mới chỉ có ô $0$ chiều, và $\partial_4 = 0$. Phân thớ cho một chứng minh thứ hai. Các điểm có $v = 1$ và $v' = 1$ tạo thành một bản sao của $S^4$, là một lát cắt của phân thớ. Vậy phép chiếu $M_{h,-h} \to S^4$ có một nghịch đảo phải, và $H_4(M_{h,-h}) \to H_4(S^4) = \mathbb{Z}$ là toàn ánh. Do đó $\partial_4$ không đơn ánh, nên nó bằng $0$. Suy ra $H_k(M_{h,-h}; \mathbb{Z})$ là $\mathbb{Z}$ với $k = 0, 3, 4, 7$ và bằng $0$ với mọi $k$ khác, giống như các nhóm của $S^3 \times S^4$. Hàm này hoàn hảo trên mỗi trường.
:::

Với $h + j \neq 0$, phần thực của $v$ và phần thực của $v'$ khác nhau, và @eq:mrse-bundle-function không có nghĩa. Mục 10.3 có một hàm khác cho $h + j = 1$, chỉ với hai điểm tới hạn. Theo @thm:mrse-reeb các đa tạp đó đồng phôi với $S^7$, và Mục 10.4 chứng tỏ rằng một số trong các đa tạp đó không vi phôi với $S^7$.

## Một đa tạp vô hạn chiều

Đề tài của chính Morse không phải là độ cao trên một mặt. Ông nghiên cứu các đường nối hai điểm $p$ và $q$ của một đa tạp Riemann đầy đủ $M$, với hàm là tích phân của $|\gamma'(t)|^2$. Các điểm tới hạn của hàm này là các đường trắc địa từ $p$ đến $q$. Chỉ số của một đường trắc địa là hữu hạn. Nó bằng số các điểm bên trong đường trắc địa liên hợp với $p$ dọc theo đường đó, tính cả bội. Cho $q$ là một điểm không liên hợp với $p$ dọc theo bất kỳ đường trắc địa nào. Khi đó không gian các đường có kiểu đồng luân của một phức CW, với một ô số chiều $\lambda$ cho mỗi đường trắc địa chỉ số $\lambda$ [@milnor1963, Phần III]. Ta phát biểu điều này mà không chứng minh, và ta không dùng nó.

Bott áp dụng lý thuyết này cho các đường từ $I$ đến $-I$ trong nhóm $SU(2m)$. Các đường trắc địa ngắn nhất tạo thành một đa tạp Grassmann, và mọi đường trắc địa khác đều có chỉ số lớn. Kết quả là một định lý tuần hoàn cho các nhóm unita: khi $n$ lớn so với $i$, nhóm $\pi_i(U(n))$ chỉ phụ thuộc vào tính chẵn lẻ của $i$. Nó bằng $0$ với $i$ chẵn và là $\mathbb{Z}$ với $i$ lẻ [@bott1959]. Ta không chứng minh điều này.

::: check chk:mrse-examples
1. Ba điểm tới hạn của $5|z_0|^2 - |z_1|^2 + 2|z_2|^2$ trên $\mathbb{C}P^2$ có các chỉ số nào?
2. Hãy tìm các điểm tới hạn của $\operatorname{tr} X$ trên $SO(3)$. Đây có phải là một hàm Morse không?
3. Hãy tính $\chi(M_{h,-h})$ từ bảng các chỉ số. Định lý nào của Chương 4 cho cùng số này với mọi đa tạp đóng $7$ chiều?
:::
