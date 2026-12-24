---
title: "Phép dán ống"
source: content/G9-differential-topology/10-exotic-spheres/05-exot-plumbing.md
source_hash: "8d87e8a9"
translator: agent
reviewed_by: ""
---

Các phân thớ của Milnor có $H^4(W) = \mathbb{Z}$, nên ký số của $W$ chỉ là $\pm 1$. Chứng minh đã cần lớp $p_1$ để đạt đến một số khác $0$ modulo $7$. Trong mục này, ta xây một đa tạp $W$ có $p_1 = 0$ và ký số $8$. Khi đó phương trình nói rằng $45 \cdot 8 = 360 = 7p_2$, mà $7$ không chia hết $360$.

Muốn vậy, ta tìm một dạng unimodular có ký số $8$ và có các số chẵn trên đường chéo. Hạng của nó ít nhất là $8$. Ta biết một dạng như thế có hạng $8$: đó là ma trận $E_8$ của @ex:hndl-e8. Ở đó một sơ đồ gồm tám nút cho một 4-đa tạp có dạng này. Ở đây ta làm như vậy với các mặt cầu 4 chiều.

## Hai phân thớ và một hình vuông

Cho $E_1$ và $E_2$ là các phân thớ đĩa của hai phân thớ vectơ có định hướng có hạng $m$ trên $S^m$, $m \geq 2$. Thớ là $D^m$. Hãy chọn một đĩa trong mỗi đáy, và chọn trên đĩa đó các tọa độ bảo toàn các định hướng của đáy và của thớ, và bảo toàn độ dài trong thớ. Vậy $E_i$ chứa một hình vuông $D^m \times D^m$ gồm các điểm $(x, y)$, trong đó $x$ nằm trong đáy và $y$ nằm trong thớ.

::: definition def:exot-plumbing (Phép dán ống) {lean="none: Mathlib không có phép dán các đa tạp có biên"}
**Phép dán ống** của $E_1$ và $E_2$ cho không gian $E_1 \cup E_2$, trong đó hai hình vuông được đồng nhất với nhau bằng
$$ (x, y) \in E_1 \quad \sim \quad (y, x) \in E_2 . $$ {#eq:exot-plumbing}
Với một cây có một phân thớ đĩa trên $S^m$ tại mỗi đỉnh, ta làm điều này cho mỗi cạnh. Các đĩa trong cùng một đáy ứng với các cạnh khác nhau thì rời nhau.
:::

Vậy các hướng đáy của phân thớ này là các hướng thớ của phân thớ kia, như trong @fig:exot-plumbing. Hai lát cắt không cắt nhau tại một điểm, là tâm của hình vuông, và chúng cắt nhau một cách hoành.

::: figure fig:exot-plumbing {fig=g9-exot-plumbing width=1.0}
Phép dán ống trong số chiều thấp nhất, với các đoạn thẳng thay cho các $m$-đĩa. (a) Hai phân thớ đĩa, mỗi phân thớ có một hình vuông trên một đĩa trong đáy của nó. (b) Các hình vuông được đồng nhất với nhau sau khi đổi chỗ hai nhân tử. Các lát cắt không $S_1$ và $S_2$ gặp nhau tại một điểm. (c) Phần của phân thớ thứ hai ở ngoài hình vuông là một quai trên phân thớ thứ nhất. Mặt cầu dán của nó là biên của một thớ.
:::

*Cấu trúc trơn.* Không gian này có một góc ở chỗ các biên gặp nhau. Ta không cần một phép làm trơn mới, vì phân thớ thứ hai là một quai. Đáy của nó là $S^m = D_- \cup D_+$, trong đó $D_-$ là đĩa của hình vuông. Khi đó $E_2$ gồm $D_- \times D^m$ và $D_+ \times D^m$, được dán bằng $(s, z) \sim (s, c(s)z)$ với $s \in S^{m-1}$, trong đó $c \colon S^{m-1} \to SO(m)$ là một ánh xạ. Phần thứ nhất là hình vuông, và nó đã nằm trong $E_1$. Vậy
$$ E_1 \cup E_2 = E_1 \cup_\varphi (D_+ \times D^m) , \qquad \varphi(s, c(s)z) = (x, y) = (z, s) . $$ {#eq:exot-plumbing-handle}
Ảnh của $\varphi$ là $D^m \times S^{m-1}$, một phần của biên của $E_1$. Vậy kết quả của phép dán ống là $E_1$ cùng với một $m$-quai, và @lem:hndl-side cho cấu trúc trơn. Ta lấy vành cổ trong $E_1$ dọc theo các tia của các thớ của nó, và vành cổ trong quai dọc theo các tia của $D_+$. Lát cắt không của $E_2$ gồm thớ của $E_1$ trên tâm của đĩa và lõi của quai. Với các vành cổ này, nó là một mặt cầu trơn trong đa tạp thu được, và phân thớ pháp của nó là $E_2$ bỏ đi biên. Mặt cầu dán là biên của thớ trên tâm của đĩa.

*Định hướng.* Cho $m$ là số chẵn. Ánh xạ $(x, y) \mapsto (y, x)$ của $\mathbb{R}^m \times \mathbb{R}^m$ đổi chỗ $m$ cặp tọa độ, nên định thức của nó là $(-1)^m = 1$. Vậy nếu $E_1$ và $E_2$ được định hướng theo đáy rồi đến thớ thì đa tạp thu được có một định hướng phù hợp với cả hai.

*Các cây.* Hãy xếp thứ tự các đỉnh của một cây sao cho mỗi đỉnh mới được nối với đúng một đỉnh đứng trước. Phân thớ đầu tiên là $D_- \times D^m$ cùng với một $m$-quai. Mỗi phân thớ tiếp theo là thêm một $m$-quai nữa. Theo @ex:tubn-disc-product, phép dán ống theo một cây có $r$ đỉnh cho một đĩa $D^{2m}$ cùng với $r$ quai chỉ số $m$.

## Đa tạp có dạng $E_8$

Bây giờ ta dán ống theo đồ thị $E_8$ của @fig:exot-e8. Phân thớ tại mỗi đỉnh là phân thớ tiếp xúc của $S^4$. Nó có số Euler $\chi(S^4) = 2$. Nó không tầm thường, nhưng $TS^4 \oplus \varepsilon^1$ thì tầm thường.

::: proposition prop:exot-e8-plumbing (Phép dán ống $E_8$) {lean="none: Mathlib có định thức của ma trận nhưng không có phép dán ống các phân thớ"}
Gọi $W$ là kết quả của phép dán ống tám bản sao của phân thớ đĩa đơn vị của $TS^4$ theo đồ thị $E_8$, với định hướng ở trên. Đặt $\Sigma_E = \partial W$.

1. Đa tạp $W$ là một 8-đa tạp compact đơn liên. Tám lát cắt không là một cơ sở của $H_4(W)$. Trong cơ sở này, dạng giao có ma trận $E_8$, và $\sigma(W) = 8$.
2. Ta có $p_1(TW) = 0$.
3. Biên $\Sigma_E$ là một mặt cầu đồng luân có số chiều $7$.
4. Ta có $\ell(\Sigma_E) = 6$. Vậy $\Sigma_E$ là một mặt cầu lạ.
:::

::: proof
*Phần 1.* Đa tạp $W$ là $D^8$ cùng với tám quai chỉ số $4$. Theo @lem:hndl-core, nó đơn liên, và $H_k(W) = 0$ với $k \neq 0, 4$. Gọi $W_i$ là kết quả của phép dán ống $i$ phân thớ đầu tiên. Vì $H_3(W_{i-1}) = 0$, ta có $H_4(W_i)/H_4(W_{i-1}) \cong H_4(W_i, W_{i-1}) \cong \mathbb{Z}$, và lõi của quai mới là một phần tử sinh. Lát cắt không $S_i$ gặp quai này đúng tại lõi. Vậy lớp của $S_i$ là một phần tử sinh của nhóm thương. Bằng quy nạp, $[S_1], \dots, [S_8]$ là một cơ sở của $H_4(W)$.

Theo @lem:hndl-form-count, dạng này đếm các giao điểm. Một phép đẩy nhẹ $S_i$ dọc theo một lát cắt của $TS^4$ cho $S_i \cdot S_i = \chi(S^4) = 2$, theo @eq:oint-euler-zeros và @thm:oint-poincare-hopf. Với một cạnh giữa $i$ và $j$, các mặt cầu cắt nhau một lần, tại tâm của một hình vuông. Ở đó $S_i$ là mặt phẳng $x$, $S_j$ là mặt phẳng $y$, và $W$ có định hướng của $(x, y)$. Vậy $S_i \cdot S_j = 1$. Khi không có cạnh, các mặt cầu rời nhau. Đây là ma trận của @ex:hndl-e8. Định thức của nó là $1$, mọi phần tử trụ của nó đều dương, và ký số là $8$.

*Phần 2.* Vì $H_3(W) = 0$, ta có $H^4(W) = \operatorname{Hom}(H_4(W), \mathbb{Z})$. Vậy một lớp bậc $4$ bằng $0$ nếu thu hẹp của nó trên mỗi $S_i$ bằng $0$. Dọc theo $S_i$, phân thớ $TW$ là tổng của $TS_i$ và phân thớ pháp, và cả hai đều là $TS^4$. Theo @exr:vbd-tsn-sum, $TS^4$ trở thành tầm thường sau khi ta cộng thêm một phân thớ đường thẳng tầm thường. Vậy $p_1(TS^4 \oplus TS^4) = 0$.

*Phần 3, đồng điều.* Theo tính đối ngẫu, $H^k(W, \partial W) \cong H_{8-k}(W)$. Nhóm này bằng $0$ trừ khi $k = 4$ và $k = 8$. Các nhóm $H^k(W)$ bằng $0$ trừ khi $k = 0$ và $k = 4$. Theo @prop:hndl-radical, ánh xạ $J \colon H^4(W, \partial W) \to H^4(W)$ có ma trận của dạng giao trong các cơ sở đối ngẫu. Định thức là $1$, nên $J$ là một đẳng cấu. Bây giờ dãy khớp của cặp cho $H^k(\Sigma_E) = 0$ với $0 < k < 7$ và $H^7(\Sigma_E) \cong H^8(W, \partial W) = \mathbb{Z}$. Cùng với $H^0(\Sigma_E) = \mathbb{Z}$, tính đối ngẫu trong $\Sigma_E$ chứng tỏ rằng nó có đồng điều của $S^7$.

*Phần 3, nhóm cơ bản.* Hãy lật ngược phân tích quai. Theo @prop:hndl-dual, $W$ có được từ $\Sigma_E \times [0, 1]$ bằng tám quai chỉ số $4$ và một quai chỉ số $8$. Theo @lem:hndl-core và @thm:svk-van-kampen, một quai có chỉ số ít nhất là $3$ không làm thay đổi nhóm cơ bản. Vậy $\pi_1(\Sigma_E) \cong \pi_1(W) = 1$.

*Phần 4.* Theo các phần 1 và 2, $\ell(\Sigma_E) = 2 \cdot 0 - 8 \equiv 6$ modulo $7$. Vậy $\Sigma_E$ không vi phôi với $S^7$, với cả hai định hướng. Theo @thm:hcob-poincare, nó đồng phôi với $S^7$.
:::

::: figure fig:exot-e8 {fig=g9-exot-e8 width=0.9}
Phép dán ống $E_8$. (a) Đồ thị: một đỉnh ở giữa và ba nhánh có độ dài $1$, $2$ và $4$. Số tại mỗi đỉnh là số Euler của phân thớ. (b) Tám lát cắt không. Hai trong số chúng gặp nhau tại một điểm nếu các đỉnh của chúng được nối bằng một cạnh.
:::

@fig:exot-e8 cho thấy đồ thị và tám mặt cầu. Ta cũng có thể lập luận mà không cần số $\ell$. Giả sử $\Sigma_E$ vi phôi với $S^7$. Khi đó một đĩa $D^8$ đóng $W$ thành một đa tạp trơn $N$ có $\sigma(N) = 8$. Theo @lem:exot-signature-gluing, $p_1^2[N] = 0$. Định lý ký số nói rằng $360 = 45 \cdot 8 = 7p_2[N]$. Nhưng $360 = 7 \cdot 51 + 3$.

*Cùng đồ thị đó, thấp hơn một bậc.* Với $TS^2$ thay cho $TS^4$, phép dựng cho 4-đa tạp của @ex:hndl-e8. Biên của nó có đồng điều của $S^3$, nhưng không đơn liên. Phần cuối của chứng minh không còn đúng, vì một quai chỉ số $2$ làm thay đổi nhóm cơ bản.

*Đó là mặt cầu nào?* Vậy ta có hai phép dựng, và ta có thể hỏi $\Sigma_E$ có phải là một trong các phân thớ của Milnor hay không. Các số $\ell$ không loại trừ điều đó: $\ell(M_{4,-3}) = 48 \equiv 6$, với $k = 7$. Trong @sec:exot-table, một con số tinh hơn quyết định câu hỏi này.

::: check chk:exot-plumbing
1. Hãy dán ống hai bản sao của phân thớ đĩa của $TS^4$ theo đồ thị có một cạnh. Ma trận của dạng giao là gì, và $H_3$ của biên là gì?
2. Tại sao phép dán ống theo một đồ thị có chu trình cho một đa tạp không đơn liên?
3. Tại sao @prop:exot-e8-plumbing không đúng với các phân thớ đĩa của $\varepsilon^4$ thay cho $TS^4$? Những phần nào sai?
:::
