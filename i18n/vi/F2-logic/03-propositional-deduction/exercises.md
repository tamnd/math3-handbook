---
title: Bài tập
source: content/F2-logic/03-propositional-deduction/exercises.md
source_hash: "45540da9"
translator: agent
reviewed_by: ""
---

::: exercise exr:pnd-derive-basic {level=1}
Hãy đưa ra một phép suy dẫn cho mỗi khẳng định.

1. $\vdash (p \wedge q) \to (p \vee q)$
2. $p \to (q \to r) \vdash q \to (p \to r)$
3. $\vdash (p \to q) \to ((q \to r) \to (p \to r))$
4. $p \vee p \vdash p$
:::

::: exercise exr:pnd-find-fault {level=1}
Không cây nào sau đây là một phép suy dẫn của công thức cuối cùng của nó từ tập giả thiết rỗng. Hãy tìm lỗi trong mỗi cây, và cho biết cây đó có là một phép suy dẫn từ một tập giả thiết nào đó không.

1. $\dfrac{\dfrac{[p]^1}{p \vee q}\ {\vee}\mathrm{I}}{q \to (p \vee q)}\ {\to}\mathrm{I}^1$
2. $\dfrac{p \to q \quad q}{p}\ {\to}\mathrm{E}$
3. $\dfrac{p \vee q \quad [p]^1 \quad \dfrac{[q]^2}{p \vee q}\ {\vee}\mathrm{I}}{p}\ {\vee}\mathrm{E}^{1, 2}$
4. $\dfrac{\dfrac{[p]^1}{p \to p}\ {\to}\mathrm{I}^1 \qquad [p]^1}{(p \to p) \wedge p}\ {\wedge}\mathrm{I}$
:::

::: exercise exr:pnd-open-assumptions {level=1}
Hãy tìm các giả thiết mở của mỗi phép suy dẫn, và khẳng định $\Gamma \vdash \varphi$ mà nó cho thấy với $\Gamma$ nhỏ nhất.

1. $\dfrac{\dfrac{p \wedge q}{p}\ {\wedge}\mathrm{E} \qquad \dfrac{r}{r \vee s}\ {\vee}\mathrm{I}}{p \wedge (r \vee s)}\ {\wedge}\mathrm{I}$, với nhãn 1 trên lá $r$.
2. $\dfrac{p \vee q \quad \dfrac{p}{q \vee p}\ {\vee}\mathrm{I} \quad \dfrac{q}{q \vee p}\ {\vee}\mathrm{I}}{q \vee p}\ {\vee}\mathrm{E}^{1, 2}$, với nhãn 1 trên các lá $p \vee q$ và $p$, và nhãn 2 trên lá $q$.
3. Cây của @ex:pnd-curry bỏ đi bước cuối.
:::

::: exercise exr:pnd-negation {level=1}
Hãy đưa ra các phép suy dẫn trực giác.

1. $\varphi \to \psi \vdash_{\mathrm{i}} \neg \neg \varphi \to \neg \neg \psi$
2. $\vdash_{\mathrm{i}} \neg (\varphi \leftrightarrow \neg \varphi)$
3. $\varphi \vee \psi \vdash_{\mathrm{i}} \neg (\neg \varphi \wedge \neg \psi)$
:::

::: exercise exr:pnd-distributive {level=2}
Hãy đưa ra các phép suy dẫn trực giác cho bốn khẳng định.

1. $\varphi \wedge (\psi \vee \chi) \vdash_{\mathrm{i}} (\varphi \wedge \psi) \vee (\varphi \wedge \chi)$, và chiều ngược lại.
2. $\varphi \vee (\psi \wedge \chi) \vdash_{\mathrm{i}} (\varphi \vee \psi) \wedge (\varphi \vee \chi)$, và chiều ngược lại.
:::

::: exercise exr:pnd-linear {level=2}
1. Hãy chứng minh $\vdash (\varphi \to \psi) \vee (\psi \to \varphi)$. Hãy dùng @prop:pnd-excluded-middle cho $\varphi$ và @prop:pnd-cut.
2. Hãy đưa ra một phép suy dẫn thứ hai bắt đầu bằng giả thiết $\neg ((\varphi \to \psi) \vee (\psi \to \varphi))$ và kết thúc bằng RAA.
3. Hãy đọc công thức như một mệnh đề về hai mệnh đề. Vì sao thoạt nhìn nó gây ngạc nhiên?
:::

::: exercise exr:pnd-iff {level=2}
Nhắc lại rằng $\varphi \leftrightarrow \psi$ thay cho $(\varphi \to \psi) \wedge (\psi \to \varphi)$. Hãy suy dẫn:

1. $\vdash (\varphi \leftrightarrow \psi) \to (\psi \leftrightarrow \varphi)$;
2. $\varphi \leftrightarrow \psi, \psi \leftrightarrow \chi \vdash \varphi \leftrightarrow \chi$;
3. $\varphi \leftrightarrow \psi \vdash \neg \varphi \leftrightarrow \neg \psi$, mà không dùng RAA.
:::

::: exercise exr:pnd-fitch-to-tree {level=2}
Đây là một phép suy dẫn dưới dạng các dòng có hộp. Hộp của dòng 1 kéo dài tới dòng 8, và hộp của dòng 2 kéo dài tới dòng 7.

| Dòng | Công thức | Lý do |
| --- | --- | --- |
| 1 | $(p \to q) \wedge (p \to r)$ | giả thiết |
| 2 | $p$ | giả thiết |
| 3 | $p \to q$ | ${\wedge}\mathrm{E}\ 1$ |
| 4 | $q$ | ${\to}\mathrm{E}\ 3, 2$ |
| 5 | $p \to r$ | ${\wedge}\mathrm{E}\ 1$ |
| 6 | $r$ | ${\to}\mathrm{E}\ 5, 2$ |
| 7 | $q \wedge r$ | ${\wedge}\mathrm{I}\ 4, 6$ |
| 8 | $p \to (q \wedge r)$ | ${\to}\mathrm{I}\ [2, 7]$ |
| 9 | $((p \to q) \wedge (p \to r)) \to (p \to (q \wedge r))$ | ${\to}\mathrm{I}\ [1, 8]$ |

1. Hãy biến các dòng thành một cây. Cây có bao nhiêu nút, và vì sao nó lớn hơn danh sách các dòng?
2. Hãy viết phép suy dẫn của @ex:pnd-curry dưới dạng các dòng có hộp. Nó có bao nhiêu dòng, và cây có bao nhiêu nút?
:::

::: exercise exr:pnd-labels {level=2}
1. Hãy chứng minh nhận xét của @sec:pnd-derived-rules bằng quy nạp trên phép suy dẫn. Cho $(\varphi, n)$ là một giả thiết mở của $D$. Nếu mỗi lá của $D$ mang cặp này và là mở được gán nhãn $0$, kết quả là một phép suy dẫn có cùng kết luận.
2. Hãy chứng minh rằng mỗi phép suy dẫn có thể được đánh nhãn lại sao cho không có hai quy tắc rút bỏ nào có cùng nhãn và hai nhãn của mỗi ${\vee}\mathrm{E}$ khác nhau, với cùng kết luận và cùng các giả thiết mở.
3. Sau khi đánh nhãn lại như ở phần 2, hãy chỉ ra rằng một giả thiết có nhãn $n \geq 1$ được rút bỏ đúng khi quy tắc có nhãn $n$ nằm phía dưới nó, trong tiền đề mà quy tắc chỉ ra.
:::

::: exercise exr:pnd-compute {level=2 compute=true}
Hãy dùng gói examples/F2/nd, hoặc tự viết một bộ kiểm tra đi theo @alg:pnd-check.

1. Hãy viết các phép suy dẫn của @ex:pnd-or-commute, @prop:pnd-peirce và @ex:pnd-curry, với $p$, $q$ và $r$ thay cho các chữ cái, theo định dạng văn bản, và kiểm tra chúng.
2. Hãy viết các cây của @exr:pnd-find-fault theo định dạng văn bản, và so sánh các thông báo của bộ kiểm tra với câu trả lời của bạn.
3. Hãy biến năm dòng của @ex:pnd-hilbert-identity thành một cây bằng `ToND`. Cây có bao nhiêu nút, và vì sao?
:::

::: exercise exr:pnd-deduce-bound {level=3}
1. Hãy chứng minh rằng chứng minh của @thm:pnd-deduction biến một phép suy dẫn Hilbert $m$ dòng thành một phép suy dẫn có nhiều nhất $3m + 2$ dòng, nếu năm dòng của trường hợp 1 chỉ được viết một lần. Khi nào cận này đạt được?
2. Hãy áp dụng chứng minh bằng tay cho phép suy dẫn $p$, $p \to q$, $q$, $q \to r$, $r$ từ $\{p, p \to q, q \to r\}$, với $\varphi = p$. Kết quả có bao nhiêu dòng?
3. Hãy áp dụng @thm:pnd-deduction $k$ lần cho một phép suy dẫn $m$ dòng từ $\{\varphi_1, \dots, \varphi_k\}$. Hãy đưa ra một cận trên cho số dòng của kết quả.
:::

::: exercise exr:pnd-hilbert-all {level=3}
Hãy mở rộng hệ Hilbert của @def:pnd-hilbert-system cho mọi công thức trong $\wedge$, $\vee$, $\to$ và $\bot$ bằng các lược đồ tiên đề $\varphi \wedge \psi \to \varphi$, $\varphi \wedge \psi \to \psi$, $\varphi \to (\psi \to \varphi \wedge \psi)$, $\varphi \to \varphi \vee \psi$, $\psi \to \varphi \vee \psi$ và $(\varphi \to \chi) \to ((\psi \to \chi) \to (\varphi \vee \psi \to \chi))$.

1. Hãy chỉ ra rằng @thm:pnd-deduction đúng cho hệ mở rộng.
2. Hãy chỉ ra rằng $\Gamma \vdash_{\mathrm{H}} \varphi$ trong hệ mở rộng khi và chỉ khi $\Gamma \vdash \varphi$, với mọi công thức.
:::

::: exercise exr:pnd-cut-size {level=3}
1. Cho $D$ có $d$ nút, và cho $E$ có $e$ nút, trong đó $k$ nút là các lá mở $\varphi$. Phép suy dẫn của @prop:pnd-cut có bao nhiêu nút?
2. Cho $\alpha_i = p_{i-1} \to (p_{i-1} \to p_i)$. Hãy đưa ra một phép suy dẫn $E_i$ của $p_i$ từ $\alpha_i$ và $p_{i-1}$ với hai lá $p_{i-1}$. Hãy cắt $E_1$ vào $E_2$, kết quả vào $E_3$, và cứ thế. Phép suy dẫn của $p_n$ từ $\alpha_1, \dots, \alpha_n, p_0$ mà bạn nhận được có bao nhiêu nút?
3. Hãy tìm một phép suy dẫn của $p_n$ từ cùng các giả thiết đó mà số nút tuyến tính theo $n$.
:::

::: exercise exr:pnd-peirce-em {level=3}
Cho $\mathrm{EM}$ là tập mọi công thức $\alpha \vee \neg \alpha$.

1. Hãy chỉ ra $\varphi \vee \neg \varphi \vdash_{\mathrm{i}} ((\varphi \to \psi) \to \varphi) \to \varphi$.
2. Hãy chỉ ra $\varphi \vee \neg \varphi \vdash_{\mathrm{i}} \neg \neg \varphi \to \varphi$.
3. Hãy chứng minh rằng $\Gamma \vdash \varphi$ khi và chỉ khi $\Gamma \cup \mathrm{EM} \vdash_{\mathrm{i}} \varphi$. Hãy thay mỗi bước RAA bằng một bước ${\vee}\mathrm{E}$.
:::

::: exercise exr:pnd-glivenko-one {level=3}
Hãy đưa ra các phép suy dẫn trực giác cho phủ định kép của ba luật cổ điển:

1. $\vdash_{\mathrm{i}} \neg \neg (\neg \neg \varphi \to \varphi)$;
2. $\vdash_{\mathrm{i}} \neg \neg (((\varphi \to \psi) \to \varphi) \to \varphi)$;
3. $\vdash_{\mathrm{i}} \neg \neg ((\varphi \to \psi) \vee (\psi \to \varphi))$.
:::

::: exercise exr:pnd-gentzen {level=4 source=gentzen1935}
Phép tính NJ của G. Gentzen có các quy tắc của chương này trừ RAA, nhưng nó coi $\neg$ là một phép nối riêng. Các quy tắc của nó cho $\neg$ là ${\neg}\mathrm{I}$ (từ một phép suy dẫn của $\bot$ từ $[\varphi]$, suy ra $\neg \varphi$) và ${\neg}\mathrm{E}$ (từ $\varphi$ và $\neg \varphi$, suy ra $\bot$). Phép tính cổ điển NK của ông thêm các công thức $\varphi \vee \neg \varphi$ làm giả thiết không cần rút bỏ.

1. Hãy chỉ ra rằng với $\neg$ là một phép nối, NJ suy dẫn được $\neg \varphi \to (\varphi \to \bot)$ và $(\varphi \to \bot) \to \neg \varphi$. Vậy NJ khớp với hệ của chương này khi bỏ RAA.
2. Hãy dùng @exr:pnd-peirce-em để chỉ ra rằng NK và suy diễn tự nhiên của ta suy dẫn ra cùng các công thức.
3. Trong phép tính sequent, thứ tự của các công thức ở mỗi vế của một sequent không quan trọng. Một sequent $\Gamma \Rightarrow \Delta$ suy dẫn được từ các tiên đề $\varphi \Rightarrow \varphi$ bằng các quy tắc bao gồm ba quy tắc sau. Từ $\varphi, \Gamma \Rightarrow \Delta$ suy ra $\Gamma \Rightarrow \Delta, \neg \varphi$. Từ $\Gamma \Rightarrow \Delta, \varphi$ suy ra $\Gamma \Rightarrow \Delta, \varphi \vee \psi$, và tương tự với $\psi \vee \varphi$. Từ $\Gamma \Rightarrow \Delta, \chi, \chi$ suy ra $\Gamma \Rightarrow \Delta, \chi$. Hãy suy dẫn $\Rightarrow p \vee \neg p$. Vì sao phép suy dẫn cần hai công thức ở vế phải?
:::

::: exercise exr:pnd-frege {level=4 source=frege1879}
@exr:plf-frege liệt kê sáu tiên đề mệnh đề trong *Begriffsschrift* của Frege, với các chữ cái $a$, $b$, $c$, $d$. Hãy đọc $\neg$ là $\cdot \to \bot$.

1. Hai tiên đề đầu tiên của Frege là H1 và H2, sai khác tên các chữ cái. Hãy chỉ ra rằng tiên đề thứ ba của ông, $(d \to (b \to a)) \to (b \to (d \to a))$, suy dẫn được trong hệ Hilbert từ H1 và H2, không cần H3. Hãy dùng @thm:pnd-deduction.
2. Hãy chỉ ra rằng tiên đề thứ tư và thứ sáu của ông, $(b \to a) \to (\neg a \to \neg b)$ và $a \to \neg \neg a$, suy dẫn được từ H1 và H2.
3. Tiên đề thứ năm của ông là H3. Hãy kết luận rằng mỗi công thức mà các tiên đề của Frege suy dẫn ra bằng modus ponens đều suy dẫn được trong hệ Hilbert của @def:pnd-hilbert-system.
:::

::: exercise exr:pnd-glivenko {level=4 source=vandalen2013}
Hãy chứng minh định lý Glivenko: nếu $\vdash \varphi$ thì $\vdash_{\mathrm{i}} \neg \neg \varphi$.

1. Hãy chỉ ra $\neg \neg (\alpha \to \beta), \neg \neg \alpha \vdash_{\mathrm{i}} \neg \neg \beta$, và $\neg \neg \alpha, \neg \neg \beta \vdash_{\mathrm{i}} \neg \neg (\alpha \wedge \beta)$, và $\neg \neg \bot \vdash_{\mathrm{i}} \bot$.
2. Hãy chỉ ra bằng quy nạp trên phép suy dẫn: nếu $D$ suy dẫn $\psi$ từ $\Gamma$ thì $\{\neg \neg \gamma : \gamma \in \Gamma\} \vdash_{\mathrm{i}} \neg \neg \psi$. Với ${\to}\mathrm{I}$, trước hết hãy chỉ ra rằng $\neg \neg \alpha \to \neg \neg \beta \vdash_{\mathrm{i}} \neg \neg (\alpha \to \beta)$. Với RAA, hãy dùng phần 1 của @chk:pnd-classical.
3. Hãy kết luận định lý. Nó cho gì với $p \vee \neg p$, và điều này so với @sec:pnd-classical thế nào?
:::
