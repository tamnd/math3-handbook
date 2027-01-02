---
title: "Compact hóa Wallman và các số thứ tự đếm được"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/07-stch-wallman.md
source_hash: "dde0623d"
translator: agent
reviewed_by: ""
---

Wallman đã dựng một không gian compact từ các tập đóng thay cho các tập không điểm [@wallman1938]. Không gian đó là $\beta X$ khi và chỉ khi $X$ chuẩn tắc. Sau đó ta tính $\beta [0, \omega_1)$.

## Các siêu lọc đóng

Trong phần này, $X$ là một không gian $T_1$. Bộ lọc đóng và siêu lọc đóng được định nghĩa như trong @def:stch-z-filter, với các tập đóng thay cho các tập không điểm. Các phần 1, 2 và 3 của @lem:stch-z-ultra đúng cho chúng, với cùng các chứng minh.

::: definition def:stch-wallman (Compact hóa Wallman) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $X$ là một không gian $T_1$. **Compact hóa Wallman** $wX$ của nó là tập các siêu lọc đóng trên $X$. Với một tập đóng $F$, đặt $F^w = \{ p \in wX : F \in p \}$, và cho $wX$ tôpô có các tập đóng là các giao của những tập $F^w$. Đặt $\iota(x) = \{ F \text{ đóng} : x \in F \}$.
:::

Họ $\iota(x)$ là một siêu lọc đóng: nếu $q \supseteq \iota(x)$ là một bộ lọc đóng và $F \in q$ thì $\{ x \} \in q$, vì $X$ là $T_1$, nên $\{ x \} \cap F \ne \varnothing$ và $F \in \iota(x)$.

::: theorem thm:stch-wallman (Định lý Wallman) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $X$ là một không gian $T_1$.

1. $wX$ là một không gian $T_1$ compact, và $\iota$ là một phép nhúng có ảnh trù mật.
2. $wX$ là một không gian Hausdorff khi và chỉ khi $X$ chuẩn tắc.
3. Nếu $X$ chuẩn tắc thì $(wX, \iota)$ là một compact hóa Stone-Čech của $X$.
:::

::: proof
1. Bước 1 và Bước 2 của chứng minh @thm:stch-z-construction vẫn đúng khi thay các tập không điểm bằng các tập đóng, nên các tập $F^w$ tạo thành một cơ sở của các tập đóng và $wX$ compact. Một điểm $p$ là tập đóng, vì theo tính cực đại, $\{ p \} = \bigcap_{F \in p} F^w$. Ánh xạ $\iota$ là đơn ánh, vì $\{ x \} \in \iota(x) \setminus \iota(y)$ với $y \ne x$. Sau đó Bước 4 đúng nguyên văn.

2. Cho $X$ chuẩn tắc, và cho $p \ne q$. Theo phần 2 của @lem:stch-z-ultra, có các tập đóng rời nhau $A \in p$ và $B \in q$. Tính chuẩn tắc cho các tập mở rời nhau $U \supseteq A$ và $V \supseteq B$, và các tập đóng $W_1 = X \setminus U$ và $W_2 = X \setminus V$ thỏa mãn $W_1 \cup W_2 = X$, $W_1 \cap A = \varnothing$ và $W_2 \cap B = \varnothing$. Bây giờ Bước 3 của chứng minh @thm:stch-z-construction tách $p$ và $q$.

Ngược lại, cho $wX$ là một không gian Hausdorff, và cho $A, B$ là hai tập đóng rời nhau của $X$. Khi đó $A^w \cap B^w = (A \cap B)^w = \varnothing$. Không gian $wX$ chuẩn tắc (@thm:sax-compact-normal), nên có các tập mở rời nhau $U \supseteq A^w$ và $V \supseteq B^w$. Các tập mở rời nhau $\iota^{-1}(U)$ và $\iota^{-1}(V)$ chứa $A$ và $B$.

3. Theo phần 1 và phần 2, $(wX, \iota)$ là một compact hóa. Cho $f \colon X \to [a, b]$ liên tục, và với $p \in wX$, định nghĩa $p_f$ như trong Bước 5 của chứng minh @thm:stch-z-construction. Các tập $f^{-1}(Z')$ là tập đóng và $p$ là nguyên tố, nên $p_f$ là một z-bộ lọc nguyên tố trên $[a, b]$, và Bước 5 cho một mở rộng liên tục của $f$ lên $wX$. Vậy $\iota(X)$ nhúng C*, và ta áp dụng được @prop:stch-c-star-criterion, vì một không gian chuẩn tắc là một không gian Tychonoff (@prop:ury-hierarchy).
:::

Cho $X$ chuẩn tắc, và cho $A, B$ đóng trong $X$. Theo phần 3, ta có thể lấy $\beta X = wX$. Bước 4 cho $\overline{A} = A^w$ và $\overline{B} = B^w$, và $A^w \cap B^w = (A \cap B)^w = \overline{A \cap B}$. Điều này chứng minh @thm:stch-c-star, phần 4.

Với mặt phẳng Moore, một không gian chính quy hoàn toàn nhưng không chuẩn tắc (@prop:sax-moore-plane, @exr:ury-moore-cr), không gian Wallman là compact và $T_1$ nhưng không phải là một không gian Hausdorff.

## Các số thứ tự đếm được

Cho $W = [0, \omega_1)$ với tôpô thứ tự. Không gian này chuẩn tắc (@prop:sax-well-ordered-normal) và không compact (@prop:tcpt-omega-one). Compact hóa Stone-Čech của nó chỉ thêm một điểm.

::: theorem thm:stch-omega-one (Compact hóa Stone-Čech của các số thứ tự đếm được) {lean="none: Mathlib has the order topology on ordinals; this result is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. Mỗi hàm liên tục $f \colon W \to \mathbb{R}$ là hằng kể từ một điểm nào đó: có $\alpha < \omega_1$ sao cho $f$ hằng trên $[\alpha, \omega_1)$.
2. $[0, \omega_1]$ là một compact hóa Stone-Čech của $W$, và nó cũng là compact hóa một điểm của $W$.
:::

::: proof
1. Cho $n \ge 1$. Ta khẳng định rằng có $\alpha_n < \omega_1$ sao cho $\lvert f(\beta) - f(\gamma) \rvert < 1/n$ với mọi $\beta, \gamma \ge \alpha_n$. Nếu không, ta có thể chọn $\beta_1 < \gamma_1 < \beta_2 < \gamma_2 < \cdots$ với $\lvert f(\beta_k) - f(\gamma_k) \rvert \ge 1/n$. Cận trên đúng $\lambda$ của các số này là đếm được (@thm:crd-union-bound), và $\beta_k \to \lambda$, $\gamma_k \to \lambda$. Do tính liên tục, $f(\beta_k) - f(\gamma_k) \to 0$, điều này sai. Cận trên đúng $\alpha$ của các số $\alpha_n$ là đếm được, và $f$ hằng trên $[\alpha, \omega_1)$.

2. Trước hết, $[0, \omega_1]$ compact. Cho $\mathcal{U}$ là một phủ mở, và cho $\beta$ là số thứ tự nhỏ nhất sao cho hữu hạn phần tử của $\mathcal{U}$ phủ $[\beta, \omega_1]$. Số này tồn tại, vì một phần tử chứa $\omega_1$ thì chứa một khoảng $(\delta, \omega_1]$. Nếu $\beta = \delta + 1$ thì hữu hạn phần tử phủ $[\delta, \omega_1]$. Nếu $\beta$ là một số thứ tự giới hạn thì một phần tử chứa $\beta$ chứa một khoảng $(\delta, \beta]$, và hữu hạn phần tử phủ $[\delta + 1, \omega_1]$. Cả hai điều đều sai, nên $\beta = 0$. Không gian này là một không gian Hausdorff, và $W$ là một không gian con mở trù mật của nó, với tôpô thứ tự của $W$.

Theo phần 1, một hàm liên tục bị chặn $f$ trên $W$ hằng trên một khoảng $[\alpha, \omega_1)$, chẳng hạn bằng $c$. Với $f(\omega_1) = c$, hàm này hằng trên lân cận $(\alpha, \omega_1]$ của $\omega_1$, nên nó liên tục. Vậy $W$ nhúng C*, và @prop:stch-c-star-criterion cho khẳng định thứ nhất. Không gian $W$ compact địa phương: mỗi $\alpha < \omega_1$ nằm trong tập mở $[0, \alpha + 1)$, tập này bằng $[0, \alpha]$ và đóng trong không gian compact $[0, \omega_1]$. Vậy compact hóa một điểm của $W$ là một không gian Hausdorff (@thm:tcpt-one-point, phần 2). Theo @prop:stch-order, phần 3, có một ánh xạ liên tục từ $[0, \omega_1]$ lên compact hóa một điểm, và ánh xạ này là ánh xạ đồng nhất trên $W$. Nó là một song ánh, nên là một phép đồng phôi (@thm:tcpt-homeomorphism).
:::

::: example ex:stch-omega-one-map (Một ánh xạ hằng kể từ một điểm nào đó)
Đặt $f(n) = 1 - \frac{1}{n + 1}$ với $n < \omega$ và $f(\alpha) = 1$ với $\omega \le \alpha < \omega_1$. Ánh xạ này liên tục, vì $0$ và các số thứ tự kế tiếp là các điểm cô lập, $f$ hằng gần mỗi số thứ tự giới hạn $\lambda > \omega$, và $f \ge 1 - \frac{1}{n + 2}$ trên $(n, \omega]$, một lân cận của $\omega$. Mở rộng của nó có $f(\omega_1) = 1$ (@fig:stch-omega-one). Khác với $H^*$, phần dư $W^*$ chỉ có một điểm.
:::

::: figure fig:stch-omega-one {fig=g27-stch-omega-one width=0.9}
Các giá trị của ánh xạ trong @ex:stch-omega-one-map. Các điểm $0, 1, 2, \dots$ dồn về phía $\omega$, và các khối $\omega \cdot k + n$ cũng dồn về phía $\omega \cdot (k + 1)$ như vậy. Các giá trị tăng tới $1$ trên khối thứ nhất và sau đó giữ nguyên ở $1$. Điểm thêm vào $\omega_1$, ở bên phải, nhận giá trị $1$.
:::

::: check chk:stch-wallman
1. Cho $X$ là một không gian $T_1$ compact. Chỉ ra rằng mỗi siêu lọc đóng là $\iota(x)$ với một $x$ nào đó, nên $wX = \iota(X)$.
2. Chỉ ra rằng ánh xạ đồng nhất của $W$ không phải là thu hẹp của một ánh xạ liên tục $[0, \omega_1] \to W$. Vì sao điều này không mâu thuẫn với phần 2?
3. Chỉ ra rằng mỗi ánh xạ liên tục $W \to \mathbb{R}$ là bị chặn.
:::
