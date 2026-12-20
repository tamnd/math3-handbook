---
title: Quy tắc dẫn xuất
source: content/F2-logic/03-propositional-deduction/06-pnd-derived-rules.md
source_hash: "c8571e52"
translator: agent
reviewed_by: ""
---

Cho tới giờ ta đã dựng từng phép suy dẫn riêng lẻ. Mục này chứng minh các sự kiện về mọi phép suy dẫn cùng một lúc. Ta có thể thêm giả thiết, ta có thể đặt một phép suy dẫn vào chỗ một giả thiết của một phép suy dẫn khác, và ta có thể dùng các quy tắc dẫn xuất như thể chúng là quy tắc của hệ. Công cụ là quy nạp trên phép suy dẫn.

## Quy nạp trên phép suy dẫn

::: lemma lem:pnd-induction-derivations (Quy nạp trên phép suy dẫn)
Cho $P$ là một tính chất của các phép suy dẫn. Giả sử $P$ đúng với mỗi phép suy dẫn có một nút. Giả sử thêm rằng với mỗi quy tắc, nếu $P$ đúng với các phép suy dẫn $D_1, \dots, D_k$ của các tiền đề của nó, thì $P$ đúng với phép suy dẫn mà bước 2 của @def:pnd-derivation dựng từ chúng. Khi đó $P$ đúng với mọi phép suy dẫn.
:::

::: proof
Bằng quy nạp mạnh theo số nút. Một phép suy dẫn $D$ có một nút có tính chất $P$. Một phép suy dẫn lớn hơn được dựng bằng bước 2 từ các phép suy dẫn $D_1, \dots, D_k$ có ít nút hơn, mà các phép này có $P$ theo giả thiết quy nạp, nên $D$ có $P$.
:::

::: lean lem:pnd-induction-derivations
:::

Đây là cùng nguyên lý với quy nạp trên công thức (@thm:plf-induction-formulas), và có cùng lý do: các phép suy dẫn tạo thành tập nhỏ nhất chứa các cây một nút và đóng dưới các quy tắc. Ứng dụng đầu tiên là một nhận xét về nhãn. Cho $D$ là một phép suy dẫn và $(\varphi, n)$ là một giả thiết mở của nó. Hãy gán cho mỗi lá mang cặp này nhãn $0$ thay vào đó. Bằng quy nạp trên $D$, kết quả là một phép suy dẫn có cùng kết luận, mà các giả thiết mở là các giả thiết mở của $D$ với $(\varphi, n)$ được thay bằng $(\varphi, 0)$. Điều kiện của bước 2 chỉ xét các cặp có nhãn là nhãn của quy tắc, và $0$ không bao giờ là một nhãn như vậy. Vậy, khi có ích, ta có thể giả sử rằng mọi giả thiết mở đều có nhãn $0$.

::: proposition prop:pnd-weakening (Làm yếu)
Nếu $\Gamma \vdash \varphi$ và $\Gamma \subseteq \Delta$ thì $\Delta \vdash \varphi$.
:::

::: proof
Một phép suy dẫn của $\varphi$ mà các giả thiết mở có công thức nằm trong $\Gamma$ thì có chúng nằm trong $\Delta$.
:::

::: lean prop:pnd-weakening
:::

::: proposition prop:pnd-finite-assumptions (Hữu hạn giả thiết)
Nếu $\Gamma \vdash \varphi$ thì $\Gamma_0 \vdash \varphi$ với một tập con hữu hạn $\Gamma_0$ của $\Gamma$.
:::

::: proof
Theo @lem:pnd-induction-derivations, mỗi phép suy dẫn có hữu hạn lá. Cho $\Gamma_0$ là tập các công thức của các giả thiết mở của một phép suy dẫn của $\varphi$ từ $\Gamma$.
:::

::: lean prop:pnd-finite-assumptions
:::

@prop:pnd-finite-assumptions không có đối ứng nào dễ như vậy về phía các bảng. Mệnh đề “nếu $\Gamma \models \varphi$ thì $\Gamma_0 \models \varphi$ với một $\Gamma_0 \subseteq \Gamma$ hữu hạn” là định lý compact của Chương 4, và chứng minh của nó ở đó đi qua tính đầy đủ và @prop:pnd-finite-assumptions.

## Phép cắt

::: proposition prop:pnd-cut (Phép cắt)
Nếu $\Gamma \vdash \varphi$ và $\Delta \cup \{\varphi\} \vdash \psi$ thì $\Gamma \cup \Delta \vdash \psi$.
:::

::: proof
Cho $D$ suy dẫn $\varphi$ từ $\Gamma$, với mọi giả thiết mở có nhãn $0$, và cho $E$ suy dẫn $\psi$ từ $\Delta \cup \{\varphi\}$. Hãy thay mỗi lá mở của $E$ có công thức $\varphi$ bằng một bản sao của $D$, như trong @fig:pnd-cut. Ta chứng minh bằng quy nạp trên $E$ rằng kết quả $E'$ là một phép suy dẫn của $\psi$, mà các giả thiết mở là các giả thiết mở của $E$ trừ các lá $\varphi$, cùng với các giả thiết mở của $D$. Một lá của $E$ hoặc giữ nguyên hoặc trở thành $D$. Tại một bước của $E$, các tiền đề là các phép suy dẫn theo giả thiết quy nạp, và điều kiện của bước 2 được thỏa. Các cặp mà các bản sao của $D$ thêm vào có nhãn $0$, nên không quy tắc nào của $E$ rút bỏ chúng, và điều kiện không xét tới chúng. Các cặp còn lại là các cặp của $E$. Vậy các giả thiết mở của $E'$ có công thức nằm trong $\Gamma \cup \Delta$.
:::

::: lean prop:pnd-cut
:::

::: figure fig:pnd-cut {fig=f2-pnd-cut width=0.95}
Một phép cắt. Lá $p$ của phép suy dẫn của $p \wedge r$ từ $p$ và $r$ được thay bằng phép suy dẫn của $p$ từ $p \wedge q$. Kết quả suy dẫn $p \wedge r$ từ $p \wedge q$ và $r$.
:::

Các nhãn bên trong $D$ không gây rắc rối: chúng thuộc về các quy tắc bên trong $D$, và chúng được rút bỏ trước khi các cặp của $D$ tới được $E$. Các nhãn mở của $D$ có thể bị một quy tắc của $E$ có cùng nhãn bắt lấy, và đó là lý do chứng minh trước hết đặt chúng bằng $0$. @fig:pnd-cut cho thấy một trường hợp nhỏ. Phép suy dẫn $E'$ có thể lớn hơn $D$ và $E$ gộp lại: $D$ được sao chép một lần cho mỗi lá $\varphi$ của $E$.

::: proposition prop:pnd-move-assumption (Chuyển một giả thiết)
Với mỗi tập $\Gamma$ và mọi công thức $\varphi$ và $\psi$: $\Gamma \cup \{\varphi\} \vdash \psi$ khi và chỉ khi $\Gamma \vdash \varphi \to \psi$.
:::

::: proof
Cho $D$ suy dẫn $\psi$ từ $\Gamma \cup \{\varphi\}$. Hãy chọn một nhãn $n \geq 1$ không xuất hiện ở đâu trong $D$, và gán cho mỗi lá mở $\varphi$ nhãn $n$. Như trong nhận xét về nhãn, kết quả là một phép suy dẫn, và không quy tắc nào của nó có nhãn $n$, nên các lá này vẫn mở. Khi đó ${\to}\mathrm{I}^n$ rút bỏ tất cả chúng và cho $\varphi \to \psi$ từ $\Gamma$. Ngược lại, từ một phép suy dẫn của $\varphi \to \psi$ từ $\Gamma$ và lá mới $\varphi$, quy tắc ${\to}\mathrm{E}$ cho $\psi$ từ $\Gamma \cup \{\varphi\}$.
:::

::: lean prop:pnd-move-assumption
:::

@prop:pnd-move-assumption là đối ứng của diễn dịch ngữ nghĩa của Chương 1 (@prop:plf-semantic-deduction). Lặp lại nhiều lần, nó cho $\varphi_1, \dots, \varphi_m \vdash \psi$ khi và chỉ khi $\vdash \varphi_1 \to (\varphi_2 \to \dots (\varphi_m \to \psi) \dots)$.

## Quy tắc dẫn xuất

Một quy tắc $\dfrac{\varphi_1 \ \dots \ \varphi_k}{\varphi}$ không rút bỏ là một quy tắc dẫn xuất nếu $\varphi_1, \dots, \varphi_k \vdash \varphi$ với mỗi thể hiện. Theo @prop:pnd-cut, dùng $k$ lần, một quy tắc dẫn xuất có thể được dùng trong các phép suy dẫn như thể nó là một quy tắc của hệ: nó là cách viết tắt cho phép suy dẫn của nó. Đây là ba quy tắc như vậy, với các phép suy dẫn của @sec:pnd-or-negation và @sec:pnd-classical đứng phía sau:
$$ \dfrac{\varphi \to \psi \quad \neg \psi}{\neg \varphi}\ \mathrm{MT} \qquad \dfrac{\varphi}{\neg \neg \varphi}\ {\neg\neg}\mathrm{I} \qquad \dfrac{\neg \neg \varphi}{\varphi}\ {\neg\neg}\mathrm{E} $$
Quy tắc thứ nhất, modus tollens, là cây của @fig:pnd-opening bỏ đi hai bước cuối. Hai quy tắc đầu là trực giác, và quy tắc thứ ba cần RAA.

::: proposition prop:pnd-de-morgan (Các luật De Morgan)
Với mọi công thức $\varphi$ và $\psi$:

1. $\neg (\varphi \vee \psi) \vdash_{\mathrm{i}} \neg \varphi \wedge \neg \psi$ và $\neg \varphi \wedge \neg \psi \vdash_{\mathrm{i}} \neg (\varphi \vee \psi)$;
2. $\neg \varphi \vee \neg \psi \vdash_{\mathrm{i}} \neg (\varphi \wedge \psi)$;
3. $\neg (\varphi \wedge \psi) \vdash \neg \varphi \vee \neg \psi$.
:::

::: proof
Phần đầu của 1 là @ex:pnd-de-morgan-or. Với phần thứ hai, giả sử $[\varphi \vee \psi]^1$. Trong trường hợp $[\varphi]^2$, ${\wedge}\mathrm{E}$ cho $\neg \varphi$ từ giả thiết $\neg \varphi \wedge \neg \psi$, và ${\to}\mathrm{E}$ cho $\bot$; trường hợp $[\psi]^3$ cũng vậy. Khi đó ${\vee}\mathrm{E}^{2, 3}$ cho $\bot$, và ${\to}\mathrm{I}^1$ cho $\neg (\varphi \vee \psi)$.

Với 2, giả sử $[\varphi \wedge \psi]^1$. Trong trường hợp $[\neg \varphi]^2$, được $\varphi$ bằng ${\wedge}\mathrm{E}$ và $\bot$ bằng ${\to}\mathrm{E}$; trường hợp $[\neg \psi]^3$ cũng vậy. ${\vee}\mathrm{E}^{2, 3}$ trên $\neg \varphi \vee \neg \psi$ cho $\bot$, và ${\to}\mathrm{I}^1$ cho $\neg (\varphi \wedge \psi)$.

Với 3, giả sử $[\neg (\neg \varphi \vee \neg \psi)]^1$. Từ $[\neg \varphi]^2$ được $\neg \varphi \vee \neg \psi$ bằng ${\vee}\mathrm{I}$, rồi $\bot$ cùng với giả thiết 1, và $\varphi$ bằng $\mathrm{RAA}^2$. Tương tự, với $[\neg \psi]^3$ và $\mathrm{RAA}^3$, được $\psi$. Khi đó ${\wedge}\mathrm{I}$ cho $\varphi \wedge \psi$, và cùng với $\neg (\varphi \wedge \psi)$ quy tắc ${\to}\mathrm{E}$ cho $\bot$. Cuối cùng $\mathrm{RAA}^1$ cho $\neg \varphi \vee \neg \psi$.
:::

::: lean prop:pnd-de-morgan
:::

Phép suy dẫn cho phần 3 dùng RAA ba lần, và không thể tránh RAA: $\neg (p \wedge q) \nvdash_{\mathrm{i}} \neg p \vee \neg q$. Bảng ba giá trị của Chương 4 không cho thấy điều này, và một chứng minh dùng các mô hình Kripke của logic trực giác [@vandalen2013]. Các bảng của F1 không nhận ra sự khác biệt, vì hai vế của mỗi luật có cùng bảng (@prop:de-morgan-logic).

::: check chk:pnd-derived-rules
1. Hãy viết phép suy dẫn của quy tắc MT với các lá $\varphi \to \psi$ và $\neg \psi$.
2. Hãy dùng @prop:pnd-move-assumption để chỉ ra $\vdash \varphi \to (\psi \to \varphi \wedge \psi)$ từ $\varphi, \psi \vdash \varphi \wedge \psi$.
3. Nếu $\Gamma \vdash \varphi$ với một $\Gamma$ vô hạn, có suy ra được $\Gamma_0 \vdash \varphi$ với một $\Gamma_0$ nào đó có nhiều nhất mười công thức không?
:::
