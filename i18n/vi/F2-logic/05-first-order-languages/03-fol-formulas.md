---
title: "Công thức, biến tự do và biến ràng buộc"
source: content/F2-logic/05-first-order-languages/03-fol-formulas.md
source_hash: "c33b3d25"
translator: agent
reviewed_by: ""
---

Hạng thức gọi tên đối tượng. Công thức phát biểu về chúng. Các công thức đơn giản nhất nói rằng hai hạng thức bằng nhau hoặc một quan hệ đúng giữa các hạng thức. Các phép nối của Chương 1 và hai lượng từ dựng phần còn lại. Mục này định nghĩa công thức, chứng minh rằng mỗi công thức đọc được theo đúng một cách, và chia các biến của một công thức thành các biến tự do và các biến ràng buộc.

## Công thức

::: definition def:fol-formula (Công thức bậc nhất)
Cho $\mathcal{L}$ là một ngôn ngữ. Một *công thức nguyên tử* của $\mathcal{L}$ là một xâu có một trong các dạng sau:

1. $\bot$;
2. $= t_1 t_2$ với các hạng thức $t_1$ và $t_2$ của $\mathcal{L}$;
3. $R t_1 \cdots t_n$ với một ký hiệu quan hệ $n$ ngôi $R$ của $\mathcal{L}$ và các hạng thức $t_1, \dots, t_n$ của $\mathcal{L}$.

Một *dãy cấu tạo công thức* là một dãy hữu hạn các xâu $\sigma_1, \dots, \sigma_m$ trong đó mỗi $\sigma_k$ là nguyên tử, $\neg \sigma_i$, $(\sigma_i \circ \sigma_j)$ với một phép nối hai ngôi $\circ$, $\forall x \, \sigma_i$ hoặc $\exists x \, \sigma_i$, với $i, j < k$. Một **công thức bậc nhất** của $\mathcal{L}$, hay một công thức, là xâu cuối cùng của một dãy cấu tạo công thức nào đó.
:::

::: lean def:fol-formula
:::

Vậy các công thức được dựng như các công thức mệnh đề của @def:plf-formula, với hai thay đổi. Các công thức nguyên tử giờ là các xâu hạng thức có một ký hiệu quan hệ hoặc $=$ ở trước, thay cho các biến mệnh đề. Và có hai quy tắc mới: nếu $\varphi$ là một công thức và $x$ là một biến, thì $\forall x \, \varphi$ và $\exists x \, \varphi$ là công thức. Lượng từ $\forall x$ được đọc là “với mỗi $x$”, và $\exists x$ được đọc là “có một $x$ sao cho”, như trong F1 (@def:universal-quantifier, @def:existential-quantifier). Lưu ý rằng $\forall x \, \varphi$ là một công thức với mỗi $\varphi$, kể cả khi $x$ không xuất hiện trong $\varphi$.

Như với hạng thức, ta viết các công thức nguyên tử theo ký pháp thông thường: $t_1 = t_2$ cho $= t_1 t_2$, $R(t_1, \dots, t_n)$ cho $R t_1 \cdots t_n$, và $t_1 < t_2$ cho một ký hiệu quan hệ hai ngôi không phải là chữ cái. Ta bỏ các dấu ngoặc ngoài cùng, như ở Chương 1. Ta đặt dấu ngoặc quanh một công thức nguyên tử viết theo ký pháp thông thường khi nó đứng sau $\neg$ hoặc một lượng từ, và viết $\neg (x = y)$ và $\forall x \, (x < y)$, để người đọc thấy công thức nguyên tử kết thúc ở đâu.

::: example ex:fol-formulas (Các công thức của số học)
Trong $\mathcal{L}_{\mathrm{ar}}$ xâu chính thức $\forall x \, \exists y \, {<} x y$ là một công thức, nhờ dãy cấu tạo ${<} x y$, $\exists y \, {<} x y$, $\forall x \, \exists y \, {<} x y$. Trong ký pháp thông thường nó là $\forall x \, \exists y \, (x < y)$. Công thức
$$
\forall x \, \forall y \, (x \cdot y = 0 \to (x = 0 \vee y = 0))
$$
nói rằng một tích bằng $0$ chỉ khi một thừa số bằng $0$. Các xâu $x + y$, $\forall x$, $\exists 0 \, (0 = 0)$ và $S(x < y)$ không phải là công thức. Xâu thứ nhất là một hạng thức, xâu thứ hai không có thân, xâu thứ ba lượng hóa một ký hiệu hằng, và xâu thứ tư áp dụng một ký hiệu hàm cho một công thức.
:::

## Tính đọc duy nhất của công thức

Một công thức phải được đọc theo đúng một cách, để các định nghĩa bằng đệ quy ở các mục sau có nghĩa. Chứng minh dùng tính đọc duy nhất của hạng thức cho các công thức nguyên tử, và một phép quy nạp trực tiếp cho phần còn lại.

::: proposition prop:fol-formula-readability (Tính đọc duy nhất của công thức)
1. Nếu một công thức là một đoạn đầu của một công thức khác, thì hai công thức bằng nhau.
2. Mỗi công thức có đúng một trong các dạng: nguyên tử, $\neg \psi$, $(\psi \circ \chi)$, $\forall x \, \psi$ hoặc $\exists x \, \psi$. Các công thức $\psi$ và $\chi$, phép nối $\circ$ và biến $x$ được xác định bởi công thức, và các hạng thức và ký hiệu của một công thức nguyên tử cũng vậy.
:::

::: proof
1. Cho $\varphi$ là một đoạn đầu của $\psi$. Ta dùng quy nạp mạnh theo độ dài của $\varphi$, xâu ngắn hơn. Hai xâu bắt đầu bằng cùng một ký hiệu, và theo định nghĩa ký hiệu đầu quyết định dạng.

   - Nếu đó là $\bot$, thì $\varphi = \psi = \bot$.
   - Nếu đó là một ký hiệu quan hệ $R$, thì $\varphi = R t_1 \cdots t_n$ và $\psi = R u_1 \cdots u_n$, và một trong hai hạng thức $t_1$ và $u_1$ là một đoạn đầu của hạng thức kia. Vậy $t_1 = u_1$ theo @cor:fol-term-no-prefix, và theo cùng cách $t_2 = u_2$, cho tới $t_n = u_n$. Vậy $\varphi = \psi$. Ký hiệu $=$ là trường hợp $n = 2$.
   - Nếu đó là $\neg$, thì $\varphi = \neg \varphi'$ và $\psi = \neg \psi'$, và $\varphi'$ là một đoạn đầu của $\psi'$ và ngắn hơn $\varphi$. Theo giả thiết quy nạp $\varphi' = \psi'$.
   - Nếu đó là một lượng từ, thì ký hiệu thứ hai của cả hai xâu là cùng một biến $x$, và lập luận giống như với $\neg$.
   - Nếu đó là $($, thì $\varphi = (\varphi_1 \circ \varphi_2)$ và $\psi = (\psi_1 \circ' \psi_2)$. Một trong hai công thức $\varphi_1$ và $\psi_1$ là một đoạn đầu của công thức kia, và công thức ngắn hơn thì ngắn hơn $\varphi$. Theo giả thiết quy nạp, áp dụng cho công thức ngắn hơn, $\varphi_1 = \psi_1$. Vậy $\circ = \circ'$, và $\varphi_2 )$ là một đoạn đầu của $\psi_2 )$. Khi đó một trong hai công thức $\varphi_2$ và $\psi_2$ là một đoạn đầu của công thức kia, và như trên $\varphi_2 = \psi_2$.

2. Ký hiệu đầu quyết định dạng. Các phần được xác định bằng cùng các bước như ở phần 1. Nếu $(\varphi_1 \circ \varphi_2) = (\psi_1 \circ' \psi_2)$, thì một trong hai công thức $\varphi_1$ và $\psi_1$ là một đoạn đầu của công thức kia, nên chúng bằng nhau theo phần 1, và phần còn lại suy ra.
:::

Vậy mỗi công thức có một cây cấu tạo, và các định nghĩa bằng đệ quy theo công thức dùng được, với chứng minh của @thm:plf-recursion-formulas. Các công thức con của một công thức được định nghĩa như trong @def:plf-subformula, với mệnh đề mới $\operatorname{Sub}(\forall x \, \psi) = \{\forall x \, \psi\} \cup \operatorname{Sub}(\psi)$, và tương tự cho $\exists$. *Độ sâu lượng từ* $\operatorname{qd}(\varphi)$ là $0$ với một công thức nguyên tử, là $\operatorname{qd}(\psi) + 1$ với $\forall x \, \psi$ và $\exists x \, \psi$, và các phép nối không làm nó thay đổi: $\operatorname{qd}(\neg \psi) = \operatorname{qd}(\psi)$ và $\operatorname{qd}((\psi \circ \chi)) = \max(\operatorname{qd}(\psi), \operatorname{qd}(\chi))$. Quy nạp theo công thức chứng minh một khẳng định về mọi công thức từ trường hợp nguyên tử và một bước cho mỗi phép nối và mỗi lượng từ.

## Xuất hiện tự do và xuất hiện ràng buộc

Trong $\forall x \, (x < y)$ các biến $x$ và $y$ đóng các vai trò khác nhau. Công thức nói điều gì đó về $y$: rằng mỗi phần tử đều nằm dưới $y$. Nó không nói gì về một $x$ cụ thể, và $\forall z \, (z < y)$ nói cùng điều đó. F1 gọi $x$ ở đây là một [[bound-variable|biến ràng buộc]]. Trong một công thức, một biến có thể xuất hiện nhiều lần, và cùng một biến có thể bị ràng buộc ở chỗ này và không bị ràng buộc ở chỗ khác, nên ta phân loại các lần xuất hiện, không phân loại các biến.

::: definition def:fol-free-occurrence (Xuất hiện tự do và xuất hiện ràng buộc)
Một lần xuất hiện của một lượng từ $\forall x$ hoặc $\exists x$ trong một công thức $\varphi$ mở đầu một công thức con $\forall x \, \psi$ hoặc $\exists x \, \psi$ của $\varphi$, và $\psi$ là *phạm vi* của lần xuất hiện này. Một lần xuất hiện của một biến $x$ trong $\varphi$ là *ràng buộc* khi nó nằm trong một công thức con $\forall x \, \psi$ hoặc $\exists x \, \psi$ của $\varphi$, với cùng biến $x$. Nếu không, nó là một **xuất hiện tự do**. Tập $\operatorname{FV}(\varphi)$ là tập các biến có một xuất hiện tự do trong $\varphi$.
:::

Theo định nghĩa này, chính $x$ ngay sau $\forall$ cũng là ràng buộc. Một lần xuất hiện của $x$ trong một hạng thức $t$ là tự do trong các công thức nguyên tử chứa $t$, vì một công thức nguyên tử không có lượng từ. Tập $\operatorname{FV}$ có một phép đệ quy, mà các chứng minh và các chương trình dùng tới.

::: lemma lem:fol-free-variables (Các biến tự do bằng đệ quy)
Với các công thức nguyên tử, $\operatorname{FV}(\bot) = \varnothing$, $\operatorname{FV}(t_1 = t_2) = \operatorname{var}(t_1) \cup \operatorname{var}(t_2)$ và $\operatorname{FV}(R(t_1, \dots, t_n)) = \operatorname{var}(t_1) \cup \dots \cup \operatorname{var}(t_n)$. Với các dạng khác,
$$
\operatorname{FV}(\neg \psi) = \operatorname{FV}(\psi), \quad \operatorname{FV}((\psi \circ \chi)) = \operatorname{FV}(\psi) \cup \operatorname{FV}(\chi), \quad \operatorname{FV}(\forall x \, \psi) = \operatorname{FV}(\exists x \, \psi) = \operatorname{FV}(\psi) \setminus \{x\} .
$$
:::

::: proof
Một công thức nguyên tử không có lượng từ, nên mỗi lần xuất hiện của một biến trong nó là tự do. Các công thức con của $\neg \psi$ khác chính $\neg \psi$ là các công thức con của $\psi$, và $\neg \psi$ không bắt đầu bằng lượng từ, nên một lần xuất hiện trong $\psi$ là tự do trong $\neg \psi$ đúng khi nó tự do trong $\psi$. Điều này cũng đúng với $(\psi \circ \chi)$. Trong $\forall x \, \psi$ mỗi lần xuất hiện của $x$ nằm trong công thức con $\forall x \, \psi$, nên nó là ràng buộc. Một lần xuất hiện của một biến $y \neq x$ nằm trong một công thức con $\forall y \, \theta$ của $\forall x \, \psi$ đúng khi nó nằm trong một công thức con như vậy của $\psi$.
:::

::: definition def:fol-sentence (Câu)
Một **câu** là một công thức không có xuất hiện tự do nào của một biến, tức là một công thức $\sigma$ với $\operatorname{FV}(\sigma) = \varnothing$.
:::

::: lean def:fol-sentence
:::

Câu $\forall x \, \exists y \, (x < y)$ đưa ra một khẳng định về một cấu trúc, đúng hoặc sai. Công thức $\exists y \, (x < y)$ đưa ra một khẳng định về một phần tử $x$, và nó đúng với một số phần tử và sai với các phần tử khác. Theo cách này, một công thức có biến tự do đóng vai một vị từ của F1, và một câu đóng vai một mệnh đề.

::: example ex:fol-free-bound (Một biến vừa tự do vừa ràng buộc)
Cho $\varphi$ là $\forall x \, R(x, y) \to \exists y \, R(x, y)$, trong ngôn ngữ $\{c, f, R\}$. Chữ $x$ đầu tiên sau $\forall$ và chữ $x$ trong $R(x, y)$ ở phần thứ nhất là ràng buộc. Chữ $y$ ở phần thứ nhất là tự do. Ở phần thứ hai chữ $y$ sau $\exists$ và chữ $y$ trong $R(x, y)$ là ràng buộc, còn $x$ là tự do. Vậy $\operatorname{FV}(\varphi) = \{x, y\}$, và cả hai biến cũng có các xuất hiện ràng buộc. @fig:fol-free-bound đánh dấu từng lần xuất hiện.
:::

::: figure fig:fol-free-bound {fig=f2-fol-free-bound width=0.9}
Công thức $\forall x \, R(x, y) \to \exists y \, R(x, y)$ với các lần xuất hiện của biến. Một cung nối mỗi xuất hiện ràng buộc với lượng từ ràng buộc nó. Các xuất hiện tự do, $y$ ở phần thứ nhất và $x$ ở phần thứ hai, không có cung.
:::

Một công thức như trong @ex:fol-free-bound là hợp lệ nhưng khó đọc. Khi viết công thức, ta cố dùng mỗi biến hoặc chỉ tự do hoặc chỉ ràng buộc, và ràng buộc mỗi biến một lần. @prop:fol-renaming chỉ ra rằng một biến ràng buộc luôn đổi tên được, nên việc này không tốn gì.

Ta viết $\varphi(x_1, \dots, x_n)$ cho một công thức $\varphi$ để chỉ ra rằng $\operatorname{FV}(\varphi) \subseteq \{x_1, \dots, x_n\}$, với các biến phân biệt $x_1, \dots, x_n$. Ký pháp này không khẳng định rằng mỗi $x_i$ xuất hiện tự do trong $\varphi$. Trong gói examples/F2/fol, hàm `FreeVars` tính $\operatorname{FV}(\varphi)$ bằng phép đệ quy của @lem:fol-free-variables, và với công thức của @ex:fol-free-bound nó trả về danh sách $y, x$, theo thứ tự của xuất hiện tự do đầu tiên.

::: check chk:fol-formulas
1. Hãy viết $\forall x \, (R(x, c) \to \exists y \, \neg R(f(y), x))$ ở dạng chính thức, và liệt kê các công thức con của nó.
2. Tìm $\operatorname{FV}$ của $\exists x \, (x < y) \wedge \forall y \, (y < x)$, và đánh dấu mỗi lần xuất hiện của $x$ và $y$ là tự do hay ràng buộc.
3. Công thức nào sau đây là câu: $\forall x \, (x = x)$, $\forall x \, (x = y)$, $\exists y \, \forall x \, (x = y)$, $0 < S(0)$?
:::
