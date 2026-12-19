---
title: Thực hành suy dẫn
source: content/F2-logic/06-first-order-deduction/04-fnd-practice.md
source_hash: "7326ed1c"
translator: agent
reviewed_by: ""
---

Việc tìm một phép suy dẫn từ dưới lên, như trong @sec:pnd-and-implies, được mở rộng cho các lượng từ. Để suy dẫn $\forall x \, \varphi$, hãy suy dẫn $\varphi$ mà không có giả thiết mở nào trong đó $x$ tự do; nếu cần thì đổi tên $x$ trước. Để suy dẫn $\exists x \, \varphi$, hãy tìm một nhân chứng $t$ và suy dẫn $\varphi[t/x]$. Một giả thiết $\exists x \, \varphi$ nên được dùng sớm, bằng ${\exists}\mathrm{E}$, để nhân chứng của nó có sẵn trong phần còn lại của phép suy dẫn. Một giả thiết $\forall x \, \varphi$ được dùng muộn, bằng ${\forall}\mathrm{E}$ với các hạng thức mà mục tiêu cần.

## Các luật phủ định

F1 đã chứng minh các luật cho một phép phủ định đứng trước một lượng từ bằng nghĩa của các lượng từ (@prop:negate-forall, @prop:negate-exists). Ở đây chúng là các công thức suy dẫn được.

::: proposition prop:fnd-quantifier-negation (Phủ định của lượng từ)
Với mỗi công thức $\varphi$ và mỗi biến $x$:

1. $\neg \forall x \, \varphi \vdash \exists x \, \neg \varphi$;
2. $\exists x \, \neg \varphi \vdash \neg \forall x \, \varphi$;
3. $\neg \exists x \, \varphi \vdash \forall x \, \neg \varphi$;
4. $\forall x \, \neg \varphi \vdash \neg \exists x \, \varphi$.

Các phần 2, 3 và 4 có phép suy dẫn không dùng RAA.
:::

::: proof
Với phần 3, giả sử $\varphi$ với nhãn 1. Khi đó ${\exists}\mathrm{I}$ với hạng thức $x$ cho $\exists x \, \varphi$, điều này mâu thuẫn với $\neg \exists x \, \varphi$:
$$ \dfrac{\dfrac{\dfrac{\neg \exists x \, \varphi \qquad \dfrac{[\varphi]^1}{\exists x \, \varphi}\ {\exists}\mathrm{I}}{\bot}\ {\to}\mathrm{E}}{\neg \varphi}\ {\to}\mathrm{I}^1}{\forall x \, \neg \varphi}\ {\forall}\mathrm{I} $$
Tại ${\forall}\mathrm{I}$ giả thiết mở là $\neg \exists x \, \varphi$, trong đó $x$ bị ràng buộc. Phần 1 dùng cùng ý tưởng với RAA hai lần. Giả sử $\neg \exists x \, \neg \varphi$ với nhãn 2, và suy dẫn $\varphi$ bằng RAA từ giả thiết $\neg \varphi$ với nhãn 1:
$$ \dfrac{\dfrac{\neg \forall x \, \varphi \qquad \dfrac{\dfrac{\dfrac{[\neg \exists x \, \neg \varphi]^2 \qquad \dfrac{[\neg \varphi]^1}{\exists x \, \neg \varphi}\ {\exists}\mathrm{I}}{\bot}\ {\to}\mathrm{E}}{\varphi}\ \mathrm{RAA}^1}{\forall x \, \varphi}\ {\forall}\mathrm{I}}{\bot}\ {\to}\mathrm{E}}{\exists x \, \neg \varphi}\ \mathrm{RAA}^2 $$
Tại ${\forall}\mathrm{I}$ các giả thiết mở của tiền đề là $\neg \exists x \, \neg \varphi$, được $\mathrm{RAA}^2$ rút bỏ về sau, và không có gì khác, vì $\mathrm{RAA}^1$ đã rút bỏ $\neg \varphi$. Biến $x$ bị ràng buộc trong $\neg \exists x \, \neg \varphi$. Các phần 2 và 4 là @exr:fnd-negation-laws.
:::

::: lean prop:fnd-quantifier-negation
:::

## Đổi chỗ các lượng từ

::: proposition prop:fnd-exchange (Đổi chỗ các lượng từ)
Với mỗi công thức $\varphi$ và mọi biến $x$ và $y$, $\exists x \, \forall y \, \varphi \vdash \forall y \, \exists x \, \varphi$.
:::

::: proof
Dùng giả thiết sớm, bằng ${\exists}\mathrm{E}$ với biến riêng $x$:
$$ \dfrac{\dfrac{\exists x \, \forall y \, \varphi \qquad \dfrac{\dfrac{[\forall y \, \varphi]^1}{\varphi}\ {\forall}\mathrm{E}}{\exists x \, \varphi}\ {\exists}\mathrm{I}}{\exists x \, \varphi}\ {\exists}\mathrm{E}^1}{\forall y \, \exists x \, \varphi} \ {\forall}\mathrm{I} $$
Các bước ${\forall}\mathrm{E}$ và ${\exists}\mathrm{I}$ dùng các hạng thức $y$ và $x$. Tại ${\exists}\mathrm{E}$, $x$ bị ràng buộc trong kết luận $\exists x \, \varphi$, và phép suy dẫn phụ không có giả thiết mở nào khác. Tại ${\forall}\mathrm{I}$, $y$ bị ràng buộc trong giả thiết mở $\exists x \, \forall y \, \varphi$.
:::

::: lean prop:fnd-exchange
:::

Chiều ngược lại $\forall y \, \exists x \, \varphi \vdash \exists x \, \forall y \, \varphi$ không đúng với $\varphi = R(x, y)$. Hãy thử suy dẫn nó. Từ giả thiết, ${\forall}\mathrm{E}$ với $y$ cho $\exists x \, R(x, y)$, và ${\exists}\mathrm{E}$ cho giả thiết $R(x, y)$. Để đạt tới $\forall y \, R(x, y)$, bước ${\forall}\mathrm{I}$ trên $y$ sẽ cần một giả thiết trong đó $y$ không tự do, và $R(x, y)$ không phải là giả thiết như vậy. Nhân chứng $x$ phụ thuộc vào $y$. Một lần tìm thất bại không chứng minh được gì, nhưng cấu trúc của @fig:fnd-exchange thì có: theo định lý đúng đắn của @sec:fnd-soundness, không có phép suy dẫn nào.

::: figure fig:fnd-exchange {fig=f2-fnd-exchange width=0.8}
Một cấu trúc có hai phần tử $a$ và $b$, trong đó $R$ là quan hệ bằng nhau: mỗi phần tử có một mũi tên tới chính nó và không có mũi tên nào tới phần tử kia. Mỗi $y$ có một $x$ với $R(x, y)$, cụ thể là $x = y$, nên $\forall y \, \exists x \, R(x, y)$ đúng. Không có $x$ nào có $R(x, y)$ với cả hai giá trị của $y$, nên $\exists x \, \forall y \, R(x, y)$ sai.
:::

## Công thức người uống rượu

::: proposition prop:fnd-drinker (Công thức người uống rượu)
Với mỗi ký hiệu quan hệ một ngôi $D$, $\vdash \exists x \, (D(x) \to \forall y \, D(y))$.
:::

Đọc $D(x)$ là “$x$ uống rượu”, với miền là những người trong một quán rượu. Công thức nói rằng có một người sao cho nếu người này uống rượu thì mọi người đều uống rượu. Nghe có vẻ sai, nhưng nó hằng đúng logic, và phép suy dẫn cho thấy vì sao.

::: proof
Theo luật bài trung (@prop:pnd-excluded-middle), $\vdash \forall y \, D(y) \vee \neg \forall y \, D(y)$, và ${\vee}\mathrm{E}$ chia chứng minh thành hai trường hợp của @fig:fnd-drinker. Nếu $\forall y \, D(y)$ đúng, mỗi người đều là một nhân chứng: ${\to}\mathrm{I}$ cho $D(x) \to \forall y \, D(y)$ mà không rút bỏ giả thiết nào, và ${\exists}\mathrm{I}$ dùng hạng thức $x$. Nếu $\neg \forall y \, D(y)$ đúng, phần 1 của @prop:fnd-quantifier-negation cho $\exists y \, \neg D(y)$, và ${\exists}\mathrm{E}$ lấy một người $y$ không uống rượu. Với $y$ này, giả thiết $D(y)$ cho $\bot$ rồi cho $\forall y \, D(y)$ bằng ${\bot}\mathrm{E}$, nên ${\to}\mathrm{I}$ cho $D(y) \to \forall y \, D(y)$ và ${\exists}\mathrm{I}$ dùng hạng thức $y$. Tại ${\exists}\mathrm{E}$, $y$ bị ràng buộc trong kết luận, và giả thiết mở khác duy nhất của phép suy dẫn phụ được ${\to}\mathrm{I}$ rút bỏ.
:::

::: lean prop:fnd-drinker
:::

::: figure fig:fnd-drinker {fig=f2-fnd-drinker width=0.95}
Hai trường hợp của phép suy dẫn người uống rượu. Bên trái: nếu mọi người đều uống rượu, lấy một $x$ bất kỳ. Bên phải: nếu không phải mọi người đều uống rượu, lấy một $y$ không uống rượu; khi đó $D(y)$ sai, và phép kéo theo đúng. Bước được đánh dấu (1) là phần 1 của @prop:fnd-quantifier-negation. Bước ${\vee}\mathrm{E}$ ở dưới, với luật bài trung cho $\forall y \, D(y)$, nối hai cây lại.
:::

Phép suy dẫn không chỉ ra tên một người uống rượu. Nhân chứng là $x$ trong một trường hợp và $y$ trong trường hợp kia, và ta không biết được trường hợp nào xảy ra. Chứng minh này dùng RAA hai lần, bên trong luật bài trung và bên trong phần 1 của @prop:fnd-quantifier-negation, và @exr:fnd-drinker-intuitionistic chỉ ra rằng không phép suy dẫn nào có thể thiếu nó. Vì miền không rỗng, trường hợp thứ nhất có một phần tử để lấy.

## Một phép suy dẫn từ các tiên đề của nhóm

Một phép suy dẫn có thể dùng các tiên đề làm giả thiết mở. Lấy ngôn ngữ $\{\cdot, e\}$ với một ký hiệu hàm hai ngôi và một ký hiệu hằng, và các tiên đề của nhóm:

- (G1) $\forall x \, \forall y \, \forall z \, ((x \cdot y) \cdot z = x \cdot (y \cdot z))$;
- (G2) $\forall x \, (x \cdot e = x \wedge e \cdot x = x)$;
- (G3) $\forall x \, \exists y \, (x \cdot y = e \wedge y \cdot x = e)$.

::: proposition prop:fnd-group-identity (Phần tử đơn vị là duy nhất)
$\mathrm{G2} \vdash \forall y \, (\forall x \, (y \cdot x = x) \to y = e)$.
:::

::: proof
Trong F1 chứng minh chỉ có một dòng: $y = y \cdot e = e$. Dưới dạng một phép suy dẫn:
$$ \dfrac{\dfrac{\dfrac{\dfrac{\dfrac{\mathrm{G2}}{y \cdot e = y \wedge e \cdot y = y}\ {\forall}\mathrm{E}}{y \cdot e = y}\ {\wedge}\mathrm{E} \qquad \dfrac{[\forall x \, (y \cdot x = x)]^1}{y \cdot e = e}\ {\forall}\mathrm{E}}{y = e}\ {=}\mathrm{E}}{\forall x \, (y \cdot x = x) \to y = e}\ {\to}\mathrm{I}^1}{\forall y \, (\forall x \, (y \cdot x = x) \to y = e)}\ {\forall}\mathrm{I} $$
Hai bước ${\forall}\mathrm{E}$ dùng các hạng thức $y$ và $e$. Bước ${=}\mathrm{E}$ có $t = y \cdot e$, $u = y$ và $\varphi$ là công thức $x = e$, để $\varphi[t/x]$ là $y \cdot e = e$ và $\varphi[u/x]$ là $y = e$. Tại ${\forall}\mathrm{I}$ giả thiết mở là câu G2.
:::

::: lean prop:fnd-group-identity
:::

Phép suy dẫn chỉ dùng G2, và trong G2 chỉ dùng phần $x \cdot e = x$. Một phép suy dẫn cho thấy chính xác một chứng minh cần những tiên đề nào. @exr:fnd-inverse-unique suy dẫn theo cùng cách rằng phần tử nghịch đảo là duy nhất.

## Đổi tên

Tên của một biến ràng buộc không quan trọng, và các quy tắc có thể cho thấy điều đó.

::: proposition prop:fnd-renaming (Đổi tên biến ràng buộc)
Cho $y$ là một biến không xuất hiện trong $\varphi$. Khi đó $\forall x \, \varphi \vdash \forall y \, \varphi[y/x]$ và $\forall y \, \varphi[y/x] \vdash \forall x \, \varphi$, và điều tương tự đúng với $\exists$.
:::

Chẳng hạn, $\forall x \, P(x) \vdash \forall y \, P(y)$ bằng ${\forall}\mathrm{E}$ với hạng thức $y$ rồi ${\forall}\mathrm{I}$ trên $y$. Chứng minh của trường hợp tổng quát là @exr:fnd-renaming. Với @prop:fnd-renaming và @prop:pnd-move-assumption, một biến ràng buộc có thể được đổi tên bên trong một công thức, nên các điều kiện “thế được” của ${\forall}\mathrm{E}$, ${\exists}\mathrm{I}$ và ${=}\mathrm{E}$ không tốn gì: đổi tên trước, rồi thế.

::: check chk:fnd-practice
1. Suy dẫn $\forall x \, \forall y \, R(x, y) \vdash \forall x \, R(x, x)$ và $\exists x \, R(x, x) \vdash \exists x \, \exists y \, R(x, y)$.
2. Trong phép suy dẫn của phần 1 của @prop:fnd-quantifier-negation, giả thiết $[\neg \varphi]^1$ có $x$ tự do. Vì sao bước ${\forall}\mathrm{I}$ thỏa điều kiện của nó?
3. Tiên đề nào và bước nào của phép suy dẫn của @prop:fnd-group-identity sẽ thay đổi nếu G2 được thay bằng $\forall x \, (x \cdot e = x)$?
:::
