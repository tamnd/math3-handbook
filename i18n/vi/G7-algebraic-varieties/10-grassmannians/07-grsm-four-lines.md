---
title: "Bốn đường thẳng"
source: content/G7-algebraic-varieties/10-grassmannians/07-grsm-four-lines.md
source_hash: "c10ded82"
translator: agent
reviewed_by: ""
---

## Định lý

Ta trở lại câu hỏi của @sec:grsm-opening. Cho $L_1, \dots, L_4$ là các đường thẳng trong $\mathbb{P}^3$ với các tọa độ Plücker $p_1, \dots, p_4 \in k^6$. Một đường thẳng $p$ cắt cả bốn đường khi và chỉ khi
$$ Q(p) = 0 \quad \text{và} \quad B(p_1, p) = B(p_2, p) = B(p_3, p) = B(p_4, p) = 0 . $$ {#eq:grsm-system}
Các số $b_{ij} = B(p_i, p_j)$ cho biết những đường nào trong bốn đường thẳng cắt nhau. Từ chúng ta lập
$$ x = b_{12}b_{34} , \quad y = b_{13}b_{24} , \quad z = b_{14}b_{23} , \qquad \Delta = x^2 + y^2 + z^2 - 2xy - 2yz - 2zx . $$ {#eq:grsm-delta}
Nếu ta nhân một trong các vectơ $p_i$ với $c \in k^*$ thì $x$, $y$ và $z$ được nhân với $c$, và $\Delta$ được nhân với $c^2$. Vậy điều kiện $\Delta \ne 0$ chỉ phụ thuộc vào các đường thẳng.

::: theorem thm:grsm-four-lines (Bốn đường thẳng) {lean="none: Mathlib has no Grassmannian G(2, 4) as a variety, so the two lines that meet four general lines have no statement there"}
Cho $k$ là một trường đóng đại số có đặc số bất kỳ.

1. Nếu $\Delta \ne 0$ thì có đúng hai đường thẳng trong $\mathbb{P}^3$ cắt cả bốn đường thẳng $L_1, \dots, L_4$. Điều kiện $\Delta \ne 0$ đúng trên một tập con mở khác rỗng của đa tạp bất khả quy $\mathrm{Gr}(2, 4)^4$.
2. Cho $L_1, L_2, L_3$ đôi một chéo nhau, và cho $L_4$ chéo với $L_2$. Khi đó có các tọa độ $(u, v)$ mà trong đó các đường thẳng là $u = 0$, $v = 0$, $u = v$ và $u = Av$ với một ma trận $A$ cỡ $2 \times 2$. Các đường cắt chung ứng với các đường thẳng riêng của $A$. Có hai đường nếu $A$ có hai trị riêng khác nhau, và một đường nếu $A$ chỉ có một trị riêng và không là ma trận vô hướng. Nếu $A$ là một ma trận vô hướng thì có vô hạn đường. Với các tọa độ Plücker của @ex:grsm-four-equations, $\Delta = (\operatorname{tr} A)^2 - 4 \det A$.
:::

::: proof
1. *Hai đường cắt chung.* Ta có $b_{ii} = 2Q(p_i) = 0$. Vậy ma trận đối xứng $(b_{ij})$ có các số không trên đường chéo, và khai triển định thức của nó cho $\det (b_{ij}) = \Delta$. Cho $\Delta \ne 0$. Khi đó $p_1, \dots, p_4$ độc lập tuyến tính, vì một hệ thức giữa chúng sẽ là một hệ thức giữa các hàng của $(b_{ij})$. Gọi $M$ là không gian sinh bởi chúng trong $k^6$, và gọi $M^\perp$ là không gian mọi $p$ thỏa mãn $B(p_i, p) = 0$ với mọi $i$. Dạng $B$ [[nondegenerate-form|không suy biến]] trên $k^6$, nên $\dim M^\perp = 6 - 4 = 2$. Nó không suy biến trên $M$, vì $\Delta \ne 0$, nên $M \cap M^\perp = 0$ và $k^6 = M \oplus M^\perp$. Do đó $B$ cũng không suy biến trên $M^\perp$.

   Cho $m, n$ là một cơ sở của $M^\perp$. Theo @eq:grsm-system các đường cắt chung là các không điểm $[s : t] \in \mathbb{P}^1$ của
$$ Q(sm + tn) = Q(m)s^2 + B(m, n)st + Q(n)t^2 . $$ {#eq:grsm-pencil-form}
   Ma trận của $B$ trong cơ sở $m, n$ có định thức $4Q(m)Q(n) - B(m, n)^2 \ne 0$. Vậy biệt thức của dạng @eq:grsm-pencil-form khác $0$. Dạng này khác $0$, và nó là tích của hai dạng tuyến tính (@prop:pvar-line-hypersurface). Nếu hai dạng ấy tỉ lệ với nhau thì dạng đã cho sẽ là $c(\alpha s + \beta t)^2$ với biệt thức $(2c\alpha\beta)^2 - 4c^2\alpha^2\beta^2 = 0$. Vậy có đúng hai không điểm. Lập luận này cũng đúng trong đặc số $2$.

   *Một tập mở.* Đa tạp $\mathrm{Gr}(2, 4)^4$ bất khả quy theo @prop:vdim-product. Trên mỗi tích của bốn bản đồ $\Delta$ là một đa thức theo các tọa độ của các bản đồ. Vậy $\Delta \ne 0$ là một điều kiện mở. Theo phần 2, phần này không dùng phần 1, ma trận đường chéo $A$ với các phần tử $0$ và $1$ cho bốn đường thẳng có $\Delta = 1$. Vậy tập mở khác rỗng.
2. *Các tọa độ.* Cho $L_i = \mathbb{P}(U_i)$ với các mặt phẳng $U_i \subset k^4$. Vì $U_1 \cap U_2 = 0$, ta có $k^4 = U_2 \oplus U_1$, và ta viết các vectơ là $(u, v)$ với $u \in U_2$ và $v \in U_1$. Vậy $L_1$ là $u = 0$ và $L_2$ là $v = 0$. Mặt phẳng $U_3$ chỉ giao với $U_1$ và $U_2$ tại $0$, nên cả hai phép chiếu $U_3 \to U_2$ và $U_3 \to U_1$ là các đẳng cấu. Do đó $U_3$ là đồ thị của một đẳng cấu $U_1 \to U_2$. Ta chọn một cơ sở của $U_1$ và lấy ảnh của nó làm cơ sở của $U_2$. Khi đó $L_3$ là $u = v$. Mặt phẳng $U_4$ chỉ giao với $U_2$ tại $0$. Vậy nó là đồ thị của một ánh xạ tuyến tính $U_1 \to U_2$, tức là $L_4$ là $u = Av$.

   *Các đường cắt chung.* Theo @ex:grsm-golden, với lập luận đúng cho mọi ma trận $A$, các đường cắt chung là các đường thẳng $T_a$ với các vectơ riêng $a$ của $A$. Các vectơ tỉ lệ với nhau cho cùng một đường thẳng. Các đường thẳng riêng khác nhau cho các đường thẳng khác nhau, vì $T_a$ cắt $L_2$ tại $[a : 0]$. Một ma trận $2 \times 2$ trên $k$ có hai đường thẳng riêng nếu các trị riêng của nó khác nhau. Nếu trị riêng duy nhất là $\lambda$ thì các đường thẳng riêng là các đường thẳng của $\ker(A - \lambda)$. Hạt nhân này có số chiều $1$, hoặc nó là $k^2$ và $A = \lambda$.

   *Số $\Delta$.* Với các tọa độ của @ex:grsm-four-equations ta được $b_{12} = b_{13} = b_{23} = b_{24} = 1$, $b_{14} = \det A$ và $b_{34} = 1 - \operatorname{tr} A + \det A$. Vậy $y = 1$, $z = \det A$ và $x = y + z - \operatorname{tr} A$. Vì $\Delta = (x - y - z)^2 - 4yz$, ta được $\Delta = (\operatorname{tr} A)^2 - 4\det A$.
:::

Trong phần 2 có đúng hai đường cắt chung khi và chỉ khi $\Delta \ne 0$, vì $\Delta$ là biệt thức của đa thức đặc trưng của $A$.

Các đường cắt chung $T_a$ của ba đường thẳng đầu phủ các điểm $[u : v]$ với $u$ và $v$ tỉ lệ với nhau, tức là mặt bậc hai $u_0v_1 = u_1v_0$ (@fig:grsm-ruling). Đường thẳng $L_4$ cắt nó tại hai điểm, hoặc tại một điểm, hoặc nằm trong nó.

::: figure fig:grsm-ruling {fig=g7-grsm-ruling width=0.7}
Ba đường thẳng chéo nhau nằm trên một mặt bậc hai, và các đường cắt chung của chúng là các đường thẳng của họ kia. Một đường thẳng thứ tư cắt mặt tại hai điểm. Qua mỗi điểm này có một đường thẳng cắt cả bốn đường.
:::

## Tính các đường cắt chung như thế nào

::: algorithm alg:grsm-transversals (Các đường cắt chung của bốn đường thẳng)
*Đầu vào:* các tọa độ Plücker $p_1, \dots, p_4$ của bốn đường thẳng trên một trường $K$. *Đầu ra:* các đường thẳng trên $K$ cắt cả bốn đường, hoặc câu trả lời “vô hạn trên một bao đóng đại số của $K$”.

1. Tìm một cơ sở của không gian mọi $p \in K^6$ thỏa mãn $B(p_i, p) = 0$ với $i = 1, 2, 3, 4$.
2. Nếu số chiều ít nhất là $3$, trả lời “vô hạn” và dừng.
3. Gọi $m, n$ là cơ sở đó. Tính dạng @eq:grsm-pencil-form. Nếu mọi hệ số của nó bằng $0$, trả lời “vô hạn” và dừng.
4. Tìm các không điểm $[s : t]$ của dạng này trong $\mathbb{P}^1(K)$. Trả về các đường thẳng $sm + tn$.
:::

Ở bước 2 câu trả lời là đúng: một không gian có số chiều ít nhất là $3$ cho một không gian xạ ảnh có số chiều ít nhất là $2$. Giao của nó với siêu mặt $Q = 0$ có số chiều ít nhất là $1$ (@cor:vdim-many-equations). Hàm `Transversals` trong `examples/G7/grassmannian` làm việc trên $\mathbb{F}_p$. Với ma trận của tỉ số vàng nó tìm được hai đường thẳng trên $\mathbb{F}_{11}$, một đường thẳng trên $\mathbb{F}_5$ và không có đường thẳng nào trên $\mathbb{F}_2$ và $\mathbb{F}_3$.

## Các quy tắc cho những vị trí đặc biệt

Có một cách cũ hơn để tìm ra số hai: đưa các đường thẳng vào một vị trí đặc biệt mà ở đó ta nhìn thấy câu trả lời.

::: proposition prop:grsm-rules (Các điều kiện trên các đường thẳng trong không gian) {lean="none: Mathlib has no lines and planes of P^3 with the incidence of lines, so these conditions on lines in space have no statement there"}
Cho $M, M'$ là các đường thẳng, $P, P'$ là các điểm và $H, H'$ là các mặt phẳng trong $\mathbb{P}^3$.

1. Cho $M$ và $M'$ cắt nhau tại đúng một điểm $P$ và nằm trong mặt phẳng $H$. Khi đó các đường thẳng cắt cả hai là các đường thẳng đi qua $P$ và các đường thẳng trong $H$.
2. Nếu $P \notin M$ thì các đường thẳng đi qua $P$ và cắt $M$ lập thành chùm của $P$ trong mặt phẳng chứa $P$ và $M$. Nếu $M \not\subset H$ thì các đường thẳng trong $H$ cắt $M$ lập thành chùm của điểm $M \cap H$ trong $H$.
3. Nếu $P \in H$, $P \notin M$ và $M \not\subset H$ thì có đúng một đường thẳng của chùm $(P, H)$ cắt $M$.
4. Nếu $P \ne P'$ thì có đúng một đường thẳng chứa $P$ và $P'$. Nếu $H \ne H'$ thì có đúng một đường thẳng nằm trong $H$ và $H'$. Nếu $P \notin H$ thì không có đường thẳng nào chứa $P$ và nằm trong $H$.
:::

::: proof
1. Cho $L$ cắt cả hai đường thẳng. Nếu $P \notin L$ thì $L$ cắt $M$ và $M'$ tại hai điểm khác nhau của $H$, nên $L \subset H$. Ngược lại, một đường thẳng đi qua $P$ cắt cả hai, và một đường thẳng trong $H$ cũng vậy, vì hai đường thẳng trong một mặt phẳng cắt nhau.
2. Một đường thẳng đi qua $P$ và một điểm của $M$ nằm trong mặt phẳng chứa $P$ và $M$, và mọi đường thẳng trong mặt phẳng này cắt $M$. Một đường thẳng trong $H$ cắt $M$ tại một điểm của $M \cap H$, và đây là một điểm duy nhất.
3. Điểm chung của đường thẳng với $M$ phải là điểm $M \cap H$. Nó khác $P$, nên có đúng một đường thẳng.
4. Đây là đại số tuyến tính.
:::

Trong thế kỷ mười chín các quy tắc này được viết dưới dạng tích và tổng. Với một cờ $P \in M \subset H$, cho $\sigma_1$ biểu thị điều kiện “cắt $M$”, $\sigma_2$ biểu thị “chứa $P$” và $\sigma_{11}$ biểu thị “nằm trong $H$”. Cho $\sigma_{21}$ biểu thị “chứa $P$ và nằm trong $H$”, và $\sigma_{22}$ biểu thị “là $M$”. Một tích có nghĩa là cả hai điều kiện đều đúng, mỗi điều kiện với cờ riêng của nó. Một tổng có nghĩa là một trong hai điều kiện đúng. Khi đó các quy tắc là
$$ \sigma_1^2 = \sigma_2 + \sigma_{11} , \quad \sigma_1\sigma_2 = \sigma_1\sigma_{11} = \sigma_{21} , \quad \sigma_1\sigma_{21} = \sigma_2^2 = \sigma_{11}^2 = \sigma_{22} , \quad \sigma_2\sigma_{11} = 0 . $$ {#eq:grsm-rules}
Bây giờ ta có thể tính như trong một vành:
$$ \sigma_1^4 = (\sigma_2 + \sigma_{11})^2 = \sigma_2^2 + 2\sigma_2\sigma_{11} + \sigma_{11}^2 = 2\sigma_{22} . $$ {#eq:grsm-sigma-four}
Cách tính với các điều kiện như thế này là **phép tính Schubert**. Kết quả nói rằng có hai đường thẳng cắt bốn đường thẳng cho trước.

::: example ex:grsm-special (Phép tính cho thấy điều gì)
Cho $L_1$ và $L_2$ cắt nhau tại điểm $P$ và sinh ra mặt phẳng $H$. Cho $L_3$ và $L_4$ cắt nhau tại $P'$ và sinh ra $H'$, với $P \notin H'$ và $P' \notin H$. Theo quy tắc 1 một đường cắt chung chứa $P$ hoặc nằm trong $H$, và nó chứa $P'$ hoặc nằm trong $H'$. Theo quy tắc 4 có đúng hai đường thẳng như thế: đường thẳng $PP'$ và đường thẳng $H \cap H'$. Chúng khác nhau, vì $P \notin H'$.

Vậy @eq:grsm-sigma-four là một phát biểu đúng về bốn đường thẳng ở vị trí đặc biệt này. Nó có nói gì về các vị trí khác không? Không, nếu không có một chứng minh rằng con số không thay đổi. Với bài toán của ta, ta có một chứng minh. Ở đây $b_{12} = b_{34} = 0$, nên $x = 0$ và $\Delta = (y - z)^2$. Số này khác $0$. Giả sử $\Delta = 0$. Nếu bốn điểm $p_i$ phụ thuộc tuyến tính thì có vô hạn đường thẳng cắt cả bốn đường. Nếu chúng độc lập thì $B$ suy biến trên không gian sinh bởi chúng, nên nó cũng suy biến trên không gian trực giao. Khi đó dạng @eq:grsm-pencil-form có biệt thức $0$, và nó không có đúng hai không điểm. Nhưng ở đây có đúng hai đường cắt chung. Con số hai của @thm:grsm-four-lines đúng với mọi bộ đường thẳng có $\Delta \ne 0$, cả các bộ đặc biệt lẫn các bộ tổng quát.
:::

Với các bài toán khác bước này khó hơn. Vào thời của Schubert người ta giả định rằng con số không thay đổi, miễn là nó vẫn hữu hạn. Bài toán thứ mười lăm của Hilbert đòi hỏi một chứng minh [@hilbert1902b]. Định lý dưới đây là một dạng của câu trả lời. Ta phát biểu nó mà không chứng minh. Một *cờ đầy đủ* $E$ trong $k^n$ là một xích các không gian con như trong @eq:grsm-flag, và $X_I(E)$ là đa tạp Schubert ứng với cờ $E$ thay cho cờ chuẩn. Đối chiều của nó trong $\mathrm{Gr}(r, n)$ là $r(n - r) - d(I)$.

::: theorem thm:grsm-schubert (Phép tính Schubert, chỉ phát biểu) {lean="none: Mathlib has no Schubert varieties with their intersections and no cohomology of Grassmannians, so Schubert calculus has no statement there"}
Cho $k$ đóng đại số có đặc số $0$, và cho $0 < r < n$.

1. Cho các đối chiều của $X_{I_1}, \dots, X_{I_m}$ có tổng $r(n - r)$. Có một tập mở khác rỗng gồm các danh sách $(E^1, \dots, E^m)$ những cờ đầy đủ mà với chúng $X_{I_1}(E^1) \cap \dots \cap X_{I_m}(E^m)$ là một tập hữu hạn. Số $N(I_1, \dots, I_m)$ các điểm của nó là như nhau với mọi danh sách trong tập mở này.
2. Có một vành giao hoán với các tính chất sau. Nhóm cộng của nó có một cơ sở gồm các phần tử $\sigma_I$, mỗi ô Schubert ứng với một phần tử. Số $N(I_1, \dots, I_m)$ là hệ số của lớp của một điểm trong tích $\sigma_{I_1} \cdots \sigma_{I_m}$.
:::

Phần 1 được suy ra từ định lý của Kleiman về các tịnh tiến tổng quát [@kleiman1974]. Với phần 2 xem [@kleimanlaksov1972] và các Chương 3 và 4 của [@eisenbudharris2016]. Với $\mathrm{Gr}(2, 4)$ vành này có sáu phần tử cơ sở: $1$ và $\sigma_1, \sigma_2, \sigma_{11}, \sigma_{21}, \sigma_{22}$, với các tích @eq:grsm-rules. Trong @exr:grsm-catalan và @exr:grsm-quintic ta dùng định lý này cho các đa tạp Grassmann khác.

::: check chk:grsm-four-lines
1. Các đường thẳng $L_1, L_2, L_3$ đôi một chéo nhau, và $L_4$ nằm trên mặt bậc hai của các đường cắt chung của chúng, trong họ của $L_1$. Có bao nhiêu đường cắt chung? Ma trận $A$ là gì?
2. Tính $\Delta$ nếu $L_1$ cắt cả $L_2$ và $L_3$. Định lý nói gì trong trường hợp này?
3. Dùng @eq:grsm-rules để tìm $\sigma_1^3$, và nói kết quả có nghĩa là gì.
:::
