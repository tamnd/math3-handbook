---
title: "Lời giải"
source: content/A9-lie-algebras/09-dynkin-classification/solutions.md
source_hash: "72008e18"
translator: agent
reviewed_by: ""
---


## Tự kiểm tra

::: answer chk:dynk-opening
1. Các hàng là $(2, -1, 0)$, $(-1, 2, -2)$ và $(0, -1, 2)$. Mũi tên đi từ $2$ đến $3$, nên $\alpha_3$ ngắn.
2. $B_6$ và $C_6$ có $6 \cdot 13 = 78$, và $E_6$ có $78$. Phương trình $n(n + 2) = 78$ không có nghiệm nguyên, và $n(2n - 1) = 78$ cũng không có.
3. $A_1$ với $2$ nghiệm, $A_3$ với $12$, và $B_3$ và $C_3$ với $18$ mỗi hệ. $A_5$ có $30$ nghiệm, $D_5$ có $40$, $B_5$ và $C_5$ có $50$, và $E_7$ có $126$.
:::

::: answer chk:dynk-cartan-matrix
1. Các hàng là $(2, -1, 0)$, $(-1, 2, -1)$ và $(0, -2, 2)$. Định thức là $2 \cdot (4 - 2) - (-1)(-2 - 0) = 4 - 2 = 2$.
2. Chiều cao $2$: $r = 0$ và $\langle\alpha_1, \alpha_2\rangle = -2$, nên $\alpha_1 + \alpha_2$ là một nghiệm. Dây của $\alpha_1$ dọc theo $\alpha_2$ có $q = 2$, nên $\alpha_1 + 2\alpha_2$ là một nghiệm có chiều cao $3$, còn $\alpha_1 + 3\alpha_2$ thì không. Dây của $\alpha_2$ dọc theo $\alpha_1$ có $q = 1$, nên $2\alpha_1 + \alpha_2$ không là nghiệm. Với $\beta = \alpha_1 + 2\alpha_2$ và $\alpha_1$ ta có $\langle\beta, \alpha_1\rangle = 2 - 2 = 0$ và $r = 0$, vì $2\alpha_2$ không là nghiệm. Vậy $q = 0$. Các nghiệm dương là $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$ và $\alpha_1 + 2\alpha_2$.
3. Không. Tổng của ba cột là $0$, nên định thức là $0$. Đồ thị Coxeter sẽ là một tam giác.
:::

::: answer chk:dynk-diagrams
1. Với $B_2$ có hai nét với mũi tên từ $1$ đến $2$, vì $\varepsilon_2$ ngắn. Với $C_2$ mũi tên đi từ $2$ đến $1$, vì $2\varepsilon_2$ dài. Phép đổi chỗ hai đỉnh là một đẳng cấu, nên hai sơ đồ là một.
2. Theo @exr:rsys-dual các đối nghiệm $\alpha_i^\vee$ tạo thành một cơ sở nghiệm của $\Phi^\vee$. Các phép ghép cặp của các nghiệm đối ngẫu là $\langle\alpha^\vee, \beta^\vee\rangle = \langle\beta, \alpha\rangle$. Vậy ma trận bị chuyển vị, các cạnh giữ nguyên, và mọi mũi tên đổi chiều.
3. Sơ đồ liên thông theo @prop:dynk-connected. Bắt đầu với một đỉnh và thêm từng đỉnh còn lại, mỗi đỉnh được nối với một đỉnh trước nó. Mỗi bước trong $n - 1$ bước cho ít nhất một cặp mới gồm hai đỉnh được nối.
:::

::: answer chk:dynk-admissible
1. Hai. Theo quy tắc 4 không có cạnh nào khác gặp $u$ hoặc $v$, và đồ thị liên thông.
2. Cho đồ thị có $m$ thành phần với $n_1, \dots, n_m$ phần tử. Theo quy tắc 1 và 2 thành phần $k$ có nhiều nhất $n_k - 1$ cặp được nối. Vậy có nhiều nhất $n - m$ cặp được nối. Nếu có $n - 1$ cặp, thì $m = 1$.
3. Chọn một cạnh kép và một đỉnh rẽ nhánh sao cho đường đi giữa chúng ngắn nhất có thể. Các cạnh của nó là cạnh đơn. Co nó lại thành một đỉnh. Tại đỉnh này có hai cạnh của cạnh kép và ít nhất hai cạnh nữa từ đỉnh rẽ nhánh. Vậy có ít nhất bốn cạnh, trái với quy tắc 4. Nếu cạnh kép ở ngay tại đỉnh rẽ nhánh, thì từ đầu đã có ít nhất bốn cạnh.
:::

::: answer chk:dynk-classification-diagrams
1. $p + q + r = 9$ và $r = 2$ cho $(5, 2, 2)$ và $(4, 3, 2)$. Đó là $D_7$ và $E_7$.
2. Ở đây $p = 2$ và $q = 3$, nên $(p - 1)(q - 1) = 2$. Trong bước 3 của chứng minh của @thm:dynk-diagrams số này phải nhỏ hơn $2$.
3. Ma trận được xác định bởi số thứ tự của đỉnh giữa, vì mọi cạnh là cạnh đơn. Vậy có $4$ ma trận. Đó là $4!/6$, trong đó $6$ là số các phép đối xứng của sơ đồ.
:::

::: answer chk:dynk-construction
1. $24$ nghiệm dương, và số chiều là $4 + 48 = 52$.
2. Nghiệm cao nhất là $\varepsilon_1 + \varepsilon_2$. Các nghiệm trực giao với nó là $\pm(\varepsilon_1 - \varepsilon_2)$ và $\pm\varepsilon_3$. Chúng tạo thành $A_1 \times A_1$.
3. Chiều cao của $\beta$ là $(\gamma, \beta)$. Với các nghiệm ngắn giá trị lớn nhất là $8$, tại $\varepsilon_1$, vì các vectơ nửa nguyên cho nhiều nhất $\tfrac12(8 + 3 + 2 + 1) = 7$. Vậy nghiệm ấy là $\varepsilon_1 = \alpha_1 + 2\alpha_2 + 3\alpha_3 + 2\alpha_4$.
:::

::: answer chk:dynk-isomorphism
1. Ở đây $c_{12} = -1$ và $c_{21} = -3$. Vậy $(\operatorname{ad} e_1)^4(e_2) = 0$ và $(\operatorname{ad} e_2)^2(e_1) = 0$, và cũng như vậy với $f_1$ và $f_2$.
2. Ánh xạ $\varphi(\beta) = -\beta$ là một đẳng cấu từ $\Phi$ đến $\Phi$. Áp dụng @thm:dynk-isomorphism với $L' = L$, $H' = H$ và $\varphi$ này.
3. Với $i = 1$ và $j = 2$ số mũ sai là $1 - c_{12} = 2$. Nó sẽ cho $[e_1, [e_1, e_2]] = 0$, nhưng phần tử này là $2E_{13}$. Hệ thức cho các $f_i$ với $i = 1$ và $j = 2$ cũng sai như vậy.
:::

::: answer chk:dynk-classification
1. $\mathfrak{so}_9$ và $\mathfrak{sp}_8$, vì $4 \cdot 9 = 36$. Các đại số khác có hạng $4$ có các số chiều $24$, $28$ và $52$. Tìm hệ nghiệm và đếm các nghiệm ngắn: có $8$ trong $B_4$ và $24$ trong $C_4$.
2. Bước đầu tiên. Trên $\mathbb{R}$ một phần tử của một đại số con xuyến có $\operatorname{ad}$ chéo hóa được trên $\mathbb{C}$, nhưng các trị riêng của nó không nhất thiết là số thực. Vậy có thể không có phân tích thành các không gian nghiệm trên $\mathbb{R}$. Chẳng hạn, $\mathfrak{so}_3(\mathbb{R})$ không chứa phần tử khác không nào có $\operatorname{ad}$ chéo hóa được trên $\mathbb{R}$. Nó không đẳng cấu với $\mathfrak{sl}_2(\mathbb{R})$, nhưng trên $\mathbb{C}$ cả hai trở thành $\mathfrak{sl}_2$.
3. Các đại số đơn có số chiều nhiều nhất là $11$ có các số chiều $3$, $8$ và $10$. Tổng duy nhất bằng $11$ là $8 + 3$. Vậy đại số duy nhất là $\mathfrak{sl}_3 \oplus \mathfrak{sl}_2$.
:::

::: answer chk:dynk-ade
1. $12$, là số các nghiệm dương của $D_4$.
2. $q(d) = 4 + 4 - 8 = 0$. Số này nhỏ hơn $1$, nên có vô hạn lớp biểu diễn có vectơ số chiều này. Đồ thị là đỉnh có bốn cạnh, và nó không nằm trong danh sách.
3. Cho $\beta_1 = \tfrac12(\alpha_1 + \alpha_3)$ và $\beta_2 = \alpha_2$. Khi đó $(\beta_1, \beta_1) = 1$, $(\beta_2, \beta_2) = 2$ và $(\beta_1, \beta_2) = -1$. Ma trận có các hàng $(2, -1)$ và $(-2, 2)$, và đó là $C_2$.
:::

## Bài tập

::: solution exr:dynk-b3-c3
Các cơ sở nghiệm là $\varepsilon_1 - \varepsilon_2, \varepsilon_2 - \varepsilon_3$ và sau đó $\varepsilon_3$ với $B_3$, $2\varepsilon_3$ với $C_3$. Các ma trận là
$$ B_3: \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -2 \\ 0 & -1 & 2 \end{pmatrix}, \qquad C_3: \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -2 & 2 \end{pmatrix} . $$
Mỗi ma trận là chuyển vị của ma trận kia. Nghiệm đối ngẫu của $\varepsilon_i \pm \varepsilon_j$ là chính nó, và nghiệm đối ngẫu của $\varepsilon_3$ là $2\varepsilon_3$. Vậy các nghiệm đối ngẫu của cơ sở nghiệm của $B_3$ là cơ sở nghiệm của $C_3$. Từ $\langle\alpha^\vee, \beta^\vee\rangle = \langle\beta, \alpha\rangle$ ta được ma trận chuyển vị.
:::

::: solution exr:dynk-det-an
Với $n = 1$ định thức là $2$, và với $n = 2$ nó là $4 - 1 = 3$. Với $n$ lớn hơn hãy dùng các phép biến đổi hàng không làm thay đổi định thức. Cộng $\tfrac12$ lần hàng $1$ vào hàng $2$. Phần tử đường chéo $2$ của hàng $2$ trở thành $2 - \tfrac12 = \tfrac32$, và phần tử đứng trước nó trở thành $0$. Cộng $\tfrac23$ lần hàng $2$ mới vào hàng $3$. Phần tử đường chéo của hàng này trở thành $2 - \tfrac23 = \tfrac43$. Cộng $\tfrac34$ lần hàng $3$ mới vào hàng $4$, và được $2 - \tfrac34 = \tfrac54$. Bây giờ ma trận là tam giác trên. Vậy các định thức là $2$, rồi $2 \cdot \tfrac32 = 3$, rồi $3 \cdot \tfrac43 = 4$, và $4 \cdot \tfrac54 = 5$. Trong mỗi trường hợp chúng là $n + 1$.
:::

::: solution exr:dynk-rank-two-dim
Hệ nghiệm của một đại số đơn là bất khả quy. Theo @thm:rsys-rank-two các hệ nghiệm bất khả quy có hạng $2$ là $A_2$, $B_2$ và $G_2$ với $6$, $8$ và $12$ nghiệm. Số chiều là $2$ cộng với số nghiệm, nên nó là $8$, $10$ hoặc $14$. Cả ba đều xuất hiện, với $\mathfrak{sl}_3$, $\mathfrak{so}_5$ và $\mathfrak{g}_2$. Đại số nửa đơn mà không đơn có hệ nghiệm $A_1 \times A_1$ với $4$ nghiệm. Nó là $\mathfrak{sl}_2 \oplus \mathfrak{sl}_2$ với số chiều $6$.
:::

::: solution exr:dynk-delete
Sơ đồ là xích $1, 3, 4, 5, 6, 7, 8$ với đỉnh $2$ được nối với $4$.

| Đỉnh bị xóa | Các thành phần | Kiểu |
| --- | --- | --- |
| $1$ | $\{2, \dots, 8\}$ | $D_7$ |
| $2$ | $\{1, 3, 4, 5, 6, 7, 8\}$ | $A_7$ |
| $3$ | $\{1\}$, $\{2, 4, 5, 6, 7, 8\}$ | $A_1$, $A_6$ |
| $4$ | $\{1, 3\}$, $\{2\}$, $\{5, 6, 7, 8\}$ | $A_2$, $A_1$, $A_4$ |
| $5$ | $\{1, 2, 3, 4\}$, $\{6, 7, 8\}$ | $A_4$, $A_3$ |
| $6$ | $\{1, 2, 3, 4, 5\}$, $\{7, 8\}$ | $D_5$, $A_2$ |
| $7$ | $\{1, \dots, 6\}$, $\{8\}$ | $E_6$, $A_1$ |
| $8$ | $\{1, \dots, 7\}$ | $E_7$ |
:::

::: solution exr:dynk-connected
1. Sơ đồ liên thông. Vậy ta có thể sắp thứ tự các nghiệm đơn thành $\beta_1, \dots, \beta_n$ sao cho mỗi $\beta_k$ với $k \geq 2$ được nối với một nghiệm trước nó. Ta chứng minh bằng quy nạp rằng $\sigma_k = \beta_1 + \dots + \beta_k$ là một nghiệm. Điều này đúng với $k = 1$. Nếu $\sigma_k$ là một nghiệm, thì $(\sigma_k, \beta_{k+1})$ là một tổng các số $\leq 0$, và ít nhất một số trong đó âm. Ngoài ra $\beta_{k+1} \neq \pm\sigma_k$, vì các nghiệm đơn độc lập. Vậy $\sigma_{k+1} = \sigma_k + \beta_{k+1}$ là một nghiệm theo @cor:rsys-difference. Với $k = n$ đó là khẳng định.

2. Giả sử $\Phi$ là hợp của các tập khác rỗng $\Phi_1$ và $\Phi_2$ trực giao với nhau. Mỗi nghiệm đơn nằm trong một trong hai tập. Cả hai chứa nghiệm đơn: nếu $\Phi_2$ không chứa nghiệm đơn nào, thì các phần tử của nó sẽ trực giao với một cơ sở của $E$. Viết nghiệm $\sigma = \alpha_1 + \dots + \alpha_n$ thành $\sigma_1 + \sigma_2$, trong đó $\sigma_k$ là tổng của các nghiệm đơn trong $\Phi_k$. Cả hai khác không theo (B1). Ta có thể giả sử $\sigma \in \Phi_1$. Khi đó $\sigma$ trực giao với $\Phi_2$, nên $0 = (\sigma, \sigma_2) = (\sigma_2, \sigma_2) > 0$, mâu thuẫn.

3. Cho $\Delta = \Delta_1 \cup \Delta_2$ là hai phần. Chúng trực giao với nhau. Ta khẳng định rằng mọi nghiệm dương là một tổ hợp của $\Delta_1$ hoặc một tổ hợp của $\Delta_2$. Nếu không, hãy lấy các tổng riêng trong phần 2 của @prop:rsys-add-simple cho một nghiệm không thuộc loại nào trong hai loại ấy. Tổng riêng thứ nhất là một nghiệm đơn. Vậy ở một bước nào đó ta đi từ một nghiệm $\beta$ là một tổ hợp của một phần, chẳng hạn $\Delta_1$, đến một nghiệm $\beta + \alpha$ với $\alpha \in \Delta_2$. Trong dây của $\beta$ dọc theo $\alpha$ ta có $r = 0$, vì $\beta - \alpha$ có các hệ số mang cả hai dấu. Ngoài ra $\langle\beta, \alpha\rangle = 0$. Vậy $q = r - 0 = 0$ theo @prop:rsys-strings, và $\beta + \alpha$ không là nghiệm. Đó là một mâu thuẫn. Vậy $\Phi$ là hợp của các nghiệm trong không gian sinh của $\Delta_1$ và các nghiệm trong không gian sinh của $\Delta_2$. Hai tập này khác rỗng và trực giao với nhau, và $\Phi$ khả quy.
:::

::: solution exr:dynk-rules
1. Cho chu trình có $k$ đỉnh. Nó có ít nhất $k$ cặp được nối, và $2(u, u') \leq -1$ với mỗi cặp. Vậy $(x, x) \leq k - k = 0$. Nhưng $x \neq 0$ vì $U$ độc lập. Vậy không có chu trình.

2. Hai đỉnh $v_i$ và $v_j$ với $j > i + 1$ không được nối, vì không có chu trình. Vậy $v = \sum v_i$ có $(v, v) = k - (k - 1) = 1$. Cũng theo phần 1, mỗi $u_j$ chỉ được nối với một đỉnh của xích, nên $(v, u_j) = -\sqrt{m_j}/2$. Ta được
$$ (x, x) = 4(v, v) + 4\sum_j \sqrt{m_j}\,(v, u_j) + \Bigl(\sum_j \sqrt{m_j}\,u_j, \sum_j \sqrt{m_j}\,u_j\Bigr) . $$
Số hạng thứ nhất là $4$ và số hạng thứ hai là $-2\sum m_j$. Hai $u_j$ khác nhau được nối với xích thì không được nối với nhau, vì điều này sẽ khép kín một chu trình. Vậy số hạng cuối cùng là $\sum m_j$. Gộp lại, $(x, x) = 4 - \sum m_j$. Vì $x \neq 0$, số này dương, và $\sum m_j \leq 3$.

3. Với $k = 1$ xích là một đỉnh, và $\sum m_j$ là số cạnh tại đỉnh ấy. Đó là quy tắc 4. Trong bước 2 của chứng minh của @thm:dynk-diagrams ta có hai chỗ đặc biệt và một xích gồm các cạnh đơn giữa chúng. Ít nhất hai cạnh rời khỏi xích tại mỗi đầu mút, hoặc ít nhất bốn cạnh rời khỏi đỉnh duy nhất của nó. Vậy $\sum m_j \geq 4$, và phần 2 cho mâu thuẫn mà không cần một tập chấp nhận được mới.
:::

::: solution exr:dynk-highest-g2
Ta có $\langle\alpha_1, \alpha_2\rangle = -1$ và $\langle\alpha_2, \alpha_1\rangle = -3$. Dây của $\alpha_2$ dọc theo $\alpha_1$ có $r = 0$ và $q = 3$. Vậy $\alpha_1 + \alpha_2$, $2\alpha_1 + \alpha_2$ và $3\alpha_1 + \alpha_2$ là các nghiệm. Cho $\beta = 3\alpha_1 + \alpha_2$. Khi đó $\langle\beta, \alpha_2\rangle = -3 + 2 = -1$, và $\beta - \alpha_2 = 3\alpha_1$ không là nghiệm. Vậy $q = 1$, và $\theta = 3\alpha_1 + 2\alpha_2$ là một nghiệm.

Bây giờ ta thử $\theta$. Ta có $\langle\theta, \alpha_1\rangle = 6 - 6 = 0$, và $\theta - \alpha_1 = 2(\alpha_1 + \alpha_2)$ không là nghiệm. Vậy $r = q = 0$, và $\theta + \alpha_1$ không là nghiệm. Ta có $\langle\theta, \alpha_2\rangle = -3 + 4 = 1$. Ở đây $\theta - \alpha_2$ là một nghiệm còn $\theta - 2\alpha_2$ thì không, nên $r = 1$ và $q = 0$. Vậy $\theta + \alpha_2$ không là nghiệm. Theo @prop:dynk-highest, $\theta$ là nghiệm cao nhất.

Có $12$ nghiệm, nên các nghiệm dương là $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$, $2\alpha_1 + \alpha_2$, $3\alpha_1 + \alpha_2$ và $\theta$. Lấy $(\alpha_1, \alpha_1) = 2$, $(\alpha_2, \alpha_2) = 6$ và $(\alpha_1, \alpha_2) = -3$. Khi đó $a\alpha_1 + b\alpha_2$ có bình phương độ dài $2a^2 - 6ab + 6b^2$. Nó là $2$ với $\alpha_1$, $\alpha_1 + \alpha_2$ và $2\alpha_1 + \alpha_2$, và $6$ với ba nghiệm còn lại. Vậy $2\alpha_1 + \alpha_2$ là nghiệm cao nhất trong các nghiệm ngắn.
:::

::: solution exr:dynk-so6
1. $\Lambda^4V$ được sinh bởi $e_1 \wedge e_2 \wedge e_3 \wedge e_4$, nên $B$ được xác định, và nó song tuyến tính. Ta có $(v \wedge w) \wedge (v' \wedge w') = (v' \wedge w') \wedge (v \wedge w)$, vì ta chuyển hai vectơ qua hai vectơ khác và thực hiện bốn phép đổi chỗ. Vậy $B$ đối xứng. Trong cơ sở $e_i \wedge e_j$ với $i < j$, mỗi vectơ có $B = \pm1$ với vectơ của hai chỉ số còn lại và $B = 0$ với mọi vectơ khác. Vậy $B$ không suy biến.

2. Ma trận $x$ tác động lên $\Lambda^4V$ bằng tổng trên bốn thừa số, và đó là phép nhân với $\operatorname{tr}(x) = 0$. Tác động tuân theo quy tắc tích, nên $x\omega \wedge \omega' + \omega \wedge x\omega' = x(\omega \wedge \omega') = 0$.

3. Theo phần 2, tác động cho một đồng cấu từ $\mathfrak{sl}_4$ đến đại số $\mathfrak{so}(\Lambda^2V, B)$ gồm các ánh xạ tuyến tính thỏa mãn phương trình của phần 2. Hạt nhân của nó là một iđêan. Hạt nhân không là toàn bộ $\mathfrak{sl}_4$, vì $E_{12}(e_2 \wedge e_3) = e_1 \wedge e_3 \neq 0$. Vì $\mathfrak{sl}_4$ đơn, hạt nhân là $0$. Không gian $\Lambda^2V$ có số chiều $6$. Trên $\mathbb{C}$ hai dạng đối xứng không suy biến bất kỳ trên nó chỉ khác nhau một phép đổi cơ sở, nên $\mathfrak{so}(\Lambda^2V, B) \cong \mathfrak{so}_6$. Cả hai đại số có số chiều $15$, nên đơn ánh này là một đẳng cấu.
:::

::: solution exr:dynk-serre-sl3
Ta có $h_1 = E_{11} - E_{22}$ và $h_2 = E_{22} - E_{33}$. Chúng là các ma trận đường chéo, nên (S1) đúng. Với (S2) ta tính $[E_{12}, E_{32}] = 0$ và $[E_{23}, E_{21}] = 0$. Với (S3) ta dùng $[h, E_{ij}] = (h_{ii} - h_{jj})E_{ij}$ cho một ma trận đường chéo $h$. Vậy $[h_1, e_1] = 2e_1$, $[h_1, e_2] = -e_2$, $[h_2, e_1] = -e_1$ và $[h_2, e_2] = 2e_2$. Các $f_i$ có dấu ngược lại. Với (S4) số mũ là $2$. Ta có $[e_1, e_2] = E_{13}$. Khi đó $[E_{12}, E_{13}] = 0$ và $[E_{23}, E_{13}] = 0$. Phép chuyển vị cho các hệ thức của các $f_i$.

Các phần tử này sinh ra $\mathfrak{sl}_3$: ta được $E_{13} = [e_1, e_2]$ và $E_{31} = [f_2, f_1]$. Cùng với $e_1, e_2, f_1, f_2, h_1, h_2$ đó là $8$ phần tử độc lập.
:::

::: solution exr:dynk-serre-so5
Các nghiệm của $B_2$ là $\pm\varepsilon_1 \pm \varepsilon_2$, $\pm\varepsilon_1$ và $\pm\varepsilon_2$. Ta dùng phần 3 của @prop:rtsp-string: móc của hai không gian nghiệm là toàn bộ không gian nghiệm của tổng nếu tổng là một nghiệm. Nó là $0$ nếu tổng không là nghiệm và cũng khác $0$.

- $\alpha_1 + \alpha_2 = \varepsilon_1$ là một nghiệm, nhưng $2\alpha_1 + \alpha_2 = 2\varepsilon_1 - \varepsilon_2$ thì không. Vậy $[e_1, [e_1, e_2]] = 0$.
- $\alpha_1 + 2\alpha_2 = \varepsilon_1 + \varepsilon_2$ là một nghiệm. Vậy $[e_2, [e_2, e_1]] \neq 0$.
- $\alpha_1 + 3\alpha_2 = \varepsilon_1 + 2\varepsilon_2$ không là nghiệm. Vậy $[e_2, [e_2, [e_2, e_1]]] = 0$.

Phần tử $h_1$ tác động lên $e_2$ bằng $\langle\alpha_2, \alpha_1\rangle = c_{21} = -1$, và $h_2$ tác động lên $e_1$ bằng $\langle\alpha_1, \alpha_2\rangle = c_{12} = -2$. Trong @ex:dynk-serre-sp4 hai số này là $-2$ và $-1$. Hai đại số đẳng cấu với nhau, nhưng đẳng cấu ấy đổi chỗ các số $1$ và $2$ của các nghiệm đơn.
:::

::: solution exr:dynk-diagrams
1. Theo quy tắc 3 không có chu trình. Giả sử có hai trong số những chỗ sau: các cạnh bội, hoặc các đỉnh có ba đỉnh kề. Như trong lời giải phần 3 của @exr:dynk-rules, xích giữa hai chỗ gần nhau nhất có ít nhất bốn cạnh đến các đỉnh khác, trái với phần 2 của bài tập ấy. Vậy có nhiều nhất một chỗ như vậy. Không đỉnh nào có bốn đỉnh kề, theo quy tắc 4. Nếu có một cạnh ba, thì không có cạnh nào khác gặp nó theo quy tắc 4, và đồ thị là một cặp. Nếu có một cạnh kép, thì đồ thị là một xích. Nếu có một đỉnh có ba đỉnh kề, thì đồ thị là $T_{p,q,r}$. Nếu không có chỗ nào như vậy, thì nó là một xích gồm các cạnh đơn.

2. Cho $x = \sum c_u u$, chỉ với các cạnh đơn. Khi đó $2(x, u) = 2c_u - \sum c_{u'}$, trong đó tổng lấy trên các đỉnh kề $u'$ của $u$. Nếu mọi số này là $0$, thì $(x, x) = \sum c_u(x, u) = 0$. Vậy ta cần các hệ số sao cho hệ số của mỗi đỉnh bằng một nửa tổng các hệ số của những đỉnh kề nó. Ta viết mỗi nhánh bắt đầu ngay cạnh tâm và đi ra đến đầu mút.

| Cây | Tâm | Nhánh thứ nhất | Nhánh thứ hai | Nhánh thứ ba |
| --- | --- | --- | --- | --- |
| $T_{3,3,3}$ | $3$ | $2, 1$ | $2, 1$ | $2, 1$ |
| $T_{4,4,2}$ | $4$ | $3, 2, 1$ | $3, 2, 1$ | $2$ |
| $T_{6,3,2}$ | $6$ | $5, 4, 3, 2, 1$ | $4, 2$ | $3$ |

Tại các tâm ta kiểm tra $6 = 2 + 2 + 2$, $8 = 3 + 3 + 2$ và $12 = 5 + 4 + 3$. Dọc theo các nhánh điều kiện là rõ ràng.

3. Cho xích là $u_1, u_2, u_3, v_2, v_1$ với cạnh kép giữa $u_3$ và $v_2$. Đặt $x = u_1 + 2u_2 + 3u_3 + 2\sqrt2\,v_2 + \sqrt2\,v_1$. Khi đó $(x, u_1) = 1 - 1 = 0$ và $(x, u_2) = 2 - \tfrac12 - \tfrac32 = 0$. Tại cạnh kép
$$ (x, u_3) = 3 - \tfrac12 \cdot 2 - \tfrac{\sqrt2}{2} \cdot 2\sqrt2 = 0, \qquad (x, v_2) = 2\sqrt2 - \tfrac{\sqrt2}{2} \cdot 3 - \tfrac12\sqrt2 = 0 . $$
Ngoài ra $(x, v_1) = \sqrt2 - \tfrac12 \cdot 2\sqrt2 = 0$. Vậy $(x, x) = 0$.

4. Một tập chấp nhận được là độc lập, nên không gian sinh của nó không chứa vectơ $x \neq 0$ nào có độ dài $0$. Theo quy tắc 1 đồ thị không chứa đồ thị nào trong bốn đồ thị của phần 2 và 3. Xét $T_{p,q,r}$ với $p \geq q \geq r \geq 2$. Nó không chứa $T_{3,3,3}$, nên $r = 2$. Nó không chứa $T_{4,4,2}$, nên $q \leq 3$. Nếu $q = 3$, nó không chứa $T_{6,3,2}$, nên $p \leq 5$. Vậy ta có $T_{p,2,2}$, $T_{3,3,2}$, $T_{4,3,2}$ và $T_{5,3,2}$, tức là $D_n$, $E_6$, $E_7$ và $E_8$. Bây giờ xét một xích có một cạnh kép, với $p$ đỉnh ở một bên và $q \leq p$ đỉnh ở bên kia. Nó không chứa xích của phần 3, nên $q = 1$ hoặc $p = q = 2$. Một xích chỉ có cạnh đơn là $A_n$.

Một cạnh đơn không có mũi tên. Cặp với một cạnh ba và cặp với một cạnh kép có mỗi cặp một sơ đồ, vì phép đổi chỗ hai đỉnh đổi chiều mũi tên. Đó là $G_2$ và $B_2$. Với một xích có $n \geq 3$ đỉnh và cạnh kép ở một đầu có hai mũi tên. Mũi tên hướng về phía đầu ấy của xích cho $B_n$, và mũi tên hướng ra xa nó cho $C_n$. Đẳng cấu duy nhất của đồ thị là phép đồng nhất, nên hai sơ đồ này khác nhau. Với $p = q = 2$ phép đảo ngược xích đổi chỗ hai mũi tên, nên có một sơ đồ $F_4$.
:::

::: solution exr:dynk-cartan-determines
Cho $C$ là ma trận Cartan chung. Khi đó $s_i(\alpha_j) = \alpha_j - c_{ji}\alpha_i$ và $s'_i(\alpha'_j) = \alpha'_j - c_{ji}\alpha'_i$. Vậy $f(s_i(\alpha_j)) = s'_i(f(\alpha_j))$ với mọi $j$. Các $\alpha_j$ tạo thành một cơ sở, nên $f \circ s_i = s'_i \circ f$.

Theo phần 3 của @prop:rsys-add-simple một nghiệm dương là $\beta = w(\alpha_j)$ với một tích $w = s_{i_1} \cdots s_{i_p}$. Cho $w' = s'_{i_1} \cdots s'_{i_p}$. Khi đó $f(\beta) = w'(\alpha'_j)$ là một nghiệm của $\Phi'$ theo (R3). Cùng với các nghiệm đối ta được $f(\Phi) \subseteq \Phi'$. Cùng lập luận ấy với $f^{-1}$ cho $f(\Phi) = \Phi'$.

Ánh xạ $s_\beta$ là $w s_j w^{-1}$, vì $w$ giữ nguyên tích trong. Tương tự $s'_{f(\beta)} = w' s'_j w'^{-1}$. Từ $f \circ w = w' \circ f$ ta được $f \circ s_\beta = s'_{f(\beta)} \circ f$. Với một nghiệm $\gamma$ ta áp dụng cả hai vế cho $\gamma$ và được
$$ f(\gamma) - \langle\gamma, \beta\rangle f(\beta) = f(\gamma) - \langle f(\gamma), f(\beta)\rangle f(\beta) . $$
Vậy $\langle\gamma, \beta\rangle = \langle f(\gamma), f(\beta)\rangle$. Với $\beta$ âm cả hai vế đổi dấu. Vậy $f$ là một đẳng cấu của các hệ nghiệm.
:::

::: solution exr:dynk-f4
1. Ta có $|T(x)|^2 = \tfrac14\bigl((x_1 + x_2)^2 + (x_1 - x_2)^2 + (x_3 + x_4)^2 + (x_3 - x_4)^2\bigr) = \tfrac12|x|^2$. Ảnh của các vectơ dài là $T(\varepsilon_1 + \varepsilon_2) = \varepsilon_1$, $T(\varepsilon_1 - \varepsilon_2) = \varepsilon_2$, $T(\varepsilon_3 + \varepsilon_4) = \varepsilon_3$ và $T(\varepsilon_3 - \varepsilon_4) = \varepsilon_4$. Với $i \in \{1, 2\}$ và $j \in \{3, 4\}$ mọi tọa độ của $T(\pm\varepsilon_i \pm \varepsilon_j)$ là $\pm\tfrac12$. Ánh xạ $T$ đơn ánh, nên $16$ vectơ này có $16$ ảnh khác nhau. Vậy $T(\Phi_l) = \Phi_s$. Một phép tính cho $T(T(x)) = \tfrac12x$. Vậy $2T(\Phi_s) = 2T(T(\Phi_l)) = \Phi_l$.

2. Cho $\Phi = \Phi_l \cup \Phi_s$. (R1) đúng. Các độ dài là $1$ và $\sqrt2$, và mọi tọa độ là số hữu tỉ. Vậy nếu $v$ và $cv$ thuộc $\Phi$, thì $c = \pm1$, và (R2) đúng.

Cho $\alpha$ dài. Phép phản xạ của $\varepsilon_i - \varepsilon_j$ đổi chỗ hai tọa độ. Phép phản xạ của $\varepsilon_i + \varepsilon_j$ đổi chỗ chúng và đổi cả hai dấu. Vậy $s_\alpha$ biến $\Phi_l$ và $\Phi_s$ thành chính chúng. Phép ghép cặp $\langle\beta, \alpha\rangle = (\beta, \alpha)$ là một tổng hoặc một hiệu của hai tọa độ của $\beta$, nên nó là một số nguyên với $\beta \in \Phi$.

Cho $\alpha$ ngắn, tức là $\alpha = T(\alpha')$ với $\alpha'$ dài. Ánh xạ $T$ nhân mọi tích trong với $\tfrac12$. Vậy $s_\alpha = T s_{\alpha'} T^{-1}$ và $\langle\beta, \alpha\rangle = \langle T^{-1}(\beta), \alpha'\rangle$. Theo phần 1, $T^{-1}(\Phi_s) = \Phi_l$ và $T^{-1}(\Phi_l) = 2\Phi_s$. Trường hợp thứ nhất áp dụng cho $\alpha'$. Vậy các phép ghép cặp là số nguyên, $s_\alpha(\Phi_s) = T s_{\alpha'}(\Phi_l) = T(\Phi_l) = \Phi_s$ và $s_\alpha(\Phi_l) = T s_{\alpha'}(2\Phi_s) = 2T(\Phi_s) = \Phi_l$. Vậy (R3) và (R4) đúng.

3. $\Phi_l$ là hệ nghiệm $D_4$. Nó bất khả quy và sinh ra $\mathbb{R}^4$. Nếu $\Phi$ là hợp của hai phần khác rỗng trực giao với nhau, thì $\Phi_l$ sẽ nằm trong một phần. Khi đó phần kia sẽ trực giao với $\mathbb{R}^4$, và điều này không thể xảy ra. Vậy $\Phi$ bất khả quy, có hạng $4$ với $48$ nghiệm. Các kiểu khác có hạng $4$ có $20$, $32$, $32$ và $24$ nghiệm. Vậy kiểu là $F_4$.
:::

::: solution exr:dynk-e8
1. Có $9 \cdot 8 = 72$ vectơ $\varepsilon_i - \varepsilon_j$ và $2 \cdot \binom93 = 168$ vectơ khác, nên có $240$ vectơ. Cho $M$ là tập các vectơ $ch + a$ trong $E$ với $c \in \mathbb{Z}$ và $a \in \mathbb{Z}^9$. Nó đóng với các tổng và các hiệu. Một vectơ của $M$ có tổng tọa độ $0$, nên $\sum a_i = -3c$, và $(h, a) = -c$. Ngoài ra $(h, h) = 1$. Với $x = ch + a$ và $y = dh + b$ trong $M$ ta được
$$ (x, y) = cd + c(h, b) + d(h, a) + (a, b) = cd - cd - cd + (a, b) = (a, b) - cd \in \mathbb{Z} . $$

Bây giờ cho $(x, x) = 2$. Vì $3h$ có các tọa độ nguyên, ta có thể lấy $c \in \{0, 1, -1\}$. Nếu $c = 0$, thì $x$ có các tọa độ nguyên với tổng $0$ và bình phương độ dài $2$, nên $x = \varepsilon_i - \varepsilon_j$. Nếu $c = 1$, thì $\sum a_i^2 = 3$ và $\sum a_i = -3$. Vậy $\sum(a_i^2 + a_i) = 0$. Mọi số hạng là số nguyên $\geq 0$, nên $a_i \in \{0, -1\}$, và đúng ba số trong đó là $-1$. Vậy $x = h - \varepsilon_i - \varepsilon_j - \varepsilon_k$. Với $c = -1$ ta được các vectơ đối của những vectơ này. Vậy $\Psi$ là tập mọi $x \in M$ với $(x, x) = 2$.

Các tiên đề suy ra như với $E_8$ trong phần chính của chương. $\Psi$ hữu hạn, sinh ra $E$ và không chứa $0$. Mọi vectơ có cùng độ dài, nên (R2) đúng. Ta có $\langle\beta, \alpha\rangle = (\beta, \alpha) \in \mathbb{Z}$. Vectơ $s_\alpha(\beta) = \beta - (\beta, \alpha)\alpha$ thuộc $M$ và có độ dài $\sqrt2$, nên nó thuộc $\Psi$.

2. Cho $\gamma \in E$ có các tọa độ $\gamma_i = \tfrac53 - i$ với $i \leq 8$ và $\gamma_9 = \tfrac{68}{3}$. Tổng là $\tfrac{40}{3} - 36 + \tfrac{68}{3} = 0$, nên $(\gamma, h) = 0$. Ta tính các tích với $\Psi$ sai khác dấu.

- Với $i < j \leq 8$: $(\gamma, \varepsilon_i - \varepsilon_j) = j - i$.
- Với $i \leq 8$: $(\gamma, \varepsilon_9 - \varepsilon_i) = 21 + i$.
- Với $i < j < k \leq 8$: $(\gamma, h - \varepsilon_i - \varepsilon_j - \varepsilon_k) = i + j + k - 5 \geq 1$.
- Với $i < j \leq 8$: $(\gamma, h - \varepsilon_i - \varepsilon_j - \varepsilon_9) = i + j - 26 \leq -11$.

Mọi số này là số nguyên và khác $0$. Bảy vectơ $\varepsilon_i - \varepsilon_{i+1}$ có giá trị $1$, và $h - \varepsilon_1 - \varepsilon_2 - \varepsilon_3$ cũng vậy. Theo @lem:dynk-base-test $8$ nghiệm này tạo thành một cơ sở nghiệm. Bảy nghiệm đầu tạo thành một xích gồm các cạnh đơn. Nghiệm cuối cùng có tích $-1$ với $\varepsilon_3 - \varepsilon_4$ và $0$ với sáu nghiệm còn lại. Vậy sơ đồ là $T_{5,3,2}$ với đỉnh thứ ba của xích ở giữa, và đó là $E_8$.

3. Hệ nghiệm trong phần 2 của @prop:dynk-exceptional-roots có một cơ sở nghiệm với cùng sơ đồ. Theo @thm:dynk-cartan-determines hai hệ nghiệm đẳng cấu với nhau.
:::

::: solution exr:dynk-octonions
Ta dùng các quy tắc $x \times (y \times z) = (x \cdot z)y - (x \cdot y)z$ và $u \cdot (x \times u') = -x \cdot (u \times u')$. Ta cũng dùng, với mọi ma trận cỡ $3 \times 3$, ký hiệu là $A$,
$$ A^\mathsf{T}(v \times v') + Av \times v' + v \times Av' = \operatorname{tr}(A)\,(v \times v') . $$
Ta gọi đây là quy tắc vết. Tích của vế trái với một vectơ $v''$ là $\det(v, v', Av'') + \det(Av, v', v'') + \det(v, Av', v'')$, và đó là $\operatorname{tr}(A)\det(v, v', v'')$.

*Phần 1.* Cho $X = (a, b, u, w)$, $X' = (a', b', u', w')$ và $XX' = (P, Q, U, W)$.

Với $D_A$: hai thành phần đầu của $D_A(X)X' + XD_A(X')$ là $Au \cdot w' - u \cdot A^\mathsf{T}w' = 0$ và $-A^\mathsf{T}w \cdot u' + w \cdot Au' = 0$. Thành phần thứ ba là $A(au' + b'u) + A^\mathsf{T}w \times w' + w \times A^\mathsf{T}w'$. Theo quy tắc vết cho $A^\mathsf{T}$ và $\operatorname{tr}(A) = 0$ nó là $AU$. Thành phần thứ tư là $-A^\mathsf{T}W$ theo cùng cách.

Với $D_x$ ta tính $D_x(X)X' + XD_x(X')$.

- Thành phần thứ nhất: $-(x \cdot w)a' + (a - b)x \cdot w' - a(x \cdot w') + u \cdot (x \times u')$. Nó là $-x \cdot (a'w + bw' + u \times u') = -x \cdot W$. Thành phần thứ hai là $x \cdot W$ theo một phép tính tương tự.
- Thành phần thứ ba: $-(x \cdot w)u' + (a - b)b'x - (x \times u) \times w' + a(a' - b')x + (x \cdot w')u - w \times (x \times u')$. Ở đây $(x \times u) \times w' = (x \cdot w')u - (u \cdot w')x$ và $w \times (x \times u') = (w \cdot u')x - (w \cdot x)u'$. Phần còn lại là $(aa' - bb' + u \cdot w' - w \cdot u')x = (P - Q)x$.
- Thành phần thứ tư: $a'(x \times u) + (x \cdot w)w' + (a - b)(x \times u') - (x \cdot w')w + b(x \times u') + (a' - b')(u \times x)$. Nó là $x \times (au' + b'u) - \bigl((x \cdot w')w - (x \cdot w)w'\bigr) = x \times U$.

Vậy $D_x$ là một phép suy dẫn. Ánh xạ $\tau(a, b, u, w) = (b, a, -w, -u)$ là một tự đẳng cấu của $\mathbb{O}$ với $\tau^2 = 1$, như ta thấy từ công thức của phép nhân. Ta có $\tau D_y \tau = D^y$. Vậy $D^y$ cũng là một phép suy dẫn.

*Phần 2.* Cho $D$ là một phép suy dẫn. Từ $1 \cdot 1 = 1$ ta được $D(1) = 0$. Cho $D(p) = (\alpha, \beta, x, y)$. Từ $p^2 = p$ ta được $D(p) = D(p)p + pD(p) = (\alpha, 0, 0, y) + (\alpha, 0, x, 0)$. Vậy $\alpha = \beta = 0$. Vì $D_x(p) = (0, 0, x, 0)$ và $D^y(p) = (0, 0, 0, y)$, phép suy dẫn $D' = D - D_x - D^y$ có $D'(p) = 0$, và cũng có $D'(m) = D'(1) - D'(p) = 0$.

Các vectơ $(0, 0, u, 0)$ là những $X$ với $pX = X$ và $Xp = 0$. Vậy $D'$ biến không gian này vào chính nó, và $D'(0, 0, u, 0) = (0, 0, Au, 0)$ với một ma trận $A$. Tương tự $D'(0, 0, 0, w) = (0, 0, 0, Bw)$. Tích của $(0, 0, u, 0)$ và $(0, 0, 0, w')$ là $(u \cdot w')p$. Vậy $Au \cdot w' + u \cdot Bw' = 0$ với mọi $u, w'$, và $B = -A^\mathsf{T}$. Tích của $(0, 0, u, 0)$ và $(0, 0, u', 0)$ là $(0, 0, 0, u \times u')$. Vậy $-A^\mathsf{T}(u \times u') = Au \times u' + u \times Au'$. Theo quy tắc vết, $\operatorname{tr}(A) = 0$. Vậy $D' = D_A$. Nếu $D_A + D_x + D^y = 0$, ta áp dụng nó cho $p$ và được $x = y = 0$, rồi $A = 0$. Vậy số chiều là $8 + 3 + 3 = 14$.

*Phần 3.* Cho $\mathfrak{g} = \operatorname{Der}(\mathbb{O})$. Theo phần 2 một phép suy dẫn được xác định bởi giá trị của nó tại $p$ và tác động của nó trên các vectơ $(0, 0, u, 0)$. Ta dùng điều này để tìm các móc.

- $[D_A, D_{A'}] = D_{[A, A']}$. Vậy các $D_A$ tạo thành một bản sao của $\mathfrak{sl}_3$.
- $[D_A, D_x] = D_{Ax}$. Cả hai vế gửi $p$ đến $(0, 0, Ax, 0)$. Trên $(0, 0, u, 0)$ vế trái cho $-A^\mathsf{T}(x \times u) - x \times Au$ trong thành phần thứ tư, và đó là $Ax \times u$ theo quy tắc vết. Dùng $\tau$ ta được $[D_A, D^y] = D^{-A^\mathsf{T}y}$, vì $\tau D_A \tau = D_{-A^\mathsf{T}}$.
- $[D_x, D_{x'}]$ gửi $p$ đến $(0, 0, 0, 2x \times x')$. Vậy nó là $D^{2x \times x'} + D_B$ với một $B$ nào đó.
- $[D_x, D^y] = D_B$ với $B = (x \cdot y)I - 3xy^\mathsf{T}$. Nó gửi $p$ đến $0$. Trên $(0, 0, u, 0)$ nó cho $-2(y \cdot u)x - y \times (x \times u) = (x \cdot y)u - 3(y \cdot u)x$ trong thành phần thứ ba.

Cho $H$ là tập các $D_A$ với một ma trận đường chéo $A$ có vết $0$, và cho $a_1, a_2, a_3$ là các phần tử của nó. Khi đó $H$ abel và có số chiều $2$. Nó tác động lên $D_{E_{ij}}$ bằng $a_i - a_j$, lên $D_{e_i}$ bằng $a_i$ và lên $D^{e_i}$ bằng $-a_i$. Tất cả $6 + 3 + 3 = 12$ hàm này trên $H$ khác $0$ và khác nhau từng đôi một. Vậy chỉ các phần tử của $H$ giao hoán với $H$. Vậy $H$ là một đại số con xuyến tối đại, và $\mathfrak{g}$ là tổng của $H$ và $12$ đường thẳng với các hàm khác nhau.

Cho $I \neq 0$ là một iđêan. Nó là một tổng các không gian trọng của $H$. Nếu nó chỉ chứa các phần tử của $H$, thì với $h \neq 0$ trong $I$ một hàm nào đó sẽ có giá trị $\lambda(h) \neq 0$, và đường thẳng của hàm ấy sẽ nằm trong $I$. Vậy $I$ chứa một trong $12$ đường thẳng. Nếu nó chứa $D_{E_{ij}}$, nó chứa $[D_{E_{ij}}, D_{e_j}] = D_{e_i}$. Nếu nó chứa một $D_{e_i}$ nào đó, nó chứa mọi $D_x$ nhờ tác động của $\mathfrak{sl}_3$. Khi đó nó chứa $[D_x, D^y]$ với mọi $x$ và $y$. Với $x = e_i$, $y = e_j$ và $i \neq j$ đó là $-3D_{E_{ij}}$, và với $i = j$ đó là $D_B$ với $B = I_3 - 3E_{ii}$, trong đó $I_3$ là ma trận đơn vị. Các phần tử này sinh ra bản sao của $\mathfrak{sl}_3$. Cuối cùng $[D_A, D^y] = D^{-A^\mathsf{T}y}$ cho mọi $D^y$. Vậy $I = \mathfrak{g}$. Nếu $I$ chứa một $D^{e_i}$ nào đó, cùng lập luận ấy áp dụng được sau khi dùng $\tau$. Vậy $\mathfrak{g}$ đơn. Nó có hạng $2$ và $12$ nghiệm, nên kiểu của nó là $G_2$. Theo @thm:dynk-classification nó đẳng cấu với $\mathfrak{g}_2$.
:::

::: solution exr:dynk-gabriel
1. Cho $K_1 = \ker f$ và $K_2 = \ker(g \circ f)$. Khi đó $K_1 \subseteq K_2$. Chọn $A$ và $B$ với $K_2 = K_1 \oplus A$ và $V_1 = K_2 \oplus B$. Ánh xạ $f$ đơn ánh trên $A \oplus B$, và $f(A) \subseteq \ker g$. Nếu $b \in B$ và $g(f(b)) = 0$, thì $b \in K_2$ và $b = 0$. Vậy $g$ đơn ánh trên $f(B)$, và $f(B) \cap \ker g = 0$. Chọn $C$ với $\ker g = f(A) \oplus C$ và $D$ với $V_2 = \ker g \oplus f(B) \oplus D$. Khi đó $g$ đơn ánh trên $f(B) \oplus D$. Chọn $F$ với $V_3 = g(f(B)) \oplus g(D) \oplus F$. Vậy biểu diễn là tổng trực tiếp của sáu biểu diễn
$$ \begin{gathered} K_1 \to 0 \to 0, \quad A \to f(A) \to 0, \quad B \to f(B) \to g(f(B)), \\ 0 \to C \to 0, \quad 0 \to D \to g(D), \quad 0 \to 0 \to F . \end{gathered} $$
Mọi ánh xạ trong đó mà không bắt buộc phải là $0$ là các đẳng cấu. Một cơ sở của $K_1$, $A$, $B$, $C$, $D$ hoặc $F$ tách mỗi biểu diễn này thành các bản sao của một biểu diễn trong bảng.

2. Trong mỗi biểu diễn trong sáu biểu diễn ấy các không gian có số chiều $0$ hoặc $1$. Giả sử một biểu diễn trong đó là một tổng trực tiếp của hai biểu diễn. Khi đó mỗi đỉnh có không gian $k$ thuộc về một trong hai hạng tử. Nếu hai đỉnh như vậy được nối, thì ánh xạ giữa chúng khác $0$, nên chúng thuộc về cùng một hạng tử. Các đỉnh có không gian $k$ nối tiếp nhau không có chỗ trống. Vậy mọi đỉnh ấy thuộc về một hạng tử, và hạng tử kia là $0$. Các nghiệm dương của $A_3$ là $\varepsilon_i - \varepsilon_j = \alpha_i + \dots + \alpha_{j-1}$ với $i < j \leq 4$. Các hệ số của chúng là sáu vectơ số chiều.

3. Bây giờ cho $f \colon V_1 \to V_2$ và $g \colon V_3 \to V_2$. Đặt $P = f(V_1)$, $Q = g(V_3)$ và $J = P \cap Q$. Chọn $P'$, $Q'$ và $R$ với $P = J \oplus P'$, $Q = J \oplus Q'$ và $V_2 = J \oplus P' \oplus Q' \oplus R$. Chọn trong $V_1$ một phần bù của $\ker f$. Ánh xạ $f$ gửi nó đẳng cấu lên $J \oplus P'$, nên nó là $A_1 \oplus A_2$ với $f(A_1) = J$ và $f(A_2) = P'$. Tương tự $V_3 = \ker g \oplus B_1 \oplus B_2$ với $g(B_1) = J$ và $g(B_2) = Q'$. Vậy biểu diễn là tổng của
$$ \begin{gathered} \ker f \to 0 \leftarrow 0, \quad 0 \to 0 \leftarrow \ker g, \quad 0 \to R \leftarrow 0, \\ A_2 \to P' \leftarrow 0, \quad 0 \to Q' \leftarrow B_2, \quad A_1 \to J \leftarrow B_1 . \end{gathered} $$
Mọi ánh xạ là đẳng cấu ở những nơi cả hai không gian khác $0$. Trong biểu diễn cuối cùng ta lấy một cơ sở của $J$ và các nghịch ảnh của nó trong $A_1$ và $B_1$. Ta được các bản sao của sáu biểu diễn có các vectơ số chiều của bảng. Chúng không phân tích được theo lập luận của phần 2.
:::

::: solution exr:dynk-compute
Hàm `FiniteType` của gói Go của chương này thực hiện việc tìm kiếm. Nó giữ một ma trận khi các định thức con chính mới là dương. `Connected` kiểm tra xem đồ thị có liên thông hay không, và `Canonical` tìm một dạng chung cho mọi phép đánh số lại của một ma trận. Các số đếm là $1, 5, 15, 88$ và $1, 3, 3, 5$.

Một phép đánh số lại cho cùng ma trận khi và chỉ khi nó là một phép đối xứng của sơ đồ. Vậy số các ma trận của một kiểu là $n!$ chia cho số các phép đối xứng.

| Hạng | Các ma trận của mỗi kiểu | Tổng |
| --- | --- | --- |
| $2$ | $A_2$: $2/2$, $B_2$: $2$, $G_2$: $2$ | $5$ |
| $3$ | $A_3$: $6/2$, $B_3$: $6$, $C_3$: $6$ | $15$ |
| $4$ | $A_4$: $24/2$, $B_4$: $24$, $C_4$: $24$, $D_4$: $24/6$, $F_4$: $24$ | $88$ |
:::

::: solution exr:dynk-lean
```lean
import Mathlib

example (ι R M N : Type*) [CommRing R] [CharZero R] [IsDomain R] [Finite ι]
    [AddCommGroup M] [Module R M] [AddCommGroup N] [Module R N]
    (P : RootPairing ι R M N) [P.EmbeddedG2] [P.IsIrreducible] :
    Nat.card ι = 12 :=
  RootPairing.EmbeddedG2.card_index_eq_twelve P
```

Các nghiệm được đánh số bằng kiểu hữu hạn `ι`, nên `Nat.card ι` là số nghiệm. Phát biểu nói rằng một hệ nghiệm bất khả quy có một phép ghép cặp $-3$ thì có $12$ nghiệm. Theo phép phân loại nó là $G_2$. Trong chứng minh của chúng tôi đây là bước 1 của @thm:dynk-diagrams: không có cạnh nào khác gặp một cạnh ba.
:::
