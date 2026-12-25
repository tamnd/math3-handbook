---
title: "Lời giải"
source: content/F9-forcing/06-independence-of-ch/solutions.md
source_hash: "00d5192e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cnch-opening
1. Đúng một điều kiện: thêm cặp $((1, 1), 1)$. Ở cột $0$, cả hai hàng đã được quyết định và trùng nhau. Ở cột $2$, cả hai vị trí còn trống, và một cặp mới không cho thấy sự khác nhau ở cột đó.
2. Cho $s$ là một dãy hữu hạn. Xét tập các điều kiện $p$ có tính chất sau: có một $\alpha < \kappa$ thỏa mãn $p(\alpha, i) = s(i)$ với mọi $i < |s|$. Tập này thuộc $M$. Tập này trù mật, vì ta có thể viết $s$ vào một hàng còn trống trong điều kiện đã cho. Vậy $G$ gặp tập này.
3. Ví dụ: “cặp $(g(0, 0), g(0, 1))$ là gì?” Bốn điều kiện là $\{((0, 0), i), ((0, 1), j)\}$ với $i, j \in \{0, 1\}$.
4. Phát biểu thứ nhất và phát biểu thứ ba đúng. Với phát biểu thứ nhất, một số thứ tự đếm được trong $M$ thì đếm được trong $M[G]$, nên $\omega_1^{M[G]}$ không nhỏ hơn. Với phát biểu thứ ba, $\omega_2^M$ là một tập con của tập đếm được $M$. Phát biểu thứ hai sai với $\operatorname{Fn}(\omega, \omega_1^M)$.
:::

::: answer chk:cnch-delta-system
1. Các tập $\{1, 2, 3\}, \{1, 5, 6\}, \{1, 7, 8\}$ tạo thành một hệ Δ với lõi $\{1\}$. Thay cho $\{1, 2, 3\}$, ta cũng có thể lấy $\{1, 2, 4\}$ hoặc $\{1, 3, 4\}$.
2. Lấy các $\alpha = \omega^2 \cdot \gamma$ với $\gamma < \omega_1$. Nếu $\alpha < \beta$ là hai số trong số đó, thì $\alpha + \omega < \beta$, nên $B_\alpha \cap B_\beta = \emptyset$. Lõi là tập rỗng. Không có hệ Δ không đếm được nào trong họ này có lõi khác rỗng, vì mỗi điểm chỉ nằm trong đếm được tập của họ.
3. Ở câu “chỉ có đếm được hàm từ $R$ đến $J$”.
4. Poset thứ nhất có ccc, vì $J = \omega$ đếm được. Poset thứ hai không có ccc, theo phần 2 của mệnh đề. Việc $I = 3$ hữu hạn không giúp được gì.
:::

::: answer chk:cnch-cardinals
1. Ta có $F(2) = \{1\}$, vì $p$ quyết định hai ô đầu tiên của hàng $2$. Ta có $F(5) = \{0, 1, 2, 3\}$, vì số $1$ đầu tiên nằm ở cột $3$ hoặc trước cột đó.
2. Ở việc chọn các điều kiện $q_b$. Trong định lý, ta còn dùng việc hợp của đếm được tập đếm được là đếm được.
3. Tập $F(a)$ có nhiều nhất là $\aleph_1$ phần tử trong $M$. Với $\kappa = \omega_1^M$, bước 1 không dùng được, vì một tập con của $\omega_1$ có lực lượng $\aleph_1$ có thể không bị chặn. Với $\kappa = \omega_2^M$, bước 1 dùng được: một tập có lực lượng $\aleph_1$ bị chặn trong bản số chính quy $\omega_2$. Vậy poset này bảo toàn $\omega_2^M$ và mọi bản số lớn hơn.
4. Không. Cho $X \in M[G]$ là tập giá trị của một hàm $f: \omega \to \beta$ với một số thứ tự $\beta \in M$. Theo bổ đề, $X \subseteq \bigcup_n F(n)$. Tập hợp này thuộc $M$, và nó đếm được trong $M$.
:::

::: answer chk:cnch-theorem
1. Mở rộng $M[G]$ là một mô hình của ZFC với cùng các bản số như $M$, và $2^{\aleph_0} \ge \aleph_2$ đúng trong $M[G]$. Hơn nữa, $2^{\aleph_0} \ge \aleph_7$ đúng, vì $\aleph_7$ số thực của $M$ vẫn còn. Vậy CH sai trong $M[G]$, cũng như trong $M$.
2. Phần này cần phép tương đối hóa và tính tuyệt đối (Mục 1.2 đến Mục 1.5), các mô hình bắc cầu đếm được (Mục 1.7), cùng với các poset và các bộ lọc generic (Chương 4). Phần này cũng cần các tên, định lý forcing và bước đi đến tính phi mâu thuẫn (Chương 5), và Mục 6.1 đến Mục 6.3. Phần này không cần Chương 2 và Chương 3. Mô hình $\mathbf{L}$ chỉ được dùng cho nửa kia.
3. Đối với chúng ta, tập các số thực của $M[G]$ đếm được, vì ta có một danh sách của chúng nằm ngoài $M[G]$. Câu $2^{\aleph_0} \ge \aleph_2$ nói rằng chính $M[G]$ không chứa danh sách nào có độ dài $\omega_1$ gồm mọi số thực của nó.
4. Hai câu này không giống nhau. Câu thứ hai đúng, vì “CH hoặc $\neg$CH” là một chân lý logic. Câu thứ nhất sai nếu ZF phi mâu thuẫn, theo @thm:cnch-independence.
:::

::: answer chk:cnch-value
1. Ta lấy $\kappa = \omega_9^M$ hàng. Trong $M$ ta có $\aleph_5^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = \aleph_5$. Công thức Hausdorff cho $\aleph_6^{\aleph_0} = \aleph_6 \cdot \aleph_5 = \aleph_6$, và sau ba bước nữa, $\aleph_9^{\aleph_0} = \aleph_9$.
2. Poset này đếm được, nên nó có nhiều nhất là $2^{\aleph_0} = \aleph_1$ phản xích, và có nhiều nhất là $\aleph_1^{\aleph_0} = \aleph_1$ tên đẹp. Có đúng $\aleph_1$ tên đẹp, vì các tên $\check{x}$ với $x \subseteq \omega$ thuộc $M$ là các tên đẹp. Vậy $2^{\aleph_0} = \aleph_1$ trong mở rộng.
3. Bản số $\aleph_{\omega_1}$ có độ đồng cuối $\omega_1$, và $\aleph_{\omega_1 + 1}$ là chính quy. Cả hai đều có thể. Các bản số $\aleph_{\omega + \omega}$ và $\aleph_{\omega_1 + \omega}$ có độ đồng cuối $\omega$, nên chúng là không thể.
4. Ở việc đếm các phản xích: một tập con đếm được của $\mathbb{P}$ là tập giá trị của một hàm $\omega \to \mathbb{P}$. Khi không có ccc, ta chỉ biết rằng có nhiều nhất là $2^\kappa$ phản xích, và ta được chặn $2^\kappa$ cho continuum. Chặn này lớn hơn $\kappa$.
:::

::: answer chk:cnch-force-ch
1. Hàm $g_\alpha$ là một số thực của $M[G]$, nên nó thuộc $M$ theo phần 1. Làm trực tiếp: tập các điều kiện quyết định mọi vị trí $\omega \cdot \alpha + n$ với $n \in \omega$ là trù mật, và $G$ gặp tập này. Phần của một điều kiện như vậy tại các vị trí này thuộc $M$.
2. Cho $p_\beta$ là hàm trên $\beta$ có giá trị hằng $0$, với $\beta < \omega_1$. Một mở rộng chung sẽ có miền xác định $\omega_1$, mà tập này không đếm được trong $M$.
3. Một điều kiện là một hàm từ một tập con đếm được của $\omega_1$ đến $2$. Đó là một tập con đếm được của $\omega_1 \times 2$. Vậy có nhiều nhất là $\aleph_1^{\aleph_0} = \aleph_1$ điều kiện, và có đúng $\aleph_1$ điều kiện.
4. Ta có thể chọn dãy $(p_n)$ và các giá trị $a_n$. Nhưng hợp $\bigcup_n p_n$ có thể có miền xác định vô hạn, và khi đó nó không là một điều kiện.
:::

::: answer chk:cnch-cohen-reals
1. Tập thứ nhất và tập thứ ba là các cây mảnh: từ $s$ đi đến $s1111$, hoặc đến $s11$. Tập thứ hai là một cây, nhưng nó không mảnh, vì mọi mở rộng của $0$ đều thuộc tập này.
2. Với $c'$, câu trả lời là có. Cho $T \in M$ là một cây mảnh. Một điều kiện quyết định hữu hạn ô của $c'$. Ta mở rộng các ô này thành một dãy $t \notin T$ và viết $t$ vào các vị trí chẵn. Vậy theo tính trù mật, $c' \notin [T]$. Với $c''$, câu trả lời là không: các dãy có $0$ tại mọi vị trí lẻ tạo thành một cây mảnh thuộc $M$, và $c''$ là một nhánh của cây đó.
3. Độ đo là $2^{-6}$. Có $0 + 1 + 2 + 3 + 4 + 5 = 15$ vị trí trước $I_5$, nên chứng minh dùng $2^{15} = 32768$ tập $N_s$ với $|s| = 21$.
4. Đặt $h(n) = \max(h_1(n), h_2(n))$. Hàm này thuộc $M[c]$. Theo phần 2 của @prop:cnch-no-dominating, nó không trội hơn mọi hàm thuộc $M$. Vậy có một $f \in M$ thỏa mãn $f(n) > h(n)$ với vô hạn $n$.
:::

::: answer chk:cnch-symmetric
1. Ta có $\pi(q) = \{((1, 0), 1), ((0, 0), 0), ((2, 5), 1)\}$. Hai điều kiện này không tương thích, vì chúng khác nhau tại vị trí $(0, 0)$. Chứng minh chỉ đổi chỗ $n$ với một hàng $n'$ *trống* trong $q$.
2. Các giá là $\{2, 7\}$ và $\{0, 1, 2\}$. Với tên thứ hai: một hoán vị gửi tập $\{0, 1, 2\}$ lên chính tập đó thì gửi tên này đến chính nó, và một hoán vị gửi $0$ đến $3$ thì không. Một giá $E$ phải có tính chất là mỗi $\pi \in \operatorname{fix}(E)$ gửi tập $\{0, 1, 2\}$ lên chính tập đó. Cho $i \in \{0, 1, 2\}$ là một số không thuộc $E$, và lấy một $k \ge 3$ không thuộc $E$. Phép đổi chỗ $i$ và $k$ thuộc $\operatorname{fix}(E)$, và nó di chuyển tên này. Vậy $E$ chứa cả ba số.
3. Giá trị của tên là tập này. Tên này không có giá: với mỗi tập hữu hạn $E$ có một số chẵn và một số lẻ nằm ngoài $E$, và phép đổi chỗ hai số đó di chuyển tên này.
4. Không. Các tên $\dot{a}_n \in \operatorname{dom}(\dot{A})$ không có giá $\emptyset$. Vậy $\dot{A}$ có một giá, nhưng nó không đối xứng *di truyền*.
:::

::: answer chk:cnch-computing
1. Ở cặp đầu tiên $\{1, 2\}, \{1, 3\}$. Lõi là $\{1\}$, và danh sách $F_R$ chứa $\{1, 2\}, \{1, 3\}, \{1, 4\}$. Các phần còn lại của chúng rời nhau.
2. Các bộ ba $035, 045, 125, 145, 235$ có các phần còn lại $03, 04, 12, 14, 23$. Chúng tạo thành chu trình $0 - 3 - 2 - 1 - 4 - 0$.
3. Có $(9^2 - 7^2) \cdot 3^2 = 32 \cdot 9 = 288$ điều kiện.
4. Có $2^m$ điều kiện. Một điều kiện như vậy quyết định cả hai ô ở mỗi cột, và hai ô này bằng nhau. Nếu một ô của một cột còn thiếu, thì ta có thể chọn nó sao cho hai hàng khác nhau.
:::

## Bài tập

::: solution exr:cnch-chain
Các tập $\{1, 2\}, \{3, 4\}, \{5, 6\}$ đôi một rời nhau. Vậy chúng tạo thành một hệ Δ với lõi rỗng.

Lõi của một hệ gồm ba thành viên không thể khác rỗng: một điểm của lõi nằm trong mọi thành viên, mà mỗi điểm nằm trong nhiều nhất là hai tập của bảy tập này. Vậy các thành viên của một hệ như vậy đôi một rời nhau, và $k$ thành viên cần $2k$ điểm. Có $8$ điểm, nên $k \le 4$. Các tập $\{1, 2\}, \{3, 4\}, \{5, 6\}, \{7, 8\}$ cho thấy rằng $4$ là có thể.
:::

::: solution exr:cnch-countable-family
1. Đặt $B_n = \{0, \dots, n\}$, và cho $i < j < k$. Khi đó $B_i \cap B_j = B_i$ và $B_j \cap B_k = B_j$. Hai tập này khác nhau, nên ba tập đã cho không phải là một hệ Δ.
2. Ta đi qua chứng minh của @lem:cnch-delta-system với “vô hạn” thay cho “không đếm được”, và với “hữu hạn” thay cho “đếm được”. Chỉ có $n + 1$ số phần tử có thể có. Vậy vô hạn tập trong họ có cùng số phần tử, và ta có thể giả sử rằng mọi tập đều có $n$ phần tử. Ta dùng quy nạp theo $n$. Với $n = 0$, lấy $J = I$.

   Cho $n > 0$. Nếu có một điểm $x$ nằm trong vô hạn $A_i$, thì bỏ $x$ khỏi các tập này, dùng giả thiết quy nạp, và đưa $x$ vào lõi. Nếu mỗi điểm chỉ nằm trong hữu hạn $A_i$, thì lần lượt chọn $i_0, i_1, i_2, \dots$. Tập $A_{i_0} \cup \dots \cup A_{i_{k - 1}}$ hữu hạn, nên chỉ có hữu hạn $A_i$ gặp tập này. Vậy có một $i_k$ sao cho $A_{i_k}$ và tập này rời nhau. Các tập $A_{i_k}$ đôi một rời nhau và khác rỗng, và $J = \{i_k : k \in \omega\}$ là vô hạn.

   Chặn được dùng ở bước đầu tiên. Hợp của hữu hạn tập hữu hạn là hữu hạn. Nếu mọi số phần tử đều có thể có, thì mỗi số có thể chỉ xuất hiện một lần, như trong phần 1.
:::

::: solution exr:cnch-collapse-antichain
Các điều kiện $\{(0, \alpha)\}$ với $\alpha < \omega_1$ đôi một không tương thích, và có $\aleph_1$ điều kiện như vậy.

Với phản xích thứ hai, lấy mọi hàm từ $\{0, 1\}$ vào $\omega_1$, tức là các điều kiện $\{(0, \alpha), (1, \beta)\}$ với $\alpha, \beta < \omega_1$. Hai điều kiện khác nhau trong số đó khác nhau tại $0$ hoặc tại $1$, nên chúng không tương thích. Có $\aleph_1 \cdot \aleph_1 = \aleph_1$ điều kiện như vậy. Phản xích này là tối đại: mỗi điều kiện $p$ có thể được mở rộng thành một điều kiện $q$ với $\{0, 1\} \subseteq \operatorname{dom}(q)$, và $q$ mở rộng $q \restriction \{0, 1\}$. Vậy $p$ tương thích với một thành viên của phản xích.

Một điều kiện là một tập con hữu hạn của $\omega \times \omega_1$. Tập này có lực lượng $\aleph_1$, và nó có $\aleph_1$ tập con hữu hạn. Vậy cả poset có lực lượng $\aleph_1$.
:::

::: solution exr:cnch-aleph-three
Bản số $\omega_3^M$ chính quy trong $M$, nên độ đồng cuối của nó không đếm được, và GCH cho $\aleph_3^{\aleph_0} = \aleph_3$ trong $M$ (phần 3 của @prop:cof-gch-powers). Theo @thm:cnch-continuum, $2^{\aleph_0} = \aleph_3$ trong $M[G]$.

Trong $M$ có một song ánh giữa $\omega_1$ và tập các số thực của $M$. Song ánh này thuộc $M[G]$, và $\omega_1$ là cùng một số thứ tự trong $M[G]$. Vậy có đúng $\aleph_1$ số thực của $M[G]$ thuộc $M$. Nếu chỉ có $\aleph_2$ số thực hoặc ít hơn không thuộc $M$, thì $M[G]$ sẽ có nhiều nhất là $\aleph_1 + \aleph_2 = \aleph_2$ số thực. Vậy có $\aleph_3$ số thực không thuộc $M$.
:::

::: solution exr:cnch-power-omega-one
Các bản số của $M$ và của $M[G]$ là như nhau. Theo @thm:cnch-continuum, ta có $2^{\aleph_0} = \aleph_2$ trong $M[G]$, nên $2^{\aleph_1} \ge \aleph_2$.

Với chiều kia, ta đếm trong $M$ các tên đẹp cho các tập con của $\omega_1$. Có $\aleph_2$ điều kiện, và mỗi phản xích là đếm được. Vậy có nhiều nhất là $\aleph_2^{\aleph_0} = \aleph_2$ phản xích. Một tên đẹp cho một tập con của $\omega_1$ là một dãy có độ dài $\omega_1$ gồm các phản xích. Vậy có nhiều nhất là $\aleph_2^{\aleph_1}$ tên đẹp, và số này là $\aleph_2$ theo phần 3 của @prop:cof-gch-powers, vì $\aleph_1 < \operatorname{cf} \aleph_2$. Theo @prop:fnam-nice-names, mỗi tập con của $\omega_1$ thuộc $M[G]$ là giá trị của một trong các tên này. Danh sách các tên này thuộc $M$, nên trong $M[G]$ có một ánh xạ từ $\omega_2$ lên $\mathcal{P}(\omega_1)$.

*Giá trị của $2^{\aleph_2}$.* Theo cùng cách đó, có nhiều nhất là $\aleph_2^{\aleph_2} = \aleph_3$ tên đẹp cho các tập con của $\omega_2$, theo GCH trong $M$. Vậy $2^{\aleph_2} \le \aleph_3$ trong $M[G]$, và theo định lý Cantor, $2^{\aleph_2} = \aleph_3$.
:::

::: hint exr:cnch-aleph-omega-rows
Trong $M[G]$ ta có $2^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} \ge \kappa^{\aleph_0}$.
:::

::: solution exr:cnch-aleph-omega-rows
1. Cho $\mu$ là bản số mà $M$ gọi là $\kappa^{\aleph_0}$. Các bản số là như nhau trong $M$ và trong $M[G]$.

   *Không vượt quá $\mu$.* Trong $M$ có $\kappa$ điều kiện, có nhiều nhất là $\mu$ phản xích, và có nhiều nhất là $\mu^{\aleph_0} = \mu$ tên đẹp cho các tập con của $\omega$. Như trong chứng minh của @thm:cnch-continuum, $2^{\aleph_0} \le \mu$ trong $M[G]$.

   *Ít nhất là $\mu$.* Ta làm việc trong $M[G]$. Theo @thm:cnch-not-ch, $2^{\aleph_0} \ge \kappa$. Vậy $2^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} \ge \kappa^{\aleph_0}$, trong đó lũy thừa cuối cùng là lũy thừa của $M[G]$. Tập mọi hàm từ $\omega$ vào $\kappa$ chứa các hàm thuộc $M$, và có $\mu$ hàm như vậy. Vậy $\kappa^{\aleph_0} \ge \mu$.
2. Theo phần 1, ta tính $\aleph_\omega^{\aleph_0}$ trong $M$. Số này ít nhất là $2^{\aleph_0} = \aleph_{\omega + 5}$. Số này không vượt quá $\aleph_{\omega + 5}^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = \aleph_{\omega + 5}$. Vậy $2^{\aleph_0} = \aleph_{\omega + 5}$ trong $M[G]$: các hàng mới không làm thay đổi continuum.
:::

::: hint exr:cnch-perfect-set
Các điều kiện của $\operatorname{Fn}(2^{< \omega}, 2^{< \omega})$ cho một hàm $d$ viết một từ hữu hạn tại mỗi đỉnh của cây $2^{< \omega}$. Đọc các từ dọc theo một nhánh $y$, và viết xen các chữ số của $y$ vào giữa các từ này.
:::

::: solution exr:cnch-perfect-set
*Một hàm generic $d$.* Đặt $\mathbb{Q} = \operatorname{Fn}(2^{< \omega}, 2^{< \omega})$. Poset này và $\operatorname{Fn}(\omega, 2)$ đếm được trong $M$, và trong cả hai, mỗi điều kiện có hai mở rộng không tương thích. Theo @thm:fpos-countable-atomless, áp dụng trong $M$, có các phép nhúng trù mật từ $\omega^{< \omega}$ vào cả hai poset. Dùng @prop:fnam-dense-embedding hai lần, ta được một bộ lọc $H$ trên $\mathbb{Q}$ generic trên $M$ với $M[H] = M[c]$. Đặt $d = \bigcup H$. Đây là một hàm từ $2^{< \omega}$ vào $2^{< \omega}$.

*Cây.* Với $s \in 2^n$, cho $w(s)$ là từ hữu hạn
$$ w(s) = d(\emptyset)\; s(0)\; d(s \restriction 1)\; s(1)\; d(s \restriction 2) \dots s(n - 1)\; d(s) . $$
Nếu $s \subseteq s'$, thì $w(s) \subseteq w(s')$. Các từ $w(s0)$ và $w(s1)$ bắt đầu bằng $w(s)0$ và $w(s)1$, nên chúng không tương thích. Cho $T \in M[c]$ là tập mọi đoạn đầu của các từ $w(s)$. Đây là một cây, và mỗi phần tử của cây là một đoạn đầu của một $w(s)$ nào đó, nên nó có các mở rộng không tương thích $w(s0)$ và $w(s1)$ trong $T$. Vậy $T$ hoàn hảo.

*Các nhánh.* Cho $x \in [T]$. Với mỗi $n$, có một $s \in 2^n$ sao cho từ $w(s)$ là một đoạn đầu của $x$. Để thấy điều này, dùng quy nạp theo $n$. Trường hợp $n = 0$ đúng, vì mỗi phần tử đủ dài của $T$ bắt đầu bằng $d(\emptyset)$. Nếu $w(s) \subseteq x$ với $s \in 2^n$, thì chữ số tiếp theo $i$ của $x$ cho $w(si) \subseteq x$, vì mỗi phần tử đủ dài của $T$ mà bắt đầu bằng $w(s)i$ thì cũng bắt đầu bằng $w(si)$.

*Mỗi nhánh là một số thực Cohen.* Cho $S \in M$ là một cây mảnh. Cho $D$ là tập các điều kiện $p \in \mathbb{Q}$ sao cho có một $n$ với hai tính chất sau. Điều kiện $p$ quyết định $d$ trên mọi dãy có độ dài không vượt quá $n$, và các từ $w(s)$ mà $p$ cho với $s \in 2^n$ đều nằm ngoài $S$. Tập $D$ thuộc $M$. Ta chỉ ra rằng tập này trù mật. Cho $p$ là một điều kiện. Chọn $n$ lớn hơn độ dài của mỗi dãy thuộc $\operatorname{dom}(p)$. Mở rộng $p$ bằng giá trị $\emptyset$ cho mọi dãy có độ dài nhỏ hơn $n$ mà tại đó $p$ chưa xác định. Bây giờ với mỗi dãy $s \in 2^n$ trong số $2^n$ dãy, từ $w(s)$ đã biết, trừ phần cuối $d(s)$. Vì $S$ mảnh, ta có thể chọn $d(s)$ sao cho $w(s) \notin S$. Điều kiện mới thuộc $D$.

Vậy $H$ gặp $D$. Cho $n$ là số ứng với điều kiện này. Mỗi $x \in [T]$ bắt đầu bằng $w(s)$ với một $s \in 2^n$ nào đó, và $w(s) \notin S$. Vậy $x \notin [S]$. Điều này đúng với mỗi cây mảnh $S \in M$, và theo @thm:cnch-cohen-real, $x$ là một số thực Cohen trên $M$.
:::

::: solution exr:cnch-null-sets
1. Ta chỉ ra rằng $T$ mảnh. Nếu không, thì mọi mở rộng của một $s$ nào đó đều thuộc $T$, và $N_s \subseteq [T]$ theo chứng minh của @lem:cnch-nowhere-dense. Khi đó $N_s$ có độ đo không. Ánh xạ $x \mapsto \sum_n x(n) 2^{-n-1}$ gửi $N_s$ lên một đoạn đóng có độ dài $2^{-|s|}$, và nó gửi các tập có độ đo không đến các tập có độ đo không. Điều này mâu thuẫn với @thm:leb-interval-not-null. Vậy $T$ mảnh, và $c \notin [T]$ theo @thm:cnch-cohen-real.
2. Cho $I_n$ là các khối trong chứng minh của @prop:cnch-ground-null. Cho $Z_n$ là tập các $x \in 2^\omega$ sao cho $x(k) = 0$ với mọi $k \in I_n$, và đặt
   $$ H = \bigcap_m \bigcup_{n \ge m} Z_n . $$
   Tập $Z_n$ là hợp của hữu hạn tập $N_s$, và các độ đo của chúng có tổng $2^{-(n + 1)}$. Vậy $\bigcup_{n \ge m} Z_n$ được phủ bởi các tập $N_s$ với tổng $2^{-m}$, và $H$ có độ đo không. Xét dãy có số hạng thứ $m$ là một danh sách các từ hữu hạn $s$ này. Dãy này thuộc $M$, vì nó được định nghĩa trong $M$. Đây là mã cần tìm. Bây giờ ta có $c \in H$: với mỗi $m$, xét tập các điều kiện $p$ có tính chất sau: có một $n \ge m$ sao cho $p(k) = 0$ với mọi $k \in I_n$. Tập này trù mật và thuộc $M$.

   Vậy khẳng định “không thuộc tập có độ đo không nào có mã trong $M$” sai với các số thực Cohen. Các số thực có tính chất trong khẳng định này được gọi là *số thực ngẫu nhiên* trên $M$. Chúng đến từ một poset khác.
:::

::: solution exr:cnch-ch-stays
Một song ánh $\omega \times \omega \to \omega$ thuộc $M$ cho một đẳng cấu giữa $\operatorname{Fn}(\omega \times \omega, 2)$ và $\operatorname{Fn}(\omega, 2)$ trong $M$. Vậy $M[c]$ là một mở rộng như trong @exr:cnch-aleph-omega-rows với $\kappa = \omega$. Theo phần 1 của bài tập đó, $2^{\aleph_0}$ của $M[c]$ là bản số mà $M$ gọi là $\aleph_0^{\aleph_0}$, và đó là $2^{\aleph_0}$ của $M$.

Nếu CH đúng trong $M$, thì $2^{\aleph_0} = \aleph_1$ trong $M$ và trong $M[c]$, và $\aleph_1$ là cùng một bản số trong cả hai. Tập $2^\omega \cap M$ có lực lượng $\aleph_1 = 2^{\aleph_0}$ trong $M[c]$, nhờ một song ánh thuộc $M$. Tập này có độ đo không theo @prop:cnch-ground-null. Vậy các số thực cũ nhiều bằng tất cả các số thực, và chúng tạo thành một tập có độ đo không.
:::

::: hint exr:cnch-stationary
Xấp xỉ hàm gửi $\alpha$ đến phần tử nhỏ nhất của $C$ lớn hơn $\alpha$.
:::

::: solution exr:cnch-stationary
Theo @thm:cnch-ccc-cardinals, $\omega_1$ là cùng một số thứ tự trong $M$ và trong $M[G]$.

1. Trong $M[G]$, cho $f(\alpha)$ là phần tử nhỏ nhất của $C$ lớn hơn $\alpha$, với $\alpha < \omega_1$. Theo @lem:cnch-approximation, có một $F \in M$ sao cho $f(\alpha) \in F(\alpha) \subseteq \omega_1$ và $F(\alpha)$ đếm được trong $M$. Ta làm việc trong $M$. Một tập con đếm được của $\omega_1$ bị chặn, nên có một $h(\alpha) < \omega_1$ lớn hơn mọi phần tử của $F(\alpha)$. Đặt
   $$ D = \{\delta < \omega_1 : \delta > 0 \text{ là một số thứ tự giới hạn, và } h(\alpha) < \delta \text{ với mỗi } \alpha < \delta\} . $$
   Cận trên nhỏ nhất của các phần tử của $D$, nếu nhỏ hơn $\omega_1$, thì thuộc $D$. Vậy $D$ đóng. Để thấy rằng $D$ không bị chặn, cho $\delta_0 < \omega_1$. Chọn $\delta_{n + 1} > \delta_n$ lớn hơn mọi $h(\alpha)$ với $\alpha \le \delta_n$. Có thể làm như vậy, vì đây là đếm được số thứ tự. Khi đó $\sup_n \delta_n \in D$. Vậy $D$ là một tập club trong $M$. Tập $D$ cũng là một tập club trong $M[G]$, vì đóng và không bị chặn trong $\omega_1$ là một tính chất $\Delta_0$ của $D$ và $\omega_1$.

   Cho $\delta \in D$. Với $\alpha < \delta$, ta có $\alpha < f(\alpha) < h(\alpha) < \delta$, và $f(\alpha) \in C$. Vậy $C$ không bị chặn trong $\delta$, và $\delta \in C$ vì $C$ đóng. Do đó $D \subseteq C$.
2. Cho $C \in M[G]$ là một tập club trong $\omega_1$. Lấy $D$ từ phần 1. Vì $S$ là một tập dừng trong $M$, tập $S \cap D$ khác rỗng. Vậy $S \cap C$ khác rỗng.
:::

::: hint exr:cnch-diamond
Cho trước các tên của một tập $A \subseteq \omega_1$ và một tập club $C$, hãy dựng $p_0 \ge p_1 \ge \dots$ sao cho $q = \bigcup_n p_n$ biết $A \cap \delta$ và cưỡng bức $\delta \in C$, trong đó $\delta$ là một số thứ tự giới hạn với $\operatorname{dom}(q) \subseteq \delta$. Bạn còn có thể thêm gì vào $q$?
:::

::: solution exr:cnch-diamond
Theo phần 1 của @thm:cnch-force-ch, $\omega_1$ là như nhau trong $M$ và $M[G]$. Dãy $(A_\alpha)$ được định nghĩa từ $g$, nên nó thuộc $M[G]$, và $A_\alpha \subseteq \alpha$. Cho $A \subseteq \omega_1$ và cho $C$ là một tập club trong $\omega_1$, cả hai đều thuộc $M[G]$. Ta tìm một $\delta \in C$ với $A \cap \delta = A_\delta$.

Cho $\dot{A}$ và $\dot{C}$ là các tên của hai tập này, và cho $p \in G$ cưỡng bức rằng $\dot{A} \subseteq \check{\omega}_1$ và $\dot{C}$ là một tập club trong $\check{\omega}_1$. Cho $r \le p$. Ta dựng một điều kiện dưới $r$.

*Hai bước nhỏ.* Ta làm việc trong $M$. Cho $q \le p$ và $\beta < \omega_1$.

- Có $q' \le q$ và $a \in M$ với $q' \Vdash \dot{A} \cap \check{\beta} = \check{a}$. Cho $H$ là một bộ lọc generic với $q \in H$. Tập $\dot{A}_H \cap \beta$ là một tập con của một số thứ tự đếm được. Vậy một song ánh thuộc $M$ biến nó thành một hàm từ $\omega$ hoặc từ một số tự nhiên đến $2$, và theo phần 1 của định lý, tập này thuộc $M$. Vậy có một điều kiện $q' \in H$ cưỡng bức $\dot{A} \cap \check{\beta} = \check{a}$ với một $a \in M$ nào đó, và ta có thể lấy $q'$ dưới $q$.
- Có $q' \le q$ và $\gamma$ với $\beta < \gamma < \omega_1$ và $q' \Vdash \check{\gamma} \in \dot{C}$. Điều này đúng vì $p$ cưỡng bức rằng $\dot{C}$ không bị chặn.

*Dãy điều kiện.* Đặt $p_0 = r$, và chọn $\delta_0 < \omega_1$ sao cho $\operatorname{dom}(r) \subseteq \delta_0$. Nếu $p_n$ và $\delta_n$ đã cho, thì dùng hai bước trên. Ta được $p_{n + 1} \le p_n$, một tập $a_n$ và một số thứ tự $\gamma_n > \delta_n$ với
$$ p_{n + 1} \Vdash \dot{A} \cap \check{\delta}_n = \check{a}_n \wedge \check{\gamma}_n \in \dot{C} . $$
Chọn $\delta_{n + 1} < \omega_1$ lớn hơn $\gamma_n$ và lớn hơn mọi phần tử của $\operatorname{dom}(p_{n + 1})$. Nhờ tiên đề chọn trong $M$, ta có thể chọn sao cho cả dãy thuộc $M$.

Đặt $q = \bigcup_n p_n$, đặt $\delta = \sup_n \delta_n = \sup_n \gamma_n$, và đặt $a = \bigcup_n a_n$. Theo @lem:cnch-union-condition, $q$ là một điều kiện dưới mọi $p_n$. Điều kiện $q$ cưỡng bức $\dot{A} \cap \check{\delta} = \check{a}$. Nó cưỡng bức rằng $\dot{C}$ không bị chặn trong $\check{\delta}$, nên $q \Vdash \check{\delta} \in \dot{C}$. Ngoài ra $\operatorname{dom}(q) \subseteq \delta$, nên $q$ không quyết định gì tại các vị trí $\delta + \xi$ với $\xi < \delta$. Tại các vị trí này ta viết $a$: đặt
$$ q^* = q \cup \{(\delta + \xi, 1) : \xi \in a\} \cup \{(\delta + \xi, 0) : \xi \in \delta \setminus a\} . $$
Đây là một điều kiện, vì $\delta$ đếm được. Nếu $q^* \in G$, thì $A_\delta = a = A \cap \delta$ và $\delta \in C$.

Ta đã chỉ ra rằng dưới mỗi $r \le p$ có một $q^*$ như vậy. Vậy tập các điều kiện này trù mật dưới $p$. Tập này thuộc $M$ theo @thm:fnam-definability, và $G$ gặp nó theo @prop:fpos-dense-below. Vậy $\{\alpha < \omega_1 : A \cap \alpha = A_\alpha\}$ gặp mỗi tập club $C$ của $M[G]$, và nó là một tập dừng trong $M[G]$. Điều này đúng với mỗi $A \subseteq \omega_1$ thuộc $M[G]$, nên $(A_\alpha)$ là một dãy kim cương.
:::

::: solution exr:cnch-no-list
1. Cho $E \subseteq \omega$ là một tập hữu hạn. Lấy hai số khác nhau $n, n' \notin E$, và cho $\pi$ đổi chỗ chúng. Khi đó $\pi \in \operatorname{fix}(E)$. Tên $\pi \dot{\ell}$ có mục $(\operatorname{op}(\check{n}, \dot{a}_{n'}), \mathbb{1})$. Tên $\dot{\ell}$ chỉ có một mục với thành phần thứ nhất $\check{n}$, và đó là $(\operatorname{op}(\check{n}, \dot{a}_n), \mathbb{1})$. Vậy $\pi \dot{\ell} \ne \dot{\ell}$, và $E$ không là một giá.

   Lập luận này chỉ ra rằng *một tên* của danh sách không thuộc $\mathrm{HS}$. Danh sách này có nhiều tên khác, và một trong số đó có thể đối xứng. Chứng minh của @thm:cnch-no-choice loại trừ tất cả các tên đó cùng một lúc.
2. Ta có $A \in N$ theo @lem:cnch-hs. Giả sử $f: \omega \to A$ thuộc $N$ và có tập giá trị vô hạn. Trong $N$, ta định nghĩa $h(k)$ là giá trị $f(m)$ với $m$ nhỏ nhất sao cho $f(m) \notin \{h(0), \dots, h(k - 1)\}$. Khi đó $h$ là một đơn ánh từ $\omega$ vào $A$, và nó thuộc $N$, vì $N$ là một mô hình của ZF. Điều này mâu thuẫn với @thm:cnch-no-choice.
3. Giả sử một dãy như vậy thuộc $N$. Có thể so sánh hai tập con khác nhau $a, b$ của $\omega$: đặt $a < b$ nếu số nhỏ nhất mà tại đó chúng khác nhau thuộc $b$. Đây là một thứ tự tuyến tính của $\mathcal{P}(\omega)$ được định nghĩa mà không cần tiên đề chọn. Vậy $N$ có thể viết các phần tử của tập hữu hạn $F_0$ theo thứ tự tăng, rồi các phần tử của $F_1$, và cứ thế tiếp tục. Kết quả là một hàm từ một tập con của $\omega$ lên $A$. Vì $A$ vô hạn, ta được một hàm từ $\omega$ có tập giá trị vô hạn trong $A$. Điều này mâu thuẫn với phần 2.
:::

::: hint exr:cnch-continuity
Gửi $a \subseteq \omega$ đến số $\sum_{n \in a} 2 \cdot 3^{-n-1}$. Ảnh của $A$ là một tập vô hạn bị chặn các số thực mà không có dãy nào gồm các số đôi một khác nhau trong tập đó.
:::

::: solution exr:cnch-continuity
Ta làm việc trong $N$. Với $a \subseteq \omega$, đặt $r(a) = \sum_{n \in a} 2 \cdot 3^{-n-1}$. Đây là một điểm của $[0, 1]$, và hàm $r$ là đơn ánh: nếu $n$ là số nhỏ nhất mà tại đó $a$ và $a'$ khác nhau, thì $r(a)$ và $r(a')$ khác nhau ít nhất là $2 \cdot 3^{-n-1} - \sum_{k > n} 2 \cdot 3^{-k-1} = 3^{-n-1}$. Vậy $B = r[A]$ là một tập con vô hạn của $[0, 1]$, và không có đơn ánh nào từ $\omega$ vào $B$.

*Một điểm tụ.* Đặt $J_0 = [0, 1]$. Nếu $J_n$ là một đoạn đóng chứa vô hạn điểm của $B$, thì cắt nó thành hai nửa. Ít nhất một trong hai nửa chứa vô hạn điểm của $B$. Cho $J_{n + 1}$ là nửa bên trái nếu nửa này chứa vô hạn điểm của $B$, và là nửa bên phải trong trường hợp còn lại. Cách làm này không cần tiên đề chọn. Cho $b$ là điểm chung của mọi $J_n$. Khi đó mỗi khoảng mở quanh $b$ nhận một $J_n$ nào đó làm tập con, nên nó chứa vô hạn điểm của $B$.

*Hàm số.* Đặt $B' = B \setminus \{b\}$. Đặt $f(x) = 1$ với $x \in B'$ và $f(x) = 0$ với mọi $x$ khác. Khi đó $f(b) = 0$, và trong mỗi lân cận của $b$ có một $x$ với $f(x) = 1$. Vậy $f$ không liên tục tại $b$.

*Các dãy.* Cho $x_n \to b$. Giả sử $x_n \in B'$ với vô hạn $n$. Các $x_n$ này tạo thành một dãy trong $B'$ với giới hạn $b \notin B'$. Nếu dãy này chỉ có hữu hạn giá trị, thì một giá trị sẽ xuất hiện vô hạn lần, và giá trị này sẽ là giới hạn. Vậy dãy có vô hạn giá trị. Sau khi bỏ đi các phần tử lặp lại, nó là một đơn ánh từ $\omega$ vào $B$, mà một đơn ánh như vậy không tồn tại. Vậy $x_n \notin B'$ với hầu hết mọi $n$, và $f(x_n) \to 0 = f(b)$.

*Chỗ dùng tiên đề chọn.* Chứng minh thường gặp bắt đầu từ một hàm không liên tục tại $b$. Vậy với một $\varepsilon > 0$ nào đó và với mỗi $n$, tập các điểm $x$ với $|x - b| < 1 / (n + 1)$ và $|f(x) - f(b)| \ge \varepsilon$ khác rỗng. Sau đó chứng minh *chọn* một $x_n$ từ mỗi tập này. Đây là tiên đề chọn đếm được cho các tập số thực. Trong $N$, hàm của ta cho thấy rằng tiên đề này sai.
:::

::: hint exr:cnch-one-real
Một tên đẹp cho $x$ dùng bao nhiêu hàng?
:::

::: solution exr:cnch-one-real
Đặt $\mathbb{P} = \operatorname{Fn}(\kappa \times \omega, 2)$, và cho $\nu = \bigcup_n \{\check{n}\} \times C_n$ là một tên đẹp với $\nu_G = x$ (@prop:fnam-nice-names). Ta làm việc trong $M$. Mỗi $C_n$ là một phản xích, nên nó đếm được. Mỗi điều kiện là hữu hạn. Vậy chỉ có đếm được hàng xuất hiện trong các điều kiện của $\bigcup_n C_n$. Cho $S \subseteq \kappa$ là một tập đếm được vô hạn thuộc $M$ chứa tất cả các hàng này.

*Phần của $G$ trong $S$.* Đặt $\mathbb{P}_S = \operatorname{Fn}(S \times \omega, 2)$ và $G_S = G \cap \mathbb{P}_S$. Đây là một bộ lọc trên $\mathbb{P}_S$, vì hợp của hai thành viên là hữu hạn và nằm trong $\bigcup G$. Bộ lọc này generic trên $M$: cho $D \in M$ trù mật trong $\mathbb{P}_S$, và cho $D'$ là tập các $p \in \mathbb{P}$ có phần trong $S \times \omega$ thuộc $D$. Khi đó $D' \in M$. Với $p \in \mathbb{P}$, lấy $q \in D$ dưới phần của $p$ trong $S \times \omega$. Khi đó $p \cup q$ là một hàm, và nó thuộc $D'$. Vậy $D'$ trù mật, và có một $p \in G \cap D'$. Phần của $p$ trong $S \times \omega$ yếu hơn $p$, nên phần này thuộc $G$, và nó thuộc $G_S \cap D$.

*Số thực.* Ta có $n \in x$ khi và chỉ khi $C_n \cap G \ne \emptyset$, và điều này tương đương với $C_n \cap G_S \ne \emptyset$, vì $C_n \subseteq \mathbb{P}_S$. Vậy $x \in M[G_S]$.

*Một số thực Cohen.* Cho $e: \omega \to S \times \omega$ là một song ánh thuộc $M$. Song ánh này cho một đẳng cấu giữa $\operatorname{Fn}(\omega, 2)$ và $\mathbb{P}_S$ trong $M$. Vậy $c = (\bigcup G_S) \circ e$ là một số thực Cohen trên $M$, và $M[c] = M[G_S]$. Do đó $x \in M[c]$.
:::

::: solution exr:cnch-aleph-omega-one
1. Ta làm việc trong $M$. Cho $f: \omega \to \kappa$. Với mỗi $n$, lấy $\alpha_n < \omega_1$ nhỏ nhất với $f(n) < \omega_{\alpha_n}$. Cận trên nhỏ nhất của đếm được số thứ tự đếm được là đếm được. Vậy cận trên này là một $\alpha < \omega_1$ nào đó, và $f$ là một hàm từ $\omega$ vào $\omega_\alpha$. Vậy mỗi hàm từ $\omega$ vào $\kappa$ thuộc một trong $\aleph_1$ tập gồm mọi hàm $\omega \to \omega_\alpha$ với $\alpha < \omega_1$. Theo GCH, mỗi tập này có nhiều nhất là $\aleph_\alpha^{\aleph_\alpha} = 2^{\aleph_\alpha} = \aleph_{\alpha + 1} < \kappa$ phần tử. Theo chặn trên cho hợp (@thm:crd-union-bound), $\kappa^{\aleph_0} \le \aleph_1 \cdot \kappa = \kappa$.
2. Theo @thm:cnch-continuum, $2^{\aleph_0} = \kappa$ trong $M[G]$, với $G$ generic trên $\operatorname{Fn}(\kappa \times \omega, 2)$ đối với $M$. Các bản số và $\omega_1$ là như nhau trong hai mô hình, nên $\kappa = \omega_{\omega_1}$ trong $M[G]$. Bây giờ ta đi từ các mô hình đến tính phi mâu thuẫn như trong chứng minh của @cor:cnch-values: theo @thm:gchl-consistency, ZFC cùng với GCH phi mâu thuẫn, và ta dùng @thm:fnam-consistency ở dạng cho lý thuyết cơ sở này. Bản số $\aleph_{\omega_1}$ là kỳ dị, vì độ đồng cuối của nó là $\omega_1$.
3. *Chặn dưới.* Trong $M[G]$ ta có $2^{\aleph_1} \ge 2^{\aleph_0} = \aleph_{\omega_1}$. Theo @cor:cof-cof-power, $\operatorname{cf} 2^{\aleph_1} > \aleph_1$, còn $\operatorname{cf} \aleph_{\omega_1} = \omega_1$. Vậy $2^{\aleph_1} \ne \aleph_{\omega_1}$, và $2^{\aleph_1} \ge \aleph_{\omega_1 + 1}$.

   *Chặn trên.* Ta đếm trong $M$ các tên đẹp cho các tập con của $\omega_1$. Có nhiều nhất là $\kappa^{\aleph_0} = \kappa$ phản xích, và do đó có nhiều nhất là $\kappa^{\aleph_1} \le \kappa^\kappa = 2^\kappa$ tên đẹp. Theo GCH, số này là $\kappa^+ = \aleph_{\omega_1 + 1}$.
:::

::: hint exr:cnch-linear-order
Với phần 2, cho $p$ cưỡng bức rằng hai tên bằng nhau, và chỉ dùng các hàng thuộc $E_1 \cup E_2$. Giả sử $\pi, \pi' \in \operatorname{fix}(E_1 \cap E_2)$ và $\pi(p), \pi'(p) \in G$. Chỉ ra rằng $\pi \sigma_1$ và $\pi' \sigma_1$ có cùng giá trị: di chuyển $E_2 \setminus E_1$ đến các hàng chưa dùng. Với phần 3, đánh số các quỹ đạo của các cặp $(\sigma, t)$, trong đó $t$ là một dãy hữu hạn các số có tập giá trị là một giá của $\sigma$.
:::

::: solution exr:cnch-linear-order
1. Giả sử $p \restriction E$ không cưỡng bức $\varphi(\bar{\tau})$. Khi đó có một $q \le p \restriction E$ với $q \Vdash_N \neg \varphi(\bar{\tau})$, theo phần 1 của @lem:cnch-truth-n cho $\neg \varphi$. Cho $F$ là tập hữu hạn gồm các hàng nằm ngoài $E$ và xuất hiện trong $p$. Chọn các số nằm ngoài $E \cup F$, nhiều bằng số phần tử của $F$, sao cho các hàng của chúng trống trong $q$. Cho $\pi \in \operatorname{fix}(E)$ đổi chỗ $F$ với tập các số này. Theo phần 3 của bổ đề, $\pi(p) \Vdash_N \varphi(\bar{\tau})$. Các điều kiện $\pi(p)$ và $q$ tương thích: ở các hàng thuộc $E$, điều kiện $\pi(p)$ là $p \restriction E \subseteq q$, và ở các hàng khác của $\pi(p)$, điều kiện $q$ trống. Một mở rộng chung cưỡng bức cả $\varphi(\bar{\tau})$ và $\neg \varphi(\bar{\tau})$, và điều này là không thể.
2. Cho $\sigma_1, \sigma_2 \in \mathrm{HS}$ có các giá $E_1$ và $E_2$, và giả sử cả hai có giá trị $x$. Đặt $E = E_1 \cap E_2$, $F_1 = E_1 \setminus E$ và $F_2 = E_2 \setminus E$. Có một $p \in G$ cưỡng bức $\sigma_1 = \sigma_2$. Theo phần 1, ta có thể giả sử rằng chỉ các hàng thuộc $E_1 \cup E_2$ xuất hiện trong $p$.

   *Khẳng định.* Nếu $\pi, \pi' \in \operatorname{fix}(E)$ và $\pi(p), \pi'(p) \in G$, thì $(\pi \sigma_1)_G = (\pi' \sigma_1)_G$. Để chứng minh khẳng định này, ta tìm một đơn ánh $h$ từ $F_2$ vào $\omega \setminus (E \cup \pi[F_1] \cup \pi'[F_1])$ sao cho hàng $n$ của $p$ là một phần của hàng $h(n)$ của $g$, với mỗi $n \in F_2$. Một $h$ như vậy tồn tại, vì tập các điều kiện có hình mẫu này ở một số hàng nằm ngoài tập hữu hạn đã cho là trù mật. Cho $\rho \in \mathcal{G}$ là ánh xạ đồng nhất trên $E$, bằng $\pi$ trên $F_1$ và bằng $h$ trên $F_2$. Cho $\eta \in \mathcal{G}$ là ánh xạ đồng nhất trên $E$, bằng $\pi'$ trên $F_1$ và bằng $h$ trên $F_2$. Một đơn ánh trên một tập hữu hạn mở rộng được thành một phần tử của $\mathcal{G}$, nên $\rho$ và $\eta$ tồn tại. Bây giờ ta có $\rho(p) \in G$: ở các hàng thuộc $E$ và thuộc $\pi[F_1]$, nó bằng $\pi(p)$, và các hàng $h(n)$ đã được chọn theo cách này. Theo cùng cách đó, $\eta(p) \in G$.

   Theo phần 3 của @lem:cnch-truth-n, $\rho(p) \Vdash_N \rho \sigma_1 = \rho \sigma_2$ và $\eta(p) \Vdash_N \eta \sigma_1 = \eta \sigma_2$. Các hoán vị $\pi$ và $\rho$ trùng nhau trên $E_1$. Vậy $\rho^{-1} \pi \in \operatorname{fix}(E_1)$, và $\pi \sigma_1 = \rho \sigma_1$. Theo cùng cách đó, $\pi' \sigma_1 = \eta \sigma_1$, và $\rho \sigma_2 = \eta \sigma_2$, vì $\rho$ và $\eta$ trùng nhau trên $E_2$. Kết hợp lại, ta có
   $$ (\pi \sigma_1)_G = (\rho \sigma_1)_G = (\rho \sigma_2)_G = (\eta \sigma_2)_G = (\eta \sigma_1)_G = (\pi' \sigma_1)_G . $$
   Khẳng định đã được chứng minh. Với $\pi'$ là ánh xạ đồng nhất, ta thấy rằng $(\pi \sigma_1)_G = x$ với mỗi $\pi \in \operatorname{fix}(E)$ có $\pi(p) \in G$.

   *Tên cần tìm.* Cho $\mu$ là tập mọi cặp $(\theta, r)$ có tính chất sau: có $\pi \in \operatorname{fix}(E)$ và $t \in \mathbb{P}$ sao cho $(\theta, t) \in \pi \sigma_1$, $r \le t$ và $r \le \pi(p)$. Đây là một tên trong $M$, và miền xác định của nó nằm trong $\mathrm{HS}$. Nếu $\rho \in \operatorname{fix}(E)$, thì $\rho \mu = \mu$, vì khi $\pi$ thuộc $\operatorname{fix}(E)$ thì $\rho \pi$ cũng thuộc $\operatorname{fix}(E)$. Vậy $E$ là một giá của $\mu$, và $\mu \in \mathrm{HS}$. Giá trị $\mu_G$ là hợp của các tập $(\pi \sigma_1)_G$ với các $\pi \in \operatorname{fix}(E)$ có $\pi(p) \in G$. Tất cả các tập này đều là $x$, và $\pi$ có thể là ánh xạ đồng nhất. Vậy $\mu_G = x$.

   *Giá nhỏ nhất.* Cho $e(x)$ là một giá của một tên của $x$ có số phần tử nhỏ nhất có thể. Nếu $E'$ là giá của một tên của $x$, thì $e(x) \cap E'$ cũng vậy. Tập này không có ít phần tử hơn $e(x)$. Vậy $e(x) \subseteq E'$.
3. Cho $X = \tau_G$ với $\tau \in \mathrm{HS}$. Theo tiên đề thay thế trong $M$, có một tập $S_0 \in M$ các tên thuộc $\mathrm{HS}$ với tính chất sau. Cho $\sigma \in \operatorname{dom}(\tau)$ và $p \in \mathbb{P}$, và cho $E \subseteq \omega$ là một tập hữu hạn. Nếu $p \Vdash_N \sigma = \mu$ với một $\mu \in \mathrm{HS}$ nào đó có giá $E$, thì điều này đúng với một $\mu \in S_0$ nào đó có giá $E$. Đặt $S = \{\pi \mu : \pi \in \mathcal{G},\ \mu \in S_0\}$. Khi đó với mỗi $x \in X$ và mỗi giá $E$ của một tên của $x$, tập $x$ cũng có một tên thuộc $S$ có giá $E$, theo phần 1 của @lem:cnch-truth-n.

   Cho $Q \in M$ là tập các cặp $(\sigma, t)$ sao cho $\sigma \in S$ và $t$ là một dãy hữu hạn các số khác nhau có tập giá trị là một giá của $\sigma$. Nhóm $\mathcal{G}$ tác động lên $Q$ bằng $\pi(\sigma, t) = (\pi \sigma, \pi \circ t)$, theo phần 1 của @lem:cnch-hs. Trong $M$, ta đánh số các quỹ đạo bằng các số thứ tự $\xi$ nhỏ hơn một $\alpha$ nào đó. Cho $O_\xi$ là quỹ đạo có số $\xi$.

   *Một quỹ đạo là một hàm của $t$.* Cho $(\sigma, t)$ và $(\sigma', t)$ thuộc cùng một quỹ đạo. Khi đó $\sigma' = \pi \sigma$ và $\pi \circ t = t$ với một $\pi$ nào đó. Vậy $\pi$ giữ nguyên mỗi phần tử của tập giá trị của $t$, mà tập này là một giá của $\sigma$, nên $\sigma' = \sigma$.

   Với $t$ có độ dài $k$, đặt $a_t = (a_{t(0)}, \dots, a_{t(k - 1)})$, và đặt $\dot{a}_t = \{(\operatorname{op}(\check{\imath}, \dot{a}_{t(i)}), \mathbb{1}) : i < k\}$. Đây là một tên của $a_t$ thuộc $\mathrm{HS}$, và $\pi \dot{a}_t = \dot{a}_{\pi \circ t}$. Đặt
   $$ \dot{K} = \{(\operatorname{op}(\operatorname{op}(\dot{a}_t, \check{\xi}), \sigma), \mathbb{1}) : \xi < \alpha,\ (\sigma, t) \in O_\xi\} . $$
   Mỗi $\pi \in \mathcal{G}$ ánh xạ $\dot{K}$ lên chính nó, vì $\pi$ ánh xạ mỗi quỹ đạo lên chính quỹ đạo đó. Vậy $\dot{K} \in \mathrm{HS}$. Đặt $K = \dot{K}_G \in N$. Khi đó $K(a_t, \xi) = \sigma_G$ với $(\sigma, t) \in O_\xi$. Đây là một hàm: các hàng đôi một khác nhau, nên $a_t$ xác định $t$, và $t$ cùng với $\xi$ xác định $\sigma$. Nếu $E$ là một giá của một tên của $x \in X$, thì lấy $\sigma \in S$ có giá này và có giá trị $x$, và cho $t$ là một danh sách của $E$. Cặp $(\sigma, t)$ thuộc một quỹ đạo $O_\xi$ nào đó, và $K(a_t, \xi) = x$.
4. Ta làm việc trong $N$. Với $x \in X$, xét các cặp $(s, \xi)$ với $K(s, \xi) = x$. Tập các số hạng của $s$ là $\{a_n : n \in E\}$ với một giá $E$ của một tên của $x$. Theo phần 2, trong các tập hữu hạn này có một tập nhỏ nhất, là $u(x) = \{a_n : n \in e(x)\}$, và theo phần 3 tập này xuất hiện. Cho $\xi(x)$ là $\xi$ nhỏ nhất sao cho $K(s, \xi) = x$ với một danh sách $s$ nào đó của $u(x)$. Tập $u(x)$ chỉ có hữu hạn danh sách không lặp lại. Tập $A$ có thứ tự tuyến tính lấy từ lời giải của @exr:cnch-no-list. Vậy các danh sách của tập hữu hạn $u(x)$ có một thứ tự từ điển. Cho $s(x)$ là danh sách đầu tiên $s$ với $K(s, \xi(x)) = x$.

   Hàm $x \mapsto (s(x), \xi(x))$ được định nghĩa trong $N$ từ $K$ và $X$, nên nó thuộc $N$. Hàm này là đơn ánh, vì $x = K(s(x), \xi(x))$.

   Tập $A^{< \omega} \times \alpha$ có một thứ tự tuyến tính: trước hết so sánh các số thứ tự, rồi so sánh độ dài của các dãy, rồi so sánh các dãy theo số hạng đầu tiên mà tại đó chúng khác nhau. Vậy $X$ có một thứ tự tuyến tính trong $N$.
5. Một thứ tự tuyến tính yếu hơn một thứ tự tốt. Tập $A$ có một thứ tự tuyến tính vì nó là một tập số thực, và nó không có thứ tự tốt nào trong $N$. Các phần tử nhỏ nhất mà ta đã dùng tồn tại, vì chúng được lấy trong các tập hữu hạn và trong các tập số thứ tự. Để chọn một phần tử của một tập con khác rỗng tùy ý của $A$, một thứ tự tuyến tính không cho quy tắc nào.
:::

::: solution exr:cnch-largest
1. Hàm `Largest` cho các số phần tử sau.

   | số điểm | 3 | 4 | 5 | 6 | 7 |
   |---|---:|---:|---:|---:|---:|
   | các cặp | 3 | 4 | 5 | 6 | 6 |
   | các bộ ba | | 4 | 6 | 10 | |

   Với $3$ điểm và với $6$ điểm, các họ lớn nhất gồm các cặp là một tam giác và hai tam giác. Trên một số điểm bất kỳ, không thể có nhiều hơn $6$ cặp, theo phần đầu của @sec:cnch-delta-system.
2. Một họ trên ít điểm có ít tập hơn để chọn. Họ gồm $20$ bộ ba cần hai bản sao trên các điểm khác nhau: với chỉ $6$ điểm, không có chỗ cho bản sao thứ hai. Mười bộ ba trong @eq:cnch-ten đạt giá trị $10$ cho $6$ điểm.

   Để kiểm tra, ta gọi `Delta(Twenty(), 3)`. Hàm này cho câu trả lời “không có”. Có $\binom{12}{3} = 220$ bộ ba điểm, và $200$ bộ trong số đó không thuộc họ. Với mỗi bộ này, `Delta` tìm được ba thành viên trong họ có thêm bộ ba mới. Ta cũng có thể thấy điều này bằng tay. Bộ ba mới có ba điểm nằm trong hai bản sao, nên có hai điểm thuộc cùng một bản sao. Mỗi cặp điểm trong một bản sao nằm trong đúng hai thành viên. Hai thành viên này và bộ ba mới tạo thành một hệ Δ, và lõi của hệ này là cặp điểm đó.

   Vậy không thể thêm bộ ba nào. Nhưng lập luận này không chứng tỏ rằng $20$ là số lớn nhất: một họ không thể mở rộng không nhất thiết là một họ lớn nhất. Chặn này là định lý của Abbott và Gardner.
:::

::: solution exr:cnch-lean
```lean
import Mathlib.Data.Finset.Card

example (F : Finset (Finset ℕ)) (h2 : ∀ A ∈ F, A.card = 2) (h7 : 7 ≤ F.card) :
    ∃ A ∈ F, ∃ B ∈ F, ∃ C ∈ F, A ≠ B ∧ A ≠ C ∧ B ≠ C ∧
      A ∩ B = A ∩ C ∧ A ∩ B = B ∩ C := by
  by_cases h : ∃ x, 2 < (F.filter (x ∈ ·)).card
  · -- three pairs with a common point
    obtain ⟨x, hx⟩ := h
    have key : ∀ A ∈ F, ∀ B ∈ F, x ∈ A → x ∈ B → A ≠ B → A ∩ B = {x} := by
      intro A hA B hB hxA hxB hne
      refine (Finset.eq_of_subset_of_card_le (by simp [hxA, hxB]) ?_).symm
      by_contra hc
      rw [Finset.card_singleton, not_le] at hc
      have hAB := Finset.eq_of_subset_of_card_le
        (Finset.inter_subset_left (s₁ := A) (s₂ := B)) (by rw [h2 A hA]; omega)
      have hBA := Finset.eq_of_subset_of_card_le
        (Finset.inter_subset_right (s₁ := A) (s₂ := B)) (by rw [h2 B hB]; omega)
      exact hne (hAB.symm.trans hBA)
    obtain ⟨A, B, C, hA, hB, hC, hAB, hAC, hBC⟩ := Finset.two_lt_card_iff.mp hx
    rw [Finset.mem_filter] at hA hB hC
    have e1 := key A hA.1 B hB.1 hA.2 hB.2 hAB
    have e2 := key A hA.1 C hC.1 hA.2 hC.2 hAC
    have e3 := key B hB.1 C hC.1 hB.2 hC.2 hBC
    exact ⟨A, hA.1, B, hB.1, C, hC.1, hAB, hAC, hBC, e1.trans e2.symm, e1.trans e3.symm⟩
  · -- each pair meets at most three pairs, with itself
    simp only [not_exists, not_lt] at h
    have meet : ∀ A ∈ F, (F.filter (fun B => ¬ Disjoint A B)).card ≤ 3 := by
      intro A hA
      obtain ⟨a, b, -, hab⟩ := Finset.card_eq_two.mp (h2 A hA)
      have ha : a ∈ A := by simp [hab]
      have hb : b ∈ A := by simp [hab]
      have hsub : F.filter (fun B => ¬ Disjoint A B) ⊆
          F.filter (a ∈ ·) ∪ F.filter (b ∈ ·) := by
        intro B hB
        simp only [hab, Finset.mem_filter, Finset.mem_union, Finset.disjoint_insert_left,
          Finset.disjoint_singleton_left] at hB ⊢
        tauto
      have hboth : 0 < (F.filter (a ∈ ·) ∩ F.filter (b ∈ ·)).card :=
        Finset.card_pos.mpr ⟨A, by simp [hA, ha, hb]⟩
      have := Finset.card_le_card hsub
      have := Finset.card_union_add_card_inter (F.filter (a ∈ ·)) (F.filter (b ∈ ·))
      have := h a
      have := h b
      omega
    have ne : ∀ A ∈ F, ∀ B, Disjoint A B → A ≠ B := by
      rintro A hA B hAB rfl
      have := h2 A hA
      simp_all
    obtain ⟨A, hA⟩ := Finset.card_pos.mp (show 0 < F.card by omega)
    obtain ⟨B, hB, hB'⟩ := Finset.exists_mem_notMem_of_card_lt_card
      ((meet A hA).trans_lt (show 3 < F.card by omega))
    have hAB : Disjoint A B := by simpa [hB] using hB'
    obtain ⟨C, hC, hC'⟩ := Finset.exists_mem_notMem_of_card_lt_card
      (((Finset.card_union_le _ _).trans (Nat.add_le_add (meet A hA) (meet B hB))).trans_lt
        (show 3 + 3 < F.card by omega))
    have hABC : Disjoint A C ∧ Disjoint B C := by simpa [hC] using hC'
    refine ⟨A, hA, B, hB, C, hC, ne A hA B hAB, ne A hA C hABC.1, ne B hB C hABC.2, ?_, ?_⟩
    · rw [Finset.disjoint_iff_inter_eq_empty.mp hAB, Finset.disjoint_iff_inter_eq_empty.mp hABC.1]
    · rw [Finset.disjoint_iff_inter_eq_empty.mp hAB, Finset.disjoint_iff_inter_eq_empty.mp hABC.2]
```

Chứng minh có hai trường hợp như trong bài. Nếu có một điểm $x$ thuộc nhiều hơn hai thành viên, hãy lấy ba thành viên trong số đó. Theo `key`, hai thành viên bất kỳ trong số đó có giao là $\{x\}$: nếu giao có hai phần tử, thì nó sẽ bằng cả hai tập. Nếu mỗi điểm thuộc nhiều nhất là hai thành viên, thì `meet` chỉ ra rằng nhiều nhất là ba thành viên của `F` gặp một thành viên `A`, kể cả chính `A`. Với $A = \{a, b\}$, các thành viên này chứa $a$ hoặc $b$, và `A` được đếm trong cả hai danh sách. Vậy $2 + 2 - 1 = 3$. Có một `B` nằm ngoài danh sách này, vì $3 < 7$. Có một `C` nằm ngoài các danh sách của `A` và `B`, vì $3 + 3 < 7$. Ba tập này đôi một rời nhau, và mọi giao đều rỗng.
:::
