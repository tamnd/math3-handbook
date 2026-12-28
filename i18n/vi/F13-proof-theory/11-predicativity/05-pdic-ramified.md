---
title: "Các tập hợp xếp theo tầng"
source: content/F13-proof-theory/11-predicativity/05-pdic-ramified.md
source_hash: "f3ff8282"
translator: agent
reviewed_by: ""
---

Gọi $M$ là tập mọi số $x$ thuộc *mỗi* tập hợp có hai tính chất sau: nó chứa 0, và nếu nó chứa $y$ thì nó chứa $y + 3$. Bạn thấy ngay rằng $M$ là tập các bội của 3. Nhưng hãy đọc lại định nghĩa. Nó nói về mỗi tập hợp số, và $M$ là một trong số đó. Để biết 5 có thuộc $M$ hay không, có phải trước hết ta phải biết $M$ không?

## Một quy tắc cho các định nghĩa

Nếu mọi tập hợp số đã có sẵn trước khi ta bắt đầu thì không có gì sai. Định nghĩa chỉ chọn ra một trong các tập ấy, như cụm từ “người cao nhất trong phòng này” chọn ra một người đã ở trong phòng rồi. Nhưng nếu một tập hợp ra đời nhờ định nghĩa của nó thì định nghĩa của $M$ là một vòng luẩn quẩn.

Một định nghĩa là *có tính vị từ* nếu nó chỉ nói về những thứ đã có trước thứ mà nó định nghĩa. **Tính vị từ** là đòi hỏi rằng mọi định nghĩa trong toán học đều thuộc loại này. Ta không lập luận ủng hộ hay phản đối đòi hỏi này. Ta hỏi với nó thì đi được bao xa, và ta cần một ngôn ngữ trong đó mỗi định nghĩa nói rõ những gì đã có từ trước.

Ý tưởng là xếp các tập hợp vào các tầng. Tầng 0 gồm các tập mà ta định nghĩa được chỉ bằng các lượng từ trên các số. Tầng 1 gồm các tập mà ta định nghĩa được nếu ta còn được nói “với mọi tập ở tầng 0”, tầng 2 được nói về các tầng 0 và 1, và cứ thế tiếp tục. Sau mọi tầng hữu hạn, các tầng vẫn đi tiếp: tầng $\omega$ được nói về mọi tập ở các tầng hữu hạn.

::: definition def:pdic-ramified (Các công thức phân tầng và hạng của chúng) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}

1. *Công thức.* Ta lấy các công thức đóng của phép tính vô hạn (@def:gent-omega-rule), với biến tập hợp tự do $X$. Ta thêm các biến tập hợp bị ràng buộc $X^{\beta}, Y^{\beta}, \dots$ cho mỗi số thứ tự $\beta \ge 1$, với các literal $X^{\beta}(t)$ và $\neg X^{\beta}(t)$ và với các lượng từ $\forall X^{\beta}$ và $\exists X^{\beta}$. *Tầng* của một công thức là chỉ số $\beta$ lớn nhất của các lượng từ trên tập hợp trong nó, và là 0 nếu nó không có lượng từ nào như vậy.
2. *Tập hợp.* Một *tập ở tầng $\beta$* là một biểu thức $\{ x : A(x) \}$ với một công thức $A(x)$ ở tầng $\beta$ không có biến tự do nào khác ngoài $x$ và, có thể, biến tập hợp $X$. Ta gọi tắt nó là $A$. Công thức $F(A)$ là công thức $F(X^{\delta})$ với $A(t)$ ở chỗ của $X^{\delta}(t)$ và với dạng chuẩn phủ định của $\neg A(t)$ ở chỗ của $\neg X^{\delta}(t)$. Nếu một biến của hạng thức $t$ bị ràng buộc trong $A$ thì trước hết hãy đổi tên biến bị ràng buộc ấy.
3. *Quy tắc.* Như trong @sec:gent-omega-rule, mọi công thức trong các dãy suy diễn đều được lấy ở dạng giá trị, kể cả $F(A)$. Các quy tắc là các quy tắc của phép tính vô hạn và thêm hai quy tắc nữa. Từ $\Gamma, F(A)$ với *mọi* tập $A$ ở một tầng *dưới* $\beta$ suy ra $\Gamma, \forall X^{\beta} F(X^{\beta})$. Từ $\Gamma, F(A)$ với *một* tập $A$ như vậy suy ra $\Gamma, \exists X^{\beta} F(X^{\beta})$.
4. *Hạng.* Một literal có hạng 0. Với $\wedge$ và $\vee$, hãy lấy số lớn hơn trong hai hạng rồi cộng 1, với một lượng từ trên các số, lấy hạng rồi cộng 1, và
$$ \operatorname{rk}(\forall X^{\beta} F) = \operatorname{rk}(\exists X^{\beta} F) = \max \bigl( \omega \cdot \beta , \ \operatorname{rk}(F) + 1 \bigr) . $$ {#eq:pdic-rank}

Hệ này được gọi là **giải tích phân tầng**.
:::

Hãy đọc $\forall X^{\beta}$ là “với mọi tập ở một tầng dưới $\beta$”. Chỉ số bắt đầu từ 1, vì không có tầng nào dưới 0. Biến tự do $X$ đại diện cho một tập mà ai đó cho ta, nên $\{ x : X(x) \}$ ở tầng 0. @fig:pdic-levels vẽ các tầng như những ngăn của một cái kệ.

::: figure fig:pdic-levels {fig=f13-pdic-levels width=0.9}
Một định nghĩa trên một ngăn kệ được phép hỏi về mọi tập ở các ngăn bên dưới nó, nhưng không được hỏi về ngăn của chính nó. Tập $M$ của ví dụ đứng trên ngăn 1, vì định nghĩa của nó hỏi về mọi tập trên ngăn 0. Các dấu ngoặc cho thấy ba lượng từ nói về những ngăn nào.
:::

::: example ex:pdic-ranks (Các bội của 3, với các tầng)
Cho $F(X^1, x)$ là công thức
$$ \neg X^1(0) \; \vee \; \exists y \, \bigl( X^1(y) \wedge \neg X^1(y + 3) \bigr) \; \vee \; X^1(x) . $$
Công thức này nói: nếu $X^1$ chứa 0, và cùng với $y$ nó cũng chứa $y + 3$, thì nó chứa $x$. Các phần có hạng 1 cho dấu ngoặc, hạng 2 khi có thêm $\exists y$, và hạng 3 và 4 khi có thêm hai dấu $\vee$. Vậy công thức $B(x) = \forall X^1 F(X^1, x)$ có hạng $\max(\omega, 5) = \omega$. Tập $B$ ở tầng 1.

Có tập nào có cùng các phần tử như $B$ không? Công thức
$$ \exists Y^2 \, \forall x \, \bigl( Y^2(x) \leftrightarrow B(x) \bigr) $$
nói rằng có, và nó có hạng $\max(\omega \cdot 2, \omega + 4) = \omega \cdot 2$. (Hãy viết $\leftrightarrow$ bằng $\wedge$ và $\vee$, việc này cộng thêm 2 vào hạng.) Ta suy dẫn công thức ấy từ trường hợp riêng với $B$ ở chỗ của $Y^2$. Trường hợp riêng này là $\forall x \, ( B(x) \leftrightarrow B(x) )$ và có hạng $\omega + 3$. Với $Y^1$ thay cho $Y^2$ thì trường hợp riêng này không được phép dùng. Một định nghĩa cho ta một tập hợp, nhưng chỉ các tầng cao hơn mới nói được về tập ấy.
:::

## Các trường hợp riêng thì đơn giản hơn

Công thức $B(x)$ thì ngắn, còn các trường hợp riêng $F(A, x)$ của nó có thể dài, vì $A$ có thể là bất kỳ công thức nào ở tầng 0. Vậy độ dài không giảm khi ta chuyển sang một trường hợp riêng. Hạng thì giảm, và đó là lý do vì sao hạng được định nghĩa như vậy.

::: lemma lem:pdic-instance-rank (Các trường hợp riêng có hạng nhỏ hơn) {lean="none: dự kiến có trong math3-lean cho một phép tính viết dưới dạng kiểu quy nạp"}
Cho $\beta \ge 1$, và cho $A$ là một tập ở một tầng dưới $\beta$. Khi đó $\operatorname{rk}(F(A)) < \operatorname{rk}(\forall X^{\beta} F(X^{\beta}))$.
:::

::: proof

1. *Một công thức ở tầng $\gamma$ có hạng nhỏ hơn $\omega \cdot (\gamma + 1)$.* Điều này đúng với các literal. Số thứ tự $\omega \cdot (\gamma + 1)$ là một số giới hạn, nên nếu nó lớn hơn $r$ thì nó lớn hơn $r + 1$. Điều này giải quyết mọi bước cộng 1. Một lượng từ trên tập hợp với chỉ số $\delta \le \gamma$ lấy số lớn hơn giữa hạng đang có và $\omega \cdot \delta$, mà số này cũng nhỏ hơn.

    Vậy nếu $A$ ở tầng $\gamma < \beta$ thì $\operatorname{rk}(A) < \omega \cdot (\gamma + 1) \le \omega \cdot \beta$.
2. *Với mỗi phần $G$ của $F$, ta chỉ ra:* nếu $\operatorname{rk}(G) < \omega \cdot \beta$ thì $\operatorname{rk}(G(A)) < \omega \cdot \beta$, và nếu $\operatorname{rk}(G) \ge \omega \cdot \beta$ thì $\operatorname{rk}(G(A)) \le \operatorname{rk}(G)$. Ta dùng quy nạp theo $G$. Một literal có $X^{\beta}$ trở thành $A(t)$ hoặc phủ định của nó, với hạng nhỏ hơn $\omega \cdot \beta$. Các literal khác không thay đổi. Bây giờ cho $G$ được tạo thành từ một hoặc hai phần. Nếu $\operatorname{rk}(G) < \omega \cdot \beta$ thì hạng của các phần nhỏ hơn $\omega \cdot \beta$, và vẫn như vậy sau khi thay. Vì $\omega \cdot \beta$ là một số giới hạn, và ở đây ta dùng $\beta \ge 1$, hạng của $G(A)$ cũng nhỏ hơn số ấy. Nếu $\operatorname{rk}(G) \ge \omega \cdot \beta$ thì mỗi phần $H$ có $\operatorname{rk}(H(A)) \le \operatorname{rk}(H)$ hoặc có $\operatorname{rk}(H(A)) + 1 < \omega \cdot \beta \le \operatorname{rk}(G)$. Trong cả hai trường hợp, $\operatorname{rk}(H(A)) + 1 \le \operatorname{rk}(G)$. Nếu $G$ bắt đầu bằng một lượng từ trên tập hợp với chỉ số $\delta$ thì ta cũng có $\omega \cdot \delta \le \operatorname{rk}(G)$. Vậy $\operatorname{rk}(G(A)) \le \operatorname{rk}(G)$.
3. Với $G = F$, ta được $\operatorname{rk}(F(A)) < \omega \cdot \beta$ hoặc $\operatorname{rk}(F(A)) \le \operatorname{rk}(F)$. Trong cả hai trường hợp, hạng này nhỏ hơn $\max(\omega \cdot \beta, \operatorname{rk}(F) + 1)$.
:::

Bổ đề này nói chính xác rằng các định nghĩa không luẩn quẩn. Nếu ta muốn biết $\forall X^{\beta} F$ có đúng hay không, ta hỏi về các trường hợp riêng $F(A)$. Chúng có hạng nhỏ hơn, và cứ thế tiếp tục, và không có dãy hạng vô hạn nào giảm.

*Không có các tầng thì điều này không còn đúng.* Giả sử một lượng từ $\forall X$ chạy trên mọi tập hợp, kể cả tập $A = \{ x : \forall X \, F(X) \}$. Khi đó trường hợp riêng $F(A)$ chứa toàn bộ công thức $\forall X \, F(X)$ làm một phần của nó. Nếu một loại hạng luôn cho các phần của một công thức hạng nhỏ hơn thì ở đây hạng ấy không thể giảm. Một phép tính cho những lượng từ như vậy cần một ý tưởng khác, và Chương 12 có một ý tưởng cho trường hợp đầu tiên.

## Cái giá phải trả

Giải tích với các tầng thì không dễ chịu. Một số thực là một tập $S$ các số hữu tỉ không có phần tử lớn nhất và cùng với $q$ chứa mọi số nhỏ hơn, và các số hữu tỉ có mã. Cho $R(X^{\beta})$ là một điều kiện về những tập như vậy, và giả sử mọi tập thỏa mãn điều kiện này có một cận chung. Cận trên nhỏ nhất của chúng là

$$ \{ q : \exists X^{\beta} \, ( R(X^{\beta}) \wedge X^{\beta}(q) ) \} . $$ {#eq:pdic-upper-bound}

Tập này ở tầng ít nhất là $\beta$, còn các tập mà ta bắt đầu thì ở các tầng dưới $\beta$. Vậy “mỗi tập số thực bị chặn có một cận trên nhỏ nhất” chỉ đúng dưới dạng: cận ấy tồn tại ở một tầng cao hơn. Một định lý về “mọi số thực” trở thành nhiều định lý, một định lý cho mỗi tầng.

H. Weyl đã thấy điều này, và trong cuốn sách năm 1918 của mình, ông chỉ ở lại tầng 0 [@weyl1918a]. Với một *dãy* số thực $S_0, S_1, S_2, \dots$ được cho bởi một công thức, cận trên nhỏ nhất là $\{ q : \exists n \; q \in S_n \}$. Tập này chỉ cần một lượng từ trên các số, và tầng vẫn giữ nguyên. Nhiều phần của giải tích viết được bằng các dãy. Trong ngôn ngữ của Chương 10, các tập ở tầng 0 không có $X$ là các tập số học, và chúng tạo thành một mô hình của $\mathsf{ACA}_0$ (@exr:soar-arithmetical-sets).

::: check chk:pdic-ramified

1. Tìm tầng và hạng của $\forall X^3 \, ( X^3(0) \vee \exists Y^1 \, \neg Y^1(1) )$.
2. Những tập nào được đứng ở chỗ của $X^{\omega}$ trong $\exists X^{\omega} \, X^{\omega}(0)$? Hạng của công thức này là bao nhiêu?
3. Vì sao trường hợp riêng của @ex:pdic-ranks với $B$ ở chỗ của $Y^2$ không trái với phần viết về các vòng luẩn quẩn?
:::
