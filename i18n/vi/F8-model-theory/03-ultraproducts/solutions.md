---
title: "Lời giải"
source: content/F8-model-theory/03-ultraproducts/solutions.md
source_hash: "9a48f393"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ulpr-opening
1. Ta có $[a] = 0$, vì $a(p) = 0$ với mọi $p$ trừ hữu hạn $p$.
2. Không có nghiệm nào hoặc có hai nghiệm. Nếu $s^2 = -1$ trong một trường, thì $x^2 + 1 = (x - s)(x + s)$, nên $s$ và $-s$ là các nghiệm duy nhất. Hai nghiệm này khác nhau, vì đặc số khác 2. Trường hợp nào xảy ra thì phụ thuộc vào $U$.
3. Trường này đẳng cấu với $\mathbb{F}_5$. “Có”, trong trường này $-1 = 4 = 2^2$.
:::

::: answer chk:ulpr-los
1. “Có”. Gọi $c$ là lớp của hàm $i \mapsto i$. Theo @prop:ulpr-definable-sets, $D$ là tập các $x$ thỏa mãn $x > c$.
2. Lớp $c$ của $i \mapsto i$ nằm trên mỗi $m \in \mathbb{N}$, vì $i > m$ với mọi $i$ trừ hữu hạn $i$. Không có phần tử lớn nhất, vì $m + 1 \in \mathbb{N}$ với mỗi $m \in \mathbb{N}$. Giả sử $\mathbb{N} = \prod_i D_i / U$. Tập này không rỗng và có cận trên $c$. Theo định lý Łoś, với một ký hiệu cho $D_i$, tập $D_i$ không rỗng và có cận trên $i$ với hầu hết $i$ theo $U$. Vậy $D_i$ có một phần tử lớn nhất với các $i$ này, và siêu tích $\mathbb{N}$ cũng có một phần tử lớn nhất. Kết luận này sai.
3. Không có $U$ nào. Nếu $p$ lẻ, thì $1$ và $-1$ có cùng bình phương, nên $f_p$ không phải là đơn ánh, và $f_p$ không phải là toàn ánh vì $\mathbb{F}_p$ hữu hạn. Vậy $f_p$ chỉ là toàn ánh với $p = 2$, và $\{2\} \notin U$. Theo định lý Łoś, siêu tích của các hàm này không phải là toàn ánh.
:::

::: answer chk:ulpr-size
1. Siêu tích này có $2^{\aleph_0}$ phần tử theo @thm:ulpr-size-countable. Sau khi thay, có 3 phần tử nếu tập các số chẵn nằm trong $U$. Nếu tập ấy không nằm trong $U$, thì tập các số lẻ nằm trong $U$, và có $2^{\aleph_0}$ phần tử.
2. Trong khẳng định rằng $k(i) \geq m$ với hầu hết $i$ theo $U$. Khẳng định này cần $i \geq m$ với hầu hết $i$ theo $U$.
3. Số phần tử là $2^{\aleph_0}$. Siêu lọc này chính quy, nên @thm:ulpr-size-regular cho $\lvert \mathbb{R} \rvert^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$.
:::

::: answer chk:ulpr-saturation
1. “Có”. Lấy các điều kiện $x > m$ với $m \in \mathbb{N}$ và $x < d_n$ với $n \in \mathbb{N}$. Với hữu hạn điều kiện trong số đó, gọi $m$ là số lớn nhất và $d_n$ là phần tử nhỏ nhất xuất hiện. Khi đó $m + 1$ là một nghiệm, vì $d_n$ nằm trên mọi phần tử của $\mathbb{N}$. Theo @thm:ulpr-countable-saturation, có một nghiệm chung.
2. Tính chất giao rỗng. Tính chất này nói rằng không $i$ nào thuộc mọi $Y_n$, nên có một $n$ lớn nhất thỏa mãn $i \in Y_n$.
3. “Không”. Khi đó $\Sigma$ là một phần hữu hạn của chính nó, và giả thiết chính là khẳng định.
:::

::: answer chk:ulpr-classes
1. Lớp này đóng đối với quan hệ tương đương sơ cấp, vì một cấu trúc tương đương sơ cấp với một cấu trúc hữu hạn thì đẳng cấu với cấu trúc hữu hạn ấy (@cor:mstr-common-extension). Lớp này không đóng đối với siêu tích, theo các nhóm $\mathbb{Z}/n$ của @ex:ulpr-no-axioms.
2. Giả sử $\sigma$ cùng với các tiên đề của trường mô tả lớp này. Khi đó $\sigma$ đúng trong $\mathbb{K}$, nên $\sigma$ đúng trong $\mathbb{F}_p$ với một $p$ nào đó. Khi đó $\mathbb{F}_p$ có đặc số 0, và kết luận này sai.
3. Câu $\sigma$ đúng trong $\mathfrak{N}$ vì $X_\sigma \in U$. Với siêu lọc chính của một $\Delta$, siêu tích đẳng cấu với $\mathfrak{N}_\Delta$, và cấu trúc này chỉ cần thỏa mãn các câu của $\Delta$.
:::

::: answer chk:ulpr-isomorphic
1. “Không”. Các bao đóng đại số của $\mathbb{Q}$ và của $\mathbb{Q}(t)$ là đếm được và tương đương sơ cấp với nhau (@prop:mstr-spectra). Chúng có bậc siêu việt 0 và 1, nên chúng không đẳng cấu. Định lý chỉ cho một đẳng cấu giữa các siêu lũy thừa.
2. Mỗi bước kế tiếp thêm nhiều nhất hai phần tử. Tại một số thứ tự giới hạn $\alpha < \omega_1$, miền xác định là hợp của một số đếm được các tập đếm được, vì $\alpha$ đếm được.
3. Để hợp $f$ là toàn ánh. Nếu không xử lý $n_\alpha$, thì $f$ là một phép nhúng sơ cấp từ $\mathfrak{M}^*$ vào $\mathfrak{N}^*$.
:::

::: answer chk:ulpr-pseudofinite
1. Cấu trúc $(\mathbb{N}, <)$ không phải là giả hữu hạn. Câu “$<$ là một thứ tự tuyến tính không có phần tử cuối cùng” đúng trong cấu trúc này và không có mô hình hữu hạn. Một tập vô hạn không có cấu trúc nào thêm là giả hữu hạn. Tập này tương đương sơ cấp với một siêu tích của các tập $\{1, \dots, n\}$ theo một siêu lọc không chính, vì mọi tập vô hạn thỏa mãn cùng các câu như nhau (@prop:mstr-spectra).
2. “Có”. Đặt $H = \prod_p (\mathbb{Z}/p) / U$ với một siêu lọc không chính $U$ trên tập các số nguyên tố. Với $k \geq 1$, ánh xạ $x \mapsto kx$ là một song ánh của $\mathbb{Z}/p$ với mỗi $p > k$, nên ánh xạ này là một song ánh của $H$. Do đó $H$ là một không gian vectơ trên $\mathbb{Q}$, và $H \neq 0$. Lý thuyết của các không gian vectơ khác không trên $\mathbb{Q}$ là đầy đủ (@prop:mstr-spectra), nên $(H, +) \equiv (\mathbb{Q}, +)$. Nói riêng, ánh xạ $x \mapsto 2x$ không cho mâu thuẫn nào, vì ánh xạ này là toàn ánh.
3. “Không”. Các trường $\mathbb{Q}(\sqrt{2})$ và $\mathbb{Q}(\sqrt{3})$ là hai mở rộng bậc 2 không đẳng cấu với nhau, trái với @prop:ulpr-field-extensions.
:::

::: answer chk:ulpr-ax-kochen
1. Trong $\mathbb{Q}_p$, tổng là $p$, với chữ số $0$ ở $p^0$ và chữ số $1$ ở $p^1$. Trong $\mathbb{F}_p((t))$, tổng là $0$.
2. Tập hữu hạn các ngoại lệ phụ thuộc vào câu, nên với một $p$ cho trước có thể có những câu phân biệt hai trường. Luôn có một câu như vậy: câu $\chi_p$ đúng trong $\mathbb{F}_p((t))$ và sai trong $\mathbb{Q}_p$.
3. Mỗi dạng bậc $d$ có nhiều hơn $d^2$ biến trên $\mathbb{Q}_p$ này có một không điểm không tầm thường. Nếu có nhiều hơn $d^2 + 1$ biến, ta cho các biến còn lại nhận giá trị $0$. Nếu dạng mới là đa thức không, thì mỗi điểm là một không điểm của dạng ấy.
:::

::: answer chk:ulpr-hyperreals
1. Các phần chuẩn là $9$ và $2$. Với số thứ hai, hiệu $\frac{2 + \varepsilon}{1 - \varepsilon} - 2 = \frac{3 \varepsilon}{1 - \varepsilon}$ là vô cùng bé.
2. “Không” cho cả hai câu hỏi. Nếu $\delta$ dương và vô cùng bé, thì $\delta / 2$ và $2 \delta$ cũng dương và vô cùng bé.
3. Câu thứ hai sai. Tập các số vô cùng bé không rỗng và có cận trên $1$. Giả sử tập này có một cận trên nhỏ nhất $s$. Khi đó $s$ dương. Nếu $s$ vô cùng bé, thì $2s$ vô cùng bé và lớn hơn $s$. Nếu $s$ không phải là vô cùng bé, thì $s / 2$ là một cận trên nhỏ hơn. Câu thứ nhất là một câu về các phần tử, nên nguyên lý chuyển áp dụng được. Câu thứ hai nói về mọi tập con, và trong ${}^*\mathbb{R}$, nguyên lý chuyển chỉ cho câu này với các tập nội tại.
:::

## Bài tập

::: solution exr:ulpr-principal
Theo định nghĩa, $S \in U$ khi và chỉ khi $i_0 \in S$. Vậy $[a] = [b]$ khi và chỉ khi $a(i_0) = b(i_0)$. Sự tương đương này cho thấy ánh xạ được xác định tốt và là đơn ánh. Ánh xạ này là toàn ánh: với $m \in M_{i_0}$, lấy một hàm $a$ có $a(i_0) = m$ và có giá trị bất kỳ tại các chỉ số khác, những giá trị như vậy tồn tại vì các nhân tử không rỗng.

Với một ký hiệu quan hệ $R$ và một bộ $a$ các hàm, $R([a])$ đúng trong siêu tích khi và chỉ khi tập $\{i : R(a(i)) \text{ đúng trong } \mathfrak{M}_i\}$ chứa $i_0$, tức là khi và chỉ khi $R(a(i_0))$ đúng trong $\mathfrak{M}_{i_0}$. Một ký hiệu hàm $F$ cho $F([a]) = [i \mapsto F(a(i))]$, và phần tử này được đưa tới $F(a(i_0))$. Một hằng $c$ là lớp của hàm có giá trị tại $i$ là nghĩa của $c$ trong $\mathfrak{M}_i$, và lớp này được đưa tới nghĩa của hằng ấy trong $\mathfrak{M}_{i_0}$.
:::

::: solution exr:ulpr-characteristic
1. Nếu $U$ là siêu lọc chính của số nguyên tố $q$, thì siêu tích đẳng cấu với $\mathbb{F}_q$, và đặc số của siêu tích là $q$. Nếu $U$ là siêu lọc không chính, thì đặc số là 0 theo @ex:ulpr-characteristic.
2. Với $p \neq 2, 5$, gọi $a(p)$ là nghịch đảo của $10$ trong $\mathbb{F}_p$, và đặt $a(2) = a(5) = 0$. Khi đó $10 \cdot a(p) = 1$ với mọi $p$ trừ hai số, nên $10 \cdot [a] = 1$. Các giá trị tại $2, 3, 5, 7, 11, 13$ là $0, 1, 0, 5, 10, 4$, vì $10 \cdot 1 = 9 + 1$, $10 \cdot 5 = 49 + 1$, $10 \cdot 10 = 99 + 1$ và $10 \cdot 4 = 39 + 1$. Các giá trị tại $2$ và $5$ không quan trọng.
:::

::: solution exr:ulpr-groups
Các tiên đề của nhóm là các câu, và “có đúng $n$ phần tử” cũng là một câu. Các câu này đúng trong mỗi $G_i$, nên theo định lý Łoś chúng đúng trong siêu tích.

Một nhóm có $n$ phần tử là nhóm cyclic khi và chỉ khi câu
$$ \exists x \, \forall y \, (y = x \vee y = x x \vee \dots \vee y = x x \cdots x) $$
đúng trong nhóm ấy, trong đó tích cuối cùng có $n$ thừa số. Vậy siêu tích là nhóm cyclic khi và chỉ khi $G_i$ là nhóm cyclic với hầu hết $i$ theo $U$.
:::

::: solution exr:ulpr-infinitely-small
1. Một phần tử là vô cùng bé khi và chỉ khi phần tử ấy hữu hạn và có phần chuẩn 0. Theo @prop:ulpr-standard-part, $\operatorname{st}(\delta + \delta') = 0 + 0$, $\operatorname{st}(\delta \delta') = 0 \cdot 0$ và $\operatorname{st}(x \delta) = \operatorname{st}(x) \cdot 0$. Cả ba phần chuẩn đều là 0.
2. Nếu $x$ không phải là vô cùng bé, thì có một số thực $r > 0$ thỏa mãn $\lvert x \rvert \geq r$. Vậy $x \neq 0$ và $\lvert 1/x \rvert \leq 1/r$.
3. Với số $\varepsilon$ của Mục 3.9, lấy $\varepsilon^2 / \varepsilon = \varepsilon$, sau đó $2 \varepsilon / \varepsilon = 2$, và $\varepsilon / \varepsilon^2 = 1 / \varepsilon$.
:::

::: solution exr:ulpr-few-factors
1. Gọi $S_j$ là tập các $i$ thỏa mãn $\mathfrak{M}_i \cong \mathfrak{N}_j$. Khi đó $S_1 \cup \dots \cup S_k = I$. Nếu không có $S_j$ nào nằm trong $U$, thì mọi phần bù $I \setminus S_j$ nằm trong $U$, và giao của các phần bù này cũng nằm trong $U$, nhưng giao ấy rỗng. Vậy có một $j$ thỏa mãn $S_j \in U$. Với $i \in S_j$, cho $h_i \colon \mathfrak{M}_i \to \mathfrak{N}_j$ là một đẳng cấu, và với $i \notin S_j$, cho $h_i \colon M_i \to N_j$ là một hàm bất kỳ. Với $a \in \prod_i M_i$, đặt $h(a)(i) = h_i(a(i))$. Với mỗi công thức $\varphi$, mỗi bộ $a$ và mỗi $i \in S_j$, công thức $\varphi(a(i))$ đúng trong $\mathfrak{M}_i$ khi và chỉ khi $\varphi(h(a)(i))$ đúng trong $\mathfrak{N}_j$. Dùng định lý Łoś hai lần, ta được
$$ \prod_{i \in I} \mathfrak{M}_i / U \models \varphi([a]) \iff \mathfrak{N}_j^I / U \models \varphi([h(a)]) . $$
Với công thức $x = y$, sự tương đương này nói rằng ánh xạ $[a] \mapsto [h(a)]$ được xác định tốt và là đơn ánh. Các công thức khác cho thấy ánh xạ này bảo toàn mọi ký hiệu. Ánh xạ này là toàn ánh: với $b \colon I \to N_j$, lấy $a(i) = h_i^{-1}(b(i))$ với $i \in S_j$ và một giá trị bất kỳ với $i \notin S_j$.

2. Trong một ngôn ngữ hữu hạn, chỉ có hữu hạn cấu trúc có miền $\{1, \dots, m\}$. Vậy sai khác một đẳng cấu, có hữu hạn cấu trúc có nhiều nhất $n$ phần tử. Cho $\mathfrak{N}_1, \dots, \mathfrak{N}_k$ là các nhân tử, mỗi nhân tử đại diện cho một lớp đẳng cấu xuất hiện. Theo phần 1, siêu tích đẳng cấu với một siêu lũy thừa của một $\mathfrak{N}_j$ nào đó. Vì $\mathfrak{N}_j$ hữu hạn, siêu lũy thừa này đẳng cấu với $\mathfrak{N}_j$ (@exr:lsk-finite-ultrapower).
:::

::: solution exr:ulpr-torsion
1. Câu $\exists x \, (x \neq 0 \wedge x + x = 0)$ đúng trong $\mathbb{Z}/n$ khi và chỉ khi $n$ chẵn. Vậy $H$ có một phần tử cấp 2 khi và chỉ khi tập các số chẵn nằm trong $U$.
2. Với $k \geq 1$, gọi $D_k$ là tập các bội dương của $k$. Lấy họ gồm mọi $D_k$ và mọi tập có phần bù hữu hạn. Giao của hữu hạn tập trong họ chứa mọi bội đủ lớn của tích các số $k$ xuất hiện, nên giao này không rỗng. Theo @lem:lsk-fip, có một siêu lọc $U$ chứa họ này, và siêu lọc ấy là siêu lọc không chính. Với $n \in D_k$, phần tử $n/k$ của $\mathbb{Z}/n$ có cấp $k$. Một câu nói rằng có một phần tử cấp $k$, và $D_k \in U$, nên $H$ có một phần tử như vậy.

Với siêu lọc $U$ thứ hai, lấy họ chứa tập $P$ các số nguyên tố và mọi tập có phần bù hữu hạn. Vì $P$ vô hạn, ta được một siêu lọc không chính $U$ thỏa mãn $P \in U$. Cho $k \geq 1$. Với mỗi số nguyên tố $p > k$, số $k$ khả nghịch theo môđun $p$, nên $kx = 0$ kéo theo $x = 0$ trong $\mathbb{Z}/p$. Phép kéo theo này đúng với hầu hết $n$ theo $U$, nên cũng đúng trong $H$. Vì khẳng định đúng với mỗi $k$, phần tử $0$ là phần tử duy nhất có cấp hữu hạn.
:::

::: solution exr:ulpr-natural-numbers
1. Cho $[a] \in M \setminus \mathbb{N}$ và $m \in \mathbb{N}$. Với mỗi $j \leq m$, ta có $[a] \neq j$, nên $\{i : a(i) = j\} \notin U$. Hợp của $m + 1$ tập này không nằm trong $U$, nên $\{i : a(i) > m\} \in U$ và $[a] > m$.

Câu “mỗi phần tử không phải là phần tử nhỏ nhất có một phần tử kề trước” đúng trong $(\mathbb{N}, <)$, nên đúng trong $\mathfrak{M}$. Cho $x \in M \setminus \mathbb{N}$, và gọi $y$ là phần tử kề trước của $x$. Nếu $y \in \mathbb{N}$, thì phần tử kế tiếp của $y$ là $y + 1 \in \mathbb{N}$, nên $x \in \mathbb{N}$, trái với giả thiết. Vậy $y \in M \setminus \mathbb{N}$ và $y < x$. Do đó $M \setminus \mathbb{N}$ không có phần tử nhỏ nhất. Tập này không rỗng, vì lớp của $i \mapsto i$ thuộc tập này.

2. Định lý Łoś nói về các câu bậc nhất, và các câu này nói về các phần tử. Phát biểu về mọi tập con không rỗng không phải là một câu như vậy. Với các tập định nghĩa được với tham số, và với các tập nội tại, tính chất này chuyển sang được. Vậy $M \setminus \mathbb{N}$ không phải là tập nội tại.
:::

::: solution exr:ulpr-connected
1. Đặt $x = [n \mapsto 0]$ và $y = [n \mapsto n]$. Với $k \geq 1$, một công thức $\delta_k(x, y)$ nói rằng có một đường đi có độ dài nhiều nhất $k$ từ $x$ tới $y$. Trong $P_n$, công thức này chỉ đúng với các đỉnh $0$ và $n$ nếu $n \leq k$, tức là chỉ với hữu hạn $n$. Vậy $\delta_k(x, y)$ sai trong siêu tích với mỗi $k$, và không đường đi nào nối $x$ và $y$.
2. Với mỗi $i \in I$, cho $G_i$ là một đồ thị không liên thông. Gọi $A_i$ là tập các đỉnh của một thành phần liên thông, và gọi $B_i$ là tập các đỉnh còn lại. Cả hai tập không rỗng, và không cạnh nào nối hai tập này. Thêm hai ký hiệu một ngôi cho $A_i$ và $B_i$. Có những câu nói rằng cả hai tập không rỗng, rằng mỗi đỉnh thuộc đúng một trong hai tập, và rằng không cạnh nào nối hai tập. Theo định lý Łoś, các câu này đúng trong siêu tích. Một đường đi luôn ở lại một phía, nên siêu tích không liên thông.

Gọi $Z$ là đồ thị có tập đỉnh $\mathbb{Z}$, trong đó $x$ và $x + 1$ được nối với nhau. Đồ thị này liên thông. Gọi $Z'$ là siêu lũy thừa của $Z$ theo một siêu lọc không chính trên $\mathbb{N}$. Như trong phần 1, không đường đi nào nối lớp của $i \mapsto 0$ và lớp của $i \mapsto i$. Vậy $Z'$ không liên thông, và $Z \equiv Z'$. Lớp các đồ thị không liên thông không đóng đối với quan hệ tương đương sơ cấp, nên lớp này không có tiên đề.
:::

::: solution exr:ulpr-squares
Cho $p$ lẻ, và cho $g$ là một phần tử sinh của nhóm cyclic $\mathbb{F}_p^\times$ (@prop:ffld-generators). Cấp $p - 1$ của $g$ là số chẵn, nên $g^j$ là số chính phương khi và chỉ khi $j$ chẵn. Vậy câu sau đúng trong $\mathbb{F}_p$, với $c = g$: có một $c \neq 0$ không phải là số chính phương, và với mỗi $x \neq 0$, phần tử $x$ là số chính phương hoặc $cx$ là số chính phương. Câu này đúng với mọi số nguyên tố trừ số 2, nên đúng trong $\mathbb{K}$.

Các số chính phương khác không của một trường tạo thành một nhóm con $Q$ của nhóm nhân. Trong $\mathbb{K}$, ta có $c \notin Q$, và mỗi $x \in \mathbb{K}^\times$ thuộc $Q$ hoặc thuộc $c^{-1} Q$. Vậy $Q$ có chỉ số 2.

Nhóm thương $\mathbb{K}^\times / Q$ có hai phần tử. Tích $(-1) \cdot 2 \cdot (-2) = 4$ thuộc $Q$, nên số các thừa số nằm ngoài $Q$ là số chẵn. Số này là 0 hoặc 2, nên cả ba hoặc đúng một thừa số là số chính phương.
:::

::: solution exr:ulpr-cubes
1. Câu $\exists x \, (x \cdot x \cdot x = 1 + 1)$ đúng trong $\mathbb{F}_p$ khi và chỉ khi $p \in S$. Theo định lý Łoś, câu này đúng trong $\mathbb{K}$ khi và chỉ khi $S \in U$. Trong $\mathbb{F}_3$, ta có $2^3 = 8 = 2$. Trong $\mathbb{F}_5$, ta có $3^3 = 27 = 2$. Trong $\mathbb{F}_7$, các lập phương là $0$, $1$ và $6$. Trong $\mathbb{F}_{31}$, ta có $4^3 = 64 = 2$. Vậy 3, 5 và 31 thuộc $S$, còn 7 thì không.
2. Gọi $T$ là tập các số nguyên tố có dạng $3k + 2$. Nếu $p \in T$, thì 3 không chia hết cấp $p - 1$ của $\mathbb{F}_p^\times$. Vậy không có phần tử cấp 3, đồng cấu $x \mapsto x^3$ của $\mathbb{F}_p^\times$ là đơn ánh, và đồng cấu này là toàn ánh vì nhóm hữu hạn. Vậy mỗi phần tử của $\mathbb{F}_p$ là một lập phương.

Tập $T$ vô hạn. Thật vậy, cho $n \geq 2$. Số $3 \cdot n! - 1$ có dạng $3k + 2$, và không chia hết cho 3. Nếu mọi ước nguyên tố của số này có dạng $3k + 1$, thì chính số này cũng có dạng ấy. Vậy số này có một ước nguyên tố $p \in T$, và $p > n$.

Như trong chứng minh của @prop:ulpr-minus-one, có một siêu lọc không chính $U$ thỏa mãn $T \in U$. Câu $\forall y \, \exists x \, (x \cdot x \cdot x = y)$ đúng trong $\mathbb{F}_p$ với hầu hết $p$ theo $U$, nên câu này đúng trong $\mathbb{K}$.
:::

::: solution exr:ulpr-limits
1. Giả sử $a_n \to L$, cho $N$ vô hạn và cho $e > 0$ là một số thực. Có một $m \in \mathbb{N}$ sao cho câu “nếu $n \in \mathbb{N}$ và $n \geq m$, thì $\lvert a_n - L \rvert < e$” là đúng. Theo nguyên lý chuyển, câu này đúng với mọi $n \in {}^*\mathbb{N}$ và với ${}^*a$. Theo phần 1 của @exr:ulpr-natural-numbers, ta có $N > m$. Vậy $\lvert {}^*a(N) - L \rvert < e$. Bất đẳng thức này đúng với mỗi $e$, nên ${}^*a(N) \approx L$.

Bây giờ giả sử $a_n$ không hội tụ tới $L$. Khi đó có một số thực $e > 0$ và, với mỗi $i \in \mathbb{N}$, có một $n(i) \geq i$ thỏa mãn $\lvert a_{n(i)} - L \rvert \geq e$. Đặt $N = [n]$. Với mỗi $m$, ta có $n(i) > m$ với mọi $i > m$, nên $N > m$. Do đó $N$ vô hạn, và $\lvert {}^*a(N) - L \rvert \geq e$ theo định lý Łoś.

2. Đặt $c_n = a_n b_n$, và cho $N$ vô hạn. Theo nguyên lý chuyển, ${}^*c(N) = {}^*a(N) \cdot {}^*b(N)$. Theo phần 1, $\operatorname{st}({}^*a(N)) = L$ và $\operatorname{st}({}^*b(N)) = M$. Vậy $\operatorname{st}({}^*c(N)) = LM$ theo @prop:ulpr-standard-part. Đẳng thức này đúng với mỗi $N$ vô hạn, nên $c_n \to LM$ theo phần 1.
:::

::: solution exr:ulpr-countably-incomplete
1. Trên một tập hữu hạn, mỗi siêu lọc là siêu lọc chính, nên tập đang xét vô hạn. Ta viết $I = \{i_0, i_1, i_2, \dots\}$ không lặp lại. Đặt $X_n = I \setminus \{i_0, \dots, i_n\}$. Một siêu lọc không chính không chứa tập hữu hạn nào, nên $X_n \in U$. Giao của mọi $X_n$ rỗng.
2. Cho $X_0, X_1, \dots$ là các tập trong $U$ có giao rỗng. Với $i \in I$, gọi $h(i)$ là số $n$ nhỏ nhất thỏa mãn $i \notin X_n$. Khi đó $h^{-1}(n)$ rời với $X_n \in U$, nên tập này không nằm trong $U$. Ngược lại, cho $h$ là một ánh xạ như trong bài tập, và đặt $X_n = \{i : h(i) > n\}$. Phần bù của $X_n$ là hợp của $n + 1$ tập $h^{-1}(0), \dots, h^{-1}(n)$, và các tập này không nằm trong $U$. Vậy phần bù ấy không nằm trong $U$, và $X_n \in U$. Không $i$ nào thuộc mọi $X_n$.

Một ánh xạ $h$ như trong phần 2 cho biết rằng $U$ không đóng đối với giao đếm được. Mục 3.4 nhắc tới câu hỏi liệu có những siêu lọc không chính mà không có ánh xạ nào như vậy hay không.
:::

::: solution exr:ulpr-finite-order
1. Xem các phần tử đầu tiên và các phần tử cuối cùng của $A$ và của $L_m$ là những cặp điểm được chọn trước khi trò chơi bắt đầu. Khi còn $r$ vòng, Duplicator giữ điều kiện sau. Các điểm đã chọn có cùng thứ tự ở hai bên. Với hai điểm đã chọn liên tiếp, số các phần tử nằm ngặt giữa chúng bằng nhau ở hai bên, hoặc cả hai số không nhỏ hơn $2^r - 1$. Ở đây một số vô hạn được tính là không nhỏ hơn $2^r - 1$.

Lúc bắt đầu, $r = n$. Trong $A$ có vô hạn phần tử nằm giữa hai điểm, và trong $L_m$ có $m - 2 \geq 2^n - 1$ phần tử.

Giả sử điều kiện đúng khi còn $r \geq 1$ vòng, và cho Spoiler chọn một điểm. Nếu điểm này đã được chọn trước đó, Duplicator lấy điểm tương ứng với điểm ấy. Nếu không, điểm này nằm giữa hai điểm đã chọn liên tiếp $x < x'$, với $d_1$ phần tử giữa $x$ và điểm mới, và $d_2$ phần tử giữa điểm mới và $x'$. Gọi $y < y'$ là các điểm tương ứng ở bên kia. Nếu số phần tử giữa $x, x'$ và số phần tử giữa $y, y'$ bằng nhau và hữu hạn, Duplicator lấy điểm ở cùng vị trí. Trong trường hợp còn lại, cả hai số không nhỏ hơn $2^r - 1$, và có ba trường hợp.

Nếu $d_1 < 2^{r - 1} - 1$, Duplicator đi lên $d_1 + 1$ bước từ $y$. Khi đó có $d_1$ phần tử dưới điểm mới trong cả hai khoảng. Trên điểm mới có ít nhất $2^r - 1 - 1 - d_1 \geq 2^{r - 1}$ phần tử ở cả hai bên. Nếu $d_2 < 2^{r - 1} - 1$, Duplicator đi xuống $d_2 + 1$ bước từ $y'$, với cùng cách đếm. Nếu $d_1$ và $d_2$ đều không nhỏ hơn $2^{r - 1} - 1$, Duplicator đi lên $2^{r - 1}$ bước từ $y$. Khi đó còn $2^{r - 1} - 1$ phần tử dưới điểm này và ít nhất $2^r - 1 - 2^{r - 1} = 2^{r - 1} - 1$ phần tử trên điểm này. Các bước này thực hiện được, vì mỗi phần tử trừ phần tử cuối cùng có một phần tử kế tiếp và mỗi phần tử trừ phần tử đầu tiên có một phần tử kề trước. Vậy điều kiện đúng khi còn $r - 1$ vòng.

Khi trò chơi kết thúc, các điểm đã chọn có cùng thứ tự ở hai bên, nên Duplicator thắng.

2. Cho $\sigma$ là một câu đúng trong $A$, gọi $n$ là hạng lượng từ của câu này, và đặt $m = 2^n + 1$. Theo @thm:dfn-ef, $\sigma$ đúng trong $L_m$, và cấu trúc này hữu hạn. Vậy $A$ là giả hữu hạn. Các thứ tự $(\mathbb{N}, <)$ và $(\mathbb{Q}, <)$ thỏa mãn câu “$<$ là một thứ tự tuyến tính không có phần tử cuối cùng”. Một thứ tự tuyến tính hữu hạn không rỗng có một phần tử cuối cùng, nên câu này không có mô hình hữu hạn.
:::

::: solution exr:ulpr-no-countable-ultrapower
Nếu $U$ là siêu lọc chính của $i_0$, thì $[a]$ bằng lớp của hàm hằng có giá trị $a(i_0)$, nên ánh xạ đường chéo là toàn ánh. Nếu $U$ là siêu lọc không chính, thì $\mathfrak{M}^{\mathbb{N}} / U$ có $2^{\aleph_0}$ phần tử theo @thm:ulpr-size-countable, nên siêu lũy thừa này không đếm được.

Với phần thứ hai, cho $U$ là siêu lọc không chính, đặt $\mathfrak{M}^* = \mathfrak{M}^{\mathbb{N}} / U$, và xem $\mathfrak{M}$ là một cấu trúc con sơ cấp của $\mathfrak{M}^*$. Chọn $b \in M^* \setminus M$. Theo @thm:mstr-downward với $X = M \cup \{b\}$ và $\kappa = \aleph_0$, có một cấu trúc đếm được $\mathfrak{N} \preccurlyeq \mathfrak{M}^*$ thỏa mãn $M \cup \{b\} \subseteq N$. Với một công thức $\varphi$ và một bộ $a$ trong $M$, công thức $\varphi(a)$ có cùng chân trị trong $\mathfrak{M}$ và trong $\mathfrak{M}^*$, và có cùng chân trị trong $\mathfrak{N}$ và trong $\mathfrak{M}^*$. Vậy $\mathfrak{M} \preccurlyeq \mathfrak{N}$, và $b \in N \setminus M$.
:::

::: solution exr:ulpr-not-aleph-zero
Lớp này đóng đối với quan hệ đẳng cấu, vì các tập đẳng cấu có cùng cỡ. Với quan hệ tương đương sơ cấp, nhớ rằng mọi tập vô hạn thỏa mãn cùng các câu như nhau (@prop:mstr-spectra). Vậy $\mathbb{R} \in \mathcal{C}$ và $\mathbb{N} \notin \mathcal{C}$ tương đương sơ cấp với nhau.

Bây giờ cho $M_i \in \mathcal{C}$ với mỗi $i \in I$, cho $U$ là một siêu lọc trên $I$ và đặt $M = \prod_{i \in I} M_i / U$. Giả sử $M$ vô hạn. Ta chỉ ra rằng $M$ không đếm được. Cho $[a_0], [a_1], [a_2], \dots$ là các phần tử của $M$. Ta cần một phần tử của $M$ không có trong danh sách này. Mỗi $M_i$ hữu hạn hoặc không đếm được, nên một trong hai trường hợp sau xảy ra.

*Tập các $i$ có $M_i$ không đếm được nằm trong $U$.* Với các $i$ này, chọn $b(i) \in M_i$ khác mọi $a_n(i)$ với $n \in \mathbb{N}$. Chọn $b(i)$ bất kỳ với các $i$ còn lại. Khi đó $b(i) \neq a_n(i)$ với hầu hết $i$ theo $U$, nên $[b] \neq [a_n]$ với mỗi $n$. Lập luận này không cần tính chất nào của $U$.

*Tập $S$ các $i$ có $M_i$ hữu hạn nằm trong $U$.* Với $n \in \mathbb{N}$, đặt $X_n = \{i \in S : \lvert M_i \rvert \geq n\}$. Vì $M$ vô hạn, câu “có ít nhất $n$ phần tử” đúng trong $M$, nên $X_n \in U$. Không $i$ nào thuộc mọi $X_n$, nên $U$ là không đầy đủ đếm được. Trong tập các điều kiện $x \neq [a_n]$ với $n \in \mathbb{N}$, mỗi phần hữu hạn có một nghiệm chung, vì $M$ vô hạn. Ngôn ngữ là đếm được, nên theo @thm:ulpr-countable-saturation có một phần tử của $M$ thỏa mãn mọi điều kiện này.

Vậy $\lvert M \rvert \neq \aleph_0$, và $M \in \mathcal{C}$. Theo @thm:ulpr-elementary-class, lớp $\mathcal{C}$ không có tiên đề. Trong định lý ấy, không thể thay tính đóng đối với quan hệ tương đương sơ cấp bằng tính đóng đối với quan hệ đẳng cấu.
:::

::: solution exr:ulpr-frobenius
1. Trong đặc số $p$, ta có $(x + y)^p = x^p + y^p$. Vậy ánh xạ $x \mapsto x^p$ trên $\overline{\mathbb{F}_p}$ là một đồng cấu trường, và ánh xạ này là đơn ánh. Ánh xạ này là toàn ánh, vì mỗi đa thức $x^p - a$ có một nghiệm. Vậy đây là một tự đẳng cấu, và theo nhận xét sau @prop:ulpr-definable-sets, các ánh xạ này cho một tự đẳng cấu $\Phi$ của $L$. Đa thức $x^p - x$ có nhiều nhất $p$ nghiệm, và $\overline{\mathbb{F}_p}$ vô hạn. Vậy trong mỗi nhân tử có một phần tử nào đó bị di chuyển. Với một ký hiệu cho ánh xạ, đây là một câu, nên $\Phi$ di chuyển một phần tử nào đó của $L$.
2. Theo @ex:ulpr-complex, $L$ là trường đóng đại số, có đặc số 0 và có $2^{\aleph_0}$ phần tử. Cho $k$ như trong gợi ý. Trường này đếm được và đóng đại số, và mỗi $t \in L \setminus k$ siêu việt trên $k$.

*Bước 1. Mỗi đẳng cấu $\rho \colon F \to F'$ giữa hai trường con đếm được của $L$ mở rộng được thành một tự đẳng cấu của $L$.* Cho $B$ và $B'$ là các cơ sở siêu việt của $L / F$ và $L / F'$ (@thm:aclo-degree-invariant). Vì $L$ đại số trên $F(B)$, ta có $\lvert L \rvert \leq \lvert B \rvert + \aleph_0$, nên $\lvert B \rvert = 2^{\aleph_0}$. Đẳng thức tương tự đúng với $B'$. Một song ánh từ $B$ tới $B'$ mở rộng $\rho$ thành một đẳng cấu $F(B) \to F'(B')$. Trường $L$ là một bao đóng đại số của cả hai trường này, nên đẳng cấu ấy mở rộng được lên $L$ theo @thm:aclo-uniqueness.

*Bước 2. Cho $F \subseteq L$ là một trường con đếm được và $s \in L \setminus F$. Khi đó có một tự đẳng cấu của $L$ di chuyển $s$ và giữ cố định mỗi phần tử của $F$.*

Nếu $s$ đại số trên $F$, thì đa thức tối tiểu của $s$ có bậc ít nhất 2, và đa thức này tách được, vì đặc số là 0. Vậy đa thức này có một nghiệm $s' \neq s$ trong $L$, và có một đẳng cấu $F(s) \to F(s')$ trên $F$ đưa $s$ tới $s'$. Nếu $s$ siêu việt trên $F$, thì có một tự đẳng cấu của $F(s)$ trên $F$ đưa $s$ tới $s + 1$. Bây giờ dùng Bước 1.

*Bước 3. Ta có $\sigma(t) = r(t)$.* Cho $t \in L \setminus k$. Các tham số của $\sigma$ thuộc $k$. Vậy một tự đẳng cấu $\tau$ của $L$ giữ cố định mỗi phần tử của $k(t)$ sẽ ánh xạ đồ thị của $\sigma$ lên chính nó. Cặp $(t, \sigma(t))$ được đưa tới $(t, \tau(\sigma(t)))$, nên $\tau(\sigma(t)) = \sigma(t)$. Theo Bước 2 với $F = k(t)$, ta được $\sigma(t) \in k(t)$, nên $\sigma(t) = r(t)$ với một hàm hữu tỉ $r \in k(X)$.

*Bước 4. Có thể dùng cùng một $r$ cho mọi $t$.* Cho $t' \in L \setminus k$. Có một đẳng cấu $k(t) \to k(t')$ trên $k$ đưa $t$ tới $t'$. Theo Bước 1, đẳng cấu này mở rộng được thành một tự đẳng cấu $\tau$ của $L$. Tự đẳng cấu này ánh xạ đồ thị của $\sigma$ lên chính nó, và đưa $(t, r(t))$ tới $(t', r(t'))$. Vậy $\sigma(t') = r(t')$.

*Bước 5. Ta có $r(X) = X$.* Chọn $t \in L \setminus k$ và chọn $u \in L$ siêu việt trên trường đếm được $k(t)$. Khi đó $t$ và $u$ độc lập đại số trên $k$, và $u$, $t + u$ và $tu$ không thuộc $k$. Vì $\sigma$ là một đồng cấu, $r(t + u) = r(t) + r(u)$ và $r(tu) = r(t) r(u)$. Do tính độc lập, đây là các đồng nhất thức trong $k(X, Y)$:
$$ r(X + Y) = r(X) + r(Y) , \qquad r(XY) = r(X) r(Y) . $$
Viết $r = g / h$ với $g, h \in k[X]$ nguyên tố cùng nhau. Khi đó $g(X + Y)$ và $h(X + Y)$ nguyên tố cùng nhau trong $k[X, Y]$, vì $X \mapsto X + Y$ là một phép đổi biến. Vế phải của đồng nhất thức thứ nhất có mẫu số $h(X) h(Y)$, nên $h(X + Y)$ chia hết $h(X) h(Y)$. Nếu $h$ có một nghiệm $z \in k$, thì $X + Y - z$ chia hết $h(X) h(Y)$. Đa thức $h(X) h(Y)$ là tích của một hằng số và các nhân tử $X - z'$ và $Y - z'$, trái với tính phân tích duy nhất trong $k[X, Y]$. Vậy $h$ là hằng số, và $r$ là một đa thức, có bậc $d$ và có hệ số cao nhất $c$. Đa thức này không phải là hằng số, vì $\sigma$ là đơn ánh. Nếu $d \geq 2$, thì hệ số của $X^{d - 1} Y$ trong $r(X + Y)$ là $dc \neq 0$, còn trong $r(X) + r(Y)$ hệ số này là 0. Vậy $r = cX + e$. Đồng nhất thức thứ nhất cho $e = 2e$, nên $e = 0$. Đồng nhất thức thứ hai cho $c = c^2$, nên $c = 1$.

*Bước 6.* Vậy $\sigma(t) = t$ với mỗi $t \in L \setminus k$. Với $v \in k$, lấy $t \in L \setminus k$. Khi đó $t + v \notin k$, nên $\sigma(v) = \sigma(t + v) - \sigma(t) = v$. Do đó $\sigma$ là ánh xạ đồng nhất.

Theo phần 1, $\Phi$ khác ánh xạ đồng nhất, nên đồ thị của $\Phi$ không định nghĩa được. Trong nhân tử $\overline{\mathbb{F}_p}$, công thức $y = x \cdot x \cdots x$ với $p$ thừa số định nghĩa ánh xạ này. Công thức này thay đổi theo $p$, và không công thức nào định nghĩa được ánh xạ với hầu hết $p$ theo $U$.
:::

::: solution exr:ulpr-ax-isomorphic
1. Một đẳng cấu ánh xạ các phần tử đại số lên các phần tử đại số, nên $\mathbb{K}_U \cong \mathbb{K}_V$ kéo theo $\operatorname{Abs}(\mathbb{K}_U) \cong \operatorname{Abs}(\mathbb{K}_V)$.

Ngược lại, giả sử hai trường này đẳng cấu. Cả $\mathbb{K}_U$ và $\mathbb{K}_V$ là các siêu tích vô hạn của các trường hữu hạn, nên chúng là giả hữu hạn, và chúng có đặc số 0. Theo định lý Ax, hai trường này tương đương sơ cấp. Chứng minh của @thm:ulpr-isomorphic-ch dùng bốn điều về hai cấu trúc $\mathfrak{M}^*$ và $\mathfrak{N}^*$. Ngôn ngữ đếm được, hai cấu trúc tương đương sơ cấp, và chúng có $\aleph_1$ phần tử. Trong mỗi cấu trúc, một tập đếm được các điều kiện với đếm được tham số có một nghiệm chung nếu mỗi phần hữu hạn có một nghiệm chung. Chứng minh chỉ dùng cấu trúc của siêu lũy thừa để có được các điều này. Ở đây ngôn ngữ các vành là đếm được. Cả hai trường có $2^{\aleph_0} = \aleph_1$ phần tử theo @thm:ulpr-size-countable. Tập $P$ đếm được, nên $U$ và $V$ là không đầy đủ đếm được, và @thm:ulpr-countable-saturation đúng với mỗi siêu tích. Vậy cùng cách xây dựng có độ dài $\omega_1$ cho một đẳng cấu $\mathbb{K}_U \cong \mathbb{K}_V$.

2. Theo định lý Łoś, $f$ có nghiệm trong $\mathbb{K}_U$ khi và chỉ khi $S_f \in U$, và điều tương tự đúng với $V$. Vậy một đẳng cấu kéo theo $S_f \in U \iff S_f \in V$ với mỗi $f$.

Ngược lại, giả sử sự tương đương này đúng với mỗi $f$. Đặt $A = \operatorname{Abs}(\mathbb{K}_U)$ và $B = \operatorname{Abs}(\mathbb{K}_V)$. Một nghiệm của $f \neq 0$ trong $\mathbb{K}_U$ là đại số, nên nghiệm ấy thuộc $A$. Do đó cùng những đa thức $f \neq 0$ trong $\mathbb{Z}[x]$ có nghiệm trong $A$ và trong $B$, và điều tương tự đúng với $\mathbb{Q}[x]$, vì ta có thể nhân với một mẫu số chung.

Cho $F \subseteq A$ là một mở rộng hữu hạn của $\mathbb{Q}$. Theo @thm:sepn-primitive-element, $F = \mathbb{Q}(\theta)$. Đa thức tối tiểu của $\theta$ có một nghiệm trong $A$, nên có một nghiệm trong $B$. Nghiệm này cho một phép nhúng $F \to B$. Số phép nhúng không vượt quá số nghiệm của đa thức tối tiểu, nên số phép nhúng là hữu hạn.

Trường $A$ đếm được, nên $A$ là hợp của các mở rộng hữu hạn $F_0 \subseteq F_1 \subseteq F_2 \subseteq \cdots$ của $\mathbb{Q}$. Ta gọi một phép nhúng $F_n \to B$ là *tốt* nếu với mỗi $m \geq n$, phép nhúng này mở rộng được thành một phép nhúng $F_m \to B$. Với mỗi $m$, một phép nhúng của $F_m$ là một mở rộng của hạn chế của phép nhúng ấy trên $F_0$. Có hữu hạn phép nhúng của $F_0$, nên một trong số đó mở rộng được lên $F_m$ với vô hạn $m$, và do đó với mọi $m$. Phép nhúng này là tốt. Bây giờ cho một phép nhúng tốt của $F_n$. Phép nhúng này có hữu hạn cách mở rộng lên $F_{n + 1}$, và với mỗi $m > n$, một trong các phép nhúng mở rộng này mở rộng được lên $F_m$. Vậy một trong số đó là tốt, vì cùng lý do. Đây là lập luận của bổ đề König (@thm:psc-konig). Ta được một dãy các phép nhúng tốt trong đó mỗi phép nhúng mở rộng phép nhúng đứng trước, và hợp của dãy là một phép nhúng $\alpha \colon A \to B$. Theo tính đối xứng, có một phép nhúng $\beta \colon B \to A$.

Đặt $j = \beta \circ \alpha \colon A \to A$, và cho $\theta \in A$ có đa thức tối tiểu $g$. Phép nhúng $j$ ánh xạ tập hữu hạn các nghiệm của $g$ trong $A$ vào chính tập ấy, và $j$ là đơn ánh, nên $j$ là toàn ánh trên tập này. Vậy $\theta$ thuộc ảnh của $j$. Do đó $j$ là toàn ánh, và $\beta$ cũng vậy. Vậy $\beta$ là một đẳng cấu, $A \cong B$, và phần 1 cho $\mathbb{K}_U \cong \mathbb{K}_V$.
:::

::: solution exr:ulpr-lean-infinite
```lean
import Mathlib.ModelTheory.Ultraproducts
import Mathlib.SetTheory.Cardinal.Finite

open FirstOrder Language

theorem ultraproduct_infinite {ι : Type*} (U : Ultrafilter ι) (M : ι → Type*)
    [∀ i, Finite (M i)] [∀ i, Nonempty (M i)]
    (h : ∀ n : ℕ, ∀ᶠ i in (U : Filter ι), n ≤ Nat.card (M i)) :
    Infinite ((U : Filter ι).Product M) := by
  let S (i : ι) : Language.empty.Structure (M i) := emptyStructure
  let := Ultraproduct.structure (L := Language.empty) (M := M) (u := U)
  rw [← model_infiniteTheory_iff Language.empty, Theory.model_iff]
  rintro _ ⟨n, rfl⟩
  rw [Ultraproduct.sentence_realize]
  filter_upwards [h n] with i hi
  rw [Sentence.realize_cardGe, ← Nat.cast_card]
  exact_mod_cast hi
```

Hai dòng có `let` cho mỗi $M_i$ và cho siêu tích cấu trúc của ngôn ngữ không có ký hiệu nào. Một tập là vô hạn khi và chỉ khi tập ấy thỏa mãn câu “có ít nhất $n$ phần tử” với mỗi $n$, và các dòng `rw` và `rintro` cố định một $n$. Sau đó `Ultraproduct.sentence_realize` thay tính đúng trong siêu tích bằng tính đúng với hầu hết $i$ theo $U$. Với các $i$ này, giả thiết `h n` cho ta câu ấy, sau khi chuyển từ các bản số sang các số.
:::
