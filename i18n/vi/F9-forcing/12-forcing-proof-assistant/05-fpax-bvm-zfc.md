---
title: "Các tiên đề với giá trị Boole"
source: content/F9-forcing/12-forcing-proof-assistant/05-fpax-bvm-zfc.md
source_hash: "c99b380a"
translator: agent
reviewed_by: ""
---

Cho $\sigma$ và $\tau$ là các tên của @ex:fpax-membership. Tập mọi $x \in \tau$ với $x \ne \sigma$ là gì? Trong thế giới $a$, đó là $\{\emptyset\}$, và trong thế giới $b$, đó là $\{1\}$. Một tên phải đại diện cho cả hai tập. Ta giữ mỗi mục của $\tau$ và làm cho giá trị của mục đó nhỏ hơn. Mục $(\emptyset, 1)$ nhận giá trị $1 \wedge \lVert \emptyset \ne \sigma \rVert = a$, và mục $(\check{1}, b)$ nhận giá trị $b \wedge \lVert \check{1} \ne \sigma \rVert = b \wedge b = b$. Tên cần tìm là $\{(\emptyset, a), (\check{1}, b)\}$, và nó phù hợp với cả hai thế giới. Bằng các tên như vậy, mục này chỉ ra rằng mỗi tiên đề của ZFC có giá trị $1$. Trước hết ta chỉ ra giá trị $1$ có ích cho việc gì.

## Các phép suy dẫn giữ các giá trị

::: theorem thm:fpax-boolean-soundness (Tính đúng đắn với giá trị Boole)
Cho $\Gamma$ là một tập các công thức, và giả sử $\Gamma \vdash \varphi$ theo các quy tắc của Mục 12.3. Đặt một $\mathbb{B}$-tên vào vị trí của mỗi biến tự do. Nếu $z \in \mathbb{B}$ thỏa mãn $z \le \lVert \psi \rVert$ với mỗi $\psi \in \Gamma$, thì $z \le \lVert \varphi \rVert$. Nói riêng, nếu mỗi $\psi \in \Gamma$ có giá trị $1$, thì $\varphi$ có giá trị $1$.
:::

::: proof
Ta dùng quy nạp theo phép suy dẫn, đồng thời cho mọi $z$ và mọi cách chọn tên, với một trường hợp cho mỗi quy tắc.

*ax.* Công thức $\varphi$ thuộc $\Gamma$.

*impI.* Phần tử $z \wedge \lVert \varphi \rVert$ không vượt quá giá trị của mọi công thức trong $\Gamma, \varphi$, nên nó không vượt quá $\lVert \psi \rVert$. Bây giờ dùng @eq:fpax-implies.

*impE.* Từ $z \le (\lVert \varphi \rVert \Rightarrow \lVert \psi \rVert)$ và $z \le \lVert \varphi \rVert$, ta được $z = z \wedge \lVert \varphi \rVert \le \lVert \psi \rVert$.

*raa.* Phần tử $z \wedge \neg \lVert \varphi \rVert$ không vượt quá giá trị của mọi công thức trong $\Gamma, \neg \varphi$. Vậy nó không vượt quá $\lVert \bot \rVert = 0$. Do đó $z \le \lVert \varphi \rVert$.

*allI.* Cho $\tau$ là một tên bất kỳ, và đặt nó vào vị trí của biến mới $x$. Các công thức của $\Gamma$ không chứa $x$, nên giá trị của chúng giữ nguyên. Giả thiết quy nạp cho $z \le \lVert \varphi(\tau) \rVert$. Vậy $z$ không vượt quá cận dưới lớn nhất trên mọi $\tau$.

*allE.* Cận dưới lớn nhất $\lVert \forall x\, \varphi(x) \rVert$ không vượt quá $\lVert \varphi(\tau) \rVert$, trong đó $\tau$ là tên ở vị trí của biến $y$.

*eqI.* Đây là phần 1 của @prop:fpax-bvm-equality.

*eqE.* Cho $\sigma$ và $\tau$ là các tên ở vị trí của $x$ và $y$. Khi đó $z \le \lVert \sigma = \tau \rVert \wedge \lVert \varphi(\sigma) \rVert \le \lVert \varphi(\tau) \rVert$ theo phần 6 của mệnh đề đó.
:::

Chứng minh chỉ dùng các luật của đẳng thức và không dùng tính chất nào của các tên. Văn bản Lean trong phần lời giải, ở câu trả lời cho @chk:fpax-syntax, có định lý ở dạng tổng quát này, với đúng tám trường hợp như trên.

Trong ZFC, các tên tạo thành một lớp, và không có một hàm chung $\varphi \mapsto \lVert \varphi \rVert$ cho mọi công thức. Vậy định lý này là một sơ đồ: với mỗi phép suy dẫn mà bạn viết ra, ZFC chứng minh được khẳng định. Trong lý thuyết kiểu, các tên tạo thành một *kiểu* trong vũ trụ tiếp theo, và có một định lý chung cho mọi công thức.

::: corollary cor:fpax-independence (Tính độc lập với giá trị Boole)
Cho $\varphi$ là một câu của lý thuyết tập hợp. Giả sử ZFC chứng minh được: có một đại số Boole đầy đủ $\mathbb{B}$ với $\lVert \varphi \rVert \ne 1$ trong $\mathbf{V}^{\mathbb{B}}$. Nếu ZFC phi mâu thuẫn, thì ZFC không chứng minh được $\varphi$.
:::

::: proof
Giả sử có một phép suy dẫn của $\varphi$ từ ZFC. Phép suy dẫn này dùng hữu hạn tiên đề. Ta lập luận trong ZFC. Theo giả thiết có một $\mathbb{B}$ với $\lVert \varphi \rVert \ne 1$. Theo @thm:fpax-bvm-zfc ở dưới, mỗi tiên đề trong hữu hạn tiên đề đó có giá trị $1$. Theo @thm:fpax-boolean-soundness, $\lVert \varphi \rVert = 1$. Vậy ZFC chứng minh được một mâu thuẫn.
:::

Trong @thm:fnam-consistency, với một danh sách hữu hạn các tiên đề, ta lấy một mô hình bắc cầu đếm được $M$, và ta cần nguyên lý phản chiếu, phép co và một bộ lọc generic. Ở đây không có mô hình nào xuất hiện, kể cả mô hình của một phần hữu hạn của ZFC. Cái giá phải trả như sau: ta không còn nói rằng một phát biểu “đúng”. Mỗi phát biểu chỉ có một giá trị.

## Các tên chính tắc

Với một tập $x$, đặt $\check{x} = \{(\check{y}, 1) : y \in x\}$. Các tên này đưa các tập của $\mathbf{V}$ vào $\mathbf{V}^{\mathbb{B}}$.

::: lemma lem:fpax-check (Giá trị với các tên chính tắc)
Cho $\varphi(x_1, \dots, x_n)$ là một công thức $\Delta_0$, và cho $x_1, \dots, x_n$ là các tập. Nếu $\varphi(x_1, \dots, x_n)$ đúng, thì $\lVert \varphi(\check{x}_1, \dots, \check{x}_n) \rVert = 1$. Nếu nó sai, thì giá trị này là $0$.
:::

::: proof
Với $x = y$, ta dùng quy nạp theo hạng lớn hơn trong hai hạng. Cho $z \in x$. Giá trị của $\check{z} \in \check{y}$ là cận trên nhỏ nhất của các $\lVert \check{z} = \check{w} \rVert$ với $w \in y$. Theo giả thiết quy nạp, các giá trị này là $0$ hoặc $1$, và là $1$ khi và chỉ khi $w = z$. Vậy giá trị của $\check{x} \subseteq \check{y}$ là $1$ nếu $x \subseteq y$, và là $0$ nếu không. Từ đó ta có khẳng định cho $x = y$, rồi cho $x \in y$. Tập gồm hai phần tử $0$ và $1$ đóng với $\Rightarrow$, và lượng từ $\forall u \in \check{x}$ là một cận dưới lớn nhất trên các tên $\check{u}$ với $u \in x$, theo @lem:fpax-bounded.
:::

## Mỗi tiên đề có giá trị 1

::: theorem thm:fpax-bvm-zfc (ZFC trong mô hình giá trị Boole)
Với mỗi tiên đề $\varphi$ của ZFC, ZFC chứng minh được: $\lVert \varphi \rVert = 1$ trong $\mathbf{V}^{\mathbb{B}}$, với mỗi đại số Boole đầy đủ $\mathbb{B}$ có $0 \ne 1$.
:::

Đây là một sơ đồ, một định lý cho mỗi tiên đề. Để chỉ ra rằng “có một $x$ với $\psi(x)$” có giá trị $1$, chỉ cần tìm một tên $\rho$ với $\lVert \psi(\rho) \rVert = 1$. Với “nếu $\varphi$ thì $\psi$”, ta chỉ ra rằng $\lVert \varphi \rVert \le \lVert \psi \rVert$. Theo @thm:fpax-boolean-soundness, ta có thể dùng các hệ quả logic của những gì đã chỉ ra. Ở lần đọc đầu, hãy đọc phần về tiên đề tách, tiên đề tập lũy thừa và tiên đề thay thế.

::: proof
*Tiên đề ngoại diên.* Cho $\sigma, \tau$ là các tên, và đặt $c = \lVert \forall x\, (x \in \sigma \leftrightarrow x \in \tau) \rVert$. Với $(\pi, a) \in \sigma$, ta có $c \wedge a \le c \wedge \lVert \pi \in \sigma \rVert \le \lVert \pi \in \tau \rVert$. Vậy $c \le \lVert \sigma \subseteq \tau \rVert$, và tương tự $c \le \lVert \tau \subseteq \sigma \rVert$. Do đó $c \le \lVert \sigma = \tau \rVert$.

*Tiên đề cặp.* Đặt $\rho = \{(\sigma, 1), (\tau, 1)\}$. Khi đó $\lVert \xi \in \rho \rVert = \lVert \xi = \sigma \rVert \vee \lVert \xi = \tau \rVert$ với mỗi tên $\xi$.

*Tiên đề tách.* Cho $\sigma$ là một tên và $\varphi(x)$ là một công thức, trong đó có thể có các tên. Đặt
$$ \rho = \{(\pi, a \wedge \lVert \varphi(\pi) \rVert) : (\pi, a) \in \sigma\} . $$ {#eq:fpax-separation}
Đây là một tập, theo tiên đề thay thế trong $\mathbf{V}$. Với mỗi tên $\xi$, phần 6 của @prop:fpax-bvm-equality cho $\lVert \xi = \pi \rVert \wedge \lVert \varphi(\pi) \rVert = \lVert \xi = \pi \rVert \wedge \lVert \varphi(\xi) \rVert$. Vậy $\lVert \xi \in \rho \rVert$ là cận trên nhỏ nhất của các $a \wedge \lVert \xi = \pi \rVert \wedge \lVert \varphi(\xi) \rVert$, và cận này là $\lVert \xi \in \sigma \rVert \wedge \lVert \varphi(\xi) \rVert$, đúng như tiên đề nói.

*Tiên đề hợp.* Tên cần tìm là $\{(\rho, a \wedge b) : (\pi, a) \in \sigma,\ (\rho, b) \in \pi\}$. Phép tính là @exr:fpax-union.

*Tiên đề tập lũy thừa.* Cho $\sigma$ là một tên, và đặt $D = \operatorname{dom}(\sigma)$. Ý tưởng như sau: với một tập con của $\sigma$, chỉ cần biết nó chứa mỗi $\pi \in D$ với giá trị nào. Mỗi hàm $\chi: D \to \mathbb{B}$ tự nó là một tên, tức là tập các cặp $(\pi, \chi(\pi))$. Cho $\Pi$ là tập các cặp $(\chi, 1)$ với mọi $\chi$ như vậy. Với một tên $\tau$, đặt $\chi_\tau(\pi) = \lVert \pi \in \tau \rVert$. Ta khẳng định rằng $c = \lVert \tau \subseteq \sigma \rVert$ không vượt quá $\lVert \tau = \chi_\tau \rVert$. Theo cách chọn các mục của $\chi_\tau$, ta có $\lVert \chi_\tau \subseteq \tau \rVert = 1$. Với chiều kia, cho $(\xi, b) \in \tau$. Khi đó $c \wedge b$ không vượt quá các giá trị của $\xi \in \sigma$ và $\xi \in \tau$. Do đó nó không vượt quá
$$ \bigvee_{\pi \in D} \lVert \xi = \pi \rVert \wedge \lVert \xi \in \tau \rVert \le \bigvee_{\pi \in D} \lVert \xi = \pi \rVert \wedge \lVert \pi \in \tau \rVert = \lVert \xi \in \chi_\tau \rVert . $$
Vậy $c \le \lVert \tau \subseteq \chi_\tau \rVert$, và khẳng định đúng. Vì $(\chi_\tau, 1) \in \Pi$, ta được $\lVert \tau \subseteq \sigma \rVert \le \lVert \tau \in \Pi \rVert$. Vậy câu “$\Pi$ chứa mọi tập con của $\sigma$” có giá trị $1$, và tiên đề tách cho tập gồm đúng các tập con đó.

*Tiên đề vô hạn.* Câu “tập $x$ là quy nạp” (@def:zfc-inductive) có thể được viết chỉ bằng các lượng từ bị chặn. Theo @lem:fpax-check, câu “$\check{\omega}$ là quy nạp” có giá trị $1$.

*Tiên đề thay thế.* Ta chỉ ra nhiều hơn thế. Với một tên $\sigma$ và một công thức $\varphi(x, y)$, có một tên $\kappa$ với
$$ \lVert \forall x \in \sigma\, \bigl( \exists y\, \varphi(x, y) \to \exists y \in \kappa\ \varphi(x, y) \bigr) \rVert = 1 . $$
Cho $\pi \in \operatorname{dom}(\sigma)$. Các giá trị $\lVert \varphi(\pi, \tau) \rVert$, với mọi tên $\tau$, tạo thành một tập con $S_\pi$ của $\mathbb{B}$. Với mỗi $v \in S_\pi$, có một số thứ tự nhỏ nhất $\alpha(\pi, v)$ sao cho một tên nào đó có tầng $\alpha(\pi, v)$ cho giá trị này. Theo tiên đề thay thế trong $\mathbf{V}$, các số thứ tự $\alpha(\pi, v)$ tạo thành một tập. Cho $\alpha^*$ là một số thứ tự lớn hơn mọi số thứ tự đó. Các tên có tầng không vượt quá $\alpha^*$ tạo thành một tập, theo phép đệ quy trên tầng. Cho $\kappa$ là tập mọi cặp $(\tau, 1)$ với $\tau$ như vậy. Khi đó mọi giá trị trong $S_\pi$ đều xuất hiện với các tên trong $\operatorname{dom}(\kappa)$. Vậy $\exists y\, \varphi(\pi, y)$ và $\exists y \in \kappa\ \varphi(\pi, y)$ có cùng giá trị $\bigvee S_\pi$, theo @lem:fpax-bounded, và từ đó suy ra khẳng định. Nếu $\varphi$ là một hàm trên $\sigma$, thì tập các giá trị của hàm này là một tập con của $\kappa$, và tiên đề tách cho tập đó.

*Tiên đề chính quy.* Giả sử $c$ là một giá trị khác $0$ của phát biểu “$\sigma$ có một phần tử, và không có phần tử nào của $\sigma$ rời với $\sigma$”. Trong số các tên $\pi$ với $c \wedge \lVert \pi \in \sigma \rVert \ne 0$ có một tên có tầng nhỏ nhất. Một phần tử của $\pi$ thuộc $\sigma$ sẽ cho một tên có tầng nhỏ hơn với cùng tính chất. Các chi tiết là @exr:fpax-foundation.

*Tiên đề chọn.* Cho $\sigma$ là một tên. Theo tiên đề chọn trong $\mathbf{V}$, có một số thứ tự $\lambda$ và một hàm $h$ từ $\lambda$ lên $\operatorname{dom}(\sigma)$; nếu $\sigma$ rỗng thì không có gì phải làm. Với các tên $\pi, \rho$, cho $\operatorname{op}(\pi, \rho)$ là tên của cặp có thứ tự, được dựng bằng cách dùng phép lấy cặp ba lần. Đặt $f = \{(\operatorname{op}(\check{\alpha}, h(\alpha)), 1) : \alpha < \lambda\}$. Khi đó câu “$f$ là một hàm trên $\check{\lambda}$” có giá trị $1$. Thật vậy, $\lVert \check{\alpha} = \check{\beta} \rVert = 0$ với $\alpha \ne \beta$, theo @lem:fpax-check. Mỗi $\pi \in \operatorname{dom}(\sigma)$ là một $h(\alpha)$ nào đó, nên câu “$\pi$ thuộc tập giá trị của $f$” có giá trị $1$. Theo cùng bổ đề đó, câu “$\check{\lambda}$ là một số thứ tự” có giá trị $1$. Vậy câu “mỗi tập là một tập con của ảnh của một số thứ tự qua một hàm” có giá trị $1$. Câu này kéo theo tiên đề chọn, theo các tiên đề ở trên: cho $x$ là một tập các tập khác rỗng, và cho $f$ là một ánh xạ từ một số thứ tự lên một tập nhận $\bigcup x$ làm tập con. Khi đó, trong mỗi $y \in x$, chọn phần tử $f(\alpha)$ với $\alpha$ nhỏ nhất sao cho $f(\alpha) \in y$.
:::

::: example ex:fpax-separation (Tên của một tập được tách ra)
Ở đầu mục này, ta đã tìm được $\rho = \{(\emptyset, a), (\check{1}, b)\}$ cho tập mọi $x \in \tau$ với $x \ne \sigma$. Đây chính là @eq:fpax-separation. Để kiểm tra, hãy tính $\lVert \sigma \in \rho \rVert = (a \wedge \lVert \sigma = \emptyset \rVert) \vee (b \wedge \lVert \sigma = \check{1} \rVert) = (a \wedge b) \vee (b \wedge a) = 0$. Nhưng $\sigma \in \tau$ có giá trị $b$. Công thức $x \ne \sigma$ đã loại $\sigma$ ra.
:::

## Có phải lúc nào cũng có một nhân chứng không?

Một cận trên nhỏ nhất có thể lớn hơn mỗi phần tử của họ đang xét. Vậy từ $\lVert \exists x\, \varphi(x) \rVert = 1$ chưa suy ra ngay rằng có một tên $\tau$ với $\lVert \varphi(\tau) \rVert = 1$. Nhưng vì ta xét tất cả các tên, luôn có một tên $\tau$ như vậy.

::: lemma lem:fpax-maximum (Nguyên lý cực đại)
Với mỗi công thức $\varphi(x)$, trong đó có thể có các tên, có một $\mathbb{B}$-tên $\tau$ với $\lVert \varphi(\tau) \rVert = \lVert \exists x\, \varphi(x) \rVert$.
:::

Ý tưởng là cắt cận trên nhỏ nhất này thành các mẩu rời nhau, lấy một tên tốt cho mỗi mẩu, rồi dán các tên lại với nhau. Chứng minh là @exr:fpax-maximum, và nó dùng tiên đề chọn trong $\mathbf{V}$. Ta không cần bổ đề này cho ZFC hay cho CH. Mục 5.7 có cùng nguyên lý cho quan hệ $\Vdash$.

::: check chk:fpax-bvm-zfc
1. Quy tắc nào của hệ suy dẫn dùng việc $\lVert \neg \neg \varphi \rVert = \lVert \varphi \rVert$? Với một đại số không có luật này, ta sẽ mất gì?
2. Cho $\sigma = \{(\emptyset, a)\}$. Liệt kê bốn tên $\chi: \operatorname{dom}(\sigma) \to \mathbb{B}$ trên đại số $\{0, a, b, 1\}$. Với những tên nào trong số đó thì $\lVert \chi \subseteq \sigma \rVert = 1$?
3. Trong chứng minh cho tiên đề thay thế, vì sao ta lấy số thứ tự nhỏ nhất chứ không lấy một tên?
4. Một sinh viên nói: “@cor:fpax-independence chứng minh rằng ZFC phi mâu thuẫn, vì $\lVert \bot \rVert = 0 \ne 1$.” Câu này sai ở đâu?
:::
