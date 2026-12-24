---
title: "Từ các số đến các điểm"
source: content/G9-differential-topology/09-h-cobordism-theorem/05-hcob-second.md
source_hash: "4e70abc1"
translator: agent
reviewed_by: ""
---

Các phần tử của ma trận $D_{\lambda+1}$ là các số giao. Nếu một số như thế là $\pm 1$ thì thủ thuật Whitney có thể làm cho số các điểm bằng $1$, và khi đó hai quai khử lẫn nhau. Muốn vậy, mức nằm giữa hai quai phải đơn liên. Các quai chỉ số $1$ cần một phương pháp khác, vì có các vòng đi qua chúng.

## Các mức đơn liên

::: lemma lem:hcob-levels (Các quai ở giữa giữ cho mức đơn liên) {lean="none: Mathlib không có phép dán các đa tạp dọc theo biên"}
Cho $Y$ là một $n$-đa tạp có biên compact, và gắn một $\lambda$-quai $h$ vào $Y$ dọc theo một thành phần đơn liên $N$ của $\partial Y$. Cho $2 \leq \lambda \leq n - 3$. Gọi $N'$ là thành phần biên mới và $B \subset N'$ là mặt cầu đai. Khi đó $N' \setminus B$ và $N'$ đơn liên.
:::

::: proof
Gọi $S = \varphi(S^{\lambda-1} \times 0)$ là mặt cầu dán. Với phép nhúng $c$ của @eq:hcob-new-boundary, ánh xạ
$$ \varphi(u, \rho w) \mapsto c(\rho u, w) \qquad (0 < \rho < 1 + 2\beta , \ u \in S^{\lambda-1} , \ w \in S^{n-\lambda-1}) $$ {#eq:hcob-complements}
là ánh xạ đồng nhất khi $\rho \geq 1$. Vậy nó mở rộng được bằng ánh xạ đồng nhất thành một vi phôi từ $N \setminus S$ đến $N' \setminus B$. Mặt cầu $S$ có đối chiều $n - \lambda \geq 3$ trong $N$. Vậy $N \setminus S$ đơn liên theo phần 2 của @prop:trnv-complement, và do đó $N' \setminus B$ cũng đơn liên. Mặt cầu $B$ có đối chiều $\lambda \geq 2$ trong $N'$. Vậy $N' \setminus B$ trù mật trong $N'$, và $N'$ cũng liên thông. Theo phần 1 của cùng mệnh đề đó, $\pi_1(N' \setminus B) \to \pi_1(N')$ là toàn ánh. Vậy $N'$ đơn liên.
:::

Công thức @eq:hcob-complements đáng được nhìn lại một lần nữa. Ở ngoài hai mặt cầu, một phẫu thuật không thay đổi gì.

## Định lý khử thứ hai

::: theorem thm:hcob-second-cancellation (Định lý khử thứ hai) {lean="none: Mathlib không có phân tích quai"}
Cho $W$ là một đa tạp compact có số chiều $n \geq 6$ với $\partial W = V \sqcup V'$, và giả sử $V$ đơn liên. Lấy một phân tích quai xếp thứ tự của $W$ tương đối với $V$ không có quai chỉ số $0$ và $1$. Cho $2 \leq \lambda$ và $\lambda + 1 \leq n - 3$, và cho $h_\alpha$ và $h_\beta$ là hai quai chỉ số $\lambda$ và $\lambda + 1$ với
$$ S_\beta \cdot B_\alpha = \pm 1 . $$ {#eq:hcob-number-one}
Khi đó cặp này khử lẫn nhau: $W$ có một phân tích xếp thứ tự tương đối với $V$ bớt đi một $\lambda$-quai và một $(\lambda+1)$-quai, và có cùng số quai với mỗi chỉ số khác.
:::

::: proof
Hai mặt cầu nằm trong mức $P = N_\lambda$ có số chiều $n - 1 \geq 5$. Đặt $M = S_\beta$ và $N = B_\alpha$, với
$$ r = \dim S_\beta = \lambda \geq 2 , \qquad s = \dim B_\alpha = n - \lambda - 1 \geq 3 . $$ {#eq:hcob-second-dimensions}
Ta có thể giả sử rằng chúng hoành với nhau. Vì không có quai chỉ số $0$ và $1$, ta có $N_1 \cong V$. Hãy gắn lần lượt các quai có chỉ số từ $2$ đến $\lambda$, và gắn $h_\alpha$ sau cùng. Theo @lem:hcob-levels, mọi mức đều đơn liên, và $P \setminus B_\alpha$ đơn liên. Nói riêng, $P$ định hướng được. Vậy điều kiện 2 của @thm:hcob-whitney-trick được thỏa mãn.

Theo @cor:hcob-whitney-count, có một phép đẳng luân $\Phi$ của không gian bao quanh $P$ di chuyển $S_\beta$ đến một mặt cầu gặp $B_\alpha$ tại đúng một điểm, một cách hoành. Ta hợp các ánh xạ dán của mọi $(\lambda+1)$-quai với $\Phi_1$. Các ảnh của chúng vẫn rời nhau, và theo @prop:hndl-isotopy, ta được cùng một đa tạp. Bây giờ @cor:hcob-remove-pair bỏ cặp này đi.
:::

Cận trên của $\lambda$ đến từ mặt cầu đai. Khi $\lambda = n - 3$, mặt cầu đai là một mặt, và phần bù của mặt cầu dán sẽ phải đơn liên. Trong trường hợp đó, ta nhìn cobordism từ phía bên kia.

## Các quai chỉ số 0 và 1

Theo @prop:hndl-one-zero-handle, một $W$ liên thông với $V \neq \emptyset \neq V'$ không cần quai chỉ số $0$ và $n$. Một 1-quai $h$ thì khó hơn. Để khử nó, ta cần một 2-quai chạy qua $h$ đúng một lần, và có thể không có 2-quai nào như thế. Vì thế ta đưa thêm vào một 2-quai: một cặp chuẩn có chỉ số $2$ và $3$ không làm thay đổi gì. 2-quai của cặp này được gắn vào một đường tròn nhỏ tầm thường. Nếu có thể di chuyển đường tròn này đến một đường tròn chạy qua $h$ thì 2-quai khử $h$, và còn lại 3-quai, như trong @fig:hcob-trade. Ta nói rằng $h$ được *đổi* lấy một 3-quai.

::: figure fig:hcob-trade {fig=g9-hcob-trade width=1.0}
Việc đổi quai, trong một hình vẽ có số chiều $3$. (a) Một 1-quai $h$ trên $V$ và một đường tròn $C$ chạy qua nó một lần. (b) Ở bên cạnh có thêm một cặp chuẩn, gồm một 2-quai $k$ trên một đường tròn nhỏ $C_0$ và một 3-quai $k'$. (c) Đường tròn $C_0$ đã di chuyển đến $C$. Bây giờ $h$ và $k$ khử lẫn nhau, và còn lại $k'$.
:::

Ta cần biết rằng hai đường tròn đồng luân với nhau thì cũng đẳng luân với nhau. Trong số chiều $3$, điều này sai, vì có các nút.

::: lemma lem:hcob-circles (Các đường tròn đồng luân thì đẳng luân) {lean="none: Mathlib không có phép đẳng luân giữa các phép nhúng trơn"}
Cho $P$ là một đa tạp không có biên có số chiều $m \geq 4$, và cho $f_0, f_1 \colon S^1 \to P$ là hai phép nhúng đồng luân với nhau. Khi đó chúng đẳng luân với nhau.
:::

::: proof
*Kế hoạch.* Ta đẩy đồng luân bằng một họ các chuyển động nhỏ và đếm số chiều, như trong chứng minh của @prop:trnv-discs. Các bộ ba (điểm, điểm, thời gian) có số chiều $3$, nhỏ hơn $m$.

Cho $P \subseteq \mathbb{R}^K$ với một phép co rút $\rho$ như trong @lem:trnv-retraction. Theo @thm:trnv-whitney-approximation, có một đồng luân trơn $f(z, t)$ bằng $f_0$ khi $t \leq \varepsilon$ và bằng $f_1$ khi $t \geq 1 - \varepsilon$. Lấy $\chi(t)$ là một hàm trơn, dương trên $(\frac\varepsilon2, 1 - \frac\varepsilon2)$ và bằng $0$ ở những nơi khác. Với $\mathbf{a}, \mathbf{b}, \mathbf{c} \in \mathbb{R}^K$ nhỏ, đặt
$$ F(z, t) = \rho\bigl( f(z, t) + \chi(t) A(z) \bigr) , \qquad A(z) = \mathbf{a} + \mathbf{b} \cos z + \mathbf{c} \sin z , $$ {#eq:hcob-circle-family}
trong đó $z$ được xem như một góc. Xét các thời điểm có $\chi(t) > 0$. Khi $z \neq z'$, hai vectơ $A(z)$ và $A(z')$ có thể nhận hai giá trị bất kỳ. Vậy ánh xạ $(z, z', t, A) \mapsto (F(z, t), F(z', t))$ là một phép ngập tại các điểm có $z \neq z'$. Theo @prop:pou-parametric, nó hoành với đường chéo của $P \times P$ với hầu hết mọi $A$ cố định. Đường chéo có đối chiều $m > 3$, nên không có cặp nào như thế thỏa mãn $F(z, t) = F(z', t)$. Theo cùng cách, $A(z)$ và $A'(z)$ có thể nhận hai giá trị bất kỳ. Vậy với hầu hết mọi $A$, ánh xạ $(z, t) \mapsto \partial F/\partial z$ vào $TP$ hoành với lát cắt không, có đối chiều $m > 2$, nên nó không bao giờ bằng $0$. Hãy chọn một $A$ tốt cho cả hai điều. Khi đó $F(\cdot, t)$ là một phép dìm đơn ánh của đường tròn với mỗi $t$. Tại các thời điểm có $\chi(t) = 0$, nó là $f_0$ hoặc $f_1$. Vậy $F$ là một phép đẳng luân.
:::

::: proposition prop:hcob-index-0-1 (Các quai thấp và các quai cao) {lean="none: Mathlib không có phân tích quai"}
Cho $W$ là một đa tạp compact đơn liên có số chiều $n \geq 5$ với $\partial W = V \sqcup V'$, trong đó $V$ và $V'$ liên thông và khác rỗng. Khi đó $W$ có một phân tích quai xếp thứ tự tương đối với $V$ trong đó mọi chỉ số nằm giữa $2$ và $n - 2$.
:::

::: proof
*Kế hoạch.* Trước hết ta bỏ các quai chỉ số $0$ và $n$ đi. Sau đó mỗi 1-quai được đổi lấy một 3-quai. Khi lật ngược cobordism, ta được điều tương tự cho các quai chỉ số $n - 1$.

*Bước 1. Đường tròn.* Theo @prop:hndl-one-zero-handle, có một phân tích xếp thứ tự không có 0-quai và $n$-quai. Cho $h$ là một 1-quai có mặt cầu đai $B \cong S^{n-2}$ trong $N_1$. Ta tìm một đường tròn nhúng $C$ trong $N_1$ gặp $B$ tại đúng một điểm, một cách hoành, và không gặp các đường tròn dán của các 2-quai.

Hãy lấy các đường cong $x \mapsto c(x, w)$, $|x| \leq 1 + \beta$, của @eq:hcob-new-boundary với $\lambda = 1$. Chúng chạy qua $h$, gặp $B$ một lần, và kết thúc trong $V$. Các đường tròn dán của các 2-quai được chiếu thành các tập có độ đo $0$ trong $S^{n-2}$, vì $n - 2 \geq 3$ (@thm:pou-sard). Vậy ta có thể chọn $w$ sao cho đường cong không gặp chúng. Sau đó hãy nối hai đầu của đường cong bằng một đường đi trong $V$ tránh các chân của mọi 1-quai. Các chân này là hữu hạn đĩa rời nhau, và $V$ vẫn liên thông khi bỏ chúng đi, vì $\dim V \geq 2$. Ta có một đường cong đóng là một phép nhúng trơn ở trên $h$. Như nhận xét sau chứng minh của @prop:trnv-discs nói, một đồng luân nhỏ của đường đi trong $V$ biến toàn bộ đường cong thành một đường tròn nhúng $C$ không gặp các đường tròn dán. Ở đây ta dùng $n - 1 \geq 3$ và đối chiều $n - 2 > 1$ của các đường tròn này. Cuối cùng, ta làm cho các ánh xạ dán của các 2-quai mảnh đến mức các ảnh của chúng không gặp $C$. Vậy $C$ cũng nằm trong $N_2$.

*Bước 2. Đường tròn này co rút được trong $N_2$.* Hãy nhìn $W_{(2)}$ từ phía trên. Tương đối với $N_2$, nó có một phân tích với các quai chỉ số $n - 2$ và $n - 1$, và các chỉ số này ít nhất là $3$ (@prop:hndl-dual). Theo @lem:hndl-core, sai khác một đồng luân, nó là $N_2$ cùng với các ô có số chiều ít nhất là $3$. Vậy $N_2$ liên thông, và $\pi_1(N_2) \cong \pi_1(W_{(2)})$ theo @prop:svk-higher-cells. Mặt khác, sai khác một đồng luân, $W$ là $W_{(2)}$ cùng với các ô có số chiều ít nhất là $3$. Vậy $\pi_1(W_{(2)}) \cong \pi_1(W) = 1$. Do đó $N_2$ đơn liên.

*Bước 3. Việc đổi quai.* Theo @prop:hndl-standard-pair, ta có thể gắn một 2-quai $k$ và một 3-quai $k'$ vào $W_{(2)}$ mà không làm thay đổi $W_{(2)}$, sai khác một vi phôi là ánh xạ đồng nhất ở gần $V$. Đường tròn dán $C_0$ của $k$ đồng luân với $C$ trong $N_2$. Theo @lem:hcob-circles, nó đẳng luân với $C$. Vậy sau một phép đẳng luân, mặt cầu dán của $k$ là $C$. Hãy làm cho ánh xạ dán của $k$ mảnh đi. Khi đó ảnh của nó không chạm vào các 2-quai, và $k$ được gắn vào $W_{(1)}$, cùng một lúc với các 2-quai cũ.

Hãy gắn $k$ trước. Mặt cầu dán $C$ của nó gặp mặt cầu đai của $h$ tại một điểm, một cách hoành. Theo @thm:hcob-first-cancellation, cả hai quai mất đi. Các quai khác được gắn bằng các ánh xạ mới: các 2-quai, rồi $k'$, rồi các quai cũ có chỉ số từ $3$ trở lên. Theo @thm:hndl-rearrangement, ta có thể xếp thứ tự chúng. Vậy
$$ c_1 \to c_1 - 1 , \qquad c_2 \to c_2 , \qquad c_3 \to c_3 + 1 . $$ {#eq:hcob-trade-numbers}
Sau $c_1$ lần đổi, không còn 1-quai nào.

*Bước 4. Từ phía trên.* Hãy lật ngược phân tích. Các quai của nó có chỉ số $1$ tương đối với $V'$ là các quai cũ có chỉ số $n - 1$, và không có quai nào có chỉ số $0$ và $n$. Các Bước từ 1 đến 3 đổi chúng lấy các quai có chỉ số $3$ tương đối với $V'$, tức là chỉ số $n - 3$ tương đối với $V$. Vì $n - 3 \geq 2$, không có quai mới nào có chỉ số $1$ hoặc $0$ xuất hiện.
:::

Giả thiết $\pi_1(W) = 1$ chỉ được dùng trong Bước 2. Nó làm cho $C$ co rút được, và đây là điều mà một phức xích không thể nhìn thấy.

::: pitfall pit:hcob-framing-of-trade (Không cần lo về khung pháp)
Khi được đưa đến $C$, 2-quai $k$ mang theo một khung pháp nào đó, và ta không biết đó là khung pháp nào. Trong số chiều $4$, một khung pháp như thế là một số nguyên, và số này quyết định đa tạp. Với phép khử thì điều đó không quan trọng: @thm:hcob-first-cancellation không có điều kiện nào về khung pháp. Khung pháp này thể hiện ở mặt cầu dán của $k'$, và mặt cầu này có thể trông phức tạp sau khi đổi quai.
:::

::: check chk:hcob-second
1. Cho $n = 6$. Với những $\lambda$ nào thì @thm:hcob-second-cancellation áp dụng được?
2. Phần nào của @lem:hcob-levels không còn đúng khi $\lambda = n - 2$? Hãy cho một ví dụ với $n = 4$.
3. Trong số chiều $n = 4$, hai bước trong chứng minh của @prop:hcob-index-0-1 không còn dùng được. Đó là những bước nào?
4. Số các quai thay đổi như thế nào trong một lần đổi, và điều gì xảy ra với $\sum (-1)^\lambda c_\lambda$?
:::
